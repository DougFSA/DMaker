"""O serviço de geração de imagem: cache por conteúdo, metadados de IA, estimativa, o que falta e o registro do modelo."""

from __future__ import annotations

from pathlib import Path

import pytest

from dmaker import config
from dmaker.domain.image_generation import ImageRequestError
from dmaker.domain.models import REGISTRY, find_model
from dmaker.media import image_models
from dmaker.media.image_generator import ImageGenerationError
from dmaker.pipeline import image_generation as service
from dmaker.pipeline.image_generation import ImageOrder, generate_images, plan_specs, read_metadata
from dmaker.pipeline.jobs import JobManager

from .image_fakes import FakeGenerator


def run(order: ImageOrder, generator: FakeGenerator | None = None, **hooks):
    return generate_images(order, generator or FakeGenerator(), **hooks)


def test_the_plan_has_one_spec_per_variation_with_the_final_prompt_and_size():
    specs = plan_specs(ImageOrder("loira jovem", "9:16", portrait=True, seed=10, variations=3))
    assert [spec.seed for spec in specs] == [10, 11, 12]
    assert all((spec.width, spec.height) == (720, 1280) for spec in specs)
    assert specs[0].prompt.startswith("Photorealistic vertical portrait photograph of loira jovem")


def test_a_bad_order_is_refused_before_anything_runs():
    with pytest.raises(ImageRequestError):
        plan_specs(ImageOrder("", "9:16"))
    with pytest.raises(ImageRequestError):
        plan_specs(ImageOrder("gato", "vertical"))
    with pytest.raises(ImageRequestError):
        plan_specs(ImageOrder("gato", variations=9))


def test_each_variation_is_generated_stored_and_marked_as_ai():
    generator = FakeGenerator()
    log: list[str] = []
    images = run(ImageOrder("um gato", variations=2, seed=7), generator, log=log.append)
    assert [image.seed for image in images] == [7, 8] and not any(image.from_cache for image in images)
    assert len(generator.jobs) == 1 and generator.jobs[0].seeds == (7, 8)  # o modelo carrega uma vez só
    for image in images:
        assert image.path.parent == config.IMAGES_DIR and image.path.is_file()
        meta = read_metadata(image.path)
        assert meta["ai_generated"] == "true" and "inteligência artificial" in meta["ai_notice"]
        assert meta["model"] == image_models.REPO and meta["model_revision"] == image_models.REVISION
        assert meta["seed"] == str(image.seed) and meta["steps"] == "4" and meta["description"] == "um gato"
        assert meta["prompt"] == "um gato"
    assert any("2 imagem(ns)" in line for line in log) and any("imagem 2 de 2 pronta" in line for line in log)


def test_the_same_order_comes_back_from_the_cache_without_running_the_generator_again():
    first = run(ImageOrder("um gato", seed=3))
    generator = FakeGenerator()
    again = run(ImageOrder("um gato", seed=3), generator)
    assert generator.jobs == [] and again[0].from_cache and again[0].path == first[0].path
    assert again[0].key == first[0].key


def test_only_the_missing_variations_are_generated():
    run(ImageOrder("um gato", seed=1, variations=1))
    generator = FakeGenerator()
    images = run(ImageOrder("um gato", seed=1, variations=3), generator)
    assert generator.jobs[0].seeds == (2, 3)
    assert [image.from_cache for image in images] == [True, False, False]


def test_anything_that_changes_the_image_changes_the_file():
    base = run(ImageOrder("um gato", seed=1))[0].key
    assert run(ImageOrder("um cão", seed=1))[0].key != base
    assert run(ImageOrder("um gato", seed=2))[0].key != base
    assert run(ImageOrder("um gato", "1:1", seed=1))[0].key != base
    assert run(ImageOrder("um gato", seed=1, steps=5))[0].key != base
    assert run(ImageOrder("um gato", seed=1, portrait=True))[0].key != base


def test_the_progress_reaches_one_and_counts_only_what_is_generated():
    fractions: list[float] = []
    run(ImageOrder("um gato", variations=2), on_progress=fractions.append)
    assert fractions[0] == pytest.approx(1 / 8) and fractions[-1] == 1.0
    assert fractions == sorted(fractions)
    fractions.clear()
    run(ImageOrder("um gato", variations=2), on_progress=fractions.append)  # tudo no cache
    assert fractions == [1.0]


