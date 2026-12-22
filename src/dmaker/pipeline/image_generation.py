"""Gerar imagens a partir de uma descrição: o serviço que a CLI, o MCP e a interface chamam.

Junta as peças puras (`domain/image_generation.py`: tamanho, molde do retrato, chave do cache, estimativa) com o
gerador injetado (`media/image_generator.py`). Toda imagem sai com a marca de que foi gerada por IA nos metadados do
PNG, e o mesmo pedido volta do cache de conteúdo, sem gerar de novo (cada imagem leva minutos neste computador).
"""

from __future__ import annotations

import importlib.util
import io
import json
import os
import secrets
import shutil
import time
from collections.abc import Callable
from dataclasses import dataclass, replace
from pathlib import Path

from .. import config
from ..domain.image_generation import (
    DEFAULT_FORMAT,
    DEFAULT_STEPS,
    ImageSpec,
    TimeEstimate,
    build_prompt,
    cache_key,
    check_steps,
    check_variations,
    clean_description,
    estimate_time,
    size_for_format,
    variation_seeds,
)
from ..domain.image_translation import TRANSLATION_VERSION, looks_english, translation_key
from ..media.image_generator import ImageGenerationError, ImageGenerator, ImageJob, OpenVinoImageGenerator
from ..media.image_models import EXTRA_NAME, MODEL_ID, REPO, REVISION, missing_files
from ..media.talking_head import format_duration, total_memory_gb
from ..text.image_description import DescriptionTranslator, OllamaDescriptionTranslator
from ..text.translate import TranslationError
from .jobs import Job, JobCancelled, stage_progress

ENGINE_VERSION = "ig1"  # muda quando o jeito de gerar ou de montar o PNG muda
DEFAULT_SEED = 1
# Os módulos que o subprocesso importa: se um falta, a geração falharia só depois do preparo.
REQUIRED_MODULES = ("openvino", "openvino_genai", "openvino_tokenizers", "PIL", "numpy")
MANUAL_TRANSLATOR = "manual"  # o texto em inglês veio de quem pediu, não de um modelo
NOTICE = "Imagem gerada por inteligência artificial (FLUX.2 klein 4B)."


@dataclass(frozen=True)
class ImageOrder:
    """O pedido de quem usa: a descrição, o formato e quantas variações (a primeira usa a semente dada)."""

    description: str
    format: str = DEFAULT_FORMAT
    portrait: bool = False
    seed: int = DEFAULT_SEED
    variations: int = 1
    steps: int = DEFAULT_STEPS
    # O texto em inglês que vai ao modelo no lugar da descrição (traduzido ou dado por quem pediu); `description`
    # continua sendo o original, que é o que o PNG guarda. `translator` é o modelo que traduziu, ou "manual".
    english: str | None = None
    translator: str | None = None


@dataclass(frozen=True)
class GeneratedImage:
    key: str
    seed: int
    path: Path  # o PNG no cache de conteúdo
    from_cache: bool


# ---------- o que falta no computador ----------


def missing_packages() -> list[str]:
    return [name for name in REQUIRED_MODULES if importlib.util.find_spec(name) is None]


def install_hint() -> str:
    return (
        f"Instale os pacotes do gerador de imagem com `pip install -e .[{EXTRA_NAME}]` "
        "(se o pip trouxer o openvino-telemetry, use `--no-deps` nos três pacotes do OpenVINO)."
    )


def download_hint() -> str:
    return (
        "O modelo do gerador de imagem (4,4 GB, Apache-2.0) ainda não foi baixado. "
        f"Baixe com `dmaker models download {MODEL_ID}` e tente de novo."
    )


def unavailable_reason(models_dir: Path | None = None) -> str | None:
    """Por que não dá para gerar agora (em português, com o comando que resolve), ou None se está tudo pronto."""
    missing = missing_packages()
    if missing:
        return f"Faltam pacotes para gerar imagens ({', '.join(missing)}). {install_hint()}"
    if missing_files(models_dir or config.MODELS_DIR):
        return download_hint()
    return None


