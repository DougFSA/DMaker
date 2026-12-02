"""API local da interface gráfica (FastAPI). Adaptador fino sobre os serviços do pipeline.

Só escuta em 127.0.0.1. Progresso dos renders sai por SSE em /api/jobs/{id}/events.
"""

from __future__ import annotations

import json
import os
import queue
import re
import string
import threading
import time
from pathlib import Path
from typing import Annotated, Any

from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.exception_handlers import http_exception_handler
from fastapi.responses import FileResponse, JSONResponse, Response, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, ValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from .. import __version__, config
from ..domain.audio_presets import list_audio_presets
from ..domain.brand import available_brands, load_theme
from ..domain.outputs import frame_preset, output_extension, resolve_output
from ..domain.presets import get_preset, list_presets
from ..domain.spec import Project
from ..media.probe import MEDIA_EXTS
from ..pipeline.batch_files import SHEET_SUFFIXES
from ..pipeline.build import build_id
from ..pipeline.instant_frame_tasks import InstantFrameStatus, InstantFrameTasks
from ..pipeline.jobs import Job, JobManager
from ..pipeline.preview_audio_tasks import PreviewAudioStatus, PreviewAudioTasks
from . import layouts as layout_files
from .agent_routes import build_agent_router
from .audio_analysis_routes import build_audio_analysis_router
from .audio_effect_routes import build_audio_effects_router
from .audio_panel_routes import build_audio_panel_router
from .audio_plugin_routes import build_audio_plugins_router
from .audio_routes import audio_catalog, build_audio_router
from .autocut_routes import build_autocut_router
from .batch_routes import build_batch_router
from .dub_routes import build_dub_router
from .image_routes import build_image_router
from .infographic_routes import build_infographics_router
from .look_routes import build_looks_router
from .models_routes import build_models_router
from .persona_routes import build_persona_router
from .queue_routes import build_queue_router
from .queue_routes import runtime as voice_queue_runtime
from .recording_routes import build_recording_router
from .speech_routes import build_speech_router
from .transition_routes import build_transitions_router
from .voice_routes import Services, VoiceServices, build_voice_router

STATIC_DIR = Path(__file__).parent / "static"
CLASSIC_INDEX = STATIC_DIR / "index.html"
# saída do `npm run build` em frontend/ (artefato de build: fora do git, dentro do pacote no release)
DIST_DIR = Path(__file__).parent / "dist"

# painéis conhecidos pelo seletor de layouts da interface (espelha KNOWN_PANELS em layout.js).
LAYOUT_PANELS = {"player", "filters", "media", "timeline", "progress", "properties", "sidebar", "voice"}
# abas que um layout pode pedir para abrir ao ser aplicado (a "Voz" é o estúdio de voz)
LAYOUT_TABS = {"timeline", "voice"}

# calculado uma vez, na importação: representa o código que este processo carregou. O RenderDispatcher
# (pipeline/remote.py) compara com o build_id() do disco para saber se este servidor está desatualizado.
SERVER_BUILD_ID = build_id()

# tempo entre a resposta do POST /api/shutdown e o encerramento de fato do processo (ver rota abaixo).
SHUTDOWN_DELAY_S = 0.3

app = FastAPI(title="DMaker", version=__version__)
jobs = JobManager()
layout_store = layout_files.LayoutStore(lambda: config.LAYOUTS_FILE)
preview_audio_tasks = PreviewAudioTasks()
instant_frame_tasks = InstantFrameTasks()
app.include_router(build_voice_router(jobs))
app.include_router(build_persona_router(jobs))
app.include_router(build_image_router(jobs))
app.include_router(build_queue_router())
app.include_router(build_speech_router(jobs))
app.include_router(build_dub_router(jobs))
app.include_router(build_audio_router(jobs))
app.include_router(build_models_router(jobs))
app.include_router(build_autocut_router(jobs))
app.include_router(build_batch_router(jobs))
app.include_router(build_transitions_router())
app.include_router(build_audio_effects_router())
app.include_router(build_audio_plugins_router())
app.include_router(build_audio_analysis_router())
app.include_router(build_audio_panel_router())
app.include_router(build_recording_router())
app.include_router(build_looks_router())
app.include_router(build_infographics_router())
app.include_router(build_agent_router(jobs))


# ---------- modelos de entrada ----------


class NewProject(BaseModel):
    name: str
    preset: str = "instagram/reels"
    brand: str | None = None
    sources: list[str] = Field(default_factory=list)
    captions: bool = True
    logo: bool = False
    template: str | None = None  # se dado, ignora os campos acima e usa project_from_template
    params: dict = Field(default_factory=dict)


class RenderRequest(BaseModel):
    preview: bool = False
    preset: str | None = None
    force: bool = False
    guides: bool = False
    no_captions: bool = False
    segments: str | None = None  # "12-20": render parcial
    focus: bool = False  # pedido por CLI/MCP: a interface deve abrir o painel deste job sozinha


class SyncRequest(BaseModel):
    master: str
    others: list[str]
    master_stream: int = 0
    stream: int = 0


class ExportRequest(BaseModel):
    presets: list[str]


class ProbeRequest(BaseModel):
    paths: list[str]


class SheetRequest(BaseModel):
    video: str
    cols: int = 3
    rows: int = 3
    width: int = 320


class FrameRequest(BaseModel):
    video: str
    t: float
    width: int = 540


class QaRequest(BaseModel):
    # arquivo renderizado a conferir (a prévia ou a final que a pessoa escolheu); sem ele vale a última
    # saída final do formato da spec, como sempre foi
    output: str | None = None


class CaptionsUpdate(BaseModel):
    cues: list[dict]


class TimelineRequest(BaseModel):
    spec: dict | None = None


class BoxesRequest(BaseModel):
    spec: dict | None = None  # a spec que o editor tem na tela (ainda não salva); sem ela vale a do disco


class InstantFrameRequest(BaseModel):
    spec: dict | None = None  # a spec que o editor tem na tela (ainda não salva); sem ela vale a do disco
    t: float = Field(ge=0, allow_inf_nan=False)  # o instante, em segundos do vídeo final


