"""O tradutor da descrição por Ollama: o pedido, as tentativas e as falhas em português, sem Ollama de verdade."""

from __future__ import annotations

import pytest

from dmaker import config
from dmaker.agent.llm import Reply
from dmaker.text import image_description
from dmaker.text.image_description import OllamaDescriptionTranslator, default_chat
from dmaker.text.translate import TranslationError


class ScriptedChat:
    """Um chat que responde o que foi combinado, na ordem, e guarda o que recebeu."""

    base_url = "http://ollama.teste"

    def __init__(self, replies, alive=True, has_model=True):
        self.replies = list(replies)
        self.alive = alive
        self.installed = has_model
        self.sent: list[list[dict]] = []

    def chat(self, messages, tools):
        self.sent.append([dict(message) for message in messages])
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return Reply(content=reply)

    def is_alive(self):
        return self.alive

    def has_model(self):
        return self.installed


def test_the_default_model_is_the_small_one_and_the_env_var_changes_it(monkeypatch):
    assert config.IMAGE_TRANSLATE_MODEL == "gemma3:4b"
    monkeypatch.setattr(config, "IMAGE_TRANSLATE_MODEL", "outro:3b")
    assert OllamaDescriptionTranslator(chat=ScriptedChat([])).model == "outro:3b"


def test_the_client_is_deterministic_json_and_leaves_memory_right_after_answering(monkeypatch):
    monkeypatch.setenv("DMAKER_OLLAMA_URL", "http://127.0.0.1:9")
    chat = default_chat("gemma3:4b")
    assert chat.keep_alive == "0"  # sai da memória antes de o gerador carregar
    assert chat.temperature == 0.0 and chat.seed == image_description.TRANSLATION_SEED
    assert chat.response_format == "json" and chat.base_url == "http://127.0.0.1:9"
    body = chat._chat_body([], [], stream=False)
    assert body["keep_alive"] == "0" and body["format"] == "json"
    assert (
        body["options"]["temperature"] == 0.0
        and body["options"]["num_ctx"] == image_description.CONTEXT_TOKENS
    )


def test_it_translates_and_asks_for_every_visual_detail_in_english():
    chat = ScriptedChat(['{"english": "a young blonde woman with light eyes and a ponytail"}'])
    english = OllamaDescriptionTranslator("gemma3:4b", chat).translate(
        "loira jovem, olhos claros, rabo de cavalo"
    )
    assert english == "a young blonde woman with light eyes and a ponytail"
    system, user = chat.sent[0]
    assert (
        system["role"] == "system" and "hair color" in system["content"] and "eye color" in system["content"]
    )
    assert user == {"role": "user", "content": "loira jovem, olhos claros, rabo de cavalo"}


def test_an_invalid_answer_is_asked_again_once_and_then_given_up():
    chat = ScriptedChat(["not json", '{"english": "a cat"}'])
    assert OllamaDescriptionTranslator("m", chat).translate("um gato") == "a cat"
    assert "Invalid answer" in chat.sent[1][-1]["content"]

    failing = ScriptedChat(["not json", "still not"])
    with pytest.raises(TranslationError, match="2 tentativas"):
        OllamaDescriptionTranslator("m", failing).translate("um gato")


def test_a_connection_failure_is_a_translation_error_in_portuguese():
    chat = ScriptedChat([ConnectionRefusedError("recusada")])
    with pytest.raises(TranslationError, match="a conversa com o Ollama falhou"):
        OllamaDescriptionTranslator("m", chat).translate("um gato")


def test_check_tells_apart_a_dead_ollama_and_a_missing_model():
    with pytest.raises(TranslationError, match="não respondeu em http://ollama.teste"):
        OllamaDescriptionTranslator("gemma3:4b", ScriptedChat([], alive=False)).check()
    with pytest.raises(TranslationError, match="ollama pull gemma3:4b"):
        OllamaDescriptionTranslator("gemma3:4b", ScriptedChat([], has_model=False)).check()
    OllamaDescriptionTranslator("gemma3:4b", ScriptedChat([])).check()