def test_a_failure_in_the_generator_keeps_what_was_already_finished_in_the_cache():
    with pytest.raises(ImageGenerationError, match="a GPU parou"):
        run(ImageOrder("um gato", seed=1, variations=3), FakeGenerator(fail_after=1))
    generator = FakeGenerator()
    images = run(ImageOrder("um gato", seed=1, variations=3), generator)
    assert [image.from_cache for image in images] == [True, False, False]


def test_a_generator_that_returns_fewer_images_is_an_error():
    class Short(FakeGenerator):
        def generate(self, job, on_progress, log, warn):
            yield from list(super().generate(job, on_progress, log, warn))[:1]

    with pytest.raises(ImageGenerationError, match="1 de 2"):
        run(ImageOrder("um gato", variations=2), Short())


def test_the_png_is_replaced_atomically_and_no_partial_file_is_left():
    run(ImageOrder("um gato"))
    assert list(config.IMAGES_DIR.glob("*.part")) == []


def test_a_key_from_outside_never_reaches_the_disk():
    assert service.find_cached("../../etc/passwd") is None
    assert service.find_cached("a" * 24) is None  # forma de chave certa, mas nada gerado com ela
    assert service.find_cached("Z" * 24) is None


def test_the_estimate_counts_what_is_already_in_the_cache():
    generator = FakeGenerator(gpu=True, compiled=True)
    time, cached = service.estimate(ImageOrder("um gato", variations=2), generator)
    assert cached == 0 and time.images == 2 and time.load_seconds > 0
    run(ImageOrder("um gato", variations=2), generator)
    time, cached = service.estimate(ImageOrder("um gato", variations=2), generator)
    assert cached == 2 and time.images == 0 and time.total_seconds == 0
    assert "já estão no cache" in service.describe_estimate(time, True)


def test_the_estimate_text_says_where_and_how_long():
    order = ImageOrder("um gato")
    gpu_time, _ = service.estimate(order, FakeGenerator(gpu=True, compiled=False))
    text = service.describe_estimate(gpu_time, True)
    assert "GPU integrada" in text and "para carregar o modelo" in text
    cpu_time, _ = service.estimate(order, FakeGenerator(gpu=False))
    assert "CPU" in service.describe_estimate(cpu_time, False)
    assert cpu_time.total_seconds > gpu_time.total_seconds


# ---------- o que falta no computador ----------


def test_without_the_packages_the_message_names_them_and_the_command(monkeypatch):
    monkeypatch.setattr(service, "missing_packages", lambda: ["openvino_genai"])
    reason = service.unavailable_reason(config.MODELS_DIR)
    assert reason is not None and "openvino_genai" in reason and "pip install -e .[imagem]" in reason
    assert "Traceback" not in reason


def test_without_the_model_the_message_gives_the_download_command(monkeypatch, tmp_path):
    monkeypatch.setattr(service, "missing_packages", lambda: [])
    reason = service.unavailable_reason(tmp_path / "pasta-vazia")
    assert reason is not None and "dmaker models download gerador-imagem" in reason and "4,4 GB" in reason


def test_ready_when_the_packages_and_the_model_are_there(monkeypatch, tmp_path):
    monkeypatch.setattr(service, "missing_packages", lambda: [])
    monkeypatch.setattr(service, "missing_files", lambda _: [])
    assert service.unavailable_reason(tmp_path) is None


def test_the_real_generator_refuses_with_the_message_when_something_is_missing(monkeypatch, tmp_path):
    """Sem gerador injetado, o serviço confere o extra e o modelo antes de abrir qualquer subprocesso."""
    monkeypatch.setattr(config, "MODELS_DIR", tmp_path / "pasta-vazia")
    monkeypatch.setattr(service, "missing_packages", lambda: [])
    with pytest.raises(ImageGenerationError, match="dmaker models download gerador-imagem"):
        generate_images(ImageOrder("um gato"))


def test_a_cached_image_needs_neither_the_model_nor_the_packages(monkeypatch, tmp_path):
    run(ImageOrder("um gato"))
    monkeypatch.setattr(config, "MODELS_DIR", tmp_path / "pasta-vazia")
    monkeypatch.setattr(service, "missing_packages", lambda: ["openvino_genai"])
    assert generate_images(ImageOrder("um gato"))[0].from_cache