class EditRequest(BaseModel):
    spec: dict
    op: dict


class PreviewAudioRequest(BaseModel):
    spec: dict | None = None  # a spec que o editor tem na tela (ainda não salva); sem ela vale a do disco


class NoiseProfileRequest(BaseModel):
    spec: dict  # a spec da tela (ainda não salva): o perfil que se mede mora nela
    profile: str


class EffectCompareRequest(BaseModel):
    """Um trecho de um item de áudio para ouvir com um efeito da cadeia desligado e ligado."""

    spec: dict
    target: str  # o item, como em `edit_project` (audio.voiceover.0, timeline.2...)
    index: int = Field(ge=0)  # a posição do efeito na cadeia do item
    start: float = Field(0.0, ge=0, allow_inf_nan=False)  # segundos do item
    at: float | None = Field(
        None, ge=0, allow_inf_nan=False
    )  # segundos da linha do tempo (o cursor); vale no lugar de start
    duration: float = Field(6.0, gt=0, le=30, allow_inf_nan=False)


class LayoutModel(BaseModel):
    """Layout salvo da interface: onde cada painel fica, o tamanho dos divisores e o que está oculto."""

    version: int = 1
    areas: dict[str, str] = Field(default_factory=dict)
    sizes: dict[str, float] = Field(default_factory=dict)
    hidden: list[str] = Field(default_factory=list)
    tab: str | None = None  # aba aberta ao aplicar o layout (ex.: "voice"); sem valor, a aba atual fica


# ---------- utilidades ----------


def _error(status: int, message: str) -> HTTPException:
    return HTTPException(status_code=status, detail=message)


def _validation_detail(exc: ValidationError) -> list[dict]:
    return [{"loc": ".".join(str(p) for p in e["loc"]), "msg": e["msg"]} for e in exc.errors()]


def _file_url(path: Path | str | None) -> str | None:
    return f"/api/file?path={Path(path).resolve().as_posix()}" if path else None


def _output_entry(path: Path) -> dict:
    st = path.stat()
    thumb = path.with_suffix(".jpg")
    stem = path.stem
    project_name, _, rest = stem.partition("__")
    preset_id, _, suffix = rest.partition("__")
    return {
        "path": str(path),
        "url": _file_url(path),
        "name": path.name,
        "project": project_name,
        "preset": preset_id.replace("-", "/", 1) if preset_id else None,
        "kind": "preview" if suffix == "preview" else "final",
        "size_mb": round(st.st_size / 1e6, 2),
        "mtime": st.st_mtime,
        "thumbnail": _file_url(thumb) if thumb.exists() else None,
    }


def _project_outputs(name: str) -> list[dict]:
    if not config.OUTPUT_DIR.exists():
        return []
    suffixes = (".mp4", *(preset.extension for preset in list_audio_presets()))
    files = sorted(
        (p for suffix in suffixes for p in config.OUTPUT_DIR.glob(f"{name}__*{suffix}")),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )
    return [_output_entry(p) for p in files]


def _summary_dict(summary: Any) -> dict:
    return {
        "name": summary.name,
        "preset": summary.preset.id,
        "resolution": summary.preset.resolution,
        "theme": summary.theme.name,
        "total_s": round(summary.total, 2),
        "segments": [
            {"index": s.index, "type": s.type, "duration_s": round(s.duration, 2), "label": s.label}
            for s in summary.segments
        ],
        "warnings": summary.warnings,
    }


def _proxy_entry(status: Any) -> dict:
    return {
        "src": str(status.src),
        "proxy": str(status.proxy) if status.proxy else None,
        "ready": status.ready,
        "missing": status.missing,
        "url": _file_url(status.proxy) if status.ready else None,
    }


def _result_dict(result: Any) -> dict:
    return {
        "output": str(result.output),
        "output_url": _file_url(result.output),
        "thumbnail": str(result.thumbnail) if result.thumbnail else None,
        "thumbnail_url": _file_url(result.thumbnail),
        "duration_s": round(result.duration, 2),
        "size_mb": round(result.size_bytes / 1e6, 2),
        "preset": result.preset.id,
        "resolution": result.preset.resolution,
        "captions_file": str(result.captions_file) if result.captions_file else None,
        "warnings": result.warnings,
    }


def _run_render(job: Job, name: str, req: RenderRequest, preset: str | None = None) -> dict:
    from ..media.ffmpeg import SubprocessRunner
    from ..pipeline import RenderOptions, create_renderer
    from ..pipeline.projects import load_project, parse_segments

    project = load_project(name)
    options = RenderOptions(
        preview=req.preview,
        preset=preset or req.preset,
        force=req.force,
        guides=req.guides or None,
        no_captions=req.no_captions,
        quiet=True,
        segments=parse_segments(req.segments),
    )
    pipeline = create_renderer(project, options, runner=SubprocessRunner(sink=job.sink()), log=job.log)
    return _result_dict(pipeline.run())


# ---------- estado geral ----------


@app.get("/api/state")
def state() -> dict:
    return {
        "version": __version__,
        "build_id": SERVER_BUILD_ID,
        "running_jobs": len(jobs.running()),
        "root": str(config.ROOT),
        "output_dir": str(config.OUTPUT_DIR),
        "projects_dir": str(config.PROJECTS_DIR),
        "ffmpeg": str(config.find_tool("ffmpeg") or ""),
        "presets": [
            {
                "id": p.id,
                "platform": p.platform,
                "name": p.name,
                "width": p.width,
                "height": p.height,
                "fps": p.fps,
                "max_duration_s": p.max_duration,
                "notes": p.notes,
            }
            for p in list_presets()
        ],
        **audio_catalog(),
        "brands": [
            {"key": b, "name": load_theme(b).name, "colors": load_theme(b).colors} for b in available_brands()
        ],
        "projects": list_projects(),
    }


@app.get("/api/schema")
def schema() -> dict:
    return Project.model_json_schema()


# ---------- projetos ----------


