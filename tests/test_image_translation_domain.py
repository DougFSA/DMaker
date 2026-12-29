"""A tradução da descrição da imagem, as partes puras: parecer inglês, a chave da tradução e a leitura da resposta."""

from __future__ import annotations

import json

import pytest

from dmaker.domain.image_generation import MAX_DESCRIPTION_CHARS
from dmaker.domain.image_translation import TRANSLATION_VERSION, looks_english, parse_english, translation_key


@pytest.mark.parametrize(
    "text",
    [
        "young blonde woman with light blue eyes and a ponytail",
        "a man in his forties with a short gray beard, black glasses and a navy blue shirt",
        "The old man is wearing a red hat",
    ],
)
def test_english_descriptions_are_recognised(text):
    assert looks_english(text)


@pytest.mark.parametrize(
    "text",
    [
        "loira jovem, olhos claros, rabo de cavalo",
        "homem de uns quarenta anos, barba grisalha curta, óculos de armação preta, camisa azul-marinho",
        "mulher com cabelo curto",
        "um gato",
        "",
        "cat",  # curto demais para ter certeza: na dúvida, traduz
        "a woman",  # idem
        "mulher jovem with blue eyes",  # mistura, e o português manda
    ],
)
def test_portuguese_or_unsure_descriptions_are_translated(text):
    assert not looks_english(text)


def test_an_accent_is_enough_to_translate_even_with_english_words():
    assert not looks_english("young woman with a café in the background")


def test_the_key_changes_with_the_description_the_model_and_the_way_of_translating():
    base = translation_key("loira jovem", "gemma3:4b")
    assert base == translation_key("loira jovem", "gemma3:4b", TRANSLATION_VERSION)
    assert len(base) == 24 and all(char in "0123456789abcdef" for char in base)
    assert translation_key("loira nova", "gemma3:4b") != base
    assert translation_key("loira jovem", "outro:7b") != base
    assert translation_key("loira jovem", "gemma3:4b", "tr0") != base


def test_the_reply_is_read_from_the_json_and_normalised():
    assert parse_english('{"english": "  a young   blonde woman "}') == "a young blonde woman"
    assert parse_english('```json\n{"english": "a cat"}\n```') == "a cat"
    assert parse_english('Here you go: {"english": "a cat"} done') == "a cat"


@pytest.mark.parametrize(
    "content, problem",
    [
        ("a young blonde woman", "não é um JSON"),
        ('{"english": }', "JSON inválido"),
        ('{"texto": "a cat"}', "english"),
        ('{"english": 3}', "english"),
        ('{"english": "   "}', "vazio"),
        ("[1, 2]", "não é um JSON"),
        (json.dumps({"english": "x" * (MAX_DESCRIPTION_CHARS + 1)}), "o máximo é"),
    ],
)
def test_a_bad_reply_is_refused_with_a_message(content, problem):
    with pytest.raises(ValueError, match=problem):
        parse_english(content)