def test_the_doctor_line_covers_the_four_states(monkeypatch, tmp_path):
    monkeypatch.setattr(service, "missing_packages", lambda: ["openvino_genai", "PIL"])
    assert "faltam os pacotes openvino_genai, PIL" in service.doctor_line(models_dir=tmp_path)
    monkeypatch.setattr(service, "missing_packages", lambda: [])
    assert "modelo não baixado (dmaker models download gerador-imagem)" in service.doctor_line(
        models_dir=tmp_path
    )
    monkeypatch.setattr(service, "missing_files", lambda _: [])
    monkeypatch.setattr(service, "total_memory_gb", lambda: 15.7)
    assert service.doctor_line(FakeGenerator(gpu=True), tmp_path) == (
        "gerador de imagem (opcional): pronto, com GPU integrada (OpenVINO), 16 GB de RAM"
    )
    assert "sem GPU integrada: só CPU, bem mais lento" in service.doctor_line(
        FakeGenerator(gpu=False), tmp_path
    )


# ---------- exportar e job ----------


def test_export_copies_the_image_to_a_folder_with_a_name_from_the_seed_and_the_key(tmp_path):
    image = run(ImageOrder("um gato", seed=4))[0]
    destination = service.export_image(image, tmp_path / "saida")
    assert destination.name == f"imagem-4-{image.key[:8]}.png"
    assert destination.read_bytes() == image.path.read_bytes()


def test_the_job_reports_progress_and_returns_plain_data_with_the_copy_path(tmp_path):
    jobs = JobManager()
    generator = FakeGenerator()
    job = jobs.start(
        "gerar",
        lambda job: service.image_job_work(job, ImageOrder("um gato", variations=2), tmp_path, generator),
        meta={"cancellable": True},
    )
    jobs.wait(job, 30)
    assert job.status == "done", job.error
    assert job.result["ai_generated"] is True and job.result["model"] == image_models.REPO
    assert [item["seed"] for item in job.result["images"]] == [1, 2]
    assert all(
        Path(item["path"]).parent == tmp_path and Path(item["path"]).is_file()
        for item in job.result["images"]
    )
    assert job.progress["percent"] == 100


def test_cancelling_a_job_stops_the_generator_and_ends_as_cancelled(tmp_path):
    class Slow(FakeGenerator):
        def generate(self, job, on_progress, log, warn):
            self.cancel()
            raise ImageGenerationError("A geração foi cancelada.")
            yield b""  # pragma: no cover

    jobs = JobManager()
    generator = Slow()

    def work(job):
        job.cancel()
        return service.image_job_work(job, ImageOrder("um gato"), None, generator)

    job = jobs.start("gerar", work, meta={"cancellable": True})
    jobs.wait(job, 30)
    assert job.status == "cancelled" and generator.cancelled


# ---------- o registro de modelos ----------


def test_the_image_model_is_in_the_registry_with_the_pinned_revision_and_the_license():
    spec = find_model("gerador-imagem")
    assert spec is not None
    assert spec.paths == (image_models.MODEL_FOLDER,) and spec.expected_size == image_models.EXPECTED_SIZE
    assert "Apache-2.0" in spec.license and spec.fetch.endswith(":fetch_gerador_imagem")
    assert any("persona realista" in item for item in spec.required_by)
    assert sum(1 for model in REGISTRY if model.id == "gerador-imagem") == 1


def test_the_fetcher_downloads_the_pinned_revision_into_the_model_folder(monkeypatch, tmp_path):
    from dmaker.pipeline.model_fetchers import fetch_gerador_imagem, resolve_fetcher

    calls: list[dict] = []

    def fake_snapshot_download(**kwargs):
        calls.append(kwargs)

    import huggingface_hub

    monkeypatch.setattr(huggingface_hub, "snapshot_download", fake_snapshot_download)
    assert resolve_fetcher("dmaker.pipeline.model_fetchers:fetch_gerador_imagem") is fetch_gerador_imagem
    fetch_gerador_imagem(tmp_path, "")
    assert calls == [
        {
            "repo_id": image_models.REPO,
            "revision": image_models.REVISION,
            "local_dir": str(tmp_path / image_models.MODEL_FOLDER),
        }
    ]


# ---------- pacotes, instalador e licenças ----------


