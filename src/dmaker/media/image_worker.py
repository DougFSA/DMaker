"""O processo que gera as imagens: `python -m dmaker.media.image_worker <opções>`.

Roda num processo à parte pelo mesmo motivo do `ditto_worker`: o modelo ocupa uns 5 GB, o OpenVINO disputa threads com
o resto do DMaker e uma falha do driver de vídeo derrubaria o servidor da interface. A conversa com quem o chamou
(`OpenVinoImageGenerator`) é por linhas de texto no stdout, uma por evento:

    ETAPA <texto>                      o que está fazendo agora
    DISPOSITIVO <texto>                onde as contas rodam (GPU integrada ou CPU)
    PASSO <i> <n> <passo> <passos>     a imagem i de n (a partir de 1) terminou o passo `passo` de `passos`
    IMAGEM <i> <n> <caminho>           a imagem i de n está pronta, nesse PNG
    PRONTO <n> <segundos>              terminou; n imagens em tantos segundos
    ERRO <texto>                       falhou (o processo sai com código diferente de zero)

As imagens vão por arquivo, e não pelo stdout, para que um texto perdido no meio nunca corrompa um PNG.
"""

from __future__ import annotations

import argparse
import sys
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

EMIT = Callable[[str], None]


@dataclass(frozen=True)
class WorkerArguments:
    model: Path  # a pasta do modelo (a que o Text2ImagePipeline lê)
    cache_dir: Path  # onde o OpenVINO guarda os kernels compilados
    cache_mode: str  # "" (o padrão do OpenVINO) ou "OPTIMIZE_SIZE"
    device: str  # "" (a GPU integrada Intel se houver, senão a CPU), "CPU" ou "GPU"
    images_dir: Path  # onde cada PNG é escrito até quem chamou o ler
    prompt: str
    width: int
    height: int
    steps: int
    seeds: tuple[int, ...]

    def to_command(self) -> list[str]:
        """A linha de comando que o `OpenVinoImageGenerator` lança (a mesma que `parse_arguments` lê de volta)."""
        return [
            "--model",
            str(self.model),
            "--cache-dir",
            str(self.cache_dir),
            "--cache-mode",
            self.cache_mode,
            "--device",
            self.device,
            "--images-dir",
            str(self.images_dir),
            f"--prompt={self.prompt}",  # com `=` para uma descrição que começa por "-" não virar opção
            "--width",
            str(self.width),
            "--height",
            str(self.height),
            "--steps",
            str(self.steps),
            "--seeds",
            ",".join(str(seed) for seed in self.seeds),
        ]


def parse_arguments(argv: list[str]) -> WorkerArguments:
    parser = argparse.ArgumentParser(prog="dmaker.media.image_worker", description=__doc__)
    for name in ("model", "cache-dir", "images-dir"):
        parser.add_argument(f"--{name}", type=Path, required=True)
    parser.add_argument("--cache-mode", default="")
    parser.add_argument("--device", default="")
    parser.add_argument("--prompt", required=True)
    for name in ("width", "height", "steps"):
        parser.add_argument(f"--{name}", type=int, required=True)
    parser.add_argument("--seeds", required=True)
    values = parser.parse_args(argv)
    return WorkerArguments(
        model=values.model,
        cache_dir=values.cache_dir,
        cache_mode=values.cache_mode,
        device=values.device,
        images_dir=values.images_dir,
        prompt=values.prompt,
        width=values.width,
        height=values.height,
        steps=values.steps,
        seeds=tuple(int(seed) for seed in values.seeds.split(",") if seed),
    )


def format_event(kind: str, *fields: object) -> str:
    return " ".join([kind, *(str(field) for field in fields)])


def pipeline_options(arguments: WorkerArguments) -> dict[str, str]:
    """As propriedades do pipeline, cada uma com a razão dela."""
    options = {
        # Compilar os kernels da GPU custa minutos; com o cache em disco a carga seguinte leva segundos.
        "CACHE_DIR": str(arguments.cache_dir),
    }
    if arguments.cache_mode:
        options["CACHE_MODE"] = arguments.cache_mode
    return options


def run(arguments: WorkerArguments, emit: EMIT) -> None:
    import numpy as np
    import openvino_genai as ov_genai
    from PIL import Image

    from .ditto_fast import detect_accelerator

    started = time.perf_counter()
    arguments.images_dir.mkdir(parents=True, exist_ok=True)
    arguments.cache_dir.mkdir(parents=True, exist_ok=True)
    accelerator = detect_accelerator()
    device = arguments.device or accelerator.device
    where = (
        accelerator.describe if device == accelerator.device else f"{device} (pedido por DMAKER_IMAGE_DEVICE)"
    )
    emit(format_event("DISPOSITIVO", f"OpenVINO em {where}"))
    emit(format_event("ETAPA", "carregando o modelo (na primeira vez compila para a GPU, leva minutos)"))
    pipe = ov_genai.Text2ImagePipeline(str(arguments.model), device, **pipeline_options(arguments))
    emit(format_event("ETAPA", f"modelo carregado em {time.perf_counter() - started:.0f} s"))

    total = len(arguments.seeds)
    for position, seed in enumerate(arguments.seeds, start=1):
        emit(format_event("ETAPA", f"desenhando a imagem {position} de {total}"))

        def on_step(step: int, steps: int, _latent: object, position: int = position) -> bool:
            emit(format_event("PASSO", position, total, step + 1, steps))
            return False  # True interromperia a geração

        tensor = pipe.generate(
            arguments.prompt,
            width=arguments.width,
            height=arguments.height,
            num_inference_steps=arguments.steps,
            rng_seed=seed,
            callback=on_step,
        )
        path = arguments.images_dir / f"{position:03d}.png"
        partial = path.with_suffix(".part")
        Image.fromarray(np.asarray(tensor.data)[0]).save(partial, format="PNG")
        partial.replace(path)  # quem lê só vê o arquivo inteiro
        emit(format_event("IMAGEM", position, total, path))
    emit(format_event("PRONTO", total, f"{time.perf_counter() - started:.1f}"))


def main(argv: list[str] | None = None) -> int:
    arguments = parse_arguments(sys.argv[1:] if argv is None else argv)

    def emit(line: str) -> None:
        print(line, flush=True)

    try:
        run(arguments, emit)
    except Exception as exc:  # noqa: BLE001 - quem chamou mostra a mensagem
        emit(format_event("ERRO", f"{type(exc).__name__}: {exc}".replace("\n", " ")))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
