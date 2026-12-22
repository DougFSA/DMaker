# Gerar uma imagem a partir de uma descrição

Tarefa `imagem` do manual do DMaker. Cria uma imagem a partir de um texto, no seu computador, sem internet e sem placa NVIDIA, no formato do vídeo (9:16, 1:1, 4:5 ou 16:9); o uso principal é a **foto da persona realista**, descrita em palavras no lugar de enviada.

## Quando usar

Você precisa de uma imagem que não tem: uma pessoa inventada para a persona realista, uma cena de apoio, um fundo. Ela sai do FLUX.2 klein 4B (Apache-2.0) no vídeo integrado Intel e leva **minutos por imagem**.

**Pedidos que levam a esta tarefa:**
- "Gera a foto de uma persona: loira jovem, olhos claros, rabo de cavalo"
- "Cria uma imagem vertical de um escritório moderno com plantas"
- "Quero escolher entre quatro rostos para a minha persona"

## O que perguntar antes

- Uma vez só: `pip install -e .[imagem]` (`openvino`, `openvino-genai` e `openvino-tokenizers`, os três na versão 2026.5; se o pip trouxer o `openvino-telemetry`, instale os três com `--no-deps`) e `dmaker models download gerador-imagem` (4,4 GB, Apache-2.0). Depois não precisa de internet.
- O gerador usa uns 7 GB de memória: com menos de 6 GB livres o DMaker avisa.
- **Não descreva uma pessoa real**: a imagem dela é o rosto dela. Descreva alguém inventado. Todo PNG leva a marca de IA.
- Um só gerador usa a GPU por vez; o segundo espera a vez.
- **Pode escrever em português**: o DMaker traduz a descrição para o inglês antes de gerar (o gerador erra a cor do cabelo em português), com o `gemma3:4b` do Ollama (`ollama pull gemma3:4b`, 3,4 GB, opcional). Sem ele a imagem sai com o texto em português e um aviso. `DMAKER_IMAGE_TRANSLATE_MODEL` troca o modelo.

## Ferramentas MCP, na ordem (nomes de ferramenta para a IA, não comandos do terminal)

1. `generate_image`: gerar duas opções da foto da persona (devolve o job)
   Argumentos de exemplo: `{"description": "loira jovem, olhos claros, rabo de cavalo", "portrait": true, "format": "9:16", "variations": 2, "seed": 1, "wait_seconds": 5}`
2. `job_status`: ver o progresso por passo e, no fim, os caminhos dos PNGs
   Argumentos de exemplo: `{"job_id": "o job devolvido"}`
3. `create_persona`: criar a persona realista com a imagem escolhida
   Argumentos de exemplo: `{"name": "Clara", "kind": "realistic", "voice": "dora", "photo": "output/imagens/imagem-1-ab12cd34.png"}`

## Equivalente na CLI

```powershell
dmaker image generate "loira jovem, olhos claros, rabo de cavalo" --portrait --seed 1
dmaker image generate "um escritório moderno com plantas, luz da manhã" --format 16:9 --variations 3
```

`--portrait` põe a descrição no molde do retrato; sem ele a descrição vai pura. `--format` aceita `9:16` (padrão), `1:1`, `4:5`, `16:9` ou outra razão, com lados múltiplos de 16 e até 1 megapixel (o 9:16 sai em 720x1280). `--variations` (1 a 4) usa sementes em sequência a partir de `--seed`, e o modelo carrega uma vez só. Os PNGs saem em `output/imagens` (`--out-dir` troca). O comando mostra o **Texto em inglês** e a estimativa antes de começar, e o progresso por passo. `--no-translate` manda a descrição como veio; `--english "..."` dá o inglês pronto.

## Como conferir

Abra o PNG: de frente, cabeça no terço de cima, fundo liso. Os metadados dizem o que ele é (`ai_generated`, `model`, `model_revision`, `seed`, `steps`, `description`, `prompt`, `description_en`, `translator`). Repetir o comando devolve "Imagem do cache" na hora. `dmaker doctor` mostra a linha do gerador e a da tradução da descrição.

## Erros comuns

- **"Faltam pacotes para gerar imagens"**: `pip install -e .[imagem]`.
- **"O modelo do gerador de imagem ainda não foi baixado"**: `dmaker models download gerador-imagem`.
- **"Pouca memória livre"** ou `CL_OUT_OF_RESOURCES` da GPU: feche outros programas; se persistir, `DMAKER_IMAGE_DEVICE=CPU` (bem mais lento).
- **"outro processo está usando a GPU"**: o seu pedido espera a vez.
- **"Não deu para traduzir a descrição"**: abra o Ollama ou rode `ollama pull gemma3:4b`.
- **A foto não serve para a persona**: outra `--seed`.

---
