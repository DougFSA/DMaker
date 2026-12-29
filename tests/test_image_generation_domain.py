"""As contas puras da geração de imagem: tamanho por formato, molde do retrato, chave do cache e estimativa."""

from __future__ import annotations

import pytest

from dmaker.domain import image_generation as ig
from dmaker.domain.image_generation import (
    ImageRequestError,
    ImageSpec,
    build_prompt,
    cache_key,
    clean_description,
    estimate_time,
    parse_format,
    size_for_format,
    variation_seeds,
)


@pytest.mark.parametrize(
    ("format_text", "expected"),
    [("9:16", (720, 1280)), ("16:9", (1280, 720)), ("1:1", (992, 992)), ("4:5", (832, 1040))],
)
def test_the_known_formats_get_the_exact_ratio_near_one_megapixel(format_text, expected):
    assert size_for_format(format_text) == expected


@pytest.mark.parametrize("format_text", ["9:16", "16:9", "1:1", "4:5", "3:4", "2:3", "21:9", "5:4"])
def test_every_size_is_a_multiple_of_16_and_never_passes_one_megapixel(format_text):
    width, height = size_for_format(format_text)
    assert width % 16 == 0 and height % 16 == 0
    assert width * height <= ig.MAX_PIXELS
    ratio_w, ratio_h = parse_format(format_text)
    assert (
        abs(width / height - ratio_w / ratio_h) / (ratio_w / ratio_h) < 0.02
    )  # o formato pedido, sem distorcer


def test_the_format_accepts_an_x_and_spaces_and_refuses_what_is_not_a_ratio():
    assert parse_format(" 9x16 ") == (9, 16)
    for bad in ("vertical", "9:", "0:16", "9:0", ""):
        with pytest.raises(ImageRequestError, match="não é uma razão"):
            parse_format(bad)


def test_an_extreme_ratio_is_refused_with_a_message():
    with pytest.raises(ImageRequestError, match="extremo demais"):
        size_for_format("100:1")


def test_the_portrait_template_wraps_the_description_and_keeps_the_user_text_whole():
    prompt = build_prompt("loira jovem, olhos claros, rabo de cavalo.", portrait=True)
    assert (
        "loira jovem, olhos claros, rabo de cavalo," in prompt
    )  # o ponto final do usuário não duplica pontuação
    assert prompt.startswith("Photorealistic vertical portrait photograph of loira jovem")
    for rule in ("lips closed", "looking straight into the camera", "upper third", "no logos or text"):
        assert rule in prompt


def test_without_the_portrait_the_description_goes_as_it_is():
    assert build_prompt("  um   gato  na janela ", portrait=False) == "um gato na janela"


def test_an_empty_or_huge_description_is_refused():
    with pytest.raises(ImageRequestError, match="vazia"):
        clean_description("   ")
    with pytest.raises(ImageRequestError, match="no máximo"):
        clean_description("a" * (ig.MAX_DESCRIPTION_CHARS + 1))


def test_steps_and_variations_have_limits():
    assert ig.check_steps(4) == 4 and ig.check_variations(4) == 4
    for bad in (0, ig.MAX_STEPS + 1):
        with pytest.raises(ImageRequestError, match="Passos"):
            ig.check_steps(bad)
    for bad in (0, ig.MAX_VARIATIONS + 1):
        with pytest.raises(ImageRequestError, match="variações"):
            ig.check_variations(bad)


def test_the_variation_seeds_start_at_the_given_one():
    assert variation_seeds(10, 3) == [10, 11, 12]


SPEC = ImageSpec("um gato", 720, 1280, seed=1, steps=4)


def test_the_cache_key_is_stable_and_changes_with_everything_that_changes_the_image():
    base = cache_key(SPEC, "repo", "rev1", "v1")
    assert base == cache_key(SPEC, "repo", "rev1", "v1") and len(base) == 24
    variants = [
        cache_key(ImageSpec("um cão", 720, 1280, 1, 4), "repo", "rev1", "v1"),
        cache_key(ImageSpec("um gato", 1280, 720, 1, 4), "repo", "rev1", "v1"),
        cache_key(ImageSpec("um gato", 720, 1280, 2, 4), "repo", "rev1", "v1"),
        cache_key(ImageSpec("um gato", 720, 1280, 1, 8), "repo", "rev1", "v1"),
        cache_key(SPEC, "outro", "rev1", "v1"),
        cache_key(SPEC, "repo", "rev2", "v1"),
        cache_key(SPEC, "repo", "rev1", "v2"),
    ]
    assert len({base, *variants}) == 8  # nenhuma colide


def test_the_estimate_scales_with_pixels_and_steps_and_pays_the_load_once():
    small = ImageSpec("x", 512, 512, 1, 4)
    big = ImageSpec("x", 1024, 1024, 1, 4)
    one = estimate_time(big, 1, has_gpu=True, compiled_before=True)
    three = estimate_time(big, 3, has_gpu=True, compiled_before=True)
    assert one.load_seconds == ig.GPU_WARM_LOAD_SECONDS == three.load_seconds
    assert three.total_seconds == pytest.approx(one.load_seconds + 3 * one.seconds_per_image)
    assert one.seconds_per_image == pytest.approx(4 * estimate_time(small, 1, True, True).seconds_per_image)
    more_steps = ImageSpec("x", 512, 512, 1, 8)
    assert estimate_time(more_steps, 1, True, True).seconds_per_image == pytest.approx(
        2 * estimate_time(small, 1, True, True).seconds_per_image
    )


def test_the_first_load_compiles_and_costs_more_than_a_cached_one():
    cold = estimate_time(SPEC, 1, has_gpu=True, compiled_before=False)
    warm = estimate_time(SPEC, 1, has_gpu=True, compiled_before=True)
    assert cold.load_seconds == ig.GPU_COLD_LOAD_SECONDS > warm.load_seconds


def test_the_gpu_estimate_errs_above_the_measured_time_for_the_vertical_portrait():
    # medido: 299 a 372 s por imagem de 720x1280 com 4 passos; a estimativa tem que ficar acima do pior caso
    assert estimate_time(SPEC, 1, True, True).seconds_per_image > 372


def test_without_a_gpu_the_image_is_much_slower():
    gpu = estimate_time(SPEC, 1, True, True).seconds_per_image
    cpu = estimate_time(SPEC, 1, False, True).seconds_per_image
    assert cpu > gpu


def test_what_comes_from_the_cache_costs_nothing_and_skips_the_load():
    done = estimate_time(SPEC, 2, True, True, loaded_images=2)
    assert done.images == 0 and done.total_seconds == 0
    partial = estimate_time(SPEC, 3, True, True, loaded_images=1)
    assert partial.images == 2 and partial.load_seconds > 0
