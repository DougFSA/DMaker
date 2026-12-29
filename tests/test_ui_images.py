"""Rotas /api/images (estimativa, geração como job, miniaturas) e a persona realista criada a partir da imagem gerada."""

from __future__ import annotations

import io
import time

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from dmaker.persona.library import PersonaLibrary
from dmaker.pipeline import image_generation as service
from dmaker.ui import image_routes, server
from dmaker.ui.image_routes import get_image_generator
from dmaker.ui.persona_routes import get_persona_library

from .image_fakes import FakeGenerator


@pytest.fixture
def generator() -> FakeGenerator:
    return FakeGenerator()


@pytest.fixture
def client(generator, tmp_path, monkeypatch):
    monkeypatch.setattr(service, "unavailable_reason", lambda models_dir=None: None)
    from dmaker.ui import image_routes

    monkeypatch.setattr(image_routes, "unavailable_reason", lambda models_dir=None: None)
    library = PersonaLibrary(root=tmp_path / "personas", presets_root=tmp_path / "prontas")
    server.app.dependency_overrides[get_image_generator] = lambda: generator
    server.app.dependency_overrides[get_persona_library] = lambda: library
    with TestClient(server.app) as c:
        yield c
    server.app.dependency_overrides.pop(get_image_generator, None)
    server.app.dependency_overrides.pop(get_persona_library, None)


def wait_for(client, job_id: str, timeout: float = 30) -> dict:
    deadline = time.time() + timeout
    while time.time() < deadline:
        job = client.get(f"/api/jobs/{job_id}").json()
        if job["status"] != "running":
            return job
        time.sleep(0.05)
    raise AssertionError("o job não terminou")


BODY = {
    "description": "loira jovem, olhos claros, rabo de cavalo",
    "portrait": True,
    "variations": 2,
    "seed": 3,
}


def test_the_estimate_comes_before_the_job_with_the_device_and_what_is_cached(client, generator):
    answer = client.post("/api/images/estimate", json=BODY).json()
    assert answer["device"] == "gpu" and answer["images"] == 2 and answer["cached"] == 0
    assert answer["seconds"] == answer["load_seconds"] + 2 * answer["seconds_per_image"]
    assert answer["unavailable"] is None and "estimativa de" in answer["description"]
    generator.gpu = False
    assert client.post("/api/images/estimate", json=BODY).json()["device_label"].startswith("CPU")


def test_the_estimate_reports_what_is_missing_so_the_screen_can_say_it_before_the_click(client, monkeypatch):
    monkeypatch.setattr(service, "unavailable_reason", lambda models_dir=None: "O modelo não foi baixado.")
    from dmaker.ui import image_routes

    monkeypatch.setattr(
        image_routes, "unavailable_reason", lambda models_dir=None: "O modelo não foi baixado."
    )
    assert client.post("/api/images/estimate", json=BODY).json()["unavailable"] == "O modelo não foi baixado."


def test_a_bad_request_is_a_400_with_the_message(client):
    response = client.post("/api/images/estimate", json={**BODY, "format": "vertical"})
    assert response.status_code == 400 and "não é uma razão" in response.json()["detail"]
    assert client.post("/api/images/generate", json={**BODY, "format": "vertical"}).status_code == 400
    assert client.post("/api/images/generate", json={**BODY, "variations": 9}).status_code == 422


def test_generating_is_a_job_that_returns_thumbnails_and_never_a_disk_path(client, generator):
    started = client.post("/api/images/generate", json=BODY).json()
    assert started["estimate_seconds"] > 0
    job = wait_for(client, started["job_id"])
    assert job["status"] == "done", job
    result = client.get(f"/api/jobs/{started['job_id']}").json()["result"]
    assert [item["seed"] for item in result["images"]] == [3, 4] and result["ai_generated"] is True
    for item in result["images"]:
        assert item["thumb_url"] == f"/api/images/{item['key']}?thumb=true" and "path" not in item
        thumb = client.get(item["thumb_url"])
        assert thumb.headers["content-type"] == "image/jpeg"
        assert client.get(item["url"]).headers["content-type"] == "image/png"
        meta = client.get(f"/api/images/{item['key']}/metadata").json()
        assert meta["ai_generated"] == "true" and meta["seed"] == str(item["seed"])
    assert generator.jobs[0].seeds == (3, 4)


