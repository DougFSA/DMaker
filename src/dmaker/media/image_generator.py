"""O gerador de imagens: uma descrição em texto vira os PNGs, no computador, sem internet e sem placa NVIDIA.

`ImageGenerator` é o protocolo, no estilo do `TalkingHead` e do `Matter`: o serviço (`pipeline/image_generation.py`) só
conhece ele e recebe a implementação por injeção, então os testes usam um gerador falso. `OpenVinoImageGenerator` roda
o FLUX.2 klein 4B (int4, convertido pela Intel) num subprocesso (`image_worker.py`), acelerado pelo OpenVINO na GPU
integrada Intel quando há uma. Só um gerador (ou um desenho da persona realista) roda por vez: a GPU integrada não
divide bem e o modelo ocupa uns 5 GB.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import threading
import time
from collections import deque
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from .. import config
from .gpu_lock import gpu_lock_path
from .image_models import model_path
from .image_worker import WorkerArguments

LOCK_POLL_SECONDS = 2.0
KEEP_OUTPUT_LINES = 12  # as últimas linhas do processo, para a mensagem de erro
# O pico de memória da árvore de processos medido no DMK-80 (720x1280, 4 passos): de 5,6 a 7,1 GB na GPU e 7,5 GB só na CPU, o modelo mais as contas
# da GPU, que o vídeo integrado tira da mesma RAM. Abaixo de 6 GB livres o Windows começa a paginar e o computador trava.
PEAK_MEMORY_GB = 7.0
LOW_MEMORY_GB = 6.0
DEVICE_VARIABLE = (
    "DMAKER_IMAGE_DEVICE"  # "CPU" ou "GPU": força o dispositivo (a saída quando o driver da GPU falha)
)
# O modo do cache de compilação do OpenVINO, medido no DMK-80 (512x512, 4 passos, Iris Xe): o padrão ("") gasta 4,56 GB
# em disco e carrega em 39 s com o cache; `OPTIMIZE_SIZE` gasta 0,62 GB, mas a carga seguinte falhou com
# CL_OUT_OF_RESOURCES nas três tentativas (um processo novo, pasta de cache nova), então o padrão fica.
CACHE_MODE = ""


class ImageGenerationError(RuntimeError):
    """A geração falhou (a mensagem diz por quê)."""


@dataclass(frozen=True)
class ImageJob:
    """O que gerar: o texto final, o tamanho, os passos e uma semente por imagem (todas no mesmo tamanho)."""

    prompt: str
    width: int
    height: int
    steps: int
    seeds: tuple[int, ...]


@dataclass(frozen=True)
class ImageProgress:
    """Em que ponto a geração está: a imagem i de n (a partir de 1) e o passo dela."""

    image: int
    images: int
    step: int
    steps: int

    @property
    def fraction(self) -> float:
        """Quanto do trabalho todo já passou (0 a 1)."""
        done = (self.image - 1) * self.steps + self.step
        return done / max(self.images * self.steps, 1)


class ImageGenerator(Protocol):
    def generate(
        self,
        job: ImageJob,
        on_progress: Callable[[ImageProgress], None],
        log: Callable[[str], None],
        warn: Callable[[str], None],
    ) -> Iterator[bytes]:
        """Os PNGs, na ordem das sementes. `log` recebe o andamento e `warn` o que o usuário precisa saber."""

    def has_gpu(self) -> bool:
        """Se a geração vai para a GPU integrada (muda a estimativa de tempo)."""

    def compiled_before(self) -> bool:
        """Se o cache da compilação já existe (a carga cai de minutos para segundos)."""

    def cancel(self) -> None:
        """Interrompe a geração em andamento (seguro chamar de outra thread, e sem nada em andamento)."""


def free_memory_gb() -> float | None:
    """A memória livre em GB (psutil); None quando o psutil não está instalado."""
    try:
        import psutil
    except ImportError:
        return None
    return psutil.virtual_memory().available / 1024**3


def low_memory_warning(free_gb: float | None) -> str | None:
    """O aviso de pouca memória livre (não bloqueia), ou None se há de sobra ou não dá para medir."""
    if free_gb is None or free_gb >= LOW_MEMORY_GB:
        return None
    return (
        f"Pouca memória livre ({free_gb:.1f} GB): feche outros programas, "
        f"o gerador de imagem usa uns {PEAK_MEMORY_GB:g} GB."
    )


@dataclass(frozen=True)
class WorkerEvent:
    kind: str  # ETAPA, DISPOSITIVO, PASSO, IMAGEM, PRONTO, ERRO
    text: str = ""
    progress: ImageProgress | None = None
    path: str = ""


def parse_event(line: str) -> WorkerEvent | None:
    """Uma linha do worker (veja `image_worker.py`) como evento; None para o que não é do protocolo (as bibliotecas
    também escrevem no stdout)."""
    kind, _, rest = line.strip().partition(" ")
    if kind in {"ETAPA", "DISPOSITIVO", "ERRO"}:
        return WorkerEvent(kind, rest)
    if kind == "PASSO":
        numbers = rest.split(" ")
        if len(numbers) == 4 and all(item.isdigit() for item in numbers):
            image, images, step, steps = map(int, numbers)
            return WorkerEvent(kind, progress=ImageProgress(image, images, step, steps))
        return None
    if kind == "IMAGEM":
        index, total, path = rest.split(" ", 2) if rest.count(" ") >= 2 else ("", "", "")
        if index.isdigit() and total.isdigit() and path:
            return WorkerEvent(kind, text=index, path=path)
        return None
    if kind == "PRONTO":
        count, _, seconds = rest.partition(" ")
        return WorkerEvent(kind, text=f"{count} imagens em {seconds} s")
    return None


def worker_command(arguments: WorkerArguments) -> list[str]:
    return [sys.executable, "-m", "dmaker.media.image_worker", *arguments.to_command()]


class OpenVinoImageGenerator:
    """O FLUX.2 klein num subprocesso Python, um por vez (trava de arquivo entre processos)."""

    def __init__(
        self,
        models_dir: Path | None = None,
        cache_dir: Path | None = None,
        cache_mode: str | None = None,
        device: str | None = None,
    ) -> None:
        self._models_dir = models_dir
        self._cache_dir = cache_dir
        self._cache_mode = CACHE_MODE if cache_mode is None else cache_mode
        self._device = device
        self._process: subprocess.Popen[str] | None = None
        self._cancelled = threading.Event()

    @property
    def models_dir(self) -> Path:
        return self._models_dir or config.MODELS_DIR

    @property
    def cache_dir(self) -> Path:
        """Onde o OpenVINO guarda os kernels compilados da GPU: compilar leva minutos, carregar leva segundos."""
        return self._cache_dir or config.OPENVINO_CACHE_DIR

    @property
    def device(self) -> str:
        """O dispositivo pedido (`CPU` ou `GPU`) ou vazio para a escolha automática; lido na hora do uso."""
        chosen = self._device if self._device is not None else os.environ.get(DEVICE_VARIABLE, "")
        return chosen.strip().upper()

    def has_gpu(self) -> bool:
        if self.device == "CPU":
            return False
        try:
            import openvino  # noqa: F401 - só para saber se o extra está instalado
        except ImportError:
            return False
        from .ditto_fast import detect_accelerator

        return detect_accelerator().device != "CPU"

    def compiled_before(self) -> bool:
        return self.cache_dir.is_dir() and any(self.cache_dir.glob("*.blob"))

    def cancel(self) -> None:
        self._cancelled.set()
        process = self._process
        if process is not None and process.poll() is None:
            process.kill()

    def generate(
        self,
        job: ImageJob,
        on_progress: Callable[[ImageProgress], None],
        log: Callable[[str], None],
        warn: Callable[[str], None],
    ) -> Iterator[bytes]:
        from ..pipeline.filelock import FileLock

        self._cancelled.clear()
        lock = FileLock(gpu_lock_path())
        low_memory = low_memory_warning(free_memory_gb())
        if low_memory:
            warn(low_memory)
        announced = False
        while not lock.try_acquire():
            if self._cancelled.is_set():
                raise ImageGenerationError("A geração foi cancelada.")
            if not announced:
                log("gerador de imagem: outro processo está usando a GPU neste computador; aguardando a vez")
                announced = True
            time.sleep(LOCK_POLL_SECONDS)
        try:
            yield from self._run(job, on_progress, log)
        finally:
            lock.release()

    def _run(
        self, job: ImageJob, on_progress: Callable[[ImageProgress], None], log: Callable[[str], None]
    ) -> Iterator[bytes]:
        config.CACHE_DIR.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="imagem_", dir=config.CACHE_DIR) as images_dir:
            arguments = WorkerArguments(
                model=model_path(self.models_dir),
                cache_dir=self.cache_dir,
                cache_mode=self._cache_mode,
                device=self.device,
                images_dir=Path(images_dir),
                prompt=job.prompt,
                width=job.width,
                height=job.height,
                steps=job.steps,
                seeds=job.seeds,
            )
            process = subprocess.Popen(
                worker_command(arguments),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            self._process = process
            assert process.stdout is not None
            tail: deque[str] = deque(maxlen=KEEP_OUTPUT_LINES)
            failure: str | None = None
            try:
                for line in process.stdout:
                    event = parse_event(line)
                    if event is None:
                        tail.append(line.rstrip())
                    elif event.kind == "ERRO":
                        failure = event.text
                    elif event.kind in {"ETAPA", "DISPOSITIVO"}:
                        log(f"gerador de imagem: {event.text}")
                    elif event.kind == "PASSO" and event.progress is not None:
                        on_progress(event.progress)
                    elif event.kind == "IMAGEM":
                        yield self._read_image(Path(event.path))
                    elif event.kind == "PRONTO":
                        log(f"gerador de imagem: pronto, {event.text}")
            finally:
                if process.poll() is None:
                    process.kill()
                process.wait()
                self._process = None
            if self._cancelled.is_set():
                raise ImageGenerationError("A geração foi cancelada.")
            if process.returncode != 0:
                detail = failure or " | ".join(tail) or f"código {process.returncode}"
                raise ImageGenerationError(f"O gerador de imagem falhou: {detail}")

    @staticmethod
    def _read_image(path: Path) -> bytes:
        data = path.read_bytes()
        path.unlink(missing_ok=True)
        return data