def test_the_extra_pins_the_three_openvino_packages_to_the_same_release_without_telemetry():
    import tomllib

    pyproject = tomllib.loads((config.ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    extras = pyproject["project"]["optional-dependencies"]
    assert sorted(extras["imagem"]) == [
        "openvino-genai>=2026.5",
        "openvino-tokenizers>=2026.5",
        "openvino>=2026.5",
    ]
    assert "openvino>=2026.5" in extras["persona-realista"]  # o mesmo OpenVINO serve aos dois extras
    assert not any("telemetry" in item for group in extras.values() for item in group)


def test_the_installer_never_carries_the_image_model_or_its_extra():
    from dmaker.release import manifest, platforms

    assert image_models.MODEL_ID not in manifest.default_model_ids()
    assert "imagem" not in platforms.PACKAGE_EXTRAS


def test_the_licenses_name_the_image_model_and_its_text_encoder():
    from dmaker.release import licenses

    text = " ".join(f"{item.name} {item.license} {item.source}" for item in licenses.COMMON_ITEMS)
    assert "FLUX.2 klein 4B" in text and "Qwen3" in text and image_models.REVISION in text
    flux = next(item for item in licenses.COMMON_ITEMS if "FLUX.2" in item.name)
    assert flux.license == "Apache-2.0" and flux.redistributable and not flux.non_commercial


# ---------- a tradução da descrição (DMK-81) ----------

DESCRIPTION = "loira jovem, olhos claros, rabo de cavalo"
ENGLISH = "a young blonde woman with light eyes and a ponytail"


def test_the_plan_puts_the_english_in_the_template_and_keeps_the_original_for_the_metadata():
    from .image_fakes import FakeGenerator

    order = ImageOrder(DESCRIPTION, portrait=True, english=ENGLISH, translator="gemma3:4b")
    assert plan_specs(order)[0].prompt.startswith(f"Photorealistic vertical portrait photograph of {ENGLISH}")
    assert plan_specs(ImageOrder(DESCRIPTION, english="  "))[0].prompt == DESCRIPTION
    generator = FakeGenerator()
    path = generate_images(order, generator)[0].path
    meta = read_metadata(path)
    assert meta["description"] == DESCRIPTION and meta["description_en"] == ENGLISH
    assert (
        meta["translator"] == "gemma3:4b" and ENGLISH in meta["prompt"] and DESCRIPTION not in meta["prompt"]
    )


def test_an_english_without_a_translator_is_marked_as_manual_and_no_translation_leaves_no_extra_fields():
    spec = plan_specs(ImageOrder(DESCRIPTION, english=ENGLISH))[0]
    assert service.png_metadata(spec, DESCRIPTION, ENGLISH)["translator"] == "manual"
    plain = service.png_metadata(plan_specs(ImageOrder(DESCRIPTION))[0], DESCRIPTION)
    assert "description_en" not in plain and "translator" not in plain


def test_the_image_cache_key_follows_the_final_prompt():
    translated = plan_specs(ImageOrder(DESCRIPTION, english=ENGLISH))[0]
    same_text = plan_specs(ImageOrder("outro texto", english=ENGLISH))[0]
    original = plan_specs(ImageOrder(DESCRIPTION))[0]
    assert service.key_of(translated) == service.key_of(same_text) != service.key_of(original)


def test_preparing_translates_stores_and_the_second_time_does_not_call_the_model():
    from .image_fakes import FakeTranslator

    translator = FakeTranslator(english=ENGLISH)
    first = service.prepare_description("  " + DESCRIPTION + " ", translator)
    assert (first.original, first.english, first.model) == (DESCRIPTION, ENGLISH, "gemma3:4b")
    assert first.warning is None and not first.from_cache and first.translated
    assert (config.IMAGES_DIR / "traducoes").is_dir()
    again = service.prepare_description(DESCRIPTION, translator)
    assert again.english == ENGLISH and again.from_cache and translator.received == [DESCRIPTION]
    assert translator.checks == 1  # o cache nem pergunta se o Ollama está no ar


def test_a_stored_translation_is_found_even_with_ollama_down():
    from .image_fakes import FakeTranslator

    service.prepare_description(DESCRIPTION, FakeTranslator(english=ENGLISH))
    down = FakeTranslator(check_error="o Ollama não respondeu")
    prepared = service.prepare_description(DESCRIPTION, down)
    assert prepared.english == ENGLISH and prepared.warning is None and down.checks == 0


def test_the_translation_is_keyed_by_the_model():
    from .image_fakes import FakeTranslator

    service.prepare_description(DESCRIPTION, FakeTranslator("gemma3:4b", ENGLISH))
    other = FakeTranslator("outro:3b", "a blonde girl")
    assert service.prepare_description(DESCRIPTION, other).english == "a blonde girl"


def test_english_text_and_translate_false_skip_the_model():
    from .image_fakes import FakeTranslator

    translator = FakeTranslator()
    already = service.prepare_description(ENGLISH, translator)
    assert already.english is None and already.warning is None and not already.translated
    skipped = service.prepare_description(DESCRIPTION, translator, translate=False)
    assert skipped.english is None and skipped.original == DESCRIPTION
    assert translator.checks == 0 and translator.received == []


def test_when_it_cannot_translate_it_warns_in_portuguese_and_does_not_raise():
    from dmaker.text.translate import TranslationError

    from .image_fakes import FakeTranslator

    down = service.prepare_description(DESCRIPTION, FakeTranslator(check_error="o Ollama não respondeu"))
    assert down.english is None and not down.translated
    assert down.warning.startswith("Não deu para traduzir a descrição (o Ollama não respondeu).")
    assert "cabelo" in down.warning and "texto em português" in down.warning

    class Breaks(FakeTranslator):
        def translate(self, description):
            raise TranslationError("resposta inválida")

    assert "resposta inválida" in service.prepare_description(DESCRIPTION, Breaks()).warning

    class Disk(FakeTranslator):
        def translate(self, description):
            raise OSError("rede caiu")

    assert "rede caiu" in service.prepare_description(DESCRIPTION, Disk()).warning
    assert not (config.IMAGES_DIR / "traducoes").exists()  # falha não guarda nada


def test_a_damaged_stored_translation_counts_as_missing():
    from dmaker.domain.image_translation import translation_key

    from .image_fakes import FakeTranslator

    folder = config.IMAGES_DIR / "traducoes"
    folder.mkdir(parents=True)
    (folder / f"{translation_key(DESCRIPTION, 'gemma3:4b')}.json").write_text("{quebrado", encoding="utf-8")
    prepared = service.prepare_description(DESCRIPTION, FakeTranslator(english=ENGLISH))
    assert prepared.english == ENGLISH and not prepared.from_cache


def test_resolve_english_gives_priority_to_the_text_the_caller_sent():
    from .image_fakes import FakeTranslator

    translator = FakeTranslator()
    sent = service.resolve_english(DESCRIPTION, "  a blonde   woman ", True, translator)
    assert (sent.english, sent.model) == ("a blonde woman", "manual") and translator.checks == 0
    off = service.resolve_english(DESCRIPTION, None, False, translator)
    assert off.english is None and off.original == DESCRIPTION
    via = service.resolve_english(DESCRIPTION, "", True, FakeTranslator(english=ENGLISH))
    assert via.english == ENGLISH
    with pytest.raises(ImageRequestError):
        service.resolve_english("", None, True, translator)
    with pytest.raises(ImageRequestError):
        service.resolve_english(DESCRIPTION, "x" * 1001, True, translator)


def test_with_translation_only_records_the_model_when_something_was_translated():
    order = ImageOrder(DESCRIPTION)
    translated = service.with_translation(
        order, service.PreparedDescription(DESCRIPTION, ENGLISH, "gemma3:4b")
    )
    assert (translated.english, translated.translator) == (ENGLISH, "gemma3:4b")
    failed = service.with_translation(
        order, service.PreparedDescription(DESCRIPTION, None, "gemma3:4b", "aviso")
    )
    assert (failed.english, failed.translator) == (None, None)


def test_the_doctor_line_says_ready_ollama_down_or_missing_model():
    from dmaker.text.image_description import OllamaDescriptionTranslator

    from .image_fakes import FakeTranslator

    assert service.translation_doctor_line(FakeTranslator()) == (
        "tradução da descrição da imagem (opcional): pronta, modelo gemma3:4b"
    )

    class Chat:
        base_url = "http://x"

        def __init__(self, alive, installed):
            self.alive, self.installed = alive, installed

        def is_alive(self):
            return self.alive

        def has_model(self):
            return self.installed

    down = service.translation_doctor_line(OllamaDescriptionTranslator("gemma3:4b", Chat(False, False)))
    assert "o Ollama não respondeu em http://x" in down and "a imagem sai com o texto como veio" in down
    missing = service.translation_doctor_line(OllamaDescriptionTranslator("gemma3:4b", Chat(True, False)))
    assert "ollama pull gemma3:4b" in missing