def test_without_a_seed_each_click_gives_new_images(client, generator):
    body = {k: v for k, v in BODY.items() if k != "seed"}
    first = wait_for(client, client.post("/api/images/generate", json=body).json()["job_id"])
    second = wait_for(client, client.post("/api/images/generate", json=body).json()["job_id"])
    assert first["status"] == second["status"] == "done"
    assert generator.jobs[0].seeds != generator.jobs[1].seeds


def test_a_second_generation_while_one_runs_is_refused(client, generator, monkeypatch):
    import threading

    gate = threading.Event()
    real = generator.generate

    def slow(job, on_progress, log, warn):
        gate.wait(10)
        yield from real(job, on_progress, log, warn)

    generator.generate = slow
    started = client.post("/api/images/generate", json={**BODY, "variations": 1}).json()
    refused = client.post("/api/images/generate", json={**BODY, "variations": 1, "seed": 99})
    assert refused.status_code == 409 and "em andamento" in refused.json()["detail"]
    gate.set()
    assert wait_for(client, started["job_id"])["status"] == "done"


def test_a_generation_without_the_model_is_a_409_with_the_command_and_no_job(client, monkeypatch):
    from dmaker.ui import image_routes

    monkeypatch.setattr(
        image_routes,
        "unavailable_reason",
        lambda models_dir=None: "Baixe com `dmaker models download gerador-imagem`.",
    )
    refused = client.post("/api/images/generate", json=BODY)
    assert refused.status_code == 409 and "dmaker models download gerador-imagem" in refused.json()["detail"]


def test_an_unknown_or_forged_key_is_a_404(client):
    assert client.get("/api/images/" + "a" * 24).status_code == 404
    assert client.get("/api/images/..%2F..%2Fsegredo").status_code == 404
    assert client.get("/api/images/" + "a" * 24 + "/metadata").status_code == 404


def test_the_chosen_image_becomes_the_photo_of_a_new_realistic_persona(client, generator):
    job_id = client.post("/api/images/generate", json={**BODY, "variations": 1}).json()["job_id"]
    wait_for(client, job_id)
    key = client.get(f"/api/jobs/{job_id}").json()["result"]["images"][0]["key"]
    big = service.cached_path(key)
    Image.new("RGB", (720, 1280), (190, 150, 120)).save(
        big
    )  # o PNG de mentira é pequeno: a persona pede 512 px

    created = client.post("/api/personas/realistic/from-image", json={"name": "Clara", "image": key})
    assert created.status_code == 200, created.text
    body = created.json()
    assert body["kind"] == "realistic" and body["appearance"]["photo"] == "foto.png"
    assert body["photo_url"] == "/api/personas/clara/photo"
    thumbnail = client.get(body["photo_url"])
    assert Image.open(io.BytesIO(thumbnail.content)).size == (320, 569)


def test_the_persona_photo_keeps_the_ai_marks(client, generator, tmp_path):
    job_id = client.post("/api/images/generate", json={**BODY, "variations": 1}).json()["job_id"]
    wait_for(client, job_id)
    key = client.get(f"/api/jobs/{job_id}").json()["result"]["images"][0]["key"]
    path = service.cached_path(key)
    from PIL import PngImagePlugin

    info = PngImagePlugin.PngInfo()
    for name, value in service.read_metadata(path).items():
        info.add_text(name, value)
    Image.new("RGB", (720, 1280), (190, 150, 120)).save(path, format="PNG", pnginfo=info)
    assert (
        client.post("/api/personas/realistic/from-image", json={"name": "Clara", "image": key}).status_code
        == 200
    )
    photo = tmp_path / "personas" / "clara" / "foto.png"
    assert (
        service.read_metadata(photo)["ai_generated"] == "true"
    )  # a foto da persona continua dizendo que é de IA


def test_a_persona_from_an_image_that_is_not_in_the_cache_is_a_404_and_creates_nothing(client):
    refused = client.post("/api/personas/realistic/from-image", json={"name": "Clara", "image": "b" * 24})
    assert refused.status_code == 404
    assert client.get("/api/personas").json()["personas"] == []


def test_a_generated_image_too_small_for_a_persona_is_refused_with_the_server_message(client, generator):
    job_id = client.post("/api/images/generate", json={**BODY, "variations": 1}).json()["job_id"]
    wait_for(client, job_id)
    key = client.get(f"/api/jobs/{job_id}").json()["result"]["images"][0]["key"]
    refused = client.post("/api/personas/realistic/from-image", json={"name": "Pequena", "image": key})
    assert refused.status_code == 400 and "512" in refused.json()["detail"]