def doctor_line(generator: ImageGenerator | None = None, models_dir: Path | None = None) -> str:
    """A linha do `dmaker doctor` sobre o gerador de imagem: pacotes, modelo e se há GPU integrada."""
    missing = missing_packages()
    if missing:
        return f"gerador de imagem (opcional): faltam os pacotes {', '.join(missing)} (pip install -e .[{EXTRA_NAME}])"
    if missing_files(models_dir or config.MODELS_DIR):
        return f"gerador de imagem (opcional): modelo não baixado (dmaker models download {MODEL_ID})"
    gpu = (generator or OpenVinoImageGenerator(models_dir)).has_gpu()
    where = "com GPU integrada (OpenVINO)" if gpu else "sem GPU integrada: só CPU, bem mais lento"
    memory = total_memory_gb()
    ram = f", {memory:.0f} GB de RAM" if memory is not None else ""
    return f"gerador de imagem (opcional): pronto, {where}{ram}"


# ---------- a tradução da descrição ----------


@dataclass(frozen=True)
class PreparedDescription:
    """O que a preparação da descrição decidiu: o original, o inglês (ou None), quem traduziu e o aviso, se houve."""

    original: str
    english: str | None = None
    model: str | None = None
    warning: str | None = None
    seconds: float = 0.0
    from_cache: bool = False

    @property
    def translated(self) -> bool:
        return self.english is not None


def default_translator() -> DescriptionTranslator:
    """O tradutor de verdade (o gemma3:4b do Ollama); os testes trocam esta função por um dublê."""
    return OllamaDescriptionTranslator()


def translations_dir() -> Path:
    """Onde as traduções ficam: dentro de `IMAGES_DIR`, então `dmaker clean --images` apaga junto. Lido na hora do uso."""
    return config.IMAGES_DIR / "traducoes"


def read_translation(key: str) -> str | None:
    """A tradução guardada de uma chave, ou None (arquivo ausente ou estragado conta como ausente)."""
    try:
        data = json.loads((translations_dir() / f"{key}.json").read_text(encoding="utf-8"))
        english = data.get("english")
    except (OSError, ValueError, AttributeError):
        return None
    return english if isinstance(english, str) and english.strip() else None


def store_translation(key: str, description: str, english: str, model: str) -> None:
    """Guarda a tradução de uma vez só (como o PNG): a mesma descrição não volta ao Ollama."""
    folder = translations_dir()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / f"{key}.json"
    partial = destination.with_suffix(".part")
    record = {
        "description": description,
        "english": english,
        "model": model,
        "version": TRANSLATION_VERSION,
    }
    partial.write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(partial, destination)


def translation_warning(reason: str) -> str:
    return (
        f"Não deu para traduzir a descrição ({reason}). A imagem sai com o texto em português, e a cor do cabelo "
        "e outros detalhes podem errar."
    )


def prepare_description(
    description: str,
    translator: DescriptionTranslator,
    translate: bool = True,
    clock: Callable[[], float] = time.monotonic,
) -> PreparedDescription:
    """Põe a descrição em inglês para o gerador: pula o que já é inglês, reaproveita a tradução guardada e, só então,
    chama o modelo. Falha de tradução não levanta: devolve o aviso, e a imagem sai com o texto como veio."""
    original = clean_description(description)
    if not translate or looks_english(original):
        return PreparedDescription(original)
    started = clock()
    key = translation_key(original, translator.model)
    stored = read_translation(key)
    if stored is not None:
        return PreparedDescription(original, stored, translator.model, None, clock() - started, True)
    try:
        translator.check()
        english = translator.translate(original)
    except (TranslationError, OSError) as exc:
        return PreparedDescription(
            original, None, translator.model, translation_warning(str(exc)), clock() - started
        )
    store_translation(key, original, english, translator.model)
    return PreparedDescription(original, english, translator.model, None, clock() - started)


def resolve_english(
    description: str,
    english: str | None = None,
    translate: bool = True,
    translator: DescriptionTranslator | None = None,
) -> PreparedDescription:
    """O que as três portas (CLI, MCP, tela) fazem com a descrição: o inglês dado por quem pediu vale como está; sem
    ele, traduz (a menos que `translate` seja falso). O tradutor só é criado quando precisa."""
    supplied = " ".join((english or "").split())
    if supplied:
        original = clean_description(description)
        clean_description(supplied)  # o texto dado também tem o limite do modelo
        return PreparedDescription(original, supplied, MANUAL_TRANSLATOR)
    if not translate:
        return PreparedDescription(clean_description(description))
    return prepare_description(description, translator or default_translator())


def with_translation(order: ImageOrder, prepared: PreparedDescription) -> ImageOrder:
    """O pedido com o texto em inglês e o tradutor da preparação."""
    return replace(
        order, english=prepared.english, translator=prepared.model if prepared.translated else None
    )


