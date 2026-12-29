"""Kits de ferramentas do agente local: dado puro que diz o que cada tipo de pedido enxerga.

Um modelo pequeno se perde com 70 ferramentas e gasta o contexto lendo esquemas. Por isso cada pedido cai num
kit (ver `triage.py`) e o modelo só vê as ferramentas e o manual curto daquele kit. Os kits podem citar
ferramentas que o servidor MCP ainda não tem (as de cards em andamento): quem monta a lista filtra pelo que o
servidor expõe de fato. Um teste prende que toda ferramenta do servidor está num kit ou na lista de excluídas,
com o motivo, para uma ferramenta nova não ficar esquecida.
"""

from __future__ import annotations

from collections.abc import Collection, Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Kit:
    """Um conjunto de ferramentas para um tipo de pedido.

    `keywords` são radicais sem acento: uma palavra casa por prefixo ("legend" pega "legenda" e "legendas");
    uma expressão de várias palavras casa inteira e vale um ponto por palavra. `tasks` são as tarefas do manual cujos exemplos
    viram o manual curto do kit.
    """

    name: str
    title: str
    description: str
    tools: tuple[str, ...]
    keywords: tuple[str, ...]
    tasks: tuple[str, ...]


# Valem para qualquer pedido: descobrir o que é um arquivo, acompanhar uma tarefa longa e consultar o manual.
BASE_TOOLS: tuple[str, ...] = ("probe_media", "job_status", "search_manual")

