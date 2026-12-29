"""As contas da geração de imagem a partir de uma descrição: tamanho por formato, molde do retrato de persona, chave do
cache e estimativa de tempo.

Tudo aqui é puro (sem disco, sem openvino, sem relógio): quem desenha é o `ImageGenerator` (`media/image_generator.py`)
e quem junta as peças é `pipeline/image_generation.py`. Os números de tempo vêm do DMK-80, medidos num i5-1235U com
vídeo integrado Iris Xe e 15,7 GB de RAM, com o computador livre.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
from dataclasses import dataclass

# O FLUX.2 klein é destilado para 4 passos: mais passos não melhoram a imagem e custam o tempo todo de novo.
DEFAULT_STEPS = 4
MIN_STEPS, MAX_STEPS = 1, 12
DEFAULT_FORMAT = "9:16"
# O tempo cresce com os pixels, então nenhum formato passa de 1 megapixel: o 9:16 de 720x1280 (0,92 MP) é o que
# a persona realista usa e foi o medido.
MAX_PIXELS = 1_000_000
MULTIPLE = 16  # o autoencoder do FLUX divide a imagem em blocos: o lado precisa ser múltiplo de 16
MIN_SIDE = 256
MAX_VARIATIONS = 4
MAX_DESCRIPTION_CHARS = 1000

# O molde do retrato da persona realista (DMK-74): de frente, cintura para cima, a cabeça no terço de cima, boca
# fechada e luz uniforme, que é a foto que o ditto anima melhor e que o enquadramento de tela cheia espera. A descrição
# do usuário entra no lugar de {description}.
PORTRAIT_TEMPLATE = (
    "Photorealistic vertical portrait photograph of {description}, "
    "calm friendly neutral expression with lips closed, "
    "looking straight into the camera, head and torso facing the camera directly, "
    "framed from the waist up, the head in the upper third of the frame, "
    "wearing plain clothes with no logos or text, "
    "plain soft light beige studio background, soft even frontal lighting, no harsh shadows, "
    "sharp focus on the face, natural skin texture, 50mm lens, professional headshot photography"
)

_FORMAT_PATTERN = re.compile(r"^\s*(\d{1,3})\s*[:x]\s*(\d{1,3})\s*$")


class ImageRequestError(ValueError):
    """O pedido de imagem não faz sentido (formato, passos, descrição); a mensagem diz o que corrigir."""


def parse_format(text: str) -> tuple[int, int]:
    """`9:16` (ou `9x16`) como a razão largura:altura."""
    match = _FORMAT_PATTERN.match(text)
    if match is None or int(match.group(1)) == 0 or int(match.group(2)) == 0:
        raise ImageRequestError(f"O formato {text!r} não é uma razão como 9:16, 1:1, 4:5 ou 16:9.")
    return int(match.group(1)), int(match.group(2))


def size_for_format(text: str, max_pixels: int = MAX_PIXELS) -> tuple[int, int]:
    """Largura e altura (múltiplos de 16, no máximo `max_pixels`) mais fiéis à razão pedida; entre iguais, a maior."""
    ratio_w, ratio_h = parse_format(text)
    ratio = ratio_w / ratio_h
    best: tuple[float, int, int, int] | None = None
    for width in range(MIN_SIDE, int(math.sqrt(max_pixels * ratio)) + MULTIPLE, MULTIPLE):
        height = round(width / ratio / MULTIPLE) * MULTIPLE
        if height < MIN_SIDE or width * height > max_pixels:
            continue
        error = abs(math.log((width / height) / ratio))
        candidate = (error, -(width * height), width, height)
        if best is None or candidate < best:
            best = candidate
    if best is None:
        raise ImageRequestError(f"O formato {text!r} é extremo demais para gerar uma imagem.")
    return best[2], best[3]


def check_steps(steps: int) -> int:
    if not MIN_STEPS <= steps <= MAX_STEPS:
        raise ImageRequestError(
            f"Passos devem ficar entre {MIN_STEPS} e {MAX_STEPS} (o padrão é {DEFAULT_STEPS})."
        )
    return steps


def check_variations(count: int) -> int:
    if not 1 <= count <= MAX_VARIATIONS:
        raise ImageRequestError(f"O número de variações deve ficar entre 1 e {MAX_VARIATIONS}.")
    return count


def clean_description(description: str) -> str:
    """A descrição sem espaços sobrando; levanta se está vazia ou longa demais para o modelo."""
    text = " ".join(description.split())
    if not text:
        raise ImageRequestError("Descreva a imagem: a descrição está vazia.")
    if len(text) > MAX_DESCRIPTION_CHARS:
        raise ImageRequestError(
            f"A descrição tem {len(text)} caracteres; use no máximo {MAX_DESCRIPTION_CHARS}."
        )
    return text


def build_prompt(description: str, portrait: bool) -> str:
    """O texto que vai ao modelo: a descrição pura ou dentro do molde do retrato da persona."""
    text = clean_description(description)
    if not portrait:
        return text
    return PORTRAIT_TEMPLATE.format(description=text.rstrip(" .,;"))


@dataclass(frozen=True)
class ImageSpec:
    """Uma imagem a gerar, por inteiro: o texto final, o tamanho, a semente e os passos."""

    prompt: str
    width: int
    height: int
    seed: int
    steps: int = DEFAULT_STEPS

    @property
    def pixels(self) -> int:
        return self.width * self.height


def cache_key(spec: ImageSpec, model_id: str, revision: str, version: str) -> str:
    """A chave do cache por conteúdo: o que muda a imagem (texto final, tamanho, semente, passos, modelo, revisão e
    a versão do jeito de gerar) e nada mais, então o mesmo pedido cai sempre no mesmo arquivo."""
    payload = json.dumps(
        [spec.prompt, spec.width, spec.height, spec.seed, spec.steps, model_id, revision, version],
        ensure_ascii=False,
        separators=(",", ":"),
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:24]


def variation_seeds(seed: int, count: int) -> list[int]:
    """As sementes das variações: a primeira é a pedida e as outras seguem em sequência (reproduzíveis)."""
    return [seed + offset for offset in range(count)]


# ---------- estimativa de tempo ----------

# A GPU integrada (Iris Xe), medida em várias execuções: a carga fria compila para a GPU (de 84 a 370 s conforme o
# computador estava ocupado; a estimativa usa o pior caso) e, com o cache da compilação em disco, leva de 39 a 79 s. O custo de cada
# passo escala com os pixels: 720x1280 (0,92 MP) com 4 passos levou de 296 a 372 s por imagem e 992x992 (0,98 MP) 354 s,
# uns 82 a 101 s por megapixel e por passo. Fica em 91 s com 15% de margem, para a estimativa errar para mais e não para
# menos.
GPU_COLD_LOAD_SECONDS = 400.0
GPU_WARM_LOAD_SECONDS = 90.0
GPU_SECONDS_PER_MEGAPIXEL_STEP = 91.0 * 1.15
# Só CPU, uma medição de calibração: 512x512 (0,26 MP) com 4 passos levou 690 s (os passos a 284, 154, 122 e 130 s; a
# carga, 74 s), uns 660 s por megapixel e por passo. A CPU quase não ganha com o cache, e leva a mesma margem de 15%.
CPU_COLD_LOAD_SECONDS = 90.0
CPU_WARM_LOAD_SECONDS = 90.0
CPU_SECONDS_PER_MEGAPIXEL_STEP = 660.0 * 1.15


@dataclass(frozen=True)
class TimeEstimate:
    """Quanto a geração deve levar, aberta em carga do modelo e imagens (a tela e a CLI mostram o total)."""

    load_seconds: float
    seconds_per_image: float
    images: int

    @property
    def total_seconds(self) -> float:
        return self.load_seconds + self.seconds_per_image * self.images


def estimate_time(
    spec: ImageSpec, images: int, has_gpu: bool, compiled_before: bool, loaded_images: int = 0
) -> TimeEstimate:
    """A estimativa de gerar `images` imagens do formato de `spec` (função pura, só uma estimativa).

    `compiled_before` diz se o cache da compilação já existe (a carga cai de minutos para segundos); `loaded_images`
    são as que já saem do cache de conteúdo e não custam nada.
    """
    pending = max(images - loaded_images, 0)
    if has_gpu:
        load = GPU_WARM_LOAD_SECONDS if compiled_before else GPU_COLD_LOAD_SECONDS
        per_step = GPU_SECONDS_PER_MEGAPIXEL_STEP
    else:
        load = CPU_WARM_LOAD_SECONDS if compiled_before else CPU_COLD_LOAD_SECONDS
        per_step = CPU_SECONDS_PER_MEGAPIXEL_STEP
    per_image = per_step * spec.steps * spec.pixels / 1_000_000
    return TimeEstimate(0.0 if pending == 0 else load, per_image, pending)