def translation_doctor_line(translator: DescriptionTranslator | None = None) -> str:
    """A linha do `dmaker doctor` sobre a tradução da descrição: pronta, Ollama fora do ar ou modelo ausente."""
    engine = translator or default_translator()
    try:
        engine.check()
    except TranslationError as exc:
        return f"tradução da descrição da imagem (opcional): {exc}; a imagem sai com o texto como veio"
    return f"tradução da descrição da imagem (opcional): pronta, modelo {engine.model}"


# ---------- o plano ----------


def prompt_text(order: ImageOrder) -> str:
    """O que entra no molde: o inglês, quando há, senão a descrição como veio."""
    return (order.english or "").strip() or order.description


def plan_specs(order: ImageOrder) -> list[ImageSpec]:
    """Uma `ImageSpec` por variação, já com o texto final, o tamanho e a semente de cada uma."""
    check_steps(order.steps)
    count = check_variations(order.variations)
    prompt = build_prompt(prompt_text(order), order.portrait)
    width, height = size_for_format(order.format)
    return [
        ImageSpec(prompt, width, height, seed, order.steps) for seed in variation_seeds(order.seed, count)
    ]


def key_of(spec: ImageSpec) -> str:
    return cache_key(spec, REPO, REVISION, ENGINE_VERSION)


def cached_path(key: str) -> Path:
    return config.IMAGES_DIR / f"{key}.png"


def find_cached(key: str) -> Path | None:
    """O PNG de uma chave já gerada, ou None; a chave vem da rede, então só aceita o que uma chave pode ser."""
    if len(key) != 24 or any(char not in "0123456789abcdef" for char in key):
        return None
    path = cached_path(key)
    return path if path.is_file() else None


def estimate(order: ImageOrder, generator: ImageGenerator | None = None) -> tuple[TimeEstimate, int]:
    """Quanto a geração deve levar neste computador e quantas imagens já estão no cache (e não custam nada)."""
    specs = plan_specs(order)
    cached = sum(1 for spec in specs if find_cached(key_of(spec)) is not None)
    engine = generator or OpenVinoImageGenerator()
    time = estimate_time(specs[0], len(specs), engine.has_gpu(), engine.compiled_before(), cached)
    return time, cached


def describe_estimate(time: TimeEstimate, has_gpu: bool) -> str:
    """A frase que a CLI e o log mostram antes de começar."""
    if time.images == 0:
        return "todas as imagens já estão no cache: não precisa gerar de novo"
    where = "na GPU integrada" if has_gpu else "na CPU (sem GPU integrada, bem mais lento)"
    return (
        f"estimativa de {format_duration(time.total_seconds)} {where}, com o computador livre "
        f"({format_duration(time.load_seconds)} para carregar o modelo e {format_duration(time.seconds_per_image)} "
        "por imagem; outros programas pesados aumentam o tempo)"
    )


# ---------- os metadados do PNG ----------


def png_metadata(
    spec: ImageSpec, description: str, english: str | None = None, translator: str | None = None
) -> dict[str, str]:
    """O que o PNG diz de si: foi gerado por IA, por qual modelo e revisão, com qual semente e passos, e a descrição
    (a original, mesmo quando o modelo recebeu a tradução, que então vai em `description_en`)."""
    fields = {
        "ai_generated": "true",
        "ai_notice": NOTICE,
        "generator": "DMaker (OpenVINO GenAI)",
        "model": REPO,
        "model_revision": REVISION,
        "seed": str(spec.seed),
        "steps": str(spec.steps),
        "description": description,
        "prompt": spec.prompt,
    }
    if english:
        fields["description_en"] = english
        fields["translator"] = translator or MANUAL_TRANSLATOR
    return fields


def embed_metadata(png: bytes, fields: dict[str, str]) -> bytes:
    """O mesmo PNG com os campos em chunks de texto (tEXt, ou iTXt quando a descrição leva caracteres fora do Latin-1)."""
    from PIL import Image, PngImagePlugin

    info = PngImagePlugin.PngInfo()
    for name, value in fields.items():
        info.add_text(name, value)
    with Image.open(io.BytesIO(png)) as image:
        image.load()
        buffer = io.BytesIO()
        image.save(buffer, format="PNG", pnginfo=info)
    return buffer.getvalue()