KITS: tuple[Kit, ...] = (
    Kit(
        name="editing",
        title="Edição e render",
        description=(
            "Criar o vídeo (reel, short, story, explicativo), cortar pausas e vícios, editar o projeto, "
            "renderizar, exportar para outras plataformas e conferir o resultado."
        ),
        tools=(
            "list_templates",
            "new_from_template",
            "quick_edit",
            "build_explainer_video",
            "autocut",
            "cut_pauses_and_caption",
            "list_cuts",
            "undo_cut",
            "list_projects",
            "get_project",
            "validate_project",
            "edit_project",
            "undo_edit",
            "redo_edit",
            "audio_effects",
            "audio_analyze",
            "timeline_view",
            "render_project",
            "export_project",
            "qa_report",
            "presets",
            "brands",
        ),
        keywords=(
            "efeito de audio",
            "amplific",
            "normaliz",
            "silenci",
            "chiado",
            "ruido de fundo",
            "reducao de ruido",
            "truncar",
            "envelope",
            "desfaz",
            "refaz",
            "undo",
            "lapela",
            "pan ",
            "reel",
            "short",
            "story",
            "stories",
            "tiktok",
            "instagram",
            "facebook",
            "youtube",
            "whatsapp",
            "corta",
            "cortar",
            "corte",
            "pausa",
            "vicio",
            "repeticao",
            "render",
            "exporta",
            "template",
            "modelo pronto",
            "projeto",
            "marca",
            "explicativ",
            "edita",
            "gancho",
            "logo",
            "musica",
            "trilha",
            "transicao",
            "look",
            "cta",
            "formato",
            "qa",
            "preset",
        ),
        tasks=("reel", "modelo", "cortar-pausas", "explicativo", "exportar", "conferir-video"),
    ),
    Kit(
        name="captions",
        title="Legendas",
        description="Ler, transcrever e corrigir as legendas de um vídeo ou de um projeto.",
        tools=(
            "read_captions",
            "fix_captions",
            "transcribe_media",
            "get_project",
            "validate_project",
            "edit_project",
            "undo_edit",
            "redo_edit",
            "render_project",
            "qa_report",
        ),
        keywords=("legend", "transcri", "subtitle", "caption", "srt", "palavra errada"),
        tasks=("corrigir-legenda", "legenda-caixa"),
    ),
    Kit(
        name="voice",
        title="Voz e narração",
        description=(
            "Narrar um texto, pôr a narração num projeto, clonar ou criar uma voz, ensinar a pronúncia de "
            "um nome e conferir se um áudio foi gerado pelo DMaker."
        ),
        tools=(
            "narrate_into_project",
            "synthesize_speech",
            "list_voices",
            "clone_voice",
            "design_voice",
            "voice_queue_add",
            "voice_queue_list",
            "pronunciation",
            "verify_watermark",
            "list_projects",
            "get_project",
            "validate_project",
            "render_project",
        ),
        keywords=(
            "narr",
            "voz",
            "clon",
            "locu",
            "pronunc",
            "roteiro",
            "audiobook",
            "fala sintetica",
            "marca dagua",
            "dora",
        ),
        tasks=("narrar", "narracao-no-projeto", "clonar-voz", "desenhar-voz", "pronuncia", "verificar-audio"),
    ),
    Kit(
        name="dubbing",
        title="Dublagem",
        description="Dublar um vídeo para outro idioma, revisar as traduções e exportar as trilhas.",
        tools=(
            "dub_prepare",
            "dub_get",
            "dub_update_segment",
            "dub_retranslate",
            "dub_render",
            "dub_stems",
            "list_voices",
        ),
        keywords=("dubl", "traduz", "idioma", "legendado"),
        tasks=("dublar", "dublar-varias-pessoas", "dublar-esticar", "dublar-trilhas"),
    ),
    Kit(
        name="speech",
        title="Correção de fala e isolamento",
        description=(
            "Isolar a voz da música e do ruído, corrigir uma palavra dita errada sem regravar e trocar a "
            "voz de uma gravação."
        ),
        tools=("speech_words", "fix_speech", "convert_voice", "isolate_vocals", "list_voices"),
        keywords=(
            "isola",
            "isolar",
            "isola a voz",
            "isolar a voz",
            "isolar voz",
            "separa a voz",
            "separar a voz",
            "separar voz",
            "vocal",
            "ruido",
            "regrav",
            "corrige a fala",
            "corrigir a fala",
            "troca a voz",
            "trocar a voz",
            "converte a voz",
        ),
        tasks=("isolar-voz", "corrigir-fala", "trocar-voz"),
    ),
    Kit(
        name="multicam",
        title="Multicâmera",
        description="Sincronizar câmeras pelo áudio e montar o vídeo de um evento (casamento) com duas câmeras.",
        tools=(
            "sync_sources",
            "plan_multicam",
            "list_templates",
            "new_from_template",
            "get_project",
            "validate_project",
            "timeline_view",
            "render_project",
            "qa_report",
        ),
        keywords=("camera", "multicam", "casamento", "cerimonia", "altar", "pascom", "sincroniz"),
        tasks=("multicam",),
    ),
    Kit(
        name="compositions",
        title="Composições e infográficos",
        description=(
            "Pôr sobre o vídeo um infográfico pronto com parâmetros (contador, gráfico, barra) ou uma "
            "composição em HTML."
        ),
        tools=(
            "list_infographics",
            "add_infographic",
            "render_html_frame",
            "add_html_overlay",
            "list_projects",
            "get_project",
            "validate_project",
            "edit_project",
            "undo_edit",
            "redo_edit",
            "timeline_view",
            "render_project",
            "qa_report",
        ),
        keywords=("infograf", "grafico", "contador", "html", "composic", "overlay", "sobreposic", "animac"),
        tasks=("infograficos",),
    ),
    Kit(
        name="batch",
        title="Lote",
        description="Gerar vários vídeos de uma planilha (CSV, XLSX ou JSON) sobre o mesmo modelo.",
        tools=(
            "validate_batch",
            "run_batch",
            "resume_batch",
            "pause_batch",
            "batch_status",
            "list_templates",
        ),
        keywords=("lote", "planilha", "csv", "xlsx", "varios videos", "em serie"),
        tasks=("lote",),
    ),
)

