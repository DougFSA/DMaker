"""`dmaker image generate`, a ferramenta MCP `generate_image`, o `doctor` e o `clean`, com um gerador de mentira."""

from __future__ import annotations

import asyncio
from pathlib import Path

import pytest
from rich.console import Console
from typer.testing import CliRunner

from dmaker import config, mcp_server
from dmaker.cli import app
from dmaker.media import image_generator
from dmaker.pipeline import image_generation as service

from .image_fakes import FakeGenerator

runner = CliRunner()


@pytest.fixture
def fake(monkeypatch) -> FakeGenerator:
    """O serviço pronto (extra e modelo ao alcance) e o gerador de verdade trocado por um de mentira."""
    generator = FakeGenerator()
    monkeypatch.setattr(image_generator, "OpenVinoImageGenerator", lambda *args, **kwargs: generator)
    monkeypatch.setattr(service, "OpenVinoImageGenerator", lambda *args, **kwargs: generator)
    monkeypatch.setattr(service, "unavailable_reason", lambda models_dir=None: None)
    monkeypatch.setattr("dmaker.cli.console", Console(width=200))
    return generator


def test_the_cli_shows_the_estimate_generates_and_copies_the_png_to_the_output_folder(fake, tmp_path):
    result = runner.invoke(
        app,
        [
            "image",
            "generate",
            "loira jovem, olhos claros, rabo de cavalo",
            "--portrait",
            "--seed",
            "5",
            "--variations",
            "2",
            "--out-dir",
            str(tmp_path / "saida"),
        ],
    )
    assert result.exit_code == 0, result.output
    assert "Estimativa: estimativa de" in result.output and "GPU integrada" in result.output
    assert (
        result.output.count("Imagem gerada:") == 2
        and "semente 5" in result.output
        and "semente 6" in result.output
    )
    files = sorted((tmp_path / "saida").glob("imagem-*.png"))
    assert len(files) == 2
    assert fake.jobs[0].prompt.startswith("Photorealistic vertical portrait photograph of loira jovem")
    assert (fake.jobs[0].width, fake.jobs[0].height) == (720, 1280)


def test_running_the_same_command_again_comes_from_the_cache_and_says_so(fake, tmp_path):
    args = ["image", "generate", "um gato", "--out-dir", str(tmp_path / "saida")]
    assert runner.invoke(app, args).exit_code == 0
    second = runner.invoke(app, args)
    assert second.exit_code == 0, second.output
    assert "Imagem do cache:" in second.output and "já estão no cache" in second.output
    assert len(fake.jobs) == 1  # o gerador só rodou na primeira vez


def test_the_default_output_folder_is_output_imagens(fake):
    assert runner.invoke(app, ["image", "generate", "um gato"]).exit_code == 0
    assert len(list((config.OUTPUT_DIR / "imagens").glob("imagem-*.png"))) == 1


def test_a_bad_format_is_a_clear_message_and_not_a_traceback(fake):
    result = runner.invoke(app, ["image", "generate", "um gato", "--format", "vertical"])
    assert result.exit_code == 1
    assert "não é uma razão" in result.output and "Traceback" not in result.output


def test_without_the_model_or_the_extra_the_cli_says_what_to_install(fake, monkeypatch):
    monkeypatch.setattr(
        service,
        "unavailable_reason",
        lambda models_dir=None: "O modelo ainda não foi baixado: dmaker models download gerador-imagem.",
    )
    result = runner.invoke(app, ["image", "generate", "um gato"])
    assert result.exit_code == 1
    assert "dmaker models download gerador-imagem" in result.output and "Traceback" not in result.output
    assert fake.jobs == []


def test_the_install_command_with_brackets_is_not_eaten_by_the_terminal_markup(fake, monkeypatch):
    monkeypatch.setattr(
        service,
        "unavailable_reason",
        lambda models_dir=None: "Faltam pacotes. Use `pip install -e .[imagem]`.",
    )
    result = runner.invoke(app, ["image", "generate", "um gato"])
    assert result.exit_code == 1 and "pip install -e .[imagem]" in " ".join(result.output.split())


def test_the_doctor_prints_the_image_generator_line(monkeypatch):
    monkeypatch.setattr(
        service, "doctor_line", lambda *args, **kwargs: "gerador de imagem (opcional): pronto"
    )
    monkeypatch.setattr("dmaker.cli.console", Console(width=200))
    result = runner.invoke(app, ["doctor"])
    assert "gerador de imagem (opcional): pronto" in result.output


def test_clean_keeps_the_images_and_the_compiled_cache_unless_asked(fake):
    config.IMAGES_DIR.mkdir(parents=True)
    (config.IMAGES_DIR / "a.png").write_bytes(b"x")
    config.OPENVINO_CACHE_DIR.mkdir(parents=True)
    (config.OPENVINO_CACHE_DIR / "b.blob").write_bytes(b"x")
    assert runner.invoke(app, ["clean"]).exit_code == 0
    assert (config.IMAGES_DIR / "a.png").exists() and (config.OPENVINO_CACHE_DIR / "b.blob").exists()
    assert runner.invoke(app, ["clean", "--images"]).exit_code == 0
    assert not config.IMAGES_DIR.exists() and (config.OPENVINO_CACHE_DIR / "b.blob").exists()
    assert runner.invoke(app, ["clean", "--openvino"]).exit_code == 0
    assert not config.OPENVINO_CACHE_DIR.exists()


# ---------- MCP ----------


def test_the_tool_is_registered_and_the_description_names_the_model_and_the_command():
    tools = asyncio.run(mcp_server.server.list_tools())
    tool = next(tool for tool in tools if tool.name == "generate_image")
    assert "dmaker models download gerador-imagem" in tool.description and "wait_seconds" in tool.description
    assert "portrait" in str(tool.input_schema)


def test_the_tool_starts_a_job_with_the_estimate_and_returns_the_paths(fake, tmp_path):
    answer = mcp_server.generate_image(
        "um gato", seed=9, variations=2, output_dir=str(tmp_path), wait_seconds=30
    )
    assert answer["status"] == "done", answer
    assert answer["estimate"].startswith("estimativa de") and answer["estimate_seconds"] > 0
    paths = [Path(item["path"]) for item in answer["result"]["images"]]
    assert len(paths) == 2 and all(path.parent == tmp_path and path.is_file() for path in paths)
    assert answer["result"]["ai_generated"] is True and answer["cancellable"] is True


def test_the_tool_refuses_before_the_job_when_something_is_missing(fake, monkeypatch):
    monkeypatch.setattr(
        service, "unavailable_reason", lambda models_dir=None: "Faltam pacotes: pip install -e .[imagem]"
    )
    with pytest.raises(ValueError, match="pip install -e .\\[imagem\\]"):
        mcp_server.generate_image("um gato")
    with pytest.raises(ValueError, match="não é uma razão"):
        mcp_server.generate_image("um gato", format="vertical")


def test_the_tool_stays_out_of_the_local_agent_kit_with_the_reason():
    from dmaker.agent.kits import EXCLUDED_TOOLS

    assert "generate_image" in EXCLUDED_TOOLS and "dmaker image generate" in EXCLUDED_TOOLS["generate_image"]