# ---------- a tradução da descrição (DMK-81) ----------


@pytest.fixture
def translator():
    from .image_fakes import FakeTranslator

    fake_translator = FakeTranslator(english="a young blonde woman with light eyes and a ponytail")
    server.app.dependency_overrides[image_routes.get_description_translator] = lambda: fake_translator
    yield fake_translator
    server.app.dependency_overrides.pop(image_routes.get_description_translator, None)


def test_translate_returns_the_english_the_model_and_whether_it_came_from_the_cache(client, translator):
    first = client.post("/api/images/translate", json={"description": BODY["description"]}).json()
    assert first["english"] == translator.english and first["translated"] is True
    assert first["model"] == "gemma3:4b" and first["warning"] is None and first["from_cache"] is False
    again = client.post("/api/images/translate", json={"description": BODY["description"]}).json()
    assert again["from_cache"] is True and translator.received == [BODY["description"]]


def test_translate_of_english_text_returns_null_and_no_warning(client, translator):
    answer = client.post("/api/images/translate", json={"description": "a young woman with blue eyes"}).json()
    assert answer["english"] is None and answer["translated"] is False and answer["warning"] is None
    assert translator.received == []


def test_translate_without_ollama_is_a_200_with_the_warning_and_a_bad_text_is_400_or_422(client):
    answer = client.post("/api/images/translate", json={"description": BODY["description"]})
    assert answer.status_code == 200
    assert answer.json()["english"] is None and "Não deu para traduzir" in answer.json()["warning"]
    assert client.post("/api/images/translate", json={"description": ""}).status_code == 422
    assert client.post("/api/images/translate", json={"description": "x" * 1001}).status_code == 422
    assert client.post("/api/images/translate", json={"description": "   "}).status_code == 400


def test_the_estimate_never_calls_the_translator(client, translator):
    client.post("/api/images/estimate", json=BODY)
    assert translator.checks == 0 and translator.received == []


def test_generate_uses_the_english_from_the_screen_as_it_is_and_marks_it_manual(
    client, generator, translator
):
    body = {**BODY, "variations": 1, "english": "a blonde woman with light blue eyes"}
    started = client.post("/api/images/generate", json=body).json()
    assert (
        started["english"] == "a blonde woman with light blue eyes" and started["translation_warning"] is None
    )
    job = wait_for(client, started["job_id"])
    assert job["status"] == "done", job
    assert generator.jobs[0].prompt.startswith(
        "Photorealistic vertical portrait photograph of a blonde woman with light blue eyes,"
    )
    key = client.get(f"/api/jobs/{started['job_id']}").json()["result"]["images"][0]["key"]
    meta = client.get(f"/api/images/{key}/metadata").json()
    assert meta["description"] == BODY["description"] and meta["translator"] == "manual"
    assert "light blue eyes" in meta["prompt"] and translator.checks == 0


def test_generate_without_english_translates_on_the_server_like_the_cli(client, generator, translator):
    started = client.post("/api/images/generate", json={**BODY, "variations": 1}).json()
    assert started["english"] == translator.english
    assert wait_for(client, started["job_id"])["status"] == "done"
    assert translator.english in generator.jobs[0].prompt


def test_generate_with_translate_false_sends_the_description_and_never_touches_the_translator(
    client, generator, translator
):
    started = client.post("/api/images/generate", json={**BODY, "variations": 1, "translate": False}).json()
    assert started["english"] is None and started["translation_warning"] is None
    wait_for(client, started["job_id"])
    assert BODY["description"] in generator.jobs[0].prompt and translator.checks == 0


def test_generate_without_the_translator_warns_and_still_generates(client, generator):
    started = client.post("/api/images/generate", json={**BODY, "variations": 1}).json()
    assert started["english"] is None and "Não deu para traduzir" in started["translation_warning"]
    assert wait_for(client, started["job_id"])["status"] == "done"
    assert BODY["description"] in generator.jobs[0].prompt


def test_an_english_text_over_the_limit_is_a_422(client):
    assert client.post("/api/images/generate", json={**BODY, "english": "x" * 1001}).status_code == 422