# Ferramentas do servidor que nenhum kit oferece, cada uma com o motivo. O teste de cobertura exige que uma
# ferramenta nova entre num kit ou aqui: assim o agente nunca ganha (nem perde) uma função sem ninguém decidir.
EXCLUDED_TOOLS: dict[str, str] = {
    "list_personas": "as personas ficam fora do kit do agente local nesta versão: o modelo pequeno ainda não as opera; o cadastro é feito por `dmaker persona`, pela tela Personas ou pelo Claude",
    "get_persona": "as personas ficam fora do kit do agente local nesta versão: o modelo pequeno ainda não as opera; o cadastro é feito por `dmaker persona`, pela tela Personas ou pelo Claude",
    "create_persona": "as personas ficam fora do kit do agente local nesta versão: o modelo pequeno ainda não as opera; o cadastro é feito por `dmaker persona`, pela tela Personas ou pelo Claude",
    "edit_persona": "as personas ficam fora do kit do agente local nesta versão: o modelo pequeno ainda não as opera; o cadastro é feito por `dmaker persona`, pela tela Personas ou pelo Claude",
    "remove_persona": "apaga um cadastro; só por comando explícito (`dmaker persona remove`)",
    "generate_image": "gera imagem por IA, o que leva minutos por imagem e ocupa a GPU integrada; como as personas, fica fora do kit do agente local (use `dmaker image generate`, a tela Personas ou o Claude)",
    "dmaker_guide": "o guia inteiro não cabe no contexto de um modelo pequeno; vale o manual curto do kit",
    "spec_schema": "o esquema da spec é enorme; o agente edita por template e por edit_project",
    "save_project": "exige escrever a spec inteira à mão; o agente cria o projeto por new_from_template",
    "clean_cache": "apaga o cache que um render em andamento pode estar usando; só por comando explícito",
    "contact_sheet": "devolve imagem e o modelo local de texto não enxerga; a conferência é o qa_report",
    "frames": "devolve imagem e o modelo local de texto não enxerga; a conferência é o qa_report",
    "render_card_preview": "devolve imagem e o modelo local de texto não enxerga",
    "render_infographic_frame": "devolve imagem e o modelo local de texto não enxerga; confere-se com validate_project",
    "models": "baixa e apaga modelos grandes pela rede; é decisão de quem usa, em `dmaker models`",
    "list_jobs": "job_status com o número da tarefa já basta",
    "markers_import": "lê um arquivo do Audacity que a pessoa tem no disco; o agente marca instantes por edit_project",
    "markers_export": "grava um arquivo para o Audacity; é uma exportação que se pede por `dmaker markers export`",
    "markers_regular": "gera dezenas de marcadores de uma vez; o modelo pequeno marca um a um por edit_project",
    "edit_history": "a lista dos passos serve a quem audita o projeto; undo_edit já devolve o nome do passo desfeito",
    "audio_presets": "lista os formatos de arquivo de áudio; serve a quem exporta áudio, que o agente pede por `dmaker audio export`",
    "audio_export": "grava vários arquivos de áudio (regiões, trilhas); é uma exportação que se pede por `dmaker audio export`, e o `export_project` com um preset de áudio já exporta o projeto inteiro",
    "import_raw_audio": "grava um WAV na pasta do projeto a partir de um arquivo bruto; se pede por `dmaker audio import-raw`",
    "audio_analyzers": "lista os analisadores de áudio; o `audio_analyze` já traz os nomes na descrição, e o catálogo completo se vê por `dmaker audio analyze catalog`",
    "noise_profile": "pega o perfil de ruído e devolve o nível por banda; o modelo pequeno guarda o mesmo perfil por edit_project (noise_profile_set) e aplica a Redução de ruído por audio_effect, e a pessoa vê o nível por `dmaker audio noise-profile add`",
    "audio_effect_response": "devolve duas listas de números para o gráfico da interface; o modelo pequeno põe o filtro com audio_effect e confere o som pelo qa_report, e a pessoa vê a curva por `dmaker audio effect response`",
    "audio_effect_presets": "guarda e lista macros (cadeias de efeitos com nome) nas pastas da pessoa; é uma biblioteca pessoal que se gerencia por `dmaker audio macro`, e o modelo pequeno põe a cadeia que quer direto por edit_project",
    "audio_generators": "lista os geradores de som; o modelo pequeno põe o som no projeto por edit_project (generated_add) e a pessoa vê o catálogo por `dmaker audio generators`",
    "audio_generate": "grava um WAV solto fora do projeto; o kit de edição está no teto de 25 ferramentas, e o modelo pequeno põe o som no projeto por edit_project (generated_add); a pessoa usa `dmaker audio generate`",
    "audio_recordings": "recupera gravações do microfone que a aba deixou abertas; a gravação é feita pela interface, o kit de edição está no teto de 25 ferramentas e a pessoa usa `dmaker audio recordings`",
    "apply_macro": "trata uma pasta inteira de arquivos de áudio com uma macro, num trabalho longo que grava dezenas de arquivos; se pede por `dmaker audio macro run`, e o modelo pequeno põe a macro num item por edit_project (ação preset)",
    "audio_effect_action": "sugere o limiar do Noise Gate a partir do ruído; o kit de edição está no teto de 25 ferramentas, e o modelo pequeno põe o gate com o limiar do manual por edit_project; a pessoa usa `dmaker audio effect action`",
    "audio_tempo": "mostra e detecta o andamento (BPM) da música e lista a grade de tempos; o kit de edição está no teto de 25 ferramentas, e o modelo pequeno define o andamento por edit_project (tempo_set, music_tempo_set); a pessoa usa `dmaker audio tempo`",
    "audio_plugins": "varre as pastas de plugins e lista os que estão instalados com os controles; o kit de edição está no teto de 25 ferramentas, e o modelo pequeno só usa um plugin que a pessoa já nomeou, pondo o efeito `plugin` por edit_project; a pessoa usa `dmaker audio plugins`",
    "cut_on_beat": "com apply anda vários cortes de uma vez; o modelo pequeno confere as batidas com audio_analyze e corta por edit_project, e a pessoa pede o resto por `dmaker audio analyze cut-on-beat`",
}

