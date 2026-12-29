"""Tradução da descrição de uma imagem para o inglês por um modelo local do Ollama.

`DescriptionTranslator` é o protocolo que o pipeline usa; `OllamaDescriptionTranslator` o implementa sobre o
`OllamaChat` (injetável, para testar sem um Ollama no ar). O modelo responde em JSON `{"english": "..."}` e o que
vier fora disso é recusado e pedido de novo.
"""

from __future__ import annotations

from typing import Protocol

from .. import config
from ..agent.llm import OllamaChat, Reply, ollama_url
from ..domain.image_translation import parse_english
from .translate import TranslationError

MAX_ATTEMPTS = 2
# Fidelidade, não criatividade: a mesma descrição tem que dar sempre o mesmo texto em inglês (a tradução é guardada
# e a semente da imagem só reproduz a imagem se o texto não mudar).
TRANSLATION_TEMPERATURE = 0.0
TRANSLATION_SEED = 1
# A descrição cabe em 1000 caracteres: o contexto padrão de 16 mil só encareceria a memória e a carga do modelo.
CONTEXT_TOKENS = 2048
# Um modelo de 4B que ainda está carregando do disco leva um bom tempo para a primeira resposta.
TIMEOUT_SECONDS = 300.0
# Sair da memória logo depois de responder: o gerador de imagem precisa da RAM toda (o modelo de tradução ocupa
# 3,4 GB e o computador tem 16). O Ollama lê "0" como "descarregar agora".
KEEP_ALIVE = "0"

SYSTEM_PROMPT = (
    "You translate image descriptions from Brazilian Portuguese to English for a text-to-image model. "
    "Keep every visual detail exactly: age, hair color and hairstyle, eye color, skin, clothing, colors, "
    "background and setting. Do not add, drop, explain or embellish anything. "
    "Write one plain descriptive phrase, with no dashes. "
    'Reply with JSON only, no commentary: {"english": "..."}.'
)


class DescriptionTranslator(Protocol):
    model: str

    def check(self) -> None:
        """Levanta `TranslationError` (em português) se não dá para traduzir agora."""

    def translate(self, description: str) -> str:
        """O texto em inglês da descrição."""


class DescriptionChat(Protocol):
    def chat(self, messages: list[dict], tools: list[dict]) -> Reply: ...

    def is_alive(self) -> bool: ...

    def has_model(self) -> bool: ...


def default_chat(model: str) -> OllamaChat:
    """Cliente do Ollama para esta tradução: determinística, em JSON e descarregada logo depois de responder."""
    return OllamaChat(
        model=model,
        base_url=ollama_url(),
        num_ctx=CONTEXT_TOKENS,
        timeout=TIMEOUT_SECONDS,
        keep_alive=KEEP_ALIVE,
        temperature=TRANSLATION_TEMPERATURE,
        seed=TRANSLATION_SEED,
        response_format="json",
    )


class OllamaDescriptionTranslator:
    def __init__(
        self, model: str | None = None, chat: DescriptionChat | None = None, max_attempts: int = MAX_ATTEMPTS
    ) -> None:
        self.model = model or config.IMAGE_TRANSLATE_MODEL
        self.chat = chat or default_chat(self.model)
        self.max_attempts = max_attempts

    def check(self) -> None:
        """Falha cedo se o Ollama não responde ou não tem o modelo (a mensagem serve ao aviso e ao `doctor`)."""
        if not self.chat.is_alive():
            url = getattr(self.chat, "base_url", ollama_url())
            raise TranslationError(f"o Ollama não respondeu em {url}")
        if not self.chat.has_model():
            raise TranslationError(
                f"o modelo {self.model} não está instalado no Ollama (rode `ollama pull {self.model}`)"
            )

    def translate(self, description: str) -> str:
        messages: list[dict] = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": description},
        ]
        problem = ""
        for _ in range(self.max_attempts):
            try:
                reply = self.chat.chat(messages, [])
            except (OSError, ValueError) as exc:
                raise TranslationError(f"a conversa com o Ollama falhou ({exc})") from exc
            try:
                return parse_english(reply.content)
            except ValueError as exc:
                problem = str(exc)
                messages += [
                    {"role": "assistant", "content": reply.content},
                    {
                        "role": "user",
                        "content": f'Invalid answer: {problem}. Reply again with JSON only: {{"english": "..."}}.',
                    },
                ]
        raise TranslationError(
            f"o modelo {self.model} não devolveu uma tradução válida depois de {self.max_attempts} tentativas "
            f"({problem})"
        )
