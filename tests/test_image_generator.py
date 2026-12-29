"""O gerador de imagem: o protocolo de linhas do worker, os argumentos e o subprocesso (com um worker de mentira)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

from dmaker import config
from dmaker.media import image_generator, image_models, image_worker
from dmaker.media.image_generator import (
    ImageGenerationError,
    ImageJob,
    ImageProgress,
    OpenVinoImageGenerator,
    WorkerEvent,
    low_memory_warning,
    parse_event,
)
from dmaker.media.image_worker import WorkerArguments, parse_arguments, pipeline_options


def test_the_worker_arguments_survive_the_command_line_even_with_a_dash_and_accents():
    arguments = WorkerArguments(
        model=Path("m"),
        cache_dir=Path("c"),
        cache_mode="OPTIMIZE_SIZE",
        device="CPU",
        images_dir=Path("q"),
        prompt="-loira jovem, olhos claros --rabo de cavalo",
        width=720,
        height=1280,
        steps=4,
        seeds=(1, 2, 3),
    )
    assert parse_arguments(arguments.to_command()) == arguments
    assert image_generator.worker_command(arguments)[1:3] == ["-m", "dmaker.media.image_worker"]


def test_the_cache_mode_is_only_passed_when_it_is_set():
    base = dict(
        model=Path("m"),
        cache_dir=Path("c"),
        images_dir=Path("q"),
        prompt="x",
        width=64,
        height=64,
        steps=4,
        seeds=(1,),
    )
    assert pipeline_options(WorkerArguments(cache_mode="", device="", **base)) == {"CACHE_DIR": "c"}
    assert pipeline_options(WorkerArguments(cache_mode="OPTIMIZE_SIZE", device="", **base)) == {
        "CACHE_DIR": "c",
        "CACHE_MODE": "OPTIMIZE_SIZE",
    }


def test_the_worker_lines_become_events_and_the_library_noise_is_ignored():
    assert parse_event("ETAPA carregando o modelo\n") == WorkerEvent("ETAPA", "carregando o modelo")
    assert parse_event("DISPOSITIVO OpenVINO em GPU integrada (f16)").kind == "DISPOSITIVO"
    assert parse_event("PASSO 2 3 4 4").progress == ImageProgress(2, 3, 4, 4)
    assert parse_event("IMAGEM 1 2 C:/pasta com espaço/001.png") == WorkerEvent(
        "IMAGEM", text="1", path="C:/pasta com espaço/001.png"
    )
    assert parse_event("PRONTO 2 612.3").text == "2 imagens em 612.3 s"
    assert parse_event("ERRO ValueError: sem memória").text == "ValueError: sem memória"
    assert parse_event("PASSO x y") is None and parse_event("IMAGEM 1") is None
    assert parse_event("[GPU] aviso solto da biblioteca") is None
    assert parse_event(image_worker.format_event("PASSO", 1, 1, 2, 4)).progress == ImageProgress(1, 1, 2, 4)


def test_the_progress_fraction_counts_the_steps_of_every_image():
    assert ImageProgress(1, 2, 2, 4).fraction == pytest.approx(2 / 8)
    assert ImageProgress(2, 2, 4, 4).fraction == pytest.approx(1.0)
    assert ImageProgress(1, 1, 0, 4).fraction == 0


def test_low_memory_warns_below_the_threshold_and_stays_quiet_otherwise():
    message = low_memory_warning(3.2)
    assert message is not None and message.startswith("Pouca memória livre (3.2 GB)")
    assert "gerador de imagem" in message
    assert low_memory_warning(image_generator.LOW_MEMORY_GB) is None and low_memory_warning(20.0) is None
    assert low_memory_warning(None) is None  # sem psutil não dá para medir, e o aviso não bloqueia nada


def test_the_model_registry_knows_every_file_and_its_total():
    assert len(image_models.FILES) == 28
    assert image_models.EXPECTED_SIZE == sum(size for _, size in image_models.FILES) == 4_416_894_096
    assert len(image_models.REVISION) == 40


def test_the_model_is_missing_until_every_file_is_there_with_the_right_size(tmp_path):
    assert len(image_models.missing_files(tmp_path)) == 28
    root = image_models.model_path(tmp_path)
    for name, size in image_models.FILES:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"x" * min(size, 8))  # tamanho errado de propósito
    assert len(image_models.missing_files(tmp_path)) == sum(1 for _, size in image_models.FILES if size != 8)
    small = [name for name, size in image_models.FILES if size <= 8]
    assert all(
        f"{image_models.MODEL_FOLDER}/{name}" not in image_models.missing_files(tmp_path) for name in small
    )


# ---------- o subprocesso, com um worker de mentira ----------

FAKE_WORKER = """
import sys
from pathlib import Path
argv = sys.argv[1:]
values = {}
for index, token in enumerate(argv):
    if token.startswith("--prompt="):
        values["--prompt"] = token.split("=", 1)[1]
    elif token.startswith("--"):
        values[token] = argv[index + 1]