# Só com configuração explícita (`DMAKER_AGENT_FREE_HTML`, medida na avaliação) o modelo ganha HTML livre; com
# modelo pequeno, os infográficos prontos com parâmetros bastam. Ficam fora do prompt e do manual do kit.
FREE_HTML_TOOLS = frozenset({"render_html_frame", "add_html_overlay"})

DEFAULT_KIT = "editing"
MAX_KITS_PER_REQUEST = 2  # um pedido que cruza kits soma no máximo dois: mais que isso estoura o contexto


def kit_by_name(name: str) -> Kit:
    for kit in KITS:
        if kit.name == name:
            return kit
    known = ", ".join(kit.name for kit in KITS)
    raise KeyError(f"Kit desconhecido: {name!r}. Os kits são: {known}.")


def kit_names() -> tuple[str, ...]:
    return tuple(kit.name for kit in KITS)


def kit_tool_names(kit: Kit, available: Collection[str] | None = None) -> list[str]:
    """As ferramentas do kit (as comuns primeiro), só as que o servidor expõe quando `available` é dado."""
    names = list(dict.fromkeys((*BASE_TOOLS, *kit.tools)))
    return names if available is None else [name for name in names if name in available]


def tools_for_kits(kits: Iterable[Kit], available: Collection[str] | None = None) -> list[str]:
    """A união das ferramentas de vários kits, sem repetir e na ordem em que aparecem."""
    names: list[str] = []
    for kit in kits:
        names.extend(kit_tool_names(kit, available))
    return list(dict.fromkeys(names))


def all_kit_tool_names() -> tuple[str, ...]:
    """Toda ferramenta que algum kit cita: o que o agente local pode enxergar, em algum pedido."""
    return tuple(tools_for_kits(KITS))
