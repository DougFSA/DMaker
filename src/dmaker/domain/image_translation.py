"""As contas da tradução da descrição de uma imagem para o inglês: saber se já está em inglês, a chave da tradução
guardada e a leitura da resposta do modelo.

O gerador de imagem lê o texto por um codificador que entende vários idiomas, mas a parte que desenha foi treinada
quase só com legendas em inglês: a mesma ideia em português perde detalhes (a cor do cabelo, por exemplo). Tudo aqui é
puro (sem Ollama, sem disco); quem conversa com o modelo é `text/image_description.py` e quem guarda é
`pipeline/image_generation.py`.
"""

from __future__ import annotations

import hashlib
import json
import re

from .image_generation import MAX_DESCRIPTION_CHARS

# Muda quando o jeito de traduzir muda (o texto do pedido ao modelo, a temperatura): a tradução guardada com o jeito
# velho deixa de valer e a descrição é traduzida de novo.
TRANSLATION_VERSION = "tr1"

_WORD = re.compile(r"[a-zà-ÿ']+")
_FENCE = re.compile(r"^```(?:json)?\s*|\s*```$", re.IGNORECASE)
# Só palavras que existem num idioma e no outro não: "a", "no", "do" e "as" ficam fora, porque são dos dois.
_PORTUGUESE_WORDS = frozenset(
    "de da das dos com uma um uns umas e em na nas nos para por que ao aos os seu sua seus suas "
    "olhos olho cabelo cabelos barba camisa homem mulher jovem velho velha loira loiro ruiva ruivo morena moreno "
    "pele roupa fundo rosto sorriso azul verde castanho castanhos preto preta branco branca vermelho cinza "
    "rabo cavalo óculos sem sobre entre anos".split()
)
_ENGLISH_WORDS = frozenset(
    "the with and of in on at her his their wearing wears hair eyes eye young old man woman shirt beard smile "
    "blue green brown black white red gray grey blonde ponytail glasses skin background face is are has have "
    "from for years".split()
)
_MIN_ENGLISH_WORDS = 2


def looks_english(text: str) -> bool:
    """Se o texto parece já estar em inglês (então não vale carregar um modelo para traduzir).

    É uma heurística de propósito simples: acento é sinal de português (ou de outro idioma que o inglês do gerador
    também não entende bem), e sem acento conta-se as palavras frequentes de cada idioma. Na dúvida devolve
    False, porque traduzir um texto que já é inglês custa uns segundos e deixar português passar custa a imagem.
    """
    lowered = text.lower()
    if any(char.isalpha() and not char.isascii() for char in lowered):
        return False
    words = _WORD.findall(lowered)
    english = sum(1 for word in words if word in _ENGLISH_WORDS)
    portuguese = sum(1 for word in words if word in _PORTUGUESE_WORDS)
    return english >= _MIN_ENGLISH_WORDS and english > 2 * portuguese


def translation_key(description: str, model: str, version: str = TRANSLATION_VERSION) -> str:
    """A chave da tradução guardada: a descrição limpa, o modelo e o jeito de traduzir, e nada mais."""
    payload = json.dumps([description, model, version], ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:24]


def parse_english(content: str) -> str:
    """O texto em inglês de uma resposta `{"english": "..."}`; ValueError (em português) se não serve."""
    text = _FENCE.sub("", content.strip())
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end < start:
        raise ValueError("a resposta não é um JSON")
    try:
        data = json.loads(text[start : end + 1])
    except json.JSONDecodeError as exc:
        raise ValueError(f"JSON inválido ({exc.msg})") from exc
    english = data.get("english") if isinstance(data, dict) else None
    if not isinstance(english, str):
        raise ValueError('faltou o campo "english" com o texto')
    english = " ".join(english.split())
    if not english:
        raise ValueError("o texto em inglês veio vazio")
    if len(english) > MAX_DESCRIPTION_CHARS:
        raise ValueError(
            f"o texto em inglês tem {len(english)} caracteres; o máximo é {MAX_DESCRIPTION_CHARS}"
        )
    return english