images = Path(values["--images-dir"])
mode = values["--prompt"]
seeds = [int(s) for s in values["--seeds"].split(",")]
print("ETAPA carregando", flush=True)
print("uma linha solta de biblioteca", flush=True)
for position, seed in enumerate(seeds, start=1):
    for step in range(1, 5):
        print(f"PASSO {position} {len(seeds)} {step} 4", flush=True)
    path = images / f"{position:03d}.png"
    path.write_bytes(f"imagem-{seed}".encode())
    print(f"IMAGEM {position} {len(seeds)} {path}", flush=True)
    if mode == "falha" and position == 1:
        print("ERRO RuntimeError: a GPU parou", flush=True)
        sys.exit(1)
print("PRONTO 1 1.0", flush=True)
"""


@pytest.fixture
def generator(tmp_path, monkeypatch) -> OpenVinoImageGenerator:
    monkeypatch.setattr(image_generator, "free_memory_gb", lambda: 32.0)  # a memória real não decide o teste
    monkeypatch.setattr(config, "CACHE_DIR", tmp_path / "cache")
    script = tmp_path / "worker_falso.py"
    script.write_text(FAKE_WORKER, encoding="utf-8")
    monkeypatch.setattr(
        image_generator,
        "worker_command",
        lambda arguments: [sys.executable, str(script), *arguments.to_command()],
    )
    return OpenVinoImageGenerator(models_dir=tmp_path / "models", cache_dir=tmp_path / "ovcache")


def job(prompt: str, seeds=(5, 6)) -> ImageJob:
    return ImageJob(prompt, 64, 64, 4, seeds)


def test_the_images_come_out_in_order_with_the_progress_and_the_log(generator):
    log: list[str] = []
    steps: list[ImageProgress] = []
    images = list(generator.generate(job("ok"), steps.append, log.append, lambda _: None))
    assert images == [b"imagem-5", b"imagem-6"]
    assert [(p.image, p.step) for p in steps][:5] == [(1, 1), (1, 2), (1, 3), (1, 4), (2, 1)]
    assert log[0] == "gerador de imagem: carregando" and log[-1].startswith("gerador de imagem: pronto")


def test_the_temp_folder_goes_away_and_the_image_files_are_deleted_as_they_are_read(generator, tmp_path):
    list(generator.generate(job("ok"), lambda _: None, lambda _: None, lambda _: None))
    assert list((tmp_path / "cache").glob("imagem_*")) == []


def test_a_worker_failure_becomes_an_error_with_its_message(generator):
    with pytest.raises(ImageGenerationError, match="a GPU parou"):
        list(generator.generate(job("falha"), lambda _: None, lambda _: None, lambda _: None))


def test_only_one_generation_runs_at_a_time_and_the_second_waits_with_a_notice(
    generator, tmp_path, monkeypatch
):
    from dmaker.pipeline.filelock import FileLock

    monkeypatch.setattr(image_generator, "LOCK_POLL_SECONDS", 0.01)
    other = FileLock(tmp_path / "cache" / "ditto.lock")  # a mesma trava da persona realista
    (tmp_path / "cache").mkdir(parents=True, exist_ok=True)
    assert other.try_acquire()
    log: list[str] = []
    real_sleep = image_generator.time.sleep

    def release_after_first_wait(seconds: float) -> None:
        other.release()  # o outro termina
        real_sleep(0)

    monkeypatch.setattr(image_generator.time, "sleep", release_after_first_wait)
    images = list(generator.generate(job("ok", (1,)), lambda _: None, log.append, lambda _: None))
    assert images == [b"imagem-1"] and "aguardando a vez" in log[0]


def test_a_low_memory_machine_gets_the_warning_before_the_first_image(generator, monkeypatch):
    monkeypatch.setattr(image_generator, "free_memory_gb", lambda: 3.2)
    warnings: list[str] = []
    list(generator.generate(job("ok", (1,)), lambda _: None, lambda _: None, warnings.append))
    assert warnings[0].startswith("Pouca memória livre (3.2 GB)")


def test_cancelling_before_the_process_exists_is_harmless(generator):
    generator.cancel()  # nada em andamento
    assert list(generator.generate(job("ok", (1,)), lambda _: None, lambda _: None, lambda _: None)) == [
        b"imagem-1"
    ]  # e a próxima geração não nasce cancelada


def test_the_compiled_cache_is_noticed_by_its_blobs(generator, tmp_path):
    assert generator.compiled_before() is False
    (tmp_path / "ovcache").mkdir()
    (tmp_path / "ovcache" / "123.cl_cache").write_bytes(b"x")
    assert generator.compiled_before() is False  # só os kernels soltos: o modelo ainda não foi compilado
    (tmp_path / "ovcache" / "456.blob").write_bytes(b"x")
    assert generator.compiled_before() is True


def test_the_device_comes_from_the_argument_or_the_environment_and_cpu_means_no_gpu(monkeypatch):
    monkeypatch.delenv(image_generator.DEVICE_VARIABLE, raising=False)
    assert OpenVinoImageGenerator().device == ""
    monkeypatch.setenv(image_generator.DEVICE_VARIABLE, " cpu ")
    forced = OpenVinoImageGenerator()
    assert forced.device == "CPU" and forced.has_gpu() is False
    assert OpenVinoImageGenerator(device="gpu").device == "GPU"  # o argumento vale mais que o ambiente
