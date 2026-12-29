"""Os arquivos do gerador de imagem (FLUX.2 klein 4B, int4, em OpenVINO): de onde vêm, onde ficam e se estão todos lá.

Dado puro e contas de caminho, sem importar openvino nem huggingface_hub: o registro de modelos e o `doctor` só precisam
saber quais são os arquivos. O modelo é do Black Forest Labs (Apache-2.0), convertido para OpenVINO pela Intel, e baixa
do Hugging Face numa revisão fixa. O codificador de texto que vem junto (Qwen3 4B) também é Apache-2.0.
"""

from __future__ import annotations

from pathlib import Path

MODEL_ID = "gerador-imagem"  # o id no registro de modelos (`dmaker models`)
MODEL_FOLDER = "flux2-klein-4b-int4-ov"  # dentro de `cache/models`
REPO = "OpenVINO/FLUX.2-klein-4B-int4-ov"
ORIGINAL_REPO = "black-forest-labs/FLUX.2-klein-4B"
REVISION = "bbe14e71af1b35e23613fc50cefe669ba90bdb81"  # fixa: o que foi medido e conferido
LICENSE_URL = f"https://huggingface.co/{ORIGINAL_REPO}/blob/main/LICENSE.md"
EXTRA_NAME = "imagem"  # o extra do pip (`pip install -e .[imagem]`)

# (caminho dentro da pasta do modelo, tamanho em bytes), da revisão fixa acima.
FILES: tuple[tuple[str, int], ...] = (
    (".gitattributes", 1580),
    ("README.md", 5083),
    ("model_index.json", 495),
    ("openvino_config.json", 436),
    ("scheduler/scheduler_config.json", 481),
    ("text_encoder/config.json", 1535),
    ("text_encoder/openvino_model.bin", 2289780984),
    ("text_encoder/openvino_model.xml", 3455347),
    ("tokenizer/added_tokens.json", 707),
    ("tokenizer/chat_template.jinja", 4168),
    ("tokenizer/merges.txt", 1671853),
    ("tokenizer/openvino_detokenizer.bin", 2189720),
    ("tokenizer/openvino_detokenizer.xml", 11767),
    ("tokenizer/openvino_tokenizer.bin", 5588856),
    ("tokenizer/openvino_tokenizer.xml", 30357),
    ("tokenizer/special_tokens_map.json", 613),
    ("tokenizer/tokenizer.json", 11422654),
    ("tokenizer/tokenizer_config.json", 5404),
    ("tokenizer/vocab.json", 2776833),
    ("transformer/config.json", 516),
    ("transformer/openvino_model.bin", 2013683656),
    ("transformer/openvino_model.xml", 2113450),
    ("vae_decoder/config.json", 5219),
    ("vae_decoder/openvino_model.bin", 49391544),
    ("vae_decoder/openvino_model.xml", 330786),
    ("vae_encoder/config.json", 819),
    ("vae_encoder/openvino_model.bin", 34159280),
    ("vae_encoder/openvino_model.xml", 259953),
)

EXPECTED_SIZE = sum(size for _, size in FILES)


def model_path(models_dir: Path) -> Path:
    """A pasta do modelo, a que o `Text2ImagePipeline` lê."""
    return models_dir / MODEL_FOLDER


def missing_files(models_dir: Path) -> list[str]:
    """Os arquivos que não estão no disco, ou estão com o tamanho errado (nomes relativos, para a mensagem)."""
    root = model_path(models_dir)
    absent = []
    for name, size in FILES:
        path = root / name
        if not path.is_file() or path.stat().st_size != size:
            absent.append(f"{MODEL_FOLDER}/{name}")
    return absent