@app.get("/api/projects")
def list_projects() -> list[dict]:
    out = []
    for spec in sorted(config.PROJECTS_DIR.glob("*/spec.json")):
        try:
            data = json.loads(spec.read_text(encoding="utf-8"))
            out.append(
                {
                    "name": spec.parent.name,
                    "spec_path": str(spec),
                    "preset": data.get("output", {}).get("preset"),
                    "brand": data.get("brand"),
                    "segments": len(data.get("timeline", [])),
                    "mtime": spec.stat().st_mtime,
                }
            )
        except (OSError, json.JSONDecodeError):
            out.append({"name": spec.parent.name, "spec_path": str(spec), "error": "spec ilegível"})
    return out


@app.get("/api/templates")
def list_templates() -> list[dict]:
    from ..pipeline.projects import describe_templates

    return describe_templates()


@app.post("/api/projects")
def create_project(req: NewProject) -> dict:
    from ..domain.templates import TemplateError
    from ..pipeline.projects import project_from_template, project_path, save_project, scaffold_project

    try:
        if req.template:
            project = project_from_template(req.template, req.name, req.params)
            path = project_path(req.name)
        else:
            project = scaffold_project(
                req.name, req.preset, [Path(s) for s in req.sources], req.brand, req.captions, req.logo
            )
            path = save_project(project)
    except (FileNotFoundError, KeyError, ValidationError, TemplateError) as exc:
        raise _error(400, str(exc)) from exc
    return {
        "name": project.name,
        "spec_path": str(path),
        "spec": json.loads(project.model_dump_json(exclude_none=True)),
    }


def _cut_report(folder: Path) -> dict | None:
    """A lista de cortes do autocut, quando o projeto nasceu dele; uma lista ilegível não derruba a tela."""
    from ..pipeline.autocut import load_cut_report

    try:
        report = load_cut_report(folder)
    except ValueError:
        return None
    return report.to_dict() if report else None