def read_metadata(path: Path) -> dict[str, str]:
    """Os chunks de texto de um PNG gerado (para conferir a marca de IA)."""
    from PIL import Image

    with Image.open(path) as image:
        return {str(key): str(value) for key, value in image.text.items()}


def _store(png: bytes, key: str) -> Path:
    """Grava o PNG no cache de uma vez só: quem lê nunca vê um arquivo pela metade."""
    destination = cached_path(key)
    destination.parent.mkdir(parents=True, exist_ok=True)
    partial = destination.with_suffix(".part")
    partial.write_bytes(png)
    os.replace(partial, destination)
    return destination


# ---------- gerar ----------


def generate_images(
    order: ImageOrder,
    generator: ImageGenerator | None = None,
    on_progress: Callable[[float], None] | None = None,
    log: Callable[[str], None] | None = None,
    warn: Callable[[str], None] | None = None,
) -> list[GeneratedImage]:
    """Gera as variações do pedido e devolve uma por semente, na ordem. O que já está no cache de conteúdo não é
    gerado de novo; `on_progress` recebe a fração (0 a 1) só do que falta gerar."""
    notify = on_progress or (lambda _: None)
    say = log or (lambda _: None)
    caution = warn or (lambda _: None)
    description = clean_description(order.description)
    specs = plan_specs(order)
    found: dict[int, Path] = {}
    pending: list[tuple[int, ImageSpec]] = []
    for position, spec in enumerate(specs):
        path = find_cached(key_of(spec))
        if path is not None:
            found[position] = path
        else:
            pending.append((position, spec))
    if pending:
        if (
            generator is None
        ):  # um gerador injetado (os testes) responde por si; o de verdade precisa do extra e do modelo
            reason = unavailable_reason()
            if reason:
                raise ImageGenerationError(reason)
        engine = generator or OpenVinoImageGenerator()
        first = pending[0][1]
        job = ImageJob(
            first.prompt, first.width, first.height, first.steps, tuple(s.seed for _, s in pending)
        )
        say(f"gerador de imagem: {len(pending)} imagem(ns) de {first.width}x{first.height} a gerar")
        count = 0
        for png in engine.generate(job, lambda p: notify(p.fraction), say, caution):
            position, spec = pending[count]
            metadata = png_metadata(spec, description, order.english, order.translator)
            stored = _store(embed_metadata(png, metadata), key_of(spec))
            found[position] = stored
            count += 1
            say(f"gerador de imagem: imagem {count} de {len(pending)} pronta")
        if count != len(pending):
            raise ImageGenerationError(
                f"O gerador devolveu {count} de {len(pending)} imagens; tente de novo."
            )
    notify(1.0)
    pending_positions = {position for position, _ in pending}
    return [
        GeneratedImage(key_of(spec), spec.seed, found[position], position not in pending_positions)
        for position, spec in enumerate(specs)
    ]


def export_image(image: GeneratedImage, out_dir: Path) -> Path:
    """Copia a imagem do cache para a pasta de saída, com um nome que a semente e a chave tornam único."""
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / f"imagem-{image.seed}-{image.key[:8]}.png"
    shutil.copyfile(image.path, destination)
    return destination


def image_job_work(
    job: Job, order: ImageOrder, out_dir: Path | None = None, generator: ImageGenerator | None = None
) -> dict:
    """O trabalho de um job de geração (MCP e interface): progresso por passo, cancelável, e o resultado como dado
    puro. Com `out_dir`, cada imagem também é copiada para lá e o resultado traz o caminho da cópia."""
    engine = generator or OpenVinoImageGenerator()
    job.on_cancel(engine.cancel)
    report = stage_progress(job)
    try:
        images = generate_images(
            order,
            engine,
            on_progress=lambda fraction: report("gerando a imagem", fraction),
            log=job.log,
            warn=job.log,
        )
    except ImageGenerationError:
        if job.cancel_requested:
            raise JobCancelled("Geração cancelada.") from None
        raise
    return {
        "model": REPO,
        "ai_generated": True,
        "images": [
            {
                "key": image.key,
                "seed": image.seed,
                "from_cache": image.from_cache,
                "path": str(export_image(image, out_dir) if out_dir is not None else image.path),
            }
            for image in images
        ],
    }


def fresh_seed() -> int:
    """Uma semente nova para cada clique da tela (a CLI usa a semente fixa, para o mesmo comando voltar do cache)."""
    return secrets.randbelow(2**31 - 1) + 1
