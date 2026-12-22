"""Um gerador de imagem de mentira: nenhum teste carrega o modelo de verdade nem usa a GPU."""

from __future__ import annotations

import io
from collections.abc import Callable, Iterator

from dmaker.media.image_generator import ImageGenerationError, ImageJob, ImageProgress


def tiny_png(color: tuple[int, int, int] = (200, 160, 120), size: tuple[int, int] = (8, 8)) -> bytes:
    from PIL import Image

    buffer = io.BytesIO()
    Image.new("RGB", size, color).save(buffer, format="PNG")
    return buffer.getvalue()


class FakeGenerator:
    """Devolve um PNG pequeno por semente, com a cor decidida pela semente, e guarda os pedidos que recebeu."""

    def __init__(self, gpu: bool = True, compiled: bool = True, fail_after: int | None = None) -> None:
        self.gpu = gpu
        self.compiled = compiled
        self.fail_after = fail_after
        self.jobs: list[ImageJob] = []
        self.cancelled = False

    def generate(
        self,
        job: ImageJob,
        on_progress: Callable[[ImageProgress], None],
        log: Callable[[str], None],
        warn: Callable[[str], None],
    ) -> Iterator[bytes]:
        self.jobs.append(job)
        log("gerador de imagem: carregando o modelo")
        for position, seed in enumerate(job.seeds, start=1):
            if self.fail_after is not None and position > self.fail_after:
                raise ImageGenerationError("O gerador de imagem falhou: a GPU parou")
            for step in range(1, job.steps + 1):
                on_progress(ImageProgress(position, len(job.seeds), step, job.steps))
            yield tiny_png((seed % 256, 120, 80))

    def has_gpu(self) -> bool:
        return self.gpu

    def compiled_before(self) -> bool:
        return self.compiled

    def cancel(self) -> None:
        self.cancelled = True


class FakeTranslator:
    """Um tradutor de descrição de mentira: devolve um texto em inglês combinado e guarda o que recebeu."""

    def __init__(self, model: str = "gemma3:4b", english: str | None = None, check_error: str | None = None):
        self.model = model
        self.english = english
        self.check_error = check_error
        self.checks = 0
        self.received: list[str] = []

    def check(self) -> None:
        from dmaker.text.translate import TranslationError

        self.checks += 1
        if self.check_error:
            raise TranslationError(self.check_error)

    def translate(self, description: str) -> str:
        self.received.append(description)
        return self.english if self.english is not None else f"EN {description}"