@app.get("/api/projects/{name}", response_model=None)
def get_project(name: str) -> dict | JSONResponse:
    from ..pipeline.projects import load_project_with_revision, project_path, spec_revision

    try:
        project, revision = load_project_with_revision(name)
    except FileNotFoundError as exc:
        raise _error(404, str(exc)) from exc
    except ValidationError as exc:
        # a spec no disco não bate com o schema atual (ex.: este servidor está com código antigo e um
        # campo novo veio "extra"); devolve o JSON cru junto para a página mostrar na aba JSON em vez
        # de travar ao abrir o projeto.
        spec_path = project_path(name)
        try:
            raw_spec = json.loads(spec_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            raw_spec = None
        return JSONResponse(
            status_code=422,
            content={
                "detail": _validation_detail(exc),
                "raw_spec": raw_spec,
                "revision": spec_revision(name),
            },
        )
    folder = project_path(name).parent
    return {
        "name": project.name,
        "spec_path": str(project_path(name)),
        "spec": json.loads(project.model_dump_json(exclude_none=True)),
        "revision": revision,
        "captions_exists": (folder / "captions.auto.json").exists(),
        "outputs": _project_outputs(name),
        "cuts": _cut_report(folder),
    }


@app.get("/api/projects/{name}/revision")
def project_spec_revision(name: str) -> dict:
    """A revisão do `spec.json` no disco, barata o bastante para o editor consultar a cada poucos segundos e
    perceber que o Claude, o agente ou a CLI mudaram o projeto por fora."""
    from ..pipeline.projects import project_path, spec_revision

    revision = spec_revision(name)
    if revision is None:
        raise _error(404, f"Spec não encontrada: {project_path(name)}")
    return {"revision": revision}


def _clean_etag(value: str) -> str:
    """O valor de um `If-Match` sem aspas nem o prefixo de validador fraco (`W/`), como clientes HTTP o mandam."""
    value = value.strip()
    if value.startswith("W/"):
        value = value[2:]
    return value.strip('"')


# Uma gravação de spec por vez neste processo: a conferência da revisão e a troca do arquivo não podem se
# intercalar com outra gravação da interface (o MCP e a CLI escrevem por fora, e isso a revisão pega).
_spec_write_lock = threading.Lock()


@app.put("/api/projects/{name}", response_model=None)
def save_spec(name: str, spec: dict, if_match: Annotated[str | None, Header()] = None) -> dict | JSONResponse:
    """Grava a spec. Com `If-Match: <revisão>`, só grava se o disco ainda está nessa revisão; senão devolve 409 com
    a revisão atual, sem escrever nada. Sem o cabeçalho grava como sempre (a interface clássica não o manda)."""
    from ..pipeline.projects import project_revision, save_project, spec_revision

    spec = dict(spec)
    spec["name"] = name
    try:
        project = Project.model_validate(spec)
    except ValidationError as exc:
        raise HTTPException(status_code=422, detail=_validation_detail(exc)) from exc
    with _spec_write_lock:
        if if_match is not None:
            current = spec_revision(name)
            expected = _clean_etag(if_match)
            if current is None or (expected != "*" and expected != current):
                return JSONResponse(
                    status_code=409,
                    content={
                        "detail": "O projeto mudou no disco desde a última leitura.",
                        "revision": current,
                    },
                )
        path = save_project(project)
    return {"ok": True, "spec_path": str(path), "revision": project_revision(project)}


@app.post("/api/projects/{name}/boxes")
def project_boxes(name: str, services: Services, req: BoxesRequest | None = None) -> dict:
    """A caixa de cada sobreposição no quadro nativo do preset, em fração, pela mesma conta do render e do QA da
    zona segura. Com `spec` vale a que o editor tem na tela (ainda não salva); sem ela, a do disco."""
    from ..media.probe import probe
    from ..pipeline.overlay_boxes import overlay_boxes
    from ..pipeline.projects import load_project

    if req is not None and req.spec is not None:
        project = _project_from_body(name, req.spec)
    else:
        try:
            project = load_project(name)
        except FileNotFoundError as exc:
            raise _error(404, str(exc)) from exc
        except ValidationError as exc:
            raise HTTPException(status_code=422, detail=_validation_detail(exc)) from exc
    try:
        preset = frame_preset(project.output.preset)
        theme = load_theme(project.brand, project.theme)
    except (KeyError, FileNotFoundError, ValueError) as exc:
        raise _error(422, str(exc)) from exc
    return overlay_boxes(project, preset, theme, services.prober or probe).to_dict()


def _instant_frame_renderer(services: VoiceServices):
    """Fábrica do renderizador do quadro de um instante, com os serviços da requisição (ffmpeg, probe e isolamento)
    que os testes trocam por dublês; a legenda automática só é lida do cache, nunca transcrita."""
    from ..media.probe import probe
    from ..pipeline.instant_frame import InstantFrameRenderer

    def make(runner, log):
        return InstantFrameRenderer(
            runner=services.runner or runner,
            prober=services.prober or probe,
            isolator=services.isolation,
            log=log,
        )

    return make


def _instant_frame_dict(status: InstantFrameStatus) -> dict:
    """O estado de um quadro de instante como o editor o lê: `ready` traz `url` (para um `<img>`), `error` traz a
    mensagem, `pending` traz a etapa e o andamento, e `superseded` diz que um pedido mais novo tomou o lugar."""
    body: dict = {"key": status.key, "status": status.state, "t": status.at, "notes": status.notes}
    if status.state == "ready" and status.frame is not None:
        body["url"] = _file_url(status.frame.path)
    elif status.state == "error":
        body["error"] = status.error
    elif status.state == "pending":
        body.update(label=status.label, percent=status.percent)
    return body


@app.post("/api/projects/{name}/frame")
def request_instant_frame(name: str, req: InstantFrameRequest, services: Services) -> dict:
    """Pede o quadro do projeto no instante `t`, renderizado pelo pipeline de verdade (resolução da prévia, sem
    áudio). Já no cache responde `ready` com a `url`; senão começa em segundo plano e responde `pending` com a
    chave, que `GET .../frame/{key}` acompanha. Um pedido novo do mesmo projeto supera o anterior (`superseded`)."""
    from ..pipeline.projects import load_project

    if req.spec is not None:
        project = _project_from_body(name, req.spec)
    else:
        try:
            project = load_project(name)
        except FileNotFoundError as exc:
            raise _error(404, str(exc)) from exc
        except ValidationError as exc:
            raise HTTPException(status_code=422, detail=_validation_detail(exc)) from exc
    try:
        status = instant_frame_tasks.request(project, req.t, _instant_frame_renderer(services))
    except (FileNotFoundError, KeyError, ValueError) as exc:
        raise _error(422, str(exc.args[0]) if isinstance(exc, KeyError) and exc.args else str(exc)) from exc
    return _instant_frame_dict(status)


@app.get("/api/projects/{name}/frame/{key}")
def get_instant_frame(name: str, key: str, services: Services) -> dict:
    """Estado do quadro de uma chave pedida antes (o editor consulta isto enquanto ele é feito)."""
    from ..media.ffmpeg import SubprocessRunner

    status = None
    if re.fullmatch(
        r"[0-9a-f]{16}", key
    ):  # a chave que o servidor deu; barra qualquer outra coisa no nome do arquivo
        renderer = _instant_frame_renderer(services)(SubprocessRunner(quiet=True), lambda message: None)
        status = instant_frame_tasks.status(name, key, renderer)
    if status is None:
        raise _error(404, "quadro desconhecido: peça de novo com POST")
    return _instant_frame_dict(status)


@app.post("/api/projects/{name}/validate")
def validate_project(name: str) -> dict:
    from ..pipeline.projects import load_project, summarize

    try:
        return _summary_dict(summarize(load_project(name)))
    except (FileNotFoundError, ValueError, KeyError) as exc:
        raise _error(400, str(exc)) from exc
    except ValidationError as exc:
        raise HTTPException(status_code=422, detail=_validation_detail(exc)) from exc


@app.post("/api/projects/{name}/qa")
def qa_project(name: str, req: QaRequest | None = None) -> dict:
    """Relatório de QA em texto: checagens estáticas da spec e, se já houver uma saída final renderizada
    para o preset da spec (ou o arquivo pedido em `output`), também as checagens sobre o arquivo (duração,
    resolução, quadros pretos, silêncio, loudness)."""
    from ..pipeline.projects import load_project
    from ..pipeline.report import build_report

    try:
        project = load_project(name)
    except FileNotFoundError as exc:
        raise _error(404, str(exc)) from exc
    output = None
    try:
        if req is not None and req.output:
            output = Path(req.output)
            if not _allowed_file(output):
                raise _error(404, "arquivo não encontrado ou não permitido")
        else:
            preset = resolve_output(project.output.preset)
            files = sorted(
                config.OUTPUT_DIR.glob(f"{name}__{preset.id.replace('/', '-')}{output_extension(preset)}"),
                key=lambda p: p.stat().st_mtime,
                reverse=True,
            )
            output = files[0] if files else None
        report = build_report(project, output=output)
    except (ValueError, KeyError) as exc:
        raise _error(400, str(exc)) from exc
    return {"text": report.to_text(), **report.to_dict()}


@app.post("/api/projects/{name}/render")
def render_project(name: str, req: RenderRequest) -> dict:
    if req.preset:
        try:
            resolve_output(req.preset)
        except KeyError as exc:
            raise _error(400, str(exc)) from exc
    job = jobs.start(
        f"{name}: {'preview' if req.preview else 'render ' + (req.preset or 'final')}",
        lambda job: _run_render(job, name, req),
        meta={"focus": req.focus, "project": name},
    )
    return {"job_id": job.id}


@app.post("/api/projects/{name}/export")
def export_project(name: str, req: ExportRequest) -> dict:
    for p in req.presets:
        try:
            resolve_output(p)
        except KeyError as exc:
            raise _error(400, str(exc)) from exc

    def work(job: Job) -> list[dict]:
        return [_run_render(job, name, RenderRequest(), preset=p) for p in req.presets]

    job = jobs.start(f"{name}: export {', '.join(req.presets)}", work, meta={"project": name})
    return {"job_id": job.id}


@app.get("/api/projects/{name}/captions")
def get_captions(name: str) -> dict:
    from ..pipeline.projects import project_path

    store = project_path(name).parent / "captions.auto.json"
    if not store.exists():
        raise _error(404, "sem legendas automáticas ainda")
    return json.loads(store.read_text(encoding="utf-8"))


@app.put("/api/projects/{name}/captions")
def put_captions(name: str, update: CaptionsUpdate) -> dict:
    from ..pipeline.projects import project_path
    from ..text.captions import from_json, to_json, to_srt

    store = project_path(name).parent / "captions.auto.json"
    if not store.exists():
        raise _error(404, "sem legendas automáticas ainda")
    data = json.loads(store.read_text(encoding="utf-8"))
    cues = from_json(json.dumps({"cues": update.cues}))
    payload = json.loads(to_json(cues, data.get("language", "pt")))
    payload.update({k: v for k, v in data.items() if k not in ("cues", "language")})
    store.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    store.with_suffix(".srt").write_text(to_srt(cues), encoding="utf-8")
    return {"ok": True, "cues": len(cues)}


# ---------- edição multitrilha ----------


def _project_from_body(name: str, spec: dict) -> Project:
    spec = dict(spec)
    spec["name"] = name
    try:
        project = Project.model_validate(spec)
    except ValidationError as exc:
        raise HTTPException(status_code=400, detail=_validation_detail(exc)) from exc
    project.base_dir = (config.PROJECTS_DIR / name).resolve()
    return project


def _narration_durations(project: Project, services: VoiceServices) -> list[float | None]:
    """Duração real das narrações já sintetizadas (cache), sem carregar modelo de voz."""
    from ..pipeline.voiceover import view_narration_durations

    return view_narration_durations(project, services.library, services.synthesizer, services.lexicons)


def _timeline_view_dict(project: Project, services: VoiceServices) -> dict:
    """Vista multitrilha do projeto. Arquivo ausente não derruba: o item abre marcado; o que a spec não
    deixa calcular de jeito nenhum (ex.: um clipe fora da cobertura da fonte) vira 422 com o motivo."""
    from ..media.ffmpeg import FFmpegError
    from ..pipeline.timeline_service import project_timeline_view

    durations = _narration_durations(project, services)
    try:
        return project_timeline_view(project, durations).to_dict()
    except (FileNotFoundError, KeyError, ValueError, FFmpegError) as exc:
        raise _error(422, str(exc)) from exc


@app.post("/api/projects/{name}/timeline")
def project_timeline(name: str, req: TimelineRequest, services: Services) -> dict:
    from ..pipeline.projects import load_project

    if req.spec is not None:
        project = _project_from_body(name, req.spec)
    else:
        try:
            project = load_project(name)
        except FileNotFoundError as exc:
            raise _error(404, str(exc)) from exc
    return _timeline_view_dict(project, services)


@app.post("/api/projects/{name}/edit")
def project_edit(name: str, req: EditRequest, services: Services) -> dict:
    from ..domain.edits import EditError
    from ..pipeline.edits import apply_edit_report

    project = _project_from_body(name, req.spec)
    try:
        report = apply_edit_report(project, req.op)
    except EditError as exc:
        raise _error(400, str(exc)) from exc
    new_project = report.project
    return {
        "spec": json.loads(new_project.model_dump_json(exclude_none=True)),
        "timeline": _timeline_view_dict(new_project, services),
        # o que a edição apagou dos marcadores (estavam no trecho cortado), para a interface avisar
        "edit_warnings": report.warnings,
        "edit_notes": report.notes,
    }


def _preview_audio_builder(services: VoiceServices):
    """Fábrica do construtor da mixagem da prévia, com os serviços da requisição (ffmpeg, probe, vozes e
    isolamento) que os testes trocam por dublês; a síntese de voz só é lida do cache, nunca executada."""
    from ..media.probe import probe
    from ..pipeline.narration import NarrationService
    from ..pipeline.preview_audio import PreviewAudioBuilder
    from ..pipeline.voices import shared_synthesizer
    from ..voice.lexicon_store import LexiconStore

    def narrator(runner):
        return NarrationService(
            services.synthesizer or shared_synthesizer(),
            runner,
            lexicons=(services.lexicons or LexiconStore()).for_brand,
        )

    def make(runner, log):
        return PreviewAudioBuilder(
            runner=services.runner or runner,
            prober=services.prober or probe,
            library=services.library,
            narrator=narrator,
            isolator=services.isolation,
            log=log,
        )

    return make


def _preview_audio_dict(status: PreviewAudioStatus) -> dict:
    audio = status.audio
    return {
        "state": status.state,
        "key": status.key,
        "url": _file_url(audio.path) if audio else None,
        "duration_s": round(audio.duration, 3) if audio else None,
        "warnings": status.warnings,
        "error": status.error,
        "label": status.label,
        "percent": status.percent,
    }


@app.post("/api/projects/{name}/preview-audio")
def request_preview_audio(name: str, req: PreviewAudioRequest, services: Services) -> dict:
    """Pede o áudio da prévia da linha do tempo: a mixagem do projeto (a spec do corpo, ou a do disco) como o
    render a faz, num AAC leve. Já pronta no cache, responde `ready` com a URL; senão começa em segundo plano
    e responde `building` com a chave, que `GET .../preview-audio?key=` acompanha."""
    from ..pipeline.projects import load_project

    if req.spec is not None:
        project = _project_from_body(name, req.spec)
    else:
        try:
            project = load_project(name)
        except FileNotFoundError as exc:
            raise _error(404, str(exc)) from exc
    from ..media.ffmpeg import FFmpegError

    try:
        status = preview_audio_tasks.request(project, _preview_audio_builder(services))
    except (FileNotFoundError, KeyError, ValueError, FFmpegError) as exc:
        raise _error(422, str(exc)) from exc
    return _preview_audio_dict(status)


@app.post("/api/projects/{name}/noise-profile")
def measure_noise_profile(name: str, req: NoiseProfileRequest, services: Services) -> dict:
    """O nível do ruído por banda do perfil `profile` da spec da tela (o gráfico que a interface mostra ao pegar o perfil)."""
    from ..domain.edits import EditError
    from ..media.ffmpeg import FFmpegError
    from ..media.probe import probe
    from ..pipeline.noise_profiles import measure_saved_profile

    project = _project_from_body(name, req.spec)
    try:
        return measure_saved_profile(project, req.profile, services.prober or probe)
    except (EditError, ValueError, FileNotFoundError, FFmpegError) as exc:
        raise _error(422, str(exc)) from exc


@app.post("/api/projects/{name}/effect-compare")
def effect_compare(name: str, req: EffectCompareRequest, services: Services) -> dict:
    """Um trecho do item com o efeito desligado (`before_url`) e ligado (`after_url`), para ouvir a diferença sem gravar
    nada na spec. Os dois passam pelo processador do render."""
    from ..domain.edits import EditError
    from ..media.ffmpeg import FFmpegError, SubprocessRunner
    from ..media.probe import probe
    from ..pipeline.effect_compare import compare_effect

    project = _project_from_body(name, req.spec)
    try:
        compared = compare_effect(
            project,
            req.target,
            req.index,
            req.start,
            req.duration,
            services.runner or SubprocessRunner(quiet=True),
            services.prober or probe,
            at=req.at,
        )
    except (EditError, ValueError, FileNotFoundError, FFmpegError) as exc:
        raise _error(422, str(exc)) from exc
    return {
        "before_url": _file_url(compared.before),
        "after_url": _file_url(compared.after),
        "duration_s": round(compared.duration, 3),
        "warning": compared.warning,
    }


@app.get("/api/projects/{name}/preview-audio")
def get_preview_audio(name: str, key: str, services: Services) -> dict:
    """Estado da mixagem de uma chave pedida antes (a página consulta isto enquanto ela é feita)."""
    from ..media.ffmpeg import SubprocessRunner

    builder = _preview_audio_builder(services)(SubprocessRunner(quiet=True), lambda message: None)
    status = preview_audio_tasks.status(name, key, builder)
    if status is None:
        raise _error(404, "mixagem desconhecida: peça de novo com POST")
    return _preview_audio_dict(status)


@app.get("/api/projects/{name}/theme")
def project_theme(name: str) -> dict:
    from ..pipeline.projects import load_project

    try:
        project = load_project(name)
    except FileNotFoundError as exc:
        raise _error(404, str(exc)) from exc
    theme = load_theme(project.brand, project.theme)
    return {
        "colors": theme.colors,
        "font": theme.font_family,
        "logos": {kind: _file_url(path) for kind, path in theme.logos.items()},
        "no_dash": theme.no_dash,
    }


@app.get("/api/card-preview")
def card_preview(
    title: str,
    brand: str | None = None,
    preset: str = "instagram/reels",
    subtitle: str | None = None,
    variant: str | None = None,
    logo: bool = True,
    background: str | None = None,
    width: int = 540,
) -> FileResponse:
    """PNG de um cartão a partir só dos campos (sem depender de projeto salvo em disco), para a
    prévia ao vivo da linha do tempo poder mostrar edições ainda não salvas. Cacheado por hash dos
    parâmetros em cache/cards; `brand` vazio usa o tema padrão."""
    import hashlib

    from ..visuals.cards import render_card, save_card

    try:
        theme = load_theme(brand or None)
    except FileNotFoundError as exc:
        raise _error(404, str(exc)) from exc
    try:
        preset_obj = get_preset(preset).preview(width)
    except KeyError as exc:
        raise _error(404, str(exc)) from exc
    key = "|".join(
        [
            title,
            subtitle or "",
            variant or "",
            str(logo),
            background or "",
            brand or "default",
            preset,
            str(width),
        ]
    )
    digest = hashlib.sha1(key.encode("utf-8")).hexdigest()
    out = config.CACHE_DIR / "cards" / f"{digest}.png"
    if not out.exists():
        img = render_card(
            theme,
            preset_obj.width,
            preset_obj.height,
            title,
            subtitle,
            variant,
            logo,
            background,
            preset_obj.safe,
        )
        save_card(img, out)
    return FileResponse(out)


# ---------- jobs ----------


@app.get("/api/jobs")
def list_jobs() -> list[dict]:
    return sorted(jobs.list(), key=lambda j: j["job_id"])


@app.delete("/api/jobs/finished")
def clear_finished_jobs() -> dict:
    return {"removed": jobs.clear_finished()}


@app.get("/api/jobs/{job_id}")
def get_job(job_id: str) -> dict:
    job = jobs.get(job_id)
    if job is None:
        raise _error(404, "job desconhecido")
    return {**job.snapshot(), "result": job.result, "events": job.events[-200:]}


@app.post("/api/jobs/{job_id}/cancel")
def cancel_job(job_id: str) -> dict:
    """Pede para o job parar no próximo ponto seguro; só vale para os que se declaram cancelável."""
    job = jobs.get(job_id)
    if job is None:
        raise _error(404, "job desconhecido")
    if not job.cancellable:
        raise _error(409, "este tipo de trabalho não pode ser cancelado")
    jobs.cancel(job_id)
    return job.snapshot()


@app.get("/api/jobs/{job_id}/events")
def job_events(job_id: str) -> StreamingResponse:
    job = jobs.get(job_id)
    if job is None:
        raise _error(404, "job desconhecido")

    def stream():
        q = job.subscribe()
        try:
            while True:
                try:
                    event = q.get(timeout=15)
                except queue.Empty:
                    yield ": keep-alive\n\n"
                    continue
                yield f"data: {json.dumps(event, ensure_ascii=False, default=str)}\n\n"
                if event.get("kind") == "end":
                    break
        finally:
            job.unsubscribe(q)

    return StreamingResponse(stream(), media_type="text/event-stream", headers={"Cache-Control": "no-cache"})


# a página manda um "ping" a cada 5s enquanto está visível; se o último ping foi há pouco, alguém está
# olhando a interface, e um render disparado por fora (CLI/MCP) não precisa abrir outra aba sozinho.
_CLIENT_ACTIVE_WINDOW_S = 15.0
_last_client_ping: float = 0.0


@app.post("/api/clients/ping")
def ping_client() -> dict:
    global _last_client_ping
    _last_client_ping = time.time()
    return {"ok": True}


@app.get("/api/clients")
def clients_status() -> dict:
    return {"active": (time.time() - _last_client_ping) < _CLIENT_ACTIVE_WINDOW_S}


@app.post("/api/shutdown")
def shutdown() -> dict:
    """Encerra este processo, usado pelo RenderDispatcher para religar a interface com código
    atualizado. Recusa (409) se algum job ainda está rodando, para nunca derrubar um render no meio.
    Responde antes de sair: `os._exit` roda pouco depois, numa thread separada, porque não há um jeito
    limpo de o uvicorn se encerrar de dentro da própria rota que respondeu ao pedido."""
    running = jobs.running()
    if running:
        raise _error(409, f"Há {len(running)} job(s) rodando; não vou encerrar agora.")
    threading.Timer(SHUTDOWN_DELAY_S, lambda: os._exit(0)).start()
    return {"ok": True}


# ---------- mídia e conferência ----------


def _allowed_file(path: Path) -> bool:
    if not path.is_file():
        return False
    if any(path.is_relative_to(base) for base in (config.ROOT, config.DATA_DIR)):
        return True
    return path.suffix.lower() in MEDIA_EXTS


@app.get("/api/file")
def get_file(path: str) -> FileResponse:
    p = Path(path)
    if not _allowed_file(p):
        raise _error(404, "arquivo não encontrado ou não permitido")
    return FileResponse(p)


@app.post("/api/probe")
def probe_media(req: ProbeRequest) -> list[dict]:
    from ..media.probe import probe

    out = []
    for raw in req.paths:
        p = Path(raw)
        try:
            i = probe(p)
            out.append(
                {
                    "path": str(p),
                    "url": _file_url(p),
                    "kind": "image" if i.is_image else ("video" if i.has_video else "audio"),
                    "width": i.width,
                    "height": i.height,
                    "duration_s": round(i.duration, 3),
                    "fps": i.fps,
                    "has_audio": i.has_audio,
                    "orientation": i.orientation,
                }
            )
        except Exception as exc:  # noqa: BLE001 - erro por arquivo
            out.append({"path": str(p), "error": str(exc)})
    return out


@app.get("/api/projects/{name}/proxies")
def get_proxies(name: str) -> list[dict]:
    """Status dos proxies 540p (prévia ao vivo) de cada fonte de vídeo do projeto."""
    from ..media.ffmpeg import SubprocessRunner
    from ..pipeline.projects import load_project
    from ..pipeline.proxies import ProxyBuilder

    try:
        project = load_project(name)
    except FileNotFoundError as exc:
        raise _error(404, str(exc)) from exc
    except ValidationError as exc:
        raise HTTPException(status_code=422, detail=_validation_detail(exc)) from exc
    status = ProxyBuilder(SubprocessRunner(quiet=True)).status(project)
    return [_proxy_entry(s) for s in status]


@app.post("/api/projects/{name}/proxies")
def build_proxies(name: str) -> dict:
    """Gera em segundo plano os proxies que ainda faltam para a prévia ao vivo."""
    from ..media.ffmpeg import SubprocessRunner
    from ..pipeline.projects import load_project
    from ..pipeline.proxies import ProxyBuilder

    try:
        project = load_project(name)
    except FileNotFoundError as exc:
        raise _error(404, str(exc)) from exc
    except ValidationError as exc:
        raise HTTPException(status_code=422, detail=_validation_detail(exc)) from exc
    status = ProxyBuilder(SubprocessRunner(quiet=True)).status(project)
    if all(s.ready or s.missing for s in status):
        return {"job": None, "proxies": [_proxy_entry(s) for s in status]}

    # a página pode chamar isto duas vezes para o mesmo projeto (hash da URL + clique ao mesmo tempo,
    # por exemplo); reaproveita o job em andamento em vez de disparar dois processos escrevendo o
    # mesmo .tmp e disputando o `replace` final.
    existing = jobs.find_running(lambda j: j.meta.get("project") == name and j.meta.get("kind") == "proxies")
    if existing is not None:
        return {"job": existing.snapshot(), "proxies": [_proxy_entry(s) for s in status]}

    def work(job: Job) -> list[dict]:
        builder = ProxyBuilder(SubprocessRunner(sink=job.sink()), log=job.log)
        return [_proxy_entry(s) for s in builder.build(project)]

    job = jobs.start(f"{name}: proxies de prévia", work, meta={"project": name, "kind": "proxies"})
    return {"job": job.snapshot(), "proxies": [_proxy_entry(s) for s in status]}


@app.get("/api/waveform")
def get_waveform(path: str, stream: int = 0) -> dict:
    """Picos da forma de onda (cache/waveform) de um arquivo de áudio/vídeo permitido, gerados sob
    demanda: o cliente chama isto ao precisar desenhar a trilha e mostra "..." enquanto espera."""
    from ..media.ffmpeg import FFmpegError, SubprocessRunner
    from ..media.waveform import WaveformBuilder

    p = Path(path)
    if not _allowed_file(p):
        raise _error(404, "arquivo não encontrado ou não permitido")
    try:
        waveform = WaveformBuilder(SubprocessRunner(quiet=True)).load_or_build(p, stream)
    except FFmpegError as exc:
        raise _error(404, "não foi possível ler o áudio deste arquivo") from exc
    return waveform.to_dict()


@app.get("/api/browse")
def browse(path: str | None = None, kind: str = "media") -> dict:
    """Navegador de arquivos para escolher fontes (só pastas e mídia; `kind=sheet` mostra as planilhas de lote)."""
    if not path:
        drives = [f"{d}:/" for d in string.ascii_uppercase if Path(f"{d}:/").exists()]
        return {"path": "", "parent": None, "dirs": drives, "files": []}
    p = Path(path)
    if not p.is_dir():
        raise _error(404, "pasta não encontrada")
    listed = SHEET_SUFFIXES if kind == "sheet" else MEDIA_EXTS
    dirs, files = [], []
    try:
        for child in sorted(p.iterdir(), key=lambda c: c.name.lower()):
            if child.name.startswith(".") or child.name.startswith("$"):
                continue
            if child.is_dir():
                dirs.append(child.as_posix())
            elif child.suffix.lower() in listed:
                files.append(
                    {
                        "path": child.as_posix(),
                        "name": child.name,
                        "size_mb": round(child.stat().st_size / 1e6, 2),
                    }
                )
    except PermissionError as exc:
        raise _error(403, str(exc)) from exc
    parent = p.parent.as_posix() if p.parent != p else None
    return {"path": p.as_posix(), "parent": parent, "dirs": dirs, "files": files}


@app.post("/api/sync")
def sync_sources(req: SyncRequest) -> list[dict]:
    """Deslocamento de cada fonte em relação à principal, pelo áudio."""
    from ..media.audiosync import sync_offset
    from ..media.ffmpeg import FFmpegError, SubprocessRunner

    runner = SubprocessRunner(quiet=True)
    out = []
    for other in req.others:
        try:
            r = sync_offset(
                runner,
                Path(req.master),
                Path(other),
                config.CACHE_DIR / "audio" / "sync",
                req.master_stream,
                req.stream,
            )
        except FFmpegError as exc:
            raise _error(400, str(exc)) from exc
        out.append({"path": other, "offset_s": r.offset, "confidence": r.confidence, "reliable": r.reliable})
    return out


@app.post("/api/qa/sheet")
def qa_sheet(req: SheetRequest) -> dict:
    from ..pipeline.qa import contact_sheet

    src = Path(req.video)
    if not src.exists():
        raise _error(404, "vídeo não encontrado")
    out = contact_sheet(src, src.with_name(f"{src.stem}_sheet.png"), req.cols, req.rows, req.width)
    return {"image": str(out), "url": _file_url(out)}


@app.post("/api/qa/frame")
def qa_frame(req: FrameRequest) -> dict:
    from ..pipeline.qa import frame_at

    src = Path(req.video)
    if not src.exists():
        raise _error(404, "vídeo não encontrado")
    out = frame_at(
        src, req.t, src.parent / f"{src.stem}_frames" / f"{src.stem}_{req.t:06.2f}s.jpg", req.width
    )
    return {"image": str(out), "url": _file_url(out), "t": req.t}


@app.get("/api/outputs")
def list_outputs() -> list[dict]:
    if not config.OUTPUT_DIR.exists():
        return []
    files = sorted(config.OUTPUT_DIR.glob("*.mp4"), key=lambda p: p.stat().st_mtime, reverse=True)
    return [_output_entry(p) for p in files]


# ---------- layouts salvos da interface ----------


def _validate_layout_panels(layout: LayoutModel) -> None:
    unknown = (set(layout.areas.values()) | set(layout.hidden)) - LAYOUT_PANELS
    if unknown:
        raise _error(400, f"painel desconhecido: {', '.join(sorted(unknown))}")
    if layout.tab is not None and layout.tab not in LAYOUT_TABS:
        raise _error(400, f"aba desconhecida: {layout.tab}")


@app.get("/api/layouts")
def list_layouts() -> dict:
    return {"layouts": layout_store.list()}


@app.put("/api/layouts/{name}")
def save_layout(name: str, layout: LayoutModel) -> dict:
    _validate_layout_panels(layout)
    layout_store.save(name, layout.model_dump(exclude_none=True))
    return {"ok": True}


@app.delete("/api/layouts/{name}")
def delete_layout(name: str) -> dict:
    if not layout_store.delete(name):
        raise _error(404, "layout não encontrado")
    return {"ok": True}


# ---------- frontend ----------
# A interface nova (Vue, pasta frontend/) é compilada para DIST_DIR e atende em "/" quando existir. A
# anterior (HTML/JS puro em static/) continua inteira em "/classica" e volta a atender "/" se o build
# não foi feito, para nunca haver um dia sem interface. O DIST_DIR é conferido a cada pedido, não na
# importação: gerar o build com o servidor no ar já vale sem reiniciar.


def _dist_index() -> Path | None:
    index_file = DIST_DIR / "index.html"
    return index_file if index_file.is_file() else None


def _dist_file(relative: str) -> Path | None:
    """Arquivo do build pedido pela URL, ou None se não existe ou tenta sair do DIST_DIR (../)."""
    candidate = (DIST_DIR / relative).resolve()
    try:
        candidate.relative_to(DIST_DIR.resolve())
    except ValueError:
        return None
    return candidate if candidate.is_file() else None


@app.get("/")
def index() -> FileResponse:
    return FileResponse(_dist_index() or CLASSIC_INDEX)


@app.get("/classica")
def classic_index() -> FileResponse:
    return FileResponse(CLASSIC_INDEX)


if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


def _frontend_response(url_path: str) -> FileResponse | None:
    """Arquivo do build (/assets/..., favicon) ou, para rota sem extensão, o index.html da interface nova
    (o Vue Router resolve /projetos, /saidas etc. no navegador). None quando não é assunto do front."""
    index_file = _dist_index()
    path = url_path.lstrip("/")
    if index_file is None or path.startswith(("api/", "static/")):
        return None
    built = _dist_file(path)
    if built is not None:
        return FileResponse(built)
    if Path(path).suffix:  # arquivo inexistente (ex.: um .js antigo): 404 de verdade, não a página
        return None
    return FileResponse(index_file)


@app.exception_handler(StarletteHTTPException)
async def frontend_fallback(request: Request, exc: StarletteHTTPException) -> Response:
    """Só um GET sem rota vira a interface nova. Tratar o 404 aqui, em vez de registrar uma rota
    "/{path}" que pega tudo, deixa o roteamento da API intacto (405 continua 405, 404 continua 404)."""
    if exc.status_code == 404 and request.method in ("GET", "HEAD"):
        response = _frontend_response(request.url.path)
        if response is not None:
            return response
    return await http_exception_handler(request, exc)


def serve(host: str = "127.0.0.1", port: int = 8765, open_browser: bool = True) -> None:
    import webbrowser

    import uvicorn

    config.ensure_dirs()
    voice_queue_runtime.start_worker()  # a fila de narrações roda sozinha enquanto a interface estiver aberta
    if open_browser:
        threading.Timer(1.0, lambda: webbrowser.open(f"http://{host}:{port}")).start()
    uvicorn.run(app, host=host, port=port, log_level="warning")
