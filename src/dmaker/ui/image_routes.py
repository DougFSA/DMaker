"""Rotas do gerador de imagem da interface: a estimativa, a geração (um job com progresso) e as imagens geradas.

Adaptador fino sobre `pipeline.image_generation` (o mesmo serviço da CLI e do MCP). O gerador chega por
`get_image_generator`, que os testes trocam com `app.dependency_overrides`. A geração é um job: cada imagem leva
minutos, com o progresso por passo pelo SSE de jobs.
"""

from __future__ import annotations

import io
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel, Field

from ..domain.image_generation import (
    DEFAULT_FORMAT,
    DEFAULT_STEPS,
    MAX_DESCRIPTION_CHARS,
    MAX_VARIATIONS,
    ImageRequestError,
)
from ..media.image_generator import ImageGenerator, OpenVinoImageGenerator
from ..pipeline import image_generation
from ..pipeline.image_generation import (
    ImageOrder,
    describe_estimate,
    estimate,
    find_cached,
    fresh_seed,
    image_job_work,
    prepare_description,
    read_metadata,
    resolve_english,
    unavailable_reason,
    with_translation,
)
from ..pipeline.jobs import JobManager
from ..text.image_description import DescriptionTranslator

THUMBNAIL_WIDTH = 480


def get_image_generator() -> ImageGenerator:
    return OpenVinoImageGenerator()


def get_description_translator() -> DescriptionTranslator:
    return image_generation.default_translator()


Generator = Annotated[ImageGenerator, Depends(get_image_generator)]
Translator = Annotated[DescriptionTranslator, Depends(get_description_translator)]


class TranslateRequest(BaseModel):
    description: str = Field(min_length=1, max_length=MAX_DESCRIPTION_CHARS)


class GenerateRequest(BaseModel):
    description: str = Field(min_length=1, max_length=MAX_DESCRIPTION_CHARS)
    format: str = DEFAULT_FORMAT
    portrait: bool = False
    variations: int = Field(1, ge=1, le=MAX_VARIATIONS)
    seed: int | None = None  # sem semente, cada clique dá imagens novas
    steps: int = DEFAULT_STEPS
    # O texto em inglês que vai ao modelo (o da tela, já editado). Vazio: gerar traduz a descrição, se `translate`.
    english: str | None = Field(None, max_length=MAX_DESCRIPTION_CHARS)
    translate: bool = True


def _order(body: GenerateRequest) -> ImageOrder:
    return ImageOrder(
        body.description,
        body.format,
        body.portrait,
        body.seed if body.seed is not None else fresh_seed(),
        body.variations,
        body.steps,
        english=body.english,
    )


def build_image_router(jobs: JobManager) -> APIRouter:
    router = APIRouter(prefix="/api/images", tags=["imagens"])

    @router.post("/translate")
    def translate_description(body: TranslateRequest, translator: Translator) -> dict:
        """A descrição em inglês, para a tela mostrar (e deixar editar) antes de gerar. Só roda no clique: cada chamada
        sem tradução guardada carrega o modelo do Ollama."""
        try:
            prepared = prepare_description(body.description, translator)
        except ImageRequestError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return {
            "english": prepared.english,
            "translated": prepared.translated,
            "model": prepared.model,
            "warning": prepared.warning,
            "from_cache": prepared.from_cache,
            "seconds": round(prepared.seconds, 1),
        }

    @router.post("/estimate")
    def estimate_generation(body: GenerateRequest, generator: Generator) -> dict:
        """Quanto a geração deve levar neste computador, antes de começar, e se falta algo para gerar."""
        try:
            time, cached = estimate(_order(body), generator)
        except ImageRequestError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        gpu = generator.has_gpu()
        return {
            "seconds": round(time.total_seconds),
            "load_seconds": round(time.load_seconds),
            "seconds_per_image": round(time.seconds_per_image),
            "images": time.images,
            "cached": cached,
            "device": "gpu" if gpu else "cpu",
            "device_label": "GPU integrada" if gpu else "CPU (sem GPU integrada)",
            "description": describe_estimate(time, gpu),
            "unavailable": unavailable_reason() if time.images else None,
        }

    @router.post("/generate")
    def generate(body: GenerateRequest, generator: Generator, translator: Translator) -> dict:
        try:
            prepared = resolve_english(body.description, body.english, body.translate, translator)
            order = with_translation(_order(body), prepared)
            time, _ = estimate(order, generator)
        except ImageRequestError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        reason = unavailable_reason() if time.images else None
        if reason:
            raise HTTPException(status_code=409, detail=reason)
        if jobs.find_running(lambda job: job.meta.get("kind") == "image"):
            raise HTTPException(
                status_code=409, detail="Já há uma geração de imagem em andamento; espere ela terminar."
            )
        job = jobs.start(
            "gerar imagem a partir de uma descrição",
            lambda job: _result_with_urls(image_job_work(job, order, None, generator)),
            meta={"kind": "image", "cancellable": True},
        )
        return {
            "job_id": job.id,
            "estimate_seconds": round(time.total_seconds),
            "english": prepared.english,
            "translation_warning": prepared.warning,
        }

    @router.get("/{key}")
    def image(key: str, thumb: bool = False) -> Response:
        """A imagem gerada (PNG inteiro) ou, com `thumb`, uma miniatura JPEG para escolher entre as variações."""
        path = find_cached(key)
        if path is None:
            raise HTTPException(status_code=404, detail="Esta imagem não está no cache.")
        if not thumb:
            return Response(
                path.read_bytes(), media_type="image/png", headers={"Cache-Control": "max-age=300"}
            )
        from PIL import Image

        with Image.open(path) as source:
            preview = source.convert("RGB")
        preview.thumbnail((THUMBNAIL_WIDTH, THUMBNAIL_WIDTH * 2))
        buffer = io.BytesIO()
        preview.save(buffer, format="JPEG", quality=88)
        return Response(buffer.getvalue(), media_type="image/jpeg", headers={"Cache-Control": "max-age=300"})

    @router.get("/{key}/metadata")
    def metadata(key: str) -> dict:
        path = find_cached(key)
        if path is None:
            raise HTTPException(status_code=404, detail="Esta imagem não está no cache.")
        return read_metadata(path)

    return router


def _result_with_urls(result: dict) -> dict:
    """O resultado do job com o endereço da miniatura e da imagem de cada uma, para a tela mostrar sem caminho de disco."""
    return {
        **result,
        "images": [
            {
                "key": item["key"],
                "seed": item["seed"],
                "from_cache": item["from_cache"],
                "thumb_url": f"/api/images/{item['key']}?thumb=true",
                "url": f"/api/images/{item['key']}",
            }
            for item in result["images"]
        ],
    }
