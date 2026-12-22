# Manual do DMaker

O DMaker é um editor de vídeos curtos que se opera por comando: você descreve o vídeo (para uma IA, pela interface ou pela linha de comando) e ele monta, narra, legenda, dubla e renderiza no formato certo de cada rede social. Este manual é para quem usa. As regras de desenvolvimento do próprio DMaker ficam em [`CLAUDE.md`](../CLAUDE.md).

## Como usar este manual

O manual é organizado por **tarefa**: "Fazer um Reel a partir de uma gravação", "Dublar um vídeo para outro idioma", "Corrigir uma palavra errada sem regravar". Procure a sua na tabela da próxima seção e siga o passo a passo.

Toda tarefa mostra os três caminhos que o DMaker oferece, e diz com clareza quando um deles não existe:

| Caminho | Quem usa | Como é |
| --- | --- | --- |
| **Pela IA** | Quem prefere pedir em português | Você descreve o que quer ao Claude (ou ao agente local) e ele chama as ferramentas do DMaker. |
| **Pela interface** | Quem prefere ver e clicar | `dmaker ui` abre o editor no navegador. |
| **Pela CLI** | Quem quer automatizar ou ter controle de cada opção | Comandos `dmaker ...` no PowerShell. |

Os exemplos de comando usam `dmaker` direto. Para isso, ative o ambiente do projeto uma vez por janela do PowerShell (`.\.venv\Scripts\Activate.ps1`, veja a instalação). Os caminhos de arquivo dos exemplos (`C:/videos/gravacao.mp4`) são inventados: troque pelos seus.

Cada tarefa segue o mesmo molde: **Quando usar**, **Antes de começar**, **Pela IA**, **Chamadas das ferramentas** (o exemplo que a IA segue), **Pela interface**, **Pela CLI**, **Como conferir** e **Se der errado**. Quando você lê `docs/ia`, é o mesmo conteúdo, em arquivos curtos para um modelo local pequeno.

Três palavras aparecem o tempo todo, e já valem aqui: a **spec** é o arquivo `spec.json` que descreve o vídeo inteiro (fontes, cortes, textos, legendas, áudio); o **preset** é o formato de saída de uma plataforma (tamanho, limite de duração e zona segura); o **mezanino** é um trecho já processado e guardado em cache, o que torna o segundo render rápido. O "Glossário", no capítulo "Conceitos", explica as outras.

## Quero fazer X, onde está?

<!-- dmaker:gerado indice -->

São 62 tarefas. A última coluna diz se o agente local (`dmaker agent`) já tem todas as ferramentas da tarefa; quando não tem, ela fica para o Claude, para a interface ou para a CLI.

**Tarefas de vídeo**

| Quero | O que entrega | Agente local |
| --- | --- | --- |
| [Fazer um Reel a partir de uma gravação](#fazer-um-reel-a-partir-de-uma-gravação) | Transforma uma gravação sua em um vídeo vertical para o Instagram, com legenda automática palavra a palavra, gancho no começo e barra de progresso. | sim |
| [Criar um projeto a partir de um modelo pronto](#criar-um-projeto-a-partir-de-um-modelo-pronto) | Cria um projeto completo de um modelo pronto (produto, depoimento, stories, vlog, tutorial, YouTube, explicativo, casamento), passando só o que muda de vídeo para vídeo. | sim |
| [Cortar as pausas de uma gravação falada](#cortar-as-pausas-de-uma-gravação-falada) | Tira as pausas, os vícios de fala e as frases repetidas de uma gravação falada e entrega um projeto de clipes já cortados, com a lista do que saiu. | sim |
| [Deixar a legenda em caixa arredondada](#deixar-a-legenda-em-caixa-arredondada) | Põe uma caixa de fundo arredondada atrás de cada linha da legenda, no estilo do TikTok, mantendo o destaque da palavra que está sendo falada. | sim |
| [Corrigir uma palavra errada na legenda](#corrigir-uma-palavra-errada-na-legenda) | Troca uma palavra que o Whisper ouviu errado nas legendas automáticas (um nome próprio, um termo técnico) sem transcrever tudo de novo. | sim |
| [Fazer um vídeo explicativo](#fazer-um-vídeo-explicativo) | Monta um vídeo de reel em que a gravação de quem explica fica num quadro arredondado embaixo, a área de cima mostra a imagem de cada assunto e o fundo troca a cada assunto. | sim |
| [Fazer um audiograma de um áudio](#fazer-um-audiograma-de-um-áudio) | Transforma um áudio (corte de podcast, entrevista, áudio de WhatsApp) em um vídeo vertical com a capa num círculo, a onda ou as barras animadas no ritmo da fala e a legenda automática. | sim |
| [Escolher a transição entre os trechos](#escolher-a-transição-entre-os-trechos) | Muda como um trecho entra a partir do anterior (corte seco, fade, deslize, zoom de passagem, chicote) e o ritmo dessa troca (linear, suave ou mola). | sim |
| [Dar um acabamento de cinema ao vídeo](#dar-um-acabamento-de-cinema-ao-vídeo) | Aplica um acabamento visual pronto, por nome (cinema, quente, frio, preto e branco, vintage), com vinheta, grão, brilho e vazamento de luz. | sim |
| [Pôr efeitos sonoros num instante do vídeo](#pôr-efeitos-sonoros-num-instante-do-vídeo) | Põe sons curtos (whoosh, pop, clique, riser, impacto) num instante marcado, ou na entrada de um texto, uma imagem ou uma transição. | sim |
| [Marcar instantes e trechos com marcadores](#marcar-instantes-e-trechos-com-marcadores) | Põe marcadores com nome na linha do tempo (um instante ou uma região, com cor e grupo), importa e exporta o `.txt` de marcadores do Audacity, gera marcadores regulares e corta no instante de um marcador. | ainda não: `markers_regular`, `markers_import`, `markers_export` |
| [Trocar o fundo atrás da pessoa](#trocar-o-fundo-atrás-da-pessoa) | Troca o fundo atrás de quem fala por uma cor lisa (branca ou da marca), sem tela verde, recortando a pessoa com uma rede neural. | sim |
| [Pôr o texto atrás da pessoa](#pôr-o-texto-atrás-da-pessoa) | Faz o título grande passar atrás de quem fala e na frente da parede, o efeito de profundidade dos Reels, recortando a pessoa só enquanto o texto aparece. | sim |
| [Pôr uma animação em HTML sobre o vídeo](#pôr-uma-animação-em-html-sobre-o-vídeo) | Põe por cima do vídeo uma animação que a IA escreve como código (HTML, CSS e JavaScript, com três dimensões e Lottie): um título grande, um número que conta, um objeto em 3D girando, um mapa com fotos entrando. | sim |
| [Pôr um infográfico animado no vídeo](#pôr-um-infográfico-animado-no-vídeo) | Põe por cima do vídeo um infográfico pronto que se mexe (um contador, uma barra, uma linha entre dois pontos, uma imagem entrando, uma etiqueta, um grifo à mão ou um emoji animado), escolhido pelo nome e com os valores que você quiser, nas cores e na fonte da marca. | ainda não: `render_infographic_frame` |
| [Fazer o vídeo do casamento com duas câmeras](#fazer-o-vídeo-do-casamento-com-duas-câmeras) | Monta o vídeo de uma cerimônia com duas câmeras sincronizadas pelo áudio, cortando entre elas pelas fases do rito reconhecidas na fala, com cartões de abertura e encerramento. | sim |
| [Fazer vários vídeos de uma planilha](#fazer-vários-vídeos-de-uma-planilha) | Gera um vídeo por linha de uma planilha (CSV, XLSX ou JSON), todos sobre o mesmo modelo de projeto, com validação antes, pausa e retomada. | sim |
| [Exportar o vídeo para outras plataformas](#exportar-o-vídeo-para-outras-plataformas) | Gera o mesmo projeto em vários formatos de uma vez (Reels, Shorts, Facebook, feed), cada um com o tamanho, a zona segura e o limite da plataforma. | sim |
| [Conferir o vídeo antes de publicar](#conferir-o-vídeo-antes-de-publicar) | Roda as checagens automáticas em texto (duração, zona segura, ritmo de leitura, contraste, legendas e o arquivo renderizado) sem gastar tempo olhando imagem. | ainda não: `contact_sheet` |
| [Fazer uma persona falar no vídeo](#fazer-uma-persona-falar-no-vídeo) | Põe uma personagem ilustrada (2D), um personagem 3D ou uma pessoa de verdade, a partir de uma foto (realista), falando no vídeo, em tela cheia ou num canto, com a boca seguindo a fala; nos dois primeiros também há piscadas, gestos e troca de expressão nas marcas que você escolher. | ainda não: `create_persona`, `list_personas` |
| [Gerar uma imagem a partir de uma descrição](#gerar-uma-imagem-a-partir-de-uma-descrição) | Cria uma imagem a partir de um texto, no seu computador, sem internet e sem placa NVIDIA, no formato do vídeo (9:16, 1:1, 4:5 ou 16:9); o uso principal é a **foto da persona realista**, descrita em palavras no lugar de enviada. | ainda não: `generate_image`, `create_persona` |

**Tarefas de voz e áudio**

| Quero | O que entrega | Agente local |
| --- | --- | --- |
| [Narrar um roteiro com a minha voz](#narrar-um-roteiro-com-a-minha-voz) | Transforma um texto em áudio falado com a sua voz (clonada de uma gravação sua, com a sua autorização) ou com uma voz pronta, e gera a legenda com o tempo de cada fala. | sim |
| [Clonar uma voz](#clonar-uma-voz) | Cria uma voz da biblioteca a partir de uma gravação limpa de quem fala, para usar na narração, na troca de voz e na correção de fala. | sim |
| [Criar uma voz descrevendo como ela soa](#criar-uma-voz-descrevendo-como-ela-soa) | Cria uma voz sem gravação nenhuma, só descrevendo gênero, idade, tom e sotaque. | sim |
| [Ensinar o DMaker a pronunciar um nome](#ensinar-o-dmaker-a-pronunciar-um-nome) | Cadastra como a voz deve falar um termo (uma marca, um nome estrangeiro, uma sigla) sem mudar o que está escrito na legenda. | sim |
| [Narrar um roteiro longo em segundo plano (fila)](#narrar-um-roteiro-longo-em-segundo-plano-fila) | Põe um roteiro longo (audiobook, manual narrado, vários roteiros) numa fila que narra um item por vez, retoma de onde parou e separa por capítulos. | sim |
| [Pôr a narração dentro de um vídeo](#pôr-a-narração-dentro-de-um-vídeo) | Coloca a fala sintetizada como voz do vídeo, direto na spec, e usa o texto falado como legenda, sem gerar o áudio antes. | sim |
| [Separar a voz da música e do ruído](#separar-a-voz-da-música-e-do-ruído) | Separa a fala da música e do ruído de fundo de um vídeo ou áudio, em dois arquivos: a voz limpa e o fundo. | sim |
| [Corrigir uma palavra errada sem regravar](#corrigir-uma-palavra-errada-sem-regravar) | Troca uma palavra ou frase dita errado numa gravação pela versão certa, falada com a voz do próprio falante, sem regravar nada. | sim |
| [Trocar a voz de uma gravação inteira](#trocar-a-voz-de-uma-gravação-inteira) | Troca o timbre de quem fala por uma voz da biblioteca, mantendo as palavras, o ritmo, as pausas, a entonação e o fundo. | sim |
| [Verificar se um áudio foi gerado pelo DMaker](#verificar-se-um-áudio-foi-gerado-pelo-dmaker) | Diz se um arquivo de áudio ou vídeo tem voz gerada por IA pelo DMaker, lendo a etiqueta de procedência e, sem ela, a marca d'água inaudível do áudio. | sim |
| [Exportar o áudio de um projeto em WAV, MP3, FLAC e outros formatos](#exportar-o-áudio-de-um-projeto-em-wav-mp3-flac-e-outros-formatos) | Grava só o som do projeto, sem imagem nenhuma, em WAV, MP3, FLAC, OGG, Opus, M4A ou AIFF, com as etiquetas do arquivo (artista, título, álbum...) e o volume de saída no alvo que você escolher (redes, podcast ou broadcast). | ainda não: `audio_presets`, `audio_export` |
| [Dividir um áudio em vários arquivos](#dividir-um-áudio-em-vários-arquivos) | Exporta um áudio longo em vários arquivos, um por região de marcador, um por trilha de som (os stems) ou só um trecho, como o "Export Multiple" do Audacity. | ainda não: `markers_regular`, `audio_export` |
| [Importar áudio bruto](#importar-áudio-bruto) | Converte um arquivo de áudio sem cabeçalho (PCM bruto, de um gravador ou de um programa) num WAV na pasta do projeto e o põe como voz gravada, como o "Importar dados brutos" do Audacity. | ainda não: `import_raw_audio` |
| [Fazer um episódio de podcast](#fazer-um-episódio-de-podcast) | Monta um episódio só de áudio com a gravação entre uma música de abertura e uma de encerramento, normalizado a -16 LUFS e gravado como MP3 com as etiquetas do episódio. | ainda não: `audio_export` |

**Edição de áudio**

| Quero | O que entrega | Agente local |
| --- | --- | --- |
| [Aplicar efeitos de áudio em um item ou no master](#aplicar-efeitos-de-áudio-em-um-item-ou-no-master) | Põe uma cadeia de efeitos (Amplificar, Normalizar, Inverter, Reverter e Repetir) no som de qualquer item ou da mistura inteira, sem mexer no arquivo original. | sim |
| [Tirar o chiado de uma gravação (Redução de ruído)](#tirar-o-chiado-de-uma-gravação-redução-de-ruído) | Tira o chiado de fundo de um item a partir de um perfil de ruído, como o Audacity, sem mexer no arquivo original. | ainda não: `noise_profile` |
| [Consertar cliques, voz estourada e pausas longas](#consertar-cliques-voz-estourada-e-pausas-longas) | Tira estalos, reconstrói a voz que estourou, refaz um estalo curtíssimo e encurta as pausas, sem mexer no arquivo original. | sim |
| [Controlar o volume: compressor, limitador, noise gate e loudness](#controlar-o-volume-compressor-limitador-noise-gate-e-loudness) | Aperta a diferença entre o som forte e o fraco, segura os picos num teto, fecha o chiado entre as frases e iguala o volume de duas falas, sem mexer no arquivo original. | ainda não: `audio_effect_action` |
| [Abaixar uma trilha enquanto outra fala (Auto Duck)](#abaixar-uma-trilha-enquanto-outra-fala-auto-duck) | Abaixa o volume de uma trilha (a música, o DJ) enquanto outra (a voz, o celebrante) soa, como o Auto Duck do Audacity, sem mexer no arquivo original. | sim |
| [Fazer fades: curva, fade parcial e fade de estúdio](#fazer-fades-curva-fade-parcial-e-fade-de-estúdio) | Abre e fecha o som de um item com a curva que você escolher, abaixa sem chegar ao silêncio e fecha como fim de música de rádio, sem mexer no arquivo original. | sim |
| [Cruzar o som de dois clipes ou de duas trilhas (crossfade)](#cruzar-o-som-de-dois-clipes-ou-de-duas-trilhas-crossfade) | Cruza o som de dois clipes vizinhos sem trocar a imagem, que continua cortando seca (J-cut e L-cut), ou faz uma trilha sumir enquanto outra entra, sem mexer nos arquivos originais. | sim |
| [Mudar o tom, a velocidade e o andamento, e esticar o som](#mudar-o-tom-a-velocidade-e-o-andamento-e-esticar-o-som) | Afina uma voz sem mudar a duração, encaixa uma música num tempo sem mudar o tom, faz o efeito de disco que perde a rotação e estica um som até virar uma textura etérea, sem mexer no arquivo original. | sim |
| [Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder](#dar-ambiente-e-voz-de-efeito-eco-reverb-distorção-modulação-e-vocoder) | Dá ambiente a uma narração seca, faz voz de telefone ou de rádio, põe eco numa vinheta e transforma a voz em robô, como efeitos do item, sem mexer no arquivo original. | sim |
| [Usar plugins de efeito de terceiros (LV2 e LADSPA)](#usar-plugins-de-efeito-de-terceiros-lv2-e-ladspa) | Usa no som de um item um plugin de efeito que não é do DMaker (um reverb de estúdio, um de-esser), como o menu de efeitos do Audacity faz com LV2 e LADSPA, sem mexer no arquivo original. | ainda não: `audio_plugins` |
| [Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar](#reparar-o-som-de-um-item-silenciar-cortar-envelope-canais-e-deslocar) | Mexe no som de qualquer item como o Audacity mexe numa seleção (silenciar, cortar, desenhar o volume, mexer nos canais, deslocar no tempo, ganho e pan da trilha), sem tocar na imagem nem no arquivo. | sim |
| [Copiar, colar, dividir e juntar trechos de áudio](#copiar-colar-dividir-e-juntar-trechos-de-áudio) | Copia um trecho do som de um item e cola noutro instante como uma voz gravada nova, divide e junta vozes gravadas e apara fora da seleção, tudo apontando para o mesmo arquivo, sem copiá-lo. | sim |
| [Desfazer e refazer uma edição](#desfazer-e-refazer-uma-edição) | Volta a spec exatamente a como estava antes da última edição do `edit_project` (ou refaz a que foi desfeita), com um histórico de até 50 passos guardado na pasta do projeto. | ainda não: `edit_history` |
| [Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar](#editar-o-áudio-na-onda-selecionar-tocar-aplicar-efeito-e-desenhar) | Abre um item de áudio numa onda grande, como o Audacity: seleciona com o mouse, toca em loop, aplica um efeito com prévia e comparação do antes e depois, desenha o envelope e as amostras, e desfaz com Ctrl+Z. | sim |
| [Apagar um som pela frequência: espectrograma e edição espectral](#apagar-um-som-pela-frequência-espectrograma-e-edição-espectral) | Mostra o espectrograma do áudio e apaga um som só naquela faixa de frequência e naquele instante (um apito, o toque de um celular, um plim), sem cortar a fala em volta. | sim |
| [Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch](#equalizar-e-filtrar-o-som-graves-e-agudos-eq-gráfico-passa-alta-e-notch) | Muda o timbre de um item de áudio ou da mistura: graves e agudos, EQ por bandas ou por uma curva, corte do ronco e do zumbido, e predefinições suas. | ainda não: `audio_effect_response`, `audio_effect_presets` |
| [Tratar vários áudios com uma macro: salvar, aplicar a um item e a uma pasta](#tratar-vários-áudios-com-uma-macro-salvar-aplicar-a-um-item-e-a-uma-pasta) | Guarda uma cadeia de efeitos com nome (uma macro), põe a macro num item e a aplica a uma pasta de arquivos de áudio, num trabalho em segundo plano que retoma de onde parou. | ainda não: `audio_effect_presets`, `apply_macro` |
| [Analisar o áudio: estouro, nível, contraste, espectro e sons](#analisar-o-áudio-estouro-nível-contraste-espectro-e-sons) | Mede o som de um item ou da saída final sem mudar nada: acha o que estourou, confere se a fala se destaca da música, desenha o espectro e marca os sons e os silêncios. | ainda não: `audio_analyzers` |
| [Cortar os clipes no ritmo da música](#cortar-os-clipes-no-ritmo-da-música) | Acha as batidas da música e anda o corte entre cada par de clipes para a batida mais perto, sem mudar a duração do vídeo. | ainda não: `cut_on_beat` |
| [Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado](#pôr-a-música-no-andamento-do-projeto-bpm-compasso-régua-em-compassos-e-loop-esticado) | Dá um andamento ao projeto (BPM e compasso), mostra a régua em compassos, encaixa os cortes nos tempos, detecta o BPM de uma música ou loop e a estica, sem mudar o tom, para casar com a grade. | ainda não: `audio_tempo`, `cut_on_beat` |
| [Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura](#gerar-sons-tom-ruído-tons-de-discagem-metrônomo-e-bipe-de-censura) | Cria um som do zero (tom, varredura, ruído, tons de telefone, metrônomo, corda, tambor ou amostras de um texto), solto em arquivo ou na linha do tempo, e bipa uma palavra para censurá-la. | ainda não: `audio_generators`, `audio_generate` |
| [Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem](#gravar-do-microfone-narração-punch-in-hora-marcada-ativada-por-som-e-clonagem) | Grava a voz pelo microfone direto numa trilha de voz gravada, sobre o vídeo e com a latência compensada, regrava um trecho sem perder o antigo, grava numa hora marcada ou só quando há som, recupera a gravação de uma aba que fechou e grava os 15 s de referência para clonar uma voz. | ainda não: `audio_recordings` |

**Tarefas de dublagem e modelos**

| Quero | O que entrega | Agente local |
| --- | --- | --- |
| [Dublar um vídeo para outro idioma](#dublar-um-vídeo-para-outro-idioma) | Traduz a fala de um vídeo ou áudio e a refaz, com a voz clonada de quem fala, no idioma escolhido, mantendo o fundo; você revisa a tradução antes de gerar. | sim |
| [Dublar com mais de uma pessoa falando](#dublar-com-mais-de-uma-pessoa-falando) | Descobre quem fala em cada trecho e dubla cada pessoa com a sua própria voz clonada. | sim |
| [Dublar esticando o vídeo onde a fala não cabe](#dublar-esticando-o-vídeo-onde-a-fala-não-cabe) | Quando a tradução é mais longa que a fala original, estica o vídeo só naquele trecho em vez de acelerar ou cortar a voz. | sim |
| [Exportar as trilhas separadas da dublagem](#exportar-as-trilhas-separadas-da-dublagem) | Exporta a voz dublada, o fundo e a voz original em arquivos separados, para refazer a mixagem em outro editor (Premiere, DaVinci, CapCut). | sim |
| [Ver, baixar e apagar os modelos de IA](#ver-baixar-e-apagar-os-modelos-de-ia) | Mostra cada modelo de IA que o DMaker baixa (tamanho no disco, licença, para que serve), baixa antes de precisar, apaga o que não usa e limpa as sobras. | ainda não: `models` |

<!-- dmaker:fim-gerado indice -->

Procurando por uma palavra? Peça à IA que use a ferramenta `search_manual`, ou rode `dmaker ajuda "sua pergunta"` (seção "Usando com LLM local"): as duas buscam neste manual sem internet.

## O que é o DMaker

O DMaker corta, junta e acelera trechos; reenquadra qualquer vídeo ou imagem para o formato certo; gera cartões, textos, legendas e trilhas; narra roteiros com a sua voz, corrige uma palavra dita errado sem regravar e dubla um vídeo para outro idioma. Ele entrega vídeos prontos para o Instagram (Reels, Stories, Feed), Facebook, YouTube (Shorts e vídeo longo, 1080p ou 4K), TikTok, WhatsApp Status e LinkedIn.

Por baixo, ele usa só ferramentas abertas e locais: o [FFmpeg](https://ffmpeg.org) corta, junta e codifica; o [libass](https://github.com/libass/libass) desenha texto e legendas animadas; o [faster-whisper](https://github.com/SYSTRAN/faster-whisper) transcreve a fala sem mandar nada para a internet; o Pillow gera cartões e fundos; o OmniVoice e o Kokoro falam; o Demucs separa voz e fundo; o Ollama traduz. Tudo fica dentro da pasta do projeto, o clone: nada é instalado no sistema.

### Três formas de usar

| Forma | Como | Quem usa |
| --- | --- | --- |
| Pela IA (Claude Code) | Abra uma sessão do Claude na pasta do DMaker e descreva o pedido em português | Quem quer só descrever o vídeo e receber o arquivo pronto |
| Por um modelo local (Ollama) | `dmaker agent`, `dmaker ajuda` e a pasta `docs/ia` | Tarefas mecânicas e dúvidas sem depender de uma IA em nuvem e sem internet |
| Manualmente | A interface (`dmaker ui`) ou a linha de comando (`dmaker <comando>`) | Quem prefere ver a linha do tempo, ou automatizar |

### O que continua sendo decisão humana

O DMaker não decide sozinho os cortes finos, o ritmo (quando cada trecho troca) nem qual câmera aparece em cada momento: isso é trabalho de edição, seu ou de uma IA maior como o Claude. As exceções são o corte automático de pausas (tarefa "Cortar as pausas de uma gravação falada") e o corte de cerimônia pela fala (tarefa "Fazer o vídeo do casamento com duas câmeras"), que dão um primeiro corte plausível para você revisar.

---

## Instalar pelo instalador (Windows e Linux)

Quem só quer usar o DMaker, sem o código, instala pelo pacote da aba **Releases** do repositório (<https://github.com/DougFSA/DMaker/releases>). O pacote traz tudo: o Python, o FFmpeg, o Chromium, o Ollama (só o programa, nenhum modelo de linguagem) e os modelos de legenda, voz, isolamento de voz e recorte de pessoa. Depois de instalado, o DMaker funciona sem internet. Quem quer mexer no código segue "Instalação passo a passo no Windows", mais abaixo.

O GitHub limita cada arquivo a 2 GiB, então o pacote vem em partes: baixe **todos** os arquivos do seu sistema para a **mesma pasta** (o instalador mais as partes `-1`, `-2`...) e confira o SHA-256 de cada um contra o `SHA256SUMS.txt` ou a tabela das notas da release.

### Instalar no Windows

1. Baixe `DMaker-<versão>-windows-x64.exe` e todas as partes `DMaker-<versão>-windows-x64-N.bin` (cerca de 7 GB no total) para a mesma pasta.
2. Confira cada arquivo: `certutil -hashfile <arquivo> SHA256` e compare com a tabela da release.
3. Execute o `.exe`. Ele **não pede administrador**: instala só para o seu usuário. O assistente mostra as licenças e pergunta a **pasta do programa** (padrão `%LOCALAPPDATA%\Programs\DMaker`), a **pasta dos dados** (projetos, vozes, saídas, cache e modelos; padrão `%LOCALAPPDATA%\DMaker`) e duas opções: um atalho na área de trabalho e o comando `dmaker` no PATH.
4. Abra **DMaker** no menu Iniciar (ele roda `dmaker ui`) ou use o `dmaker.cmd` da pasta do programa. `dmaker doctor --offline` confere o que o pacote levou.

O instalador recusa, com uma mensagem, uma pasta do programa que já tem arquivos de outra coisa (ao desinstalar, o DMaker remove a própria pasta), uma pasta de dados dentro da do programa (ou o contrário) e um caminho tão longo que algum arquivo do pacote passaria dos 260 caracteres do Windows (o limite, uns 100 caracteres, aparece na mensagem; uma pasta curta na raiz do disco sempre serve). Na instalação silenciosa: `DMaker-<versão>-windows-x64.exe /VERYSILENT /SUPPRESSMSGBOXES /DIR="<pasta do programa>" /DADOS="<pasta dos dados>"`; se uma pasta for recusada, o instalador sai com o código 7 e o motivo fica no log (`/LOG=arquivo.log`).

**Atualizar** é rodar o instalador da versão nova por cima: o Python do programa é trocado inteiro, os modelos só são copiados se ainda não existem, e projetos, vozes, saídas e configurações ficam. **Desinstalar**: Configurações, Aplicativos, DMaker (ou o `unins000.exe` da pasta do programa). Ele pergunta se apaga também os dados (o padrão é não, e apaga só o que é do DMaker na pasta); desinstalar em silêncio nunca apaga os dados.

### Instalar no Linux

Ubuntu 22.04 e 24.04 (x64) foram testados.

1. Baixe `DMaker-<versão>-linux-x64.run` e todas as partes `DMaker-<versão>-linux-x64-N.part` (cerca de 7 GB no total) para a mesma pasta, e confira: `sha256sum -c SHA256SUMS.txt --ignore-missing`.
2. Rode `sh DMaker-<versão>-linux-x64.run`. Ele não pede `sudo` e não toca em `/usr`. Com terminal, pergunta as pastas mostrando o padrão; `--sim` aceita tudo sem perguntar; `--programa PASTA` e `--dados PASTA` escolhem as pastas.
3. O programa vai em `~/.local/opt/dmaker`, os dados em `~/.local/share/dmaker`, os comandos `dmaker` e `dmaker-mcp` em `~/.local/bin` e o atalho do menu em `~/.local/share/applications/dmaker.desktop`. Se `~/.local/bin` não está no PATH, a última mensagem diz como pôr.
4. O instalador confere o espaço livre nas duas pastas e as bibliotecas que o Chromium pede. Se faltar alguma, **avisa e mostra o `sudo apt install ...` exato**, e segue (só a composição em HTML e o PDF do manual dependem delas).
5. O **Ollama** só entra se `ollama` ainda não está no PATH: o instalador o extrai no programa, cria o comando `~/.local/bin/ollama` e, onde há systemd de usuário, liga o serviço `dmaker-ollama`; sem systemd, diz para rodar `ollama serve`. Depois: `ollama pull gpt-oss:20b`.

**Atualizar** é rodar o `.run` da versão nova: ele acha a instalação pelo marcador `instalacao.json`, troca o programa e mantém os dados (os modelos só são copiados se não existem). **Desinstalar**: `~/.local/opt/dmaker/desinstalar.sh`. Tira o programa, os comandos e o atalho; o Ollama e o serviço dele só saem se foi o instalador do DMaker que os pôs. Com terminal, pergunta se apaga os dados (o padrão é não); `--sim` nunca apaga; `--apagar-dados` apaga sem perguntar.

O que o Linux não tem: o FFmpeg do pacote do Linux (o build estático do BtbN) **não tem o filtro `ladspa`**, então os plugins **LADSPA** não rodam nele (o `dmaker doctor` mostra "plugins LADSPA: indisponível" como aviso, não como erro, e o render só pula o efeito de plugin LADSPA). Os plugins **LV2** funcionam: o filtro `lv2` está lá, e `bin/ffmpeg-lv2` aponta para o mesmo FFmpeg. Por isso, no Linux, não rode `dmaker setup` para tentar trazer o LADSPA: ele só baixa o FFmpeg do Windows. Para usar LADSPA no Linux, aponte `DMAKER_FFMPEG_LADSPA_DIR` para a pasta de um FFmpeg que tenha o filtro (a do executável ou a que contém `bin/`; o do apt do Ubuntu tem); o `dmaker doctor` diz isso. O resto é igual ao Windows. Depois de instalado, o programa ocupa uns 6 GB e os modelos uns 4,5 GB.

### Ligar o servidor MCP ao Claude Code (a partir do instalado)

O instalado não tem `.venv` nem `.mcp.json`; aponte o Claude Code para o lançador do MCP:

- Windows: `claude mcp add dmaker -- "<pasta do programa>\dmaker-mcp.cmd"`
- Linux: `claude mcp add dmaker -- ~/.local/bin/dmaker-mcp`

### Licença do OmniVoice

Os pesos do OmniVoice (a voz padrão da narração) são **CC BY-NC 4.0**, por causa dos dados de treino: podem ser redistribuídos com atribuição, mas **não podem ser usados com fins comerciais**. O código dele é Apache-2.0. O pacote leva o modelo com esse aviso (no `LICENCAS.txt`, que o instalador mostra, e nas notas da release). Quem monta o pacote pode tirá-lo com `dmaker release build --sem-modelo omnivoice`: ele passa a baixar no primeiro uso (`dmaker models download omnivoice`).

### Montar e publicar o pacote (quem lança a versão)

`dmaker release build` gera os dois instaladores em `releases/v<versão>` (`--plataforma windows|linux|todas`; o Linux é montado num contêiner Docker `ubuntu:22.04`), com o `SHA256SUMS.txt` e as `NOTAS.md`. Depois do release e da tag, `dmaker release publish --versao <X>` sobe tudo para a aba Releases pelo `gh`: recusa sem a tag no `origin`, com a versão do pacote diferente da tag, com arquivo de 2 GiB ou mais ou com SHA-256 que não bate, e pode ser repetido depois de uma queda (só sobe o que falta e, no fim, publica a release que a queda deixou como rascunho).

---

## Instalação passo a passo no Windows

### Pré-requisitos

1. **Python 3.11 ou mais novo.** No PowerShell: `py --version`. Se não aparecer uma versão, instale em <https://www.python.org/downloads/> marcando **Add python.exe to PATH**.
2. **Git**, só para baixar o projeto: <https://git-scm.com/download/win>. Sem Git, baixe o ZIP do repositório e descompacte.
3. **Internet na primeira vez**: o instalador baixa o FFmpeg (cerca de 110 MB) e a fonte Poppins. Os modelos de IA só baixam quando uma função precisa deles (a legenda automática, 470 MB; a voz, vários GB), e depois funcionam sem internet.
4. Para a **voz e a dublagem**: 16 GB de RAM ou mais ajudam muito. Em CPU, sintetizar fala leva dezenas de segundos por segundo de áudio (veja cada tarefa).

### Baixar e instalar

```powershell
# 1. baixe o projeto: o git cria a pasta DMaker dentro da pasta onde você está, que pode ser qualquer uma
git clone https://github.com/DougFSA/DMaker.git
cd DMaker

# 2. rode o instalador: cria o ambiente Python, instala as dependências, baixa FFmpeg e fontes
.\scripts\setup.ps1

# 3. confira se está tudo certo
.\.venv\Scripts\dmaker.exe doctor
.\.venv\Scripts\dmaker.exe --version    # a versão instalada (a mesma da tag do release)
```

O `scripts/setup.ps1` cria o `.venv`, instala o pacote com os extras `dev` e `captions` (`pip install -e ".[dev,captions]"`), roda `dmaker setup` (baixa o FFmpeg completo e a Poppins) e termina com `dmaker doctor`. Se o PowerShell recusar rodar o script (política de execução), rode antes, uma vez: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

O `dmaker doctor` confere o FFmpeg e o libass (sem ele não há texto nem legendas), os filtros necessários, os encoders de hardware (NVENC, AMF, QSV) e qual seria usado com `"encoder": "auto"`, as fontes, as marcas instaladas e se o `faster-whisper`, o Playwright com o Chromium (animação em HTML) e o `mcp` estão presentes.

Para não digitar `.\.venv\Scripts\dmaker.exe` toda vez, ative o ambiente uma vez por janela do PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

A partir daí basta `dmaker <comando>`. **Nunca use o Python global** nem um `dmaker` instalado fora desse ambiente: o projeto só funciona com as dependências do `.venv`.

### Extras opcionais

Cada função pesada tem o seu extra do pip, para quem não a usa não pagar o download:

| Para quê | Como instalar |
| --- | --- |
| Voz, dublagem, isolamento de voz, marca d'água | Primeiro o PyTorch (versão CPU): `pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu`; depois `pip install -e ".[voice]"` |
| Ler planilha `.xlsx` no lote | `pip install -e ".[lote]"` |
| Animação em HTML sobre o vídeo, e exportar o manual em PDF | `pip install -e ".[html]"` (o `.[docs]` traz o mesmo pacote) e depois `dmaker setup --html`, que baixa o Chromium (cerca de 120 MB) para `bin/playwright`, dentro do DMaker |
| Interface nova (Vue) | Node.js instalado e, uma vez, `cd frontend; npm ci; npm run build` |
| Plugins de efeito LV2 (reverb, de-esser e outros de terceiros) | `dmaker setup --plugins`, com a interface fechada, instala o FFmpeg que hospeda o LV2 em `bin/ffmpeg-lv2`. O LADSPA já roda no FFmpeg principal |
| Operador local | O [Ollama](https://ollama.com) instalado e `ollama pull gpt-oss:20b` |

Rodar `.\scripts\setup.ps1` de novo é seguro e atualiza as dependências. Para forçar o download do FFmpeg e das fontes de novo, use `dmaker setup --force`. O `dmaker setup` baixa o FFmpeg completo do gyan.dev (cerca de 170 MB) e confere o SHA-256 contra o que o site publica; se a máquina tinha o essentials de antes, troca por ele sem `--force`, com a interface fechada. Os dois renderizam igual (a saída dos projetos de teste é idêntica byte a byte); o completo traz o filtro `ladspa`.

### Onde fica cada coisa

| Pasta | Conteúdo | No controle de versão? |
| --- | --- | --- |
| `bin/ffmpeg/` | FFmpeg e ffprobe baixados pelo `setup` | Não |
| `bin/ffmpeg-lv2/` | O FFmpeg que hospeda os plugins LV2, baixado por `dmaker setup --plugins` | Não |
| `bin/playwright/` | O Chromium da animação em HTML e do PDF do manual, baixado por `dmaker setup --html` | Não |
| `plugins/`, `plugins.json` | Os plugins LV2 e LADSPA que você pôs para o DMaker (`plugins/lv2`, `plugins/ladspa`) e a lista dos que você desabilitou | Não |
| `assets/fonts/` | Fonte Poppins (licença OFL) | Sim |
| `assets/html/` | three.js e lottie-web (MIT) que as animações em HTML usam, com a licença de cada um | Sim |
| `assets/brands/<nome>/` | `brand.json` de cada marca (cores, fontes, logos, vocabulário, looks) | Sim |
| `assets/sfx/` | Biblioteca de efeitos sonoros, sintetizada pelo DMaker | Sim |
| `assets/voices/` | Suas vozes clonadas e desenhadas (dado pessoal) | Não |
| `cache/mez/` | Mezaninos (trechos já processados), com chave por conteúdo | Não |
| `cache/models/` | Modelos de IA baixados; veja com `dmaker models list` | Não |
| `cache/voice/`, `cache/stems/` | Falas já sintetizadas e vozes separadas do fundo | Não |
| `cache/jobs/<job>/` | Grafo do ffmpeg, ASS gerado e comandos de cada render | Não |
| `projects/<nome>/` | O `spec.json` de cada projeto, mais legendas e sincronia gerados | Não |
| `output/` | Vídeos, narrações, dublagens e exportações do manual | Não |
| `templates/*.json` | Modelos de projeto parametrizados | Sim |
| `docs/` | Este manual, as imagens e a versão para IA local (`docs/ia`) | Sim |

### Atualizar

```powershell
cd <pasta do DMaker>   # a pasta onde você baixou o projeto
git pull
.\scripts\setup.ps1
```

Depois de atualizar a interface nova, rode `cd frontend; npm run build` de novo para as telas novas aparecerem.

---

## Conceitos

### Projeto e spec.json

Um **projeto** é uma pasta em `projects/<nome>/` com um arquivo `spec.json`: a descrição completa do vídeo (fontes, cortes, sobreposições, legendas, áudio, formato de saída). A **spec** é esse arquivo. Tudo no DMaker gira em torno dela: criar um projeto é gerar esse arquivo (na mão, por modelo ou por uma IA); validar, renderizar e exportar o leem; editar pela interface ou por uma operação pontual o grava de volta. A spec é validada por um modelo Pydantic: um campo desconhecido ou um valor do tipo errado é recusado na hora, com uma mensagem dizendo o quê. Todos os campos estão na seção "Referência gerada do código" (campos da spec).

Exemplo mínimo:

```json
{
  "name": "meu-reel",
  "output": { "preset": "instagram/reels" },
  "brand": "medlycare",
  "timeline": [
    { "type": "card", "title": "Sua agenda em um clique", "duration": 3 },
    { "type": "clip", "src": "D:/videos/take1.mp4", "start": 2, "end": 14, "transition": { "type": "fade", "duration": 0.5 } },
    { "type": "image", "src": "print.png", "duration": 4, "motion": "zoom-in" }
  ],
  "overlays": [
    { "type": "image", "src": "logo:symbol", "position": "top-right", "width": 0.11 },
    { "type": "text", "text": "Chega de agenda no papel", "role": "hook", "start": 3, "end": 7 },
    { "type": "progress-bar" }
  ],
  "captions": { "source": "auto", "language": "pt" },
  "audio": { "music": { "src": "trilha.mp3", "volume": 0.18, "ducking": true }, "normalize": "two-pass" }
}
```

### Presets (plataformas)

Um **preset** define o formato de saída: tamanho de tela, quadros por segundo, limite de duração da plataforma e a **zona segura**, a área que a interface de cada rede cobre com legenda, avatar ou botões, onde o DMaker evita pôr texto importante. `dmaker presets` lista todos com os números exatos; o resumo:

| id | tamanho | limite | uso |
| --- | --- | --- | --- |
| `instagram/reels` | 1080x1920 | 180 s | reels (padrão para vertical) |
| `instagram/stories` | 1080x1920 | 60 s | stories |
| `instagram/feed-portrait` | 1080x1350 | 90 s | post 4:5 |
| `instagram/feed-square` | 1080x1080 | 90 s | post 1:1 |
| `instagram/feed-landscape` | 1080x608 | 90 s | post horizontal |
| `facebook/reels` | 1080x1920 | 90 s | reels no Facebook |
| `facebook/stories` | 1080x1920 | 20 s | stories no Facebook |
| `facebook/feed-portrait`, `feed-square`, `feed-landscape` | conforme a proporção | sem limite prático | posts e anúncios |
| `youtube/shorts` | 1080x1920 | 180 s | shorts |
| `youtube/video` | 1920x1080 | sem limite | vídeo longo |
| `youtube/video-4k` | 3840x2160 | sem limite | vídeo longo em 4K |
| `tiktok/video` | 1080x1920 | 600 s | TikTok |
| `whatsapp/status` | 1080x1920 | 30 s | status do WhatsApp |
| `linkedin/feed-square`, `linkedin/feed-landscape` | 1080x1080 / 1920x1080 | 600 s | posts no LinkedIn |

Atalhos aceitos onde se pede um preset: `reels`, `stories`, `shorts`, `youtube`, `feed`, `square`, `tiktok`, `status`, `linkedin`.

### Marca (brand)

Uma **marca** (`"brand": "medlycare"` na spec) aplica cores, fonte, logos e regras de texto de um `assets/brands/<nome>/brand.json`, sem escrever esses valores em cada projeto. Existem três instaladas: `default` (tema neutro, fundo escuro, destaque amarelo nas legendas), `medlycare` (veja "Marca MedlyCare") e `pascom-sjb` (a paróquia, com cartões de layout fixo para casamentos). A marca também pode trazer o vocabulário das legendas, o dicionário de pronúncia da voz, o raio da caixa arredondada e os seus próprios looks.

### Trechos (timeline)

A `timeline` é a lista, em ordem, do que aparece no vídeo. São três tipos:

- **`clip`**: um trecho de vídeo (`src` ou `source`, `start` e `end` em segundos, `speed`, `volume`, reenquadramento e cor);
- **`image`**: uma foto ou print, com `duration` e `motion` (movimento de câmera: `zoom-in`, `zoom-out`, `pan-left`, `pan-right`);
- **`card`**: um cartão gerado no visual da marca (título, subtítulo, variante clara ou escura), ou um layout fixo da marca, ou um fundo liso (`flat`).

Cada trecho pode ter uma `transition` de entrada (como ele chega, vindo do anterior; veja a tarefa "Escolher a transição entre os trechos"), um `look` (acabamento visual pronto; veja "Dar um acabamento de cinema ao vídeo") e ajustes de cor.

### Marcadores (markers)

A lista `markers` da spec nomeia pontos e trechos do **vídeo final**: cada marcador é um instante (`at`) ou uma região (`start` e `end`), com `text`, `color` (`#RRGGBB`) e `group`. Cada grupo é uma trilha de marcadores, como as trilhas de rótulos do Audacity. Os marcadores não mudam a imagem nem o som, e acompanham os cortes e aparas da linha do tempo. Veja a tarefa "Marcar instantes e trechos com marcadores".

### Saída só de áudio

O `output.preset` de um projeto pode ser um **formato de áudio** (`audio/wav`, `audio/mp3`, `audio/flac`, `audio/ogg`, `audio/opus`, `audio/m4a` ou `audio/aiff`): a saída é só um arquivo de som, sem imagem, e a `timeline` pode ficar vazia (a duração vem da voz gravada, da narração e da música). `output.audio_format` ajusta o arquivo (taxa de amostragem, canais, profundidade de bits ou taxa de bits) e `output.metadata` põe as etiquetas (artista, título, álbum, faixa, ano, gênero, comentário); o `audio.target_lufs` continua sendo o volume de saída, com os alvos usuais redes (-14), podcast (-16) e broadcast (-23). Veja a tarefa "Exportar o áudio de um projeto em WAV, MP3, FLAC e outros formatos".

### Sobreposições (overlays)

Ficam por cima da linha do tempo principal, cada uma com o seu intervalo (`start` e `end`): **texto** (com um `role` que define aparência e posição: `hook`, `title`, `subtitle`, `cta`, `lower-third`, `custom`), **imagem** (logo ou PNG), **vídeo** (picture-in-picture: uma segunda fonte em retângulo, cantos redondos ou círculo, com borda e sombra), **barra de progresso**, **audiograma** (a onda ou as barras de um áudio, animadas no ritmo dele) e **composição em HTML** (`type: "html"`: uma animação escrita em HTML, CSS e JavaScript, inclusive três dimensões e Lottie, que o DMaker desenha quadro a quadro, com fundo transparente, por cima do vídeo; no lugar do `src`, `infographic` usa um dos infográficos prontos pelo nome). Uma imagem com `shape: "circle"` aparece recortada num círculo, e um texto ou uma composição em HTML com `layer: "behind-person"` passa atrás da pessoa. Um texto ou uma imagem também pode se encaixar numa **região** nomeada do quadro (`regions`), em vez de uma posição em pixels.

A caixa de fundo de um texto (`box`, que o `cta` e o `lower-third` já trazem) mede o texto como o vídeo o desenha: fica justa em volta da linha mais larga, com a margem `box_padding` igual dos dois lados, e a linha só quebra quando passa da largura permitida (`max_width` do quadro). Um projeto que você já tinha aprovado, renderizado de novo, sai com a caixa mais justa e as linhas mais longas do que antes.

### Legendas

`captions.source: "auto"` transcreve a fala com o Whisper (local) e grava `projects/<nome>/captions.auto.json` (com a confiança de cada palavra) e um `.srt`. O estilo padrão é `karaoke`, com destaque palavra a palavra, como nos Reels. Os outros modos são `classic`, `boxed` e `rounded` (caixa de fundo arredondada por linha, no estilo do TikTok). `vocabulary` e `replacements` corrigem nomes que o Whisper costuma errar. Em vez de `auto`, `source` aceita o caminho de um `.srt` pronto ou `"narration"` (usa o texto da narração).

### Áudio

`audio.music` toca uma trilha de fundo, com `ducking` (abaixa quando há voz); o mesmo projeto, renderizado de novo, sai com o mesmo áudio do começo ao fim, com ou sem ducking. `audio.tracks` são faixas externas (a mesa de som, por exemplo) que seguem os cortes e se misturam ao áudio dos clipes. `audio.narration` põe a fala sintetizada como voz do vídeo, e `audio.voiceover` põe um arquivo de áudio seu (um corte de podcast, um áudio de WhatsApp) como voz, sem precisar de um trecho de vídeo. `audio.sfx` põe efeitos sonoros em instantes marcados. `audio.normalize: "two-pass"` (padrão) mede e ajusta a loudness para -14 LUFS em duas passadas, o alvo comum das redes.

### Fontes de sessão e multicâmera

Para eventos com mais de uma câmera ou um gravador separado, `sources` declara cada fonte do mesmo evento, e `sync: "auto"` descobre, por correlação de áudio, em que instante do relógio da câmera principal cada uma começa. Clipes com `source` (no lugar de `src`) usam esse tempo comum da sessão: trocar de câmera é só trocar o nome. Câmeras que gravam em vários arquivos usam `parts`. A tarefa "Fazer o vídeo do casamento com duas câmeras" mostra o passo a passo.

### Cartões por layout de marca

Uma marca com identidade visual própria (a `pascom-sjb`, com placa floral e fontes cursivas) define cartões fixos no `brand.json`: `layout` e `fields` no lugar de `title` e `subtitle`. É o mecanismo dos cartões de abertura, créditos e encerramento do modelo `casamento-pascom`. O formato dos elementos (`text`, `lines`, `blocks`, `image`) está no `dmaker://guide`.

### Proxies

Vídeos em formatos que o navegador não decodifica (HEVC, ProRes, alguns MOV de câmera) tocam na prévia da interface por um **proxy**: uma cópia leve, 540p em H.264, gerada em segundo plano em `cache/proxy/`. O render final sempre lê o arquivo original. `dmaker proxies <projeto>` gera os que faltam.

### Cache

O DMaker guarda resultados intermediários para reeditar rápido: **mezaninos** (`cache/mez/`: um trecho já cortado, reenquadrado e codificado no tamanho final, por hash de conteúdo, então mudar um campo que não afeta aquele trecho não o invalida), as animações em HTML já desenhadas (também em `cache/mez/`, por hash do HTML, dos arquivos da pasta, do tamanho, da duração e dos dados), proxies, formas de onda, falas sintetizadas, vozes separadas do fundo, os **quadros do editor** (`cache/frames/`: o quadro do projeto num instante, renderizado pelo pipeline de verdade na resolução da prévia e sem áudio, por hash da spec, do quadro pedido e dos arquivos que ele lê; os 24 mais recentes de cada projeto ficam) e, por job, o grafo de filtros e os comandos usados. `dmaker clean` limpa mezaninos, proxies, formas de onda, o áudio da prévia e os quadros do editor; `dmaker clean --jobs` limpa também o histórico de jobs.

### Jobs e saídas

Um **job** é um render ou uma exportação rodando (ou já terminada) em segundo plano, com progresso por etapa. Todo job aparece na interface (ela sobe sozinha se não estiver aberta). Os vídeos renderizados e as miniaturas ficam em `output/`, nomeados `<projeto>__<preset>.mp4` (final) ou `<projeto>__<preset>__preview.mp4` (prévia).

### Voz gerada: marca d'água e etiqueta de procedência

Toda fala que o DMaker sintetiza (narração, correção de fala, troca de voz, dublagem) sai identificável de dois jeitos. A **marca d'água** é um sinal inaudível dentro do áudio (AudioSeal), a última coisa feita na voz, que sobrevive à mixagem, ao ajuste de ritmo e ao AAC do vídeo. A **etiqueta de procedência** é um comentário no contêiner do arquivo (`DMaker: voz gerada por IA (v1); trechos=33.10-34.42`) que diz também em que trechos a voz gerada entra, o que acha uma narração curta dentro de um vídeo longo. A etiqueta some se um programa recodifica o arquivo e descarta os metadados (as redes sociais fazem isso). Áudio que o DMaker não sintetizou (a gravação de um cliente, uma música) nunca é marcado. Para conferir um arquivo, veja a tarefa "Verificar se um áudio foi gerado pelo DMaker". `DMAKER_WATERMARK=0` desliga as duas.

### Glossário

| Termo | O que é |
| --- | --- |
| **Spec** | O arquivo `spec.json` que descreve o vídeo inteiro. Veja "Projeto e spec.json". |
| **Preset** | O formato de saída de uma plataforma (tamanho, limite de duração, zona segura). |
| **Mezanino** | O intermediário de um trecho: já cortado, reenquadrado e codificado no tamanho final, guardado em `cache/mez`. É o que torna a segunda renderização rápida. |
| **Zona segura** | A parte do quadro que o app de cada rede não cobre com botões e legenda. |
| **Prévia (preview)** | Um render rápido, em baixa resolução, para conferir corte, texto e legendas. |
| **Render** | O vídeo final, em qualidade de entrega. |
| **Ducking** | A música abaixar sozinha quando alguém fala. |
| **LUFS** | A medida de volume percebido; as redes normalizam perto de -14. |
| **Job** | Um trabalho em segundo plano (render, narração, dublagem) com progresso. |
| **Ollama** | O programa que roda modelos de linguagem na sua máquina; traduz a dublagem e opera o agente local. |
| **MCP** | O protocolo pelo qual uma IA chama as ferramentas do DMaker (`dmaker mcp`). |
| **Look** | Um acabamento visual pronto, por nome (`cinema`, `quente`...). |
| **Voz clonada** | Uma voz criada a partir de uma gravação de quem fala. Só com a autorização do dono. |
| **Diarização** | Descobrir quem fala em cada momento, para a dublagem usar uma voz por pessoa. |
| **Stems (trilhas separadas)** | Voz dublada, fundo e voz original em arquivos separados, para remixar em outro editor. |

---

## Usando com o Claude (Claude Code)

### Por que abrir a sessão na pasta do DMaker

O Claude Code lê, quando a sessão está na pasta do projeto, o `CLAUDE.md`, a skill `dmaker` em `.claude/skills/dmaker/SKILL.md` (o roteiro de como operar o editor) e o `.mcp.json` (que liga o servidor MCP do DMaker às ferramentas do Claude). Fora dessa pasta nada disso carrega: o Claude não vai saber que o DMaker existe.

### Como pedir

Descreva o que você quer, em português, como pediria a um editor de vídeo:

> "Faz um reel de 30 s desse vídeo, legenda automática, logo do MedlyCare no canto, gancho 'Chega de agenda no papel' e CTA no final. Depois exporta para Shorts."

### O que a IA faz por baixo

Sempre nesta ordem (é o fluxo da skill `dmaker`): entende o pedido; vê os modelos prontos (`list_templates`); cria o projeto (`new_from_template` ou, sem modelo que sirva, `probe_media` e `save_project`); valida (`validate_project`); gera uma prévia (`render_project` com `preview=true`); confere com `qa_report` (só olha imagem se o relatório apontar algo); corrige (`edit_project`, `fix_captions`); e faz o render final e as exportações. Cada tarefa deste manual tem, em "Chamadas das ferramentas", a sequência exata para aquele pedido.

### Como acompanhar

Todo render (pela IA, pela CLI ou pela interface) aparece na interface gráfica: se ela não estiver aberta, sobe sozinha, e o navegador abre no projeto e no job, com a barra de progresso e a etapa em execução. Peça para não abrir (`show_ui=false`) só se você realmente não quiser ver.

### Como pedir ajustes

Depois de ver a prévia, o ajuste é outro pedido em português: "corta o trecho 2 em 5 segundos", "troca a música por essa", "aumenta o logo um pouco". A IA usa `timeline_view` para achar o índice e o tempo certos antes de aplicar a operação, então você não precisa saber o formato da spec.

### Dicas de economia de tokens

- Prefira o modelo pronto (`new_from_template`) a escrever a spec inteira.
- Rode `qa_report` antes de `contact_sheet` e `frames`: as duas últimas devolvem imagens, caras em tokens.
- `read_captions` e `transcribe_media` têm um modo compacto por padrão; use `mode="full"` só quando precisar do texto inteiro, palavra por palavra.
- Em dúvida de como se faz algo, a IA pode chamar `search_manual` e ler só o trecho certo, em vez do manual todo.
- Deixe o `dmaker agent` cuidar de renders repetidos depois que o corte já estiver aprovado.

### MCP em outras ferramentas

O DMaker é um servidor MCP por stdio, então Claude Desktop, Cursor, Windsurf, o LM Studio ou outra sessão do Claude Code também o operam. Para subir à mão: `dmaker mcp`. O projeto já traz o `.mcp.json` para o Claude Code, sem nenhum caminho para editar, e ele funciona com o clone em qualquer pasta (até com espaço no caminho):

```json
{
  "mcpServers": {
    "dmaker": {
      "command": "cmd",
      "args": [
        "/d",
        "/v:on",
        "/s",
        "/c",
        "cd /d !CLAUDE_PROJECT_DIR! 2>nul & if exist .venv\\Scripts\\dmaker.exe (.venv\\Scripts\\dmaker.exe mcp) else (>&2 echo DMaker MCP: .venv\\Scripts\\dmaker.exe nao existe em !cd!. Abra o Claude Code na raiz de um clone que tenha a pasta .venv; veja a instalacao no README. & exit /b 1)"
      ]
    }
  }
}
```

Por que é assim: o Claude Code só expande `${VAR}` no `.mcp.json` com o ambiente dele, e `CLAUDE_PROJECT_DIR` (a raiz do projeto) existe só no ambiente do servidor; também não há campo `cwd` nem regra para `command` relativo. Então quem lê a variável é o `cmd`, já dentro do servidor (a expansão `!...!` aguenta `&`, parênteses e acentos no caminho): ele entra na raiz e roda o `.venv\Scripts\dmaker.exe mcp` do próprio clone, nunca o Python global. Sem a variável, ele usa a pasta atual. Se não achar o `.venv`, o servidor não conecta e a mensagem diz em que pasta procurou (uma sessão aberta num worktree, que não tem `.venv`, cai nesse caso). Numa sessão nova, o Claude Code pede, uma vez, para você aprovar o servidor `dmaker`. Essa forma é para o Windows.

Para o Claude Desktop e as outras ferramentas, que não têm essa variável, escreva o caminho do `dmaker.exe` do seu clone (aqui `<pasta do DMaker>` é a pasta onde você baixou o projeto) em `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "dmaker": { "command": "<pasta do DMaker>\\.venv\\Scripts\\dmaker.exe", "args": ["mcp"] }
  }
}
```

A lista de todas as ferramentas, com os parâmetros, está em "Referência gerada do código". Há também dois recursos (`dmaker://guide`, a referência completa da spec que o Claude lê; e `dmaker://schema`, o esquema JSON da spec) e um prompt, `editar-video`.

---

## Usando com LLM local (Ollama)

Sem internet, quem opera o DMaker pode ser um modelo pequeno rodando na sua máquina. O DMaker oferece quatro coisas para isso: o **agente local** (`dmaker agent` e a tela **Agente** da interface), que chama as ferramentas; a **pasta `docs/ia`**, o manual em arquivos curtos, um por tarefa e um por kit; o **`dmaker ajuda`**, que responde dúvidas com o modelo e a busca no manual; e o **`dmaker doctor --offline`**, que confere se tudo já está baixado.

### Requisitos

- Um servidor de modelo local: o [Ollama](https://ollama.com) no ar (o aplicativo aberto, ou `ollama serve`) ou, por `DMAKER_AGENT_ENGINE=openai`, qualquer servidor compatível com a API da OpenAI (llama.cpp server, LM Studio).
- Um modelo que chame ferramentas: `ollama pull gpt-oss:20b` (padrão). Contexto de 16 mil a 32 mil tokens basta.
- Para anexar PDF na tela Agente: `pip install -e ".[agente]"` (uma vez; `.txt`, `.md`, `.srt` e `.docx` não precisam de nada). Para a imagem ser lida, um modelo com visão instalado, como `ollama pull gemma3:4b` (ele não usa ferramentas, então serve à **Conversa livre**). No modo **Operar**, a imagem anexada também serve como arquivo do vídeo, e o `gpt-oss:20b` basta, mesmo sem enxergar.
- Memória: o `gpt-oss:20b` ocupa cerca de 14 GB. Com 16 GB de RAM, feche o resto; sem placa de vídeo a resposta leva de dezenas de segundos a minutos. Modelos de 30 bilhões de parâmetros (Qwen3-30B-A3B, Qwen3-Coder-30B-A3B) pedem mais memória e não cabem numa máquina de 16 GB.

### Usar sem internet: o passo a passo

1. **Com internet, uma vez**: baixe o que as funções usam. `dmaker doctor --offline` lista cada peça (modelo de linguagem, Whisper, OmniVoice, Demucs, recorte de pessoa, AudioSeal, Chromium do Playwright, sons e fontes), diz onde procurou, o que falha sem ela e o comando para baixar (`dmaker models download <modelo>`, `ollama pull <modelo>`, `dmaker setup --html` para o Chromium, que o DMaker guarda em `bin/playwright`).
2. **Confira de novo**: `dmaker doctor --offline` sai com código 0 e a frase "Tudo pronto: o DMaker funciona sem internet" quando não falta nada.
3. **Desligue a rede e use**: `dmaker agent`, a tela **Agente** da interface ou `dmaker ajuda`. Nada nesse caminho fala com a internet: o modelo, a transcrição, a voz e o render rodam na sua máquina.

### O agente local (`dmaker agent`)

```powershell
dmaker agent                                          # conversa no terminal
dmaker agent --once "liste os templates disponíveis"  # um pedido só
dmaker agent --model qwen3:8b --num-ctx 32768         # outro modelo, por opção
dmaker agent --engine openai --url http://127.0.0.1:8080 --model meu-modelo
```

No modo de conversa: `/sair` encerra, `/limpar` reinicia o histórico e `/ferramentas` lista o que o agente pode usar agora. Cada chamada de ferramenta aparece numa linha discreta (`-> render_project(...)`), e a primeira linha de cada pedido diz o kit escolhido.

**Kits de ferramentas.** O modelo pequeno se perde com dezenas de ferramentas, então cada pedido passa por uma triagem curta que escolhe um kit e o modelo só vê as ferramentas e o manual curto daquele kit. Os kits são: **Edição e render**, **Legendas**, **Voz e narração**, **Dublagem**, **Correção de fala e isolamento**, **Multicâmera**, **Composições e infográficos** e **Lote**. A triagem é por palavras (português com e sem acento) e só chama o modelo quando as palavras não decidem; um pedido que cruza dois kits recebe os dois. O manual de cada kit é o arquivo `docs/ia/agente-<kit>.md`, **gerado** pelo `dmaker manual build` das mesmas tarefas deste manual.

**Receitas.** Três ferramentas do servidor MCP fazem em uma chamada o que seriam várias, para o agente local e para o Claude: `narrate_into_project` (narra o roteiro e o põe no projeto, com a legenda), `cut_pauses_and_caption` (corta pausas e vícios e deixa a legenda, esperando o fim) e `build_explainer_video` (monta o vídeo explicativo dos assuntos).

**Proteções.** O agente confere os argumentos de cada chamada contra o esquema da ferramenta e devolve o erro ao modelo em português simples; nunca usa um caminho de arquivo que não existe e não veio de você nem de uma listagem (ele pergunta); e **pede a sua confirmação** antes do que é longo ou difícil de desfazer: render final, exportar, dublar (gerar o vídeo dublado, ou refazer por cima uma dublagem que já existe e perder as traduções que você revisou), rodar um lote, apagar um trecho, sobrescrever um projeto ou um arquivo. Refazer o corte de um projeto (`autocut` e `cut_pauses_and_caption` com a sobrescrita ligada) só pergunta quando o projeto já existe de verdade, e a pergunta diz o nome dele: pedir a sobrescrita num nome livre não apaga nada e não pergunta. Gravar por cima de um arquivo também pergunta quando a ferramenta grava no lugar padrão, sem você indicar a saída: vale para a narração, a correção de fala, a troca de voz e o isolamento da voz, que usam o mesmo lugar e o mesmo nome que a própria ferramenta usaria. O vídeo dublado e as trilhas da dublagem também: sem a saída indicada, o agente lê o projeto de dublagem para saber onde eles vão e pergunta se já existe um arquivo lá, inclusive no rascunho, que não pede o sim de gerar mas grava por cima do vídeo final. Quando uma chamada tem duas perguntas (gerar o vídeo e sobrescrever o que já existe), o agente faz as duas juntas e o seu sim vale para as duas. Clonar uma voz só acontece se você confirmar que o dono da voz autorizou. No terminal a pergunta aparece na própria conversa; na interface, vira um botão. Sem terminal interativo, tudo que pede confirmação é recusado.

**O que o pedido já diz.** Um modelo pequeno pergunta o que você acabou de escrever. Por isso, antes de o modelo ler o pedido, uma regra simples (sem modelo) acha nele o nome de um projeto que já existe, os arquivos, os intervalos de tempo ("de 0:12 a 0:20", "os primeiros 30 s"), o que está entre aspas, o idioma, a data e o casal, e acrescenta um bloco curto "O que o pedido já diz" com esses dados. Quando o pedido cita um arquivo e nenhum trecho, o bloco avisa que vale o arquivo inteiro; sem nome de projeto, sugere um a partir do arquivo.

**Confirmação por conversa.** Onde não há botão nem terminal para perguntar, a chamada que pede confirmação fica pendente: o modelo faz a pergunta e só um sim claro na mensagem seguinte ("sim", "confirmo", "pode fazer") executa exatamente aquela chamada, com os mesmos argumentos. Resposta com ressalva, negação, pergunta ou outro pedido não executa nada e descarta a pendência. O render em rascunho da dublagem não pede o sim; só o final pede. Preparar a dublagem de um vídeo que ainda não tem projeto também não pede. Se o projeto de dublagem de destino já existe (o do padrão `output/dublagem/<nome>.<idioma>.dub.json` ou o que você indicou), a ferramenta `dub_prepare` recusa sozinha, e só chega a refazê-lo quando o pedido leva `overwrite` ligado; nesse caso o agente pergunta antes, porque preparar de novo escreve por cima e apaga as traduções revisadas. Sem a pergunta respondida com um sim claro, nenhum caminho do agente substitui a dublagem.

**Configuração.** Por variável de ambiente (as opções da linha de comando valem por cima): `DMAKER_AGENT_ENGINE` (`ollama` ou `openai`), `DMAKER_AGENT_MODEL`, `DMAKER_AGENT_URL`, `DMAKER_AGENT_NUM_CTX`, `DMAKER_AGENT_TIMEOUT`, `DMAKER_AGENT_THINK` (`low`, `medium` ou `high`: o esforço de raciocínio dos modelos que o aceitam, como o `gpt-oss`, que não aceita só ligar e desligar; `low` encurta bastante a espera na CPU; `true` ou `false` liga ou desliga o raciocínio dos demais modelos), `DMAKER_AGENT_TEMPERATURE` e `DMAKER_AGENT_SEED` (a temperatura e a semente da resposta; com a mesma semente a resposta se repete) e `DMAKER_AGENT_FREE_HTML` (`1` libera o HTML livre nas composições, só com um modelo que a avaliação mostrou dar conta; sem isso o agente usa só os infográficos prontos).

**O que ele faz bem**: criar projeto a partir de um modelo pronto, validar, gerar prévia, ler o `qa_report`, cortar pausas, narrar, dublar, corrigir uma palavra da fala, legendas, lote e o casamento padrão da PASCOM. **O que fica para o Claude ou para uma pessoa**: decidir cortes e ritmo, escolher a câmera de cada momento e escrever uma spec do zero. A coluna "Agente local" da tabela "Quero fazer X, onde está?" diz, tarefa por tarefa, se ele já tem todas as ferramentas necessárias.

### A tela Agente (interface nova)

A tela **Agente** é a mesma conversa na interface, com as conversas salvas ao lado. Você escreve o pedido, e a resposta aparece ao vivo, com o kit escolhido, cada ferramenta chamada (com a barra de andamento de um render ou de uma transcrição) e a resposta final. Você pode anexar imagem, vídeo, áudio, planilha e documento à mensagem. Ela tem cinco partes.

![A tela Agente: as conversas salvas, a barra com o modo, o modelo e o esforço, o painel Avançado, uma conversa com um documento anexado e um arquivo esperando na caixa de mensagem](img/ui-agente.png)

**A lista de conversas** fica à esquerda (em tela estreita vira uma gaveta, pelo botão **Conversas**) e mostra as conversas salvas, a mais recente primeiro, com o modelo e quando foi a última mensagem. Clique numa para abrir: o histórico volta como estava, e ao recarregar a página ou reiniciar o DMaker a tela volta na conversa que estava aberta. O lápis renomeia no próprio lugar (Enter confirma, Esc desiste) e a lixeira apaga a conversa e os arquivos dela, depois de perguntar; uma conversa que está respondendo não se apaga até você parar a resposta. **Nova conversa** abre uma conversa em branco, que só é salva quando você envia a primeira mensagem; se a conversa aberta ainda não teve mensagem, ela mesma é reaproveitada, para não sobrarem conversas vazias.

**A barra da conversa** escolhe o modo, o modelo e o esforço. O **modo** é **Operar o DMaker** (o agente usa as ferramentas e pede o seu sim antes do que é longo ou difícil de desfazer) ou **Conversa livre** (o modelo só conversa, sem ferramentas); ele se escolhe na conversa nova e fica travado depois da primeira mensagem. O seletor de **Modelo** lista os modelos instalados com o tamanho, e os selos abaixo dizem o que o modelo escolhido faz (**Imagem**, **Ferramentas**, **Raciocínio**). Um modelo que não usa ferramentas aparece com "não opera o DMaker" e só se escolhe na Conversa livre. O aviso de memória vem antes de você enviar: **Memória apertada** só avisa, e um modelo maior que a memória do computador pede a sua confirmação antes de enviar, porque a resposta fica muito lenta. O **Esforço do raciocínio** tem Baixo, Médio e Alto no gpt-oss e Desligado e Ligado nos outros modelos que raciocinam, e some quando o modelo não raciocina. Trocar o modelo ou o esforço vale a partir da mensagem seguinte (trocar de modelo tira o esforço que o modelo novo não tem), e o modelo só muda entre uma resposta e outra.

**A resposta ao vivo** cresce enquanto o modelo escreve. O raciocínio fica num bloco recolhido (**Raciocínio**) que você abre se quiser ler. A linha de status diz a etapa e o tempo decorrido (**Carregando o modelo**, **Lendo o pedido**, **Pensando**, **Escrevendo a resposta** ou **Chamando a ferramenta**): o modelo frio leva cerca de um minuto para carregar, e um pedido que usa ferramentas pode levar vários minutos na CPU. **Parar** interrompe a resposta: o que já chegou fica na conversa, marcado como **interrompida**, e a mensagem seguinte funciona normalmente; se uma ferramenta longa (um render) está rodando, a tela mostra **Parando** até ela terminar. Quando a conversa fica longa demais para o contexto do modelo, os turnos mais antigos deixam de ser lidos pelo modelo e a tela avisa, sem apagar o texto que você vê. Ao reabrir uma conversa em que o DMaker foi fechado no meio de uma resposta, a tela mostra o aviso **Resposta incompleta**, e a pergunta de confirmação que ficou sem resposta aparece como **Não confirmada**, sem botões.

**Os anexos** ficam na caixa de mensagem. O botão **Anexar** abre o seletor de arquivos (vários de uma vez); também dá para arrastar os arquivos para a caixa ou colar uma imagem com `Ctrl+V`, um print por exemplo. Cada arquivo sobe antes da mensagem e vira uma ficha acima da caixa, com o tipo, o nome e o tamanho; o **x** da ficha tira o anexo, e as fichas ficam guardadas com a conversa, mesmo se você recarregar a página ou reiniciar o DMaker. O que o agente faz com cada tipo:

- **Imagem** (PNG, JPG e WebP): segue ao modelo como imagem, e a ficha mostra a miniatura. No modo **Operar o DMaker** ela também é um arquivo de trabalho: entra no pedido como `Arquivo anexado: <caminho>`, como o vídeo, e o agente a usa nas ferramentas, por exemplo em "Cria um projeto chamado teste-foto usando esta foto como imagem", com as confirmações de sempre. Um modelo que não enxerga, como o `gpt-oss:20b`, recebe só o caminho: a tela avisa "O modelo não vê a imagem, mas pode usá-la no vídeo" e o envio segue. Na **Conversa livre** a imagem vai só ao modelo, que precisa enxergar. O arquivo de trabalho fica em `cache/uploads`, e apagar a conversa não o apaga, como no vídeo. Vale o modo na hora do envio: a imagem anexada antes de você trocar de modo ganha o arquivo de trabalho quando a mensagem vai para o Operar.
- **Vídeo e áudio**: entram no pedido como `Arquivo anexado: <caminho>`, e o agente os usa nas ferramentas, com as confirmações de sempre.
- **Planilha** (`.csv` e `.xlsx`): entra como caminho, mais uma prévia das primeiras linhas.
- **Documento** (`.txt`, `.md`, `.srt`, `.docx` e `.pdf`): o texto é lido e entregue ao modelo, cortado em 40% do contexto. Quando corta, a ficha diz, por exemplo, "cortado: 12.400 de 38.000 caracteres". Para ler PDF, rode uma vez `pip install -e ".[agente]"`; `.txt`, `.md`, `.srt` e `.docx` não precisam de nada.

O conteúdo de um arquivo nunca vale como palavra sua: um caminho que só aparece dentro de um documento não é usado pelo agente. Uma mensagem leva no máximo 8 anexos e pode seguir só com os arquivos (com o campo vazio, a conversa mostra "Veja o anexo."). Os avisos vêm antes de enviar e seguram o envio até você resolver: **imagem para um modelo que não lê imagem numa Conversa livre** (a tela sugere os modelos da lista com o selo **Imagem**, com um botão para trocar; no modo Operar não há esse aviso, porque a imagem também é arquivo) e **vídeo ou áudio numa Conversa livre** (ali o arquivo não é usado: é o modo Operar que trabalha com ele). Um arquivo que o servidor recusa (grande demais, formato desconhecido, PDF com senha) mostra o motivo na própria ficha.

**O painel Avançado** fica recolhido abaixo da barra da conversa. **Contexto (tokens)** vai de 512 até o máximo do modelo: mais contexto pede mais memória, e trocar o valor faz o modelo recarregar, o que pode levar alguns minutos. **Temperatura** (de 0 a 2) deixa a resposta mais igual ou mais variada, e **Semente** repete a mesma resposta quando o valor é o mesmo. Campo vazio vale o padrão. As opções valem a partir da mensagem seguinte e ficam salvas com a conversa. Em **Modelo carregado agora** aparece o que o Ollama mantém na memória e quanta memória ocupa, e **Descarregar** o tira de lá: o DMaker recusa enquanto uma resposta usa o modelo (durante uma resposta, a tela pergunta antes de tentar). Com um servidor compatível com a OpenAI, o painel só tem temperatura e semente.

Quando o agente precisa de um sim, ele para e mostra os botões **Confirmar** e **Não fazer** (ou **O dono da voz autorizou** e **Não autorizou**, ao clonar uma voz). Se o servidor do modelo não está respondendo, a tela diz qual endereço tentou e o que abrir.

### Medir o agente: `dmaker agent eval`

`dmaker agent eval` roda a bateria de pedidos reais em português (`tests/data/agent_eval.json`) contra o modelo configurado e gera o relatório por modelo: acerto, média de passos, tempo por pedido, tempo até a primeira resposta e memória do processo do modelo, além de quantos arquivos foram apagados ou sobrescritos sem confirmação (precisa ser zero). Cada pedido roda numa pasta de dados temporária, com mídia sintética. Por padrão as ferramentas pesadas (render, Whisper, dublagem) são simuladas; `--real-tools` as executa de verdade. `--fake` usa um modelo falso que segue o roteiro de cada pedido e serve para validar a própria bateria. O teste lento equivalente fica desligado: `DMAKER_AGENT_EVAL=1` o liga. Modelos grandes demais para a máquina ficam registrados no relatório como "não medidos".

**O que foi medido.** Medido com o `gpt-oss:20b` na CPU de uma máquina de 16 GB (contexto de 16 mil tokens, `DMAKER_AGENT_THINK=low`, ferramentas pesadas simuladas): a primeira rodada acertou 41% (9 de 22) e a final, com o bloco "O que o pedido já diz" e a confirmação por conversa, 82% (18 de 22), com nenhum arquivo apagado ou sobrescrito sem confirmação, 2,5 passos e 374 s por pedido, 9,1 GB de memória do modelo e no máximo 7.101 tokens lidos num passo (o kit de edição, com 21 ferramentas, cabe nos 16 mil). A primeira resposta de um pedido simples leva cerca de 13 s com o kit já em uso e de 3 a 7,5 min ao trocar de kit, porque o prompt de uns 4 mil tokens é lido na CPU. Os pedidos que ainda falham são os em que o modelo pergunta o que a pessoa já disse (a coluna de uma planilha) ou não chama a ferramenta de legendas num projeto sem legendas; a medida oscila de uma rodada para outra em alguns pedidos: repetidos os cinco que oscilaram, quatro passaram (dublagem, casamento, lote e validar) e só o de corrigir legenda falhou de novo. O número oficial é o da rodada completa, e um ou dois acertos a mais ou a menos entre rodadas é esperado.

### Pergunte ao manual: `dmaker ajuda`

```powershell
dmaker ajuda "como dublo um vídeo para inglês?"
dmaker ajuda "como sei se um áudio foi gerado pelo DMaker?" --no-model
```

O comando busca no manual (sem internet, por palavras) os trechos que combinam com a pergunta, pede ao modelo local uma resposta curta em cima deles e **cita a seção** do manual. Se a pergunta é uma tarefa que o agente local já sabe fazer, ele oferece executá-la, entregando ao agente o arquivo de `docs/ia` da tarefa como manual. Um modelo pequeno às vezes mistura o nome de uma ferramenta com um comando (escreve `dmaker dub get`, que não existe); por isso o `dmaker ajuda` confere cada comando `dmaker ...` da resposta contra a CLI e avisa quando algum não existe. Sem o Ollama no ar, `dmaker ajuda` mostra o passo a passo da tarefa e os trechos encontrados, sem resposta do modelo (também com `--no-model`).

### A pasta `docs/ia`: o manual para modelo pequeno

Cada tarefa tem um arquivo curto em `docs/ia`, sempre no mesmo molde: quando usar (com as frases de pedido), o que perguntar antes, as ferramentas MCP na ordem com um exemplo de argumentos válido, o equivalente na CLI, como conferir e os erros comuns. O `llms.txt` é o índice (uma linha por tarefa). Os arquivos são **gerados** deste manual e do código por `dmaker manual build`; nunca se escrevem à mão. A pasta vai junto na instalação, então existe sem internet.

**Open WebUI**: crie uma base de conhecimento (Workspace, depois Knowledge) e envie `llms.txt` e os `.md` de `docs/ia`; no chat, chame a base digitando `#` e escolhendo-a. **LM Studio**: anexe `llms.txt` e o arquivo da tarefa ao chat (clipe de papel ou arrastar), ou cole o arquivo da tarefa no prompt de sistema. Em ambos, os nomes dos menus mudam entre versões: o que vale é entregar o `llms.txt` e o arquivo da tarefa certa ao modelo. Para o modelo chamar as ferramentas de verdade, ligue o servidor MCP (`dmaker mcp`) ao programa, se a versão dele aceitar MCP por stdio.

### Busca: a ferramenta `search_manual`

Qualquer IA ligada ao DMaker pode chamar `search_manual(question, limit)`: devolve os trechos mais relevantes (seção, nota e texto) e a tarefa que mais combina, com o caminho do arquivo de `docs/ia`. A busca é por palavras (BM25), sem modelo de embeddings, então responde na hora e sem internet.

### Limites de velocidade em CPU

Sem placa de vídeo, cada resposta do modelo leva de dezenas de segundos a minutos, e um pedido com várias etapas soma esse tempo a cada chamada. Para prazos curtos ou muitos ajustes finos, prefira o Claude Code.

---

## Usando pela interface gráfica

Há duas interfaces. A **interface nova** (Vue) é a que abre em `/` e faz tudo o que o DMaker faz pela tela: projetos, lote, o editor com player, linha do tempo e layout de tela, a voz, a dublagem, a fila de narrações, os modelos de IA, as saídas, os catálogos e o agente. A **interface clássica** continua em `/classica`, com as mesmas funções, como caminho de reserva: o link **Interface clássica**, no rodapé da barra lateral, leva até ela.

```powershell
cd <pasta do DMaker>   # a pasta onde você baixou o projeto
dmaker ui
```

Abre em <http://127.0.0.1:8765> (`--port` troca a porta; `--no-browser` não abre o navegador). Deixe a janela do PowerShell aberta: `Ctrl+C` encerra. Sem o build do front (`cd frontend; npm run build`), a clássica abre em `/`.

### Interface nova

A barra lateral tem: **Projetos**, **Lote**, **Editor**, **Voz**, **Dublagem**, **Fila**, **Modelos**, **Saídas**, **Transições**, **Looks**, **Infográficos** e **Agente**. Todas funcionam por inteiro. A Voz tem uma aba para cada seção (Vozes, Narração, Pronúncia, Isolar voz, Corrigir fala e Trocar voz) e todas já funcionam por inteiro. Escolha a aba depois de abrir **Voz** na barra lateral. Em tela estreita (abaixo de 768 px, como num celular em pé) a barra lateral vira uma gaveta: ela começa sempre fechada, abre por cima da tela pelo botão de menu da barra de cima e fecha ao escolher uma área, com **Esc** ou com um toque fora dela; enquanto está aberta, a tela por baixo não rola. Nas telas mais largas ela fica fixa, e o mesmo botão a recolhe e a alarga (a escolha fica guardada). Nenhuma tela rola para o lado nessa largura; no editor, os painéis ficam um embaixo do outro e a linha do tempo rola por dentro do próprio painel.

![Tela Projetos da interface nova](img/ui-projetos.png)

- **Projetos**: a lista dos seus projetos (cartões ou tabela, com busca). **Novo projeto** cria a partir de um modelo pronto ou do zero, escolhendo os arquivos. **Cortar gravação** corta pausas e vícios de uma gravação falada. Abrir um projeto leva à tela dele.
- **Tela do projeto**: **Validar** (duração final e avisos), **Conferir qualidade** (o relatório de QA em texto), **Renderizar** (prévia, versão final ou só alguns trechos, em um ou mais formatos), **Abrir no editor** (abre o projeto no editor) e o cartão de **Cortes automáticos** com **Desfazer** em cada corte. Um projeto com spec inválida mostra o motivo e o botão **Abrir no editor para corrigir**. O andamento do render aparece ao vivo: as etapas (**Fontes e sincronização**, **Trechos**, **Legendas**, **Camada de texto**, **Loudness**, **Montagem final** e **Miniatura**, a atual em destaque com o trecho ou a porcentagem), a barra, o tempo decorrido e as últimas linhas do log.
- **Editor**: o projeto aberto para edição, com a barra de ações (**Salvar**, **Desfazer**, **Refazer**, **Validar**, **Prévia**, **Render final**, **Exportar**), o seletor **Tela** (o layout dos painéis) e abas embaixo. **Propriedades** é o formulário da spec em blocos recolhíveis (**Saída**, **Fontes sincronizadas**, **Trechos**, **Sobreposições**, **Legendas** e **Áudio**). **JSON** mostra a spec inteira como texto, a saída para tudo que não tem formulário (look, efeitos sonoros, recorte de pessoa, composições). **Legendas** (aparece quando o projeto tem legendas automáticas) edita o texto de cada frase. **Preview** mostra o vídeo já renderizado, o relatório de QA, a grade de quadros e um quadro num instante. **Salvar** (ou `Ctrl+S`) grava; o selo **Não salvo** avisa quando há mudança, e sair da tela pergunta se descarta. **Validar** e os renders salvam antes. O **Player** (no alto) mostra o quadro na proporção do formato, com o trecho, as imagens e a barra de progresso, o picture-in-picture e o texto, e tem início, quadro anterior e seguinte, **Tocar**, fim, **J**, **K** e **L** (voltar, parar e avançar; repetir o J ou o L dobra a velocidade até 8x), o timecode `HH:MM:SS:QQ` e o volume. O som é o do render: uma mixagem só, feita no servidor com o mesmo grafo de áudio (cortes, partes das fontes, sincronia, volumes, música com trechos e fades, narração já falada, mudos e `mute_clips`), tocada num `<audio>` só enquanto todos os vídeos ficam mudos. Mude o volume de uma faixa ou o mudo de uma trilha e o próximo play já soa diferente, sem recarregar a página. Ao abrir o projeto e depois de cada edição a mixagem leva alguns segundos para ficar pronta, e nesse intervalo o som sai ao vivo, só do que cobre o instante, com o selo **Áudio aproximado**. Vídeo que o navegador não abre ganha um proxy leve (**Gerar proxies**, ou sozinho quando o vídeo falha), e um arquivo que sumiu do disco abre marcado **Fonte não encontrada**, sem derrubar o editor. O player, a linha do tempo e os painéis **Filtros** e **Mídia** formam a bancada do editor, que se organiza pelo **layout de tela** (veja "Editor, layout de tela"); a linha do tempo e os painéis são descritos nos itens seguintes.
- **Editor, linha do tempo**: fica abaixo do player, entre os painéis Filtros e Mídia (com os dois ocultos, ocupa a largura toda da janela). As trilhas, de cima para baixo: **V2** em diante (vídeo sobreposto, o picture-in-picture), **TX** (textos), **GR** (imagens, composições em HTML e barra de progresso), **V1** (os trechos), **A1** (o som de cada clipe), **A2** em diante (faixas de áudio externas, já fatiadas pelos cortes), **NAR** (as narrações, com borda tracejada enquanto a duração ainda é estimada), **MUS** (a música), **CC** (as legendas automáticas) e **MK** (os marcadores, uma trilha por grupo); as de áudio mostram a forma de onda. Num projeto só de áudio (formato `audio/...`) não há trechos de vídeo: a linha do tempo mostra as trilhas de som, e o botão **Exportar áudio** da barra de ações grava o arquivo (veja "Exportar o áudio de um projeto em WAV, MP3, FLAC e outros formatos"). O balão de um item mostra o nome (na narração, a fala inteira e se a duração é real ou estimada), e um item cujo arquivo sumiu aparece listrado de vermelho. A régua marca o tempo: clique ou arraste nela, ou numa faixa vazia, para levar o cursor, que encaixa nas bordas dos itens (botão **Snap**). **Ctrl** com a roda do mouse faz zoom, **Ajustar** faz o vídeo inteiro caber, e a área rola uma página sozinha quando o cursor sai da tela tocando. Clique num item para selecioná-lo (**Ctrl** soma, **Ctrl+A** seleciona os trechos da V1), arraste para mudar de lugar (na V1 muda a ordem; texto, imagem e picture-in-picture deslizam no tempo; a fala da narração muda o início) e puxe a borda para aparar. No cabeçalho de cada trilha, **M** silencia, **H** oculta e **L** bloqueia (item de trilha bloqueada avisa e não deixa mexer). Os marcadores da trilha **MK** se criam com **M** (ou o botão **Marcador**) no cursor, se arrastam, se renomeiam com o duplo clique e se pulam com **vírgula** e **ponto** (veja "Marcar instantes e trechos com marcadores"). A barra de ferramentas tem **Cortar**, **Remover**, **Lift**, **Duplicar**, **Aparar entrada**, **Aparar saída**, **Marcador**, **Snap**, **Ripple: V1**, os botões de zoom, **F** e **M** (escondem e mostram os painéis Filtros e Mídia; a escolha fica guardada no layout de tela) e **?**. Cada edição passa pelo servidor e entra no **Desfazer** (`Ctrl+Z` e `Ctrl+Y`); remover ou duplicar vários itens de uma vez vale um passo só. A tecla **?** abre a lista dos atalhos por categoria: clique numa tecla e aperte a nova para trocá-la (um aviso diz se outra ação já usa essa tecla), e **Restaurar padrões** volta ao original; as trocas ficam guardadas no navegador. Os principais: Espaço toca e pausa, **J**, **K** e **L**, as setas (um quadro), **Home** e **End**, **S** corta no cursor, **X** ou **Delete** remove, **Z** faz o lift, **I** e **O** aparam até o cursor, **M** marca o cursor, **,** e **.** pulam entre os marcadores, **Ctrl+D** duplica, **Ctrl+S** salva, **=**, **-** e **0** dão zoom. Os atalhos não agem enquanto você digita num campo (só o **Ctrl+S** vale ali) nem dentro de janelas.
- **Editor, filtros e mídia**: o painel **Filtros** mostra os grupos de campos do item selecionado na linha do tempo, e os do projeto (**Saída** e **Áudio geral**) quando nada está selecionado. Cada tipo de item tem os seus grupos (o clipe: **Reenquadrar**, **Cor**, **Velocidade**, **Áudio**, **Fade**, **Transição de entrada** e **Rótulo**; a imagem e o cartão, o movimento, a duração e o estilo; o picture-in-picture: tempo, posição, tamanho, forma, opacidade, animação e áudio; o texto, a imagem sobreposta, a barra de progresso, a faixa de áudio, a música e as legendas, cada um com o seu), e o painel só mostra os que já saem do padrão. O botão **+ Filtro** lista os que faltam, e o **×** de um grupo devolve os campos dele ao padrão (um passo só do **Desfazer**); o grupo sem o qual o item não vale (o texto de uma sobreposição de texto, o arquivo da música) não tem o **×**. Selecionar um item da faixa **A1** edita o clipe correspondente da V1. As opções e os limites de cada campo vêm do esquema da spec; texto e número gravam 0,3 segundo depois da última tecla, e a lista e a caixa de marcar gravam na hora. O painel **Mídia** lista as fontes sincronizadas e os arquivos que o projeto usa, com miniatura e duração, e um arquivo ausente do disco aparece marcado. Arraste um item para a linha do tempo: na **V1** ele entra no ponto onde foi solto; em qualquer outra trilha vira um picture-in-picture (vídeo) ou uma imagem sobreposta. Clique num item para selecioná-lo e use **A** (acrescenta ao fim da V1) ou **V** (insere na posição do cursor); o duplo clique e o **Enter** também acrescentam. Os botões **+ Arquivo** (vídeo e imagem entram no fim da V1; áudio vira a música), **Texto** e **Logo** (no cursor), **Cartão** (no fim da V1) e **Música** (escolhe o arquivo da música; se já há música, troca só o arquivo e mantém o volume e os ajustes) criam cada um com um passo do **Desfazer**. Arquivo de áudio não entra na V1 nem como sobreposição.
- **Editor, layout de tela**: o botão **Tela**, na barra do editor, escolhe como os painéis ficam: **Edição** (o padrão: o player em cima; filtros, linha do tempo e mídia embaixo), **Efeitos** (filtros mais largos, sem a mídia), **Áudio** (player pequeno e linha do tempo grande), **Player** (player grande), **Revisão** e **Voz** (abre o estúdio de voz), mais os layouts que você salvar. Arraste a barra de título de um painel e solte sobre outro para trocar os dois de lugar (pelo teclado, foque o ícone de mover do painel e use as setas); arraste os divisores, entre o player e a faixa de baixo, entre as colunas e ao lado da barra lateral, para redimensionar (as setas também movem o divisor que está em foco); o **×** do título e as caixas de **Painéis na tela** escondem e mostram cada painel. **Salvar layout como...** guarda o arranjo de agora com um nome, **Excluir layout atual** apaga o layout salvo que está em uso e **Restaurar padrão** volta ao **Edição**. O layout em uso fica guardado no navegador e os salvos ficam no servidor, então valem também na interface clássica.
- **Editor, caixas no palco**: texto, imagem, picture-in-picture e composição em HTML aparecem no palco do player na **caixa que o servidor calculou**, pela mesma conta do render e do conferir qualidade: o texto onde o render o põe (com `x`, `y`, região e alinhamento à esquerda ou à direita), a imagem e o picture-in-picture pelo centro `x` e `y` quando os dois existem. A composição em HTML aparece só como uma caixa, porque o palco não a desenha. Por cima do palco, cada sobreposição que está na tela no instante do cursor ganha uma caixa com contorno e um rótulo curto (**Texto 1**, **Imagem 2**, **PiP 3**, **HTML 4**; o número é o do cartão em **Sobreposições**). Clicar numa caixa escolhe a sobreposição: o inspetor vai para **Propriedades**, e o cartão dela abre e ganha destaque; clicar num cartão (ou num campo dele) destaca a caixa no palco. O botão **Zona segura**, no fim da barra do player, liga e desliga as margens que o app da rede social cobre, desenhadas pelas medidas do formato do projeto (no Reels, por exemplo, 11,5% em cima e 21,9% embaixo); a caixa que invade a zona segura ganha a cor de aviso, e o nome dela diz de que lado saiu. A barra de progresso e o audiograma ganham caixa, mas não se movem, e a composição em HTML presa a uma palavra da legenda não tem caixa, porque o lugar só se sabe no render. A prévia continua aproximada (o texto sai com a fonte do navegador), e o render é o que vale.
- **Editor, arrastar e redimensionar no palco**: arraste o corpo de uma caixa para mover a sobreposição; um clique sem mexer só a escolhe. A caixa escolhida mostra alças: no **texto** elas mudam a largura da quebra (o `max_width`), as duas bordas juntas no texto centralizado, só a da direita no alinhado à esquerda e só a da esquerda no alinhado à direita, então o ponto em que o texto está ancorado não sai do lugar; na **imagem** e no **picture-in-picture** as alças ficam nos quatro cantos e mudam o tamanho mantendo a proporção, com o canto oposto parado; na **composição em HTML** há alças nas bordas e nos cantos, e cada uma muda só o lado que você puxa. A barra de progresso e o audiograma têm a caixa travada: passe o mouse para ler o motivo; eles não têm alça. Enquanto você arrasta, a caixa anda sem chamar o servidor e o player para; o **ímã** puxa as bordas e o centro da caixa para o centro do quadro, as bordas do quadro e as margens da zona segura, a 8 pixels de tela, e uma linha rosa mostra onde ele está segurando. Segure **Alt** para mover sem ímã e aperte **Esc** para largar o gesto sem mudar nada. A cor de aviso da zona segura acompanha a caixa enquanto ela anda. **Ao soltar**, a mudança vale um passo do **Desfazer** (`Ctrl+Z` e `Ctrl+Y` cobrem o gesto) e o projeto é **gravado na hora**, sem apertar **Salvar**, junto com o que estivesse sem salvar; se o disco tinha mudado, a faixa **O projeto mudou fora do editor** aparece (veja a mudança de fora do editor, abaixo) e o gesto fica na tela como não salvo. Se a caixa saiu da zona segura, o aviso embaixo do palco diz qual sobreposição, o formato e o lado (por exemplo **Texto 1 saiu da zona segura do Instagram Reels, em cima**) e some quando ela volta. Uma sobreposição presa a uma **região** deixa de segui-la no primeiro gesto, e o aviso diz isso: mexer na região moveria as outras sobreposições. O gesto grava só campos que a spec já tem (`x`, `y`, `width`, `height` e `style.max_width`) e tira a `region` e a `position` quando o `x` e o `y` passam a mandar; o picture-in-picture com animação **slide** guarda a posição, porque a direção da entrada vem dela. Na **linha do tempo**, arrastar um bloco, puxar a borda dele ou arrastar o bloco da composição HTML também grava ao soltar. O botão **Ver o quadro real**, no player, e cada gesto solto pedem ao servidor o quadro do cursor desenhado pelo render de verdade (na resolução da prévia, sem som): enquanto ele é feito, o palco continua na composição aproximada e embaixo aparece a etapa em andamento; quando chega, ele cobre o palco, e embaixo aparecem o instante exato do quadro e o que ele não mostra (a legenda automática sem transcrição guardada, por exemplo). Mudar a spec ou o cursor volta à composição aproximada, e **Voltar à prévia aproximada** (ou apertar o botão de novo) também.
- **Editor, mudança de fora do editor**: o Claude (pelo MCP), o agente local e a CLI também gravam o `spec.json`. O editor aberto pergunta ao servidor a cada 2 segundos, só com a aba visível e nunca no meio de uma gravação, se o projeto mudou no disco, e o **Salvar** só grava se o disco ainda está como o editor o leu. Se o projeto mudou e **não há nada sem salvar**, o editor recarrega sozinho, guarda o que estava na tela como um passo do **Desfazer** e avisa **O projeto foi atualizado fora do editor**. Se mudou e **há mudança sem salvar** (ou se o **Salvar** foi recusado por isso), aparece a faixa **O projeto mudou fora do editor (pelo Claude, pelo agente ou pela CLI)** com duas ações: **Recarregar do disco**, que traz a versão do disco e descarta o que não foi salvo (o **Desfazer** ainda a devolve), e **Manter o meu**, que grava a sua por cima da do disco. Nada é apagado sem você escolher. A interface clássica continua gravando como sempre, sem essa conferência.
- **Lote**: o passo a passo de vários vídeos de uma planilha (veja a tarefa "Fazer vários vídeos de uma planilha").
- **Saídas**: os vídeos já gerados, com busca e filtro; assista ali ou baixe.
- **Voz, aba Vozes**: a **Biblioteca** lista as vozes prontas, clonadas e desenhadas, com filtro por marca. Em cada voz, **Ouvir** gera uma amostra curta (um job; a primeira vez carrega o modelo e demora) e toca, **Usar** a escolhe para o roteiro da Narração (a escolha fica guardada) e **Remover** apaga, depois de perguntar (as vozes prontas não saem). O cartão **Nova voz** tem **Clonar** (nome, arquivo de áudio ou microfone, o que é dito, idioma, marca e a caixa de permissão do dono da voz) e **Desenhar** (gênero, faixa etária, tom, sotaque, idioma, marca, voz sussurrada e descrição livre). Veja as tarefas "Clonar uma voz" e "Criar uma voz descrevendo como ela soa".
- **Voz, aba Narração**: escolha a **Voz** (a que você marcou em **Usar** já vem escolhida), o **Idioma**, a **Velocidade** de 0,5 a 2x, uma **Semente** opcional e o **Dicionário de pronúncia**, e escreva o **Roteiro**: a tela estima os caracteres e a duração, e entende `[pausa 1.2]` e `[[termo|pronúncia]]`. **Gerar narração** mostra a etapa e o tempo decorrido, e cada fala toca assim que fica pronta (**Silenciar prévia** cala só a prévia; **Parar** cancela entre duas falas e guarda o que já saiu). O **Resultado** traz o player, **Baixar áudio** e **Inserir no projeto aberto**, que acrescenta a narração em `audio.narration` do projeto aberto, no segundo do campo **Começa em (s)** (em branco, onde está o cursor do editor, se ele está com o projeto aberto, ou logo depois da última narração do projeto), e salva. O **Histórico da sessão** guarda as últimas 30 narrações (Ouvir, Baixar, Reusar texto e Inserir no projeto). **Mandar para a fila** entrega o roteiro à fila de narrações, que roda em segundo plano. Veja as tarefas "Narrar um roteiro com a minha voz" e "Pôr a narração dentro de um vídeo".
- **Voz, aba Pronúncia**: o dicionário de como a voz fala siglas e nomes, global ou de uma marca (**Dicionário**). Cada termo mostra como se fala, o idioma e onde vale; **Ouvir** gera uma frase curta com a voz escolhida na Narração e **Remover** tira o termo depois de perguntar. O cartão **Adicionar termo** pede o **Termo**, o **Falar como** e o **Idioma da fala**. Veja a tarefa "Ensinar o DMaker a pronunciar um nome".
- **Voz, abas Isolar voz, Corrigir fala e Trocar voz**: escolha um arquivo do projeto aberto ou envie um do computador, acompanhe a etapa e o tempo do trabalho, ouça o antes e o depois (a correção toca só o trecho trocado, com 1,5 s de folga) e baixe o resultado. **Usar no projeto** troca o arquivo original pelo novo em tudo que o projeto usa e salva. O resultado e o que você preencheu ficam guardados ao trocar de aba. Veja as tarefas "Separar a voz da música e do ruído", "Corrigir uma palavra errada sem regravar" e "Trocar a voz de uma gravação inteira".
- **Dublagem**: prepara a tradução de um vídeo ou áudio, mostra as falas numa tabela para você corrigir, gera o vídeo dublado, compara com o original e baixa o vídeo, a legenda e as trilhas. Você pode **Parar** qualquer etapa, e a dublagem preparada fica guardada para abrir depois. Veja a tarefa "Dublar um vídeo para outro idioma".
- **Fila**: os roteiros longos que o servidor narra em segundo plano, um por vez; ela roda sozinha enquanto o `dmaker ui` está aberto. A lista se atualiza ao vivo e, em cada item, mostra o estado (Pendente, Rodando, Pausado, Concluído, Cancelado ou Falhou), o andamento (capítulo, fala e quanto falta) e os botões que o estado permite: **Pausar**, **Retomar**, **Cancelar**, **Subir**, **Descer**, **Tentar de novo** e **Remover**. O item pronto traz **Arquivos prontos**, com **Ouvir** (toca ali mesmo) e **Baixar** em cada arquivo. **Importar roteiro** lê um arquivo `.txt`, `.md` ou `.docx` (**Título do item**, formato WAV ou MP3 e **Rascunho**; a voz, o idioma e a velocidade são os que a aba Narração tem escolhidos) e **Limpar concluídos** tira da lista os itens prontos e cancelados, sem apagar os áudios da pasta. Sem nenhum executor ativo, a tela avisa que os itens esperam parados. Veja a tarefa "Narrar um roteiro longo em segundo plano (fila)".
- **Modelos**: a tabela dos modelos de IA, com o **Estado** (baixado, incompleto ou não baixado), o tamanho **No disco**, a **Licença**, para que cada um serve e o que deixa de funcionar sem ele. **Baixar** (ou **Continuar download**, quando ficou pela metade) roda em segundo plano, com a barra e o tempo na própria linha; **Apagar** mostra o aviso do servidor com o que some e quais funções param, e só apaga depois do seu sim; **Medir de novo** refaz a medida do disco. Quando há **Sobras** (arquivos em `cache/models` que nenhum modelo usa), aparece o cartão com a lista, o total e **Apagar sobras**, que também pede confirmação. Veja a tarefa "Ver, baixar e apagar os modelos de IA".
- **Agente**: a conversa com o agente local, com as conversas salvas ao lado (abrir, renomear, apagar), a escolha do modo, do modelo e do esforço, a resposta chegando ao vivo com o raciocínio recolhido, o botão **Parar**, o andamento das ferramentas e os botões de confirmação, os anexos (**Anexar**, arrastar ou colar: imagem, vídeo, áudio, planilha e documento) e o painel **Avançado** (contexto, temperatura, semente e **Descarregar** o modelo da memória). Veja "Usando com LLM local".
- **Transições**, **Looks** e **Infográficos**: catálogos com a prévia de cada um (veja as tarefas "Escolher a transição entre os trechos", "Dar um acabamento de cinema ao vídeo" e "Pôr um infográfico animado no vídeo"); no de infográficos, o formulário monta os campos do esquema do modelo e mostra o quadro com o que você digitou.

![Editor da interface nova: o player em cima; filtros, linha do tempo e mídia embaixo](img/ui-editor.png)

![Menu Tela do editor: os layouts embutidos, os painéis da tela e as ações de salvar, excluir e restaurar](img/ui-editor-layout.png)

Um aviso de **jobs** na barra superior mostra o que está rodando e leva ao andamento. Quando um job termina, um aviso aparece em qualquer tela: o botão dele leva às **Saídas** (renders e exportações, que geram vídeo) ou à tela que disparou o job (voz, dublagem, modelos). Um render disparado pela linha de comando ou pelo MCP abre sozinho a tela do projeto, com o andamento ao vivo; se o editor tem mudanças não salvas, a tela não troca e o aviso oferece o botão **Abrir o projeto**.

### Interface clássica: o editor

![Editor de linha do tempo da interface clássica](img/classica-linha-do-tempo.png)

**Barra superior**: nome do projeto (com **não salvo** quando há mudanças pendentes), o seletor **Tela** (layouts), **Salvar**, **Validar**, o campo **Só os trechos** (render parcial), **Preview**, **Render final** e **Exportar**. **Barra lateral**: **Projetos** (com **Novo projeto**), **Jobs** e **Saídas**. **Abas**: **Linha do tempo**, **Propriedades**, **JSON**, **Preview**, **Voz**, **Modelos** e **Legendas** (aparece quando há legendas automáticas).

**Linha do tempo** (no estilo do Shotcut): o player em cima e as trilhas embaixo (arraste a alça entre os dois para redimensionar). De cima para baixo:

| Trilha | Conteúdo |
| --- | --- |
| `V2`, `V3`... | Sobreposições de vídeo (picture-in-picture) |
| `TX` | Sobreposições de texto |
| `GR` | Sobreposições de imagem e a barra de progresso |
| `V1` | Os trechos principais: vídeo, imagem ou cartão |
| `A1` | Áudio de cada trecho da `V1` |
| `A2`... | Faixas de áudio externas sincronizadas |
| `NAR` | Narrações (com a duração real das falas já sintetizadas; arraste para mudar o início) |
| `MUS` | Música de fundo |
| `CC` | Legendas |

Clique ou arraste na régua para mover o cursor; clique num item para selecionar (`Ctrl` seleciona vários); arraste o meio de um item para mover e as bordas para aparar, com encaixe (snap). A barra de ferramentas tem **Cortar no cursor**, **Remover**, **Lift**, **Duplicar**, **Aparar entrada** e **Aparar saída até o cursor**, **Snap** e o zoom. Cortar, mover, aparar, duplicar e remover são "ripple": a `V1` nunca fica com buracos.

O **player** mostra uma prévia ao vivo aproximada: toca o trecho sob o cursor, as sobreposições de texto e imagem e o picture-in-picture. **Não mostra** transições, movimento de câmera em fotos, legendas, looks, correção de cor nem a troca de fundo: isso só sai no render.

| Aparece na prévia ao vivo | Só aparece no render |
| --- | --- |
| Corte, ordem e duração dos trechos | Transições e looks |
| Sobreposições de texto e imagem | Movimento de câmera em fotos e cartões |
| Picture-in-picture (posição, forma, borda) | Legendas automáticas |
| Áudio dos clipes, da mesa, das faixas externas e da música | Correção de cor e troca de fundo |
| Proxy 540p para vídeos que o navegador não decodifica | Codificação final e miniatura |

**Painéis laterais** (botões `F` e `M`, ou o `×` do painel; o estado é lembrado): **Filtros**, à esquerda, mostra os grupos de campos do item selecionado (ou do projeto) que já saem do padrão, e o botão **+** lista os que ainda não foram aplicados (reenquadrar, cor, velocidade, transição, posição, forma, estilo do texto...); **Mídia**, à direita, lista as fontes e os arquivos usados, com miniatura: arraste para a `V1` para inserir um trecho, ou para uma trilha acima para criar uma sobreposição; os botões **Texto**, **Cartão**, **Logo** e **Música** criam cada um no cursor.

**Mudo, oculto e bloqueio por trilha**: o cabeçalho de cada trilha tem `M` (mudo, nas de áudio), `H` (ocultar, nas de vídeo, texto, imagem e legenda; a `V1` não oculta) e um cadeado (bloqueia seleção e arraste, só na interface). Mudo e oculto ficam salvos na spec e valem também no **render final**.

**Propriedades e JSON**: a aba **Propriedades** tem os campos em formulário (Saída, Fontes sincronizadas, Linha do tempo, Sobreposições, Legendas, Áudio); a aba **JSON** mostra a mesma spec como texto, com **Aplicar** para validar e salvar.

**Legendas**: com legendas automáticas geradas, a aba **Legendas** mostra uma tabela (Início, Fim, Texto) para corrigir; **Salvar legendas** grava. Gere a prévia de novo para ver.

**Preview, Render e Exportar**: **Validar** mostra a duração final e os avisos. **Preview** gera uma versão rápida em baixa resolução, com transições e legendas. O painel **Andamento** mostra cada etapa e a barra de progresso; ao terminar, o vídeo aparece na aba **Preview**, com o **Relatório de QA**, a **Grade de quadros** e **Quadro em t=**. **Render final** gera a versão de entrega; **Exportar** roda o projeto para outros formatos de uma vez.

**Organização da tela**: arraste a barra de título de um painel e solte sobre outro para trocar de lugar; arraste os divisores para redimensionar; o seletor **Tela** traz os layouts Edição, Efeitos, Áudio, Player, Revisão e Voz e os que você salvar (**Salvar layout como...**). Veja o formato em "Anexos".

**Atalhos de teclado** (a lista completa fica na tecla `?`, onde dá para clicar numa tecla e trocá-la; as trocas ficam no navegador):

| Tecla | Ação |
| --- | --- |
| Espaço, `K`, `J`, `L` | Reproduzir ou pausar, pausar, retroceder, avançar (repetir acelera 2x, 4x, 8x) |
| Setas, `Alt` + setas | Um quadro; edição anterior ou próxima |
| `Home`, `End`, `Page Up`, `Page Down` | Início, fim, 1 segundo para trás ou para frente |
| `S` | Cortar no cursor |
| `X` ou `Delete` | Remover (ripple) |
| `Z` | Lift (remove sem deixar lacuna na `V1`) |
| `I`, `O` | Aparar entrada ou saída até o cursor |
| `Ctrl+D`, `Ctrl+A` | Duplicar, selecionar tudo |
| `Ctrl+M`, `Ctrl+H`, `Ctrl+L` | Mudo, ocultar, bloquear a trilha atual |
| `A`, `V` | Acrescentar a mídia selecionada no fim da `V1`, inserir no cursor |
| `=`, `-`, `0`, `Ctrl+P` | Aproximar, afastar, ajustar à janela, alternar encaixe |
| `Ctrl+Z`, `Ctrl+Y`, `Ctrl+S` | Desfazer, refazer, salvar |
| `Escape`, `?` | Limpar a seleção, mostrar a lista |

### Interface clássica: a aba Voz

![Aba Voz da interface clássica](img/classica-voz.png)

A aba **Voz** reúne, em seções, tudo o que fala: **Vozes** (a biblioteca), **Nova voz** (**Clonar** com arquivo ou microfone, **Desenhar** por descrição), **Isolar voz**, **Narração** (com prévia ao vivo e **Parar**), **Fila de narrações**, **Pronúncia**, **Corrigir fala**, **Trocar voz** e **Dublar**. Cada tarefa de voz deste manual diz em qual seção clicar. A aba **Modelos** lista os modelos de IA instalados, o tamanho, a licença, e deixa baixar, apagar e limpar sobras.

---

## Usando pela linha de comando

Todos os comandos são `dmaker <comando>` (sempre o `dmaker` do `.venv`, nunca o Python global). `dmaker <comando> --help` mostra as opções na hora, com a versão instalada, e a lista completa de comandos e opções está em "Referência gerada do código".

### Fluxo típico

```powershell
dmaker presets                                                  # ver os formatos
dmaker probe video.mp4 foto.jpg                                 # inspecionar as fontes
dmaker new meu-reel --preset instagram/reels --src a.mp4 --src b.mp4
dmaker validate projects\meu-reel\spec.json
dmaker render projects\meu-reel\spec.json --preview             # conferir rápido
dmaker qa projects\meu-reel\spec.json                           # relatório de QA em texto
dmaker render projects\meu-reel\spec.json                       # final
dmaker export projects\meu-reel\spec.json youtube/shorts facebook/reels
```

Ou, a partir de um modelo pronto (mais rápido para os casos já cobertos; veja "Criar um projeto a partir de um modelo pronto"):

```powershell
dmaker templates
dmaker new-from-template stories-medlycare meu-story --param print=C:\prints\agenda.png
```

### Escrever a spec na mão (resumo)

Para os casos sem modelo pronto, escreva `projects/<nome>/spec.json`. Os campos principais: `output` (`preset`, `quality`, `encoder`, `fps`), `brand`, `timeline` (`clip`, `image`, `card`), `overlays`, `captions`, `audio`, `sources`, `multicam`, `look`, `regions`. Tempos são sempre em segundos; caminhos relativos partem da pasta da spec (prefira absolutos, com barra `/`). Todos os campos, com tipo, limites e padrão, estão na referência gerada, e os valores aceitos de cada um no `dmaker://guide`. Depois de escrever, sempre `dmaker validate` antes de renderizar.

### Depurar um render

- `dmaker render ... --dry-run` mostra os comandos ffmpeg sem rodar.
- O grafo de filtros fica em `cache/jobs/<job>/graph.pretty.txt`, o texto e as legendas em ASS em `overlay.ass` e os comandos completos em `cmd.txt`.
- Um erro do ffmpeg chega com as últimas linhas do `stderr` e o comando completo.
- `dmaker qa` roda as checagens sem renderizar; com `--output`, confere também um vídeo já renderizado (duração, resolução, quadros pretos, silêncio, loudness).

---

## Tarefas de vídeo

Os exemplos de CLI desta parte supõem que você está na pasta do DMaker (onde você baixou o projeto, com o ambiente ativo) e que os arquivos de exemplo (`gravacao.mp4`, `prints\agenda.png`) estão ali ou que você troca pelo caminho completo.

### Fazer um Reel a partir de uma gravação
<!-- tarefa: reel -->
Transforma uma gravação sua em um vídeo vertical para o Instagram, com legenda automática palavra a palavra, gancho no começo e barra de progresso.

#### Quando usar

Você tem um vídeo falado (celular, webcam) e quer um Reel pronto, sem montar uma linha do tempo. Serve também para Shorts, TikTok e Stories: troque o formato. Para vários trechos, cartões e fotos, use um modelo pronto (tarefa "Criar um projeto a partir de um modelo pronto").

**Pedidos que levam a esta tarefa:**
- "Faz um reel de 30 segundos desse vídeo com legenda"
- "Põe legenda automática e um gancho nesse vídeo e deixa vertical"
- "Transforma essa gravação em short"

#### Antes de começar

- Qual é o arquivo de vídeo (caminho completo) e se é falado em português.
- Em que segundos o Reel começa e termina (o padrão é do início ao fim; Reels aceitam até 180 s).
- Qual frase de gancho aparece nos primeiros 3 segundos, se quiser uma, e o formato (Reels é o padrão).
- Se pediu uma marca (MedlyCare): `brand` com o nome em minúsculas (`medlycare`) e `logo` para pôr o logo. A marca não é o gancho.

#### Pela IA

Diga ao Claude (ou ao agente local, veja a coluna "Agente local" do índice): "Faz um Reel de 30 segundos de `gravacao.mp4`, com legenda automática e o gancho 'Três erros ao gravar em casa'." Ele confere a gravação, monta uma prévia, lê o relatório de QA e só então renderiza a versão final. A primeira legenda baixa o modelo do Whisper (470 MB) e transcreve em cerca de 1 minuto por minuto de gravação.

#### Chamadas das ferramentas

```json
[
  {"tool": "probe_media", "arguments": {"paths": ["C:/videos/gravacao.mp4"]}, "para": "ver duração e orientação da gravação"},
  {"tool": "quick_edit", "arguments": {"src": "C:/videos/gravacao.mp4", "preset": "instagram/reels", "start": 0, "end": 30, "captions": true, "hook": "Três erros ao gravar em casa", "preview": true}, "para": "montar a prévia do Reel com legenda"},
  {"tool": "qa_report", "arguments": {"name_or_path": "quick_gravacao", "output": false}, "para": "conferir zona segura, ritmo e legenda do projeto"},
  {"tool": "quick_edit", "arguments": {"src": "C:/videos/gravacao.mp4", "preset": "instagram/reels", "start": 0, "end": 30, "captions": true, "hook": "Três erros ao gravar em casa"}, "para": "gerar a versão final"},
  {"tool": "qa_report", "arguments": {"name_or_path": "quick_gravacao", "output": true}, "para": "conferir o arquivo final (duração, resolução, loudness)"}
]
```

#### Pela interface

Na interface nova, **Projetos**, **Novo projeto**: dê um nome, deixe o modelo em "Do zero (escolher arquivos)", escolha o formato (`instagram/reels`), a marca, o arquivo de vídeo e marque **Gerar legendas automáticas** (e **Incluir o logo da marca**, se quiser). **Criar projeto** abre a tela do projeto: **Validar**, depois **Renderizar** com a opção **Prévia**, e por fim **Versão final**. O gancho é um texto: abra **Abrir no editor**, use o botão **Texto** do painel **Mídia** (ele entra na trilha `TX`, no cursor) e, em **Filtros**, com o texto selecionado, troque o **Papel** para `hook`.

![Novo projeto na interface nova](img/ui-novo-projeto.png)

#### Pela CLI

```powershell
dmaker probe gravacao.mp4
dmaker quick gravacao.mp4 --preset instagram/reels --start 0 --end 30 --captions --hook "Três erros ao gravar em casa" --preview
dmaker qa projects\quick_gravacao\spec.json
dmaker quick gravacao.mp4 --preset instagram/reels --start 0 --end 30 --captions --hook "Três erros ao gravar em casa"
dmaker qa projects\quick_gravacao\spec.json --output output\quick_gravacao__instagram-reels.mp4
```

O comando mostra o caminho do vídeo gerado em `output/` (a prévia sai com o sufixo `__preview` e em resolução menor de propósito, 540x960; por isso o QA do arquivo só vale para a versão final). Com `--logo --brand medlycare` entra o logo da marca; `--cta "texto"` põe a chamada nos últimos 4 segundos; `--music trilha.mp3` põe a trilha.

#### Como conferir

Abra o MP4 de `output/` e veja as legendas em sincronia e o gancho no topo. `dmaker qa` diz em texto se algo foge da zona segura, do ritmo de leitura ou do contraste; com `--output` e o arquivo **final**, confere também a duração, a resolução, os quadros pretos, o silêncio e a loudness perto de -14 LUFS. Só olhe quadros (`dmaker sheet`) se o relatório apontar algo.

![Quadros de um Reel de exemplo, com legenda e gancho](img/exemplo-reel.jpg)

#### Se der errado

- **"Fonte não encontrada"**: o caminho do vídeo está errado; use o caminho completo.
- **A legenda errou um nome**: veja a tarefa "Corrigir uma palavra errada na legenda".
- **A legenda não aparece**: faltou `--captions`, ou o vídeo não tem fala; a transcrição baixa o modelo na primeira vez e precisa de internet só nessa vez.
- **A legenda ficou torta no vídeo horizontal**: use `--reframe crop` ou `--reframe blur`.
- **O QA avisou "cue longa" ou "baixa confiança"**: são sugestões, não erros; veja a legenda suspeita e, se estiver errada, corrija-a (tarefa da legenda).

### Criar um projeto a partir de um modelo pronto
<!-- tarefa: modelo -->
Cria um projeto completo de um modelo pronto (produto, depoimento, stories, vlog, tutorial, YouTube, explicativo, casamento), passando só o que muda de vídeo para vídeo.

#### Quando usar

O vídeo que você quer já cabe num dos modelos de `templates/`: é o caminho mais rápido e o que o agente local faz melhor. Sem modelo que sirva, escreva a spec (veja "Escrever a spec na mão").

**Pedidos que levam a esta tarefa:**
- "Faz um story com esse print e a pergunta 'Chegou sem hora marcada?'"
- "Monta um reel de produto com esses três prints"
- "Quais modelos de vídeo existem?"

#### Antes de começar

- Que tipo de vídeo é (produto, depoimento, story, vlog, tutorial, explicativo) para escolher o modelo.
- Os arquivos que o modelo pede (prints, vídeos, e a música dos modelos `pessoal-vlog-reel`, `reel-medlycare-depoimento` e `casamento-pascom`) com o caminho completo: são os parâmetros obrigatórios (`list_templates` marca quais). Não há música padrão: sem ela o projeto não é criado, e a mensagem diz qual parâmetro falta (`musica`, ou `trilha` no casamento). Pergunte só o que falta deles.
- Os textos (título, gancho, CTA) têm padrão no modelo: se o usuário não deu um texto, use o padrão e siga em frente, sem perguntar.

#### Pela IA

Peça pelo resultado ("um story com este print e este título"). A IA lista os modelos, escolhe um, cria o projeto passando os parâmetros, valida (a mensagem nomeia o parâmetro que falta), gera a prévia, lê o QA e renderiza. O agente local faz esta tarefa de ponta a ponta.

#### Chamadas das ferramentas

```json
[
  {"tool": "list_templates", "arguments": {}, "para": "escolher o modelo e ver os parâmetros de cada um"},
  {"tool": "new_from_template", "arguments": {"template": "stories-medlycare", "name": "story-dica", "params": {"print": "C:/imagens/agenda.png", "titulo": "Chegou sem hora marcada?", "texto": "A fila de espera organiza quem chega e avisa o profissional"}}, "para": "criar o projeto"},
  {"tool": "validate_project", "arguments": {"name_or_path": "story-dica"}, "para": "ver a duração e os avisos"},
  {"tool": "render_project", "arguments": {"name_or_path": "story-dica", "preview": true}, "para": "gerar a prévia"},
  {"tool": "qa_report", "arguments": {"name_or_path": "story-dica", "output": false}, "para": "conferir antes da versão final"},
  {"tool": "render_project", "arguments": {"name_or_path": "story-dica"}, "para": "gerar a versão final"}
]
```

#### Pela interface

**Projetos**, **Novo projeto**: escolha o **Modelo** na lista; a janela mostra a descrição e um campo para cada parâmetro (obrigatórios marcados). **Criar projeto** abre o projeto; use **Validar**, **Renderizar** (**Prévia**) e **Versão final**.

#### Pela CLI

```powershell
dmaker templates
dmaker new-from-template stories-medlycare story-dica --param print=prints\agenda.png --param titulo="Chegou sem hora marcada?"
dmaker validate projects\story-dica\spec.json
dmaker render projects\story-dica\spec.json --preview
dmaker render projects\story-dica\spec.json
```

`--param chave=valor` repete para cada parâmetro (listas separadas por vírgula); `--params-json '{"titulo": "..."}'` passa tudo de uma vez. Os modelos: `reel-medlycare-produto` (capturas de tela com movimento e CTA), `reel-medlycare-depoimento` (um corte com gancho e crédito), `stories-medlycare` (uma dica sobre um print), `pessoal-vlog-reel` (vídeos em sequência com título e a música que você escolher), `youtube-longo` (abertura, gravação, CTA), `tutorial-tela-webcam` (tela e webcam em picture-in-picture), `explicativo` (veja a tarefa própria), `audiograma` (um áudio com capa, onda e legenda; veja a tarefa própria), `casamento-multicam` e `casamento-pascom` (veja "Fazer o vídeo do casamento com duas câmeras"). `dmaker templates` mostra os parâmetros de cada um.

#### Como conferir

`dmaker validate` mostra a duração final e os avisos (limite da plataforma, regra da marca, arquivo faltando). A prévia em `output/` confirma corte, texto e ritmo. O formato de um arquivo de modelo (para criar um novo) está em `templates/README.md`.

#### Se der errado

- **"parâmetro obrigatório ausente"**: a mensagem nomeia o parâmetro; confira com `dmaker templates`.
- **Arquivo não encontrado**: caminhos relativos partem da pasta do projeto; prefira o caminho completo com barra `/`.
- **Aviso de travessão**: a regra da marca proíbe travessão em texto na tela; troque por vírgula ou dois-pontos.

### Cortar as pausas de uma gravação falada
<!-- tarefa: cortar-pausas -->
Tira as pausas, os vícios de fala e as frases repetidas de uma gravação falada e entrega um projeto de clipes já cortados, com a lista do que saiu.

#### Quando usar

Você gravou falando (entrevista, aula, depoimento) e quer o vídeo sem silêncios e "hum", "né", "ééé". Use no lugar de cortar clipe a clipe à mão.

**Pedidos que levam a esta tarefa:**
- "Corta as pausas dessa gravação"
- "Tira os hum e os silêncios do vídeo"
- "Deixa a entrevista mais enxuta"

#### Antes de começar

- O arquivo (vídeo ou áudio com fala) e o nome do projeto novo.
- A intensidade: `suave` (só pausas), `normal` (pausas e vícios, o padrão) ou `agressiva` (também falsos começos e frases repetidas, ficando com a última tomada).

#### Pela IA

Diga: "Corta as pausas e os vícios de `entrevista.mp4`, intensidade normal." A IA usa a receita `cut_pauses_and_caption`, que corta, deixa a legenda seguindo a fala cortada e espera o fim em uma chamada só; depois mostra a lista dos cortes e você diz quais devolver. A transcrição leva cerca de 1 minuto por minuto de gravação, e cortar de novo a mesma gravação com outra intensidade reaproveita a transcrição. Quem quer só o corte, sem esperar, usa `autocut`.

#### Chamadas das ferramentas

```json
[
  {"tool": "cut_pauses_and_caption", "arguments": {"source": "C:/videos/entrevista.mp4", "name": "entrevista-corte", "intensity": "normal"}, "para": "cortar as pausas e deixar a legenda pronta, esperando o fim"},
  {"tool": "list_cuts", "arguments": {"name_or_path": "entrevista-corte"}, "para": "mostrar o que saiu, com tempo e motivo"},
  {"tool": "undo_cut", "arguments": {"name_or_path": "entrevista-corte", "cut_id": 3}, "para": "devolver ao projeto o corte número 3"},
  {"tool": "render_project", "arguments": {"name_or_path": "entrevista-corte", "preview": true}, "para": "gerar a prévia"},
  {"tool": "qa_report", "arguments": {"name_or_path": "entrevista-corte", "output": false}, "para": "conferir o resultado"}
]
```

#### Pela interface

Interface nova, **Projetos**, **Cortar gravação**: escolha o vídeo ou áudio, o nome do projeto e a **Intensidade**; em **Ajustes** estão a **Pausa mínima (s)** e o **Respiro (s)**; deixe marcada **Legendas automáticas seguindo a fala cortada** se quiser legendas. **Cortar** roda em segundo plano. Dentro do projeto, o cartão **Cortes automáticos** lista cada corte com **Desfazer**.

![Janela Cortar gravação](img/ui-cortar-gravacao.png)

#### Pela CLI

```powershell
dmaker autocut entrevista.mp4 --name entrevista-corte --intensity normal
dmaker cuts entrevista-corte
dmaker uncut entrevista-corte 3
dmaker render projects\entrevista-corte\spec.json --preview
```

`--min-pause` (padrão 0,5 s) é a pausa acima da qual há corte e `--breath` (0,15 s) o silêncio que sobra de cada lado da fala. `--overwrite` refaz um projeto que já existe.

#### Como conferir

`dmaker cuts` lista cada corte com tempo na gravação original, motivo (`silence`, `filler`, `repetition`) e as palavras tiradas. Ouça a prévia nas emendas: cada borda cai no vale de energia mais próximo, sem passar por dentro de uma palavra. As legendas seguem a fala cortada.

#### Se der errado

- **"Nada passou do limite"**: a gravação tem ruído forte ou volume muito baixo; tente `--intensity agressiva` ou uma `--min-pause` menor.
- **O "né" ou o "é" sumiu no meio da frase**: o "né" só sai quando fecha a frase antes de uma pausa; se saiu errado, devolva o corte com `dmaker uncut`.
- **Mexi na linha do tempo e a legenda saiu do lugar**: volte `captions.source` para `"auto"` para transcrever de novo.

### Deixar a legenda em caixa arredondada
<!-- tarefa: legenda-caixa -->
Põe uma caixa de fundo arredondada atrás de cada linha da legenda, no estilo do TikTok, mantendo o destaque da palavra que está sendo falada.

#### Quando usar

Você quer a legenda com caixa de fundo (mais legível sobre imagens claras ou movimentadas) em vez do texto solto com contorno. O mesmo desenho vale para gancho, título e chamada.

**Pedidos que levam a esta tarefa:**
- "Faz a legenda ficar em caixa"
- "Quero a legenda arredondada, estilo TikTok"
- "Põe um fundo atrás da legenda"

#### Antes de começar

- O projeto já tem legendas automáticas (`captions.source` é `auto`, um `.srt` ou `narration`).
- Se quiser cantos mais ou menos redondos, o raio e a margem vêm da marca (`rounded_box_radius` e `rounded_box_padding` no `brand.json`; padrão 28 px na base 1080).

#### Pela IA

Diga: "Deixa a legenda do projeto `meu-reel` em caixa arredondada." A IA muda o modo da legenda para `rounded`, gera a prévia e confere no QA. Para texto sobreposto (gancho, título, CTA), peça "caixa arredondada nesse título".

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "meu-reel", "op": {"type": "set_field", "path": "captions.style.mode", "value": "rounded"}}, "para": "trocar o modo da legenda para caixa arredondada"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "gerar a prévia para ver a caixa"},
  {"tool": "qa_report", "arguments": {"name_or_path": "meu-reel", "output": false}, "para": "conferir que a legenda cabe na zona segura"}
]
```

#### Pela interface

Interface nova, **Editor**, aba **Propriedades**, bloco **Legendas**: em **Estilo** escolha **Caixa arredondada** (as outras são Karaokê, Clássico e Caixa). **Salvar**, depois **Prévia**. Para um texto (gancho, título, CTA), no **Editor**, selecione o texto na linha do tempo: o painel **Filtros**, grupo **Estilo**, só liga a **Caixa de fundo** retangular; o formato arredondado do texto (`"box_shape": "rounded"`) se põe na aba **JSON** do **Editor**.

#### Pela CLI

```powershell
dmaker new meu-reel --preset instagram/reels --src gravacao.mp4
dmaker render projects\meu-reel\spec.json --preview
```

A CLI não tem um comando que mude só o estilo: edite `projects\meu-reel\spec.json` e ponha `"captions": {"source": "auto", "style": {"mode": "rounded", "max_words": 6, "max_chars": 30}}`; depois rode `dmaker validate projects\meu-reel\spec.json` e o render. Num texto, o campo é `"style": {"box_shape": "rounded"}`.

#### Como conferir

Na prévia, cada linha tem a sua caixa, e linhas de larguras diferentes se emendam com curvas suaves; a palavra ativa continua destacada por cima. A cor e a opacidade da caixa seguem `box_color` e `box_alpha`.

![Legenda em caixa arredondada](img/exemplo-legenda-caixa.jpg)

#### Se der errado

- **A caixa não aparece**: o modo continua `karaoke`; confira `captions.style.mode`.
- **A legenda ficou grande demais**: reduza `max_words` e `max_chars`, ou `size`.
- **"Extra inputs are not permitted"**: o nome do campo está errado; veja "Campos da spec" na referência.

### Corrigir uma palavra errada na legenda
<!-- tarefa: corrigir-legenda -->
Troca uma palavra que o Whisper ouviu errado nas legendas automáticas (um nome próprio, um termo técnico) sem transcrever tudo de novo.

#### Quando usar

A legenda saiu com "Medicare" em vez de "MedlyCare", ou com um nome trocado. Isto corrige o **texto da legenda**; para corrigir o que a pessoa **disse** no áudio, veja "Corrigir uma palavra errada sem regravar".

**Pedidos que levam a esta tarefa:**
- "A legenda escreveu o nome errado, corrige"
- "Troca 'medly care' por 'MedlyCare' nas legendas"

#### Antes de começar

- O nome do projeto e as duas grafias: a errada, como saiu, e a certa.

#### Pela IA

Diga: "No projeto `meu-reel`, a legenda trocou MedlyCare por 'medly care'; corrige." A IA lê as legendas suspeitas, aplica a troca em todas as falas e gera a prévia. Para o erro não voltar, ela também pode somar o termo em `captions.vocabulary` ou `replacements`.

#### Chamadas das ferramentas

```json
[
  {"tool": "read_captions", "arguments": {"name_or_path": "meu-reel", "mode": "compact"}, "para": "ver as legendas suspeitas"},
  {"tool": "fix_captions", "arguments": {"name_or_path": "meu-reel", "replacements": {"medly care": "MedlyCare"}}, "para": "trocar a grafia em todas as falas"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "gerar a prévia com o texto corrigido"}
]
```

#### Pela interface

Interface nova, **Editor**, aba **Legendas** (aparece quando o projeto tem legendas automáticas): corrija o texto na tabela (Início, Fim, Texto) e **Salvar legendas**; o tempo das palavras da frase é refeito sozinho. Gere a **Prévia** de novo.

#### Pela CLI

```powershell
dmaker captions gravacao.mp4 --lang pt --model small
```

Este comando só transcreve e grava `.srt` e `.json`. A troca de palavras em um projeto é feita pela IA (`fix_captions`) ou na interface; na CLI, edite `projects\meu-reel\captions.auto.json`/`.srt` ou acrescente o termo em `captions.replacements` na spec.

#### Como conferir

Gere a prévia e procure a palavra: o próximo render usa o texto corrigido, sem transcrever de novo. A transcrição corrigida vale enquanto a fala não mudar: acrescentar ou trocar cartões, imagens e textos não a refaz, e um cartão que empurra a fala (no início do vídeo, por exemplo) leva as legendas junto, no tempo certo. Se a fala mudar (outro corte do clipe, outra fonte, outro modelo), a transcrição é refeita e a versão corrigida fica guardada em `captions.auto.editado-<id>.json`, com um aviso no render, para reaplicar as correções.

#### Se der errado

- **A palavra voltou errada**: acrescente-a em `captions.vocabulary` (nomes) ou `captions.replacements` ("errado": "certo") na spec; a marca já traz o vocabulário dela.
- **Quero refazer a transcrição**: rode o render com `--force`.

### Fazer um vídeo explicativo
<!-- tarefa: explicativo -->
Monta um vídeo de reel em que a gravação de quem explica fica num quadro arredondado embaixo, a área de cima mostra a imagem de cada assunto e o fundo troca a cada assunto.

#### Quando usar

Você grava uma explicação de frente para a câmera e tem uma imagem ou infográfico para cada assunto. A fala nunca é cortada na troca de fundo, porque a gravação é uma só, contínua.

**Pedidos que levam a esta tarefa:**
- "Faz um vídeo explicativo com minha gravação e essas três imagens"
- "Quero o rosto embaixo e o gráfico em cima"

#### Antes de começar

- A gravação (vertical ou horizontal) e a duração dela.
- Os assuntos, em ordem: o segundo em que cada um termina (`fim`), o fundo (`escuro`, `claro`, `bege`, uma cor `#RRGGBB` ou uma imagem), a imagem de cada um, se houver, e o infográfico, se houver (`infografico`: `{"nome": "contador", "parametros": {"ate": 10000}}`, um dos modelos da tarefa "Pôr um infográfico animado no vídeo"). O fim do último assunto é a duração da gravação.
- Os sons de cada assunto, se quiser (`sons`: `[{"som": "whoosh", "em": 0, "volume": 1}]`): `som` é um nome de `dmaker sfx list`, `em` são os segundos desde o começo do assunto (0 se omitido, até o fim dele) e `volume` vai de 0 a 1,5 (1 é o padrão). Cabe um som no meio, como o `ding` do contador.

#### Pela IA

Diga: "Explicativo com `gravacao.mp4` de 60 s: assunto 1 até 20 s com `assunto1.png`, assunto 2 até 40 s com um contador até 10.000 e um ding aos 8 s dele, assunto 3 até 60 s com uma barra até 95 de 400, e um whoosh na entrada de cada um." A IA usa a receita `build_explainer_video`, que cria o projeto pelo modelo `explicativo` e já devolve a duração e os avisos; sem o `fim` dos assuntos, ela divide a gravação em partes iguais. Depois gera a prévia.

#### Chamadas das ferramentas

```json
[
  {"tool": "build_explainer_video", "arguments": {"name": "meu-explicativo", "recording": "C:/videos/gravacao.mp4", "subjects": [{"fim": 20, "fundo": "escuro", "imagem": "C:/imagens/assunto1.png", "sons": [{"som": "whoosh"}]}, {"fim": 40, "fundo": "bege", "infografico": {"nome": "contador", "parametros": {"ate": 10000, "prefixo": "+ de R$"}}, "sons": [{"som": "whoosh"}, {"som": "ding", "em": 8}]}, {"fim": 60, "fundo": "claro", "infografico": {"nome": "barra", "parametros": {"valor": 95, "maximo": 400, "sufixo": "mg", "limite": 400}}}]}, "para": "criar o projeto e conferir duração e avisos"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-explicativo", "preview": true}, "para": "gerar a prévia"}
]
```

#### Pela interface

**Projetos**, **Novo projeto**, **Modelo** `explicativo`: preencha a gravação e a lista de assuntos (um texto JSON, como no exemplo da CLI). **Criar projeto**, **Validar** e **Renderizar** (**Prévia**).

#### Pela CLI

```powershell
dmaker new-from-template explicativo meu-explicativo --param gravacao=gravacao.mp4 --params-json '{"assuntos": [{"fim": 20, "fundo": "escuro", "imagem": "assunto1.png", "sons": [{"som": "whoosh"}]}, {"fim": 40, "fundo": "bege", "imagem": "assunto2.png"}, {"fim": 60, "fundo": "claro"}]}'
dmaker validate projects\meu-explicativo\spec.json
dmaker render projects\meu-explicativo\spec.json --preview
```

Opções do modelo: `foco` (ponto do rosto que o quadro mantém visível; padrão `[0.5, 0.3]`), `legendas` (padrão ligado), `legenda_modo` (`rounded`, `karaoke`, `classic`, `boxed`) e `marca`.

#### Como conferir

O quadro do rosto e a área de cima ficam dentro da zona segura do Reels. `dmaker validate` avisa se a gravação é mais curta que o fim do último assunto. Na prévia, confira que o fundo troca no segundo certo, que a fala segue contínua e que cada som toca no começo do assunto (ou no `em` dele).

#### Se der errado

- **Aviso de gravação mais curta**: o `fim` do último assunto passa da duração do arquivo; corrija o número.
- **Erro `assunto N, som M`**: o nome do `som` não está na biblioteca (a mensagem lista os disponíveis) ou o `em` passa do fim do assunto.
- **Rosto cortado**: ajuste `foco` (em gravação vertical o rosto fica no terço de cima).
- **Imagem fora do lugar**: ela entra inteira e centrada na região `topo`, sem distorcer; use uma imagem com a proporção da área de cima.
- **Aviso `overlays[N].data...` no `validate`**: um parâmetro do infográfico de um assunto está fora do esquema do modelo; a mensagem diz qual e o que é aceito.

### Fazer um audiograma de um áudio
<!-- tarefa: audiograma -->
Transforma um áudio (corte de podcast, entrevista, áudio de WhatsApp) em um vídeo vertical com a capa num círculo, a onda ou as barras animadas no ritmo da fala e a legenda automática.

#### Quando usar

Você só tem o áudio e quer divulgá-lo numa rede social, onde o que roda é vídeo. O vídeo dura o que o áudio toca: o modelo `audiograma` mede o arquivo sozinho.

**Pedidos que levam a esta tarefa:**
- "Faz um audiograma desse corte do podcast com esta capa"
- "Transforma esse áudio de WhatsApp em um vídeo com onda e legenda"
- "Quero um vídeo do episódio 12 com a foto e as barras mexendo no ritmo da fala"

#### Antes de começar

- O arquivo de áudio (`.mp3`, `.wav`, `.m4a`, `.ogg`) e a capa (PNG ou JPG, a foto do episódio ou do convidado), com o caminho completo.
- O título (opcional, sem travessão) e o desenho: `circle` (o padrão, barras em volta da foto), `bars` (barras simétricas embaixo dela) ou `wave` (linha de onda embaixo dela).
- Se há música de fundo junto da voz, peça `seguir=voice`: o desenho então acompanha só a voz e fica parado nas pausas.

#### Pela IA

Diga: "Faz um audiograma de `ep12.mp3` com a capa `capa.jpg`, título 'Episódio 12', desenho em círculo." A IA cria o projeto pelo modelo `audiograma` (que mede o áudio), valida, gera a prévia, lê o relatório de QA e só então renderiza. A legenda sai do próprio áudio, pelo Whisper, no instante em que ele toca.

#### Chamadas das ferramentas

```json
[
  {"tool": "probe_media", "arguments": {"paths": ["C:/audios/ep12.mp3"]}, "para": "conferir que o áudio abre e quanto dura"},
  {"tool": "new_from_template", "arguments": {"template": "audiograma", "name": "episodio-12", "params": {"audio": "C:/audios/ep12.mp3", "capa": "C:/imagens/capa.jpg", "titulo": "Episódio 12", "estilo": "circle"}}, "para": "criar o projeto (a duração do vídeo é a do áudio)"},
  {"tool": "validate_project", "arguments": {"name_or_path": "episodio-12"}, "para": "avisar de áudio que passa do fim do vídeo ou de arquivo ausente"},
  {"tool": "render_project", "arguments": {"name_or_path": "episodio-12", "preview": true}, "para": "gerar a prévia"},
  {"tool": "qa_report", "arguments": {"name_or_path": "episodio-12", "output": false}, "para": "conferir texto, legenda e zona segura"},
  {"tool": "render_project", "arguments": {"name_or_path": "episodio-12"}, "para": "gerar a versão final"}
]
```

#### Pela interface

Interface nova, **Projetos**, **Novo projeto**, **Modelo** `audiograma`: preencha o **audio** e a **capa** (os obrigatórios) e, se quiser, o título, o desenho (**estilo**), o que o desenho acompanha (**seguir**) e o **fundo**. **Criar projeto**, **Validar** e **Renderizar** (**Prévia**). O ajuste fino do desenho (tamanho, posição, raio do círculo) se faz na aba **JSON** do **Editor** (interface nova).

#### Pela CLI

```powershell
dmaker new-from-template audiograma episodio-12 --param audio=ep12.mp3 --param capa=capa.jpg --param titulo="Episódio 12"
dmaker validate projects\episodio-12\spec.json
dmaker render projects\episodio-12\spec.json --preview
dmaker render projects\episodio-12\spec.json
```

`--param estilo=bars` troca o desenho, `--param seguir=voice` faz a onda seguir só a voz, `--param fundo=capa` usa a própria capa, cortada e desfocada, e `--param legendas=false` tira a legenda. Na spec, o áudio é `audio.voiceover` (`{"src": "ep12.mp3"}`, com `start`, `offset`, `end` e `volume`) e o desenho é a sobreposição `audiogram` (`style` `wave`, `bars` ou `circle`).

#### Como conferir

A duração do vídeo é a do áudio. `dmaker validate` avisa quando o áudio passa do fim do vídeo, quando o arquivo não existe e quando `follow: "voice"` não tem voz para seguir. Na prévia, o pico da fala e o pico do desenho caem no mesmo quadro, e o desenho fica parado nas pausas.

#### Se der errado

- **Aviso de áudio que passa do fim**: o fundo precisa durar o que o áudio toca. O modelo `audiograma` mede sozinho; numa spec escrita à mão, meça com `dmaker probe` e use a duração dele.
- **A onda se mexe no silêncio da fala**: há música de fundo e o desenho segue a mistura; use `seguir=voice`.
- **Sem legenda**: o modelo do Whisper baixa na primeira vez (precisa de internet nessa vez); `legendas=false` desliga.
- **Capa esticada**: use uma imagem quadrada; o círculo recorta o maior quadrado central.

### Escolher a transição entre os trechos
<!-- tarefa: transicoes -->
Muda como um trecho entra a partir do anterior (corte seco, fade, deslize, zoom de passagem, chicote) e o ritmo dessa troca (linear, suave ou mola).

#### Quando usar

O corte seco ficou duro, ou você quer um efeito de passagem entre dois trechos. Você pode ver todas as transições antes de escolher.

**Pedidos que levam a esta tarefa:**
- "Põe uma transição de zoom entre o segundo e o terceiro trecho"
- "Quais transições existem? Mostra"
- "Quero a troca com efeito de mola"

#### Antes de começar

- Qual trecho recebe a transição (o número na linha do tempo; o primeiro é 0). A transição é a **entrada** do trecho, vinda do anterior.
- Qual transição e quanto dura (0,3 a 0,6 s costuma bastar).

#### Pela IA

Diga: "No trecho 2 do `meu-reel`, entra com whippan, 0,5 s, curva mola." A IA muda o campo e gera a prévia. As transições de movimento são `crosszoom`, `whippan`, `blurslide`, `filmburn` e `lightleak`; as do xfade incluem `fade`, `wipeleft`, `slideleft`, `circleopen`, `zoomin`. Som na troca: `"sound": true` (veja "Pôr efeitos sonoros num instante do vídeo").

#### Chamadas das ferramentas

```json
[
  {"tool": "timeline_view", "arguments": {"name": "meu-reel"}, "para": "achar o índice do trecho"},
  {"tool": "edit_project", "arguments": {"name": "meu-reel", "op": {"type": "set_field", "path": "timeline.2.transition", "value": {"type": "whippan", "duration": 0.5, "curve": "spring"}}}, "para": "trocar a entrada do trecho 2"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "ver a transição na prévia"}
]
```

#### Pela interface

Interface nova, **Transições**: o catálogo mostra a folha de quadros da troca entre dois clipes de teste, com busca, filtro por tipo (movimento ou xfade) e seletor de **Curva de tempo**. Para aplicar, no **Editor** selecione o trecho na linha do tempo e use o painel **Filtros**, grupo **Transição de entrada** (se o grupo não aparece, **+ Filtro** o adiciona).

![Catálogo de transições](img/ui-transicoes.png)

#### Pela CLI

```powershell
dmaker transitions list --kind movimento
dmaker transitions sheet whippan --curve spring
```

A folha de contato vai para `output\transitions`. Para aplicar, ponha em `timeline[N]` da spec `"transition": {"type": "whippan", "duration": 0.5, "curve": "spring"}`.

#### Como conferir

A transição só aparece no render (a prévia ao vivo do player não a mostra). Gere a prévia e olhe o instante da troca. Transição consome tempo: a duração final é a soma dos trechos menos as transições, e `dmaker validate` mostra.

#### Se der errado

- **Nome desconhecido**: confira com `dmaker transitions list`.
- **A troca não passa de metade do trecho**: a duração é limitada à metade de cada trecho; trechos muito curtos pedem transição mais curta.
- **A mola não "passa do ponto" num wipe ou slide**: numa cortina a curva só acelera e assenta; nas de movimento a mola passa de verdade.

### Dar um acabamento de cinema ao vídeo
<!-- tarefa: looks -->
Aplica um acabamento visual pronto, por nome (cinema, quente, frio, preto e branco, vintage), com vinheta, grão, brilho e vazamento de luz.

#### Quando usar

Você quer o vídeo com "cara de filme" ou uma cor uniforme em todos os trechos, sem ajustar brilho e contraste na mão.

**Pedidos que levam a esta tarefa:**
- "Deixa o vídeo com cara de cinema"
- "Põe um tom quente, de fim de tarde"
- "Faz em preto e branco contrastado"

#### Antes de começar

- O nome do look: `cinema`, `quente`, `frio`, `pb-contraste` ou `vintage` (a marca pode definir outros em `looks` no `brand.json`).
- Se algum trecho deve ficar sem acabamento (um cartão, por exemplo): ele leva `"look": "nenhum"`.

#### Pela IA

Diga: "Põe o look cinema no `meu-reel`." A IA muda o campo `look` do projeto, gera a prévia e confere o tamanho. O look do próprio trecho vence o do projeto, e um trecho com `color` próprio mantém a cor dele.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "meu-reel", "op": {"type": "set_field", "path": "look", "value": "cinema"}}, "para": "aplicar o look a todos os trechos"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "ver o acabamento na prévia"},
  {"tool": "qa_report", "arguments": {"name_or_path": "meu-reel", "output": false}, "para": "conferir o resultado e o tamanho do arquivo"}
]
```

#### Pela interface

Interface nova, **Looks**: cada look aparece ao lado da mesma cena de teste sem acabamento, com o trecho de spec pronto para copiar; o seletor de origem soma os looks de uma marca. Para aplicar, interface nova, **Editor**, aba **JSON**: acrescente `"look": "cinema"` na raiz, **Aplicar** e **Salvar**.

![Catálogo de looks](img/ui-looks.png)

#### Pela CLI

```powershell
dmaker looks list
dmaker looks sheet all
```

As folhas de contato ficam em `output\looks`. Para aplicar, ponha `"look": "cinema"` na raiz da spec e renderize.

#### Como conferir

O look só aparece no render. A **granulação** custa tamanho de arquivo: uns 3 a 4 MB a cada 10 s em 1080x1920, e o look `cinema` inteiro pode passar de 30% a mais. Para um vídeo que precisa ficar leve, use `frio` ou `quente`, que não têm grão. Cada efeito soma de 1 a 5 s de CPU por 10 s de vídeo.

#### Se der errado

- **"look desconhecido"**: o erro vem antes de gastar o render; confira os nomes com `dmaker looks list --brand <marca>`.
- **O look não pegou num trecho**: o trecho tem `color` próprio (mantém a cor) ou `"look": "nenhum"`.
- **Legendas mudaram de cor**: não mudam; texto e legendas ficam por cima do acabamento.

### Pôr efeitos sonoros num instante do vídeo
<!-- tarefa: efeitos-sonoros -->
Põe sons curtos (whoosh, pop, clique, riser, impacto) num instante marcado, ou na entrada de um texto, uma imagem ou uma transição.

#### Quando usar

A entrada de um infográfico, a troca de fundo ou o fim de uma contagem pedem um som. Os sons são sintetizados pelo próprio DMaker e ficam em `assets/sfx`, então funcionam sem internet.

**Pedidos que levam a esta tarefa:**
- "Põe um whoosh quando o gráfico entrar"
- "Quero um som de impacto aos 31 segundos"

#### Antes de começar

- Em que segundo do **vídeo final** o som toca (`at`), ou qual elemento o dispara (texto, imagem, vídeo, transição).
- Qual som: `whoosh`, `whip`, `pop`, `click`, `riser`, `impact` ou `ding`, ou o caminho de um arquivo seu.

#### Pela IA

Diga: "Põe um whoosh aos 12,4 segundos no `meu-reel`." A IA acrescenta o efeito em `audio.sfx` e gera a prévia. O efeito não abaixa a música e fica abaixo da voz; um `riser` deve começar 1,6 s antes da revelação. No vídeo explicativo os sons vão no próprio assunto (`sons`), sem editar o projeto depois: veja "Fazer um vídeo explicativo".

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "meu-reel", "op": {"type": "set_field", "path": "audio.sfx", "value": [{"sound": "whoosh", "at": 12.4}, {"sound": "impact", "at": 31.0, "volume": 1.2}]}}, "para": "marcar os efeitos nos instantes"},
  {"tool": "validate_project", "arguments": {"name_or_path": "meu-reel"}, "para": "avisar de efeito depois do fim do vídeo"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "ouvir na prévia"}
]
```

#### Pela interface

Não existe uma tela de efeitos sonoros. Na interface nova, **Editor**, aba **JSON**, acrescente o bloco `audio.sfx` (ou `"sound": true` num texto), **Aplicar** e **Salvar**.

#### Pela CLI

```powershell
dmaker sfx list
dmaker validate projects\meu-reel\spec.json
```

`dmaker sfx list` mostra a biblioteca; `dmaker sfx build` sintetiza os sons de novo. Na spec: `"audio": {"sfx": [{"sound": "whoosh", "at": 12.4}]}`; no texto, imagem ou vídeo, `"sound": true` toca o som padrão do tipo (`pop` em texto e imagem, `whoosh` em vídeo e transição) na entrada.

#### Como conferir

O efeito entra com atraso exato (12,40 s toca em 12,40 s) e fica 6 dB abaixo do pico da voz. A loudness final continua no alvo. O render parcial (`--segments`) ignora `audio.sfx`.

#### Se der errado

- **"som desconhecido"**: o nome não é da biblioteca nem um arquivo existente; confira com `dmaker sfx list`.
- **Aviso de efeito depois do fim**: o `at` passa da duração do vídeo.
- **Muito baixo ou alto**: ajuste `volume` (0 a 1,5; o padrão 1 é a referência).

### Marcar instantes e trechos com marcadores
<!-- tarefa: marcadores -->
Põe marcadores com nome na linha do tempo (um instante ou uma região, com cor e grupo), importa e exporta o `.txt` de marcadores do Audacity, gera marcadores regulares e corta no instante de um marcador.

#### Quando usar

Você quer nomear um ponto ("aqui entra a música", "trecho bom"), trazer as marcações do Audacity, dividir um áudio em partes iguais ou cortar exatamente num ponto marcado. Os marcadores ficam no tempo do **vídeo final** e acompanham os cortes: cortar 3 s antes de um marcador o puxa 3 s para trás, e o que estava no trecho cortado some, com aviso. Não mudam a imagem nem o som.

**Pedidos que levam a esta tarefa:**
- "Marca o refrão aos 42 segundos"
- "Importa as marcações que eu fiz no Audacity"
- "Divide o episódio em partes de 15 segundos, numeradas"
- "Corta o vídeo no marcador do refrão"

#### Antes de começar

- Para importar, o `.txt` exportado do Audacity (**Arquivo, Exportar, Exportar rótulos**); para exportar, o caminho do `.txt` que o Audacity vai abrir (**Arquivo, Importar, Rótulos**).
- Cada grupo é uma trilha de marcadores: o grupo vazio é a trilha **MK**, e o grupo `análise` vira **MK análise**.

#### Pela IA

Diga: "Marca o refrão aos 42 segundos no `meu-podcast`" (`edit_project` com `marker_add`), "Divide em partes de 15 segundos" (`markers_regular`) ou "Corta no marcador refrão" (`"at": "marker:refrão"`). O `marker:` vale no `at` do `split` (sem `index`, corta o trecho que contém o marcador) e no `start` e `end` do `overlay_span`; nome repetido pede o grupo: `marker:grupo/texto`.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "meu-podcast", "op": {"type": "marker_add", "at": 42.0, "text": "refrão", "color": "#e0a020"}}, "para": "marcar um instante com texto e cor"},
  {"tool": "markers_regular", "arguments": {"name": "meu-podcast", "interval": 15, "prefix": "Parte ", "group": "partes"}, "para": "uma região a cada 15 segundos, numeradas"},
  {"tool": "markers_import", "arguments": {"name": "meu-podcast", "file": "C:/audios/rotulos.txt", "group": "audacity"}, "para": "trazer as marcações do Audacity"},
  {"tool": "edit_project", "arguments": {"name": "meu-podcast", "op": {"type": "split", "at": "marker:refrão"}}, "para": "cortar exatamente no marcador"},
  {"tool": "timeline_view", "arguments": {"name": "meu-podcast"}, "para": "conferir as trilhas MK e os tempos"},
  {"tool": "markers_export", "arguments": {"name": "meu-podcast", "out": "C:/audios/marcadores.txt", "group": "audacity"}, "para": "devolver as marcações ao Audacity"}
]
```

#### Pela interface

Interface nova, **Editor**, linha do tempo: a trilha **MK** (uma por grupo) fica embaixo. **M** ou o botão **Marcador** cria um marcador no cursor e abre o texto (**Enter** confirma, **Esc** desiste). Arraste para mover o instante ou a região e puxe as bordas de uma região; o duplo clique renomeia; **vírgula** e **ponto** pulam entre marcadores; **Delete** remove. Tudo entra no **Desfazer**. O bloco **Marcadores** da aba **Propriedades** corrige tempo, grupo e cor. Importar e exportar o `.txt` é pela CLI ou pela IA.

#### Pela CLI

```powershell
dmaker markers add projects\meu-podcast\spec.json --at 42 --text refrão --color "#e0a020"
dmaker markers regular projects\meu-podcast\spec.json --interval 15 --prefix "Parte " --digits 2
dmaker markers import projects\meu-podcast\spec.json C:\audios\rotulos.txt --group audacity
dmaker markers export projects\meu-podcast\spec.json --out C:\audios\marcadores.txt --group audacity
dmaker markers list projects\meu-podcast\spec.json
dmaker markers remove projects\meu-podcast\spec.json "marker:refrão"
```

Na spec: `"markers": [{"at": 42, "text": "refrão"}, {"start": 60, "end": 75, "text": "verso", "group": "meus"}]`. O arquivo do Audacity tem uma linha por marcador (início, fim e texto separados por tabulação, em segundos com seis casas; o instante repete o tempo): exportar e importar de volta devolve o mesmo arquivo, byte a byte. A quebra de linha é a do sistema, como no Audacity (`--newline lf` ou `crlf` fixa uma).

#### Como conferir

`dmaker markers list` mostra o que ficou. Num áudio de 60 s, `--interval 15` cria 4 regiões. Depois de um corte, o aviso `edit_warnings` do `edit_project` diz quais marcadores saíram; `validate_project` avisa de marcador depois do fim do vídeo e de texto repetido no grupo.

#### Se der errado

- **"há 2 marcadores chamados ..."**: use `marker:grupo/texto` ou renomeie um.
- **"não existe o marcador ..."**: a busca ignora maiúscula, acento e espaço; `timeline_view` lista os marcadores.
- **Linha ignorada ao importar**: o aviso cita a linha do `.txt`; o resto entra.
- **O marcador sumiu depois de um corte**: estava no trecho removido; **Desfazer** (`Ctrl+Z`) o traz de volta.

### Trocar o fundo atrás da pessoa
<!-- tarefa: trocar-fundo -->
Troca o fundo atrás de quem fala por uma cor lisa (branca ou da marca), sem tela verde, recortando a pessoa com uma rede neural.

#### Quando usar

A pessoa gravou de frente, parada, com o fundo bagunçado, e você quer um fundo liso. Funciona melhor com fundo parado; movimentos rápidos podem falhar na borda.

**Pedidos que levam a esta tarefa:**
- "Tira o fundo desse vídeo e põe branco"
- "Troca o fundo atrás da pessoa pela cor da marca"

#### Antes de começar

- Qual trecho (índice na linha do tempo) e a cor do fundo novo (hex ou chave da marca: `primary`, `accent`, `mint`, `white`).
- `resnet50` (padrão) separa melhor; `mobilenetv3` é mais leve e rápido, bom para rascunho.

#### Pela IA

Diga: "No primeiro trecho do `meu-reel`, troca o fundo por branco." A IA acrescenta o recorte no trecho e gera a prévia (o recorte fica em cache: o render final reaproveita).

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "meu-reel", "op": {"type": "set_field", "path": "timeline.0.matte", "value": {"background": "#FFFFFF", "model": "mobilenetv3"}}}, "para": "ligar o recorte no primeiro trecho"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "gerar a prévia com o recorte"},
  {"tool": "qa_report", "arguments": {"name_or_path": "meu-reel", "output": false}, "para": "conferir o resultado"}
]
```

#### Pela interface

Não existe um botão para o recorte: na interface nova, **Editor**, aba **JSON**, ponha o bloco `matte` no clipe, **Aplicar** e **Salvar**. A prévia ao vivo do player não mostra a troca de fundo: gere a **Preview**.

#### Pela CLI

```powershell
dmaker setup
dmaker render projects\meu-reel\spec.json --preview
```

O `dmaker setup` baixa o modelo de recorte (ResNet50, 100 MB; o MobileNetV3 tem 15 MB). Na spec, o clipe leva `"matte": {"background": "#FFFFFF", "model": "mobilenetv3"}`.

#### Como conferir

Veja a borda do cabelo e das mãos na prévia. Gravação com movimento rápido pode "piscar" na borda; nesse caso use `resnet50` ou grave com a pessoa mais parada.

#### Se der errado

- **Modelo não encontrado**: rode `dmaker setup` (ou `dmaker models download rvm-resnet50`).
- **Render lento**: o recorte pesa na CPU; use `mobilenetv3` para rascunho e `downsample` menor.
- **A cadeira ou um objeto some**: use `resnet50`, que separa melhor o que encosta na pessoa.

### Pôr o texto atrás da pessoa
<!-- tarefa: texto-atras -->
Faz o título grande passar atrás de quem fala e na frente da parede, o efeito de profundidade dos Reels, recortando a pessoa só enquanto o texto aparece.

#### Quando usar

O vídeo mostra uma pessoa de frente, com a câmera parada, e você quer um título grande no cenário ("CINCO CAMADAS") com a cabeça e os ombros por cima das letras. O recorte usa a mesma rede neural da troca de fundo e só roda do início ao fim do texto: o resto do vídeo não é tocado.

**Pedidos que levam a esta tarefa:**
- "Põe o título atrás da minha cabeça"
- "Faz aquele efeito de texto atrás da pessoa"

#### Antes de começar

- O trecho tem uma pessoa de frente (cartão e foto não têm: o `validate` avisa) e o texto já está na spec com `start` e `end`. Se ainda não está, crie-o antes (um texto de papel `title`, no meio).
- Custo: perto de 0,5 s por quadro do intervalo em 1080x1920 (3 s de efeito somam uns 50 s ao render final). O recorte fica em cache: trocar só a frase ou a cor do texto não recorta de novo.
- Modelos: o render final usa o `resnet50` (o `dmaker setup` baixa) e a prévia usa o `mobilenetv3`, que baixa na primeira vez (15 MB). Sem internet e sem esse modelo no disco, a prévia usa o `resnet50` (mais lenta) e avisa no log, em vez de falhar.

#### Pela IA

Diga: "No `meu-reel`, o título dos 0 aos 3 segundos deve ficar atrás da pessoa." A IA acha o índice do texto, põe `layer: "behind-person"` nele e gera a prévia. Funciona melhor com a pessoa de frente e a câmera parada.

#### Chamadas das ferramentas

```json
[
  {"tool": "timeline_view", "arguments": {"name": "meu-reel"}, "para": "achar o índice do texto entre as sobreposições"},
  {"tool": "edit_project", "arguments": {"name": "meu-reel", "op": {"type": "set_field", "path": "overlays.1.layer", "value": "behind-person"}}, "para": "pôr o texto atrás da pessoa"},
  {"tool": "validate_project", "arguments": {"name_or_path": "meu-reel"}, "para": "avisar se o intervalo só cobre cartão ou foto"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "ver o efeito na prévia"},
  {"tool": "qa_report", "arguments": {"name_or_path": "meu-reel", "output": false}, "para": "conferir o projeto"}
]
```

#### Pela interface

Não existe um botão para a camada: na interface nova, **Editor**, aba **JSON**, ponha `"layer": "behind-person"` no texto, **Aplicar** e **Salvar** (o campo é preservado ao salvar). A prévia ao vivo do player não mostra o efeito: gere a **Preview**.

#### Pela CLI

```powershell
dmaker validate projects\meu-reel\spec.json
dmaker render projects\meu-reel\spec.json --preview
```

Na spec, o texto leva `{"type": "text", "text": "CINCO CAMADAS", "role": "title", "layer": "behind-person", "start": 0, "end": 3, "position": "center", "style": {"size": 190, "color": "#FFFFFF", "outline": 0}}`. O padrão de `layer` é `"front"`, na frente de tudo.

#### Como conferir

A ordem das camadas, de baixo para cima, é: o vídeo, os textos atrás da pessoa, a pessoa recortada e, por cima, imagens, picture-in-picture, audiogramas, textos comuns e legendas. Veja a borda do cabelo e das mãos na prévia (o `mobilenetv3` é mais grosseiro que o `resnet50` do render final). O ASS dos textos atrás da pessoa fica em `overlay_behind.ass`, na pasta do job.

#### Se der errado

- **Aviso em `overlays[N].layer`**: o intervalo do texto só cobre cartão ou foto; não há pessoa a recortar.
- **A borda piscou**: movimento rápido ou câmera em movimento; o efeito pede a pessoa de frente e a câmera parada.
- **Render lento**: o recorte pesa na CPU; reduza o intervalo do texto ou confira só a prévia.

### Pôr uma animação em HTML sobre o vídeo
<!-- tarefa: animacao-html -->
Põe por cima do vídeo uma animação que a IA escreve como código (HTML, CSS e JavaScript, com três dimensões e Lottie): um título grande, um número que conta, um objeto em 3D girando, um mapa com fotos entrando.

#### Quando usar

Você quer um gráfico ou uma animação que o DMaker não tem pronta (para um contador, uma barra ou uma linha, use antes os infográficos prontos, na tarefa "Pôr um infográfico animado no vídeo"): a Terra em corte com rótulos, uma planta baixa em 3D, quadros inclinados. A IA escreve a animação, você confere um quadro dela e o DMaker a desenha quadro a quadro, com fundo transparente, na região do vídeo que você escolher. A mesma animação sai sempre igual.

**Pedidos que levam a esta tarefa:**
- "Põe na parte de cima um número que conta até 87% e um cubo 3D girando"
- "Faz uma animação em HTML com o título entrando e deixa atrás da pessoa"

#### Antes de começar

- O navegador da animação, instalado uma vez: `pip install -e ".[html]"` e `dmaker setup --html` (Chromium de uns 120 MB em `bin/playwright`). Sem ele o `validate` avisa e o render falha com essa instrução.
- Onde ela entra: uma região do projeto (`regions`) ou o quadro todo, e de que instante a qual.
- A animação mora numa pasta do projeto (`composicoes/titulo/index.html` e os arquivos dela) e **não acessa a internet**: só usa a pasta, three.js, lottie-web, a Poppins e as cores da marca, que o DMaker já traz.
- Custo: uns 70 ms por quadro em 1080x1920 (5 s levam uns 12 s), em cache no segundo render.

#### Pela IA

Diga: "No `meu-reel`, põe na região `topo`, dos 1 aos 6 segundos, uma animação com o título 'Cinco camadas' entrando e um cubo 3D girando, nas cores da marca." A IA escreve a animação numa pasta do projeto, confere um quadro dela com `render_html_frame` (inclusive o do meio, sem desenhar os de antes), põe no projeto com `add_html_overlay`, valida, gera a prévia e lê o relatório. O contrato que ela segue, os dois exemplos e o guia de boas práticas estão no `dmaker://guide`, seção "Composição animada em HTML".

#### Chamadas das ferramentas

```json
[
  {"tool": "render_html_frame", "arguments": {"src": "composicoes/titulo", "project": "meu-reel", "at": 2.0, "size": "1080x960"}, "para": "ver o quadro do meio, com os avisos da página"},
  {"tool": "add_html_overlay", "arguments": {"name": "meu-reel", "src": "composicoes/titulo", "start": 1, "end": 6, "region": "topo"}, "para": "pôr a animação na região de cima"},
  {"tool": "validate_project", "arguments": {"name_or_path": "meu-reel"}, "para": "avisar de pasta ausente ou navegador não instalado"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "gerar a prévia"},
  {"tool": "qa_report", "arguments": {"name_or_path": "meu-reel", "output": false}, "para": "conferir o projeto"}
]
```

#### Pela interface

Não existe uma faixa nem um botão para a animação: a linha do tempo do **Editor** ainda não tem uma faixa para ela. O render funciona igual pela interface (**Renderizar**, **Prévia**). Para pôr ou ajustar a animação à mão, use a aba **JSON** do **Editor** (interface nova) e acrescente a sobreposição `{"type": "html", "src": "composicoes/titulo", "region": "topo", "start": 1, "end": 6}`; o campo `data` e os demais são preservados ao salvar.

#### Pela CLI

```powershell
dmaker html frame projects\meu-reel\composicoes\titulo --at 2 --size 1080x960 --background "#3a4a5a"
dmaker validate projects\meu-reel\spec.json
dmaker render projects\meu-reel\spec.json --preview
```

O `dmaker html frame` grava o quadro em `output/html/`; `--data` entrega um JSON à página e `--brand` escolhe a marca dela. Na spec: `{"type": "html", "src": "composicoes/titulo", "region": "topo", "start": 1, "end": 6, "data": {"titulo": "Cinco camadas"}, "motion_blur": true, "layer": "behind-person"}`. `data` chega à página como `dmaker.data`, `motion_blur` borra o que se move rápido e `layer: "behind-person"` põe a animação atrás da pessoa.

#### Como conferir

Veja um quadro antes de renderizar o vídeo: os avisos da página (internet bloqueada, erro de JavaScript, arquivo que não existe nela) saem junto. No vídeo, a animação entra no quadro do início pedido e some no do fim; duas renderizações do mesmo projeto saem idênticas.

#### Se der errado

- **"O Chromium não está em bin/playwright"**: rode `dmaker setup --html`.
- **Aviso "tentou acessar ... na internet"**: a página pediu algo de fora (CDN, imagem de um site). Copie o arquivo para a pasta da animação; o render segue sem a requisição.
- **A animação não se mexe**: use `animation` em CSS, animações Web, GSAP, Lottie ou uma função `window.dmakerSeek(segundos)`; `setTimeout` anda só quando o DMaker manda.
- **Fundo opaco**: a página pintou o `body`; deixe-o sem fundo.

### Pôr um infográfico animado no vídeo
<!-- tarefa: infograficos -->
Põe por cima do vídeo um infográfico pronto que se mexe (um contador, uma barra, uma linha entre dois pontos, uma imagem entrando, uma etiqueta, um grifo à mão ou um emoji animado), escolhido pelo nome e com os valores que você quiser, nas cores e na fonte da marca.

#### Quando usar

Você quer o número que conta até 10.000, a barra que enche até 95 mg com o limite em 400, a linha que liga o prédio ao mapa, a etiqueta "QUARTO", o círculo na palavra da legenda. Cada modelo faz uma coisa só e não traz fundo: combine vários no mesmo assunto. Para outra animação, veja "Pôr uma animação em HTML sobre o vídeo".

**Pedidos que levam a esta tarefa:**
- "Põe um contador de 0 a 10 mil na parte de cima, com 'mais de R$' antes"
- "Faz uma barra até 95 mg com o limite de 400 e circula a palavra 'frio' na legenda"

#### Antes de começar

- O navegador da animação, instalado uma vez: `pip install -e ".[html]"` e `dmaker setup --html`.
- Onde ele entra: uma região do projeto (a `topo` do `explicativo`) e de que instante a qual; sem região, a área própria do modelo.
- Os parâmetros de cada modelo estão na tabela "Infográficos prontos" da referência. Valor fora dela aparece no `validate`, com o caminho do campo.
- Os emojis animados são do Google (CC BY 4.0): ao publicar, dê o crédito "Animated Noto Emoji, Google, CC BY 4.0".

#### Pela IA

Diga: "No `meu-reel`, põe na região `topo`, dos 1 aos 6 segundos, um contador até 10.000 com 'mais de R$' antes." A IA lista os modelos, confere um quadro, põe no projeto, valida e gera a prévia. Para grifar uma palavra da legenda: o modelo `grifo` com `palavra`.

#### Chamadas das ferramentas

```json
[
  {"tool": "list_infographics", "arguments": {}, "para": "ver os modelos e os parâmetros de cada um"},
  {"tool": "render_infographic_frame", "arguments": {"name": "contador", "params": {"ate": 10000, "prefixo": "+ de R$"}, "brand": "medlycare", "at": 1.5}, "para": "ver o quadro antes de pôr no projeto"},
  {"tool": "add_infographic", "arguments": {"project": "meu-reel", "name": "contador", "params": {"ate": 10000, "prefixo": "+ de R$"}, "start": 1, "end": 6, "region": "topo"}, "para": "pôr o contador na região de cima"},
  {"tool": "validate_project", "arguments": {"name_or_path": "meu-reel"}, "para": "apontar valor fora do esquema, arquivo ausente ou navegador não instalado"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "gerar a prévia"},
  {"tool": "qa_report", "arguments": {"name_or_path": "meu-reel", "output": false}, "para": "conferir a zona segura e o resto"}
]
```

#### Pela interface

Interface nova, **Infográficos**: cada modelo tem um quadro de exemplo; **Ajustar os valores** abre o formulário do esquema (rótulos, limites e erros no campo) e mostra o quadro com o que você digitou, no instante e na marca que escolher. **Copiar trecho da spec** copia a composição. Para pôr na linha do tempo, cole o trecho em `overlays`, na aba **JSON** do **Editor**, e **Aplicar**.

#### Pela CLI

```powershell
dmaker infographics list
dmaker infographics list contador
dmaker infographics frame contador --param ate=10000 --param "prefixo=+ de R$" --brand medlycare --at 1.5
dmaker infographics add meu-reel contador --param ate=10000 --param "prefixo=+ de R$" --region topo --start 1 --end 6
dmaker validate projects\meu-reel\spec.json
```

O `frame` grava o quadro em `output/html/`. Na spec: `{"type": "html", "infographic": "contador", "region": "topo", "start": 1, "end": 6, "data": {"ate": 10000}}`. No `explicativo`, cada assunto aceita `infografico` (`{"nome": "contador", "parametros": {"ate": 10000}}`).

#### Como conferir

O quadro do `frame` é o que o vídeo mostra. No `validate`, `overlays[N].data.ate: precisa ser um número` aponta o valor errado, e o `qa` avisa se a área invade a região coberta pelo app. No vídeo, o contador termina exatamente no valor e para, a barra enche até a conta (95 de 400 é 23,75% do trilho) e o grifo se desenha como traço na palavra da legenda, quando ela é dita.

#### Se der errado

- **"`ate` precisa ser um número"**: o valor está fora do esquema; a mensagem diz o limite ou as opções.
- **"a palavra ... não aparece na legenda"**: o `grifo` não achou a palavra; confira `palavra`, `ocorrencia` e se o projeto tem legendas.
- **O grifo some atrás da caixa da legenda**: a legenda fica sempre na frente; no modo `rounded` aumente a folga (`recuo`).
- **Cor ou fonte inesperadas**: vêm da marca do projeto (`brand`); trocar a marca as troca, sem mexer no modelo.
- **"O Chromium não está em bin/playwright"**: rode `dmaker setup --html`.

### Fazer o vídeo do casamento com duas câmeras
<!-- tarefa: multicam -->
Monta o vídeo de uma cerimônia com duas câmeras sincronizadas pelo áudio, cortando entre elas pelas fases do rito reconhecidas na fala, com cartões de abertura e encerramento.

#### Quando usar

Você tem duas pastas de câmera (a do altar e a lateral) de um casamento, e quer um primeiro corte automático para revisar. Para sincronizar câmeras e gravadores de outro evento, veja o passo a passo mais abaixo.

**Pedidos que levam a esta tarefa:**
- "Monta o vídeo do casamento com as duas câmeras dessas pastas"
- "Sincroniza as câmeras pelo áudio e faz o corte da cerimônia"

#### Antes de começar

- As duas pastas (câmera do altar e câmera lateral), os nomes dos casais (um item por casal, no formato "Nome & Nome") e a data. A música (`trilha`, o arquivo da trilha da abertura e do encerramento) também é obrigatória e não tem padrão: pergunte qual usar. O resto (celebrante, cidade, igreja, músicos) tem padrão.
- Se a cerimônia não começa no início da gravação: o segundo em que começa e termina (`inicio`, `fim`).
- Pergunte; nunca invente o caminho de uma pasta nem os nomes.

#### Pela IA

Diga: "Casamento: câmera do altar em `D:\casamento\altar`, lateral em `D:\casamento\lateral`, casal Ana & Carlos, 15.08.2026, música em `D:\casamento\trilha.mp3`." A IA cria o projeto pelo modelo `casamento-pascom`, **planeja o corte** (transcreve a câmera do altar, reconhece as fases e monta os clipes), valida, gera a prévia e deixa o ajuste fino (qual câmera fica de frente para quem) para você. O agente local faz esta tarefa.

#### Chamadas das ferramentas

```json
[
  {"tool": "new_from_template", "arguments": {"template": "casamento-pascom", "name": "casamento-ana-carlos", "params": {"camera_altar": "D:/casamento/altar", "camera_lateral": "D:/casamento/lateral", "nomes": ["Ana & Carlos"], "data": "15.08.2026", "trilha": "D:/casamento/trilha.mp3"}}, "para": "criar o projeto com as duas câmeras"},
  {"tool": "plan_multicam", "arguments": {"name_or_path": "casamento-ana-carlos"}, "para": "reconhecer as fases e montar os clipes"},
  {"tool": "validate_project", "arguments": {"name_or_path": "casamento-ana-carlos"}, "para": "conferir duração e avisos"},
  {"tool": "render_project", "arguments": {"name_or_path": "casamento-ana-carlos", "preview": true}, "para": "gerar a prévia do corte"},
  {"tool": "qa_report", "arguments": {"name_or_path": "casamento-ana-carlos", "output": false}, "para": "conferir antes do render final"}
]
```

#### Pela interface

**Projetos**, **Novo projeto**, **Modelo** `casamento-pascom`: preencha as duas pastas, os nomes, a data e a música. **Criar projeto**. O planejamento do corte (a etapa `plan_multicam`) não tem botão: rode `dmaker plan` ou peça à IA. Depois, **Validar** e **Renderizar** (**Prévia**). Para ajustar um corte, use a linha do tempo do **Editor**: selecione o trecho e puxe a borda, ou leve o cursor até o ponto e use **Cortar**.

#### Pela CLI

```powershell
dmaker new-from-template casamento-pascom casamento-ana-carlos --param camera_altar=D:\casamento\altar --param camera_lateral=D:\casamento\lateral --param nomes="Ana & Carlos" --param data=15.08.2026 --param trilha=D:\casamento\trilha.mp3
dmaker plan casamento-ana-carlos
dmaker validate projects\casamento-ana-carlos\spec.json
dmaker render projects\casamento-ana-carlos\spec.json --preview
```

**Para outro evento**: declare as fontes em `sources` com `sync: "auto"` e confira com `dmaker sync cam1.mp4 cam2.mp4 gravador.wav` (mostra o deslocamento e a confiança de cada fonte; abaixo de 4, confira à mão). Clipes com `source` usam o tempo da sessão: trocar de câmera é trocar o nome. Câmera que grava em vários arquivos usa `parts`. Para revisar um trecho: `dmaker render spec.json --preview --segments 12-20`. Um vídeo de 1 hora leva perto de 2 horas do começo ao fim.

#### Como conferir

O `plan` devolve os avisos (buracos de cobertura, partes posicionadas pelo relógio do arquivo em vez de um link de áudio confiável) e as fases reconhecidas com o instante de cada uma. Confira esses avisos e a prévia antes do render final. O render recusa um projeto com o bloco `multicam` ainda sem planejar.

#### Se der errado

- **"bloco multicam pendente"**: rode `dmaker plan <projeto>` antes de validar ou renderizar.
- **Poucas fases reconhecidas**: a câmera de áudio (a do altar) tem fala baixa; informe `inicio` e `fim` ou ajuste os cortes depois.
- **Uma parte foi posicionada pelo relógio**: confira o trecho com `dmaker sync` ou olhando os quadros.

### Fazer vários vídeos de uma planilha
<!-- tarefa: lote -->
Gera um vídeo por linha de uma planilha (CSV, XLSX ou JSON), todos sobre o mesmo modelo de projeto, com validação antes, pausa e retomada.

#### Quando usar

Você precisa de uma série (dez Reels "procedimento da semana") ou do mesmo anúncio em versões por clínica ou cidade.

**Pedidos que levam a esta tarefa:**
- "Faz os 10 stories dessa planilha"
- "Gera um vídeo para cada linha desse CSV"

#### Antes de começar

- O modelo (`dmaker templates`) e a planilha: uma linha por vídeo, e o nome de cada coluna casa com o parâmetro do modelo sem diferenciar maiúscula, acento ou espaço (`Título` serve para `titulo`).
- Qual coluna dá o nome ao arquivo de cada vídeo (`--name-column`).
- Para ler `.xlsx`: `pip install -e ".[lote]"`. CSV (UTF-8 ou o ANSI do Excel, `,` ou `;`) e JSON não precisam de nada.

Exemplo de planilha para `stories-medlycare` (CSV com `;`):

```
titulo;texto;print
Dica um;A fila de espera organiza quem chega;imagens/dica1.png
Dica dois;Agenda online para o paciente;imagens/dica2.png
```

#### Pela IA

Diga: "Valida a planilha `semana.csv` com o modelo stories e, se estiver certa, gera o lote." A IA valida primeiro (aponta linha, coluna e motivo de cada problema), roda o lote em segundo plano e devolve o relatório do que saiu e do que falhou.

#### Chamadas das ferramentas

```json
[
  {"tool": "validate_batch", "arguments": {"template": "stories-medlycare", "sheet": "C:/planilhas/semana.csv", "name_column": "titulo"}, "para": "conferir a planilha sem renderizar nada"},
  {"tool": "run_batch", "arguments": {"template": "stories-medlycare", "sheet": "C:/planilhas/semana.csv", "name": "semana", "name_column": "titulo", "preview": true}, "para": "gerar as prévias do lote"},
  {"tool": "batch_status", "arguments": {"name": "semana"}, "para": "ver o que saiu e o que falhou"},
  {"tool": "resume_batch", "arguments": {"name": "semana"}, "para": "refazer só o que falta ou foi corrigido"}
]
```

#### Pela interface

Interface nova, **Lote**: escolha o **Modelo**, a **Planilha** (caminho do `.csv`, `.xlsx` ou `.json`) e a **Coluna do nome do arquivo**. A validação aparece em tabela; linhas com problema só ficam de fora se você confirmar. Depois acompanhe o progresso de cada vídeo, **Pausar**, **Retomar**, **Refazer** uma linha e leia o relatório.

![Tela Lote](img/ui-lote.png)

#### Pela CLI

```powershell
dmaker batch validate stories-medlycare semana.csv --name-column titulo
dmaker batch run stories-medlycare semana.csv --name-column titulo --lote semana --preview
dmaker batch status semana
dmaker batch resume semana
```

`--skip-invalid` segue sem as linhas com problema (elas ficam "Pulada" no relatório). `dmaker batch pause semana`, em outra janela, para depois do vídeo em andamento. `--replace` refaz um lote de mesmo nome a partir da planilha atual.

#### Como conferir

Cada linha vira um projeto (`projects/<lote>-<nome>`) e um vídeo em `output/<lote>/<nome>.mp4`. O relatório está em `output/<lote>/relatorio.txt`. Para corrigir um vídeo, edite o projeto dele e rode `dmaker batch resume semana`: só ele é refeito.

#### Se der errado

- **Lote não começa**: há linha inválida; leia a validação (linha, coluna, motivo) ou use `--skip-invalid`.
- **"Coluna ignorada"**: o nome não casa com nenhum parâmetro do modelo; renomeie a coluna.
- **O processo caiu no meio**: `resume` refaz só o vídeo que estava rodando; o que já saiu com a mesma spec não é refeito.
- **Travessão na planilha**: a regra da marca vale para o texto das células; troque por vírgula.

### Exportar o vídeo para outras plataformas
<!-- tarefa: exportar -->
Gera o mesmo projeto em vários formatos de uma vez (Reels, Shorts, Facebook, feed), cada um com o tamanho, a zona segura e o limite da plataforma.

#### Quando usar

O vídeo está aprovado e precisa sair para mais de uma rede. Cada formato é um render completo, então demora o mesmo que um render por formato.

**Pedidos que levam a esta tarefa:**
- "Exporta esse reel também para Shorts e Facebook"
- "Gera o vídeo para o feed quadrado"

#### Antes de começar

- O nome do projeto e a lista de formatos (`dmaker presets` mostra todos; os atalhos `reels`, `stories`, `shorts`, `youtube`, `feed`, `square`, `tiktok`, `status` e `linkedin` também valem).
- Se o vídeo respeita o limite de cada formato (Stories do Facebook, 20 s; WhatsApp, 30 s).

#### Pela IA

Diga: "Exporta o `meu-reel` para Shorts e Facebook Reels." A IA lança a exportação como um job e acompanha até terminar.

#### Chamadas das ferramentas

```json
[
  {"tool": "presets", "arguments": {"platform": "youtube"}, "para": "ver os formatos e limites de uma plataforma"},
  {"tool": "export_project", "arguments": {"name_or_path": "meu-reel", "presets": ["youtube/shorts", "facebook/reels"]}, "para": "exportar para os dois formatos"},
  {"tool": "job_status", "arguments": {"job_id": "exemplo-de-job"}, "para": "acompanhar o job (use o id devolvido)"}
]
```

#### Pela interface

Interface nova, tela do projeto, **Renderizar**, opção **Exportar em vários formatos**: marque os formatos e **Exportar**. No **Editor**, o botão **Exportar** da barra de ações abre a mesma escolha (salva o projeto antes).

#### Pela CLI

```powershell
dmaker presets
dmaker export projects\meu-reel\spec.json youtube/shorts facebook/reels
```

`--preview` gera versões rápidas de conferência; `--no-ui` roda só no terminal.

#### Como conferir

Cada arquivo sai em `output/` com o nome do formato. `dmaker validate` e o relatório de QA avisam quando a duração passa do limite da plataforma.

#### Se der errado

- **Passou do limite da plataforma**: é um aviso (as redes mudam os números); corte o vídeo ou escolha outro formato.
- **Formato desconhecido**: confira o id com `dmaker presets`.
- **Demora**: use `--preview` para conferir e deixe o final para o fim.

### Conferir o vídeo antes de publicar
<!-- tarefa: conferir-video -->
Roda as checagens automáticas em texto (duração, zona segura, ritmo de leitura, contraste, legendas e o arquivo renderizado) sem gastar tempo olhando imagem.

#### Quando usar

Antes de entregar qualquer vídeo, e sempre que algo parecer estranho (texto cortado, som baixo, legenda fora do lugar).

**Pedidos que levam a esta tarefa:**
- "Confere se esse vídeo está certo"
- "Tem algum problema nesse projeto antes de eu publicar?"

#### Antes de começar

- O nome do projeto e, se já renderizou, o vídeo gerado.

#### Pela IA

Diga: "Confere o `meu-reel`." A IA valida, gera a prévia, lê o relatório de QA e só olha quadros se o relatório apontar algo (imagens custam muitos tokens).

#### Chamadas das ferramentas

```json
[
  {"tool": "validate_project", "arguments": {"name_or_path": "meu-reel"}, "para": "duração final e avisos de limite e de marca"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-reel", "preview": true}, "para": "gerar a prévia"},
  {"tool": "qa_report", "arguments": {"name_or_path": "meu-reel", "output": false}, "para": "conferir o projeto e o arquivo"},
  {"tool": "contact_sheet", "arguments": {"video": "C:/videos/meu-reel__instagram-reels__preview.mp4"}, "para": "só se o QA apontar algo: grade de quadros"}
]
```

#### Pela interface

Interface nova, tela do projeto: **Validar** (duração e avisos) e **Conferir qualidade** (o relatório de QA). No **Editor**, o botão **Validar** salva antes e valida, e a aba **Preview** traz o vídeo já renderizado com o **Relatório de QA** (do arquivo que você escolheu, prévia ou final), a **Grade de quadros** e o **Quadro em**, um quadro no instante em segundos.

![Tela do projeto com validação e relatório de QA](img/ui-projeto-qa.png)

#### Pela CLI

```powershell
dmaker validate projects\meu-reel\spec.json
dmaker qa projects\meu-reel\spec.json
dmaker qa projects\meu-reel\spec.json --output output\meu-reel__instagram-reels.mp4
dmaker sheet output\meu-reel__instagram-reels__preview.mp4
dmaker frames output\meu-reel__instagram-reels__preview.mp4 2 8 15
```

#### Como conferir

O relatório separa o que é do projeto (zona segura, ritmo, contraste, sobreposições, legendas) do que é do arquivo (duração, resolução, quadros pretos, silêncio, loudness perto de -14 LUFS). Cada achado diz onde está. Com o vídeo renderizado, o relatório também confere o áudio: **som estourado** (clipping) na saída final, como erro, e em cada item, como aviso, sempre com o instante; e, havendo música, o **contraste entre a fala e a música** (aviso abaixo de 20 dB, com o valor e o instante do pior trecho). Veja "Analisar o áudio: estouro, nível, contraste, espectro e sons".

A zona segura vale para o texto, para a imagem e o vídeo sobreposto postos por `x` e `y`, e para a composição em HTML, sempre pela área que o item de fato desenha: no texto, a caixa de fundo conta com a margem dela, e o texto alinhado à esquerda ou à direita é medido a partir da borda em que ele está (o `x` dele), não do centro. Por isso o `lower-third` padrão, que fica à esquerda dentro da margem, não acusa mais invasão à toa. A imagem ou o vídeo numa posição nomeada (`position`) já nascem dentro da zona, e a imagem com `safe_zone: false` pediu para ignorá-la; a composição que ocupa o quadro todo não é conferida, porque o que ela desenha dentro é decisão dela.

#### Se der errado

- **Texto, imagem, vídeo sobreposto ou composição em HTML fora da zona segura**: mova o item (`position`, `region` ou `x` e `y`), diminua-o (`width`, ou `style.max_width` no texto) ou encurte o texto.
- **Loudness longe de -14**: confira `audio.normalize` (padrão `two-pass`).
- **Quadros pretos**: um trecho com `fade_in`/`fade_out` longo, ou um clipe que acaba antes do previsto.

---

### Fazer uma persona falar no vídeo
<!-- tarefa: persona -->
Põe uma personagem ilustrada (2D), um personagem 3D ou uma pessoa de verdade, a partir de uma foto (realista), falando no vídeo, em tela cheia ou num canto, com a boca seguindo a fala; nos dois primeiros também há piscadas, gestos e troca de expressão nas marcas que você escolher.

#### Quando usar

Você quer um apresentador sem gravar ninguém: ele fala o texto que você escrever, com a voz que escolher. Uma **persona** é um cadastro (nome, tipo, voz e aparência) que vale em qualquer projeto; as prontas (`bia`, `caio`, `lia`) não mudam.

**Pedidos que levam a esta tarefa:**
- "Cria uma persona ilustrada chamada Marina com cabelo em coque"
- "Põe a persona no canto do vídeo falando por cima"
- "Faz um vídeo comigo falando este texto, a partir desta foto"

#### Antes de começar

- Tipos: **2d** (desenhado pelo DMaker, não baixa nada) e **3d** (glTF; antes, `dmaker models download persona3d-mpfb`). Os dois desenham no Chromium (`dmaker setup --html`).
- Voz: da biblioteca (`dmaker voice list`); sem ela, a automática.
- **Realista** (uma foto que fala): sem placa NVIDIA e sem internet. Instale uma vez `pip install -e .[persona-realista]` e `dmaker models download persona-realista` (uns 2,3 GB). Foto .jpg ou .png, lado menor de 512 px; **use só foto sua ou de quem autorizou o uso da imagem**. Sem expressões nem gestos. **Sem foto?** Gere uma pela descrição: veja "Gerar uma imagem a partir de uma descrição".
- Expressões do 2d e do 3d: `neutral`, `happy`, `sad`, `surprised`. Gestos: `nod`, `shake`, `tilt`, `wave`; o 3d tem ainda `handup`, `index`, `ok`, `thumbup`, `thumbdown`, `side`, `shrug`.
- Aparência: 2d `skin`, `hair_color`, `eye_color`, `outfit_color` (`#RRGGBB`), `hair_style` (`short`, `long`, `bun`); 3d `outfit_color`, `model`.

#### Pela IA

Diga: "Cria a persona Marina (2d, voz dora) e faz um vídeo vertical dela falando este texto em tela cheia; alegre aos 3 segundos e acena aos 5." As ferramentas de persona não estão no kit do agente local (Ollama): use o Claude, a CLI ou a interface.

**Tempos e licenças**

- 2d e 3d só com CPU, 30 s de fala em 1080x1920: 19 min (2d), 32 min (3d), 6 min (3d no canto); o clipe fica em cache.
- Tempo da realista (Intel Iris Xe, computador livre): uns 2 min de preparo por clipe e uns 100 s por segundo de fala na GPU integrada; só CPU, uns 19 min por segundo. O render avisa a estimativa antes de começar, pede uns 4,5 GB de memória livre e reaproveita o clipe do cache ao repetir.
- Se faltar algo, a mensagem do render diz o comando; o `dmaker doctor` mostra o motor realista e a RAM total. Com o aviso "Pouca memória livre", feche outros programas.
- Licenças do pacote da realista: uso comercial (Apache-2.0 e MIT); a origem da base do hubert não é declarada (`LICENCAS.txt`).


#### Chamadas das ferramentas

```json
[
  {"tool": "create_persona", "arguments": {"name": "Marina", "kind": "2d", "voice": "dora", "appearance": {"hair_style": "bun"}}, "para": "cadastrar a persona"},
  {"tool": "create_persona", "arguments": {"name": "Rosto", "kind": "realistic", "voice": "dora", "photo": "C:/fotos/rosto.jpg"}, "para": "cadastrar a realista pela foto"},
  {"tool": "list_personas", "arguments": {}, "para": "ver as personas e o que cada tipo aceita"},
  {"tool": "render_project", "arguments": {"name_or_path": "apresentacao", "preview": true}, "para": "conferir um projeto com trecho persona"}
]
```

#### Pela interface

Interface nova, **Personas**: lista as **Prontas** (só leitura) e **Minhas personas**; o formulário cria e edita (**Nome**, **Tipo**, **Voz**, **Aparência**) e **Apagar** pede confirmação. No tipo 3D sem o modelo, a tela mostra o comando que baixa e o link para **Modelos**. Escolha uma persona para ver a **Prévia** (uma frase dela falando) ou **Usar em um projeto** (tela cheia ou canto).

Para a persona **Realista (uma foto que fala)**, escolha o tipo, informe **Nome** e **Voz** e envie a **Foto** (o servidor confere o formato e o tamanho) ou, sem foto, **Ou gere a foto pela descrição** (veja "Gerar uma imagem a partir de uma descrição"); a lista e o detalhe mostram a miniatura da foto, e a tela lembra: "Use só foto sua ou de quem autorizou o uso da imagem." e "Só a expressão da foto; sem gestos." Ao lado do botão da **Prévia** aparece quanto ela deve levar neste computador (por exemplo, "uns 11 min", na GPU integrada), e o andamento do desenho vem no progresso do job. **Usar em um projeto** funciona igual, em tela cheia ou no canto.

#### Pela CLI

```powershell
dmaker persona create "Marina" --kind 2d --voice dora --hair-style bun
dmaker persona create "Rafael" --kind 3d --outfit-color "#2E5E4E"
dmaker persona create "Rosto" --kind realistic --voice dora --photo C:otos
osto.jpg
dmaker persona list
```

Em tela cheia, no `timeline`:

```json
{"type": "persona", "persona": "marina", "speech": {"text": "Olá, eu sou a Marina."},
 "marks": [{"at": 3.0, "expression": "happy"}, {"at": 5.5, "gesture": "wave"}]}
```

No canto, em `overlays` (`position`, `width`, `background`, `shape` como no picture-in-picture):

```json
{"type": "persona", "persona": "rafael", "start": 1.0, "speech": {"text": "Olha só."}, "background": "#D9E4F2"}
```

A realista no canto sempre sai recortada em `shape` (`rounded`, `circle` ou `rect`); nas outras, `shape` só vale com `background`. Com legenda no vídeo, a persona num canto de baixo fica acima da legenda. `marks` conta segundos desde o início da fala. A fala é `text` ou `audio`.

#### Como conferir

`dmaker validate` confere a persona e as marcas;  o log do render e o campo `forecast` do `render_project` dizem até quanto a realista deve levar; `dmaker render NOME --preview --no-ui` e `dmaker qa` conferem a duração contra a fala real, em `persona_speech.json` na pasta do projeto.

#### Se der errado

- **"O personagem da persona 3D ainda não foi baixado"**: `dmaker models download persona3d-mpfb`.
- **Chromium ausente**: `dmaker setup --html`.

---

### Gerar uma imagem a partir de uma descrição
<!-- tarefa: imagem -->
Cria uma imagem a partir de um texto, no seu computador, sem internet e sem placa NVIDIA, no formato do vídeo (9:16, 1:1, 4:5 ou 16:9); o uso principal é a **foto da persona realista**, descrita em palavras no lugar de enviada.

#### Quando usar

Você precisa de uma imagem que não tem: uma pessoa inventada para a persona realista, uma cena de apoio, um fundo. Ela sai do FLUX.2 klein 4B (Apache-2.0) no vídeo integrado Intel e leva **minutos por imagem**.

**Pedidos que levam a esta tarefa:**
- "Gera a foto de uma persona: loira jovem, olhos claros, rabo de cavalo"
- "Cria uma imagem vertical de um escritório moderno com plantas"
- "Quero escolher entre quatro rostos para a minha persona"

#### Antes de começar

- Uma vez só: `pip install -e .[imagem]` (`openvino`, `openvino-genai` e `openvino-tokenizers`, os três na versão 2026.5; se o pip trouxer o `openvino-telemetry`, instale os três com `--no-deps`) e `dmaker models download gerador-imagem` (4,4 GB, Apache-2.0). Depois não precisa de internet.
- O gerador usa uns 7 GB de memória: com menos de 6 GB livres o DMaker avisa.
- **Não descreva uma pessoa real**: a imagem dela é o rosto dela. Descreva alguém inventado. Todo PNG leva a marca de IA.
- Um só gerador usa a GPU por vez; o segundo espera a vez.
- **Pode escrever em português**: o DMaker traduz a descrição para o inglês antes de gerar (o gerador erra a cor do cabelo em português), com o `gemma3:4b` do Ollama (`ollama pull gemma3:4b`, 3,4 GB, opcional). Sem ele a imagem sai com o texto em português e um aviso. `DMAKER_IMAGE_TRANSLATE_MODEL` troca o modelo.

#### Pela IA

Diga: "Gera a foto de uma persona realista: loira jovem, olhos claros, rabo de cavalo, e mostra as opções." A IA chama `generate_image` com `portrait: true` (o molde do retrato: de frente, cintura para cima, boca fechada, luz uniforme), acompanha o job e devolve os caminhos; com o escolhido, `create_persona` (`kind: realistic`, `photo`). O resultado traz `english` (o texto que foi ao modelo) e `translation_warning`; quem chama pode mandar o `english` pronto ou `translate: false`. Fora do kit do agente local (Ollama): use o Claude, a CLI ou a interface.

**Tempos e licenças** (Intel Iris Xe, 15,7 GB de RAM, computador livre)

- GPU integrada, 4 passos: uma 9:16 (720x1280) leva de 5 a 6 min e uma 1:1 (992x992) uns 6 min. O modelo carrega uma vez por pedido: 40 a 80 s com o cache da compilação e de 1,5 a 6 min na primeira vez; variações dividem essa carga.
- Só CPU, `DMAKER_IMAGE_DEVICE=CPU`: uma de 512x512 levou 11,5 min; uma 9:16 passaria de 45 min.
- Pico de memória medido: 5,6 a 7,1 GB na GPU. O cache da compilação (`cache/openvino`, 4,6 GB) sai com `dmaker clean --openvino`; as imagens (`cache/images`) voltam na hora com a mesma descrição, formato, semente e passos, e saem com `dmaker clean --images`.
- FLUX.2 klein 4B e o Qwen3 4B que vem junto são Apache-2.0: uso comercial permitido (`LICENCAS.txt`). O modelo nunca vai no instalador.

#### Chamadas das ferramentas

```json
[
  {"tool": "generate_image", "arguments": {"description": "loira jovem, olhos claros, rabo de cavalo", "portrait": true, "format": "9:16", "variations": 2, "seed": 1, "wait_seconds": 5}, "para": "gerar duas opções da foto da persona (devolve o job)"},
  {"tool": "job_status", "arguments": {"job_id": "o job devolvido"}, "para": "ver o progresso por passo e, no fim, os caminhos dos PNGs"},
  {"tool": "create_persona", "arguments": {"name": "Clara", "kind": "realistic", "voice": "dora", "photo": "output/imagens/imagem-1-ab12cd34.png"}, "para": "criar a persona realista com a imagem escolhida"}
]
```

#### Pela interface

Interface nova, **Personas**: no tipo **Realista (uma foto que fala)**, abaixo do envio da foto, **Ou gere a foto pela descrição**. Escreva a **Descrição da pessoa** (em português ou inglês). Logo abaixo está o **Texto que vai ao modelo (em inglês)**: clique em **Traduzir** para o DMaker preencher o campo, corrija à mão se quiser (o que estiver no campo é o que vai ao modelo) ou deixe vazio, e ao **Gerar a foto** ele traduz primeiro e mostra no campo o texto usado. Mudar a descrição limpa o campo, porque a tradução ficou velha; se não deu para traduzir, a tela mostra o aviso e gera com o texto em português. Escolha **Quantas opções** (1 a 4) e veja a estimativa ("Leva uns 14 min neste computador (GPU integrada), com ele livre."); se faltar o extra ou o modelo, a tela diz o que instalar e leva à tela **Modelos**. **Gerar a foto** começa o job (a barra mostra o passo; **Parar** cancela) e as miniaturas aparecem no fim. Clique na que você quer (com uma só, ela já vem escolhida), dê um **Nome** e **Criar persona**: ela vira a foto.

#### Pela CLI

```powershell
dmaker image generate "loira jovem, olhos claros, rabo de cavalo" --portrait --seed 1
dmaker image generate "um escritório moderno com plantas, luz da manhã" --format 16:9 --variations 3
```

`--portrait` põe a descrição no molde do retrato; sem ele a descrição vai pura. `--format` aceita `9:16` (padrão), `1:1`, `4:5`, `16:9` ou outra razão, com lados múltiplos de 16 e até 1 megapixel (o 9:16 sai em 720x1280). `--variations` (1 a 4) usa sementes em sequência a partir de `--seed`, e o modelo carrega uma vez só. Os PNGs saem em `output/imagens` (`--out-dir` troca). O comando mostra o **Texto em inglês** e a estimativa antes de começar, e o progresso por passo. `--no-translate` manda a descrição como veio; `--english "..."` dá o inglês pronto.

#### Como conferir

Abra o PNG: de frente, cabeça no terço de cima, fundo liso. Os metadados dizem o que ele é (`ai_generated`, `model`, `model_revision`, `seed`, `steps`, `description`, `prompt`, `description_en`, `translator`). Repetir o comando devolve "Imagem do cache" na hora. `dmaker doctor` mostra a linha do gerador e a da tradução da descrição.

#### Se der errado

- **"Faltam pacotes para gerar imagens"**: `pip install -e .[imagem]`.
- **"O modelo do gerador de imagem ainda não foi baixado"**: `dmaker models download gerador-imagem`.
- **"Pouca memória livre"** ou `CL_OUT_OF_RESOURCES` da GPU: feche outros programas; se persistir, `DMAKER_IMAGE_DEVICE=CPU` (bem mais lento).
- **"outro processo está usando a GPU"**: o seu pedido espera a vez.
- **"Não deu para traduzir a descrição"**: abra o Ollama ou rode `ollama pull gemma3:4b`.
- **A foto não serve para a persona**: outra `--seed`.

---

## Tarefas de voz e áudio

A voz roda na sua máquina, sem custo e sem internet depois do primeiro download dos modelos. Há dois motores: o **OmniVoice** (voz automática, clones e vozes desenhadas; realista, mas lento na CPU: cerca de 50 s de processamento por segundo de áudio com 16 passos, 25 s no rascunho) e o **Kokoro** (as vozes prontas `dora`, `alex` e `santa`; cerca de 3 s por segundo de áudio, bom para rascunho). Precisa do extra `voice` (veja a instalação). Toda fala sintetizada leva marca d'água inaudível e etiqueta de procedência (veja "Voz gerada" em Conceitos). Os exemplos de CLI supõem a pasta do DMaker.

### Narrar um roteiro com a minha voz
<!-- tarefa: narrar -->
Transforma um texto em áudio falado com a sua voz (clonada de uma gravação sua, com a sua autorização) ou com uma voz pronta, e gera a legenda com o tempo de cada fala.

#### Quando usar

Você tem um roteiro e quer a narração sem gravar. Para um roteiro longo (livro, manual, vários roteiros), use a fila. Para pôr a narração dentro de um vídeo, veja "Pôr a narração dentro de um vídeo".

**Pedidos que levam a esta tarefa:**
- "Narra esse roteiro com a minha voz"
- "Transforma esse texto em áudio"
- "Faz uma narração de rascunho com a voz pronta"

#### Antes de começar

- O texto (ou um arquivo `.txt`). Linha em branco vira pausa de parágrafo; `[pausa 1.2]` fixa uma pausa em segundos; números, R$ e % são lidos por extenso.
- Qual voz: `dmaker voice list` mostra as prontas e as suas. Para a **sua** voz, uma gravação limpa de 3 a 15 s (veja "Clonar uma voz"), e a **autorização de quem fala**: só clone a voz de quem concordou.
- Rascunho ou versão final: o rascunho (`draft`) usa metade do tempo e sai mais áspero.

#### Pela IA

Diga: "Narra este roteiro com a voz `minha-voz`, primeiro em rascunho." A IA confere a voz na biblioteca, sintetiza (um job em segundo plano) e devolve o arquivo, a duração e o tempo de cada fala. A primeira vez baixa o modelo (OmniVoice, 3 GB) e carrega em cerca de 30 s.

#### Chamadas das ferramentas

```json
[
  {"tool": "list_voices", "arguments": {}, "para": "ver as vozes prontas e as suas"},
  {"tool": "synthesize_speech", "arguments": {"text": "Olá! Este é o meu roteiro.\n\nEle tem duas frases.", "voice": "minha-voz", "out": "C:/audio/narracao.wav", "srt": true, "draft": true}, "para": "narrar em rascunho e gravar a legenda"},
  {"tool": "synthesize_speech", "arguments": {"text": "Olá! Este é o meu roteiro.\n\nEle tem duas frases.", "voice": "minha-voz", "out": "C:/audio/narracao.wav", "srt": true}, "para": "narrar na qualidade final"},
  {"tool": "verify_watermark", "arguments": {"path": "C:/audio/narracao.wav"}, "para": "confirmar a etiqueta de voz gerada"}
]
```

#### Pela interface

Interface nova, **Voz**, aba **Narração**: escolha a **Voz**, o **Idioma**, a **Velocidade** (de 0,5 a 2x) e uma **Semente** opcional, que repete a mesma fala; cole o **Roteiro** (a linha sob o campo estima os caracteres e a duração; `[pausa 1.2]` e `[[termo|pronúncia]]` valem) e clique em **Gerar narração**. A barra mostra a etapa e o tempo decorrido, e a **prévia ao vivo** toca cada frase assim que fica pronta, com a frase "Tocando fala 2 de 5"; **Silenciar prévia** cala só a prévia e **Parar** interrompe entre duas falas sem perder o que já saiu (gerar o mesmo roteiro de novo não sintetiza outra vez essas falas). A prévia é a fala crua: o arquivo final, com o acabamento da voz, aparece no **Resultado**, com o player e **Baixar áudio**. Com um projeto aberto, **Inserir no projeto aberto** acrescenta a narração em `audio.narration` e salva, no segundo do campo **Começa em (s)**; em branco, ela entra depois da última narração que o projeto já tem. O **Histórico da sessão** guarda as últimas 30 narrações para ouvir de novo, baixar, reusar o texto ou inserir. Para um roteiro longo, **Mandar para a fila** pede o título, o formato (WAV ou MP3) e se é rascunho, e a tela **Fila** da barra lateral acompanha o andamento.

![Tela Narração da interface nova, com o roteiro e a prévia ao vivo](img/ui-voz-narracao.png)

Na interface clássica, aba **Voz**, seção **Narração**, os campos são os mesmos; ali o **Inserir no projeto aberto** usa a posição do player e a fila se chama **Enviar para a fila**.

#### Pela CLI

```powershell
dmaker voice clone minha-voz referencia.wav --text "Esta é a frase que eu li na gravação, com calma e perto do microfone."
dmaker voice list
dmaker voice say --file roteiro.txt --voice minha-voz --out narracao.wav --srt --draft
dmaker voice say --file roteiro.txt --voice minha-voz --out narracao.wav --srt
```

O primeiro comando cadastra a sua voz (só uma vez; veja "Clonar uma voz" e a autorização). Os dois últimos narram: o rascunho para ouvir o ritmo, e a versão final.

`dmaker voice say "texto direto" --out narracao.wav` serve para frases curtas. Sem `--voice`, fala a voz automática do OmniVoice. `--steps 32` dá a qualidade máxima, `--speed 1.2` acelera, `--seed 7` repete a mesma fala, `--raw` desliga o acabamento de rádio, `--language en` muda o idioma. A saída pode ser `.wav`, `.mp3` ou `.m4a`.

#### Como conferir

O comando mostra a duração do áudio e o tempo de processamento. Confira a legenda `.srt` ao lado do áudio. Nunca prove "que ficou bom" só pelo arquivo existir: ouça o início e o fim, e rode `dmaker voice verify narracao.wav` para confirmar a etiqueta. Cada fala fica em `cache/voice`: refazer o roteiro com poucas mudanças só sintetiza o que mudou.

#### Se der errado

- **Muito lento**: use `--draft`; referências curtas (5 a 10 s) deixam tudo mais rápido; conte cerca de 50 s por segundo de áudio na versão final.
- **O nome saiu mal pronunciado** ("DMaker" vira "DeMaker"): veja "Ensinar o DMaker a pronunciar um nome".
- **"Voz não encontrada"**: o id está errado; confira com `dmaker voice list`.
- **Falta de modelo ou de pacote**: instale o extra `voice` (veja a instalação) e deixe baixar na primeira vez.

### Clonar uma voz
<!-- tarefa: clonar-voz -->
Cria uma voz da biblioteca a partir de uma gravação limpa de quem fala, para usar na narração, na troca de voz e na correção de fala.

#### Quando usar

Você quer que o DMaker fale com a sua voz, ou com a de uma pessoa que **autorizou** isso. Nunca clone a voz de alguém sem a permissão dele: é dado pessoal.

**Pedidos que levam a esta tarefa:**
- "Clona a minha voz com essa gravação"
- "Cria uma voz a partir deste áudio"

#### Antes de começar

- **Pergunte se o dono da voz autorizou a clonagem. Sem autorização, não clone.** A interface exige marcar "Tenho permissão do dono desta voz para cloná-la"; a CLI e as ferramentas não perguntam, então a pergunta é sua.
- Uma gravação de fala limpa, sem música nem ruído, de 3 a 15 s (até 20 s vale inteira; acima disso o DMaker escolhe a janela de 15 s com mais fala). O ideal é a pessoa lendo uma frase natural.
- O que é dito na gravação, se souber (sem isso o Whisper transcreve).

#### Pela IA

Diga: "Tenho a autorização da dona da voz; clona `referencia.wav` com o nome `minha-voz`." A IA cadastra a voz e testa com uma frase curta. Se você não confirmar a autorização, a IA deve perguntar antes.

#### Chamadas das ferramentas

```json
[
  {"tool": "clone_voice", "arguments": {"name": "minha-voz", "reference_audio": "C:/audio/referencia.wav", "language": "pt"}, "para": "cadastrar a voz (só com a autorização do dono)"},
  {"tool": "list_voices", "arguments": {}, "para": "confirmar que a voz entrou na biblioteca"},
  {"tool": "synthesize_speech", "arguments": {"text": "Teste da minha voz clonada.", "voice": "minha-voz", "out": "C:/audio/teste-voz.wav", "draft": true}, "para": "ouvir uma amostra"}
]
```

#### Pela interface

Interface nova, **Voz**, aba **Vozes**, cartão **Nova voz**, **Clonar**: dê o **Nome da voz**, escolha **Enviar arquivo** ou **Gravar pelo microfone**, escreva o que é dito (opcional), escolha **Idioma** e **Marca**, marque **Tenho permissão do dono desta voz para cloná-la** e clique em **Clonar voz**. O botão só habilita com o nome, o áudio e a permissão marcada, e a frase embaixo dele diz o que falta. No microfone, **Gravar** e **Parar gravação** mostram o relógio e o conselho de 5 a 8 segundos; a gravação para sozinha aos 30 segundos e dá para ouvi-la antes de clonar. Se o navegador não achar um microfone ou a permissão for negada, a tela avisa e o envio de arquivo continua valendo. Quando termina, a voz nova entra na **Biblioteca** já escolhida para o roteiro. Na interface clássica, aba **Voz**, seção **Nova voz**, aba **Clonar**, os campos são os mesmos.

![Tela Vozes da interface nova, com o cartão Nova voz e a caixa de permissão](img/ui-voz-vozes.png)

#### Pela CLI

```powershell
dmaker voice clone minha-voz referencia.wav --text "Esta é a frase que eu li na gravação, com calma e perto do microfone."
dmaker voice preview minha-voz --text "Teste da minha voz clonada."
dmaker voice list
dmaker voice remove minha-voz
```

As vozes ficam em `assets/voices/<id>/` (dado pessoal; fora do git). `voice remove` apaga uma voz sua; as prontas não se removem.

#### Como conferir

`dmaker voice preview` gera uma amostra curta para ouvir. A voz clonada mantém o timbre, mas não o sotaque nem a melodia de quem não está na gravação.

#### Se der errado

- **A voz saiu diferente**: a gravação tinha ruído, eco ou música; grave de novo, mais perto do microfone e sem fundo. Use "Separar a voz da música e do ruído" para limpar uma gravação existente.
- **Ficou lento**: uma referência mais curta (5 a 10 s) acelera cada fala.
- **O texto da gravação saiu errado**: passe `--text` com o que foi dito.

### Criar uma voz descrevendo como ela soa
<!-- tarefa: desenhar-voz -->
Cria uma voz sem gravação nenhuma, só descrevendo gênero, idade, tom e sotaque.

#### Quando usar

Você precisa de um narrador que não é ninguém em particular, ou não tem uma gravação limpa para clonar. A voz desenhada ganha uma frase âncora gerada uma vez, para o timbre não mudar entre as falas.

**Pedidos que levam a esta tarefa:**
- "Cria uma voz feminina, grave, de meia-idade"
- "Preciso de um narrador masculino com sotaque britânico"

#### Antes de começar

- Gênero (`male` ou `female`), faixa etária (`child`, `teenager`, `young adult`, `middle-aged`, `elderly`), tom (`very low pitch`, `low pitch`, `moderate pitch`, `high pitch`, `very high pitch`) e sotaque (`american`, `british`, `australian`, `portuguese`... seguido de ` accent`). Apelidos em português (feminino, grave, idoso) também valem.

#### Pela IA

Diga: "Cria a voz `narradora`: feminina, de meia-idade, tom grave." A IA cadastra e narra uma frase de teste.

#### Chamadas das ferramentas

```json
[
  {"tool": "design_voice", "arguments": {"name": "narradora", "gender": "female", "age": "middle-aged", "pitch": "low pitch"}, "para": "cadastrar a voz descrita"},
  {"tool": "synthesize_speech", "arguments": {"text": "Bem-vindos ao nosso canal.", "voice": "narradora", "out": "C:/audio/teste-narradora.wav", "draft": true}, "para": "ouvir a voz"}
]
```

#### Pela interface

Interface nova, **Voz**, aba **Vozes**, cartão **Nova voz**, **Desenhar**: **Nome da voz**, **Gênero**, **Faixa etária**, **Tom**, **Sotaque**, **Idioma**, **Marca**, **Voz sussurrada** e uma **Descrição livre** opcional (quando preenchida, vale no lugar dos quatro primeiros); **Criar voz**. Sem o nome, o campo pede o nome e nada é criado. A voz nova entra na **Biblioteca**, onde **Ouvir** gera uma amostra para você escutar. Na interface clássica, aba **Voz**, **Nova voz**, aba **Desenhar**, os campos são os mesmos.

#### Pela CLI

```powershell
dmaker voice design narradora --gender female --age middle-aged --pitch "low pitch"
dmaker voice preview narradora --text "Bem-vindos ao nosso canal."
```

`--accent "british accent"` põe sotaque, `--whisper` deixa a voz sussurrada, `--instruct "female, low pitch"` passa a descrição inteira de uma vez.

#### Como conferir

Ouça a amostra de `dmaker voice preview`. A voz desenhada é do tipo `design` na lista (`dmaker voice list`).

#### Se der errado

- **Termo não aceito**: use os termos em inglês da lista acima ou os apelidos em português.
- **A voz mudou entre falas**: não deveria; a âncora é gerada uma vez. Apague e crie de novo se o problema persistir.

### Ensinar o DMaker a pronunciar um nome
<!-- tarefa: pronuncia -->
Cadastra como a voz deve falar um termo (uma marca, um nome estrangeiro, uma sigla) sem mudar o que está escrito na legenda.

#### Quando usar

O modelo leu "DMaker" como "DeMaker", ou um nome próprio saiu torto. O dicionário troca só a fala; legendas, SRT e o texto mostrado mantêm a grafia escrita.

**Pedidos que levam a esta tarefa:**
- "A voz fala 'DMaker' errado, ensina a pronúncia"
- "Faz ele falar MedlyCare como 'Medly Quér'"

#### Antes de começar

- O termo como é escrito e como deve soar (escreva do jeito que o modelo fala certo, por exemplo "Di Mêiker").
- O idioma da fala: cada termo vale por idioma (a grafia feita para o português estraga a fala em inglês). O dicionário é global ou de uma marca (a da marca vale por cima).

#### Pela IA

Diga: "Em português, 'DMaker' deve soar 'Di Mêiker'." A IA cadastra o termo e sintetiza uma frase de teste. Para uma só ocorrência, escreva no texto `[[termo|pronúncia]]` (a fala usa a pronúncia, a legenda mostra o termo).

#### Chamadas das ferramentas

```json
[
  {"tool": "pronunciation", "arguments": {"action": "add", "term": "DMaker", "spoken": "Di Mêiker", "language": "pt"}, "para": "cadastrar a pronúncia"},
  {"tool": "pronunciation", "arguments": {"action": "list"}, "para": "conferir o dicionário"},
  {"tool": "synthesize_speech", "arguments": {"text": "O DMaker narra o seu roteiro.", "out": "C:/audio/teste-pronuncia.wav", "draft": true}, "para": "ouvir o resultado"}
]
```

#### Pela interface

Interface nova, **Voz**, aba **Pronúncia**: escolha o **Dicionário** (global ou uma marca) e veja os termos já cadastrados, com o idioma e onde cada um vale. No cartão **Adicionar termo**, escreva o **Termo**, o **Falar como** e o **Idioma da fala**, e clique em **Adicionar**; ele entra no dicionário que está aberto. **Ouvir** gera uma frase curta com o termo, na voz escolhida na aba **Narração**, e toca; **Remover** tira o termo, depois de perguntar. Na interface clássica, aba **Voz**, seção **Pronúncia**, os campos são os mesmos.

#### Pela CLI

```powershell
dmaker voice lexicon add DMaker "Di Mêiker" --language pt
dmaker voice lexicon list
dmaker voice lexicon remove DMaker --language pt
```

`--brand medlycare` cadastra só para aquela marca. Na dublagem, vale a pronúncia do idioma de destino.

#### Como conferir

Narre uma frase com o termo e ouça. O casamento ignora maiúsculas, vale só para a palavra inteira e usa o termo mais longo primeiro. Mudar o dicionário ressintetiza só as falas afetadas, porque a pronúncia entra na chave do cache.

#### Se der errado

- **Continua errado**: tente outra grafia fonética; o que importa é como o modelo lê.
- **Ficou errado em inglês**: o termo está cadastrado só em `pt`; cadastre também em `en` (ou deixe sem entrada, e ele é lido como está).

### Narrar um roteiro longo em segundo plano (fila)
<!-- tarefa: fila-narracao -->
Põe um roteiro longo (audiobook, manual narrado, vários roteiros) numa fila que narra um item por vez, retoma de onde parou e separa por capítulos.

#### Quando usar

O roteiro leva horas para narrar, ou são vários, e você não quer travar a tela nem perder o que já saiu se o computador reiniciar.

**Pedidos que levam a esta tarefa:**
- "Narra esse livro em capítulos"
- "Põe esses três roteiros na fila de narração"

#### Antes de começar

- O roteiro como texto, ou um arquivo `.txt`, `.md` ou `.docx`. Uma linha com `# `, `Capítulo N` ou `Parte N` (no Word, estilo Título ou Heading 1 e 2) abre um capítulo.
- A voz, o título (nome do item e da pasta) e o formato (`wav` ou `mp3`). A estimativa de tempo parte de cerca de 1,4 s por caractere a 16 passos (0,7 s no rascunho) e passa a usar a velocidade medida nesta máquina.

#### Pela IA

Diga: "Põe o `audiobook.docx` na fila com a voz `narradora`." A IA enfileira e acompanha: estado, capítulo e fala em andamento, porcentagem e tempo restante.

#### Chamadas das ferramentas

```json
[
  {"tool": "voice_queue_add", "arguments": {"file_path": "C:/roteiros/audiobook.docx", "voice": "narradora", "title": "audiobook", "format": "wav"}, "para": "enfileirar o roteiro"},
  {"tool": "voice_queue_list", "arguments": {}, "para": "ver o andamento e o tempo restante"}
]
```

#### Pela interface

Interface nova, **Fila**: **Importar roteiro** abre o diálogo para escolher o arquivo (`.txt`, `.md` ou `.docx`, até 20 MB), o **Título do item** (opcional), o formato (WAV ou MP3) e **Rascunho** se quiser; o diálogo diz com que voz, idioma e velocidade o roteiro será narrado (os da aba **Narração**, que **Mudar na Narração** abre) e **Mandar para a fila** põe o item no fim da lista. O roteiro escrito na aba **Narração** da **Voz** vai para a mesma fila pelo botão **Mandar para a fila** (título, formato e rascunho). A fila roda sozinha enquanto o `dmaker ui` está aberto e a lista se atualiza ao vivo: **Pausar** para na próxima fala e guarda o que já saiu, **Cancelar** desiste do item, **Subir** e **Descer** mudam a ordem dos que ainda esperam, **Tentar de novo** refaz um item cancelado ou que falhou (as falas que já saíram vêm do cache) e **Remover** tira o item da lista. Em **Arquivos prontos**, **Ouvir** toca o áudio ali mesmo e **Baixar** salva o arquivo (a legenda `.srt` só baixa). **Limpar concluídos** tira da lista os prontos e cancelados (os áudios continuam na pasta; os que falharam ficam, para você ler o erro).

![Tela Fila da interface nova, com um item pronto, um rodando e os que esperam a vez](img/ui-fila.png)

Na interface clássica, aba **Voz**, seção **Fila de narrações**, os campos são os mesmos e o botão se chama **Mandar arquivo para a fila**.

#### Pela CLI

```powershell
dmaker voice queue add --file audiobook.docx --voice narradora --title audiobook
dmaker voice queue list
dmaker voice queue run
```

`queue run` executa em primeiro plano, um item por vez, e volta quando a fila esvazia; `queue pause <id>`, `queue resume <id>` e `queue cancel <id>` controlam um item.

#### Como conferir

Cada item grava em `output/narracoes/<título>/`: um arquivo por capítulo (`NN-<capítulo>.wav`), o `<título>-completo.wav` com 1,5 s de silêncio entre capítulos e o `.srt` do completo. Se o processo cair, o item em andamento volta a pendente e retoma sem ressintetizar as falas que já estão em `cache/voice`.

#### Se der errado

- **Item parado**: nada roda sem executor; abra o `dmaker ui` ou rode `dmaker voice queue run`.
- **Capítulos não separaram**: o título não está no formato (`# Título`, `Capítulo N`, `Parte N`; no Word, estilos de título).
- **Demora**: use o rascunho para conferir e a versão final para entregar.

### Pôr a narração dentro de um vídeo
<!-- tarefa: narracao-no-projeto -->
Coloca a fala sintetizada como voz do vídeo, direto na spec, e usa o texto falado como legenda, sem gerar o áudio antes.

#### Quando usar

O vídeo é feito de cartões e imagens (ou de clipes mudos) e a voz é narrada. A música abaixa sozinha sob a narração e a loudness final a conta.

**Pedidos que levam a esta tarefa:**
- "Narra esse texto sobre os cartões do vídeo"
- "Põe a narração no projeto e usa como legenda"

#### Antes de começar

- O projeto, o texto (ou um `.txt` relativo à pasta do projeto), a voz e o instante em que a fala começa.
- A voz e o texto são lidos do cache: só a primeira vez sintetiza.

#### Pela IA

Diga: "No `meu-video`, narra 'Bem-vindo ao DMaker' com a voz `narradora` desde 0,5 s e usa como legenda." A IA usa a receita `narrate_into_project`, que acrescenta `audio.narration`, troca `captions.source` para `narration` e devolve os avisos (voz inexistente, narração que passa do fim) em uma chamada só. Depois gera a prévia.

#### Chamadas das ferramentas

```json
[
  {"tool": "narrate_into_project", "arguments": {"name_or_path": "meu-video", "text": "Bem-vindo ao DMaker.", "voice": "narradora", "start": 0.5, "seed": 1}, "para": "pôr a narração no projeto, usar o texto como legenda e avisar de voz inexistente"},
  {"tool": "render_project", "arguments": {"name_or_path": "meu-video", "preview": true}, "para": "gerar a prévia"}
]
```

#### Pela interface

Interface nova: abra o projeto em **Projetos**, vá em **Voz**, aba **Narração**, gere a fala e use **Inserir no projeto aberto**, que acrescenta em `audio.narration` e salva. A posição é a do campo **Começa em (s)**; em branco, a narração entra onde está o cursor do **Editor**, se ele está com o projeto aberto (e então a narração passa pelo editor, que a salva junto com o resto), ou depois da última que o projeto já tem. Na interface clássica, na aba **Voz**, **Narração**, o mesmo botão usa a posição do player. A trilha `NAR` da linha do tempo mostra cada narração (com a duração real das já sintetizadas) e deixa arrastar para mudar o início.

#### Pela CLI

```powershell
dmaker validate projects\meu-video\spec.json
dmaker render projects\meu-video\spec.json --preview
```

Na spec: `"audio": {"narration": [{"text": "Bem-vindo ao DMaker.", "voice": "narradora", "start": 0.5, "seed": 1}]}` e `"captions": {"source": "narration"}`. Cada item aceita `text` ou `script`, `voice`, `instruct`, `start`, `volume` (0 a 4), `speed`, `language` e `seed`.

#### Como conferir

`dmaker validate` avisa se a voz não existe na biblioteca ou se a narração estimada passa do fim do vídeo; o render avisa se a real passou. Com `--dry-run` nada é sintetizado (usa a estimativa); o render parcial ignora a narração.

#### Se der errado

- **Demora no primeiro render**: está sintetizando; os seguintes usam o cache.
- **Legenda sem destaque**: use `style.mode: "karaoke"` com `source: "narration"`.
- **A música não abaixa**: confira `audio.music.ducking` (padrão ligado).

### Separar a voz da música e do ruído
<!-- tarefa: isolar-voz -->
Separa a fala da música e do ruído de fundo de um vídeo ou áudio, em dois arquivos: a voz limpa e o fundo.

#### Quando usar

Você quer a voz sem a música, o fundo sem a voz (para dublar ou trocar a fala), ou limpar uma gravação antes de clonar uma voz. Usa o Demucs, local.

**Pedidos que levam a esta tarefa:**
- "Tira a música dessa gravação e deixa só a voz"
- "Separa a voz do fundo"

#### Antes de começar

- O arquivo e, para poupar tempo, o trecho (`start` e `end` em segundos). Conte de 3 a 6 vezes a duração do trecho, mais cerca de 30 s para carregar o modelo na primeira vez; o resultado fica em cache.

#### Pela IA

Diga: "Isola a voz dos primeiros 60 segundos de `entrevista.mp4`." A IA lança o job e devolve os dois caminhos (`voice` e `background`).

#### Chamadas das ferramentas

```json
[
  {"tool": "isolate_vocals", "arguments": {"path": "C:/videos/entrevista.mp4", "start": 0, "end": 60, "format": "wav"}, "para": "separar a voz do fundo no trecho"},
  {"tool": "job_status", "arguments": {"job_id": "exemplo-de-job"}, "para": "acompanhar o job (use o id devolvido)"}
]
```

#### Pela interface

Interface nova, **Voz**, aba **Isolar voz**: escolha o **Arquivo** (um vídeo ou áudio do projeto aberto, ou **Enviar um arquivo...** do computador), **Início** e **Fim** opcionais, em segundos, e o **Formato** (`wav`, sem perdas, ou `mp3`), e clique em **Isolar voz**. A barra mostra a etapa e o tempo decorrido. No fim aparecem a **Voz** e o **Fundo**, cada um com player e botão **Baixar voz** ou **Baixar fundo**; o resultado fica na tela mesmo que você troque de aba da Voz. Na interface clássica é a aba **Voz**, seção **Isolar voz**, com os mesmos campos. Num projeto, o clipe aceita `"audio_mode": "voice"` ou `"background"`, que usa a voz ou o fundo no lugar do áudio da câmera.

#### Pela CLI

```powershell
dmaker audio isolate entrevista.mp4 --start 0 --end 60 --format wav
```

Grava `<nome>_voz` e `<nome>_fundo` em `output/isolamento` (`--out-dir` muda a pasta; `--format mp3` comprime).

#### Como conferir

Ouça a voz sozinha e o fundo sozinho. Não é mágica: música muito alta, voz cantada ou várias pessoas falando ao mesmo tempo deixam resíduos de fundo na voz e pedaços de voz no fundo.

#### Se der errado

- **Muito lento**: use `--start` e `--end` estreitos; o cache evita separar de novo o mesmo trecho.
- **Sobrou música na voz**: normal em música alta ou cantada; tente um trecho mais limpo.
- **Falta o modelo**: ele baixa na primeira vez (`dmaker models download demucs-htdemucs` adianta).

### Corrigir uma palavra errada sem regravar
<!-- tarefa: corrigir-fala -->
Troca uma palavra ou frase dita errado numa gravação pela versão certa, falada com a voz do próprio falante, sem regravar nada.

#### Quando usar

Na gravação a pessoa disse "Medicare" em vez de "MedlyCare", ou errou um número. O DMaker acha o trecho pela transcrição, regrava só ele com a voz clonada do falante (tirada de outro pedaço do mesmo arquivo) e emenda. A duração do arquivo não muda e o resto do áudio é o original. Para corrigir o texto da **legenda**, veja a tarefa própria.

**Pedidos que levam a esta tarefa:**
- "Ele falou o nome errado no minuto 2, corrige sem regravar"
- "Corrige essa palavra que eu falei errado, sem gravar de novo"
- "Troca 'cinco mil' por 'quinze mil' nessa fala"

#### Antes de começar

- O arquivo, o texto errado **como foi dito**, e o texto certo. Em vídeo longo, o trecho aproximado (`start` e `end`) poupa a transcrição.
- Se a palavra aparece mais de uma vez, qual ocorrência (1, 2...).

#### Pela IA

Diga: "Em `gravacao.mp4`, onde ele diz 'Medicare', ponha 'MedlyCare'." A IA lista as palavras com tempo (para achar o trecho), corrige e devolve o arquivo novo; você ouve original e corrigido.

#### Chamadas das ferramentas

```json
[
  {"tool": "speech_words", "arguments": {"path": "C:/videos/gravacao.mp4", "start": 0, "end": 60}, "para": "listar as palavras ditas, com o tempo de cada uma"},
  {"tool": "fix_speech", "arguments": {"path": "C:/videos/gravacao.mp4", "find": "Medicare", "text": "MedlyCare", "occurrence": 1}, "para": "regravar o trecho com a voz do falante"},
  {"tool": "job_status", "arguments": {"job_id": "exemplo-de-job"}, "para": "acompanhar o job (use o id devolvido)"}
]
```

#### Pela interface

Interface nova, **Voz**, aba **Corrigir fala**: escolha o **Arquivo**, o intervalo opcional (**Transcrever de** e **até**) e **Transcrever**. As palavras aparecem em linhas, uma por fôlego (pausa de 0,25 s), com o tempo no começo de cada linha. Clique na primeira e na última palavra do trecho errado (uma palavra só: clique nela duas vezes) e o trecho fica marcado. Escreva **O que deve ser dito no lugar**, escolha a **Voz** (ou deixe a do falante), preencha **Guardar a voz do falante como** se quiser reaproveitá-la, deixe marcado **Falar também as palavras vizinhas** (entonação mais natural) e clique em **Corrigir fala**. No fim aparece o resumo do que foi trocado; **Ouvir trecho original** e **Ouvir trecho corrigido** tocam só o trecho trocado, com 1,5 s antes e depois, para ouvir a emenda; **Baixar corrigido** salva o arquivo; **Usar no projeto** troca o arquivo nos trechos do projeto aberto e salva (só vale para um arquivo que veio do projeto, não para um enviado do computador). A transcrição e o trecho escolhido ficam guardados ao trocar de aba. Na interface clássica é a aba **Voz**, seção **Corrigir fala**, com os mesmos campos.

#### Pela CLI

```powershell
dmaker voice words gravacao.mp4 --start 0 --end 60 --words
dmaker voice fix gravacao.mp4 --find "Medicare" --text "MedlyCare"
```

Em vez de `--find`, aponte por tempo: `--start 12.4 --end 13.1`. `--occurrence 2` escolhe a segunda ocorrência; `--no-expand` fala só o trecho trocado; `--voice` usa uma voz da biblioteca; `--save-voice nome` guarda a voz clonada do falante. A saída padrão é `output/correcao/<nome>.corrigido.<ext>`.

#### Como conferir

Ouça o trecho antes e depois e as duas emendas. A emenda cai no ponto mais quieto da pausa (crossfade de 30 ms) e o volume da fala nova é igualado ao do falante. O comprimento do arquivo nunca muda: o texto novo cabe no trecho original (até 10% de diferença nas letras mantém a duração); se for maior, o trecho estica para dentro das pausas vizinhas e, se nem assim couber, a fala é comprimida e `duration_rule` avisa.

#### Se der errado

- **"Texto encontrado mais de uma vez"**: passe `--occurrence`.
- **Não achou o texto**: escreva como foi **dito** (sem acento nem maiúscula importa), ou aponte por tempo.
- **Lento**: conte cerca de 20 s por segundo de fala sintetizada, mais a separação da janela de 60 s ao redor (em cache); reparos próximos reaproveitam a separação.
- **Nome mal pronunciado na fala nova**: use `[[termo|pronúncia]]` no texto ou cadastre o termo (veja a tarefa de pronúncia).

### Trocar a voz de uma gravação inteira
<!-- tarefa: trocar-voz -->
Troca o timbre de quem fala por uma voz da biblioteca, mantendo as palavras, o ritmo, as pausas, a entonação e o fundo.

#### Quando usar

Você quer outra voz na mesma fala, sem refazer o texto. Não traduz (isso é a dublagem) nem refaz um trecho (isso é a correção). Cada quadro da fala original vira um quadro da fala nova, então a duração não muda.

**Pedidos que levam a esta tarefa:**
- "Troca a voz dessa gravação pela voz `narradora`"
- "Faz a minha fala soar com outra voz"

#### Antes de começar

- O arquivo e o id da voz (`dmaker voice list`). Para testar, converta só 20 a 30 s (`start` e `end`) antes do arquivo todo.
- Se a voz de destino é de uma pessoa real, a **autorização** dela.

#### Pela IA

Diga: "Testa a troca de voz nos primeiros 30 s de `gravacao.mp4` com `narradora`." A IA converte o trecho e, se você gostar, o arquivo todo.

#### Chamadas das ferramentas

```json
[
  {"tool": "list_voices", "arguments": {}, "para": "escolher a voz de destino"},
  {"tool": "convert_voice", "arguments": {"path": "C:/videos/gravacao.mp4", "voice": "narradora", "start": 0, "end": 30}, "para": "testar nos primeiros 30 segundos"},
  {"tool": "convert_voice", "arguments": {"path": "C:/videos/gravacao.mp4", "voice": "narradora"}, "para": "converter o arquivo inteiro"}
]
```

#### Pela interface

Interface nova, **Voz**, aba **Trocar voz**: **Arquivo** (do projeto aberto ou **Enviar um arquivo...**), **Voz que vai falar**, **Início** e **Fim** opcionais e **Trocar voz**. No fim aparecem o resumo (trecho ou arquivo, blocos e o ajuste de volume), **Ouvir original** e **Ouvir voz trocada**, que partem do mesmo ponto para comparar a mesma fala, e **Baixar com a voz trocada**. **Usar no projeto** vale quando o arquivo inteiro foi convertido: com **Início** ou **Fim** preenchidos o botão fica desligado e explica por quê. Na interface clássica é a aba **Voz**, seção **Trocar voz**.

#### Pela CLI

```powershell
dmaker voice convert gravacao.mp4 --voice narradora --start 0 --end 30
dmaker voice convert gravacao.mp4 --voice narradora
```

A saída padrão é `output/troca-de-voz/<nome>.<voz>-<id>.<ext>`. Vídeo inteiro passa sem recodificar a imagem; trecho de vídeo é recortado e recodificado.

#### Como conferir

Ouça a prévia de 30 s e compare com o original. O motor muda o timbre, não o sotaque nem a melodia: a fala nova mantém o jeito de falar da original. A voz é separada do fundo (em cache) e o fundo volta como estava. Conte de 1,5 a 2 s por segundo de fala, mais a separação.

#### Se der errado

- **Resultado ruim**: gravação com muita reverberação ou ruído; confira a fala isolada antes (tarefa "Separar a voz da música e do ruído").
- **Voz "não encontrada"**: confira o id em `dmaker voice list`.
- **Baixando modelo**: o conversor baixa os pesos (131 MB) na primeira troca.

### Verificar se um áudio foi gerado pelo DMaker
<!-- tarefa: verificar-audio -->
Diz se um arquivo de áudio ou vídeo tem voz gerada por IA pelo DMaker, lendo a etiqueta de procedência e, sem ela, a marca d'água inaudível do áudio.

#### Quando usar

Você recebeu um arquivo e quer saber se a voz foi sintetizada pelo DMaker, ou quer conferir que uma narração sua saiu marcada. Só detecta o que o DMaker gerou: gravação de pessoa e música nunca são marcadas.

**Pedidos que levam a esta tarefa:**
- "Esse áudio foi gerado pelo DMaker?"
- "Confere se a narração está marcada como voz de IA"

#### Antes de começar

- O arquivo (`.wav`, `.mp3`, `.m4a`, `.mp4`...). Um arquivo recodificado por uma rede social perde a etiqueta, mas a marca d'água do áudio pode sobreviver.

#### Pela IA

Diga: "Verifica se `video.mp4` tem voz gerada pelo DMaker." A IA lê a etiqueta (resposta imediata, com os trechos) e, sem ela, analisa o áudio.

#### Chamadas das ferramentas

```json
[
  {"tool": "verify_watermark", "arguments": {"path": "C:/videos/video.mp4", "check_audio": false}, "para": "ler a etiqueta de procedência"},
  {"tool": "verify_watermark", "arguments": {"path": "C:/videos/video.mp4", "check_audio": true}, "para": "analisar também a marca d'água do áudio"}
]
```

#### Pela interface

Não existe uma tela de verificação: use a CLI ou peça à IA.

#### Pela CLI

```powershell
dmaker voice verify video.mp4
dmaker voice verify video.mp4 --audio
```

#### Como conferir

A resposta tem três níveis. **Encontrada**: o detector reagiu e a assinatura "DM" de 16 bits confere em 15 ou mais bits. **Indício, inconclusivo**: o detector reagiu mas a assinatura não confere (é o que música e tons puros provocam; não prova nada). **Não encontrada**. Só "encontrada" conta como detecção. A etiqueta diz também em que trechos do arquivo a voz gerada entra (`trechos=33.10-34.42`), o que acha uma narração curta num vídeo longo; `--audio` analisa o áudio mesmo quando há etiqueta (cerca de meio segundo por segundo).

#### Se der errado

- **"Não encontrada" num vídeo que você sabe que usa voz do DMaker**: o arquivo foi recodificado (perdeu a etiqueta) ou a narração é curta num vídeo longo; rode com `--audio`.
- **"Indício"**: não conclui nada; tente o arquivo original.
- **Marca ausente nos meus áudios**: `DMAKER_WATERMARK=0` ou `--no-watermark` desligam a marca; confira o ambiente.

---

### Exportar o áudio de um projeto em WAV, MP3, FLAC e outros formatos
<!-- tarefa: exportar-audio -->
Grava só o som do projeto, sem imagem nenhuma, em WAV, MP3, FLAC, OGG, Opus, M4A ou AIFF, com as etiquetas do arquivo (artista, título, álbum...) e o volume de saída no alvo que você escolher (redes, podcast ou broadcast).

#### Quando usar

Você tem uma narração, uma gravação de podcast ou uma trilha e quer o arquivo de áudio tratado. Um projeto de **saída de áudio** não precisa de trecho de vídeo: a duração vem da voz gravada, da narração e da música. Um projeto de vídeo também exporta só o áudio dele.

**Pedidos que levam a esta tarefa:**
- "Exporta a narração em MP3 de 192 kbps"
- "Me dá o áudio desse projeto em WAV de 24 bits a -16 LUFS"
- "Grava o episódio em MP3 com o artista e o título preenchidos"

#### Antes de começar

- O formato: `audio/wav`, `audio/mp3`, `audio/flac`, `audio/ogg`, `audio/opus`, `audio/m4a` ou `audio/aiff` (`dmaker audio presets` mostra as opções: 16, 24 ou 32 bits nos formatos sem perda; CBR, VBR ou ABR nos com perda).
- O volume de saída (`--loudness`): `redes` (-14 LUFS), `podcast` (-16) ou `broadcast` (-23, o EBU R128), ou um número. Sem ele vale o `audio.target_lufs` do projeto.
- Para o projeto ser só de áudio, o `output.preset` é um formato de áudio e a `timeline` fica vazia.

#### Pela IA

Diga: "Exporta o `meu-episodio` em MP3 de 192 kbps a -16 LUFS." A IA chama `audio_export` (ou `export_project` com um preset de áudio) e confere o resultado com o relatório de QA. O agente local pergunta antes de gravar por cima de um arquivo que já existe.

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_presets", "arguments": {}, "para": "ver os formatos, os padrões de cada um e os alvos de loudness"},
  {"tool": "audio_export", "arguments": {"name": "meu-episodio", "preset": "audio/mp3", "loudness": "podcast", "bitrate_k": 192}, "para": "o episódio inteiro em MP3 de 192 kbps a -16 LUFS"},
  {"tool": "audio_export", "arguments": {"name": "meu-episodio", "preset": "audio/wav", "bit_depth": 24, "loudness": "redes"}, "para": "o mesmo em WAV de 24 bits a -14 LUFS"},
  {"tool": "export_project", "arguments": {"name_or_path": "meu-episodio", "presets": ["audio/mp3", "audio/flac"]}, "para": "o projeto inteiro em dois formatos de uma vez"},
  {"tool": "qa_report", "arguments": {"name_or_path": "meu-episodio", "output": true}, "para": "conferir o loudness e o pico do arquivo gravado"}
]
```

#### Pela interface

Interface nova, **Editor** ou tela do projeto, botão **Exportar áudio**: escolha o formato, o **Volume de saída** e **O projeto inteiro**, ajuste a profundidade ou a taxa de bits e **Exportar**; se o arquivo já existe, a janela pergunta antes de substituir. Na aba **Propriedades**, o bloco **Saída** com um formato de áudio mostra esses ajustes e as **Etiquetas do arquivo**; a **Marca** pode trazer um modelo de etiquetas (`metadata` no `brand.json`) que a spec completa.

#### Pela CLI

```powershell
dmaker audio presets
dmaker audio export projects\meu-episodio\spec.json --preset audio/mp3 --bitrate 192 --loudness podcast
dmaker audio export projects\meu-episodio\spec.json --preset audio/wav --bit-depth 24 --out C:\audios\episodio.wav
```

Na spec: `"output": {"preset": "audio/mp3", "audio_format": {"bitrate_k": 192}, "metadata": {"artist": "Programa", "title": "Episódio 12", "track": "12"}}`. As etiquetas saem em ID3v2.3 no MP3 e em comentários Vorbis no FLAC, OGG e Opus; o AIFF só guarda título, artista e comentário. O arquivo vai para `output\projeto__audio-mp3.mp3`, ou para o `--out`.

#### Como conferir

`dmaker validate` mostra o formato e a duração (e explica o que falta quando nada dá duração). O QA do arquivo (`dmaker qa projects\meu-episodio\spec.json --output output\meu-episodio__audio-mp3.mp3`) confere que não há faixa de imagem, a taxa e os canais, o loudness (alvo mais ou menos 1,5 LU) e o pico (até -1 dBTP). Num MP3 o volume medido pode ficar uns décimos de LU abaixo do alvo: é a codificação com perda.

#### Se der errado

- **"informe o formato do arquivo"**: o projeto é de vídeo; passe `--preset audio/mp3` (ou outro).
- **"MP3 é um formato com perda e não tem profundidade de bits"**: o formato recusa a opção que não existe nele (24 bits no MP3, taxa de bits no WAV); tire a opção.
- **O projeto não tem nada que dê duração**: ponha uma voz gravada (`audio.voiceover`), uma narração ou uma música.
- **O arquivo já existe**: o agente e a interface perguntam; pela CLI e pelo MCP ele é trocado.

### Dividir um áudio em vários arquivos
<!-- tarefa: dividir-audio -->
Exporta um áudio longo em vários arquivos, um por região de marcador, um por trilha de som (os stems) ou só um trecho, como o "Export Multiple" do Audacity.

#### Quando usar

Você tem um episódio com capítulos marcados e quer um arquivo por capítulo; ou precisa da voz, da música e dos efeitos separados para mixar em outro programa; ou quer só um pedaço do áudio.

**Pedidos que levam a esta tarefa:**
- "Divide o podcast num arquivo por capítulo, com o nome de cada um"
- "Me dá a narração e a música separadas"
- "Exporta só do marcador Entrevista até o marcador Fim"

#### Antes de começar

- **Por região**: o projeto precisa de marcadores que sejam regiões (início e fim); veja "Marcar instantes e trechos com marcadores". O nome do arquivo é o texto do marcador sem os caracteres que o Windows não aceita; região sem texto, ou com um texto que outra repete, ganha o número dela (`regiao-03`, `Entrevista-04`). Cada arquivo chega ao alvo de loudness sozinho e leva o título da região e o número da faixa.
- **Pausas** (`--pauses`): o áudio entre as regiões (e antes da primeira) sai em arquivos `pausa-01`, `pausa-02`...
- **Por trilha**: saem `A1` (o som dos trechos), `NAR` (narrações), `VO` (vozes gravadas), `MUS` (música, já abaixada pelo ducking que ela sofre na mixagem) e `SFX` (efeitos), só as que o projeto tem.
- **Só um trecho**: `start` e `end` em segundos ou `marker:<texto>`; `marker:Introdução` nas duas pontas exporta exatamente aquela região.

#### Pela IA

Diga: "Divide o `meu-episodio` num MP3 por capítulo." A IA chama `audio_export` com `mode: "regions"`. As exportações em vários arquivos se pedem por `audio_export` ou pela CLI, que o agente local ainda não oferece.

#### Chamadas das ferramentas

```json
[
  {"tool": "markers_regular", "arguments": {"name": "meu-episodio", "interval": 120, "prefix": "Parte ", "digits": 2}, "para": "criar uma região a cada 2 minutos, se ainda não há capítulos"},
  {"tool": "audio_export", "arguments": {"name": "meu-episodio", "preset": "audio/mp3", "mode": "regions", "loudness": "podcast"}, "para": "um MP3 por região, com o texto do marcador no nome"},
  {"tool": "audio_export", "arguments": {"name": "meu-episodio", "preset": "audio/wav", "mode": "stems"}, "para": "um arquivo por trilha, que somados reproduzem a mixagem"},
  {"tool": "audio_export", "arguments": {"name": "meu-episodio", "preset": "audio/flac", "mode": "selection", "start": "marker:Entrevista", "end": 300}, "para": "só do marcador Entrevista até 5 minutos"}
]
```

#### Pela interface

Botão **Exportar áudio** (Editor ou tela do projeto), em **O que exportar**: **Uma região por arquivo** (com as caixas das pausas e do número na frente), **Uma trilha por arquivo** (marque as trilhas, ou nenhuma para todas) ou **Só um trecho** (início e fim em segundos ou `marker:`). Arquivos que já existem pedem confirmação.

#### Pela CLI

```powershell
dmaker audio export projects\meu-episodio\spec.json --preset audio/mp3 --mode regions --loudness podcast --pauses
dmaker audio export projects\meu-episodio\spec.json --preset audio/wav --mode stems --tracks NAR,MUS --out-dir C:\audios\trilhas
dmaker audio export projects\meu-episodio\spec.json --preset audio/flac --mode selection --start marker:Entrevista --end 300
```

Os arquivos vão para uma pasta `output\projeto__audio-mp3__regioes` (ou `__trilhas`), ou para o `--out-dir`.

#### Como conferir

A duração de cada arquivo é a da região, com diferença de milissegundos (um áudio de 10 minutos com 5 regiões sai em 5 arquivos com os tempos certos). Nos stems, todas as trilhas levam o mesmo ganho linear da normalização da mixagem, sem normalização nem limitador próprios, e a soma delas reproduz a mixagem (diferença abaixo de -70 dB nos testes). Os efeitos do master (cadeia de efeitos) são aplicados depois da soma e não entram nas trilhas: elas saem antes deles. Se a normalização da mixagem não é linear (pico ou variação de volume acima do limite), um aviso diz que a soma pode diferir.

#### Se der errado

- **"o projeto não tem regiões"**: marque trechos com início e fim, por exemplo com `markers_regular`.
- **"não existe o marcador ..." ou "há 2 marcadores chamados ..."**: use `marker:grupo/texto` ou renomeie um.
- **"o projeto não tem a trilha ..."**: só as trilhas que têm som saem; a mensagem lista as que existem.
- **Uma região começa depois do fim do áudio**: ela é pulada, com aviso; se passa do fim, é cortada no fim.

### Importar áudio bruto
<!-- tarefa: importar-bruto -->
Converte um arquivo de áudio sem cabeçalho (PCM bruto, de um gravador ou de um programa) num WAV na pasta do projeto e o põe como voz gravada, como o "Importar dados brutos" do Audacity.

#### Quando usar

Você tem um arquivo `.raw`, `.pcm` ou `.sw` que nenhum programa abre sozinho, porque ele não diz como ler os bytes. Aqui você diz: a codificação, a ordem dos bytes, os canais e a taxa de amostragem.

**Pedidos que levam a esta tarefa:**
- "Importa esse PCM de 16 bits, 48 kHz, mono"
- "Esse áudio bruto veio de um gravador; põe no projeto"

#### Antes de começar

- Como o arquivo foi gravado. A codificação: `s8`, `u8`, `s16`, `u16`, `s24`, `s32`, `f32`, `f64`, `ulaw` ou `alaw`; a ordem dos bytes: `little` (a mais comum no Windows) ou `big`; os canais (1 mono, 2 estéreo) e a taxa em Hz.
- Se o arquivo tem um cabeçalho que você quer pular, quantos bytes (`--offset-bytes`), e se quer só uma parte dele (`--percent`).

#### Pela IA

Diga: "Importa o `gravacao.pcm`, 16 bits, 48 kHz, mono, no projeto `meu-episodio`." O arquivo original não muda: o WAV nasce na pasta do projeto e entra em `audio.voiceover`. Se o projeto não existe, nasce um projeto só de áudio.

#### Chamadas das ferramentas

```json
[
  {"tool": "import_raw_audio", "arguments": {"name": "meu-episodio", "src": "C:/audios/gravacao.pcm", "encoding": "s16", "byte_order": "little", "channels": 1, "sample_rate": 48000, "start": 0}, "para": "converter o PCM bruto em WAV e pô-lo como voz gravada"},
  {"tool": "validate_project", "arguments": {"name_or_path": "meu-episodio"}, "para": "conferir a duração que o áudio importado deu"}
]
```

#### Pela interface

A importação de áudio bruto é pela CLI ou pela IA (ela pede o formato dos bytes, que não cabe adivinhar). Depois de importar, o **Editor** mostra o áudio na trilha **VO** e o botão **Exportar áudio** o grava no formato que você quiser.

#### Pela CLI

```powershell
dmaker audio import-raw meu-episodio C:\audios\gravacao.pcm --encoding s16 --byte-order little --channels 1 --sample-rate 48000
dmaker audio import-raw meu-episodio C:\audios\outro.raw --encoding f32 --sample-rate 44100 --start 12.5 --name outro
```

Um WAV que já existe só é trocado com `--overwrite`.

#### Como conferir

`dmaker validate meu-episodio` mostra a duração. Um PCM de 16 bits, 48 kHz, mono de 2 s vira um WAV de 2 s no mesmo tom (o teste importa um seno de 440 Hz e mede o pico da frequência).

#### Se der errado

- **Só ruído ou chiado**: a ordem dos bytes ou a codificação está errada; tente `--byte-order big` ou outro `--encoding`.
- **Som lento ou rápido**: a taxa ou os canais estão errados (estéreo lido como mono dobra a velocidade aparente).
- **"o arquivo ... já existe na pasta do projeto"**: escolha outro `--name` ou use `--overwrite`.
- **"o arquivo não tem amostras depois do deslocamento inicial"**: o `--offset-bytes` passa do tamanho do arquivo.

### Fazer um episódio de podcast
<!-- tarefa: podcast -->
Monta um episódio só de áudio com a gravação entre uma música de abertura e uma de encerramento, normalizado a -16 LUFS e gravado como MP3 com as etiquetas do episódio.

#### Quando usar

Você gravou o episódio e quer o arquivo final para publicar, com a vinheta no começo e no fim e o volume no padrão de podcast. A voz passa por uma Redução de ruído automática e moderada (8 dB, `limpeza` ligada por padrão): o perfil é o trecho mais quieto da gravação, e uma gravação sem pausa só de ruído (ou já limpa) sai como entrou.

**Pedidos que levam a esta tarefa:**
- "Faz o episódio 12 do podcast com essa gravação e a vinheta"
- "Monta o MP3 do episódio com abertura, voz e encerramento a -16 LUFS"

#### Antes de começar

- A gravação (`voz`) e o arquivo da música (`trilha`): os dois são obrigatórios, e o modelo não tem caminho padrão. A abertura toca o começo da música por `abertura` segundos (padrão 8) e o encerramento toca o final dela por `encerramento` segundos (padrão 10). A voz entra depois da abertura.
- As etiquetas do episódio: `artista`, `titulo`, `album`, `faixa`, `ano`, `genero` (padrão Podcast) e `comentario`; o que ficar vazio vale o modelo da marca (`marca`), se ela tiver.
- A limpeza da voz (`limpeza`, padrão ligada): põe um efeito `noise_reduction` automático de 8 dB na voz gravada. `limpeza=false` deixa a voz como foi gravada. Para um chiado forte, pegue um perfil de um trecho só de ruído e ajuste o efeito (tarefa "Tirar o chiado de uma gravação (Redução de ruído)").

#### Pela IA

Diga: "Cria o episódio `ep12` do podcast com a gravação `C:/audios/ep12.wav` e a vinheta `C:/audios/tema.mp3`, título Episódio 12." A IA cria o projeto pelo modelo `podcast` e exporta o MP3.

#### Chamadas das ferramentas

```json
[
  {"tool": "new_from_template", "arguments": {"template": "podcast", "name": "ep12", "params": {"voz": "C:/audios/ep12.wav", "trilha": "C:/audios/tema.mp3", "titulo": "Episódio 12", "artista": "Meu Programa", "faixa": "12"}}, "para": "criar o projeto do episódio"},
  {"tool": "validate_project", "arguments": {"name_or_path": "ep12"}, "para": "conferir a duração: abertura, voz e encerramento"},
  {"tool": "audio_export", "arguments": {"name": "ep12"}, "para": "gravar o MP3 a -16 LUFS com as etiquetas"}
]
```

#### Pela interface

Interface nova, **Projetos**, **Novo projeto**, modelo **podcast**: escolha a gravação e a vinheta, preencha as etiquetas e crie. No **Editor**, a trilha **VO** mostra a voz, a **MUS** as duas músicas, e o botão **Exportar áudio** grava o arquivo.

#### Pela CLI

```powershell
dmaker new-from-template podcast ep12 --param voz=C:\audios\ep12.wav --param trilha=C:\audios\tema.mp3 --param titulo="Episódio 12" --param artista="Meu Programa" --param faixa=12
dmaker audio export ep12
```

Sem `--preset`, vale o formato do modelo (`audio/mp3`); `--param formato=audio/m4a` troca o formato, `--param loudness=-14` o alvo e `--param limpeza=false` desliga a Redução de ruído da voz.

#### Como conferir

`dmaker validate ep12` mostra a duração (abertura + voz + encerramento). O arquivo sai em `output\ep12__audio-mp3.mp3` com as etiquetas no `ffprobe` e o volume em -16 LUFS (medido pelo relatório de QA).

#### Se der errado

- **Faltam parâmetros obrigatórios**: o modelo pede `voz` e `trilha`, os dois arquivos de áudio.
- **A música cobre a voz no começo**: a música abaixa sob a voz (ducking); se ainda atrapalha, aumente a `abertura` para a voz entrar depois dela.
- **O episódio ficou longo demais ou curto**: a duração é a da gravação mais a abertura e o encerramento; ajuste os dois.
- **A voz ficou abafada**: a limpeza automática achou "ruído" onde havia som de fundo que faz parte do episódio; passe `limpeza=false` e, se quiser, ponha a Redução de ruído com um perfil que você escolher.

## Edição de áudio

O DMaker trata o som como o Audacity: qualquer item de áudio (o som de um clipe, uma voz gravada, uma narração, a música, uma faixa externa, o áudio de um picture-in-picture) ou a mistura inteira recebe uma **cadeia de efeitos**, em ordem, com os mesmos nomes e as mesmas faixas de valores que o Audacity usa. A diferença é que **nada sobrescreve o arquivo original**: a cadeia fica na spec, o render e a prévia da linha do tempo aplicam a mesma cadeia (o que você ouve no play é o que sai no vídeo), e cada item tratado fica em cache, então mudar um parâmetro refaz só aquele item.

### Do Audacity para o DMaker

Esta tabela traduz o que se faz no Audacity para o que se escreve no DMaker. Os efeitos ficam sempre numa lista `effects` (ou em `audio.master_effects`, para a mistura inteira); cada efeito leva `enabled` (liga e desliga sem apagar, como o botão de bypass) e, se quiser, `start` e `end`. Cada chamado novo do épico de áudio acrescenta as suas linhas aqui. A edição de onda (silenciar, cortar, colar, envelope, canais, ganho e pan por trilha, desfazer e refazer) tem as tarefas "Reparar o som de um item", "Copiar, colar, dividir e juntar trechos de áudio" e "Desfazer e refazer uma edição".

| Função do Audacity | Como fazer no DMaker | Tarefa |
| --- | --- | --- |
| Selecionar um trecho e aplicar um efeito só nele | Ponha `start` e `end` (segundos do item) no efeito. Fora do intervalo o som passa intacto, com uma emenda de 10 ms entre o seco e o tratado que evita o estalo | "Aplicar efeitos de áudio em um item ou no master" |
| Pilha de efeitos, com o botão de ligar e desligar | A lista `effects`, na ordem em que o som passa; `enabled: false` desliga o efeito sem tirá-lo | "Aplicar efeitos de áudio em um item ou no master" |
| Aplicar o efeito em uma trilha | `effects` do item: `timeline[N]` (o som do clipe), `overlays[N]` (o áudio de um PiP), `audio.voiceover[N]`, `audio.narration[N]`, `audio.music` ou `audio.tracks[N]` | "Aplicar efeitos de áudio em um item ou no master" |
| Aplicar o efeito em todas as trilhas (a mistura) | `audio.master_effects`, depois da música, da voz e dos efeitos sonoros e antes da normalização final de loudness, que continua valendo por cima | "Aplicar efeitos de áudio em um item ou no master" |
| Efeito > Amplify (Amplificar) | `{"type": "amplify", "gain_db": 6}`. `"prevent_clipping": true` faz o que desmarcar "Permitir clipping" faz: o ganho é limitado para o pico ficar em 0 dBFS no máximo | "Aplicar efeitos de áudio em um item ou no master" |
| Efeito > Normalize (Normalizar) | `{"type": "normalize", "peak_db": -1}`, com `remove_dc` (padrão ligado) e `stereo_independent` (cada canal ao próprio pico) | "Aplicar efeitos de áudio em um item ou no master" |
| Efeito > Invert (Inverter) | `{"type": "invert"}` troca o sinal de cada amostra; duas vezes devolve o som exato | "Aplicar efeitos de áudio em um item ou no master" |
| Efeito > Reverse (Reverter) | `{"type": "reverse"}` toca o item (ou o intervalo) de trás para a frente | "Aplicar efeitos de áudio em um item ou no master" |
| Efeito > Repeat (Repetir) | `{"type": "repeat", "times": 2}`. Aqui `times` conta quantas vezes o trecho toca no total (2 dobra); o campo do Audacity conta as repetições além da primeira, então o "1" de lá é o "2" daqui. Só vale em voz gravada e em música, porque aumenta a duração | "Aplicar efeitos de áudio em um item ou no master" |
| Efeito > Noise Reduction (Redução de Ruído), com o "Get Noise Profile" | `{"type": "noise_reduction", "reduction_db": 12, "sensitivity": 6, "smoothing_bands": 3, "profile": "sala"}`, com os mesmos nomes e faixas do Audacity (redução de 0 a 48 dB, sensibilidade de 0 a 24, suavização de 0 a 12 bandas). O perfil é o trecho que só tem chiado, guardado com nome em `audio.noise_profiles` pelo `noise_profile` (`dmaker audio noise-profile add`, ou o botão **Pegar perfil de ruído**); `"profile": "auto"` usa o trecho mais quieto do item | "Tirar o chiado de uma gravação (Redução de ruído)" |
| Efeito > Click Removal (Remover Cliques) | `{"type": "click_removal", "threshold": 200, "max_spike_width": 20}`: limiar de 0 a 900 e largura máxima do pico de 0 a 40 amostras, os padrões do Audacity | "Consertar cliques, voz estourada e pausas longas" |
| Efeito > Clip Fix (Corrigir Clipping) | `{"type": "clip_fix", "threshold_percent": 100, "reduce_db": 0}`: reconstrói os picos achatados a partir de `threshold_percent` do fundo de escala (se o pico foi cortado em 70%, use 70) e baixa o volume depois em `reduce_db` | "Consertar cliques, voz estourada e pausas longas" |
| Efeito > Repair (Reparar) | `{"type": "repair", "start": 12.3405, "end": 12.3425}`: refaz de 1 a 128 amostras (2,7 ms a 48 kHz) com o som de antes e de depois; um trecho maior é recusado com a mensagem, como no Audacity | "Consertar cliques, voz estourada e pausas longas" |
| Efeito > Truncate Silence (Truncar Silêncio) | `audio_truncate_silence` (`dmaker audio truncate-silence`): pausas abaixo de `threshold_db` (-20) e de pelo menos `min_duration` (0,5 s) viram `truncate_to` segundos (`mode: "truncate"`) ou perdem parte do excesso (`mode: "compress"`, com `compress_percent`). Não é um efeito porque encurta o item: no clipe corta a imagem junto e os marcadores acompanham | "Consertar cliques, voz estourada e pausas longas" |
| Trilha de rótulos: um ponto ou uma região com nome | `markers` na spec, um instante (`at`) ou uma região (`start` e `end`) com `text`, `color` e `group`; cada grupo é uma trilha **MK** na linha do tempo, e os marcadores acompanham os cortes | "Marcar instantes e trechos com marcadores" |
| Importar e exportar rótulos (arquivo `.txt`) | `markers_import` e `markers_export` (`dmaker markers import` e `dmaker markers export`): o `.txt` do Audacity entra e sai idêntico | "Marcar instantes e trechos com marcadores" |
| Pôr um rótulo no ponto de reprodução e dividir em partes iguais | A tecla **M** no editor (ou `marker_add`) marca o cursor; `markers_regular` cria marcadores a cada N segundos ou em N partes | "Marcar instantes e trechos com marcadores" |
| Edit > Remove Special > Silence Audio (Silenciar) | `audio_silence` (`dmaker audio silence`): zera o som do intervalo sem mudar a duração. É o efeito `silence`, com a emenda de 10 ms nas bordas; a imagem não muda. A forma "Split Delete" (o buraco fica onde estava) é esta | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Edit > Delete (Cortar, com o resto recuando) | `audio_cut` (`dmaker audio cut`): tira o intervalo e o resto recua. Na voz gravada e na música o item encolhe (e a voz gravada seguinte recua junto); no clipe, no PiP e na narração a duração é presa, então o fim completa com silêncio | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Ferramenta Envelope | `audio_envelope` (`dmaker audio envelope`): pontos (instante, ganho em dB) ligados por retas em dB, o efeito `envelope`. Na interface, a ferramenta **Envelope** do painel Áudio põe e arrasta os pontos sobre a onda. "Subir a música no fim" é um envelope em `audio.music` | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Ferramenta Time Shift (deslocar no tempo) | `audio_shift` (`dmaker audio shift`): `audio_offset` no clipe, no PiP e na faixa externa (positivo atrasa o som em relação à imagem, e o som pode vir de fora do `start` e `end` do clipe); na voz gravada e na narração, o `start` | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Cabeçalho da trilha: ganho (Gain) e pan | `track_set` com `gain_db` e `pan` (de -1, tudo à esquerda, a 1, tudo à direita) em `A1`, `A2`..., `MUS`, `NAR`, `VO` ou `SFX` (`dmaker audio track`). Na interface, o botão **dB** do cabeçalho da trilha na linha do tempo abre o ganho (de -60 a +24 dB) e o pan. Ficam em `tracks` da spec e valem na prévia e no render | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Cabeçalho da trilha: Mute e Solo | `track_set` com `muted` e `solo`; na interface, os botões **M** e **S** do cabeçalho. Com alguma trilha de áudio em solo, as outras trilhas de áudio ficam mudas, na prévia e no render | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Tracks > Mix > Stereo Track to Mono | `audio_channels` com `mode` `mono` (`dmaker audio channels`): mistura os dois canais; é o efeito `channels` | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Tracks > Swap Stereo Channels | `audio_channels` com `mode` `swap`: troca o canal esquerdo e o direito | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Usar só o canal esquerdo ou direito (a lapela gravada de um lado só) | `audio_channels` com `mode` `left` ou `right`: o canal escolhido sai nos dois lados | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Tracks > Split Stereo to Mono | `audio_split_stereo` (`dmaker audio split-stereo`): vira dois itens, um `left` e um `right`; numa faixa externa são duas trilhas com o pan duro em cada lado, que soam como o original | "Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar" |
| Edit > Copy e Paste | `audio_paste` (`dmaker audio paste`): copia um trecho de qualquer item com som (clipe, PiP, voz gravada, música) e cola num instante (`at`, aceita `marker:texto`) como uma voz gravada nova, no mesmo arquivo, com o volume, o pan e os efeitos do original | "Copiar, colar, dividir e juntar trechos de áudio" |
| Edit > Duplicate | `audio_duplicate` (`dmaker audio duplicate`): cola o item, ou um trecho dele, logo depois do original | "Copiar, colar, dividir e juntar trechos de áudio" |
| Clip > Split e Join (dividir e juntar) | `audio_split` (`dmaker audio split`) divide uma voz gravada em duas no ponto; `audio_join` (`dmaker audio join`) junta duas vizinhas que são pedaços seguidos do mesmo arquivo, e recusa dizendo o motivo se não são | "Copiar, colar, dividir e juntar trechos de áudio" |
| Edit > Remove Special > Trim Audio (aparar fora da seleção) | `audio_trim` (`dmaker audio trim`): na voz gravada o trecho do arquivo encolhe para a seleção; nos outros itens, o que está fora da seleção é silenciado | "Copiar, colar, dividir e juntar trechos de áudio" |
| Edit > Undo e Redo (Ctrl+Z e Ctrl+Y) | `undo_edit` e `redo_edit` (`dmaker undo` e `dmaker redo`): valem para toda edição gravada pelo MCP e pela CLI, devolvem a spec exatamente como estava e guardam até 50 passos na pasta `history` do projeto. `edit_history` (`dmaker history`) lista os passos. A interface tem o desfazer dela | "Desfazer e refazer uma edição" |
| Exportar áudio (WAV, MP3, FLAC, OGG, Opus, M4A, AIFF) | `output.preset` de áudio (`audio/mp3`...) faz o projeto gravar só o som, sem imagem; `audio_export`, `dmaker audio export` e o botão **Exportar áudio** gravam o arquivo, e o `export_project` aceita os mesmos presets. `output.audio_format` dá a taxa de amostragem, os canais, a profundidade (16, 24, 32 float) e a taxa de bits (CBR, VBR, ABR) | "Exportar o áudio de um projeto em WAV, MP3, FLAC e outros formatos" |
| Edit Metadata Tags (etiquetas do arquivo) | `output.metadata` com artista, título, álbum, faixa, ano, gênero e comentário (ID3v2.3 no MP3, Vorbis no FLAC, OGG e Opus), com um modelo por marca no `metadata` do `brand.json` | "Exportar o áudio de um projeto em WAV, MP3, FLAC e outros formatos" |
| Normalizar a saída para -14, -16 ou -23 LUFS | `audio.target_lufs`, com os alvos pelo nome no `loudness` do `audio_export` e na interface: `redes` (-14), `podcast` (-16) e `broadcast` (-23, EBU R128) | "Exportar o áudio de um projeto em WAV, MP3, FLAC e outros formatos" |
| Export Multiple por rótulos (um arquivo por região, com pausas) | `audio_export` com `mode: "regions"` (`dmaker audio export --mode regions`): um arquivo por região de marcador, com o texto do marcador no nome; `pauses` exporta também o áudio entre as regiões | "Dividir um áudio em vários arquivos" |
| Export Multiple por trilhas | `audio_export` com `mode: "stems"`: um arquivo por trilha de som (`NAR`, `VO`, `MUS`, `SFX`, `A1`), todos com o mesmo ganho linear da normalização do mix, de modo que a soma reproduz o mix; os efeitos do master ficam de fora | "Dividir um áudio em vários arquivos" |
| Export Selected Audio (só a seleção) | `audio_export` com `mode: "selection"` e `start` e `end` em segundos ou `marker:<texto>` | "Dividir um áudio em vários arquivos" |
| Importar dados brutos (Import Raw Data) | `import_raw_audio` (`dmaker audio import-raw`): codificação, ordem dos bytes, canais e taxa; o PCM vira um WAV na pasta do projeto e entra como voz gravada, sem mexer no arquivo original | "Importar áudio bruto" |
| Modelo de projeto de podcast | O modelo `podcast` (`new_from_template`): música de abertura, voz gravada e música de encerramento, -16 LUFS, MP3 com etiquetas | "Fazer um episódio de podcast" |
| Analyze > Contrast (Contraste) | `audio_analyze` com `"analyzer": "contrast"` (`dmaker audio analyze run ... contrast`): dois trechos do mesmo som, a fala e o fundo (`foreground_start`, `foreground_end`, `background_start`, `background_end`); devolve a diferença em dB e se chega aos 20 dB da WCAG 1.4.7. O `qa_report` faz a mesma conta sobre a voz e a música da mistura, nos trechos com fala, e avisa abaixo de 20 dB com o instante do pior trecho | "Analisar o áudio: estouro, nível, contraste, espectro e sons" |
| Analyze > Find Clipping (Achar Clipping) | `"analyzer": "clipping"`, com `start_threshold` e `stop_threshold` (3 e 3, como no Audacity): cada trecho com amostras seguidas no teto, por canal, com início e fim; `--mark` põe um marcador em cada um, no grupo `clipping`. O `qa_report` aponta o estouro na saída final (erro) e em cada item (aviso), com o instante | "Analisar o áudio: estouro, nível, contraste, espectro e sons" |
| Analyze > Measure RMS (Medir RMS) | `"analyzer": "rms"`: RMS, pico e deslocamento DC de cada canal, em dBFS; com `window` (segundos) devolve também o RMS de cada janela, e `--out` grava essa tabela em CSV | "Analisar o áudio: estouro, nível, contraste, espectro e sons" |
| Analyze > Plot Spectrum (Espectro de Frequência) e o botão Export | `"analyzer": "spectrum"`, com `algorithm` (`spectrum`, `autocorrelation`, `enhanced_autocorrelation` ou `cepstrum`), `window` (Hann, Hamming, Blackman, Blackman-Harris, Welch, Bartlett, retangular, gaussianas), `size` (128 a 65536) e `axis` (`log` ou `linear`). `--out` grava o CSV (uma frequência e um dB por linha, como o Export) ou o gráfico em PNG; na interface, **Ver espectro** no painel Filtros, com o cursor de frequência, nota e dB | "Analisar o áudio: estouro, nível, contraste, espectro e sons" |
| Analyze > Label Sounds (Marcar Sons) | `"analyzer": "sounds"`, com `mode` (`sounds` ou `silences`), `threshold_db`, `min_silence`, `min_sound` e `position` (`region`, `start` ou `end`: cobrindo o trecho, antes ou depois): grava os marcadores no grupo `sons`, e rodar de novo troca só esse grupo | "Analisar o áudio: estouro, nível, contraste, espectro e sons" |
| Analyze > Beat Finder (Achar Batidas) | `"analyzer": "beats"`, com `threshold_percent` (65, como no Audacity), `min_distance` e `smoothing`: marca as batidas no grupo `batidas` e devolve o andamento estimado em BPM | "Cortar os clipes no ritmo da música" |
| Tools > Sample Data Export (Exportar Amostras) | `"analyzer": "samples"`, com `limit` (100, como no Audacity) e `unit` (`linear` ou `db`): o número, o instante e o valor de cada amostra por canal; `--out` grava em `.csv` ou `.txt` (com tabulação) | "Analisar o áudio: estouro, nível, contraste, espectro e sons" |
| Mostrar a onda, o zoom e a régua em tempo e em amostras | O painel **Áudio** do editor (duplo clique num item de áudio da linha do tempo, ou **Editar áudio**): a onda de cada canal, do áudio inteiro até a amostra, com os picos servidos por zoom e guardados em cache (uma hora de áudio abre em segundos); a régua mostra o tempo e, perto da amostra, o número delas | "Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar" |
| Ferramenta de seleção, Shift para estender, selecionar tudo e selecionar até o rótulo | No painel Áudio: arrastar seleciona, Shift e clique estende a ponta mais perto, puxar a borda a muda, duplo clique seleciona tudo e **Até o marcador** (Alt, Shift e seta) vai do cursor ao marcador mais próximo | "Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar" |
| Play, Loop Play (Shift+Espaço), Play Cut Preview (C), velocidade de reprodução e medidor | No painel Áudio: Espaço toca exatamente a seleção (sem seleção, do cursor ao fim), **Loop** repete sem emenda, **Prévia do corte** toca 2 s antes e 2 s depois pulando a seleção, a velocidade vai de 0,25x a 4x (muda o tom, como numa fita) e o medidor mostra o nível de cada canal, o pico segurado e o clipping | "Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar" |
| Scrubbing (arrastar a agulha ouvindo) | Arrastar na régua do painel Áudio toca um pedaço curto do som onde o mouse passa | "Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar" |
| Aplicar um efeito com Preview | Botão **Efeito...** do painel Áudio: o formulário sai do catálogo (`audio_effects`), **Prévia** toca os primeiros 10 s da seleção com o efeito sem gravar nada, **Antes** e **Depois** alternam sem interromper o som e **Aplicar** grava `audio_effect` com o `start` e o `end` da seleção. O render soa igual à prévia (a mesma cadeia, o mesmo cache) | "Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar" |
| Ferramenta Desenhar (Draw Tool) | Ferramenta **Desenho** do painel Áudio (tecla 3), só no zoom máximo e a 48 kHz: arrastar desenha o valor das amostras e vira o efeito `draw` (até 512 amostras, com `channel` `both`, `left` ou `right`), sem mexer no arquivo | "Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar" |
| Atalhos de teclado do Audacity (Espaço, Ctrl+B, Ctrl+L, Ctrl+I, Ctrl+Z) | Valem com o foco dentro do painel Áudio e se trocam em **?**, na seção "Painel Áudio": Espaço toca, Ctrl+B põe um marcador na seleção, Ctrl+L silencia, Ctrl+I divide no cursor e Ctrl+Z desfaz. Fora do painel as teclas do editor seguem como sempre | "Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar" |
| Vista de espectrograma e multivista (onda e espectro) | No painel Áudio, o seletor **Vista**: **Espectrograma** e **Onda e espectro**. Escala linear, logarítmica, Mel, Bark ou ERB, esquema de cores, faixa de frequência, janela e tamanho, ganho e alcance (o popover **Ajustes**); a imagem sai do servidor por zoom e fica em cache | "Apagar um som pela frequência: espectrograma e edição espectral" |
| Seleção espectral (frequência inferior, superior e central) | A ferramenta **Espectral** do painel marca um retângulo no tempo e na frequência; na spec e no MCP são `start`, `end`, `low_hz` e `high_hz` do efeito, ou `region: "marker:<texto>"` com um marcador espectral | "Apagar um som pela frequência: espectrograma e edição espectral" |
| Spectral Delete (Apagar Espectral) | Efeito `spectral_delete`: tira a energia do retângulo (STFT com máscara de bordas suaves, 3 bins na frequência e 21 ms no tempo), sem buraco metálico | "Apagar um som pela frequência: espectrograma e edição espectral" |
| Spectral Edit Multi Tool (Multiferramenta Espectral) | Efeito `spectral_multi_tool`: as duas bordas rejeitam a banda, só a de baixo é passa-alta, só a de cima é passa-baixa | "Apagar um som pela frequência: espectrograma e edição espectral" |
| Spectral Edit Parametric EQ (EQ Paramétrico Espectral) | Efeito `spectral_eq`: `gain_db` na banda entre `low_hz` e `high_hz` | "Apagar um som pela frequência: espectrograma e edição espectral" |
| Spectral Edit Shelves (Prateleiras Espectrais) | Efeito `spectral_shelves`: `gain_db` acima da borda de baixo, abaixo da de cima, ou entre as duas | "Apagar um som pela frequência: espectrograma e edição espectral" |
| Marcador espectral (rótulo com faixa de frequência) | **Marcador** (Ctrl+B) numa seleção com frequência guarda `low_hz` e `high_hz`; o arquivo de rótulos do Audacity os leva e traz | "Apagar um som pela frequência: espectrograma e edição espectral" |
| Cortar o vídeo no ritmo da música (rótulos de batida) | `cut_on_beat` (`dmaker audio analyze cut-on-beat`): para cada fronteira entre clipes, a batida mais perto dentro de `tolerance`; só propõe a lista, e com `apply` os cortes andam por aparas, sem mudar a duração, com os marcadores acompanhando | "Cortar os clipes no ritmo da música" |
| Efeito > Compressor | `{"type": "compressor", "threshold_db": -20, "ratio": 4, "knee_db": 6, "attack_ms": 10, "release_ms": 100, "makeup_db": 0, "lookahead_ms": 1}`, com os parâmetros do compressor do Audacity 3.6. A razão vai até 20:1 e o joelho até 18 dB (os limites do filtro do ffmpeg); **acima de 20:1, use o Limitador**. O lookahead é um atraso compensado: o detector enxerga o pico antes e o som não anda | "Controlar o volume: compressor, limitador, noise gate e loudness" |
| Efeito > Limiter (Limitador) | `{"type": "limiter", "limit_type": "hard", "ceiling_db": -1, "input_gain_db": 0, "lookahead_ms": 5, "release_ms": 50}`. O teto é em **dBTP** (pico verdadeiro): o limitador roda com sobreamostragem de 4x e o teto interno fica 0,5 dB abaixo do pedido, margem medida em seis sinais. `limit_type` é `hard` (rígido) ou `soft` (suave, que começa a abaixar uns 4 dB antes do teto) | "Controlar o volume: compressor, limitador, noise gate e loudness" |
| Efeito > Noise Gate | `{"type": "noise_gate", "threshold_db": -40, "reduction_db": 24, "attack_ms": 10, "hold_ms": 50, "release_ms": 100, "stereo_link": true}`. O ataque abre o gate ANTES de o som passar do limiar, então o começo da palavra passa inteiro; o limiar é de **pico**. **Analisar ruído** (`audio_effect_action`, `dmaker audio effect action`, o botão no cartão) sugere o limiar a partir de um trecho sem fala. Não tem o "Gate frequencies above" do Audacity | "Controlar o volume: compressor, limitador, noise gate e loudness" |
| Efeito > Loudness Normalization (Normalização de Loudness) | `{"type": "loudness_normalize", "mode": "lufs", "target_db": -16, "dual_mono": true}` ou `"mode": "rms"`. Um ganho único por item (sem limitar o pico: ponha o Limitador depois), só no intervalo. `dual_mono` ligado (padrão do Audacity) mede o arquivo mono como a mistura o toca, nos dois lados; desligado, o mono mede 3 LU abaixo e o ganho sobe 3 dB | "Controlar o volume: compressor, limitador, noise gate e loudness" |
| Efeito > Auto Duck | `audio.ducks`: `{"background": "A2", "key": "A3", "amount_db": -12, "threshold_db": -30, "max_pause": 1, "outer_fade_down": 0.5, "inner_fade_down": 0, "inner_fade_up": 0, "outer_fade_up": 0.5}` (`auto_duck_add` no `edit_project`, `dmaker audio duck add`). Os ids são os da linha do tempo: `A1`, `A2...`, `MUS`, `NAR`, `VO`, `SFX`. **Limite:** o `A1`, que já contém as faixas externas, não abaixa sob elas; as demais combinações valem, inclusive a faixa externa sob o `A1` (a câmera), a narração, a voz gravada, os efeitos e a música. A chave `A1` é só o som dos próprios trechos, sem as faixas externas e sem os PiPs. O ducking antigo da música (`music.ducking`) é o caso da música das regras: uma regra com `"background": "MUS"` o substitui | "Abaixar uma trilha enquanto outra fala (Auto Duck)" |
| Predefinições de efeitos | `audio_effect` com `"action": "preset"` (`dmaker audio effect preset`, o grupo **Predefinições e macros** do menu **+ Efeito**): `podcast_voice` (gate leve, compressor 3:1 a -18 dB, -16 LUFS e limitador a -1 dBTP), `reels_voice` (compressor 4:1 a -20 dB, -14 LUFS e limitador a -1 dBTP) e `hold_peaks` (limitador suave a -1 dBTP). Cada efeito entra separado e editável. No `audio.master` a predefinição com gate é recusada | "Controlar o volume: compressor, limitador, noise gate e loudness" |
| Analyze > Measure RMS, com o LUFS | O bloco **Nível do item** do painel Filtros mede, sob demanda (**Medir**), o RMS, o pico e o LUFS integrado do item como ele soa | "Controlar o volume: compressor, limitador, noise gate e loudness" |
| Effect > Bass and Treble (Graves e Agudos) | `{"type": "bass_treble", "bass_db": 6, "treble_db": -3, "volume_db": 0}`: duas prateleiras, os graves abaixo de 250 Hz e os agudos acima de 4 kHz (as frequências do Audacity), cada uma de -30 a +30 dB, e o volume depois delas, também de -30 a +30 dB | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Effect > Graphic EQ (EQ Gráfico) | `{"type": "graphic_eq", "gains_db": [0, 0, ..., 6, ...]}` com as 31 bandas de terço de oitava de 20 Hz a 20 kHz, cada uma de -20 a +20 dB (a 23ª é a de 3,15 kHz). `interpolation` é `bands` (padrão: cada banda mantém o ganho dela dentro do seu terço de oitava, e +6 dB em 3,15 kHz mede +6 dB nessa banda) ou `cubic`, `cosine` e `linear` (uma curva liga os controles, como no Audacity). `length` é o tamanho do filtro, de 21 a 8191 amostras (padrão 8191). Na interface são os 31 controles deslizantes, com o gráfico da resposta ao vivo | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Effect > Filter Curve EQ (EQ por Curva) | `{"type": "filter_curve_eq", "points": [{"hz": 100, "db": 6}, {"hz": 3000, "db": -4}], "scale": "log", "interpolation": "cubic", "length": 8191}`: até 40 pontos (frequência de 20 Hz a 20 kHz, ganho de -40 a +40 dB); fora do primeiro e do último o ganho se mantém. `scale` é `log` (a curva traçada por oitavas) ou `linear` (por Hz); `interpolation`, `cubic` (sem ultrapassar os pontos vizinhos), `cosine` ou `linear`. Na interface, os pontos se arrastam no gráfico (clique duas vezes no fundo para acrescentar e num ponto para tirar) | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Effect > High-Pass Filter (Passa-alta) | `{"type": "highpass", "frequency_hz": 80, "slope_db": 24}`: derruba o que está abaixo de `frequency_hz`, com inclinação de 6 a 48 dB por oitava, de 6 em 6 (um Butterworth de ordem 1 a 8). Com 80 Hz a 24 dB, um tom de 40 Hz cai 24 dB e o de 1 kHz não muda. É o nome que as receitas de "limpar gravação" usam | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Effect > Low-Pass Filter (Passa-baixa) | `{"type": "lowpass", "frequency_hz": 3000, "slope_db": 12}`: derruba o que está acima de `frequency_hz`, com a mesma inclinação de 6 a 48 dB por oitava | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Effect > Notch Filter | `{"type": "notch", "frequency_hz": 60, "q": 10}`: tira uma frequência só. O `q` (0,1 a 100; o padrão do Audacity é 1) diz a estreiteza: com 1 o corte é largo (200 Hz já cai 0,4 dB), com 10 a 30 só o zumbido sai e a voz fica intacta. O tom de 60 Hz cai mais de 50 dB | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Prateleira de graves e de agudos (Shelf) | `{"type": "low_shelf", "frequency_hz": 200, "gain_db": -9, "slope": 1}` e `{"type": "high_shelf", "frequency_hz": 4000, "gain_db": 6}`: mudam em `gain_db` (-40 a +40) tudo abaixo ou acima de `frequency_hz`. `slope` de 0,1 a 1 abre a transição (1 é a mais firme sem ondulação) | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Effect > Classic Filters (Filtros Clássicos) | `{"type": "classic_filter", "family": "chebyshev1", "mode": "lowpass", "order": 6, "frequency_hz": 2000, "ripple_db": 1, "stopband_db": 30}`: `family` é `butterworth`, `chebyshev1` (ondulação de `ripple_db` na banda passante; o corte é onde ela termina) ou `chebyshev2` (rejeição mínima de `stopband_db`; o corte é onde a rejeição começa); `mode` é `lowpass` ou `highpass`; `order` de 1 a 10 | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Desenho da resposta de frequência do efeito | `audio_effect_response` (`dmaker audio effect response`, a rota `POST /api/audio-effects/response`): o ganho em dB de 20 Hz a 20 kHz em oitavas, por conta pura, sem ffmpeg. É a curva do gráfico do cartão do efeito e da janela **Efeito...**, calculada das MESMAS seções de filtro (ou da MESMA curva) que o render aplica: medida em ruído rosa, difere do som renderizado no máximo 0,1 dB nos filtros e no máximo 0,6 dB no EQ por pontos (o pior caso é um EQ Gráfico com saltos de 24 dB entre bandas vizinhas) | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Predefinições de equalização do Audacity (Bass Boost, Bass Cut, Treble Boost, Treble Cut, Telephone, AM Radio, 100Hz Rumble) | `audio_effect` com `"action": "preset"` (o grupo **Predefinições e macros** do menu **+ Efeito**): `bass_boost`, `bass_cut`, `treble_boost`, `treble_cut`, `telephone` (EQ por curva de 300 Hz a 3,4 kHz), `am_radio` (EQ por curva de faixa estreita) e `rumble_100hz` (passa-alta de 100 Hz a 24 dB). Cada uma é um efeito só, que se ajusta depois | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Zumbido da rede elétrica e harmônicos | Predefinições `hum_60hz` (notches em 60, 120, 180, 240 e 300 Hz) e `hum_50hz` (50, 100, 150, 200 e 250 Hz), cada notch com Q 30: no teste, o tom de 60 Hz cai 51 dB, o de 120 Hz 70 dB e o de 180 Hz 67 dB, e a voz muda menos de 0,2 dB | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Salvar e gerenciar as suas predefinições (Manage, User Presets) | O botão **Salvar predefinição** do cartão do efeito e da janela **Efeito...** guarda o efeito com os valores que tem, por nome, como uma macro de um efeito só, num arquivo da pasta `assets/macros` (o intervalo e o bypass não entram). Ela aparece em **Predefinições e macros**, no menu **+ Efeito**, com a lixeira para apagar, e continua lá depois de reiniciar o DMaker. `audio_effect_presets` (`list`, `show`, `save`, `remove`), `dmaker audio preset save`, `list` e `remove` e a rota `/api/audio-effects/presets` fazem o mesmo; no catálogo (`audio_effects`) elas têm `origin: "user"`. As que você salvou antes do DMK-66, no `effect-presets.json`, viraram macros no primeiro uso e o arquivo foi renomeado para `effect-presets.json.importado` | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| Tools > Macros > Manage (as macros que você tem) | As macros embutidas (`clean_narration`, `clean_phone_recording`, `mp3_standard` e `ends_fade`, além das predefinições de voz, de equalização e de fade) e as suas, uma por arquivo, em `assets/macros` (globais) e em `assets/brands/<marca>/macros` (da marca). `audio_effect_presets` (`list`, `show`, `save`, `remove`), `dmaker audio macro list`, `show`, `save` e `remove`, e o grupo **Predefinições e macros** do menu **+ Efeito** | "Tratar vários áudios com uma macro: salvar, aplicar a um item e a uma pasta" |
| Tools > Macros > Add (gravar os passos de uma macro) e Presets de um efeito | Salvar a cadeia de um item como macro: o botão **Salvar a cadeia como macro** do bloco **Efeitos de áudio** (nome e onde vale: todos os projetos ou só a marca do projeto), `audio_effect_presets` com `action: "save"`, `project` e `target`, ou `dmaker audio macro save NOME --from-project PROJETO --target audio.voiceover.0`. O intervalo e o bypass de cada efeito não entram, então a macro aplicada a outro item dá a mesma lista de efeitos. Um preset de um efeito só (o **Salvar predefinição** do cartão) é uma macro com um efeito | "Tratar vários áudios com uma macro: salvar, aplicar a um item e a uma pasta" |
| Apply Macro (aplicar a macro ao projeto aberto) | `edit_project` com a operação `audio_effect`, `"action": "preset"` e o id da macro (`dmaker audio effect preset`, ou clicar na macro no menu **+ Efeito**): a cadeia entra no fim da do item, cada efeito separado, editável e num passo só do **Desfazer**. A saída (`output`) da macro é ignorada: só vale ao aplicar a arquivos. As macros da marca do projeto valem como as globais | "Tratar vários áudios com uma macro: salvar, aplicar a um item e a uma pasta" |
| Apply Macro to Files (aplicar a uma pasta de arquivos) | `apply_macro` (MCP) e `dmaker audio macro run MACRO PASTA --out SAIDA --format mp3`: cada arquivo de áudio da pasta passa só pela cadeia da macro (sem a normalização final da mistura) e sai na pasta de saída, no formato pedido ou no da macro; o original não muda. É um trabalho em segundo plano (`job_status` no MCP) com o estado em `SAIDA/.dmaker-macro`: se o processo cair, `--resume` (ou `resume: true`) pula o que já saiu inteiro e refaz o que ficou pela metade. Cada arquivo é gravado como `nome.parcial.ext` e só ganha o nome final quando termina, e `relatorio.txt` lista o que saiu e o que falhou | "Tratar vários áudios com uma macro: salvar, aplicar a um item e a uma pasta" |
| Macros que acompanham o Audacity (MP3 Conversion, Fade Ends, Noise Removal) | `mp3_standard` (**MP3 para o padrão**: Normalizar a -1 dBFS e saída MP3), `ends_fade` (**Fade nas pontas**: entrada de 0,3 s e saída de 0,6 s) e `clean_narration` (**Limpar narração**: passa-alta de 80 Hz, Redução de ruído automática, compressor, loudness a -16 LUFS e limitador a -1 dBTP; num teste com chiado e ronco somados baixou o ruído de fundo 13,2 dB e entregou -16,0 LUFS). `clean_phone_recording` (**Limpar gravação de celular**) é a receita de áudio de WhatsApp: passa-alta, estalos, Redução de ruído, Noise Gate leve e normalização a -1 dBFS | "Tratar vários áudios com uma macro: salvar, aplicar a um item e a uma pasta" |
| Efeito > Fade In e Fade Out, com a curva | `{"type": "fade_in", "duration": 2, "curve": "sine"}` e `{"type": "fade_out", ...}`: a `duration` conta da borda do item; com `start` e `end` o fade ocupa o intervalo (a `duration` não conta). As curvas são `linear`, `logarithmic`, `exponential`, `sine` (S) e `quadratic`, as do filtro `afade` do ffmpeg. `audio_fade` (`dmaker audio fade`) põe, muda ou tira o fade da borda de um item de uma vez | "Fazer fades: curva, fade parcial e fade de estúdio" |
| Alça de fade (como no Shotcut) | Na linha do tempo, o quadradinho no canto de cima de um item de áudio (o som do clipe, a voz gravada, a narração e a música) se arrasta para fazer o fade da borda; a curva é desenhada sobre a onda, solta grava (um passo do desfazer) e o duplo clique na alça troca a curva. Solte na borda para tirar o fade | "Fazer fades: curva, fade parcial e fade de estúdio" |
| Efeito > Adjustable Fade (Fade Ajustável) | `{"type": "adjustable_fade", "start_gain": 100, "end_gain": 40}`: ganho inicial e final em `percent` ou `db` (`unit`), a forma (`up`, `down`, `s_up`, `s_down`, mais `sine_up` e `sine_down`) e o ajuste do meio (`mid_adjust`, de -100 a 100: positivo demora a abrir, negativo abre logo). Fade parcial é 100% a 40%, que termina 8 dB abaixo sem chegar ao silêncio. As predefinições (`fade_linear_in`, `fade_exponential_out`, `fade_cosine_in`, `fade_s_curve_out`, `fade_partial`...) entram por `audio_effect` com `action: "preset"` | "Fazer fades: curva, fade parcial e fade de estúdio" |
| Efeito > Studio Fade Out | `{"type": "studio_fade_out", "duration": 3, "final_cutoff": 200}`: o volume fecha em curva quadrática enquanto um passa-baixa desce, em oitavas iguais, de 20 kHz até o corte final. É o fim de música de rádio. Vale também no `audio.master_effects`, para fechar a mistura inteira | "Fazer fades: curva, fade parcial e fade de estúdio" |
| Efeito > Crossfade Tracks (Cruzar Trilhas) | `audio_crossfade_tracks` (`dmaker audio crossfade-tracks`): `out_target`, `in_target`, `start`, `end` e `kind` (`constant_gain`, `constant_power_1`, `constant_power_2` ou `custom`, com `curve` e `mid_adjust`). Grava um Fade Ajustável em cada item, com as curvas casadas, num passo só do histórico; a mixagem não muda | "Cruzar o som de dois clipes ou de duas trilhas (crossfade)" |
| Clip crossfade, o J-cut e o L-cut do vídeo | `audio_crossfade` no clipe que entra (`{"duration": 0.5, "curve": "constant_power_1"}`; `audio_crossfade_clips` e `dmaker audio crossfade-clips`): o corte de imagem continua seco, no quadro exato, e o som dos dois clipes cruza em volta dele, metade antes e metade depois, com a sobra do arquivo de cada lado. Sem sobra suficiente o cruzamento encurta e avisa. Na interface, o bloco **Crossfade do som neste corte** do trecho | "Cruzar o som de dois clipes ou de duas trilhas (crossfade)" |
| Efeito > Change Pitch (Mudar Tom) | `{"type": "change_pitch", "semitones": 2}`: sobe ou desce o tom sem mudar a duração, na unidade escolhida em `mode`: `semitones` (com `cents` de ajuste fino), `notes` (de uma nota para outra: `from_note`, `from_octave`, `to_note` e `to_octave`, com A4 = 440 Hz) ou `percent` (mudança da frequência). `preserve_formants` mantém o timbre da voz. É o `rubberband` em alta qualidade: +2 semitons num tom de 440 Hz dá 493,88 Hz, e a duração muda 0 ms. Vale em qualquer item | "Mudar o tom, a velocidade e o andamento, e esticar o som" |
| Efeito > Change Speed (Mudar Velocidade e Tom, o "vinil") | `{"type": "change_speed", "mode": "rpm", "rpm_from": 45, "rpm_to": 33.333333}` ou `"mode": "percent"` com `percent`: o tom e a velocidade andam juntos, como num disco que gira mais devagar. De 45 para 33⅓ RPM o tom e a duração mudam na razão 0,7407. Muda a duração: só vale em voz gravada e em música (no clipe, use o `speed` dele) | "Mudar o tom, a velocidade e o andamento, e esticar o som" |
| Efeito > Change Tempo (Mudar Andamento) | `{"type": "change_tempo", "mode": "bpm", "bpm_from": 120, "bpm_to": 128}`, ou `"mode": "percent"` (`percent`), ou `"mode": "duration"` (`length_from` e `length_to`, em segundos): acelera ou desacelera sem mudar o tom. De 120 para 128 BPM a música dura 120/128 do que durava. Muda a duração: só vale em voz gravada e em música | "Mudar o tom, a velocidade e o andamento, e esticar o som" |
| Efeito > Sliding Stretch (Esticar Gradualmente) | `{"type": "sliding_stretch", "tempo_start": 0, "tempo_end": -50, "pitch_start": 0, "pitch_end": -12}`: o andamento (em %) e o tom (em semitons) variam em linha reta do início ao fim do trecho, como um disco que perde a rotação; a duração é a integral do andamento. Muda a duração: só vale em voz gravada e em música | "Mudar o tom, a velocidade e o andamento, e esticar o som" |
| Efeito > Paulstretch | `{"type": "paulstretch", "stretch_factor": 8, "time_resolution": 0.25}`: estica o som por um fator grande sem mudar o tom, até virar uma textura contínua (o algoritmo público de Paul Nasca, em numpy, com a fase sorteada por uma semente fixa para o resultado ser o mesmo a cada render). 8x de 5 s dão 40 s. A saída vai até 20 minutos; acima disso o efeito é recusado. Muda a duração: só vale em voz gravada e em música, e não no `audio.master_effects` | "Mudar o tom, a velocidade e o andamento, e esticar o som" |
| Os campos de cada unidade (semitons, nota, porcentagem; BPM, duração; RPM) | Na interface o seletor **Unidade** do efeito mostra só os campos do modo escolhido (a condição `shown_when` do catálogo); o valor do outro modo continua na spec, só a tela o esconde | "Mudar o tom, a velocidade e o andamento, e esticar o som" |
| A duração nova do item depois do efeito | A linha do tempo (`timeline_view`), o `validate` e a duração de um projeto só de áudio mostram o item com o tempo que ele passa a ter: o fim da voz gravada, e o campo `duration` do item **MUS** com o tamanho do arquivo da música | "Mudar o tom, a velocidade e o andamento, e esticar o som" |
| Effect > Echo (Eco) | `{"type": "echo", "delay_seconds": 0.3, "decay": 0.5}`: repete o som a cada `delay_seconds` (de 0,001 a 5 s), cada repetição o `decay` (de 0 a 1) da anterior, com realimentação, até cair a -60 dB. Com 0,3 s e 0,5, o primeiro eco de um clique de 0,8 aparece a 300 ms com 0,400 (metade), o segundo a 600 ms com 0,200, e assim por 10 repetições. É um pente feito de poucos estágios de dobra do `adelay` e do `amix`, exato (um estágio por potência de dois). O item mantém a duração e a cauda é cortada no fim, como no Audacity; `extend_tail` estica o item pela cauda (até 30 s), e por isso só vale em voz gravada e em música | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Effect > Delay (Atraso) | `{"type": "delay", "delay_type": "regular", "delay_seconds": 0.5, "echoes": 3, "decay_db": -6}`: um número fixo de repetições (`echoes`, de 1 a 100), cada uma `decay_db` mais baixa que a anterior. `delay_type` é `regular` (intervalos iguais), `bouncing` (bola quicando: cada intervalo dura 70% do anterior) ou `reverse_bouncing` (o inverso). `dry_db` dá o ganho do original e `pitch_semitones` com `pitch_every` muda o tom a cada tantos ecos pelo `rubberband` (um eco com tom diferente custa uma passada do `rubberband`: uns 15 s num item de 1 minuto com 3 ecos). `extend_tail` como no Eco | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Effect > Reverb (Reverb) | `{"type": "reverb", "room_size": 30, "reverberance": 50, "damping": 50, "wet_db": -1, "dry_db": -1}`: tamanho da sala, pré-atraso (`pre_delay_ms`), reverberância, amortecimento, tom grave e agudo (`tone_low`, `tone_high`), ganho molhado e seco, largura estéreo e `wet_only`, com as faixas do Audacity. É um reverb do estilo Freeverb (domínio público): a resposta ao impulso é calculada por conta própria (oito pentes com amortecimento e quatro passa-tudo, no domínio da frequência), guardada em `cache/reverb-ir` por conjunto de parâmetros e aplicada pelo `afir` do ffmpeg, que é uma convolução exata e rápida (0,25 s para a catedral num item de 1 minuto). Nenhuma resposta de terceiros. 0 dB de ganho molhado dá ao som molhado a mesma potência do seco. Vale também em `audio.master` | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Predefinições do Reverb (Vocal I e II, Banheiro, Sala pequena clara e escura, Sala média, Sala grande, Salão de igreja, Catedral) | Predefinições `reverb_vocal_1`, `reverb_vocal_2`, `reverb_bathroom`, `reverb_small_room_bright`, `reverb_small_room_dark`, `reverb_medium_room`, `reverb_large_room`, `reverb_church_hall` e `reverb_cathedral` (`audio_effect` com `action: "preset"`). O RT60 de um clique seco depois do `afir`: 0,70, 0,80, 0,84, 0,40, 0,50, 0,73, 0,77, 1,56 e 4,99 s, cada um dentro da faixa esperada que está em `domain/audio_effects/creative_presets.py` e que um teste confere | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Effect > Distortion (Distorção) | `{"type": "distortion", "kind": "soft_clip", "drive_db": 6, "threshold_db": -6}`: `kind` é `hard_clip`, `soft_clip`, `soft_overdrive`, `medium_overdrive`, `hard_overdrive`, `cubic`, `even_harmonics`, `expand_compress`, `leveller`, `rectifier`, `hard_limiter` ou `bit_crusher` (`bits` e `downsample`). Ganho de entrada, limiar, `amount`, `repeats`, filtro de corrente contínua (passa-alta de 10 Hz), chiado (`hiss_db`) e nível de saída. As curvas são funções puras por elemento em numpy, em blocos. Não vale em `audio.master` | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Effect > Phaser | `{"type": "phaser", "stages": 2, "dry_wet": 128, "lfo_hz": 0.4, "depth": 100, "feedback_percent": 0, "output_db": -6}`: estágios pares de 2 a 24, seco/molhado de 0 a 255, LFO de 0,001 a 4 Hz com fase inicial, profundidade, realimentação de -100 a 100% e ganho de saída. **Aproximação declarada:** o `aphaser` do ffmpeg tem uma linha de atraso só, LFO de no máximo 2 Hz e nenhum estágio nem fase inicial, então o Phaser é uma cadeia de passa-tudo calculada por quadro no domínio da frequência (`media/modulation.py`); o entalhe varreu de 284 a 1594 Hz a 0,506 Hz medidos para 0,5 Hz pedidos. Não vale em `audio.master` | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Effect > Tremolo | `{"type": "tremolo", "waveform": "sine", "frequency_hz": 5, "depth": 50}`: `waveform` `sine`, `triangle`, `sawtooth`, `inverse_sawtooth` ou `square`, `frequency_hz`, `phase_degrees` e `depth`: o volume oscila de `1 - depth` a 1. Com 5 Hz e 50%, a envoltória mediu 5,01 Hz e fundo/topo de 0,509 (pedido: 0,5). É o `volume` com o LFO por expressão, avaliada a cada 64 amostras (1,3 ms); o `tremolo` do ffmpeg só faz a senoidal. Vale em qualquer item e no master | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Effect > Wahwah | `{"type": "wahwah", "lfo_hz": 1.5, "depth": 70, "resonance": 2.5, "offset": 30}`: um passa-banda ressonante (o Q é a `resonance`) cujo centro varre, em escala log, de 300 Hz a 2,5 kHz (`offset` é o ponto mais grave e `depth` o quanto anda). Calculado por quadro no domínio da frequência, no lugar de um `asendcmd` por quadro; mediu 1,013 Hz de LFO para 1,0 pedido, com o centro de 249 a 2654 Hz. Um item de 1 minuto leva uns 1,0 s. Não vale em `audio.master` | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Effect > Vocoder (segunda entrada) | `{"type": "vocoder", "carrier": {"generator": "tone", "params": {"waveform": "sawtooth", "frequency_hz": 110}}, "bands": 40, "noise_level": 25}`: a voz do item desenha o espectro da portadora, que é um gerador de som do DMK-58 (`carrier`, uma dente de serra de 110 Hz por padrão), gerado na duração do item. Bandas (1 a 50), `distance`, `original_level`, `noise_level` (ruído branco para as consoantes), `radar_level` e `radar_hz` (as agulhas de radar). O Whisper ainda reconhece a frase de teste depois do vocoder (palavra por palavra, sobre uma fala do Kokoro). **A portadora pode vir de outra trilha do projeto** (`carrier_track`, abaixo). Vale até 10 minutos por item com a portadora gerada e não vale em `audio.master` | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Effect > Vocoder, a portadora de outra trilha (a voz canta na harmonia da música) | `{"type": "vocoder", "carrier_track": "MUS", "noise_level": 0}`: o `carrier_track` é o id da trilha da linha do tempo de onde a portadora vem (`A1`, `A2`..., `MUS`, `NAR`, `VO` ou `SFX`, os mesmos do Auto Duck), no lugar do `carrier` gerado. Uma passada prévia renderiza a trilha inteira, no tempo do projeto, para um WAV em `cache/audio-fx/carriers`, e cada item lê dele só o trecho que toca junto com ele (o clipe, a faixa externa, a música, a narração, a voz gravada e o som gerado sabem onde caem). **O que a portadora ouve:** a trilha **antes dos abaixamentos** do Auto Duck (senão a voz abaixaria a música que é a portadora dela); `SFX` com o volume da spec, sem nivelar contra a voz; `A1` só a câmera dos clipes, sem as faixas externas e sem os PiPs. Num clipe com `speed`, a portadora é esticada de volta ao tempo do clipe (`rubberband`, mantém o tom), para a nota continuar a mesma depois que o clipe acelerar. **Cai na portadora gerada, com um aviso** (e nunca falha): trilha que não existe no projeto, que ainda não toca (a narração da prévia ainda não falada) ou item solto, fora da linha do tempo; e a trilha **muda ou fora do solo** (de qualquer tipo, mesmo com outra faixa mudando antes dela), que por padrão não serve de portadora e dá a gerada, com aviso; a que soa segue a renumeração das faixas externas (a A3 vira a A2 quando a A2 é silenciada e continua lendo a mesma fonte). **Ouvir a trilha mesmo muda** (`carrier_ignores_mute: true`, a caixa do cartão, que só aparece com uma trilha escolhida; `--param carrier_ignores_mute=true` na CLI): o mudo e o solo só tiram a trilha da mistura, e o Vocoder continua a ouvindo. A mistura não muda (a trilha segue fora dela), a passada prévia lê a trilha como se não estivesse muda, a prévia soa como o render e trocar o arquivo da trilha muda invalida o item, o mezanino e o cache da prévia. Desligada (o padrão), nada muda: o campo nem entra no dump, e o hash do projeto é o de antes. Se a trilha está em silêncio no trecho do item (abaixo de -70 dBFS), o Vocoder deixa o item mudo, e o aviso diz isso. **Pares recusados na spec:** uma trilha com ela mesma e um ciclo (`MUS` ouvindo `NAR` e `NAR` ouvindo `MUS`, ou `A1` ouvindo `A2` e `A2` ouvindo `A1`); o `A1` pode ouvir uma faixa externa, porque o Vocoder do clipe age no som da câmera antes da mistura (a recusa do Auto Duck não vale aqui); uma cadeia sem ciclo vale (a voz ouve a música, e a música tem o próprio Vocoder). **PiP:** a sobreposição não é trilha e recusa o campo. **Música em `loop`:** o arquivo processado é um só, então a portadora vale na primeira passada e o render avisa. Um efeito antes do Vocoder que muda a duração desalinha o item: ponha o Vocoder antes dele. O **antes e depois** (`effect-compare`) e o painel de onda tocam o item solto e usam a portadora gerada; a resposta traz um `warning` que diz isso. Medido: o começo da energia no arquivo fica a menos de 10 ms do começo da rajada da portadora, com a voz gravada em `start` 3 s, num clipe que não é o primeiro, num clipe a 1,5x e com a faixa externa em dois clipes | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Predefinições de uso: voz de telefone, voz de rádio antigo, narração em sala e música etérea | Predefinições `phone_voice` (a curva de 300 Hz a 3,4 kHz do telefone e um corte suave), `old_radio_voice` (a curva do rádio AM, corte suave e chiado de -52 dB), `room_narration` (reverb de sala pequena, -14 dB de molhado) e `ethereal_music` (Paulstretch de 8x e reverb grande: só vale na música e na voz gravada, e não no master). Cada efeito continua editável depois de posto | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| A cauda do eco e do reverb (`extend_tail`) | Por padrão o item mantém a duração e a cauda é cortada no fim; `extend_tail: true` estica o item para a cauda caber (a duração nova aparece na linha do tempo e no `validate`). Só vale em voz gravada e em música; nos outros itens a spec recusa e diz como desligar | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| O pico e o custo dos efeitos criativos | Pico de cada efeito com os parâmetros padrão e de cada predefinição, sobre uma fala sintetizada do DMaker normalizada a -1 dBFS, no arquivo de ponto flutuante: atraso -0,35, eco -0,12, reverb -0,87, distorção -5,86, phaser -8,72, tremolo -1,80, wahwah -12,39 e vocoder -2,86 dBFS; voz de telefone -5,73, rádio antigo -5,58, narração em sala -1,97, música etérea -8,98 e as nove de reverb entre -1,06 e -2,69 dBFS. Nenhum ganho padrão precisou de ajuste. O eco e o reverb somam sons, então numa fala mais constante o pico do arquivo intermediário pode passar um pouco disso (medi até +1,6 dBFS no atraso sobre um sinal sintético diferente); nada corta ali, e a normalização final da mistura traz o pico para baixo. Custo num item de 1 minuto: reverb 0,2 s, atraso e eco 0,1 s, tremolo 0,4 s, distorção 0,7 s, wahwah 1,0 s, phaser 1,2 s, vocoder 1,7 s e atraso com tom por eco 15 s | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| Generate > Tone (Tom) | `generated_add` com `"generator": "tone"` (`dmaker audio generated add`; solto em arquivo, `dmaker audio generate tone`). `waveform` `sine`, `square`, `sawtooth` ou `square_bandlimited` (a "Square, no alias" do Audacity, sem aliasing), `frequency_hz` (440, de 1 a 20000) e `amplitude_db` (o pico em dBFS; o 0,8 linear do Audacity é -1,9 dB, e o padrão aqui é -2). Um tom de 1 kHz a -6 dBFS mede pico de -6,000 dBFS e 1000,00 Hz na FFT | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Generate > Chirp | `"generator": "chirp"`: `waveform`, `start_hz` (440) e `end_hz` (1320), `start_db` e `end_db` (a reta em dB entre as duas) e `interpolation` `linear` ou `logarithmic`. A varredura dura o item inteiro; no log, o meio de 200 a 3200 Hz fica em 800 Hz (a média geométrica) | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Generate > Noise (Ruído) | `"generator": "noise"`: `noise_type` `white`, `pink` ou `brown`, `amplitude_db` e `seed` (a mesma semente dá o mesmo ruído a cada render). O rosa mede -2,99 dB por oitava (de 100 Hz a 10 kHz) e o branco, 0,01; o marrom do ffmpeg chega aos -5,8 dB por oitava acima de uns 400 Hz e achata abaixo disso | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Generate > DTMF Tones (Tons DTMF) | `"generator": "dtmf"`: `sequence` com 0-9, `*`, `#` e A-D, `amplitude_db` e `tone_percent` (55, a proporção de tom contra silêncio de cada tecla). A duração do item se divide por igual entre as teclas; um decodificador Goertzel lê "123" e as 16 teclas dígito a dígito | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Generate > Silence (Silêncio) | `"generator": "silence"`: um trecho mudo com a duração do item, que abre espaço numa trilha de efeitos sonoros | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Generate > Pluck (Corda dedilhada) | `"generator": "pluck"`: `midi_note` (60, de 0 a 127; a nota 69 mede 440,00 Hz), `fade` `gradual` (a nota morre até o fim do item) ou `abrupt` (corta seco) e `amplitude_db` | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Generate > Risset Drum (Tambor de Risset) | `"generator": "risset_drum"`: `frequency_hz` (100), `decay_s` (2, o tempo para perder 60 dB), `noise_center_hz` (500), `noise_width_hz` (1), `noise_percent` (80, quanto da mistura é a faixa de ruído) e `amplitude_db` | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Generate > Rhythm Track (Faixa de Ritmo) | `"generator": "rhythm_track"`: `tempo_bpm` (120, de 30 a 300), `beats_per_measure` (4), `beats` (16, o número de batidas), `beat_sound` `metronome`, `ping`, `cowbell`, `noise_click` ou `drip` e `accent_first` (o primeiro tempo do compasso soa 6 dB mais forte e uma quinta mais agudo). A 120 BPM a batida cai a cada 0,500 s, e a conta parte do começo, então não deriva em andamentos que não dividem a taxa | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Tools > Sample Data Import (Importar Amostras) | `"generator": "sample_data"`: `src` (um texto com um valor por linha, relativo à pasta do projeto, aceitando comentários com `#` e vírgula decimal), `sample_rate` (44100) e `normalize`. Valor fora de -1 a 1 é recusado dizendo o maior, a menos que `normalize` esteja ligado | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Gerar um som solto, fora de um projeto | `audio_generate` (`dmaker audio generate <tipo> --param nome=valor --duration s --out arquivo.wav`): grava um WAV estéreo de ponto flutuante de 32 bits e devolve o pico medido; só troca um arquivo que existe com `overwrite`. `audio_generators` (`dmaker audio generators`) lista os geradores com as faixas | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Um som gerado na linha do tempo | `audio.generated` na spec, com `start`, `duration`, `volume`, `pan` e `effects`: a trilha **SFX** do editor (arrastar muda o início, a borda muda a duração), com mudo, solo, ganho e Auto Duck da trilha. Soma depois do ducking e antes da normalização, sem abaixar a música, e o nível é o do próprio gerador (não se nivela contra a voz). A cadeia de efeitos vale nele (`audio.generated.N`) | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Bipe de censura (Silence + Tone sobre a palavra) | `censor_beep` do `edit_project` (`dmaker audio censor`; no editor, **Bipar a seleção** do painel Áudio): silencia o item no intervalo e põe um Tom de 1 kHz no mesmo lugar, num passo só do desfazer. O intervalo vem de `word` (a palavra, achada na transcrição do item pelo Whisper local; `occurrence` escolhe entre repetidas), de `region` ou de `start` e `end`; `margin` alarga o bipe dos dois lados | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| Transport > Record (Gravar) | **Gravar** no painel Áudio, ou **Gravar narração** na barra da linha do tempo: abre a janela de gravação. O som é captado cru (float32, sem compressão), com o cancelamento de eco, a supressão de ruído e o ganho automático do navegador **desligados**, e mandado ao servidor em pedaços de um segundo; ao parar, o servidor junta os pedaços num WAV em `projects/<nome>/recordings/<id>/gravacao.wav` e o item de voz gravada entra na linha do tempo (`audio_record_add`, um passo do desfazer). Escolhe-se o dispositivo, mono ou estéreo e a taxa (44,1 ou 48 kHz) | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Transport > Start Monitoring / Recording Meter | **Monitorar** mostra o nível por canal (pico, valor eficaz, pico segurado) e acende a luz de clipping sem gravar nada; a escuta pelo fone é opcional e avisa da microfonia | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Preferences > Recording > Latency compensation | A prévia toca enquanto se grava e a gravação cai no lugar certo: o item entra em `início no relógio da prévia - latência`, com a latência da Web Audio (entrada + base + saída) mais a correção da calibração do dispositivo. Um clique gravado sobre um clique da prévia cai no mesmo instante, a menos de 10 ms | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Tools > Latency Test (teste de latência) | **Calibrar a latência** na janela de gravação toca um clique, grava e acha o atraso por correlação; a correção fica guardada no navegador, por dispositivo | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Transport > Punch and Roll Record | Selecione um trecho da voz gravada no painel Áudio e use **Gravar**: a prévia toca a pré-rolagem (3 s por padrão), grava e para sozinha no fim do trecho. A operação `audio_punch` divide a voz em até três itens, o do meio passa a tocar a gravação nova e as emendas levam um fade de 10 ms nos dois lados | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Os takes de um trecho regravado | O trecho antigo não se perde: fica em `takes` do item (`VoiceoverClip.takes`), e a lista **Takes deste trecho** do painel Áudio troca o que toca (`voiceover_take_set`, `dmaker audio take`), num passo do desfazer. Regravar o mesmo trecho de novo acumula os takes | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Transport > Timed Record (Timer Record) | **Gravar numa hora marcada**: início, duração ou fim (início + duração, início + fim, só a duração ou só o fim). A gravação roda na aba, que precisa ficar aberta e o computador acordado até o fim | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Transport > Sound Activated Recording | **Gravar só quando há som**: limiar em dB (-40) e tempo de espera (1,5 s). Pausa nos silêncios maiores que a espera, volta quando o som passa do limiar e guarda 300 ms de antes da fala; o arquivo final não tem os silêncios entre as falas | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Automatic Crash Recovery (recuperar a gravação da aba que fechou) | O que chegou ao servidor está salvo. Ao abrir o projeto o painel Áudio avisa **Uma gravação ficou aberta** e oferece **Recuperar** (finaliza com o que chegou e põe como voz nova) ou **Descartar**; pela IA e pela CLI, `audio_recordings` e `dmaker audio recordings recover` | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Gravar a referência de uma voz para clonar | Aba **Gravar para clonar uma voz** da janela de gravação: 15 s lendo a folha de gravação na tela, e o WAV vai direto para a clonagem (`/api/voices/clone`), sem arquivo no meio, com o texto da folha como transcrição | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| Project Tempo and Time Signature (andamento e compasso do projeto) | `audio.tempo`: `{"bpm": 120, "time_signature": "4/4", "offset": 0}` (`tempo_set` do `edit_project`, `dmaker audio tempo set`, e a seção **Andamento do projeto** do bloco Áudio). `offset` é o segundo em que cai o tempo 1. Sem o campo, o projeto não tem grade e tudo segue como era | "Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado" |
| Ruler > Beats and Measures (régua em compassos) | O botão **Régua: segundos / Régua: compassos** da barra da linha do tempo troca a régua da linha do tempo e a do painel Áudio. Em compassos ela escreve `9` no início do compasso 9 e `9.3` no terceiro tempo (o tempo só aparece quando cabe). A escolha fica no navegador e, sem andamento, o botão fica desligado | "Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado" |
| Snap > Bar / Beat (encaixe nos tempos) | Com o **Snap** ligado e o andamento definido, arrastar a borda de um item, um corte, um marcador, a alça de fade ou o cursor da régua faz o valor cair exatamente no tempo mais perto (a 8 px dele; com o zoom afastado só nos compassos, e mais afastado ainda nada atrai). Os tempos são alvos do mesmo encaixe das bordas dos itens. No painel Áudio vale para a seleção e o cursor | "Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado" |
| Editar num compasso ou tempo exato | `beat:<n>` e `bar:<n>` (contados a partir de 1) valem onde `marker:<texto>` vale (`at` do `split`, `start`/`end` das edições de áudio, `generated_add`, `overlay_span`, a exportação de uma seleção): com 120 BPM em 4/4, `bar:9` é 16 s. Sem `audio.tempo` a referência é recusada dizendo como definir o andamento | "Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado" |
| Detectar o BPM de um loop (Beat Finder, BPM) | **Detectar BPM** no bloco da música, `audio_tempo` com `action: "detect"` e `dmaker audio tempo detect` medem o andamento e o primeiro tempo do arquivo (autocorrelação dos ataques) e preenchem `audio.music.bpm` e `beat_offset`, editáveis. Numa Faixa de Ritmo gerada a 90, 120 e 128 BPM o valor sai com menos de 1 BPM de erro; com `--apply` a gravação entra no histórico | "Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado" |
| Clip Stretch (esticar o loop para o andamento do projeto) | `audio.music.stretch_to_tempo: true` com o `bpm` da música: o DMaker põe na frente da cadeia da música um Mudar Andamento derivado (de `music.bpm` para `tempo.bpm`, sem mudar o tom) que não vira efeito seu e acompanha o andamento do projeto. O primeiro tempo da música entra num tempo da grade (a entrada atrasa até lá) e o loop repete em tempos inteiros, com um fade de 3 ms na emenda quando o arquivo esticado não fecha um número inteiro de tempos. Um loop de 100 BPM num projeto de 120 BPM dura 100/120 do que durava e as batidas caem na grade a menos de 15 ms | "Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado" |
| Cortar o vídeo na batida pela grade | `cut_on_beat` com `source: "grid"` (`dmaker audio analyze cut-on-beat --source grid`) puxa cada corte entre clipes para o tempo mais perto do andamento do projeto (ou o início de compasso, com `params: {"level": "bar"}`), em vez das batidas medidas na música | "Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado" |
| Effect > Add / Remove Plug-ins (Plugin Manager), varredura | `dmaker audio plugins scan` varre as pastas padrão do sistema (só leitura) e a pasta `plugins/` do DMaker e pergunta ao ffmpeg o que cada plugin LV2 e LADSPA expõe; `list`, `show`, `enable` e `disable` são o Gerenciador de Plugins (o desligado fica em `plugins.json`). Pelo MCP, `audio_plugins`; na interface, o grupo **Plugins** do menu **+ Efeito** | "Usar plugins de efeito de terceiros (LV2 e LADSPA)" |
| Efeito de plugin LV2 ou LADSPA (menu Efeitos) | `{"type": "plugin", "format": "lv2", "plugin": "<URI>", "params": {"<controle>": valor}}`; no LADSPA `"plugin": "arquivo#rótulo"` e os controles são `c0`, `c1`... Os controles, as faixas e os padrões vêm do próprio plugin. Um plugin mono roda uma vez por canal; `start`, `end` e `enabled` valem como nos outros efeitos; não vale em `audio.master`. O LADSPA roda no ffmpeg principal (o build completo do `dmaker setup`) e o LV2 num segundo ffmpeg (`dmaker setup --plugins`). Igual ao ffmpeg direto: diferença máxima de amostra 0 nos dois formatos; um item de 10 minutos estéreo levou 0,9 s (LV2) e 0,6 s (LADSPA) | "Usar plugins de efeito de terceiros (LV2 e LADSPA)" |
| Plugin que não está instalado na máquina | O `validate_project` avisa com o nome do plugin e o render pula só aquele efeito e segue, com o mesmo aviso: o som sai idêntico ao do projeto sem o efeito. Desabilitado ou que o ffmpeg não hospeda (um LV2 que exige `options` e `worker`, como o Dragonfly Reverb) tem o mesmo tratamento, com o motivo na lista |
| Valor de controle de plugin fora da faixa, ou controle que o plugin não tem | O `validate_project` avisa e o render faz o mesmo aviso: o valor fora da faixa vira o limite mais próximo e o controle desconhecido é ignorado (o render nunca falha por causa disso) | "Usar plugins de efeito de terceiros (LV2 e LADSPA)" | "Usar plugins de efeito de terceiros (LV2 e LADSPA)" |
| Plugins VST e VST3 | O DMaker não hospeda VST3: o ffmpeg não carrega o formato e hospedá-lo pediria uma dependência nova pesada (decisão do Douglas de 03/11). Use a versão LV2 ou LADSPA do mesmo plugin, ou trate o arquivo no programa que hospeda VST3 e traga o resultado como voz gravada ou faixa externa | "Usar plugins de efeito de terceiros (LV2 e LADSPA)" |
| Nyquist (Nyquist Prompt e os plug-ins `.ny`) | O DMaker não traz o interpretador Nyquist: os efeitos Nyquist embutidos do Audacity que importavam já são os efeitos nativos desta tabela (Reverb, Atraso, Eco, Wahwah, Vocoder, Tremolo, Truncar Silêncio, Redução de ruído, Normalização de loudness, Fades, EQ, Mudar Tom e Andamento). Um script `.ny` de terceiros roda no Audacity ou num interpretador Nyquist à parte, e o arquivo tratado entra pela importação (voz gravada ou faixa externa) | "Usar plugins de efeito de terceiros (LV2 e LADSPA)" |

### Aplicar efeitos de áudio em um item ou no master
<!-- tarefa: efeitos-de-audio -->
Põe uma cadeia de efeitos (Amplificar, Normalizar, Inverter, Reverter e Repetir) no som de qualquer item ou da mistura inteira, sem mexer no arquivo original.

#### Quando usar

O áudio de um clipe, uma narração, uma voz gravada, a música ou o vídeo todo precisa de um tratamento: subir ou descer o volume, deixar o pico num valor, tocar um trecho ao contrário, repetir uma vinheta.

**Pedidos que levam a esta tarefa:**
- "Sobe o volume da entrevista em 6 dB, sem deixar clipar"
- "Normaliza a narração a -1 dB"
- "Toca os 2 primeiros segundos da música de trás para a frente"
- "Repete a vinheta duas vezes"
- "Normaliza a mistura final a -3 dB"

#### Antes de começar

- O projeto (`name`) e o item: `timeline.N` (clipe), `overlays.N` (PiP), `audio.voiceover.N`, `audio.narration.N`, `audio.tracks.N`, `audio.music` ou `audio.master` (a mistura).
- A **ordem conta**: normalizar depois de amplificar mede o som já amplificado.
- O **Repetir** e os efeitos de tempo que mudam a duração (Mudar Velocidade e Tom, Mudar Andamento, Esticar Gradualmente e Paulstretch) só valem em voz gravada e em música, onde o item pode crescer; nos outros a spec os recusa. O Mudar Tom não muda a duração e vale em qualquer item.
- A normalização final de loudness continua valendo por cima do master.

#### Pela IA

Diga: "Sobe 6 dB a voz gravada da entrevista, sem clipar, e normaliza a mistura final a -3 dB." A IA consulta o catálogo (`audio_effects`), acrescenta os efeitos com `edit_project` (operação `audio_effect`: `add`, `remove`, `move`, `enable`, `disable` ou `set`) e confere com `validate_project`.

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_effects", "arguments": {}, "para": "ver os efeitos, os parâmetros e as faixas"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "amplify", "gain_db": 6, "prevent_clipping": true}}}, "para": "amplificar a voz gravada em 6 dB sem deixar clipar"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.master", "effect": {"type": "normalize", "peak_db": -3}}}, "para": "normalizar a mistura inteira a -3 dBFS"},
  {"tool": "validate_project", "arguments": {"name_or_path": "entrevista"}, "para": "conferir a duração e os avisos"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**, bloco **Efeitos de áudio**. Selecione o item na linha do tempo (clipe, faixa A2, narração **NAR**, voz gravada **VO**, música **MUS** ou PiP) e o bloco edita a cadeia dele; sem seleção, edita o **Master (mistura inteira)**. **+ Efeito** abre o catálogo; cada cartão tem o interruptor de ligar e desligar, os parâmetros, o **Intervalo** (início e fim em segundos) e o botão de remover. Arraste pela alça, ou use subir e descer, para mudar a ordem. Cada ação é um passo do **Desfazer**. A trilha **VO** mostra as vozes gravadas, com a duração nova do Repetir. A interface clássica não tem este bloco.

#### Pela CLI

```powershell
dmaker audio effects
dmaker audio effect add projects/entrevista/spec.json audio.voiceover.0 amplify --param gain_db=6 --param prevent_clipping=true
dmaker audio effect add projects/entrevista/spec.json audio.master normalize --param peak_db=-3
dmaker audio effect add projects/entrevista/spec.json audio.music reverse --start 0 --end 2
dmaker audio effect disable projects/entrevista/spec.json audio.voiceover.0 0
```

`dmaker audio effects` lista o catálogo (`--json` para o formato das ferramentas). Além de `add` e `disable`, existem `enable`, `remove`, `move` e `set` (muda parâmetros); `add` aceita `--position`, `--start`, `--end` e `--disabled`.

#### Como conferir

Rode `dmaker validate` e olhe a duração: o Repetir numa voz gravada mostra o áudio com o tempo novo, e a trilha **VO** da linha do tempo (`timeline_view`) tem o item com o dobro do tamanho. Renderize com `dmaker render --preview` e `dmaker qa`, ou ouça a prévia da linha do tempo: ela usa a mesma cadeia do render. Para medir, amplificar 6 dB sobe o pico em 6,0 dB, e normalizar a -1 dBFS deixa o pico do item em -1,0 dBFS (com a tolerância de 0,1 dB).

#### Se der errado

- **"O efeito Repetir muda a duração do item e não vale aqui"**: o Repetir só vale em voz gravada (`audio.voiceover`) e em música (`audio.music`). O mesmo vale para os efeitos de tempo (veja "Mudar o tom, a velocidade e o andamento, e esticar o som"); no clipe, a velocidade do som e da imagem é o `speed` do próprio clipe.
- **Não ouvi diferença**: confira se o efeito está ligado (`enabled`), se o intervalo (`start`/`end`) cobre o trecho e se o item não está mudo.
- **O Normalizar não fez nada**: o trecho é silêncio, ou o intervalo está fora do item.
- **A primeira prévia ou o primeiro render demora**: o item é tratado uma vez e guardado em `cache/audio-fx` (uns 23 MB por minuto de estéreo); `dmaker clean` o apaga.

### Tirar o chiado de uma gravação (Redução de ruído)
<!-- tarefa: reduzir-ruido -->
Tira o chiado de fundo de um item a partir de um perfil de ruído, como o Audacity, sem mexer no arquivo original.

#### Quando usar

A gravação de celular tem chiado, a ventoinha do notebook aparece nas pausas, ou o áudio de WhatsApp está sujo.

**Pedidos que levam a esta tarefa:**
- "Tira o chiado dessa gravação"
- "Limpa o ruído de fundo da entrevista"
- "Reduz o ruído usando o começo da gravação, que só tem chiado"

#### Antes de começar

- O projeto (`name`) e o item (`target`): `timeline.N` (o som do clipe), `overlays.N`, `audio.voiceover.N`, `audio.tracks.N` ou `audio.music`. Não vale na narração sintetizada nem no `audio.master_effects`.
- É em dois passos, como no Audacity. Primeiro o **perfil**: um trecho que só tem chiado (0,1 s ou mais, sem fala), em segundos da linha do tempo ou `marker:<texto>`. Depois o efeito `noise_reduction`: `reduction_db` (12), `sensitivity` (6), `smoothing_bands` (3) e `profile`, o nome do perfil.
- `profile: "auto"` usa o trecho mais quieto do item, e só se ele for uma pausa de verdade (10 dB abaixo da média). Numa fala sem pausas, ou num tom contínuo, o automático não tira nada.
- O perfil fica em `audio.noise_profiles` (`{nome: {target, start, end}}`, tempos do item) e entra no desfazer. O espectro é medido na hora do render e nunca vai para a spec.
- A narração sintetizada e a voz trocada têm marca d'água inaudível: a redução pode apagá-la do trecho. É uma decisão registrada; a etiqueta de procedência continua.

#### Pela IA

Diga: "Tira o chiado da entrevista, usando os primeiros 1,4 segundos, que só têm ruído." A IA guarda o perfil com `noise_profile`, acrescenta o efeito com `edit_project` (operação `audio_effect`) e confere com `qa_report`.

#### Chamadas das ferramentas

```json
[
  {"tool": "noise_profile", "arguments": {"name": "entrevista", "profile": "sala", "target": "audio.voiceover.0", "start": 0.2, "end": 1.4}, "para": "guardar o trecho só de chiado e ver o nível por banda"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "noise_reduction", "profile": "sala", "reduction_db": 12}}}, "para": "tirar 12 dB do chiado"},
  {"tool": "qa_report", "arguments": {"name_or_path": "entrevista"}, "para": "conferir a saída"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**, bloco **Efeitos de áudio**: selecione o item, **+ Efeito**, **Redução de ruído**. O campo **Perfil de ruído** escolhe o automático ou um perfil salvo. No cartão:

- **Pegar perfil de ruído**: nome, início e fim do trecho (o botão **Cursor** copia a posição do cursor; sem início e fim, vale o trecho mais quieto). O perfil e a ligação do efeito a ele valem um passo do **Desfazer**, e o nível por banda aparece.
- **Comparar antes e depois**: **Preparar comparação** gera um trecho do item a partir do cursor, sem o efeito e com ele, para ouvir um depois do outro. Nada é gravado.

#### Pela CLI

```powershell
dmaker audio noise-profile add projects/entrevista/spec.json sala audio.voiceover.0 --start 0.2 --end 1.4
dmaker audio effect add projects/entrevista/spec.json audio.voiceover.0 noise_reduction --param profile=sala --param reduction_db=12
dmaker audio noise-profile list projects/entrevista/spec.json
```

`noise-profile add` sem `--start` e `--end` pega o trecho mais quieto; `noise-profile remove` apaga um perfil que nenhum efeito usa. Tudo entra no histórico (`dmaker undo`).

#### Como conferir

Ouça o **Comparar antes e depois** ou renderize e rode `dmaker qa`. Medido em sinal de teste: o chiado a -45 dBFS cai 11,99 dB com 12 dB de redução, a fala muda menos de 0,2 dB e a transcrição fica igual.

#### Se der errado

- **"o trecho de ruído tem 0.020 s"**: o perfil precisa de 0,1 s ou mais só de chiado. Com fala dentro, a voz fica abafada.
- **A voz ficou metálica**: baixe `reduction_db` (12 a 18 dB é o limite) ou suba `smoothing_bands`.
- **Ficou chiado**: suba `sensitivity`, ou use um perfil de um trecho mais longo e mais limpo.
- **O automático não tirou nada**: a gravação não tem pausa só de ruído; dê o trecho.
- **"o perfil de ruído 'x' não existe"**: `dmaker audio noise-profile list` mostra os que existem.

### Consertar cliques, voz estourada e pausas longas
<!-- tarefa: consertar-o-som -->
Tira estalos, reconstrói a voz que estourou, refaz um estalo curtíssimo e encurta as pausas, sem mexer no arquivo original.

#### Quando usar

O áudio tem estalos, a voz estourou no casamento, sobrou um clique que nada pegou, ou a fala tem pausas longas demais.

**Pedidos que levam a esta tarefa:**
- "Tira os estalos desse áudio"
- "Corrige a voz que estourou"
- "Encurta as pausas de 2 segundos para meio segundo"

#### Antes de começar

- O item (`target`) é o mesmo da tarefa anterior. Cada um é um efeito da cadeia, exceto o Truncar silêncio.
- **Remover cliques** (`click_removal`): `threshold` 200 e `max_spike_width` 20. Abaixo de 200 o detector já está no máximo.
- **Corrigir clipping** (`clip_fix`): `threshold_percent` é o nível em que a onda foi achatada (pico cortado em 70% pede 70) e `reduce_db` baixa o volume depois.
- **Reparar** (`repair`): `start` e `end` do estalo, em segundos do item, no máximo 128 amostras (2,7 ms). Um trecho maior é recusado.
- **Truncar silêncio** (`audio_truncate_silence`) não é um efeito, porque encurta o item: `threshold_db` -20 (de pico), `min_duration` 0,5, `mode` `truncate` (a pausa vira `truncate_to`, 0,5 s) ou `compress` (a duração mínima mais `compress_percent`, 50, do excesso). No **clipe** corta a imagem e o som juntos: a boca continua sincronizada e os marcadores acompanham. Na **voz gravada** é um corte por pausa. Não vale na narração, na música, na faixa externa, no PiP nem no master.

#### Pela IA

Diga: "Tira os estalos da entrevista e encurta as pausas para meio segundo." A IA usa `edit_project`, com `audio_effect` para os efeitos e `audio_truncate_silence` para as pausas.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "click_removal"}}}, "para": "tirar os estalos"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "clip_fix", "threshold_percent": 70}}}, "para": "reconstruir a voz cortada em 70%"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "repair", "start": 12.3405, "end": 12.3425}}}, "para": "refazer um estalo de 96 amostras"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_truncate_silence", "target": "audio.voiceover.0", "threshold_db": -35, "min_duration": 0.5, "truncate_to": 0.5}}, "para": "encurtar as pausas para meio segundo"}
]
```

#### Pela interface

No painel **Filtros**, **+ Efeito** oferece **Remover cliques** e **Corrigir clipping**. O Reparar e o Truncar silêncio não têm tela ainda (o painel de onda com seleção é de outro chamado).

#### Pela CLI

```powershell
dmaker audio effect add projects/entrevista/spec.json audio.voiceover.0 click_removal
dmaker audio effect add projects/entrevista/spec.json audio.voiceover.0 clip_fix --param threshold_percent=70
dmaker audio effect add projects/entrevista/spec.json audio.voiceover.0 repair --start 12.3405 --end 12.3425
dmaker audio truncate-silence projects/entrevista/spec.json timeline.0 --threshold-db -35 --min-duration 0.5 --truncate-to 0.5
```

`truncate-silence` aceita `--mode compress --compress-percent 50` e `--start`/`--end`. Tudo entra no histórico (`dmaker undo`).

#### Como conferir

Renderize e rode `dmaker qa`. Medido em sinal de teste: cliques de 1 a 5 amostras somem e a fala muda -0,05 dB; a voz cortada em 70% fica uns 8 dB mais perto da original; pausas de 2 s viram 0,5 s, com um quadro e o som no mesmo instante antes e depois.

#### Se der errado

- **"nenhum silêncio de pelo menos 0.5 s abaixo de -20 dB"**: o chiado passa do limiar, que é de pico. Suba para -35 ou -30 dB, ou tire o chiado antes.
- **Os estalos ficaram**: suba `max_spike_width`; o que sobrar, o Reparar refaz. Se a fala perdeu consoantes, suba `threshold` e baixe a largura.
- **"o Reparar conserta no máximo 128 amostras"**: selecione só o estalo.
- **A voz ainda estoura**: o `threshold_percent` está acima do nível do corte.

### Controlar o volume: compressor, limitador, noise gate e loudness
<!-- tarefa: volume-e-dinamica -->
Aperta a diferença entre o som forte e o fraco, segura os picos num teto, fecha o chiado entre as frases e iguala o volume de duas falas, sem mexer no arquivo original.

#### Quando usar

A narração varia de volume, duas gravações têm volumes muito diferentes, ou o som estoura no vídeo final.

**Pedidos que levam a esta tarefa:**
- "Deixa a voz do podcast mais uniforme e com volume de podcast"
- "Iguala o volume das duas narrações em -16 LUFS"
- "Segura os picos para nada passar de -1 dB"

#### Antes de começar

- O projeto (`name`) e o item (`target`): `timeline.N`, `overlays.N`, `audio.voiceover.N`, `audio.narration.N`, `audio.music`, `audio.tracks.N` ou `audio.master`. O **Noise Gate** trabalha sobre as amostras do item e não vale no `audio.master`.
- Os parâmetros são os do Audacity 3.6. Onde a faixa dele passa da do filtro do ffmpeg, vale a do filtro: razão de 1 a 20:1 (acima disso use o Limitador), joelho de 0 a 18 dB, compensação de 0 a 36 dB.
- O **Limitador** garante o teto em **dBTP** (pico verdadeiro). O **Compressor** e a **Normalização de loudness** não limitam: se o ganho subir, ponha o Limitador por último.
- As predefinições `podcast_voice`, `reels_voice` e `hold_peaks` põem uma cadeia pronta, cada efeito separado e editável.
- Compressor, gate e limitador mudam a voz sintetizada e podem apagar a marca d'água inaudível dela, como a Redução de ruído. É uma decisão registrada; a etiqueta de procedência continua.

#### Pela IA

Diga: "Põe a voz de podcast na narração" ou "Iguala as duas falas em -16 LUFS". A IA usa `edit_project` com `audio_effect` (`add` ou `preset`) e confere com `qa_report`. Para achar o limiar do gate, `audio_effect_action`.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "episodio", "op": {"type": "audio_effect", "action": "preset", "target": "audio.voiceover.0", "preset": "podcast_voice"}}, "para": "gate leve, compressor 3:1, -16 LUFS e limitador a -1 dBTP"},
  {"tool": "audio_effect_action", "arguments": {"name": "episodio", "effect": "noise_gate", "action": "analyze_noise", "target": "audio.voiceover.0"}, "para": "sugerir o limiar do gate pelo trecho mais quieto"},
  {"tool": "edit_project", "arguments": {"name": "episodio", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "compressor", "threshold_db": -20, "ratio": 4}}}, "para": "comprimir 4:1 a partir de -20 dB"},
  {"tool": "qa_report", "arguments": {"name_or_path": "episodio"}, "para": "conferir a saída"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**:

- **Efeitos de áudio**: selecione o item, **+ Efeito**, e escolha **Compressor**, **Limitador**, **Noise Gate** ou **Normalização de loudness**. O grupo **Predefinições e macros** do mesmo menu põe uma cadeia pronta. No Noise Gate, o botão **Analisar ruído** preenche o limiar.
- **Nível do item**: **Medir** mostra o RMS, o pico e o LUFS integrado do item como ele soa, só quando você pede.

#### Pela CLI

```powershell
dmaker audio effect preset projects/episodio/spec.json audio.voiceover.0 podcast_voice
dmaker audio effect action projects/episodio/spec.json noise_gate analyze_noise --target audio.voiceover.0
dmaker audio effect add projects/episodio/spec.json audio.voiceover.0 compressor --param threshold_db=-20 --param ratio=4
```

Tudo entra no histórico (`dmaker undo`).

#### Como conferir

Renderize e rode `dmaker qa`, ou use **Medir** no item. Medido em sinal de teste: o compressor 4:1 a -20 dB baixou a LRA de uma fala de 15,3 para 9,8 LU; o limitador com teto de -1 dBTP não deixou nenhum dos seis sinais de teste passar do teto; o gate fechou o chiado em 12,0 e 24,0 dB (a redução pedida) e os 20 ms iniciais de cada palavra ficaram iguais; duas falas de -11,0 e -29,3 LUFS normalizadas a -16 mediram -16,0.

#### Se der errado

- **O gate corta o fim das palavras**: suba `hold_ms` e `release_ms`, ou baixe o limiar. **Analisar ruído** dá um ponto de partida (o limiar do gate é de pico, uns 11 dB acima do RMS do chiado).
- **O som ficou baixo depois do compressor**: suba `makeup_db`, ou normalize o loudness no fim.
- **O gate não aparece no master**: ele trabalha sobre as amostras do item; ponha-o na voz.

### Abaixar uma trilha enquanto outra fala (Auto Duck)
<!-- tarefa: auto-duck -->
Abaixa o volume de uma trilha (a música, o DJ) enquanto outra (a voz, o celebrante) soa, como o Auto Duck do Audacity, sem mexer no arquivo original.

#### Quando usar

A música cobre a narração, ou a faixa do DJ cobre a fala do celebrante, seja ela dita na câmera, na narração ou na voz gravada.

**Pedidos que levam a esta tarefa:**
- "Abaixa a música 15 dB quando a voz falar"
- "Abaixa a faixa do DJ enquanto o celebrante fala"
- "Abaixa a faixa do DJ quando eu falo na câmera ou entra a narração"

#### Antes de começar

- Cada regra (`audio.ducks`) diz qual trilha abaixa (`background`) e qual a comanda (`key`), pelos ids da linha do tempo: `A1`, `A2...`, `MUS`, `NAR`, `VO`, `SFX`. Os padrões são os do Audacity: `amount_db` -12, `threshold_db` -30, `max_pause` 1 s, rampas de 0,5 s.
- **Limite:** o `A1`, que já contém as faixas externas, **não abaixa sob elas** (para a câmera aparecer por cima do DJ, abaixe a faixa do DJ sob o `A1`). Qualquer outra combinação vale (a música sob a voz, a narração sob a voz gravada, o DJ sob a câmera, a narração, a voz gravada, os efeitos ou a música). O programa recusa a combinação com a explicação.
- **A chave `A1` é só a câmera:** o som dos próprios trechos (com os efeitos e o volume do clipe), **sem as faixas externas e sem os PiPs**, para qualquer fundo. Clipe mudo ou com o `A1` desligado não conta.
- **Faixa externa de fundo:** a chave `MUS`, `NAR`, `VO` ou `SFX` é medida antes de os clipes serem montados, na própria trilha; a `SFX` vale com o volume da spec, **antes** de os efeitos serem nivelados contra a voz. O render, a prévia e o render só de áudio medem igual.
- O ducking antigo da música (`music.ducking`, ligado por padrão) continua igual enquanto não há regra para a música. Uma regra com `background: "MUS"` o **substitui**: os dois não rodam juntos, e a música passa a abaixar pela curva da regra.
- A chave é medida como se ouve (com os efeitos e o volume dela), em janelas de 20 ms, e a medida fica em cache.

#### Pela IA

Diga: "Abaixa a música 15 dB sob a voz gravada." A IA usa `edit_project` com `auto_duck_add` e confere com `qa_report`.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "casamento", "op": {"type": "auto_duck_add", "background": "A2", "key": "A3", "amount_db": -12}}, "para": "a faixa do DJ abaixa 12 dB enquanto a do celebrante fala"},
  {"tool": "edit_project", "arguments": {"name": "casamento", "op": {"type": "auto_duck_set", "index": 0, "max_pause": 2}}, "para": "só voltar o fundo depois de 2 s de pausa"},
  {"tool": "qa_report", "arguments": {"name_or_path": "casamento"}, "para": "conferir a saída"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**, bloco **Abaixar sob outra trilha (Auto Duck)**: aparece quando o item selecionado é de uma trilha que pode ser o fundo. **Regra** acrescenta uma, **Abaixa sob** oferece só as trilhas que o programa aceita, e os campos são os do Audacity (quanto abaixa, limiar, pausa máxima e as quatro rampas).

#### Pela CLI

```powershell
dmaker audio duck add projects/casamento/spec.json A2 A3 --param amount_db=-12
dmaker audio duck list projects/casamento/spec.json
dmaker audio duck set projects/casamento/spec.json 0 --param max_pause=2
dmaker audio duck remove projects/casamento/spec.json 0
```

Tudo entra no histórico (`dmaker undo`).

#### Como conferir

Renderize e ouça, ou meça. Medido em duas faixas externas de teste: o fundo caiu 12,00 dB só enquanto a outra falava (3 a 5 s e 7 a 8 s), e ficou a 0,00 dB fora das regiões e das rampas; a faixa que comanda não mudou. O mesmo teste com a faixa externa sob a câmera, a voz gravada, a narração e a música: a queda foi de 12 dB (com 0,5 dB de tolerância) só enquanto a chave soava. Um projeto antigo com `music.ducking` gera o mesmo grafo de antes.

#### Se der errado

- **"A1 já contém as faixas externas, então não abaixa sob A2"**: a combinação não vale; abaixe a faixa externa sob o `A1` (ou sob outra trilha), e não o contrário.
- **A música não abaixa**: veja com `dmaker audio duck list` se a regra existe e se as duas trilhas existem no projeto (a regra de uma trilha ausente não faz nada e avisa).
- **O fundo sobe entre duas frases**: suba `max_pause`.

### Fazer fades: curva, fade parcial e fade de estúdio
<!-- tarefa: fades -->
Abre e fecha o som de um item com a curva que você escolher, abaixa sem chegar ao silêncio e fecha como fim de música de rádio, sem mexer no arquivo original.

#### Quando usar

O som precisa entrar e sair com jeito, a música deve abaixar para 40% e não sumir, ou o fim do vídeo pede um fade de estúdio.

**Pedidos que levam a esta tarefa:**
- "Faz um fade out de 3 segundos na música, em curva de seno"
- "Abaixa a música para 40% a partir de 20 segundos, sem sumir"
- "Fecha o fim do vídeo como música de rádio, com os agudos sumindo junto"

#### Antes de começar

- O projeto (`name`) e o item (`target`): `timeline.N` (o som do clipe), `overlays.N`, `audio.voiceover.N`, `audio.narration.N`, `audio.music`, `audio.tracks.N` ou, para o fim da mistura, `audio.master`.
- **Fade In e Fade Out** (`fade_in`, `fade_out`): a `duration` conta da borda do item; com `start` e `end` o fade ocupa o intervalo e a duração não conta. As curvas são `linear`, `logarithmic` (abre depressa e achata), `exponential` (quase mudo até o fim), `sine` (S suave) e `quadratic`. O fade da música (`fade_in` e `fade_out` de `audio.music`) e o `audio_fade` do clipe seguem como sempre.
- **Fade Ajustável** (`adjustable_fade`): `start_gain` e `end_gain` em `percent` ou `db`, a `shape` e o `mid_adjust` (de -100 a 100: positivo demora a abrir, negativo abre logo). As predefinições (`fade_linear_in`, `fade_cosine_out`, `fade_s_curve_in`, `fade_partial`, `fade_soft_down`...) são pontos de partida: cada uma põe um Fade Ajustável editável.
- **Studio Fade Out** (`studio_fade_out`): o volume fecha em curva quadrática e um passa-baixa desce de 20 kHz até o `final_cutoff` (200 Hz) em oitavas iguais. Até o fade começar o som passa intacto. Vale no item e no `audio.master`.

#### Pela IA

Diga: "Faz um fade out de 3 segundos na música" ou "Abaixa a música para 40%". A IA usa `edit_project` com `audio_fade` ou `audio_effect`, e confere com `qa_report`.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "reels", "op": {"type": "audio_fade", "target": "audio.music", "side": "out", "duration": 3, "curve": "sine"}}, "para": "fade out de 3 segundos na música, em S"},
  {"tool": "edit_project", "arguments": {"name": "reels", "op": {"type": "audio_effect", "action": "preset", "target": "audio.music", "preset": "fade_partial"}}, "para": "Fade Ajustável de 100% a 40%"},
  {"tool": "edit_project", "arguments": {"name": "reels", "op": {"type": "audio_effect", "action": "add", "target": "audio.master", "effect": {"type": "studio_fade_out", "duration": 3}}}, "para": "fecha a mistura como fim de música de rádio"},
  {"tool": "qa_report", "arguments": {"name_or_path": "reels"}, "para": "conferir a saída"}
]
```

#### Pela interface

Interface nova, **Editor**:

- **Alça de fade na linha do tempo**: nas trilhas A1 (som do clipe), VO, NAR e MUS, passe o mouse num item de áudio e arraste o quadradinho do canto de cima para dentro dele. A curva aparece desenhada sobre a onda (a parte escura é o som que o fade tira); soltar grava o fade (um passo do desfazer), soltar de volta na borda tira, e o duplo clique na alça troca a curva.
- **Fade Ajustável, Studio Fade Out e fades de intervalo**: painel **Filtros**, **Efeitos de áudio**, **+ Efeito**. O grupo **Predefinições e macros** traz as do Fade Ajustável.

#### Pela CLI

```powershell
dmaker audio fade projects/reels/spec.json audio.music out 3 --curve sine
dmaker audio effect preset projects/reels/spec.json audio.music fade_partial
dmaker audio effect add projects/reels/spec.json audio.master studio_fade_out --param duration=3
```

Tudo entra no histórico (`dmaker undo`).

#### Como conferir

Renderize e rode `dmaker qa`. Medido em sinais de teste: o Fade Ajustável de 100% a 40% terminou 7,7 dB abaixo do começo, sem nunca passar de 40% do nível para baixo; as cinco curvas saíram monotônicas, distintas e a no máximo 0,02 da conta pura; o Studio Fade Out ficou 78 dB abaixo de um fade linear de mesma duração na energia acima de 5 kHz no fim do fade.

#### Se der errado

- **O fade de um item com intervalo não termina onde eu queria**: com `start` e `end` o fade ocupa o intervalo inteiro e a `duration` não conta.
- **A alça de fade não aparece**: ela existe nas trilhas A1, VO, NAR e MUS. Uma faixa externa (A2...) é uma janela de um arquivo longo; ponha o fade nela pelo bloco de efeitos.
- **O fade ficou brusco no fim**: a curva `exponential` fica quase muda até o fim; troque por `sine` ou `linear`.

### Cruzar o som de dois clipes ou de duas trilhas (crossfade)
<!-- tarefa: crossfades -->
Cruza o som de dois clipes vizinhos sem trocar a imagem, que continua cortando seca (J-cut e L-cut), ou faz uma trilha sumir enquanto outra entra, sem mexer nos arquivos originais.

#### Quando usar

A imagem troca num corte seco mas o som do clipe anterior deve continuar um pouco por cima do seguinte (L-cut), ou o do seguinte começar antes da imagem (J-cut); ou a faixa do DJ deve sumir enquanto a música entra.

**Pedidos que levam a esta tarefa:**
- "Cruza o som do clipe 1 com o do clipe 2 por meio segundo, sem trocar a imagem"
- "Faz a faixa do DJ sumir enquanto a música entra, entre 60 e 64 segundos"

#### Antes de começar

- **Entre clipes** (`audio_crossfade` no clipe que entra): o som cruza por `duration` segundos, metade antes e metade depois do corte, com a **sobra da fonte** além do ponto de saída do clipe anterior e antes do ponto de entrada do seguinte. Sem sobra suficiente o cruzamento encurta para o que houver e o `validate_project` e o render avisam. Só vale em corte seco entre dois clipes de vídeo (com uma transição de imagem, o som já cruza por ela). O som emprestado do vizinho é o da câmera e o das faixas externas dele como foram gravados, sem os efeitos do vizinho; com `audio_offset` ou `audio_mode` diferente de `original` o cruzamento é desligado, com aviso.
- **Entre trilhas** (`audio_crossfade_tracks`): grava um Fade Ajustável de saída num item e um de entrada no outro, no mesmo intervalo, com as curvas casadas (`kind`: `constant_gain`, `constant_power_1`, `constant_power_2` ou `custom`, com `curve` e `mid_adjust`). Os dois itens precisam cobrir o intervalo inteiro. Não muda a mixagem e é um passo só do histórico.
- **Qual tipo escolher**: dois sons **diferentes** (uma fala e outra, uma música e outra) pedem **potência constante** (`constant_power_1`, o padrão, ou `constant_power_2`): as potências somam e o volume não cai no meio. Com dois tons de mesmo nível e frequências diferentes, o nível variou 0,03 dB no meio; o ganho constante afundou 3 dB. O **mesmo som em fase dos dois lados** (dois microfones na mesma fala, um corte contínuo na mesma tomada) pede **ganho constante**: a potência constante **sobe 3 dB** no meio (medido: +3,0 dB) e o ganho constante fica plano (0,0 dB). É física, não defeito.

#### Pela IA

Diga: "Cruza o som dos dois primeiros clipes por meio segundo". A IA usa `edit_project` com `audio_crossfade_clips` ou `audio_crossfade_tracks`, e confere com `validate_project`.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "reels", "op": {"type": "audio_crossfade_clips", "index": 1, "duration": 0.5, "curve": "constant_power_1"}}, "para": "cruzar o som do clipe 1 com o do 2 sem trocar a imagem"},
  {"tool": "edit_project", "arguments": {"name": "casamento", "op": {"type": "audio_crossfade_tracks", "out_target": "audio.tracks.0", "in_target": "audio.music", "start": 60, "end": 64, "kind": "constant_power_1"}}, "para": "a faixa do DJ some enquanto a música entra"},
  {"tool": "validate_project", "arguments": {"name_or_path": "reels"}, "para": "ver os avisos (um crossfade que encurtou)"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Propriedades**, no trecho que entra: bloco **Crossfade do som neste corte**. Marque a caixa e ajuste a duração e o tipo. O crossfade de trilhas se faz pelo `edit_project` ou pela CLI.

#### Pela CLI

```powershell
dmaker audio crossfade-clips projects/reels/spec.json 1 0.5 --curve constant_power_1
dmaker audio crossfade-tracks projects/casamento/spec.json audio.tracks.0 audio.music --start 60 --end 64
```

Tudo entra no histórico (`dmaker undo`).

#### Como conferir

Renderize e rode `dmaker qa`. Medido com um quadro claro e outro escuro, cada um com um bipe: num corte seco com crossfade de som de 0,5 s a imagem trocou no quadro 120 (4,0 s a 30 quadros por segundo), exatamente no corte, e os dois bipes se cruzaram entre 3,75 e 4,25 s, a 0,71 do nível cada um no corte.

#### Se der errado

- **"O crossfade de som de 0,5 s encurtou para 0,20 s"**: a fonte não tem som o bastante além do corte. Afaste o ponto de saída do clipe anterior ou o de entrada do seguinte do começo e do fim do arquivo.
- **"O crossfade de som é ignorado: o corte tem transição de imagem"**: ponha a transição do clipe em `cut`, ou use só a transição.
- **O volume cai ou sobe no meio do cruzamento**: veja "Qual tipo escolher" acima e troque o tipo.

### Mudar o tom, a velocidade e o andamento, e esticar o som
<!-- tarefa: tempo-e-afinacao -->
Afina uma voz sem mudar a duração, encaixa uma música num tempo sem mudar o tom, faz o efeito de disco que perde a rotação e estica um som até virar uma textura etérea, sem mexer no arquivo original.

#### Quando usar

A voz ficou grossa ou fina, a música precisa durar menos sem soar mais aguda, o fim deve "parar" como um vinil, ou a abertura pede uma música esticada e etérea.

**Pedidos que levam a esta tarefa:**
- "Sobe a voz gravada 2 semitons, sem mudar a duração"
- "Leva a música de 120 para 128 BPM sem mudar o tom"
- "Estica a música 8 vezes (Paulstretch) para a abertura"

#### Antes de começar

- O projeto (`name`) e o item (`target`): `audio.voiceover.N` ou `audio.music`; o Mudar Tom vale também em `timeline.N`, `overlays.N`, `audio.narration.N` e `audio.master`.
- **Mudar Tom** (`change_pitch`, sem mudar a duração): `mode` é `semitones` (`semitones`, `cents`), `notes` (`from_note`, `from_octave`, `to_note`, `to_octave`) ou `percent`; `preserve_formants` guarda o timbre da voz.
- **Mudar Velocidade e Tom** (`change_speed`, o vinil): `mode` é `percent` ou `rpm` (`rpm_from`, `rpm_to`: 33⅓ é 33,3333, 45, 78).
- **Mudar Andamento** (`change_tempo`, sem mudar o tom): `mode` é `percent`, `bpm` (`bpm_from`, `bpm_to`) ou `duration` (`length_from`, `length_to`).
- **Esticar Gradualmente** (`sliding_stretch`): `tempo_start`, `tempo_end` (em %), `pitch_start`, `pitch_end` (em semitons), em linha reta do início ao fim.
- **Paulstretch** (`paulstretch`): `stretch_factor` (8 transforma 5 s em 40 s) e `time_resolution` (a janela, 0,25 s). A saída vai até 20 minutos.
- Os quatro que mudam a duração só valem em voz gravada e em música; no clipe e no PiP, a velocidade é o `speed` do clipe. Tom e tempo na narração podem apagar a marca d'água inaudível, e ela não é reaplicada (decisão de 03/11).

#### Pela IA

Diga: "Leva a música de 120 para 128 BPM, sem mudar o tom". A IA usa `edit_project` com `audio_effect` e confere a duração nova com `timeline_view`.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "abertura", "op": {"type": "audio_effect", "action": "add", "target": "audio.music", "effect": {"type": "change_tempo", "mode": "bpm", "bpm_from": 120, "bpm_to": 128}}}, "para": "levar a música de 120 a 128 BPM"},
  {"tool": "edit_project", "arguments": {"name": "abertura", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "change_pitch", "semitones": 2, "preserve_formants": true}}}, "para": "subir a voz 2 semitons"},
  {"tool": "timeline_view", "arguments": {"name": "abertura"}, "para": "ver a duração nova dos itens"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**, **Efeitos de áudio**, **+ Efeito**, com a voz (**VO**) ou a música (**MUS**) selecionada. O seletor **Unidade** mostra só os campos da unidade escolhida, e o item na linha do tempo passa a ter o tamanho novo.

#### Pela CLI

```powershell
dmaker audio effect add projects/abertura/spec.json audio.music change_tempo --param mode=bpm --param bpm_from=120 --param bpm_to=128
dmaker audio effect add projects/abertura/spec.json audio.music paulstretch --param stretch_factor=8
dmaker validate projects/abertura/spec.json
```

Tudo entra no histórico (`dmaker undo`).

#### Como conferir

Rode `dmaker validate`: o aviso traz a duração nova. Medido em sinais de teste: +2 semitons em 440 Hz deu 493,88 Hz, com 0 ms de mudança na duração; de 120 para 128 BPM a duração ficou em 0,9375 e o tom em 440,00 Hz; de 45 para 33⅓ RPM o tom e a velocidade caíram a 0,7407; o Paulstretch 8x de 5 s deu 40,0 s, sem estalo.

#### Se der errado

- **"O efeito Mudar Andamento muda a duração do item e não vale aqui"**: ele está num clipe, PiP, narração ou no master. Ponha-o na voz gravada ou na música, ou use o `speed` do clipe.
- **"Paulstretch: a saída teria 25.0 minutos e o teto é de 20"**: use um fator menor, ou um trecho mais curto (`start`, `end`).
- **O Paulstretch de uma nota só "pisca"**: um tom puro oscila de nível ao ser esticado; use um som com mais timbre.

### Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder
<!-- tarefa: eco-reverb-e-modulacao -->
Dá ambiente a uma narração seca, faz voz de telefone ou de rádio, põe eco numa vinheta e transforma a voz em robô, como efeitos do item, sem mexer no arquivo original.

#### Quando usar

A narração foi gravada sem sala, a vinheta pede eco, a voz tem de parecer de telefone ou de rádio antigo, ou o locutor vira um robô.

**Pedidos que levam a esta tarefa:**
- "Dá um ambiente de sala pequena na narração"
- "Põe um eco de 0,3 segundo na vinheta"
- "Deixa a voz de telefone"
- "Faz a voz virar um robô"

#### Antes de começar

- O projeto (`name`) e o item (`target`): `audio.voiceover.N`, `audio.narration.N`, `audio.music`, `timeline.N` ou `audio.master`. A **ordem conta**.
- **Eco** (`echo`): `delay_seconds` e `decay`. **Atraso** (`delay`): `delay_type`, `echoes`, `decay_db`, `pitch_semitones`. **Reverb** (`reverb`): sala, reverberância, amortecimento, `wet_db` e `dry_db`; as predefinições do Audacity (`reverb_small_room_bright`, `reverb_cathedral`...) saem prontas, e as de uso são `phone_voice`, `old_radio_voice`, `room_narration` e `ethereal_music`.
- **Distorção**, **Phaser**, **Tremolo**, **Wahwah** e **Vocoder** (`carrier` gerado, uma dente de serra por padrão).
- **Vocoder na harmonia de outra trilha:** `carrier_track` (`MUS`, `A1`...); sem ela usa a gerada; muda só serve com `carrier_ignores_mute`.
- O item **mantém a duração**: a cauda do eco e do reverb é cortada no fim. `extend_tail` a estica, só em voz gravada e em música.
- Distorção, Phaser, Wahwah e Vocoder não valem em `audio.master`.
- Na narração sintetizada, Vocoder, Distorção e Phaser apagam a marca d'água inaudível, e ela não é reaplicada (decisão de 03/11).

#### Pela IA

Diga: "Dá um ambiente de sala pequena na narração e põe um eco de 0,3 segundo na vinheta." A IA usa `edit_project` (operação `audio_effect`) e confere com `validate_project`.

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_effects", "arguments": {"type": "reverb"}, "para": "ver os parâmetros e as faixas do reverb"},
  {"tool": "edit_project", "arguments": {"name": "abertura", "op": {"type": "audio_effect", "action": "preset", "target": "audio.voiceover.0", "preset": "room_narration"}}, "para": "dar ambiente de sala pequena à narração"},
  {"tool": "edit_project", "arguments": {"name": "abertura", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.1", "effect": {"type": "echo", "delay_seconds": 0.3, "decay": 0.5}}}, "para": "pôr um eco de 0,3 s na vinheta"},
  {"tool": "edit_project", "arguments": {"name": "abertura", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.2", "effect": {"type": "vocoder"}}}, "para": "transformar a voz em robô"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**, **Efeitos de áudio**, **+ Efeito**; o grupo **Predefinições e macros** traz o reverb por nome de sala e as de uso. O Vocoder mostra a portadora gerada e a **Trilha da portadora**.

#### Pela CLI

```powershell
dmaker audio effect add projects/abertura/spec.json audio.voiceover.1 echo --param delay_seconds=0.3 --param decay=0.5
dmaker audio effect add projects/abertura/spec.json audio.voiceover.0 reverb --param room_size=30 --param wet_db=-12
```

Tudo entra no histórico (`dmaker undo`).

#### Como conferir

Rode `dmaker validate` e ouça a prévia. Medido: o eco de 0,3 s com decaimento 0,5 de um clique de 0,8 deu 0,400 aos 300 ms; o RT60 da sala pequena clara foi de 0,40 s e o da catedral, 4,99 s; o tremolo de 5 Hz a 50% deu envoltória de 5,01 Hz e fundo de 0,509 do topo; o Whisper reconheceu a frase depois do vocoder. Nenhum efeito padrão nem predefinição passa de 0 dBFS sobre fala a -1 dBFS.

#### Se der errado

- **"O efeito Eco muda a duração do item e não vale aqui"**: desligue o `extend_tail`, ou use voz gravada ou música.
- **"O efeito Vocoder trabalha sobre as amostras do item"**: ponha-o no item de voz, não em `audio.master`.
- **A fala some no vocoder**: aumente `noise_level` (as consoantes não têm harmônico) ou `bands`.
- **O som estoura depois do reverb ou do eco**: baixe `wet_db` e `dry_db`.

### Usar plugins de efeito de terceiros (LV2 e LADSPA)
<!-- tarefa: plugins-de-efeito -->
Usa no som de um item um plugin de efeito que não é do DMaker (um reverb de estúdio, um de-esser), como o menu de efeitos do Audacity faz com LV2 e LADSPA, sem mexer no arquivo original.

#### Quando usar

Você tem um plugin de efeito que o DMaker não traz e quer ouvi-lo na narração, na música ou no som de um clipe.

**Pedidos que levam a esta tarefa:**
- "Quais plugins de áudio eu tenho instalados?"
- "Aplica o plugin de de-esser na narração"
- "Desliga o plugin de reverb que está dando erro"

#### Antes de começar

- Formatos: **LV2** e **LADSPA**, hospedados pelo ffmpeg. O LADSPA roda no ffmpeg principal (o completo, que o `dmaker setup` instala, trocando o essentials sem `--force`). O LV2 roda num segundo ffmpeg: `dmaker setup --plugins` o instala em `bin/ffmpeg-lv2`. Rode o `setup` com a interface fechada; o `dmaker doctor` mostra o que está disponível.
- A varredura lê as pastas padrão do sistema (só leitura: `LV2_PATH`, `LADSPA_PATH`, `%APPDATA%\LV2`...) e a pasta `plugins/` do DMaker (`plugins/lv2/<pacote>.lv2`, `plugins/ladspa/<arquivo>.dll`). Depois de instalar um plugin, rode `dmaker audio plugins scan`.
- O efeito: `{"type": "plugin", "format": "lv2", "plugin": "<URI>", "params": {"<controle>": 0.5}}`. No LADSPA, `plugin` é `arquivo#rótulo` e os controles são `c0`, `c1`... Controles, faixas e padrões vêm do próprio plugin.
- Plugin mono em item estéreo roda uma vez por canal. `start`, `end` e `enabled` valem; a cauda do plugin é cortada no fim do item; não vale em `audio.master`.
- Valor fora da faixa do plugin: o render usa o limite mais próximo. Controle que o plugin não tem: ignorado. O render segue e avisa, como o `validate_project`.
- Ausente, desabilitado ou que o ffmpeg não hospeda: o `validate` avisa com o nome, e o render pula só aquele efeito e segue.
- Na narração sintetizada, o plugin pode apagar a marca d'água inaudível, e ela não é reaplicada (decisão de 03/11).

#### Pela IA

Diga: "Lista os plugins de áudio" e, escolhido um, "Põe o plugin Eco na narração com atraso de 300 ms". A IA usa `audio_plugins` e `edit_project` e confere com `validate_project`.

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_plugins", "arguments": {"action": "list"}, "para": "ver os plugins, com os controles, as faixas e os padrões"},
  {"tool": "edit_project", "arguments": {"name": "abertura", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "plugin", "format": "lv2", "plugin": "urn:exemplo:eco", "params": {"delay_ms": 300}}}}, "para": "pôr o plugin na voz gravada"},
  {"tool": "validate_project", "arguments": {"name_or_path": "abertura"}, "para": "conferir se o plugin está instalado"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**, **Efeitos de áudio**, **+ Efeito**, grupo **Plugins (LV2 e LADSPA)**: clique no nome para pôr no item; **Desligar**, **Ligar** e **Varrer plugins** cuidam da lista. O cartão mostra um campo por controle do plugin. No painel **Áudio**, **Aplicar efeito** lista cada um como **Plugin: nome**, com **Prévia**.

#### Pela CLI

```powershell
dmaker setup --plugins
dmaker audio plugins scan
dmaker audio plugins show urn:exemplo:eco
dmaker audio plugins disable urn:exemplo:eco
```

#### Como conferir

Rode `dmaker validate` e ouça a prévia. Medido com um plugin de teste (um eco) nos dois formatos: contra o ffmpeg rodando o mesmo filtro, a diferença máxima de amostra foi 0; atraso de 100, 300 e 600 ms pôs o primeiro eco a 0,2, 0,4 e 0,7 s; realimentação de 0,2, 0,5 e 0,8 deu razão 0,200, 0,500 e 0,800 entre os ecos.

#### Se der errado

- **"O plugin ... não está instalado"** ou **"desabilitado"**: ponha o plugin numa pasta e rode `dmaker audio plugins scan`, ou `dmaker audio plugins enable <id>`. O render segue sem o efeito.
- **"falta o ffmpeg que hospeda o LV2"**: `dmaker setup --plugins`.
- **"Options feature missing, cannot continue!"**: o ffmpeg só oferece o mapa de URIs ao plugin LV2. Os que exigem `options` e `worker` (feitos com DPF, como o Dragonfly Reverb 3.2.10) não instanciam e aparecem como não usáveis.
- **VST3**: o DMaker não hospeda; o ffmpeg não o carrega e hospedá-lo pediria uma dependência nova pesada (decisão de 03/11). Use a versão LV2 ou LADSPA do plugin, ou trate o arquivo onde há VST3 e traga o resultado como faixa.
- **Nyquist**: os efeitos embutidos do Audacity que importavam já são nativos aqui. Um script `.ny` de terceiros roda no Audacity ou num interpretador à parte, e o arquivo tratado entra pela importação.

### Reparar o som de um item: silenciar, cortar, envelope, canais e deslocar
<!-- tarefa: reparar-o-som -->
Mexe no som de qualquer item como o Audacity mexe numa seleção (silenciar, cortar, desenhar o volume, mexer nos canais, deslocar no tempo, ganho e pan da trilha), sem tocar na imagem nem no arquivo.

#### Quando usar

Uma tosse no meio da fala, a música que precisa subir no fim, a lapela que gravou só de um lado, uma câmera com o som atrasado.

**Pedidos que levam a esta tarefa:**
- "Silencia de 12 a 14 segundos do clipe 1"
- "Faz a música subir de -12 dB para 0 dB entre 50 e 55 segundos"
- "A lapela gravou só no canal esquerdo, usa só ele nos dois lados"
- "O som da câmera está 0,12 s atrasado"

#### Antes de começar

- O projeto (`name`) e o item (`target`): `timeline.N` (o som do clipe), `overlays.N` (PiP), `audio.voiceover.N`, `audio.narration.N`, `audio.tracks.N` (faixa externa), `audio.music` ou `audio.master` (a mistura).
- Os tempos (`start`, `end`) são segundos do **vídeo final**, como na `timeline_view`; vale `marker:<texto>`, e `region: "marker:<texto>"` pega começo e fim de uma região.
- Silenciar, cortar, o envelope e os canais são **efeitos** na cadeia do item: o arquivo, a imagem e a duração do vídeo não mudam.
- No item preso à imagem (clipe, PiP) e na narração, **cortar** tira o intervalo, o resto recua e o fim completa com silêncio; na voz gravada e na música o item encolhe. A faixa externa e a mistura não se cortam (silencie o intervalo).

#### Pela IA

Diga: "Silencia a tosse do clipe 1 entre 12 e 14 segundos e faz a música subir no fim." A IA usa o `edit_project`, com as operações abaixo.

- `audio_silence` e `audio_cut`: `start` e `end`.
- `audio_envelope`: `points`, lista de `{"at": instante, "db": ganho}` ligados por retas em dB; pontos novos entram na curva que o item já tem.
- `audio_channels`: `mode` `mono` (mistura), `swap` (troca), `left` ou `right` (um canal nos dois lados); `start` e `end` opcionais.
- `audio_shift`: `delta` ou `to`, em segundos. No clipe, no PiP e na faixa externa muda o `audio_offset` (positivo atrasa o som); na voz gravada e na narração, o `start`.
- `track_set`: `track` (`A1`, `A2`..., `MUS`, `NAR`, `VO`, `SFX`) com `gain_db`, `pan` (-1 a 1), `muted` e `solo`. Com uma trilha em solo, as outras de áudio ficam mudas.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_silence", "target": "timeline.1", "start": 12, "end": 14}}, "para": "silenciar a tosse"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_envelope", "target": "audio.music", "points": [{"at": 50, "db": -12}, {"at": 55, "db": 0}]}}, "para": "subir a música no fim"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_channels", "target": "timeline.0", "mode": "left"}}, "para": "usar o canal esquerdo da lapela nos dois lados"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_shift", "target": "timeline.0", "delta": 0.12}}, "para": "atrasar o som da câmera 0,12 s"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "track_set", "track": "MUS", "gain_db": -6, "pan": -0.3}}, "para": "baixar a música 6 dB e levá-la um pouco para a esquerda"}
]
```

#### Pela interface

Interface nova, **Editor**. No cabeçalho de cada trilha de áudio da linha do tempo ficam o solo (**S**) e o ganho e o pan (**dB**); o **painel Áudio** (duplo clique num item de áudio) silencia (Ctrl+L), corta e desenha o envelope com o mouse sobre a onda. Veja "Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar".

#### Pela CLI

```powershell
dmaker audio silence projects/entrevista/spec.json timeline.1 --start 12 --end 14
dmaker audio cut projects/entrevista/spec.json audio.voiceover.0 --start 30 --end 32
dmaker audio envelope projects/entrevista/spec.json audio.music --point 50=-12 --point 55=0
dmaker audio channels projects/entrevista/spec.json timeline.0 left
dmaker audio shift projects/entrevista/spec.json timeline.0 --delta 0.12
dmaker audio split-stereo projects/entrevista/spec.json audio.voiceover.0
dmaker audio track projects/entrevista/spec.json MUS --gain-db -6 --pan -0.3 --solo
```

#### Como conferir

Ouça a prévia da linha do tempo (mesmo grafo do render) ou renderize com `dmaker render --preview`. Medido: o trecho silenciado fica em zero exato, sem estalo; o envelope de 0 a -12 dB entre 10 e 12 s desce 3 dB a cada 0,5 s; com `pan` -1 o canal direito fica mudo; a lapela com `left` sai igual nos dois lados.

#### Se der errado

- **"a fonte deste trecho tem várias partes"**: as edições por intervalo não valem em clipe de fonte com `parts`; o `audio_channels` sem intervalo vale.
- **A música repete o envelope**: a cadeia da música vale no arquivo, antes do loop; se a música dá a volta, o envelope dá a volta junto.
- **Cortar o meio de uma narração sintetizada** desloca o resto e pode apagar a marca d'água inaudível depois do corte; a etiqueta de procedência continua.

### Copiar, colar, dividir e juntar trechos de áudio
<!-- tarefa: colar-trechos-de-audio -->
Copia um trecho do som de um item e cola noutro instante como uma voz gravada nova, divide e junta vozes gravadas e apara fora da seleção, tudo apontando para o mesmo arquivo, sem copiá-lo.

#### Quando usar

Repetir uma frase em outro ponto, tirar uma fala do meio de uma gravação, separar uma voz em duas para tratar cada metade, ficar só com um trecho de uma gravação longa.

**Pedidos que levam a esta tarefa:**
- "Copia os 3 segundos da fala que começam em 20 s e cola em 40 s"
- "Duplica essa fala logo depois"
- "Divide a voz gravada em 25 segundos"
- "Junta as duas metades de novo"
- "Fica só com o trecho de 5 a 40 segundos da gravação"

#### Antes de começar

- O item de origem (`target`) e os tempos em segundos do **vídeo final** (`marker:<texto>` vale). Copia-se de um clipe, PiP, voz gravada ou música; a narração, a faixa externa e a mistura não são arquivos para copiar.
- O trecho colado é uma **voz gravada nova** (`audio.voiceover`), com o volume, o pan e os efeitos do original recortados para o trecho.
- **Dividir e juntar** valem só para a voz gravada. Juntar exige duas vozes vizinhas do mesmo arquivo com trechos seguidos; senão recusa dizendo o motivo.
- Um efeito que troca o tempo do som (Repetir, Reverter, Cortar) impede dividir, aparar e copiar: tire-o antes.

#### Pela IA

Diga: "Copia os 3 segundos que começam em 20 s da voz gravada e cola em 40 s." A IA usa o `edit_project`:

- `audio_paste`: `at` e, para um trecho, `start` e `end`; sem eles copia o item inteiro.
- `audio_duplicate`: cola logo depois do original.
- `audio_split`: `at`. `audio_join`: junta com a vizinha (ou `with`).
- `audio_trim`: `start` e `end`. Na voz gravada o trecho do arquivo encolhe para a seleção; nos outros itens o que está fora é silenciado.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_paste", "target": "audio.voiceover.0", "start": 20, "end": 23, "at": 40}}, "para": "copiar 3 s de fala e colar em outro ponto"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_split", "target": "audio.voiceover.0", "at": 25}}, "para": "dividir a voz gravada em 25 s"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_join", "target": "audio.voiceover.0"}}, "para": "juntar de novo as duas metades"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_trim", "target": "audio.voiceover.0", "start": 5, "end": 40}}, "para": "ficar só com o trecho de 5 a 40 s"}
]
```

#### Pela interface

A voz colada aparece como um item novo na trilha **VO** da linha do tempo. O **painel Áudio** (duplo clique no item) divide a voz gravada no cursor (Ctrl+I); copiar e colar trechos continua pela IA e pela CLI.

#### Pela CLI

```powershell
dmaker audio paste projects/entrevista/spec.json audio.voiceover.0 --start 20 --end 23 --at 40
dmaker audio duplicate projects/entrevista/spec.json audio.voiceover.0
dmaker audio split projects/entrevista/spec.json audio.voiceover.0 --at 25
dmaker audio join projects/entrevista/spec.json audio.voiceover.0
dmaker audio trim projects/entrevista/spec.json audio.voiceover.0 --start 5 --end 40
```

#### Como conferir

Veja os itens na `timeline_view` (trilha **VO**) e ouça a prévia. Medido: a fala colada tem correlação acima de 0,99 com o trecho original e o mesmo nível; dividir e juntar de novo devolve a spec idêntica.

#### Se der errado

- **"troca o tempo do som de lugar"**: o item tem Repetir, Reverter ou Cortar; tire o efeito (`audio_effect remove`) antes.
- **"não são seguidos"** ou **"não se encostam"** ao juntar: os trechos do arquivo ou da linha do tempo não se continuam.
- **Copiar de um clipe com velocidade diferente de 1** é recusado: o item novo tocaria na velocidade normal.
- **"só vale para a voz gravada"**: no clipe o corte é o `split`, que corta imagem e som juntos.

### Desfazer e refazer uma edição
<!-- tarefa: desfazer-edicao -->
Volta a spec exatamente a como estava antes da última edição do `edit_project` (ou refaz a que foi desfeita), com um histórico de até 50 passos guardado na pasta do projeto.

#### Quando usar

A edição saiu errada, ou você quer comparar o antes e o depois.

**Pedidos que levam a esta tarefa:**
- "Desfaz a última edição"
- "Volta como estava antes"
- "Refaz o que eu desfiz"
- "O que eu editei até agora?"

#### Antes de começar

- Só o que foi gravado pelo MCP e pela CLI entra no histórico; a interface tem o desfazer dela, em memória.
- Uma edição nova depois de desfazer esvazia o que podia ser refeito.
- O `undo_cut` (devolver um corte do corte automático) segue valendo e também entra no histórico.

#### Pela IA

Diga: "Desfaz a última edição." A IA chama `undo_edit`, que devolve o nome do passo desfeito e quantos sobram para desfazer e refazer; `redo_edit` refaz e `edit_history` lista os passos.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_history", "arguments": {"name": "entrevista"}, "para": "ver os passos que dá para desfazer e refazer"},
  {"tool": "undo_edit", "arguments": {"name": "entrevista"}, "para": "desfazer a última edição"},
  {"tool": "redo_edit", "arguments": {"name": "entrevista"}, "para": "refazer o que foi desfeito"}
]
```

#### Pela interface

Não existe: a interface tem o desfazer próprio (Ctrl+Z), que não passa pelo histórico em disco.

#### Pela CLI

```powershell
dmaker history projects/entrevista/spec.json
dmaker undo projects/entrevista/spec.json
dmaker redo projects/entrevista/spec.json
```

#### Como conferir

Depois do `undo`, o `spec.json` é byte a byte o de antes da edição; o `redo` devolve a editada. `dmaker history` mostra o que sobrou em cada pilha.

#### Se der errado

- **"não há o que desfazer"**: o projeto não tem edição gravada pelo histórico (edições antigas ou feitas na interface não entram).
- **"o projeto tinha mudado fora do histórico"**: alguém mexeu na spec pela interface ou à mão; o desfazer trocou pelo estado guardado e o estado de agora ficou no `redo_edit`.

### Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar
<!-- tarefa: editar-na-onda -->
Abre um item de áudio numa onda grande, como o Audacity: seleciona com o mouse, toca em loop, aplica um efeito com prévia e comparação do antes e depois, desenha o envelope e as amostras, e desfaz com Ctrl+Z.

#### Quando usar

Você quer ver o som, ouvir só um trecho, silenciar uma tosse, normalizar uma frase ou consertar um estalo olhando a onda, em vez de escrever tempos. Tudo vira uma edição comum da spec (os efeitos e operações das outras tarefas desta seção), que o desfazer e o Salvar do editor conhecem.

**Pedidos que levam a esta tarefa:**
- "Quero ver a onda da voz gravada e ouvir só um trecho dela"
- "Aplica o Normalizar só na segunda frase e me deixa ouvir antes e depois"
- "Silencia essa tosse"
- "Põe um marcador nesse trecho"

#### Antes de começar

- **Interface nova, Editor.** Duplo clique num item de áudio da linha do tempo (o som do clipe, a voz gravada, a narração, a música ou uma faixa externa), ou escolha o item e clique em **Editar áudio**. O painel **Áudio** abre **no lugar da linha do tempo**, e **Voltar à linha do tempo** a traz de volta. Ele não é um painel do layout, para não mexer nos layouts salvos nem na interface clássica (que não o tem).
- Mostra o som **como ele soa**, com os efeitos e o volume do item (um som **mono** aparece nos dois canais, 3 dB abaixo, como na mixagem). Um áudio de **1 hora** abre em uns 2 s (WAV; os comprimidos mostram o andamento) e, com os picos em cache, em milésimos de segundo. O tempo da onda é o do **item**. Numa **faixa externa** valem os efeitos, mas não silenciar, cortar, dividir nem marcar.

#### Pela IA

A IA não vê a onda: faz as mesmas edições pelo `edit_project`. Diga: "Normaliza só de 7 a 9 segundos da voz gravada e silencia a tosse em 12 s."

- **Efeito na seleção:** `audio_effect` com `action` `add`, `target` e `effect`, com `start` e `end` em segundos **do item**.
- **Silenciar, cortar, envelope, marcador e trilha:** `audio_silence`, `audio_cut`, `audio_envelope` (tempos do vídeo final), `marker_add` e `track_set`.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "normalize", "peak_db": -1, "start": 7.2, "end": 9.2}}}, "para": "normalizar só a seleção, como a janela de efeito do painel"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_silence", "target": "audio.voiceover.0", "start": 12.5, "end": 14.5}}, "para": "silenciar a tosse (Ctrl+L no painel)"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "marker_add", "start": 20, "end": 24, "text": "frase"}}, "para": "pôr um marcador na região (Ctrl+B no painel)"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "track_set", "track": "VO", "solo": true}}, "para": "ouvir só a voz gravada (o botão S do cabeçalho da trilha)"},
  {"tool": "undo_edit", "arguments": {"name": "entrevista"}, "para": "desfazer a última edição (Ctrl+Z no painel)"}
]
```

#### Pela interface

Interface nova, **Editor**, **Linha do tempo**. Abra o item.

- **Onda e zoom.** Um canal por faixa, régua com o tempo e, perto da amostra, o número delas. Ctrl e roda aproximam em volta do ponteiro, a roda anda; **+**, **−**, **Seleção** e **Tudo** fazem o mesmo.
- **Ferramentas** (teclas 1 a 5): **Seleção** (arrastar seleciona, Shift e clique estende, puxar a borda a muda, duplo clique seleciona tudo, **Até o marcador**), **Envelope**, **Desenho**, **Zoom** e **Multi** (escolhe pelo que está sob o mouse).
- **Tocar.** **Espaço** toca a seleção (sem ela, do cursor ao fim); com **Loop** repete sem emenda; Shift e Espaço tocam em loop; **P** pausa e **S** para. **Prévia do corte** (C) toca 2 s antes e 2 s depois, pulando a seleção. A velocidade vai de 0,25x a 4x (muda o tom, como numa fita). O **medidor** mostra o nível de cada canal e acende quando o som clipa. Arrastar na régua faz o **scrub**: toca um pedaço curto onde o mouse passa.
- **Efeito...** O formulário sai do catálogo. **Prévia** toca os primeiros 10 s da seleção com o efeito, em loop e sem gravar; **Antes** e **Depois** alternam sem interromper o som; **Aplicar** grava o efeito com o intervalo da seleção. Num item de mais de 2 minutos a prévia processa só um trecho em volta e avisa quando é **aproximada**.
- **Silenciar** (Ctrl+L), **Cortar** (Delete), **Dividir** no cursor (Ctrl+I, só a voz gravada) e **Marcador** (Ctrl+B) são passos do desfazer e seguem o **Salvar**. Selecionar e dar zoom não mudam o projeto.
- **Envelope.** Clique põe um ponto, arrastar o move, Alt e clique o tira. Soltar o mouse grava, como os outros gestos do editor.
- **Desenho.** No zoom máximo, com as amostras como pontos, arrastar desenha o valor delas (Shift desenha nos dois canais; Esc cancela). Vira o efeito `draw`, de até 512 amostras, a 48 kHz, sem mexer no arquivo.
- **Atalhos.** Valem com o foco no painel e se trocam em **?**, seção "Painel Áudio"; **Ctrl+Z** desfaz a última edição do painel.
- **Cabeçalho da trilha de áudio.** **S** (solo: as outras trilhas de áudio calam) e **dB** (ganho de -60 a +24 dB e pan), um passo do desfazer cada.

#### Pela CLI

Não existe tela de onda na linha de comando: o painel faz a edição de sempre, e a CLI a oferece pelos mesmos comandos.

```powershell
dmaker audio effect add projects/entrevista/spec.json audio.voiceover.0 normalize --param peak_db=-1 --start 7.2 --end 9.2
dmaker audio silence projects/entrevista/spec.json audio.voiceover.0 --start 12.5 --end 14.5
dmaker audio track projects/entrevista/spec.json VO --solo
dmaker markers add projects/entrevista/spec.json --start 20 --end 24 --text frase
dmaker undo projects/entrevista/spec.json
```

#### Como conferir

Medido: o **Normalizar** de uma seleção de 2 s leva o pico dela a -1,00 dBFS, e o render do mesmo projeto soa igual à prévia (diferença máxima de -84 dBFS). Espaço toca exatamente a seleção, e o loop volta ao começo na mesma amostra em que o fim chega.

#### Se der errado

- **"Selecione um trecho na onda"**: Silenciar, Cortar e o efeito com intervalo pedem uma seleção.
- **"Dividir o som vale para a voz gravada"**: nos outros itens, a divisão é o corte da linha do tempo (S).
- **"Prévia aproximada"**: o efeito mede o item inteiro e o item é longo; selecione um trecho e a prévia fica igual ao render.
- **O Desenho não deixa desenhar**: aproxime o zoom até as amostras virarem pontos, e confira se o áudio está a 48 kHz.

### Apagar um som pela frequência: espectrograma e edição espectral
<!-- tarefa: apagar-pela-frequencia -->
Mostra o espectrograma do áudio e apaga um som só naquela faixa de frequência e naquele instante (um apito, o toque de um celular, um plim), sem cortar a fala em volta.

#### Quando usar

Um apito de microfonia, o toque de um celular ou um "plim" no meio de uma frase. Cortar o trecho levaria a fala junto; aqui só aquela faixa daquele trecho some.

**Pedidos que levam a esta tarefa:**
- "Tem um apito em 3 kHz perto dos 20 segundos, tira sem cortar a fala"
- "O celular tocou no meio da frase, apaga só o toque"
- "Quero ver o espectrograma da voz gravada"
- "Abaixa em 12 dB tudo acima de 6 kHz nesse trecho"

#### Antes de começar

- **Interface nova, Editor.** No painel **Áudio** (duplo clique no item), troque a **Vista** para **Espectrograma** ou **Onda e espectro** (as duas no mesmo eixo de tempo). A imagem mostra o som como ele soa, vem do servidor por zoom e fica em cache; uma hora de áudio abre sem ler a hora.
- Os efeitos espectrais não valem em `audio.master`.
- O **Apagar espectral** pode apagar a marca d'água inaudível da voz sintetizada, e ela não é reaplicada (decisão de 03/11, igual aos outros efeitos que mexem na voz).

#### Pela IA

A IA mede a frequência do som (`audio_analyze` com `spectrum`) e aplica o efeito, com `start` e `end` em segundos **do item** e `low_hz` e `high_hz` em Hz. Com `region: "marker:<texto>"` no pedido, o intervalo e a faixa vêm de um marcador espectral (o que está no `effect` vale mais). Os efeitos: `spectral_delete` (apaga o retângulo), `spectral_multi_tool` (duas bordas rejeitam a banda, só a de baixo é passa-alta, só a de cima é passa-baixa), `spectral_eq` (`gain_db` na banda) e `spectral_shelves` (`gain_db` acima da borda de baixo, abaixo da de cima ou entre as duas).

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "spectral_delete", "start": 19.4, "end": 20.1, "low_hz": 2800, "high_hz": 3200}}}, "para": "apagar o apito de 2,8 a 3,2 kHz entre 19,4 e 20,1 s do item"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "region": "marker:plim", "effect": {"type": "spectral_delete"}}}, "para": "o mesmo, pelo marcador espectral"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "spectral_shelves", "start": 5, "end": 9, "low_hz": 6000, "gain_db": -12}}}, "para": "abaixar 12 dB tudo acima de 6 kHz entre 5 e 9 s"},
  {"tool": "undo_edit", "arguments": {"name": "entrevista"}, "para": "desfazer"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Áudio**.

- **Ajustes** (botão sobre o espectrograma): escala (linear, logarítmica, Mel, Bark ou ERB), cores, frequência mínima e máxima, janela e tamanho, ganho e alcance em dB. Trocar só as cores não pede a imagem de novo.
- **Retângulo.** Com a ferramenta **Espectral** (escolhida sozinha ao abrir o espectrograma), arraste sobre a imagem: o retângulo vale no tempo e na frequência, e as bordas se arrastam depois. A barra de baixo mostra a frequência inferior, a superior e a central. Selecionar não muda o projeto.
- **Efeito...** Com um retângulo, a janela oferece os quatro efeitos espectrais com `low_hz` e `high_hz` preenchidos, com **Prévia** e **Antes** e **Depois**.
- **Marcador** (Ctrl+B) numa seleção com frequência guarda a faixa, e o arquivo de rótulos do Audacity a leva e traz.

#### Pela CLI

Não há espectrograma na linha de comando; os efeitos são os mesmos.

```powershell
dmaker audio effect add projects/entrevista/spec.json audio.voiceover.0 spectral_delete --start 19.4 --end 20.1 --param low_hz=2800 --param high_hz=3200
dmaker audio effect add projects/entrevista/spec.json audio.voiceover.0 spectral_delete --region "marker:plim"
dmaker undo projects/entrevista/spec.json
```

#### Como conferir

Com um tom de 3 kHz de 0,5 s numa fala sintética, o espectrograma o mostra na linha e na coluna certas em todas as escalas; o Apagar espectral derruba a energia em 3 kHz em mais de 30 dB, a fala em volta muda menos de 1 dB e a energia rente às bordas do retângulo fica igual à do original. A mesma operação pela spec dá o mesmo arquivo processado.

#### Se der errado

- **"informe `low_hz` e/ou `high_hz`"** ou **"as duas bordas"**: o efeito precisa da faixa (o EQ espectral, das duas); marque o retângulo ou passe os Hz.
- **"informe `start` e `end`"**: o Apagar espectral exige o trecho.
- **"é um instante, não uma região"**: o `region` pede um marcador de região.
- **A voz ficou metálica**: o retângulo é largo demais ou pega a própria voz; estreite a faixa.

### Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch
<!-- tarefa: equalizar-som -->
Muda o timbre de um item de áudio ou da mistura: graves e agudos, EQ por bandas ou por uma curva, corte do ronco e do zumbido, e predefinições suas.

#### Quando usar

Gravação de celular com grave embolado, ronco de ar-condicionado, zumbido de 60 Hz da rede elétrica, voz abafada, ou um som que precisa parecer telefone ou rádio.

**Pedidos que levam a esta tarefa:**
- "Tira o ronco de ar-condicionado da entrevista, abaixo de 80 Hz"
- "Tem um zumbido de 60 Hz na gravação, tira com os harmônicos"
- "A voz está abafada, dá mais brilho nos agudos"
- "Salva esse ajuste de equalização para usar nos outros vídeos"

#### Antes de começar

- O projeto (`name`) e o item: `timeline.N`, `overlays.N`, `audio.voiceover.N`, `audio.narration.N`, `audio.tracks.N`, `audio.music` ou `audio.master`. A **ordem** da cadeia conta.
- O zumbido da rede é de 60 Hz no Brasil e de 50 Hz em outros países.
- O EQ por Curva aceita até 40 pontos. O filtro do EQ Gráfico e do EQ por Curva (8191 amostras) não separa bandas coladas abaixo de uns 60 Hz.
- Numa narração sintetizada a equalização pode apagar a marca d'água inaudível da voz; ela não é reaplicada (decisão de 03/11).

#### Pela IA

A IA consulta o catálogo (`audio_effects`), confere a curva com `audio_effect_response` (o ganho em dB por frequência, sem ffmpeg) e põe os efeitos com `edit_project` (operação `audio_effect`, com `"action": "preset"` para uma predefinição: `hum_60hz`, `rumble_100hz`, `telephone`...). As suas ficam em `audio_effect_presets`.

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_effect_response", "arguments": {"effect": {"type": "highpass", "frequency_hz": 80, "slope_db": 24}}, "para": "conferir a curva sem renderizar"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "highpass", "frequency_hz": 80, "slope_db": 24}}}, "para": "cortar o ronco abaixo de 80 Hz"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_effect", "action": "preset", "target": "audio.voiceover.0", "preset": "hum_60hz"}}, "para": "tirar o zumbido de 60 Hz e os harmônicos"},
  {"tool": "audio_effect_presets", "arguments": {"action": "save", "label": "Voz de celular limpa", "effects": [{"type": "highpass", "frequency_hz": 80, "slope_db": 24}]}, "para": "guardar a cadeia com um nome"},
  {"tool": "undo_edit", "arguments": {"name": "entrevista"}, "para": "desfazer"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**, bloco **Efeitos de áudio**: selecione o item, **+ Efeito** e escolha. Todo efeito de equalização mostra o **gráfico da resposta de frequência**, que se redesenha a cada ajuste.

- **EQ Gráfico:** 31 controles deslizantes (duplo clique zera um; **Zerar** zera todos).
- **EQ por Curva:** arraste os pontos; clique duas vezes no fundo para acrescentar e num ponto para tirar. Soltar grava um passo do desfazer.
- **Efeito...** no painel Áudio abre o mesmo formulário para a seleção, com **Prévia** que se refaz quando você para de mexer.
- **Salvar predefinição** (no cartão e na janela) pede um nome e guarda o efeito. Ela aparece em **Predefinições e macros**, no menu **+ Efeito**, com a lixeira para apagar, e sobrevive a reiniciar o DMaker.

#### Pela CLI

```powershell
dmaker audio effect add projects/entrevista/spec.json audio.voiceover.0 highpass --param frequency_hz=80 --param slope_db=24
dmaker audio effect preset projects/entrevista/spec.json audio.voiceover.0 hum_60hz
dmaker audio effect response highpass --param frequency_hz=80 --param slope_db=24
dmaker audio preset save "Voz de celular limpa" --effect '{"type": "highpass", "frequency_hz": 80, "slope_db": 24}'
dmaker audio preset list
```

#### Como conferir

No render pela CLI: o passa-alta de 80 Hz a 24 dB derruba o tom de 40 Hz em 24,1 dB e muda o de 1 kHz em menos de 0,1 dB; o Notch de 60 Hz derruba o tom de 60 Hz em mais de 50 dB e a voz muda menos de 0,02 dB; o EQ Gráfico com +6 dB em 3,15 kHz mede +5,6 dB na banda de um terço de oitava; o gráfico difere do som no máximo 0,1 dB nos filtros e 0,6 dB no EQ por pontos.

#### Se der errado

- **"slope_db"**: a inclinação é de 6 em 6 dB por oitava, de 6 a 48.
- **"dois pontos na mesma frequência"**: arraste um dos pontos do EQ por Curva.
- **"gains_db"**: o EQ Gráfico tem exatamente 31 ganhos, de -20 a +20 dB.
- **"não consegui ler a macro"**: o arquivo dessa predefinição em `assets/macros` foi estragado à mão; corrija o JSON (o DMaker nunca o sobrescreve sozinho, e as outras seguem funcionando).

### Tratar vários áudios com uma macro: salvar, aplicar a um item e a uma pasta
<!-- tarefa: macros-de-audio -->
Guarda uma cadeia de efeitos com nome (uma macro), põe a macro num item e a aplica a uma pasta de arquivos de áudio, num trabalho em segundo plano que retoma de onde parou.

#### Quando usar

Você trata sempre do mesmo jeito: as 8 narrações de uma série, os áudios de WhatsApp de uma pasta. É o Tools > Macros e o Apply Macro to Files do Audacity.

**Pedidos que levam a esta tarefa:**
- "Limpa todas as narrações dessa pasta do mesmo jeito e deixa em MP3"
- "Salva essa cadeia de efeitos para usar nos próximos episódios"

#### Antes de começar

- **Macro e predefinição são a mesma coisa**: uma lista de efeitos com nome, que pode levar a saída (`output`, como `{"preset": "audio/mp3"}`), só usada ao aplicar a arquivos. Num item, vira só a cadeia, editável depois.
- **Embutidas**: `clean_narration` (ronco, ruído, compressor, -16 LUFS e limitador), `clean_phone_recording` (a receita de áudio de celular), `mp3_standard` (pico a -1 dBFS, em MP3) e `ends_fade` (fades curtos nas pontas).
- **As suas** ficam uma por arquivo em `assets/macros` (todos os projetos) ou em `assets/brands/<marca>/macros` (só a marca; vale por cima da global), fora do git. O `effect-presets.json` do DMK-54 vira macros no primeiro uso e passa a `effect-presets.json.importado`, nunca apagado.
- Ao aplicar a arquivos, o original nunca muda. O formato vem de `--format` ou da macro. Só os efeitos da macro rodam, sem a normalização final da mistura.
- A retirada de estalos é lenta: 29 s para 8 s de áudio nesta máquina. Numa narração sintetizada, os efeitos podem apagar a marca d'água inaudível da voz (decisão de 03/11).

#### Pela IA

`audio_effect_presets` lista, mostra, salva (também a cadeia de um item, com `project` e `target`) e remove macros; `edit_project` (`"action": "preset"`) põe uma num item; `apply_macro` a aplica a uma pasta e devolve o `job_id` para o `job_status`. Depois de uma queda, `resume: true` pula o que já saiu.

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_effect_presets", "arguments": {"action": "show", "id": "clean_narration"}, "para": "ver a cadeia da macro embutida"},
  {"tool": "edit_project", "arguments": {"name": "episodio-12", "op": {"type": "audio_effect", "action": "preset", "target": "audio.voiceover.0", "preset": "clean_narration"}}, "para": "pôr a macro na voz gravada"},
  {"tool": "audio_effect_presets", "arguments": {"action": "save", "label": "Voz da série", "project": "episodio-12", "target": "audio.voiceover.0", "output": {"preset": "audio/mp3"}}, "para": "guardar a cadeia ajustada como macro"},
  {"tool": "apply_macro", "arguments": {"macro": "voz-da-serie", "inputs": ["D:/series/narracoes"], "out_dir": "D:/series/tratadas"}, "para": "tratar a pasta inteira"},
  {"tool": "apply_macro", "arguments": {"macro": "voz-da-serie", "inputs": ["D:/series/narracoes"], "out_dir": "D:/series/tratadas", "resume": true}, "para": "retomar depois de uma queda"}
]
```

#### Pela interface

Painel **Filtros**, bloco **Efeitos de áudio**. No menu **+ Efeito**, o grupo **Predefinições e macros** põe a cadeia da macro no item, num passo do **Desfazer**. **Salvar a cadeia como macro** pede o nome e onde vale (todos os projetos ou só a marca do projeto). Aplicar a uma pasta é só pela CLI e pelo MCP.

#### Pela CLI

```powershell
dmaker audio macro list
dmaker audio macro save "Voz da série" --from-project episodio-12 --target audio.voiceover.0 --format mp3
dmaker audio macro run clean_narration D:/series/narracoes --out D:/series/tratadas --format mp3
dmaker audio macro run clean_narration D:/series/narracoes --out D:/series/tratadas --format mp3 --resume
dmaker audio macro status D:/series/tratadas
```

O estado fica em `<saída>/.dmaker-macro`, e cada arquivo só ganha o nome final ao terminar. Sem `--resume` tudo é refeito; com ele, só o que falta, o que falhou e o que mudou. Sai com erro se algum arquivo falhou.

#### Como conferir

Com arquivos sintéticos: **Limpar narração** baixou o ruído de fundo 13,2 dB e entregou -16,0 LUFS; vinte arquivos de -31,8 a -11,3 LUFS saíram entre -16,20 e -16,00 LUFS; numa pasta de 6, a queda no quarto e o `--resume` refizeram só o 4º, o 5º e o 6º.

#### Se der errado

- **"não traz formato de saída"**: informe o formato (`--format mp3`).
- **"o original não é sobrescrito"**: escolha outra pasta de saída ou outro formato.
- **Um arquivo "falhou"**: o relatório diz o motivo e os outros seguem; corrija e use `--resume`. As subpastas da pasta de entrada não entram.
- **"é o nome de uma predefinição embutida"**: escolha outro nome.

### Analisar o áudio: estouro, nível, contraste, espectro e sons
<!-- tarefa: analisar-audio -->
Mede o som de um item ou da saída final sem mudar nada: acha o que estourou, confere se a fala se destaca da música, desenha o espectro e marca os sons e os silêncios.

#### Quando usar

Você quer saber se a voz gravada chega estourada, quanto a fala está acima da música (o critério de acessibilidade pede 20 dB), em que frequência está um zumbido ou onde ficam os silêncios de uma gravação. São as funções do menu **Analisar** do Audacity e **não mudam o som**. O Marcar Sons escreve num **grupo de marcadores com nome próprio** (`sons`); rodar de novo troca só esse grupo, e os marcadores que você criou ficam como estão.

**Pedidos que levam a esta tarefa:**
- "A voz gravada está estourando? Mostra onde"
- "A fala está pelo menos 20 dB acima da música?"
- "Qual é a frequência desse zumbido?"
- "Marca os silêncios da entrevista"

#### Antes de começar

- O projeto e **de onde vem o som**: um item como ele soa, com os efeitos e o ganho dele (`timeline.N`, `overlays.N`, `audio.voiceover.N`, `audio.narration.N`, `audio.music`, `audio.tracks.N`), a **saída final** já renderizada (`output`, o padrão) ou um arquivo solto (`file`). A narração precisa estar sintetizada.
- Os analisadores (`audio_analyzers` lista os parâmetros): `contrast`, `clipping`, `rms`, `spectrum`, `sounds`, `beats` e `samples`. `start` e `end` recortam o item, em segundos ou `marker:<texto>`.
- O limite é de uns 10 minutos de estéreo; acima disso, escolha um trecho.

#### Pela IA

Diga: "Confere se a voz gravada está estourando." A IA roda `audio_analyze` com `clipping` no item. O `qa_report` tem duas conferências próprias: **som estourado** (erro na saída final e aviso em cada item, com o instante) e **contraste entre a fala e a música** (aviso abaixo de 20 dB, com o valor e o instante do pior trecho; sem música não confere).

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_analyzers", "arguments": {}, "para": "ver os analisadores, os parâmetros e as faixas"},
  {"tool": "audio_analyze", "arguments": {"name": "entrevista", "analyzer": "clipping", "target": "audio.voiceover.0"}, "para": "achar os trechos estourados, com início e fim"},
  {"tool": "audio_analyze", "arguments": {"name": "entrevista", "analyzer": "sounds", "target": "audio.voiceover.0", "params": {"mode": "silences", "threshold_db": -35}, "group": "pausas"}, "para": "marcar os silêncios no grupo pausas"},
  {"tool": "audio_analyze", "arguments": {"name": "entrevista", "analyzer": "spectrum", "target": "audio.voiceover.0", "params": {"size": 4096}, "out": "C:/audios/espectro.csv"}, "para": "o espectro, com frequência e dB por linha"},
  {"tool": "qa_report", "arguments": {"name_or_path": "entrevista"}, "para": "conferir o clipping e o contraste entre a fala e a música"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**, bloco **Espectro de frequência**. Selecione o item na linha do tempo (sem seleção vale a saída final já renderizada) e clique em **Ver espectro**. O **cursor** acompanha o mouse e diz a frequência, a **nota musical** mais próxima (lá 4 = 440 Hz) e o nível em dB. As setas movem o cursor e **P** volta ao pico. Dá para trocar o algoritmo, a janela, o tamanho da FFT e o eixo.

#### Pela CLI

```powershell
dmaker audio analyze catalog
dmaker audio analyze run projects\entrevista\spec.json clipping --target audio.voiceover.0
dmaker audio analyze run projects\entrevista\spec.json rms --target audio.voiceover.0 --param window=1 --out C:\audios\rms.csv
dmaker audio analyze run projects\entrevista\spec.json spectrum --target audio.voiceover.0 --out C:\audios\espectro.png
dmaker audio analyze run projects\entrevista\spec.json sounds --target audio.voiceover.0 --param mode=silences --group pausas
```

`--target` aceita os itens acima ou `output` (ou `--file`, um arquivo solto). `--mark` e `--no-mark` ligam a gravação dos marcadores, `--group` dá o nome do grupo e `--out` exporta em `.csv`, `.txt`, `.png` (o gráfico do espectro) ou `.json`.

#### Como conferir

Um tom de 1 kHz tem o pico do espectro na divisão de 1 kHz. Três estouros inseridos num áudio de teste saem com início e fim certos (±1 ms). Fala a -20 dBFS sobre fundo a -45 dBFS dá 25 dB de contraste e passa; com o fundo a -30 dBFS dá 10 dB e reprova com o aviso. No `qa_report` de um vídeo com a voz estourada, o achado cita o instante em que o estouro começa.

#### Se der errado

- **"não tem saída final renderizada"**: renderize antes, ou escolha um item (`--target`) ou um arquivo (`--file`).
- **"ainda não foi sintetizada"**: a narração precisa estar pronta; renderize o projeto antes.
- **"informe o nome do grupo"**: o grupo vazio é a trilha da pessoa e nunca é trocado; dê um nome com `group`.
- **Nenhum marcador saiu**: o limiar não pegou nada; mude-o (por exemplo, -40 dB).

### Cortar os clipes no ritmo da música
<!-- tarefa: cortar-no-ritmo -->
Acha as batidas da música e anda o corte entre cada par de clipes para a batida mais perto, sem mudar a duração do vídeo.

#### Quando usar

Você quer que as trocas de imagem caiam nos tempos da música. O Achar Batidas marca as batidas (limiar sobre a energia, com distância mínima entre elas) e diz o andamento em BPM; o **cortar no ritmo** propõe, para cada fronteira entre clipes, a batida mais perto dentro de uma tolerância.

**Pedidos que levam a esta tarefa:**
- "Acha as batidas da música"
- "Corta os clipes no ritmo da música"
- "Qual é o andamento dessa música?"

#### Antes de começar

- Música no projeto (`audio.music`). A análise vale para o trecho que toca no vídeo.
- Só andam as fronteiras entre dois **clipes de vídeo** e sem transição; as outras ficam como estão, com o motivo na lista.

#### Pela IA

Diga: "Corta os clipes no ritmo da música." A IA roda `cut_on_beat`, que por padrão **só propõe** a lista (nada é gravado), e mostra quanto cada corte andaria. Com o seu sim, chama de novo com `apply: true`: a saída de um clipe e a entrada do outro andam o mesmo tanto, por aparas, e os marcadores acompanham.

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_analyze", "arguments": {"name": "clipe-musical", "analyzer": "beats", "target": "audio.music"}, "para": "marcar as batidas no grupo batidas e ver o andamento"},
  {"tool": "cut_on_beat", "arguments": {"name": "clipe-musical", "tolerance": 0.2}, "para": "propor o corte de cada fronteira na batida mais perto"},
  {"tool": "cut_on_beat", "arguments": {"name": "clipe-musical", "tolerance": 0.2, "apply": true}, "para": "andar os cortes"}
]
```

#### Pela interface

Não existe tela para isso. As batidas marcadas aparecem na trilha **MK** `batidas` da linha do tempo, e os cortes são pela IA ou pela CLI.

#### Pela CLI

```powershell
dmaker audio analyze run projects\clipe-musical\spec.json beats --target audio.music
dmaker audio analyze cut-on-beat projects\clipe-musical\spec.json --tolerance 0.2
dmaker audio analyze cut-on-beat projects\clipe-musical\spec.json --apply
```

`--group` usa as batidas de um grupo de marcadores que já existe, no lugar da análise. `--source grid` usa os tempos do andamento do projeto (`audio.tempo`) no lugar das batidas medidas: o corte cai exatamente na grade (ver "Pôr a música no andamento do projeto").

#### Como conferir

Numa faixa de 120 BPM há uma batida a cada 0,5 s (±20 ms). Depois de `--apply`, `dmaker validate` mostra a mesma duração e a lista diz quanto cada corte andou; um clipe cujo arquivo acaba antes da batida avisa que o corte parou.

#### Se der errado

- **"nenhuma batida a menos de ... s"**: aumente a `tolerance` ou baixe o limiar do Achar Batidas (`threshold_percent`).
- **"há uma transição entre os trechos"**: troque a transição por corte seco para essa fronteira andar.
- **"um trecho só"**: o cortar no ritmo precisa de pelo menos dois clipes.

---

### Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado
<!-- tarefa: musica-no-andamento -->
Dá um andamento ao projeto (BPM e compasso), mostra a régua em compassos, encaixa os cortes nos tempos, detecta o BPM de uma música ou loop e a estica, sem mudar o tom, para casar com a grade.

#### Quando usar

Você monta a trilha de um reel a partir de loops, ou quer cortar o vídeo na batida. Com o **andamento do projeto** (`audio.tempo`) a régua mostra compassos, o Snap atrai para os tempos e o agente escreve `bar:9` no lugar de contar segundos. Com o **BPM da música** (`audio.music.bpm`) ela é esticada até o andamento do projeto. Sem `audio.tempo` nada disso existe e o projeto segue como sempre.

**Pedidos que levam a esta tarefa:**
- "Define o andamento do projeto em 120 BPM"
- "Qual é o BPM dessa música?"
- "Estica esse loop de 100 BPM para o andamento do projeto"

#### Antes de começar

- Uma música no projeto (`audio.music`), de preferência um loop que começa no primeiro tempo.
- Para esticar é preciso o BPM da música: detecte-o ou informe-o. A razão entre o andamento do projeto e o da música fica entre 0,1 e 10; perto de 1 o som é melhor.

#### Pela IA

Diga: "Define o andamento em 120 BPM, detecta o BPM da música e estica ela para o projeto." A IA define o andamento (`tempo_set`), roda `audio_tempo` com `action: "detect"` e, com o seu sim (`apply: true`), grava o BPM e o primeiro tempo; depois liga o esticamento (`music_tempo_set`). Para cortar num compasso ela escreve `at: "bar:9"`. Sem andamento ela é recusada.

#### Chamadas das ferramentas

```json
[
  {"tool": "edit_project", "arguments": {"name": "reel-musical", "op": {"type": "tempo_set", "bpm": 120, "time_signature": "4/4", "offset": 0}}, "para": "dar ao projeto o andamento de 120 BPM em 4/4, com o tempo 1 em 0 s"},
  {"tool": "audio_tempo", "arguments": {"name": "reel-musical", "action": "detect", "apply": true}, "para": "medir o BPM e o primeiro tempo da música e gravá-los"},
  {"tool": "edit_project", "arguments": {"name": "reel-musical", "op": {"type": "music_tempo_set", "stretch_to_tempo": true}}, "para": "esticar a música até o andamento do projeto, sem mudar o tom"},
  {"tool": "audio_tempo", "arguments": {"name": "reel-musical", "action": "grid", "level": "bar", "start": 0, "end": 20}, "para": "listar os inícios de compasso"},
  {"tool": "edit_project", "arguments": {"name": "reel-musical", "op": {"type": "split", "index": 0, "at": "bar:3"}}, "para": "cortar o primeiro trecho exatamente no compasso 3"},
  {"tool": "cut_on_beat", "arguments": {"name": "reel-musical", "source": "grid", "tolerance": 0.2}, "para": "propor o corte de cada fronteira no tempo mais perto da grade"}
]
```

#### Pela interface

1. No bloco **Áudio** do painel Propriedades, em **Andamento do projeto**, marque **Definir o andamento (BPM e compasso)** e ajuste BPM, compasso (4/4, 3/4, 6/8...) e onde cai o tempo 1.
2. Na barra da linha do tempo, **Régua: segundos** vira **Régua: compassos** (e volta). O painel Áudio usa a mesma escolha, que fica no navegador. Sem andamento o botão fica desligado.
3. Com o **Snap** ligado, a borda de um item, um corte, um marcador, a alça de fade e o cursor caem exatamente no tempo mais perto. Com o zoom afastado só os compassos atraem, e mais afastado ainda nada atrai.
4. Em **Usar música de fundo**, **Detectar BPM** preenche **Andamento da música (BPM)** e **Primeiro tempo no arquivo (s)**, editáveis; se você ouve outro tempo, os botões com a metade e o dobro trocam o BPM.
5. Marque **Esticar para o andamento do projeto**.

#### Pela CLI

```powershell
dmaker audio tempo set projects\reel-musical\spec.json --bpm 120 --time-signature 4/4
dmaker audio tempo detect projects\reel-musical\spec.json --apply
dmaker audio tempo music projects\reel-musical\spec.json --stretch
dmaker audio tempo grid projects\reel-musical\spec.json --level bar
dmaker audio analyze cut-on-beat projects\reel-musical\spec.json --source grid
```

`dmaker audio tempo show` mostra o andamento do projeto e o da música, `clear` tira o do projeto e `music --bpm 100 --beat-offset 0.12` informa à mão o que a detecção mediria. Tudo entra no histórico (`dmaker undo`).

#### Como conferir

- Um loop de 100 BPM num projeto de 120 BPM dura 100/120 do que durava, o tom não muda (440 Hz continua 440 Hz) e as batidas caem a cada 0,5 s a menos de 15 ms da grade.
- Numa Faixa de Ritmo gerada a 90, 120 e 128 BPM a detecção erra menos de 1 BPM.

#### Se der errado

- **"precisa do andamento do projeto (audio.tempo)"**: defina o andamento com `tempo_set` antes de usar `beat:<n>`, `bar:<n>` ou `--source grid`.
- **"stretch_to_tempo precisa do andamento da música"**: detecte ou informe o `bpm` da música antes.
- **Confiança baixa**: o ritmo é irregular; informe o BPM de ouvido. Acima de uns 155 BPM a detecção prefere a metade (87 em vez de 174) e traz a outra leitura.
- **"fora do que o esticamento aceita"**: o BPM da música deve estar pela metade ou pelo dobro.
- **A música entra um pouco depois do começo**: é o atraso (menos de um tempo) que põe o primeiro tempo dela na grade. Acerte o `beat_offset`.

---

### Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura
<!-- tarefa: gerar-sons -->
Cria um som do zero (tom, varredura, ruído, tons de telefone, metrônomo, corda, tambor ou amostras de um texto), solto em arquivo ou na linha do tempo, e bipa uma palavra para censurá-la.

#### Quando usar

Bipe de censura sobre um palavrão, tom de teste para calibrar o volume, ruído rosa de fundo, metrônomo para editar no ritmo, toque de telefone num vídeo de humor, silêncio para abrir espaço numa trilha.

**Pedidos que levam a esta tarefa:**
- "Bipa a palavra 'droga' na entrevista"
- "Gera um tom de 1 kHz a -6 dB de 2 segundos para eu calibrar"
- "Põe um metrônomo a 120 BPM por 30 segundos no começo do vídeo"

#### Antes de começar

- Para **bipar**: o projeto e o item onde a palavra foi dita (`target`: `timeline.N`, `overlays.N`, `audio.voiceover.N` ou `audio.narration.N`). A palavra sai da transcrição local (Whisper, sem rede); item com mais de 15 minutos pede `search_from` e `search_to`, e palavra repetida pede `occurrence`.
- Para **gerar**: o tipo (`audio_generators` lista os nove) e os parâmetros; o que faltar fica no padrão. Sem `duration` vale a que o gerador pede, ou 1 s; o teto é de 10 minutos por som.
- O nível é o `amplitude_db` do gerador mais o `volume` do item: não se nivela contra a voz como os sons da biblioteca. O bipe nasce a -12 dBFS. Se um pedaço da palavra escapar, use `margin` (0.03).
- Numa narração sintetizada o silêncio do bipe apaga a marca d'água inaudível do trecho; ela não é reaplicada (decisão de 03/11).

#### Pela IA

A IA lista os geradores com `audio_generators`, põe o som no projeto por `edit_project` (`generated_add`, `generated_set`, `generated_remove`) e bipa com `censor_beep`. Um arquivo solto sai por `audio_generate`. `undo_edit` desfaz o bipe inteiro (silêncio e tom) de uma vez.

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_generators", "arguments": {"type": "rhythm_track"}, "para": "ver os parâmetros e as faixas de um gerador"},
  {"tool": "audio_generate", "arguments": {"generator": "tone", "params": {"frequency_hz": 1000, "amplitude_db": -6}, "duration": 2, "out": "output/tom-1khz.wav"}, "para": "um tom de teste solto, em arquivo"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "generated_add", "generator": "rhythm_track", "params": {"tempo_bpm": 120, "beats": 60}, "start": 0}}, "para": "um metrônomo de 30 s no projeto"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "censor_beep", "target": "audio.voiceover.0", "word": "droga"}}, "para": "bipar a palavra, achada na transcrição do item"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "censor_beep", "target": "audio.voiceover.0", "start": 12.4, "end": 12.9}}, "para": "bipar um intervalo conhecido, sem transcrever"},
  {"tool": "undo_edit", "arguments": {"name": "entrevista"}, "para": "desfazer o bipe"}
]
```

#### Pela interface

Interface nova, **Editor**, painel **Filtros**, bloco **Sons gerados**: **Gerar som** abre o menu por família e põe o som no cursor. Cada som é um cartão com início, duração, volume e os parâmetros do gerador, e aparece na trilha **SFX** da linha do tempo: arraste o bloco para mudar o início e a borda para mudar a duração; selecionado, aceita efeitos e Auto Duck.

Para bipar: no painel **Áudio** do item (duplo clique), selecione a palavra na onda e clique em **Bipar a seleção**. A interface não lista as palavras; `word` vale pela IA e pela CLI.

#### Pela CLI

```powershell
dmaker audio generators
dmaker audio generate tone --param frequency_hz=1000 --param amplitude_db=-6 --duration 2 --out output/tom-1khz.wav
dmaker audio generated add projects/entrevista/spec.json rhythm_track --param tempo_bpm=120 --param beats=60 --start 0
dmaker audio censor projects/entrevista/spec.json audio.voiceover.0 --word droga
dmaker undo projects/entrevista/spec.json
```

#### Como conferir

Medido no WAV: o tom de 1 kHz a -6 dBFS tem pico de -6,000 dBFS e 1000,00 Hz; o ruído rosa, -2,99 dB por oitava; o DTMF "123" é lido por Goertzel; a 120 BPM há uma batida a cada 0,500 s. No bipe, o item fica a -96,6 dBFS no intervalo da palavra, a fala em volta é idêntica à original e o Whisper não a transcreve mais.

#### Se der errado

- **"Não achei ... na transcrição"**: veja os trechos parecidos que a mensagem lista, ou diga `start` e `end`.
- **"aparece N vezes"**: diga `occurrence` (1, 2...).
- **"diga o que bipar"**: faltou `word`, `region` ou `start` e `end`.
- **"frequency_hz"** (ou outro campo fora da faixa): `audio_generators` mostra a faixa.
- **"há valores fora de -1 a 1"**: ligue `normalize` no Importar Amostras.
- **"já existe; use overwrite"**: escolha outro destino ou use `overwrite`.

---

### Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem
<!-- tarefa: gravar-microfone -->
Grava a voz pelo microfone direto numa trilha de voz gravada, sobre o vídeo e com a latência compensada, regrava um trecho sem perder o antigo, grava numa hora marcada ou só quando há som, recupera a gravação de uma aba que fechou e grava os 15 s de referência para clonar uma voz.

#### Quando usar

Uma narração de verdade (em vez da sintetizada) sobre o vídeo, regravar uma frase que saiu errada, gravar uma live ou um culto sem ficar na frente do computador, ou clonar a própria voz sem passar por arquivo.

**Pedidos que levam a esta tarefa:**
- "Quero gravar a narração do vídeo pelo microfone"
- "Regrava só essa frase, sem perder a que eu gravei"
- "Recupera a gravação que ficou aberta quando a aba fechou"

#### Antes de começar

- **A gravação é feita pelo navegador** (interface nova, Chrome, Edge ou Firefox atuais, em localhost): ele precisa da permissão do microfone. A IA e a CLI não gravam; elas recuperam o que a interface deixou no disco (`audio_recordings`) e editam os takes (`edit_project`).
- Nada sai da máquina. O som vai em pedaços de um segundo para `projects/<nome>/recordings/<id>/`, numerados: reenviar um pedaço não duplica, e fechar a aba no meio não perde o que já chegou.
- **Gravação com hora marcada e ativada por som rodam na aba**: ela precisa ficar aberta, e o computador acordado, até o fim.
- Use fone ao gravar sobre o vídeo e ao escutar o microfone: com o alto-falante o som volta ao microfone. Para **calibrar a latência** é o contrário: tire o fone, o microfone precisa ouvir o clique do alto-falante.
- Para o punch-in, o projeto precisa de uma voz gravada (`audio.voiceover`); a voz sintetizada (`audio.narration`) não tem um arquivo para regravar.

#### Pela IA

A IA não grava. Ela lista as gravações do projeto e recupera a que a aba deixou aberta com `audio_recordings` (`recover` finaliza com o que chegou e põe como voz nova, num passo do histórico), e troca o take de um trecho regravado com `voiceover_take_set`. O punch-in com uma gravação já finalizada é a operação `audio_punch`. `undo_edit` desfaz qualquer um.

#### Chamadas das ferramentas

```json
[
  {"tool": "audio_recordings", "arguments": {"name": "entrevista", "action": "list", "unfinished": true}, "para": "ver as gravações que a aba deixou abertas, com a duração que chegou"},
  {"tool": "audio_recordings", "arguments": {"name": "entrevista", "action": "recover"}, "para": "finalizar a gravação aberta com o que chegou e pô-la como voz gravada nova"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "audio_punch", "target": "audio.voiceover.0", "start": 12.0, "end": 15.0, "src": "recordings/20261104-190000-ab12/gravacao.wav", "recorded_at": 9.0, "duration": 8.0}}, "para": "regravar de 12 a 15 s com uma gravação que começou em 9 s"},
  {"tool": "edit_project", "arguments": {"name": "entrevista", "op": {"type": "voiceover_take_set", "target": "audio.voiceover.1", "take": 0}}, "para": "voltar ao take antigo do trecho regravado"},
  {"tool": "undo_edit", "arguments": {"name": "entrevista"}, "para": "desfazer a troca"}
]
```

#### Pela interface

Interface nova, **Editor**. Dois caminhos para a mesma janela **Gravar**: o botão **Gravar** do painel **Áudio** (duplo clique num item de áudio) e **Gravar narração** na barra da linha do tempo.

- **Microfone**: escolha o dispositivo, mono ou estéreo e a taxa. **Monitorar** mostra o nível sem gravar; a luz de clipping acende quando o pico chega a 0 dBFS. **Escutar o microfone pelo fone** é opcional.
- **Gravar sobre o vídeo** (ligado por padrão): a prévia toca enquanto se grava e, ao parar, a voz entra no instante certo da linha do tempo. **Calibrar a latência** mede o caminho do seu equipamento (clique tocado, gravado e achado por correlação) e guarda a correção por dispositivo no navegador.
- **Punch-in**: abra uma voz gravada no painel Áudio, selecione na onda o trecho a regravar e clique em **Gravar**. A janela já vem em **Regravar o trecho selecionado**; a pré-rolagem toca o que vem antes, a gravação para sozinha no fim do trecho, e o trecho antigo fica na lista **Takes deste trecho** do painel, onde um clique troca o que toca.
- **Gravar só quando há som**: limiar (-40 dB) e espera (1,5 s). **Gravar numa hora marcada**: início, fim ou duração.
- **Gravações interrompidas**: se a aba fechou no meio, o painel Áudio mostra **Uma gravação ficou aberta** ao abrir o projeto, com **Recuperar** e **Descartar**.
- **Gravar para clonar uma voz**: a segunda aba da janela mostra a folha de gravação, grava 15 s e clona a voz direto na biblioteca (marque que a voz é sua ou que tem a permissão do dono).

#### Pela CLI

```powershell
dmaker audio recordings list projects/entrevista/spec.json --unfinished
dmaker audio recordings recover projects/entrevista/spec.json
dmaker audio punch projects/entrevista/spec.json audio.voiceover.0 20261104-190000-ab12 --start 12 --end 15
dmaker audio take projects/entrevista/spec.json audio.voiceover.1 0
dmaker undo projects/entrevista/spec.json
```

#### Como conferir

Medido: dez minutos de pedaços mandados por um cliente que some no meio ficam no disco e a recuperação devolve a duração certa; um clique gravado sobre um da prévia cai a menos de 10 ms depois da compensação; o punch-in de 3 s troca só o trecho, sem estalo nas emendas, e o take antigo continua na lista; a gravação ativada por som deixa de fora o silêncio entre as falas.

#### Se der errado

- **"Sem acesso ao microfone"**: libere a permissão do navegador para o endereço do DMaker.
- **"Não ouvi o clique"** na calibração: tire o fone, aproxime o microfone do alto-falante e aumente o volume do computador.
- **"Sem conexão com o servidor"**: a gravação continua e os pedaços são reenviados quando o servidor volta; se a aba fechar antes, use **Recuperar**.
- **"Selecione na onda o trecho da voz gravada"**: o punch-in pede um trecho selecionado numa voz gravada.
- **"não há som gravado no trecho"**: a gravação não cobre o trecho pedido; grave de novo com a pré-rolagem.

## Tarefas de dublagem e modelos

A dublagem troca a fala de um vídeo ou áudio por outro idioma, mantendo a música e o ruído de fundo. Ela junta várias peças que também existem sozinhas: separar a voz do fundo, transcrever, traduzir com o Ollama local, clonar a voz de quem fala e sintetizar. Precisa do extra `voice`, do Ollama no ar com o modelo de tradução (`gpt-oss:20b` por padrão; `DMAKER_TRANSLATE_MODEL` troca) e de bastante paciência na CPU: conte cerca de 20 s por segundo de fala sintetizada, mais a separação (3 a 6 vezes a duração, uma vez) e a tradução (minutos). Fora do escopo: sincronia labial.

### Dublar um vídeo para outro idioma
<!-- tarefa: dublar -->
Traduz a fala de um vídeo ou áudio e a refaz, com a voz clonada de quem fala, no idioma escolhido, mantendo o fundo; você revisa a tradução antes de gerar.

#### Quando usar

Você tem um vídeo falado em português (ou outro idioma) e quer a versão em inglês, espanhol, francês... com a mesma voz. O trabalho tem dois passos, com a revisão no meio: preparar (separar, transcrever, traduzir) e gerar.

**Pedidos que levam a esta tarefa:**
- "Como dublo um vídeo para inglês?"
- "Dubla esse vídeo em espanhol com a minha voz"
- "Traduz e refaz a fala em inglês, mantendo a música"

#### Antes de começar

- O arquivo, o idioma da fala (padrão `pt`) e o idioma alvo (`en`, `es`, `fr`, `de`, `it`...).
- O **Ollama no ar** com o modelo de tradução; sem ele o erro diz como abrir.
- Termos que não se traduzem (marcas): vão em `--glossary`; as marcas do dicionário de pronúncia já são mantidas.
- Se quer a voz original por baixo, estilo voice-over (`--keep-original -18`), ou só a dublada.
- **Autorização** de quem fala: a dublagem clona a voz dela.
- Se esse arquivo e idioma já têm dublagem preparada, preparar de novo apaga as traduções revisadas: só com `overwrite`.

#### Pela IA

Diga: "Dubla `gravacao.mp4` para inglês." A IA prepara (separa voz e fundo, transcreve, traduz) e mostra a tabela de falas para você corrigir; só então gera a dublagem. Ao final entrega o vídeo dublado e a legenda `.srt` no idioma novo. O trabalho é longo: a IA acompanha o job. Se a dublagem desse arquivo e idioma já existe, `dub_prepare` recusa sozinha; só se você pedir para refazer por cima a IA pergunta (e diz o que se perde) e, com o seu sim, chama de novo com `overwrite: true`.

#### Chamadas das ferramentas

```json
[
  {"tool": "dub_prepare", "arguments": {"path": "C:/videos/gravacao.mp4", "target_language": "en", "source_language": "pt"}, "para": "separar, transcrever e traduzir; grava o projeto .dub.json"},
  {"tool": "dub_get", "arguments": {"project": "C:/videos/dublagem/gravacao.en.dub.json"}, "para": "ler as falas e a tradução para revisar"},
  {"tool": "dub_update_segment", "arguments": {"project": "C:/videos/dublagem/gravacao.en.dub.json", "segment_id": "s1", "text": "Hello, I am [[MedlyCare|Medly Care]].", "locked": true}, "para": "corrigir a tradução de uma fala e travá-la"},
  {"tool": "dub_render", "arguments": {"project": "C:/videos/dublagem/gravacao.en.dub.json", "draft": true}, "para": "gerar a dublagem em rascunho"}
]
```

#### Pela interface

Interface nova, **Dublagem**: escolha o **Arquivo** (um vídeo ou áudio do projeto aberto, ou **Enviar um arquivo...**), o **Idioma da fala** e **Dublar para**, o **Modo de voz** e, se quiser, **Quantas pessoas falam**, **Voz da biblioteca**, **Voz original por baixo (dB)**, **Quando a fala não cabe** e **Termos que não se traduzem**. **Preparar (transcrever e traduzir)** mostra a etapa e o tempo e tem o botão **Parar**; no fim aparece o cartão **Falas**, uma tabela com o tempo, o original e a tradução. Corrija o texto e marque **Travar** nas falas que não devem mudar. O aviso **Alterações não salvas** some depois de **Salvar traduções**; **Traduzir de novo as destravadas** pede confirmação e refaz só as falas sem a trava. Para continuar uma dublagem já preparada, escolha-a em **Abrir uma dublagem já preparada** e clique em **Abrir projeto**. Se você clicar em **Preparar** para um arquivo e idioma que já têm dublagem, a tela pergunta "Preparar a dublagem de novo?" e avisa que as traduções revisadas e as falas travadas se perdem: **Manter a dublagem** não muda nada, e **Preparar de novo** prepara por cima. **Gerar dublagem** salva a tabela antes e mostra "Sintetizando a fala i de n"; **Rascunho** (8 passos de síntese, metade do tempo) vale para ela e para as trilhas. Depois de gerar, cada fala mostra como coube (cabe, avança na pausa, comprimida, vídeo esticado, não coube) e a marca "nova" quando foi sintetizada agora. No cartão **Dublagem pronta**, **Ouvir original** e **Ouvir dublado** tocam os dois do começo, um de cada vez; **Baixar o vídeo dublado** e **Baixar a legenda (.srt)** salvam os arquivos, e **Usar no projeto** troca o arquivo original pelo dublado nos trechos do projeto aberto e salva (para uma dublagem reaberta, ele acha no projeto aberto o arquivo que foi dublado). A tabela, o resultado e o que você preencheu ficam guardados ao trocar de tela. Na interface clássica é a aba **Voz**, seção **Dublar**, com os mesmos campos: **Preparar** mostra a tabela (e, se a dublagem já existe, abre a janela de confirmação do navegador com o mesmo aviso), **Gerar dublagem** o progresso "fala i de n", e **Ouvir o original** e **Ouvir o dublado** comparam.

![Seção Dublar da interface clássica](img/classica-dublar.png)

#### Pela CLI

```powershell
dmaker dub prepare gravacao.mp4 --to en --from pt
dmaker dub render output\dublagem\gravacao.en.dub.json --draft
```

Com o projeto já existente, `dub prepare` e `dub run` recusam; `--overwrite` prepara por cima.

Para fazer os dois passos de uma vez, sem revisar: `dmaker dub gravacao.mp4 --to en`. O projeto `output\dublagem\gravacao.en.dub.json` é um JSON editável: corrija o campo `text` de cada fala à mão, ou use `dmaker dub retranslate <projeto>` para traduzir de novo só as falas sem a trava (`locked`). A tradução aceita `[[termo|pronúncia]]`.

O vídeo sai em `output\dublagem\<nome>.<idioma>.<ext>` com a legenda `.srt`. `--draft` usa 8 passos de síntese (metade do tempo, mais áspero); `--steps 32` é o máximo.

#### Como conferir

Ouça o vídeo dublado e leia o `.srt`. Cada fala tem um `status` no relatório (`fits`, `advances`, `squeezed`, `stretched`, `overflow`, `empty`); o resultado traz `warnings` pedindo uma tradução mais curta onde o fim da fala foi cortado. Corrigir uma tradução e gerar de novo só ressintetiza aquela fala (o cache é por texto, voz, idioma, duração e passos).

#### Se der errado

- **"Ollama não está rodando"**: abra o aplicativo ou `ollama serve`, e baixe o modelo (`ollama pull gpt-oss:20b`).
- **"Já existe uma dublagem preparada"**: continue por ela (`dub render <projeto>`), ou refaça com `--overwrite` (`overwrite: true` no `dub_prepare`) e perca as traduções revisadas.
- **A fala traduzida não cabe**: encurte a tradução da fala, ou use o modo que estica o vídeo (tarefa "Dublar esticando o vídeo onde a fala não cabe").
- **Duas pessoas, uma voz só**: veja "Dublar com mais de uma pessoa falando".
- **Muito lento**: use `--draft` para conferir e a versão final só no fim.
- **Quero parar no meio**: na interface nova, **Parar** pede ao servidor que pare na próxima etapa ou fala (a separação da voz em andamento termina antes de parar); o que já foi sintetizado fica em cache e a dublagem preparada não se perde. A CLI e a clássica não têm esse botão.

### Dublar com mais de uma pessoa falando
<!-- tarefa: dublar-varias-pessoas -->
Descobre quem fala em cada trecho e dubla cada pessoa com a sua própria voz clonada.

#### Quando usar

O vídeo é uma conversa ou entrevista com duas ou mais pessoas. O modo `per_speaker` (padrão) separa os falantes por diarização local, sem conta nem token, e monta um clone por pessoa a partir do melhor trecho de 3 a 15 s só com a fala dela.

**Pedidos que levam a esta tarefa:**
- "Dubla essa entrevista com duas vozes diferentes"
- "A segunda pessoa está com a voz da primeira, corrige"

#### Antes de começar

- Quantas pessoas falam, se você souber (`--speakers N` força o número; sem isso o áudio decide).
- A **autorização** de cada pessoa para clonar a voz.
- Os modelos de diarização baixam na primeira vez (cerca de 34 MB). `DMAKER_DIARIZATION=off` desliga a separação.

#### Pela IA

Diga: "Dubla `entrevista.mp4` para inglês; são duas pessoas." A IA prepara com 2 falantes, mostra quem fala cada trecho e troca o falante das falas que ficaram erradas ("Falante 2"); só aquela fala é sintetizada de novo.

#### Chamadas das ferramentas

```json
[
  {"tool": "dub_prepare", "arguments": {"path": "C:/videos/entrevista.mp4", "target_language": "en", "speaker_mode": "per_speaker", "num_speakers": 2}, "para": "preparar separando as duas pessoas"},
  {"tool": "dub_get", "arguments": {"project": "C:/videos/dublagem/entrevista.en.dub.json"}, "para": "ver o falante de cada fala"},
  {"tool": "dub_update_segment", "arguments": {"project": "C:/videos/dublagem/entrevista.en.dub.json", "segment_id": "s4", "speaker": "Falante 2"}, "para": "corrigir quem fala uma fala"},
  {"tool": "dub_render", "arguments": {"project": "C:/videos/dublagem/entrevista.en.dub.json", "draft": true}, "para": "gerar a dublagem"}
]
```

#### Pela interface

Interface nova, **Dublagem**: deixe o **Modo de voz** em "Uma voz clonada por pessoa" e ponha o número em **Quantas pessoas falam**; na tabela de falas, a coluna **Falante** (que aparece com duas ou mais pessoas) é editável: troque o falante da fala que ficou errada, **Salvar traduções** e **Gerar dublagem** (só aquela fala é refeita). Na interface clássica é a aba **Voz**, seção **Dublar**, com a coluna **falante**.

#### Pela CLI

```powershell
dmaker dub prepare entrevista.mp4 --to en --speakers 2
dmaker dub render output\dublagem\entrevista.en.dub.json --draft
```

`--speaker per_segment` clona a voz em volta de cada fala (uma aproximação para vários falantes) e `--speaker single` usa um clone só para o arquivo. Com uma pessoa só, `per_speaker` vale como `single`.

#### Como conferir

A tabela de falas mostra o falante de cada uma; ouça os trechos de troca de pessoa. A diarização roda em cerca de 0,3 vez a duração do áudio.

#### Se der errado

- **Duas pessoas viraram uma**: force com `--speakers 2`.
- **Uma fala está com a voz errada**: troque o falante dela (`dub_update_segment`, `speaker`).
- **Sem o pacote de diarização**: instale o extra `voice`; sem ele, o padrão volta a `per_segment`.

### Dublar esticando o vídeo onde a fala não cabe
<!-- tarefa: dublar-esticar -->
Quando a tradução é mais longa que a fala original, estica o vídeo só naquele trecho em vez de acelerar ou cortar a voz.

#### Quando usar

O inglês (ou outro idioma) saiu mais comprido e a voz acelerada ficou corrida. Há três modos de encaixe: `voz` (padrão: acelera a voz até 1,25x e corta o excesso), `video` (a voz fica natural e o vídeo estica naquela janela, até 1,3x, sem interpolar quadros) e `misto` (a voz acelera até 1,15x e o vídeo estica no que faltar).

**Pedidos que levam a esta tarefa:**
- "A dublagem ficou corrida; estica o vídeo onde precisar"
- "Dubla sem acelerar a voz"

#### Antes de começar

- Aceitar que o arquivo final fique **mais longo** que o original, e que a imagem seja recodificada (x264, CRF 18) nos trechos esticados.

#### Pela IA

Diga: "Dubla `gravacao.mp4` para inglês sem acelerar a voz, esticando o vídeo." A IA usa `fit_mode: "video"`. O resultado diz quais falas esticaram, o fator e quantos segundos a mais.

#### Chamadas das ferramentas

```json
[
  {"tool": "dub_prepare", "arguments": {"path": "C:/videos/gravacao.mp4", "target_language": "en", "fit_mode": "video"}, "para": "preparar já com o encaixe que estica o vídeo"},
  {"tool": "dub_render", "arguments": {"project": "C:/videos/dublagem/gravacao.en.dub.json", "fit_mode": "misto", "draft": true}, "para": "gerar escolhendo outro modo só desta geração"}
]
```

#### Pela interface

Interface nova, **Dublagem**: o campo **Quando a fala não cabe** escolhe entre acelerar a voz, esticar o vídeo ou os dois; ele é salvo junto com as traduções, e a tabela mostra a situação de cada fala depois de gerar. Na interface clássica é o mesmo campo, na aba **Voz**, seção **Dublar**.

#### Pela CLI

```powershell
dmaker dub prepare gravacao.mp4 --to en --fit video
dmaker dub render output\dublagem\gravacao.en.dub.json --fit misto --draft
```

#### Como conferir

Só a fala que não coube estica; o fundo e a voz original atenuada acompanham o vídeo (mesmo tom) e a legenda `.srt` cai nos tempos novos. O resultado traz `output_seconds` (a duração nova) e `stretched`. Passou de 1,3x: o fim da fala é cortado e há um aviso. Em áudio sem imagem, o modo vale como `voz`.

#### Se der errado

- **A duração mudou e não esperava**: é o efeito do modo `video`; use `voz` para manter a duração.
- **Aviso de fala cortada**: encurte a tradução daquela fala e gere de novo.

### Exportar as trilhas separadas da dublagem
<!-- tarefa: dublar-trilhas -->
Exporta a voz dublada, o fundo e a voz original em arquivos separados, para refazer a mixagem em outro editor (Premiere, DaVinci, CapCut).

#### Quando usar

Você quer controlar o volume da voz e do fundo por conta própria, ou usar a dublagem num editor que não é o DMaker.

**Pedidos que levam a esta tarefa:**
- "Me dá a voz dublada e o fundo em arquivos separados"
- "Exporta os stems da dublagem"

#### Antes de começar

- O projeto `.dub.json` já preparado (tarefa "Dublar um vídeo para outro idioma"). As falas vêm do cache; as que faltarem são sintetizadas.

#### Pela IA

Diga: "Exporta as trilhas separadas da dublagem de `gravacao.en.dub.json`, em um zip." A IA gera os três arquivos.

#### Chamadas das ferramentas

```json
[
  {"tool": "dub_stems", "arguments": {"project": "C:/videos/dublagem/gravacao.en.dub.json", "make_zip": true}, "para": "exportar voz dublada, fundo e voz original"}
]
```

#### Pela interface

Interface nova, **Dublagem**, ao lado de **Gerar dublagem**: **Baixar trilhas** salva a tabela, gera as trilhas (as falas já sintetizadas vêm do cache) e baixa um `.zip` com os três arquivos; o resumo diz os arquivos e a duração. Na interface clássica é o mesmo botão, na aba **Voz**, seção **Dublar**.

#### Pela CLI

```powershell
dmaker dub stems output\dublagem\gravacao.en.dub.json --zip
dmaker dub render output\dublagem\gravacao.en.dub.json --stems --zip
```

#### Como conferir

Sai uma pasta `output\dublagem\<nome>.<idioma>.trilhas` com `voz-dublada.wav` (só as falas dubladas, nas posições do vídeo), `fundo.wav` e `voz-original.wav` (isolada, sem atenuar). São WAV de 16 bits, 48 kHz, estéreo, com a duração exata do vídeo e alinhados no zero, sem normalização nem limitador: somando a voz dublada e o fundo você reproduz a mixagem antes do acabamento.

#### Se der errado

- **Faltam falas**: o projeto não foi gerado antes; rode `dub render`, ou deixe o `stems` sintetizar o que falta.
- **Duração diferente do original**: o vídeo foi esticado (modo `video` ou `misto`); as trilhas seguem o vídeo esticado.

### Ver, baixar e apagar os modelos de IA
<!-- tarefa: modelos -->
Mostra cada modelo de IA que o DMaker baixa (tamanho no disco, licença, para que serve), baixa antes de precisar, apaga o que não usa e limpa as sobras.

#### Quando usar

O disco está enchendo, você vai trabalhar sem internet e quer baixar tudo antes, ou quer saber a licença de cada modelo. Os modelos baixam sozinhos na primeira vez que uma função precisa deles.

**Pedidos que levam a esta tarefa:**
- "Quanto espaço os modelos ocupam?"
- "Baixa o modelo de voz antes de eu ficar sem internet"
- "Apaga os modelos que eu não uso"

#### Antes de começar

- Confira o espaço livre do disco antes de baixar os grandes (o OmniVoice tem cerca de 3 GB).
- Apagar um modelo desliga as funções que dependem dele; o aviso diz quais. Perguntar antes de apagar.

#### Pela IA

Diga: "Lista os modelos e baixa o OmniVoice." A IA lista, baixa em segundo plano e acompanha. Para apagar, ela só age com a sua confirmação explícita (`confirm`).

#### Chamadas das ferramentas

```json
[
  {"tool": "models", "arguments": {"action": "list"}, "para": "ver estado, tamanho, licença e uso de cada modelo"},
  {"tool": "models", "arguments": {"action": "download", "model_id": "omnivoice"}, "para": "baixar um modelo em segundo plano"},
  {"tool": "models", "arguments": {"action": "remove", "model_id": "kokoro-int8", "confirm": true}, "para": "apagar um modelo (só com a confirmação do usuário)"}
]
```

#### Pela interface

Interface nova, **Modelos**: a tabela mostra o **Modelo** (o nome, para que serve e quais funções dependem dele), o **Estado** (**baixado**, **incompleto** ou **não baixado**), **No disco** (o tamanho medido; de um modelo que não foi baixado, quanto ele vai ocupar) e a **Licença**. No alto, a pasta e o resumo do disco (o que os modelos ocupam, o espaço livre e o tamanho das sobras); **Medir de novo** refaz a medida.

- **Baixar** (com o tamanho, como em **Baixar (3,04 GB)**) ou **Continuar download**, para um modelo que ficou pela metade: o download roda em segundo plano e a linha do modelo mostra a etapa, a porcentagem e o tempo decorrido; os botões dele esperam, e os dos outros modelos continuam livres. Quando termina, o estado vira **baixado** e aparece o aviso **Modelo baixado**. O download não tem botão de parar; se a conexão cair ou você fechar o DMaker, o modelo fica **incompleto** e **Continuar download** retoma de onde parou.
- **Apagar**: abre o aviso do servidor, "Vai apagar tal modelo e liberar tantos GB", com as funções que deixam de funcionar até o modelo ser baixado de novo e as pastas que saem. Só apaga depois de **Apagar** no aviso; **Cancelar** não mexe em nada.
- **Sobras**: se houver arquivos ou pastas em `cache/models` que nenhum modelo do DMaker usa, aparece o cartão **Sobras** com a lista, o total e **Apagar sobras**. O aviso lista os itens e pede para você conferir se algum é seu. Enquanto um modelo baixa, **Apagar sobras** fica desligado.

![Tela Modelos da interface nova](img/ui-modelos.png)

Na interface clássica, aba **Modelos**, é a mesma tabela, com os mesmos botões **Baixar**, **Apagar**, **Medir de novo** e **Apagar sobras**.

![Aba Modelos da interface clássica](img/classica-modelos.png)

#### Pela CLI

```powershell
dmaker models list
dmaker models download omnivoice
dmaker models remove kokoro-int8
dmaker models prune
```

`remove` e `prune` perguntam antes (`--yes` pula a pergunta). Os modelos: `omnivoice`, `kokoro-fp32`, `kokoro-int8`, `demucs-htdemucs`, `audioseal`, `diarization-sherpa`, `openvoice-v2`, `rvm-resnet50`, `rvm-mobilenetv3` e os `whisper-*` (tiny a large-v3).

#### Como conferir

`dmaker models list` mostra o estado (`instalado`, `parcial` ou `ausente`) e o tamanho medido em disco; um modelo `parcial` ficou pela metade e `download` completa. Na interface nova, é a coluna **Estado** da tela **Modelos**: **baixado**, **incompleto** (o mesmo que `parcial`) ou **não baixado** (`ausente`). Os modelos ficam em `cache/models`.

#### Se der errado

- **Download parou**: rode `download` de novo, que retoma e confere que ficou inteiro (hash). Na interface nova, o motivo aparece em vermelho na linha do modelo; clique em **Continuar download**.
- **Uma função parou de funcionar**: apagou o modelo dela; baixe de novo.
- **Sobrou pasta em `cache/models`**: é sobra de um modelo antigo; `prune` apaga. Na interface nova, é o cartão **Sobras**, com **Apagar sobras**.
- **Apagar sobras está desligado ou o servidor recusa**: há um download em andamento; espere terminar.

---

## Marca MedlyCare

Com `"brand": "medlycare"` na spec, as cores, a fonte e os logos vêm do tema sozinhos. A paleta é teal escuro `#0C535A` (cor primária), verde `#75B9A2` (destaque) e menta `#B2E1CF`, sempre em Poppins; os logos (lockup horizontal, símbolo, versões clara e escura) ficam em `assets/brands/medlycare/`. Sobre um cartão ou um fundo `brand`, o texto muda de cor sozinho (cor da marca em fundo claro, branco em fundo escuro). O vocabulário e as substituições das legendas da marca (nomes que o Whisper costuma errar) já vêm prontos e se somam ao do projeto.

Regras que valem para exemplos, modelos e mensagens:

- **Nunca travessão nem meia-risca** em texto na tela: use vírgula, ponto ou dois-pontos. `dmaker validate` avisa quando encontra um.
- **CTA sempre `medlycare.com.br`**; a oferta atual é teste grátis de 3 meses, sem cartão.
- Tom: abre pela dor do profissional, frases curtas, sem superlativo vazio, sem prometer o que o produto não faz. Só se anuncia o que já está em produção.
- Ritmo de um reel de produto (15 a 30 s): cartão de abertura com a dor (3 s), de 2 a 4 telas do produto em reenquadramento `brand` com legenda de seção (3 a 4 s cada) e cartão escuro de CTA (4 s), com o gancho nos 3 primeiros segundos.

As regras completas de comunicação ficam na skill `medlycare-marketing`; este manual cobre só o que se aplica dentro da spec. Para corrigir um nome que o tema ainda não conhece, use `captions.vocabulary` e `captions.replacements` do projeto, em vez de mexer no `brand.json`.

---

## O que entrou nesta versão

Esta seção reúne o que mudou para quem usa desde a versão anterior (v1). Cada linha aponta a tarefa que ensina a usar.

| Chamado | O que você ganhou | Onde está |
| --- | --- | --- |
| DMK-81 | A descrição da imagem é traduzida para o inglês antes de gerar, por um modelo local do Ollama (`gemma3:4b`, 3,4 GB, opcional: `ollama pull gemma3:4b`, que sai da memória logo depois de responder), porque o gerador erra detalhes como a cor do cabelo em português: a tradução fica guardada, aparece na tela **Personas** num campo em inglês que dá para editar (**Traduzir**), na CLI (`--no-translate`, `--english`) e no MCP (`english`, `translate`), o PNG guarda `description_en` e `translator`, sem o Ollama a imagem sai com o texto em português e um aviso, e o `dmaker doctor` ganha a linha da tradução | "Gerar uma imagem a partir de uma descrição" |
| DMK-80 | Gerar imagens a partir de uma descrição, no computador e sem internet (FLUX.2 klein 4B, Apache-2.0, no vídeo integrado Intel): `dmaker image generate`, a ferramenta `generate_image`, o extra `imagem` e `dmaker models download gerador-imagem`; no formato do vídeo (9:16, 1:1, 4:5, 16:9), com o molde do retrato da persona realista, cache por conteúdo e a marca de IA nos metadados do PNG; na tela **Personas**, **Ou gere a foto pela descrição** (estimativa, progresso, miniaturas e a escolhida vira a foto) | "Gerar uma imagem a partir de uma descrição", "Fazer uma persona falar no vídeo" |
| DMK-74 | Persona realista: uma foto e a fala viram um vídeo da pessoa falando, em tela cheia ou recortada no canto (`rounded`, `circle`), sem placa NVIDIA e sem internet; cadastro pela tela Personas (envio da foto, miniatura, estimativa do tempo antes da prévia), pela CLI (`--photo`) e pelo MCP (`photo`); aviso do tempo e da memória no começo do render. | [Fazer uma persona falar no vídeo](#fazer-uma-persona-falar-no-vídeo) |
| DMK-71 | Instaladores para Windows e Linux (pacote com Python, FFmpeg, Chromium, Ollama e os modelos, que instala e funciona sem internet), atualizar por cima sem perder os dados, desinstalar, o aviso de uso não comercial do OmniVoice (CC BY-NC) e `dmaker release build` e `dmaker release publish` para quem lança a versão | "Instalar pelo instalador (Windows e Linux)" |
| DMK-24 | Infográficos animados prontos (`contador`, `barra`, `linha`, `imagem`, `etiqueta`, `grifo`, `emoji`), com a marca por variáveis, esquema de parâmetros validado no projeto, o atalho `infographic` na composição em HTML, `dmaker infographics`, `list_infographics`, `add_infographic` e a tela **Infográficos**; o modelo `explicativo` aceita um infográfico por assunto | "Pôr um infográfico animado no vídeo" |
| DMK-26 | Animação em HTML sobre o vídeo (`type: "html"`): HTML, CSS e JavaScript, com three.js e Lottie, desenhados quadro a quadro com fundo transparente; `dmaker html frame`, `render_html_frame`, `add_html_overlay` e `dmaker setup --html` | "Pôr uma animação em HTML sobre o vídeo" |
| DMK-28 | Texto atrás da pessoa (`layer: "behind-person"`): o título grande passa entre a parede e quem fala, recortando a pessoa só enquanto o texto aparece | "Pôr o texto atrás da pessoa" |
| DMK-34 | Audiograma: a onda ou as barras de um áudio animadas no ritmo dele, com capa num círculo e legenda; `audio.voiceover` e o modelo `audiograma` | "Fazer um audiograma de um áudio" |
| DMK-23 | Vídeo explicativo: o rosto num quadro embaixo, a imagem de cada assunto em cima, o fundo trocando a cada assunto; regiões nomeadas (`regions`) na spec | "Fazer um vídeo explicativo" |
| DMK-25 | Efeitos sonoros (whoosh, pop, clique, riser, impacto) em `audio.sfx` e na entrada de textos, imagens e transições; `dmaker sfx list` | "Pôr efeitos sonoros num instante do vídeo" |
| DMK-27 | Cortar pausas, vícios e frases repetidas de uma gravação falada (`dmaker autocut`, botão **Cortar gravação**), com a lista do que saiu e **Desfazer** | "Cortar as pausas de uma gravação falada" |
| DMK-29 | Transições de movimento (`crosszoom`, `whippan`, `blurslide`, `filmburn`, `lightleak`), curva de tempo (`linear`, `ease`, `spring`) e a tela **Transições** | "Escolher a transição entre os trechos" |
| DMK-30 | Looks prontos por nome (`cinema`, `quente`, `frio`, `pb-contraste`, `vintage`) e efeitos de acabamento (`grain`, `glow`, `aberration`, `light_leak`); a tela **Looks** | "Dar um acabamento de cinema ao vídeo" |
| DMK-31 | Arrastar e redimensionar no quadro do editor: o corpo da caixa move, as alças mudam o tamanho (a largura da quebra no texto, os cantos na imagem e no picture-in-picture, bordas e cantos na composição HTML), um ímã segura no centro, nas bordas e nas margens da zona segura (Alt desliga), o projeto é gravado ao soltar, com aviso de zona segura e da saída de uma região; o botão **Ver o quadro real** mostra o quadro do cursor como o render o desenha; arrastar e aparar na linha do tempo também grava, e a composição HTML arrasta como os outros blocos | "Usando pela interface gráfica" |
| DMK-32 | Lote: um vídeo por linha de uma planilha, com validação, pausa e retomada; a tela **Lote** | "Fazer vários vídeos de uma planilha" |
| DMK-33 | Legenda em caixa arredondada (`captions.style.mode: "rounded"`) e `box_shape: "rounded"` nos textos | "Deixar a legenda em caixa arredondada" |
| DMK-37 | A linha do tempo da interface clássica passou a tocar o som da mesa e das faixas externas, fatiado pelos cortes como no render | "Usando pela interface gráfica" |
| DMK-35 | Agente local por conversa, sem internet: kits de ferramentas e triagem, manual curto por kit, receitas do servidor MCP, confirmação antes do que é longo ou difícil de desfazer, segundo motor (servidor compatível com a OpenAI), `dmaker doctor --offline`, a tela **Agente** e a bateria `dmaker agent eval` | "Usando com LLM local (Ollama)" |
| DMK-36 | Este manual, organizado por tarefa, com a versão para IA local (`docs/ia`), a busca `search_manual`, o `dmaker ajuda` e a exportação em PDF e HTML | "Usando com LLM local (Ollama)" |
| DMK-38 | A interface nova passa a fazer tudo o que a clássica faz: na **Voz**, a aba **Vozes** com a biblioteca (**Ouvir**, **Usar**, **Remover**, filtro por marca) e a **Nova voz** (**Clonar** por arquivo ou microfone e **Desenhar**), a **Narração** com prévia ao vivo, **Parar**, histórico e **Inserir no projeto aberto** (na posição do cursor do editor), a **Pronúncia**, mais **Isolar voz**, **Corrigir fala** e **Trocar voz**; o **Editor** com o formulário da spec, a aba **JSON** que também conserta spec inválida, as **Legendas** editáveis, o **Preview** com QA do arquivo escolhido, **Salvar** com `Ctrl+S`, **Desfazer** e **Refazer**, o player e a linha do tempo (com trilhas, arrastar, aparar, formas de onda e a lista de atalhos que dá para trocar), os painéis **Filtros** e **Mídia** (os campos de cada item e arquivos arrastados para a linha do tempo) e o **layout de tela** (os seis embutidos, salvar, excluir, restaurar, trocar painéis arrastando o título e redimensionar pelos divisores); a **Dublagem** (preparar, revisar as falas, gerar, comparar, baixar as trilhas e usar no projeto, com botão de parar); os **Modelos** (a tabela com estado, tamanho e licença, baixar com andamento, apagar com o aviso do servidor e as sobras); e a **Fila** de narrações. Um render disparado pela CLI ou pelo MCP abre sozinho o projeto na interface, e o aviso de fim de job só leva às **Saídas** quando gerou vídeo | "Ver, baixar e apagar os modelos de IA", "Narrar um roteiro com a minha voz", "Ensinar o DMaker a pronunciar um nome", "Pôr a narração dentro de um vídeo", "Clonar uma voz", "Criar uma voz descrevendo como ela soa", "Dublar um vídeo para outro idioma", "Usando pela interface gráfica" |
| DMK-39 | A tela **Agente** vira um chat com o modelo local, sem internet: conversas salvas (abrir, renomear, apagar), modo **Operar o DMaker** ou **Conversa livre**, escolha do modelo (com o aviso de memória) e do esforço do raciocínio, resposta chegando ao vivo com o raciocínio recolhido e o botão **Parar**, anexos (imagem, vídeo, áudio, planilha e documento, inclusive PDF, por **Anexar**, arrastar ou colar) e o painel **Avançado** (contexto, temperatura, semente e **Descarregar** o modelo da memória). Para ler PDF, `pip install -e ".[agente]"` | "Usando com LLM local (Ollama)" |
| DMK-40 | O agente só pergunta se pode refazer um corte quando o projeto já existe (e diz o nome dele), e passa a perguntar antes de gravar por cima de um arquivo no lugar padrão da narração, da correção de fala, da troca de voz e do isolamento da voz | "Usando com LLM local (Ollama)" |
| DMK-41 | Capítulos narrados e dublagens com centenas de falas montam sem o erro de linha de comando longa do Windows: as falas são juntas em blocos, e o andamento mostra "bloco 3 de 19"; até 64 falas nada muda | "Narrar um roteiro com a minha voz", "Dublar um vídeo para outro idioma" |
| DMK-42 | Tela estreita: abaixo de 768 px a barra lateral da interface nova vira uma gaveta (fechada ao começar, abre pelo botão de menu, fecha ao navegar, com Esc ou com um toque fora) e nenhuma tela rola para o lado | "Usando pela interface gráfica" |
| DMK-43 | Preparar de novo uma dublagem que já existe pede confirmação: a CLI recusa sem `--overwrite` (`dub prepare` e `dub run`), a API responde 409 antes de começar, a interface nova e a clássica perguntam o que se perde, o `dub_prepare` ganha `overwrite` e o agente só refaz com esse parâmetro e o seu sim. O agente também pergunta antes de gravar por cima do vídeo dublado e das trilhas no lugar padrão, inclusive no rascunho | "Dublar um vídeo para outro idioma", "Usando com LLM local (Ollama)" |
| DMK-44 | No modo **Operar** da tela **Agente**, a imagem anexada também é arquivo de trabalho: o agente a usa no vídeo pelo caminho dela (`Arquivo anexado: <caminho>`), mesmo com um modelo que não enxerga, que só recebe um aviso em vez de ser barrado; na **Conversa livre** nada muda | "Usando com LLM local (Ollama)" |
| DMK-45 | A caixa de fundo dos textos (`box`, o padrão do `cta` e do `lower-third`) abraça a linha com a margem configurada, igual dos dois lados, e a linha só quebra na largura permitida; um projeto já aprovado, renderizado de novo, sai com a caixa mais justa e a linha mais longa. A conferência (QA) do cartão passou a medir a largura que o cartão desenha | "Deixar a legenda em caixa arredondada" |
| DMK-46 | Sons por assunto no vídeo explicativo: cada assunto aceita `sons` (uma lista de `{som, em, volume}` com os efeitos da biblioteca, `em` em segundos desde o começo do assunto), e o modelo os põe em `audio.sfx` no tempo do vídeo, com o som de entrada e um som no meio do assunto (o `ding` do contador); nome de som que não existe e `em` fora do assunto dão erro claro; `build_explainer_video` aceita o mesmo campo | "Fazer um vídeo explicativo" |
| DMK-47 | O ducking dá o mesmo resultado em todo render: o mesmo projeto com música e ducking, renderizado de novo, sai com o mesmo áudio do começo ao fim (antes os últimos 0,15 s variavam de um render para outro); um projeto já renderizado muda só nesse fim, e só onde o render antigo tinha perdido o final da música | "Pôr a narração dentro de um vídeo" |
| DMK-48 | O DMaker e o servidor MCP funcionam com o clone em qualquer pasta e em qualquer máquina (o `.mcp.json` não cita mais caminho nenhum e usa o `.venv` da pasta aberta); `dmaker --version` mostra a versão (`dmaker 2.0.0`); os modelos `casamento-pascom`, `pessoal-vlog-reel` e `reel-medlycare-depoimento` passam a pedir o arquivo de música, que não tem mais padrão | "MCP em outras ferramentas" e "Criar um projeto a partir de um modelo pronto" |
| DMK-51 | Edição de áudio: qualquer item de áudio (o som do clipe, a voz gravada, a narração, a música, uma faixa externa, o áudio de um PiP) ou o master recebe uma cadeia ordenada de efeitos (`effects`, `audio.master_effects`) com intervalo opcional e botão de ligar e desligar: Amplificar (com a opção de não clipar), Normalizar, Inverter, Reverter e Repetir; o catálogo `audio_effects`, a operação `audio_effect` do `edit_project`, `dmaker audio effects` e `dmaker audio effect`, o bloco **Efeitos de áudio** do painel Filtros e a trilha **VO** da linha do tempo | "Aplicar efeitos de áudio em um item ou no master" |
| DMK-59 | Trilha de marcadores: `markers` na spec (instante ou região, com texto, cor e grupo), a trilha **MK** no editor (**M** cria no cursor, arrastar, duplo clique para renomear, vírgula e ponto para pular, tudo no **Desfazer**), importar e exportar o `.txt` de rótulos do Audacity (a ida e volta devolve o mesmo arquivo), marcadores regulares (a cada N segundos ou em N partes), `"at": "marker:texto"` no `edit_project` e marcadores que acompanham cortes e aparas (o que estava no trecho cortado some, com aviso); `dmaker markers`, `markers_import`, `markers_export` e `markers_regular` | "Marcar instantes e trechos com marcadores" |
| DMK-64 | Projeto só de áudio e exportação: o `output.preset` pode ser `audio/wav`, `audio/mp3`, `audio/flac`, `audio/ogg`, `audio/opus`, `audio/m4a` ou `audio/aiff` (a `timeline` pode ficar vazia e a duração vem da voz, da narração e da música), com taxa de amostragem, canais, profundidade e taxa de bits (CBR, VBR, ABR), etiquetas do arquivo (`output.metadata`, com modelo por marca) e os alvos de loudness redes (-14), podcast (-16) e broadcast (-23); exportação por região de marcador (com pausas), por trilha (os stems, que somados reproduzem a mixagem) ou só um trecho; importar áudio bruto; o modelo `podcast`; `dmaker audio export`, `dmaker audio import-raw`, `dmaker audio presets`, `audio_export`, `audio_presets` e `import_raw_audio`; botão **Exportar áudio** e a trilha **VO** na interface | "Exportar o áudio de um projeto em WAV, MP3, FLAC e outros formatos", "Dividir um áudio em vários arquivos", "Importar áudio bruto" e "Fazer um episódio de podcast" |
| DMK-62 | Editor de onda na interface nova: o painel **Áudio** (duplo clique num item de áudio da linha do tempo) abre a onda do item como ele soa, do áudio inteiro até a amostra (uma hora de áudio abre em segundos), com seleção, envelope e desenho de amostras, tocar a seleção em loop, scrub, velocidade, prévia do corte e medidor de nível, a janela de efeito com Prévia e Antes e Depois, os atalhos do Audacity e o solo, o ganho e o pan no cabeçalho das trilhas de áudio | "Editar o áudio na onda: selecionar, tocar, aplicar efeito e desenhar" |
| DMK-60 | Analisadores de áudio: Contraste, Achar Clipping, Medir RMS, Espectro de Frequência (CSV e PNG), Marcar Sons, Achar Batidas e Exportar Amostras (`audio_analyzers`, `audio_analyze`, `dmaker audio analyze`), que medem o som de um item como ele soa, da saída final ou de um arquivo; os que marcam escrevem num grupo de marcadores próprio; duas conferências novas no `qa_report` (som estourado, com o instante, e contraste entre a fala e a música, com o critério de 20 dB); `cut_on_beat` para cortar os clipes nas batidas da música; e o gráfico do espectro no painel Filtros, com o cursor de frequência, nota e dB | "Analisar o áudio: estouro, nível, contraste, espectro e sons"; "Cortar os clipes no ritmo da música" |
| DMK-63 | Espectrograma e edição espectral: o painel **Áudio** ganha as vistas **Espectrograma** e **Onda e espectro** (escala linear, logarítmica, Mel, Bark ou ERB, cores, faixa de frequência, janela, ganho e alcance; a imagem vem do servidor por zoom e fica em cache, e uma hora de áudio abre sem ler a hora), a ferramenta **Espectral** (um retângulo de tempo e frequência) e os quatro efeitos espectrais (`spectral_delete`, `spectral_multi_tool`, `spectral_eq` e `spectral_shelves`), também por `region: "marker:<texto>"` com marcador espectral na spec, no MCP e em `dmaker audio effect add --region` | "Apagar um som pela frequência: espectrograma e edição espectral" |
| DMK-55 | Limpeza e reparo do áudio: os efeitos Redução de ruído (por perfil, com redução, sensibilidade e suavização do Audacity, e o modo automático pelo trecho mais quieto), Remover cliques, Corrigir clipping e Reparar (até 128 amostras), o perfil de ruído guardado com nome em `audio.noise_profiles` (`noise_profile`, `dmaker audio noise-profile`, o botão **Pegar perfil de ruído** e o **Comparar antes e depois** no cartão do efeito) e a operação Truncar silêncio (`audio_truncate_silence`), que no clipe encurta a imagem junto; o modelo `podcast` liga uma limpeza moderada da voz (`limpeza`) | "Tirar o chiado de uma gravação (Redução de ruído)"; "Consertar cliques, voz estourada e pausas longas"; "Fazer um episódio de podcast" |
| DMK-52 | Volume e dinâmica: os efeitos Compressor (com lookahead compensado), Limitador (teto em dBTP, rígido ou suave), Noise Gate (em amostras, abre antes da palavra, com **Analisar ruído**) e Normalização de loudness (LUFS ou RMS, dual-mono); o Auto Duck entre duas trilhas quaisquer, com as regras de `audio.ducks` e o ducking antigo da música como o caso da música; as predefinições Voz de podcast, Voz de reels e Segurar picos; `audio_effect_action`, `dmaker audio duck`, `dmaker audio effect preset` e `action`, e o **Nível do item** (RMS, pico e LUFS) no painel Filtros | "Controlar o volume: compressor, limitador, noise gate e loudness"; "Abaixar uma trilha enquanto outra fala (Auto Duck)" |
| DMK-54 | Equalização e filtros: Graves e agudos, EQ Gráfico (31 bandas de terço de oitava, de -20 a +20 dB), EQ por Curva (pontos arrastáveis, escala linear ou log, interpolação e tamanho do filtro), passa-alta e passa-baixa de 6 a 48 dB por oitava, Notch, prateleiras de graves e de agudos e os filtros clássicos Butterworth, Chebyshev I e II; o **gráfico da resposta de frequência** de cada efeito, calculado sem ffmpeg e igual ao do render (`audio_effect_response`, `dmaker audio effect response`); predefinições embutidas (aumentar e cortar graves e agudos, telefone, rádio AM, ronco de 100 Hz, zumbido de 60 e de 50 Hz com os harmônicos) e as suas, salvas por nome (`audio_effect_presets`, `dmaker audio preset`, o botão **Salvar predefinição**) | "Equalizar e filtrar o som: graves e agudos, EQ gráfico, passa-alta e Notch" |
| DMK-53 | Fades e crossfades: Fade In e Fade Out com cinco curvas (linear, logarítmica, exponencial, seno e quadrática), Fade Ajustável (ganho inicial e final em % ou dB, a forma, o ajuste do meio e as predefinições do Audacity, com o fade parcial de 100% a 40%), Studio Fade Out (o volume fecha enquanto um passa-baixa desce), o crossfade de trilhas com os quatro tipos do Audacity, o crossfade do som entre dois clipes vizinhos (J-cut e L-cut) com a imagem trocando no quadro exato, e a alça de fade arrastável na linha do tempo; `audio_fade`, `audio_crossfade_tracks`, `audio_crossfade_clips`, `dmaker audio fade`, `crossfade-tracks` e `crossfade-clips` | "Fazer fades: curva, fade parcial e fade de estúdio"; "Cruzar o som de dois clipes ou de duas trilhas (crossfade)" |
| DMK-56 | Tempo e afinação: os efeitos Mudar Tom (semitons e centavos, de nota para nota ou em porcentagem, com a opção de preservar os formantes da voz, sem mudar a duração), Mudar Velocidade e Tom (o "vinil", por porcentagem ou de RPM para RPM), Mudar Andamento (por porcentagem, de BPM para BPM ou de uma duração para outra, sem mudar o tom), Esticar Gradualmente (andamento e tom variando do início ao fim do trecho) e Paulstretch (esticar por um fator grande, até 20 minutos de saída, para a abertura etérea); o catálogo ganha a condição de exibição `shown_when`, e os campos de cada unidade só aparecem na tela no modo dela; a vista da linha do tempo, o `validate` e a duração do projeto só de áudio mostram a duração nova do item depois de esticar; `audio_effect` (`dmaker audio effect add ... change_tempo --param mode=bpm`) | "Mudar o tom, a velocidade e o andamento, e esticar o som" |
| DMK-66 | Macros de áudio: a cadeia de efeitos com nome, para repetir. Quatro embutidas (**Limpar narração**, **Limpar gravação de celular**, **MP3 para o padrão** e **Fade nas pontas**) e as suas, uma por arquivo em `assets/macros` (globais) ou `assets/brands/<marca>/macros` (da marca); o **Salvar a cadeia como macro** do bloco de efeitos guarda a cadeia de um item, e o menu **+ Efeito** (grupo **Predefinições e macros**) põe uma macro num item. `apply_macro` e `dmaker audio macro run` aplicam a macro a uma pasta de arquivos de áudio, no formato escolhido, num trabalho em segundo plano que retoma de onde parou (`--resume`); as predefinições do `effect-presets.json` viraram macros e o arquivo ganhou o nome `.importado` | "Tratar vários áudios com uma macro: salvar, aplicar a um item e a uma pasta" |
| DMK-58 | Sons gerados: os nove geradores do Audacity (Tom em quatro ondas, Chirp linear ou log, Ruído branco, rosa e marrom, Tons DTMF, Silêncio, Pluck, Tambor de Risset, Faixa de Ritmo e Importar Amostras) em `audio.generated`, na trilha **SFX** da linha do tempo (arrastar muda o início e a duração, com efeitos, mudo, solo, ganho e Auto Duck), ou soltos num WAV com `dmaker audio generate` e `audio_generate`; o bipe de censura (`censor_beep`, `dmaker audio censor`, **Bipar a seleção** no painel Áudio) silencia a palavra achada pelo Whisper local e põe um Tom de 1 kHz no mesmo intervalo, num passo do desfazer | "Gerar sons: tom, ruído, tons de discagem, metrônomo e bipe de censura" |
| DMK-57 | Atraso, eco e reverb, e os efeitos de distorção e modulação: Atraso (regular, bola quicando e ao contrário, com tom por eco), Eco com realimentação, Reverb próprio no estilo Freeverb aplicado pelo `afir` (com as nove predefinições do Audacity, cada uma com o RT60 medido), Distorção (12 tipos), Phaser, Tremolo, Wahwah e Vocoder com a portadora gerada; a cauda do eco e do reverb pode esticar o item (`extend_tail`); quatro predefinições de uso (voz de telefone, voz de rádio antigo, narração em sala, música etérea); `audio_effect` (`dmaker audio effect add ... echo --param decay=0.5`) | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |
| DMK-65 | Gravar do microfone: a janela **Gravar** (botão no painel Áudio e **Gravar narração** na linha do tempo) capta o som cru, sem eco, ruído ou ganho automático, e manda um pedaço de um segundo por vez para `projects/<nome>/recordings`, então a aba que fecha no meio não perde o que já chegou (**Recuperar** ou **Descartar** ao abrir o projeto); medidor com clipping e monitoramento; gravar sobre o vídeo com a latência compensada e calibrada; punch-in que guarda o trecho antigo como take (`VoiceoverClip.takes`, `audio_punch`, `voiceover_take_set`); gravação com hora marcada e ativada por som; e o atalho de 15 s que clona a voz direto na biblioteca. `audio_recordings` no MCP e `dmaker audio recordings|punch|take` na CLI | "Gravar do microfone: narração, punch-in, hora marcada, ativada por som e clonagem" |
| DMK-67 | Música no andamento: `audio.tempo` (BPM, compasso e onde cai o tempo 1) dá ao projeto uma grade de tempos e compassos; a régua da linha do tempo e do painel Áudio alterna entre segundos e compassos (`9`, `9.3`), o **Snap** da linha do tempo e do painel Áudio atrai também para os tempos (bordas, cortes, marcadores, alça de fade e cursor), e `beat:<n>` e `bar:<n>` valem onde `marker:<texto>` vale. **Detectar BPM** (`audio_tempo`, `dmaker audio tempo detect`, a rota `audio-tempo/detect`) mede o andamento e o primeiro tempo do arquivo da música (autocorrelação dos ataques, que também corrige o BPM do Achar Batidas); `audio.music.stretch_to_tempo` estica a música até o andamento do projeto, sem mudar o tom e com o loop em tempos inteiros; e `cut_on_beat` ganha a fonte `grid`. Sem `audio.tempo` o projeto se comporta como antes | "Pôr a música no andamento do projeto: BPM, compasso, régua em compassos e loop esticado" |
| DMK-68 | Plugins de efeito de terceiros (LV2 e LADSPA) pelo ffmpeg: o efeito `plugin` (`format`, `plugin`, `params`) e a varredura das pastas padrão do sistema (só leitura) e da pasta `plugins/` do DMaker, com os controles, as faixas e os padrões lidos do próprio plugin; habilitar e desabilitar (`plugins.json`); `audio_plugins` no MCP, `dmaker audio plugins scan|list|show|enable|disable` e `GET /api/audio-plugins`; o grupo **Plugins** do menu **+ Efeito** e os controles do cartão e da janela do painel Áudio. O `dmaker setup` passa a instalar o ffmpeg completo do gyan.dev (SHA-256 conferido; a saída dos projetos de teste é idêntica à do essentials) e `dmaker setup --plugins` instala o ffmpeg do BtbN com LV2 em `bin/ffmpeg-lv2`; `dmaker doctor` mostra os dois formatos. Plugin ausente avisa no `validate` e o render pula o efeito. VST3 e Nyquist ficam de fora, com o motivo | "Usar plugins de efeito de terceiros (LV2 e LADSPA)" |
| DMK-69 | Auto Duck da faixa externa: a faixa do DJ (A2, A3...) abaixa sob a câmera (`A1`, só o som dos próprios trechos, sem as faixas externas e sem os PiPs), a narração, a voz gravada, os efeitos e a música, além de sob outra faixa externa. A chave é medida antes de os clipes serem montados, igual no render, na prévia e no render só de áudio; a chave `SFX` de uma faixa externa é medida antes do nivelamento dos efeitos | "Abaixar uma trilha enquanto outra fala (Auto Duck)" |
| DMK-70 | Vocoder com a portadora vinda de outra trilha do projeto (`carrier_track`: `A1`, `A2`..., `MUS`, `NAR`, `VO` ou `SFX`): a voz canta na harmonia da música. Uma passada prévia renderiza a trilha inteira, antes dos abaixamentos do Auto Duck, e cada item lê o trecho que toca junto com ele. A trilha que não existe cai na portadora gerada, com aviso; pares recusados: a mesma trilha e o ciclo (o `A1` pode ouvir uma faixa externa); o PiP não tem o campo. A escolha `carrier_ignores_mute` ("Ouvir a trilha mesmo muda") deixa o Vocoder ouvir a trilha que está muda ou fora do solo, sem pô-la na mistura. Seletor no cartão do efeito, `--param carrier_track=MUS` na CLI | "Dar ambiente e voz de efeito: eco, reverb, distorção, modulação e vocoder" |

Já estavam na versão anterior e agora têm tarefas próprias: a interface nova em Vue (DMK-20), a troca de voz (DMK-5), a dublagem com uma voz por pessoa (DMK-4), a marca d'água e a etiqueta de procedência (DMK-7), a fila de narrações (DMK-6), a prévia ao vivo da narração (DMK-16), a trilha `NAR` (DMK-3), as trilhas separadas (DMK-18), o esticar do vídeo na dublagem (DMK-19) e o gerenciador de modelos (DMK-17).

---

## Referência gerada do código

Esta seção é **gerada**: os quatro blocos abaixo são reescritos por `dmaker manual build` a partir da CLI, do servidor MCP, do modelo da spec e dos esquemas dos infográficos. Nunca edite entre os marcadores; mude o código (ou o texto de ajuda) e regenere. Um teste reprova o projeto se um comando, uma ferramenta ou um campo novo não aparecer aqui.

### Comandos da CLI

<!-- dmaker:gerado cli -->

São 161 comandos. `dmaker COMANDO --help` mostra o mesmo texto na tela, com a versão instalada.

#### Comandos avulsos

- **`dmaker ajuda PERGUNTA`**: Responde uma dúvida sobre o DMaker em português, com o modelo local e a busca no manual (sem internet).
  - `--model` TEXTO: Modelo do Ollama. (padrão gpt-oss:20b)
  - `--url` TEXTO: Endereço do servidor Ollama.
  - `--num-ctx` NÚMERO: Tamanho do contexto (tokens). (padrão 16384)
  - `--timeout` NÚMERO: Espera máxima pela resposta do modelo (s). (padrão 900.0)
  - `--no-model`: Só mostra os trechos do manual, sem pedir a resposta ao modelo.
  - `--offer` / `--no-offer`: Depois da resposta, oferece executar a tarefa pelo agente local. (ligada por padrão)
- **`dmaker autocut SOURCE`**: Corta as pausas, os vícios e as frases repetidas de uma gravação falada. Cria um projeto com os clipes já cortados e mostra a lista do que saiu (tempo e motivo) para conferir antes de renderizar.
  - `--name` TEXTO: Nome do projeto (padrão: nome do arquivo + -corte).
  - `--intensity` TEXTO: suave (só pausas) | normal (pausas e vícios) | agressiva (inclui frases repetidas). (padrão normal)
  - `--min-pause` NÚMERO: Pausa (s) acima da qual vira corte. (padrão 0.5)
  - `--breath` NÚMERO: Silêncio (s) mantido antes e depois de cada fala. (padrão 0.15)
  - `--preset` TEXTO: (padrão instagram/reels)
  - `--brand` TEXTO
  - `--captions` / `--no-captions`: Legendas automáticas seguindo a fala cortada. (ligada por padrão)
  - `--language` TEXTO: Idioma da fala (pt, en, es...). (padrão pt)
  - `--model` TEXTO: Whisper: tiny | base | small | medium | large-v3 (padrão small)
  - `--device` TEXTO: cpu | cuda (padrão cpu)
  - `--overwrite` / `--no-overwrite`: Refaz o projeto se ele já existir.
- **`dmaker captions VIDEO`**: Transcreve com faster-whisper e gera .srt (linhas curtas) e .json (tempo por palavra).
  - `--lang` TEXTO: Idioma (pt, en, es...). (padrão pt)
  - `--model` TEXTO: tiny | base | small | medium | large-v3 (padrão small)
  - `--out` CAMINHO: Arquivo .srt de saída (também gera .json).
  - `--max-words` NÚMERO: Palavras por linha. (padrão 4)
  - `--max-chars` NÚMERO: Caracteres por linha. (padrão 22)
  - `--device` TEXTO: cpu | cuda (padrão cpu)
- **`dmaker card TITLE`**: Gera um cartão (PNG) com o visual da marca, para conferir o design.
  - `--subtitle` TEXTO
  - `--brand` TEXTO: (padrão medlycare)
  - `--preset` TEXTO: (padrão instagram/reels)
  - `--variant` TEXTO: light | dark
  - `--out` CAMINHO
- **`dmaker clean`**: Limpa o cache de trechos intermediários (cache/mez), proxies de prévia (cache/proxy), formas de onda (cache/waveform), os espectrogramas (cache/spectrogram), o áudio da prévia da linha do tempo (cache/preview-audio), os itens de áudio com efeitos aplicados (cache/audio-fx), os sons gerados (cache/generated) e os quadros que o editor pede ao pipeline (cache/frames).
  - `--jobs` / `--no-jobs`: Apaga também cache/jobs (grafos, ASS, áudio de transcrição).
  - `--images`: Apaga também as imagens geradas (cache/images): cada uma custa minutos para gerar de novo.
  - `--openvino`: Apaga também o cache de compilação do OpenVINO (cache/openvino): a próxima carga do gerador de imagem compila de novo, minutos.
- **`dmaker cuts NAME`**: Lista o que o autocut removeu do projeto (tempo na gravação original e motivo).
- **`dmaker doctor`**: Verifica FFmpeg, fontes, marcas e dependências opcionais; com --offline, o que falta para usar sem internet.
  - `--hw` / `--no-hw`: Testa encoders de hardware (nvenc/amf/qsv). (ligada por padrão)
  - `--offline`: Confere se tudo que as funções usam já está baixado e mostra o que falha sem rede.
- **`dmaker export SPEC PRESETS...`**: Exporta o mesmo projeto para vários formatos de uma vez. Por padrão abre a interface para acompanhar.
  - `--preview` / `--no-preview`: Versões rápidas de conferência.
  - `--no-ui`: Roda só no terminal; não usa a interface gráfica.
- **`dmaker frames VIDEO TIMES...`**: Extrai quadros em instantes específicos.
  - `--out-dir` CAMINHO
  - `--width` NÚMERO: (padrão 540)
- **`dmaker history SPEC`**: Lista os passos do histórico de edições do projeto (o que `undo` desfaria e o que `redo` refaria).
- **`dmaker mcp`**: Sobe o servidor MCP (stdio) para qualquer IA operar o DMaker.
- **`dmaker new NAME`**: Cria projects/<nome>/spec.json a partir dos arquivos fonte.
  - `--preset` TEXTO: Formato de saída (dmaker presets). (padrão instagram/reels)
  - `--src` CAMINHO: Vídeos/imagens fonte, na ordem. (pode repetir)
  - `--brand` TEXTO: Marca (medlycare) ou vazio para o tema padrão.
  - `--captions` / `--no-captions`: Incluir legendas automáticas. (ligada por padrão)
  - `--logo` / `--no-logo`: Incluir logo da marca no canto.
- **`dmaker new-from-template TEMPLATE NAME`**: Cria projects/<nome>/spec.json a partir de um template + parâmetros (dmaker templates lista as opções).
  - `--param` TEXTO: Parâmetro "chave=valor" (listas separadas por vírgula). Repita para cada um. (pode repetir)
  - `--params-json` TEXTO: Parâmetros como um JSON só, ex.: '{"titulo": "..."}'.
- **`dmaker plan NAME`**: Planeja o corte automático de um bloco `multicam`: transcreve a câmera de áudio, reconhece as fases da cerimônia pela fala e substitui o bloco pelos clipes concretos, alternando as câmeras.
- **`dmaker presets [PLATFORM]`**: Lista os formatos de saída disponíveis.
- **`dmaker probe FILES...`**: Mostra duração, tamanho, fps e áudio dos arquivos.
- **`dmaker proxies NAME`**: Gera os proxies 540p H.264 para a prévia ao vivo na interface (cache/proxy) e mostra o status.
- **`dmaker qa SPEC`**: Relatório de QA em texto: o que dá para checar sem olhar imagem.
  - `--output` CAMINHO: Vídeo já renderizado para conferir junto (duração, resolução, quadros pretos, silêncio, loudness). Sem isso, só as checagens estáticas da spec.
- **`dmaker quick SRC`**: Edição rápida de um único vídeo: corte + formato + (legenda, logo, gancho, CTA, música).
  - `--preset` TEXTO: (padrão instagram/reels)
  - `--start` NÚMERO: Entrada (s). (padrão 0.0)
  - `--end` NÚMERO: Saída (s).
  - `--reframe` TEXTO: auto | crop | pad | blur | brand (padrão auto)
  - `--brand` TEXTO
  - `--captions` / `--no-captions`: Legendas automáticas.
  - `--logo` / `--no-logo`: Logo da marca no canto.
  - `--hook` TEXTO: Texto de gancho no topo (primeiros 3 s).
  - `--cta` TEXTO: Chamada no final (últimos 4 s).
  - `--music` CAMINHO: Trilha de fundo.
  - `--preview` / `--no-preview`
  - `--out` CAMINHO
- **`dmaker redo SPEC`**: Refaz a última edição desfeita por `dmaker undo`.
- **`dmaker render SPEC`**: Renderiza o projeto no formato da plataforma. Por padrão abre a interface para acompanhar.
  - `--preview` / `--no-preview`: Render rápido em baixa resolução para conferir.
  - `--dry-run` / `--no-dry-run`: Só mostra os comandos ffmpeg.
  - `--force` / `--no-force`: Ignora o cache de trechos e legendas.
  - `--out` CAMINHO: Arquivo de saída.
  - `--preset` TEXTO: Sobrescreve o preset da spec.
  - `--guides` / `--no-guides`: Desenha as zonas seguras.
  - `--no-captions` / `--no-no-captions`: Não gera legendas.
  - `--quiet` / `--no-quiet`: Sem barra de progresso.
  - `--segments` TEXTO: Render parcial só destes trechos, ex.: 12-20 (para revisar vídeos longos).
  - `--no-ui`: Roda só no terminal; não usa a interface gráfica.
- **`dmaker setup`**: Baixa o FFmpeg completo (bin/ffmpeg), a fonte Poppins (assets/fonts) e o modelo de recorte de pessoa; com --html, o Chromium; com --plugins, o FFmpeg dos plugins LV2.
  - `--force` / `--no-force`: Baixa de novo mesmo se já existir.
  - `--html`: Instala só o Chromium da composição em HTML e do PDF do manual (em bin/playwright).
  - `--plugins`: Instala só o FFmpeg que hospeda os plugins LV2 (em bin/ffmpeg-lv2). O LADSPA já vem no FFmpeg principal.
- **`dmaker sheet VIDEO`**: Grade de quadros do vídeo inteiro (para revisar de uma vez).
  - `--out` CAMINHO
  - `--cols` NÚMERO: (padrão 3)
  - `--rows` NÚMERO: (padrão 3)
  - `--width` NÚMERO: Largura de cada quadro. (padrão 360)
- **`dmaker sync MASTER OTHERS...`**: Descobre pelo áudio em que instante do relógio da fonte principal cada outra fonte começa.
  - `--master-stream` NÚMERO: Faixa de áudio da fonte principal. (padrão 0)
  - `--stream` NÚMERO: Faixa de áudio das outras fontes. (padrão 0)
- **`dmaker templates`**: Lista os templates disponíveis (templates/*.json) e os parâmetros de cada um.
- **`dmaker thumbnail VIDEO`**: Extrai um quadro como imagem (capa).
  - `--at` NÚMERO: Instante em segundos. (padrão 1.0)
  - `--out` CAMINHO
- **`dmaker ui`**: Abre a interface gráfica (http://127.0.0.1:8765): projetos, editor, preview e progresso em tempo real.
  - `--port` NÚMERO: Porta local. (padrão 8765)
  - `--no-browser`: Não abre o navegador.
- **`dmaker uncut NAME CUT_IDS...`**: Desfaz cortes do autocut: o trecho volta ao projeto e as legendas acompanham.
- **`dmaker undo SPEC`**: Desfaz a última edição gravada no projeto: a spec volta exatamente a como estava antes dela.
- **`dmaker validate SPEC`**: Valida a spec, confere arquivos e mostra a duração final e avisos.

#### dmaker agent

Agente local: opera o DMaker por conversa com um modelo que roda na sua máquina, sem internet. Sem subcomando, abre a conversa no terminal.

- **`dmaker agent eval`**: Mede o agente com a bateria de pedidos reais: acerto, passos, tempo por pedido e memória do modelo.
  - `--model` TEXTO: Modelo a medir (padrão: DMAKER_AGENT_MODEL).
  - `--engine` TEXTO: Motor do modelo: ollama (padrão) ou openai (llama.cpp server, LM Studio).
  - `--url` TEXTO: Endereço do servidor do modelo.
  - `--num-ctx` NÚMERO: Tamanho do contexto (tokens), no Ollama.
  - `--timeout` NÚMERO: Espera máxima por resposta do modelo (s).
  - `--cases` CAMINHO: Arquivo da bateria (padrão: tests/data/agent_eval.json).
  - `--only` TEXTO: Roda só estes pedidos (id); repita a opção. (pode repetir)
  - `--real-tools` / `--stub-heavy`: Executa de verdade as ferramentas pesadas (render, Whisper, dublagem) em vez de simulá-las.
  - `--fake`: Usa o modelo falso que segue o roteiro de cada pedido (valida a bateria).
  - `--out` CAMINHO: Pasta do relatório (padrão: output/avaliacao-agente).

#### dmaker audio

Áudio: exportar o projeto como WAV, MP3, FLAC, OGG, Opus, M4A ou AIFF (inteiro, por região, por trilha ou só um trecho), importar áudio bruto, isolar a voz (voz de um lado, música e ruído do outro) com o modelo local Demucs, a cadeia de efeitos de qualquer item de áudio ou do master (Amplificar, Normalizar, Inverter, Reverter, Repetir) e a edição de onda como no Audacity (silenciar, cortar, envelope, canais, colar, dividir, juntar, aparar, deslocar no tempo e o ganho e o pan da trilha).

- **`dmaker audio censor SPEC TARGET`**: Bipa uma palavra (ou um intervalo): silencia o item e põe um Tom de 1 kHz no mesmo lugar, num passo só que o `dmaker undo` desfaz. Por palavra, o item é transcrito pelo Whisper local (sem rede).
  - `--word` TEXTO: A palavra a bipar, achada na transcrição do item (Whisper local).
  - `--occurrence` NÚMERO: Qual das vezes que a palavra aparece (1, 2...).
  - `--search-from` TEXTO: Onde começar a procurar a palavra (segundos ou marker:<texto>).
  - `--search-to` TEXTO: Onde parar de procurar a palavra.
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--region` TEXTO: Uma região de marcador (marker:<texto>), no lugar de --start e --end.
  - `--margin` NÚMERO: Folga, em segundos, que alarga o bipe dos dois lados.
  - `--frequency` NÚMERO: Frequência do bipe (padrão 1000 Hz).
  - `--amplitude-db` NÚMERO: Pico do bipe em dBFS (padrão -12).
  - `--language` TEXTO: Idioma da fala (padrão pt).
- **`dmaker audio channels SPEC TARGET MODE`**: Mexe nos canais do som de um item (estéreo para mono, trocar canais, usar só um lado: o caso da lapela).
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
- **`dmaker audio crossfade-clips SPEC INDEX [DURATION]`**: Cruza o som de dois clipes vizinhos sem mexer na imagem, que continua trocando no quadro exato do corte (o J-cut e o L-cut). O som de cada lado vem da sobra da fonte além do ponto de entrada e do de saída.
  - `--curve` TEXTO: constant_gain, constant_power_1 (padrão) ou constant_power_2.
- **`dmaker audio crossfade-tracks SPEC OUT_TARGET IN_TARGET`**: Uma trilha some enquanto outra entra, no intervalo dado (o Crossfade Tracks do Audacity). Grava um Fade Ajustável em cada item, com as curvas casadas, num passo só do histórico; a mixagem não muda.
  - `--start` TEXTO: Início do cruzamento, em segundos do vídeo final. (obrigatória)
  - `--end` TEXTO: Fim do cruzamento, em segundos do vídeo final. (obrigatória)
  - `--kind` TEXTO: constant_gain (soma de amplitudes: sons iguais), constant_power_1 (padrão), constant_power_2 ou custom. (padrão constant_power_1)
  - `--curve` TEXTO: Só no custom: a forma (up, down, s_up, s_down, sine_up, sine_down).
  - `--mid-adjust` NÚMERO: Só no custom: o ajuste do meio, de -100 a 100.
- **`dmaker audio cut SPEC TARGET`**: Corta um intervalo do som: o resto recua. Em clipe e PiP o fim completa com silêncio; na voz gravada e na música o item encolhe, e a voz gravada que vem depois recua junto (o Delete do Audacity).
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--region` TEXTO: Uma região de marcador (marker:<texto>), no lugar de --start e --end.
- **`dmaker audio duplicate SPEC TARGET`**: Duplica o item (ou um trecho dele) como uma voz gravada nova, logo depois do original.
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--region` TEXTO: Uma região de marcador (marker:<texto>), no lugar de --start e --end.
- **`dmaker audio effects [EFFECT]`**: Lista os efeitos de áudio que a spec aceita em `effects` (e em `audio.master_effects`): o nome em português e no Audacity, o que faz e os parâmetros com unidade, faixa e padrão.
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio envelope SPEC TARGET`**: Desenha o volume ao longo do item por pontos, com retas em dB entre eles (a ferramenta Envelope do Audacity).
  - `--point` / `-p` TEXTO: Um ponto da curva, instante=ganho em dB (repetível): -p 10=0 -p 12=-12 baixa 12 dB entre 10 e 12 s. (obrigatória; pode repetir)
- **`dmaker audio export SPEC`**: Exporta o áudio do projeto, sem imagem, como um arquivo (ou vários, por região ou por trilha).
  - `--preset` TEXTO: Formato do arquivo: audio/mp3, audio/wav, audio/flac... (padrão: o do projeto).
  - `--mode` TEXTO: mix (inteiro), regions (um por região), stems (um por trilha) ou selection. (padrão mix)
  - `--out` CAMINHO: Arquivo de saída (mix e seleção).
  - `--out-dir` CAMINHO: Pasta de saída (regiões e trilhas).
  - `--group` TEXTO: Regiões: só deste grupo de marcadores.
  - `--pauses`: Regiões: exporta também o áudio entre elas (pausa-01...).
  - `--numbered`: Regiões: número na frente do nome.
  - `--start` TEXTO: Seleção: início em segundos ou marker:<texto>.
  - `--end` TEXTO: Seleção: fim em segundos ou marker:<texto> (padrão: o fim).
  - `--tracks` TEXTO: Trilhas: quais, separadas por vírgula (NAR,VO,MUS,SFX,A1).
  - `--loudness` TEXTO: Alvo de loudness: redes (-14), podcast (-16), broadcast (-23) ou um número em LUFS.
  - `--sample-rate` NÚMERO: Taxa de amostragem em Hz.
  - `--channels` NÚMERO: 1 (mono) ou 2 (estéreo).
  - `--bit-depth` NÚMERO: 16, 24 ou 32 (ponto flutuante); WAV, FLAC e AIFF.
  - `--bitrate` NÚMERO: Taxa de bits em kbps (MP3, OGG, Opus, M4A).
  - `--bitrate-mode` TEXTO: cbr, vbr ou abr.
  - `--quality` NÚMERO: Qualidade do modo VBR (MP3: 0 a 9; OGG: -1 a 10).
- **`dmaker audio fade SPEC TARGET SIDE DURATION`**: Põe, muda ou tira o fade da borda de um item de áudio, com a curva escolhida (o Fade In e o Fade Out do Audacity). É o fade que a alça da linha do tempo mexe; para um fade em um trecho marcado, use `audio effect add`.
  - `--curve` TEXTO: linear (padrão), logarithmic, exponential, sine (S) ou quadratic. Sem ela, mantém a que o fade já tem.
- **`dmaker audio generate GENERATOR`**: Gera um som solto num WAV, sem projeto (por exemplo: audio generate tone -p frequency_hz=1000 -p amplitude_db=-6 --duration 2 --out tom.wav). O arquivo é estéreo, de ponto flutuante de 32 bits.
  - `--out` / `-o` CAMINHO: O arquivo .wav de destino. (obrigatória)
  - `--param` / `-p` TEXTO: Parâmetro do gerador, nome=valor (repetível). (pode repetir)
  - `--duration` NÚMERO: Segundos de som (padrão: a duração que o gerador pede, ou 1).
  - `--overwrite`: Troca o arquivo se ele já existir.
- **`dmaker audio generators [GENERATOR]`**: Lista os geradores de som (o menu Gerar do Audacity): Tom, Chirp, Ruído, DTMF, Silêncio, Pluck, Tambor de Risset, Faixa de ritmo e Importar amostras, com os parâmetros, as unidades, as faixas e os padrões.
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio import-raw SPEC RAW`**: Importa áudio bruto como voz gravada do projeto: converte para um WAV na pasta dele (o arquivo original não muda).
  - `--encoding` TEXTO: s8, u8, s16, u16, s24, s32, f32, f64, ulaw ou alaw. (padrão s16)
  - `--byte-order` TEXTO: little ou big. (padrão little)
  - `--channels` NÚMERO: Canais (1 mono, 2 estéreo). (padrão 1)
  - `--sample-rate` NÚMERO: Taxa de amostragem em Hz. (padrão 44100)
  - `--offset-bytes` NÚMERO: Bytes a pular no começo do arquivo. (padrão 0)
  - `--percent` NÚMERO: Quanto do arquivo importar, em por cento. (padrão 100.0)
  - `--start` NÚMERO: Instante do projeto em que o áudio entra, em segundos. (padrão 0.0)
  - `--volume` NÚMERO: Volume do áudio importado. (padrão 1.0)
  - `--name` TEXTO: Nome do WAV gerado (sem a extensão).
  - `--overwrite`: Troca um WAV que já exista.
- **`dmaker audio isolate FILE`**: Separa a voz do fundo e grava `<nome>_voz` e `<nome>_fundo`. Lento na CPU (veja o fator no fim) e guardado em cache: repetir o mesmo trecho é instantâneo.
  - `--start` NÚMERO: Início do trecho, em segundos no arquivo.
  - `--end` NÚMERO: Fim do trecho, em segundos no arquivo.
  - `--out-dir` CAMINHO: Pasta de saída (padrão: output/isolamento).
  - `--format` TEXTO: wav (sem perdas) ou mp3. (padrão wav)
  - `--stream` NÚMERO: Faixa de áudio do arquivo (0 é a primeira). (padrão 0)
  - `--device` TEXTO: auto | cpu | cuda (padrão auto)
- **`dmaker audio join SPEC TARGET`**: Junta duas vozes gravadas vizinhas que são pedaços seguidos do mesmo arquivo (o contrário de dividir).
  - `--with` TEXTO: A voz a juntar (audio.voiceover.M ou só o número); padrão: a seguinte.
- **`dmaker audio paste SPEC TARGET`**: Copia um trecho do som de um item (sem --start e --end, o item inteiro) e cola num instante como uma voz gravada nova, que aponta para o mesmo arquivo (Copy e Paste do Audacity).
  - `--at` TEXTO: Onde colar, em segundos do vídeo final (ou marker:<texto>). (obrigatória)
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--region` TEXTO: Uma região de marcador (marker:<texto>), no lugar de --start e --end.
- **`dmaker audio presets`**: Lista os formatos de arquivo de áudio com o padrão de cada um e os alvos de loudness.
- **`dmaker audio punch SPEC TARGET RECORDING`**: Regrava o trecho --start..--end da voz com uma gravação já finalizada: o trecho passa a tocar o take novo, o antigo fica na lista de takes e as emendas levam um fade de 10 ms.
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--recorded-at` NÚMERO: Onde a gravação começa na linha do tempo (padrão: o que ela guardou).
- **`dmaker audio shift SPEC TARGET`**: Desloca o som no tempo: em clipe, PiP e faixa externa muda o `audio_offset` (corrige câmera dessincronizada); na voz gravada e na narração muda o instante de início.
  - `--delta` NÚMERO: Quanto mover, em segundos (positivo atrasa).
  - `--to` NÚMERO: O deslocamento final, em segundos.
- **`dmaker audio silence SPEC TARGET`**: Silencia um intervalo do som de um item, sem mexer na duração nem na imagem (o Silence Audio do Audacity).
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--region` TEXTO: Uma região de marcador (marker:<texto>), no lugar de --start e --end.
- **`dmaker audio split SPEC TARGET`**: Divide uma voz gravada em duas, que se encontram no ponto, no mesmo arquivo.
  - `--at` TEXTO: Onde dividir, em segundos do vídeo final (ou marker:<texto>). (obrigatória)
- **`dmaker audio split-stereo SPEC TARGET`**: Divide um som estéreo em dois itens mono: um com o canal esquerdo e outro com o direito.
- **`dmaker audio take SPEC TARGET TAKE`**: Troca o take que toca numa voz gravada regravada por punch-in; o que tocava vai para a lista.
- **`dmaker audio track SPEC TRACK`**: Ganho, pan, mudo e solo de uma trilha de áudio (os controles do cabeçalho de trilha do Audacity).
  - `--gain-db` NÚMERO: Ganho da trilha, em dB.
  - `--pan` NÚMERO: Equilíbrio, de -1 (esquerda) a 1 (direita).
  - `--mute` / `--no-mute`: Muda ou desmuda a trilha.
  - `--solo` / `--no-solo`: Solo: as outras trilhas de áudio ficam mudas.
- **`dmaker audio trim SPEC TARGET`**: Apara o item fora da seleção: a voz gravada fica só com o trecho; nos outros itens o resto é silenciado.
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--region` TEXTO: Uma região de marcador (marker:<texto>), no lugar de --start e --end.
- **`dmaker audio truncate-silence SPEC TARGET`**: Encurta as pausas de um clipe (imagem e som juntos) ou de uma voz gravada, sem cortar fala (o Truncate Silence do Audacity). A boca continua sincronizada e os marcadores acompanham.
  - `--threshold-db` NÚMERO: Abaixo deste nível (dBFS, de -80 a -20) é silêncio. (padrão -20.0)
  - `--min-duration` NÚMERO: Só pausas de pelo menos isto (segundos) são encurtadas. (padrão 0.5)
  - `--mode` TEXTO: truncate: cada pausa vira --truncate-to segundos; compress: o que passa da duração mínima encolhe para --compress-percent %. (padrão truncate)
  - `--truncate-to` NÚMERO: No modo truncate, a duração que a pausa passa a ter (s). (padrão 0.5)
  - `--compress-percent` NÚMERO: No modo compress, quanto do excesso fica (0 a 100). (padrão 50.0)
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--region` TEXTO: Uma região de marcador (marker:<texto>), no lugar de --start e --end.

#### dmaker audio analyze

Analisar o áudio sem mudar o som: Contraste, Achar Clipping, Medir RMS, Espectro de Frequência (CSV e PNG), Marcar Sons, Achar Batidas, Exportar Amostras e cortar no ritmo.

- **`dmaker audio analyze catalog [ANALYZER]`**: Lista os analisadores de áudio: o nome em português e no Audacity, o que fazem e os parâmetros.
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio analyze cut-on-beat SPEC`**: Propõe (ou, com --apply, aplica) o corte de cada fronteira entre clipes na batida da música mais perto.
  - `--source` TEXTO: De onde vêm as batidas: a música (padrão, audio.music) ou grid, os tempos do andamento do projeto. (padrão audio.music)
  - `--tolerance` NÚMERO: Quanto, em segundos, um corte pode andar para cair numa batida. (padrão 0.2)
  - `--apply`: Anda os cortes (por padrão só propõe e mostra a lista).
  - `--group` TEXTO: Usa as batidas de um grupo de marcadores que já existe, no lugar da análise.
  - `--json`: Resultado completo em JSON.
- **`dmaker audio analyze run SPEC ANALYZER`**: Roda um analisador sobre o áudio do projeto (por exemplo: audio analyze run spec.json clipping --target audio.voiceover.0).
  - `--target` TEXTO: De onde vem o som: timeline.N, overlays.N, audio.voiceover.N, audio.narration.N, audio.music, audio.tracks.N ou output (a saída final já renderizada, o padrão).
  - `--file` CAMINHO: Um arquivo de áudio ou vídeo solto, no lugar do alvo.
  - `--start` TEXTO: Início do trecho, em segundos do item ou marker:<texto>.
  - `--end` TEXTO: Fim do trecho, em segundos do item ou marker:<texto>.
  - `--param` / `-p` TEXTO: Parâmetro do analisador, nome=valor (repetível). (pode repetir)
  - `--mark` / `--no-mark`: Grava os marcadores da análise (padrão: sim para Marcar Sons e Achar Batidas, não nos outros).
  - `--group` TEXTO: Grupo de marcadores onde gravar (padrão: o do analisador).
  - `--out` CAMINHO: Exporta o resultado: .csv ou .txt (tabela), .png (espectro) ou .json.
  - `--json`: Resultado completo em JSON, como a ferramenta MCP.

#### dmaker audio duck

Auto Duck: abaixa uma trilha enquanto outra fala (a música sob a voz, o DJ sob o celebrante).

- **`dmaker audio duck add SPEC BACKGROUND KEY`**: Acrescenta uma regra (por exemplo: audio duck add spec.json MUS VO -p amount_db=-15). Uma regra para a música substitui o ducking antigo dela; a faixa externa (A2...) abaixa sob qualquer trilha, e o A1 é só a câmera dos clipes.
  - `--param` / `-p` TEXTO: Ajuste da regra, nome=valor (amount_db, threshold_db, max_pause...). (pode repetir)
- **`dmaker audio duck list SPEC`**: Lista as regras de Auto Duck do projeto.
- **`dmaker audio duck remove SPEC INDEX`**: Tira uma regra de Auto Duck.
- **`dmaker audio duck set SPEC INDEX`**: Muda campos de uma regra (os que não forem citados ficam como estão).
  - `--param` / `-p` TEXTO: Ajuste da regra, nome=valor. (pode repetir)

#### dmaker audio effect

Cadeia de efeitos de um item de áudio: adicionar, remover, mover, ligar, desligar e ajustar.

- **`dmaker audio effect action SPEC EFFECT ACTION`**: Roda uma ação de um efeito e mostra o que ela sugere para os campos (o Analisar ruído do Noise Gate mede um trecho sem fala e sugere o limiar). Só lê: para gravar o valor, use `dmaker audio effect set`.
  - `--target` TEXTO: O item de onde sai o trecho (por exemplo audio.voiceover.0).
  - `--profile` TEXTO: Um perfil de ruído do projeto, ou auto (o trecho mais quieto do item).
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio effect add SPEC TARGET EFFECT`**: Acrescenta um efeito à cadeia do item (por exemplo: audio effect add spec.json audio.voiceover.0 amplify -p gain_db=6; ou um efeito espectral numa região: ... spectral_delete --region "marker:plim"; ou o Vocoder cantando na harmonia da música: ... audio.voiceover.0 vocoder -p carrier_track=MUS; para ele ouvir a trilha mesmo muda ou fora do solo, acrescente -p carrier_ignores_mute=true).
  - `--param` / `-p` TEXTO: Parâmetro do efeito, nome=valor (repetível). (pode repetir)
  - `--start` NÚMERO: Início do intervalo, em segundos do item.
  - `--end` NÚMERO: Fim do intervalo, em segundos do item.
  - `--position` NÚMERO: Posição na cadeia (padrão: no fim).
  - `--disabled` / `--no-disabled`: Adiciona já desligado.
  - `--region` TEXTO: Uma região de marcador (marker:<texto>) no lugar de --start e --end; se o marcador for espectral, traz também low_hz e high_hz (o intervalo vem em segundos da linha do tempo).
- **`dmaker audio effect disable SPEC TARGET INDEX`**: Desliga o efeito da posição `index` sem apagá-lo (o botão de bypass).
- **`dmaker audio effect enable SPEC TARGET INDEX`**: Liga o efeito da posição `index`.
- **`dmaker audio effect move SPEC TARGET INDEX TO`**: Muda a ordem da cadeia: o efeito de `index` vai para `to`.
- **`dmaker audio effect preset SPEC TARGET PRESET`**: Põe no item uma cadeia pronta (por exemplo: audio effect preset spec.json audio.narration.0 podcast_voice). Cada efeito entra separado, e a pessoa ajusta ou tira depois.
  - `--position` NÚMERO: Posição na cadeia (padrão: no fim).
- **`dmaker audio effect remove SPEC TARGET INDEX`**: Tira o efeito da posição `index` da cadeia.
- **`dmaker audio effect response EFFECT`**: Mostra a resposta de frequência de um efeito de equalização (o ganho em dB por frequência), a mesma curva que o gráfico da interface desenha, por exemplo: audio effect response highpass -p frequency_hz=80 -p slope_db=24.
  - `--param` / `-p` TEXTO: Parâmetro do efeito, nome=valor (repetível). (pode repetir)
  - `--points` NÚMERO: Quantas frequências, de 20 Hz a 20 kHz em oitavas. (padrão 256)
  - `--json`: Saída em JSON {hz, db}, como a ferramenta MCP.
- **`dmaker audio effect set SPEC TARGET INDEX`**: Muda os parâmetros do efeito da posição `index` (os que não forem citados ficam como estão).
  - `--param` / `-p` TEXTO: Parâmetro a mudar, nome=valor (repetível). (pode repetir)

#### dmaker audio generated

Sons gerados no projeto (audio.generated): acrescentar, listar, mudar e tirar. Entram no barramento dos efeitos sonoros (trilha SFX) e aceitam a cadeia de efeitos (`audio effect add <spec> audio.generated.N ...`).

- **`dmaker audio generated add SPEC GENERATOR`**: Põe um som gerado no projeto (por exemplo: audio generated add spec.json tone -p frequency_hz=1000 --start 4 --duration 0.5).
  - `--param` / `-p` TEXTO: Parâmetro do gerador, nome=valor (repetível). (pode repetir)
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--duration` NÚMERO: Segundos de som (padrão: a que o gerador pede).
  - `--region` TEXTO: Uma região de marcador (marker:<texto>), no lugar de --start e --end.
  - `--volume` NÚMERO: Ganho linear do item (padrão 1).
  - `--pan` NÚMERO: Equilíbrio de -1 (esquerda) a 1 (direita).
- **`dmaker audio generated list SPEC`**: Lista os sons gerados do projeto.
- **`dmaker audio generated remove SPEC INDEX`**: Tira um som gerado do projeto.
- **`dmaker audio generated set SPEC INDEX`**: Muda campos de um som gerado (os que não forem citados ficam como estão).
  - `--generator` TEXTO: Troca o gerador (os parâmetros voltam aos padrões).
  - `--param` / `-p` TEXTO: Parâmetro do gerador a mudar, nome=valor (os outros ficam). (pode repetir)
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--duration` NÚMERO: Segundos de som.
  - `--volume` NÚMERO: Ganho linear do item.
  - `--pan` NÚMERO: Equilíbrio de -1 a 1.

#### dmaker audio macro

Macros de áudio: uma cadeia de efeitos salva com nome, que se põe num item (`dmaker audio effect preset`) ou se aplica a uma pasta inteira de arquivos (`dmaker audio macro run`). As embutidas e as suas.

- **`dmaker audio macro list`**: Lista as macros: as embutidas e as que você salvou (globais e da marca).
  - `--brand` TEXTO: Junta as macros desta marca às globais.
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio macro remove MACRO`**: Apaga uma macro salva. As embutidas não se apagam.
  - `--brand` TEXTO: Remove da pasta desta marca (sem isso, da global).
- **`dmaker audio macro run MACRO INPUTS...`**: Aplica a macro a cada arquivo (o Apply Macro to Files do Audacity): a cadeia, e mais nada, sem normalização final do master. O original não muda. O estado fica em <pasta de saída>/.dmaker-macro. Ctrl+C interrompe; retome com --resume.
  - `--out` CAMINHO: A pasta onde os arquivos tratados caem. (obrigatória)
  - `--format` TEXTO: mp3, wav, flac, ogg, opus, m4a ou aiff (padrão: o formato que a macro traz).
  - `--resume`: Retoma o que parou (queda, Ctrl+C): pula o que já saiu inteiro e refaz o que ficou pela metade.
  - `--brand` TEXTO: Busca a macro também entre as desta marca.
- **`dmaker audio macro save NAME`**: Salva uma cadeia de efeitos como macro em assets/macros (ou na pasta da marca). A cadeia vem de --effect/--file ou de um item de projeto (--from-project e --target). O intervalo e o bypass de cada efeito não entram.
  - `--effect` / `-e` TEXTO: Um efeito em JSON, por exemplo '{"type": "highpass", "frequency_hz": 80}' (repetível). (pode repetir)
  - `--file` CAMINHO: Um arquivo JSON com a lista de efeitos da cadeia.
  - `--from-project` TEXTO: Salva a cadeia de um item deste projeto (nome ou caminho da spec).
  - `--target` TEXTO: O item do projeto, como audio.voiceover.0, audio.narration.0 ou timeline.2.
  - `--scope` TEXTO: `global` (padrão) ou `brand`: a marca do projeto de --from-project. (padrão global)
  - `--brand` TEXTO: Guarda na pasta desta marca (quando não vem de um projeto).
  - `--format` TEXTO: O formato que vale ao aplicar a arquivos (mp3, wav, flac, ogg, opus, m4a, aiff).
  - `--summary` TEXTO: Uma frase do que a macro faz.
- **`dmaker audio macro show MACRO`**: Mostra uma macro: a cadeia de efeitos, com os parâmetros, e a saída (formato) que ela traz.
  - `--brand` TEXTO: Busca também entre as macros desta marca.
  - `--json`: Saída em JSON.
- **`dmaker audio macro status OUT`**: Mostra o andamento de um tratamento: o que saiu, o que falhou e o que falta (para o `--resume`).

#### dmaker audio noise-profile

Perfis de ruído do projeto, o primeiro passo da Redução de ruído (efeito noise_reduction).

- **`dmaker audio noise-profile add SPEC NAME TARGET`**: Guarda o trecho que só tem chiado como perfil e mostra o nível do ruído por banda. Sem --start e --end, o perfil é o trecho mais quieto do item. Desfaça com `dmaker undo`.
  - `--start` TEXTO: Início, em segundos do vídeo final (ou marker:<texto>).
  - `--end` TEXTO: Fim, em segundos do vídeo final (ou marker:<texto>).
  - `--json`: Saída em JSON.
- **`dmaker audio noise-profile list SPEC`**: Lista os perfis de ruído do projeto.
- **`dmaker audio noise-profile remove SPEC NAME`**: Apaga um perfil de ruído (recusa se algum efeito ainda o usa).

#### dmaker audio plugins

Plugins de efeito de terceiros (LV2 e LADSPA), como o Gerenciador de Plugins do Audacity: varrer as pastas, listar com os controles que cada plugin declara, habilitar e desabilitar. O efeito `plugin` os usa (`dmaker audio effect add`).

- **`dmaker audio plugins disable KEY`**: Desabilita um plugin: ele continua na lista, e os efeitos que o usam são pulados com um aviso.
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio plugins enable KEY`**: Habilita um plugin (o padrão de todo plugin achado).
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio plugins list`**: Lista os plugins da última varredura (faz uma se nunca houve) com o estado de cada um.
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio plugins scan`**: Varre as pastas de plugins (as do sistema, só para leitura, e a do DMaker) e pergunta ao ffmpeg o que cada um expõe.
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio plugins show KEY`**: Mostra um plugin: a referência para a spec e os controles com faixa e padrão, lidos do próprio plugin.
  - `--json`: Saída em JSON, como a ferramenta MCP.

#### dmaker audio preset

Predefinições de efeitos de áudio que você salva por nome (a cadeia de efeitos já ajustada) para pôr em outros itens com `dmaker audio effect preset`. São as mesmas macros de `dmaker audio macro` (guardadas em assets/macros).

- **`dmaker audio preset list`**: Lista as predefinições que você salvou (as embutidas aparecem em `dmaker audio effects --json`).
  - `--json`: Saída em JSON, como a ferramenta MCP.
- **`dmaker audio preset remove PRESET_ID`**: Apaga uma predefinição salva. As embutidas não se apagam.
- **`dmaker audio preset save NAME`**: Salva uma cadeia de efeitos com um nome, na pasta de macros (assets/macros). O intervalo e o bypass de cada efeito não entram: a predefinição vale para qualquer item.
  - `--effect` / `-e` TEXTO: Um efeito em JSON, por exemplo '{"type": "highpass", "frequency_hz": 80}' (repetível). (pode repetir)
  - `--file` CAMINHO: Um arquivo JSON com a lista de efeitos da cadeia.
  - `--summary` TEXTO: Uma frase do que a predefinição faz.

#### dmaker audio recordings

Gravações do microfone no projeto: as que a aba deixou abertas, recuperar e pôr na linha do tempo.

- **`dmaker audio recordings list SPEC`**: Lista as gravações do projeto, com a duração que chegou ao disco e os pedaços que faltam.
  - `--unfinished`: Só as abertas (a aba fechou antes de parar).
  - `--json`: Saída em JSON.
- **`dmaker audio recordings recover SPEC`**: Finaliza uma gravação com o que chegou ao disco e a põe na linha do tempo (um passo do `dmaker undo`).
  - `--id` TEXTO: A gravação (padrão: a única que está aberta).
  - `--punch`: Aplica como punch-in, se a gravação abriu para regravar um trecho.

#### dmaker audio tempo

Andamento do projeto (BPM e compasso) e da música: a grade, a detecção do BPM e a música esticada até ela.

- **`dmaker audio tempo clear SPEC`**: Tira o andamento do projeto (a régua em compassos e as referências beat:/bar: deixam de existir).
- **`dmaker audio tempo detect SPEC`**: Sugere o BPM e o primeiro tempo do arquivo da música (e, com --apply, os grava num passo do histórico).
  - `--apply`: Grava o BPM e o primeiro tempo na música (por padrão só sugere).
  - `--json`: Saída em JSON.
- **`dmaker audio tempo grid SPEC`**: Lista os instantes da grade do andamento do projeto.
  - `--start` NÚMERO: Do instante (s). (padrão 0.0)
  - `--end` NÚMERO: Até o instante (s); padrão: o fim do vídeo.
  - `--level` TEXTO: beat (cada tempo) ou bar (cada início de compasso). (padrão beat)
  - `--json`: Saída em JSON.
- **`dmaker audio tempo music SPEC`**: Define o andamento da música e se ela é esticada até o do projeto.
  - `--bpm` NÚMERO: O andamento da música, em batidas por minuto.
  - `--beat-offset` NÚMERO: Onde cai o primeiro tempo dentro do arquivo (s).
  - `--stretch` / `--no-stretch`: Estica a música, sem mudar o tom, até o andamento do projeto.
- **`dmaker audio tempo set SPEC`**: Define o andamento do projeto (ou muda só os campos dados). Com ele valem `beat:<n>` e `bar:<n>` onde vale `marker:<texto>`, a régua em compassos e o encaixe da interface.
  - `--bpm` NÚMERO: Batidas por minuto (de 20 a 400).
  - `--time-signature` TEXTO: Fórmula de compasso: 4/4, 3/4, 6/8...
  - `--offset` TEXTO: Onde cai o tempo 1, em segundos do vídeo final (ou marker:<texto>).
- **`dmaker audio tempo show SPEC`**: Mostra o andamento do projeto e o da música.
  - `--json`: Saída em JSON.

#### dmaker batch

Lote: um vídeo por linha de uma planilha (CSV, XLSX ou JSON) sobre um modelo de projeto.

- **`dmaker batch pause LOTE`**: Pede a um lote em andamento (em outra janela) que pare depois do vídeo que está renderizando.
- **`dmaker batch resume LOTE`**: Continua o lote: renderiza o que falta, o que falhou e o que mudou no projeto. O que já saiu e continua igual não é refeito.
  - `--rows` TEXTO: Só estes vídeos (números da tabela), ex.: 2,4.
  - `--force` / `--no-force`: Refaz também os vídeos que já estão prontos.
- **`dmaker batch run TEMPLATE SHEET`**: Valida, cria um projeto por linha e renderiza tudo em output/<lote>/. Ctrl+C interrompe; retome com `dmaker batch resume`.
  - `--lote` TEXTO: Nome do lote (pasta em output/). Padrão: o da planilha.
  - `--name-column` TEXTO: Coluna cujo texto dá nome ao arquivo de cada vídeo.
  - `--skip-invalid`: Segue sem as linhas com problema, em vez de parar.
  - `--preview` / `--no-preview`: Prévias rápidas em baixa resolução.
  - `--preset` TEXTO: Sobrescreve o formato de saída do modelo.
  - `--replace` / `--no-replace`: Refaz um lote de mesmo nome a partir da planilha atual (o que não mudou não é refeito).
- **`dmaker batch status [LOTE]`**: Mostra o relatório de um lote (o que saiu, o que falhou e por quê) ou a lista de lotes.
- **`dmaker batch validate TEMPLATE SHEET`**: Confere a planilha contra o modelo sem renderizar nada: campo faltando, arquivo inexistente, texto que não cabe e travessão. Sai com erro se alguma linha tem problema.
  - `--name-column` TEXTO: Coluna cujo texto dá nome ao arquivo de cada vídeo.

#### dmaker dub

Dublagem: traduz a fala de um vídeo ou áudio e a refaz, com a voz clonada de quem fala, no idioma alvo.

- **`dmaker dub prepare FILE`**: Separa a voz, transcreve, parte em frases e traduz; grava o projeto `.dub.json` para você revisar.
  - `--to` TEXTO: Idioma alvo (en, es, fr, de, it, pt...). (obrigatória)
  - `--from` TEXTO: Idioma da fala original. (padrão pt)
  - `--speaker` TEXTO: per_speaker (padrão: separa quem fala e usa uma voz clonada por pessoa), per_segment (clona a voz de cada fala) ou single (um clone para o arquivo).
  - `--speakers` NÚMERO: Quantas pessoas falam (força a separação de falantes; sem isso o áudio decide). Só no modo per_speaker.
  - `--voice` TEXTO: Voz da biblioteca no lugar da clonada.
  - `--keep-original` NÚMERO: Mantém a voz original por baixo, em dB (ex.: -18). Sem isso, só a dublada.
  - `--glossary` TEXTO: Termo que não se traduz (repita a opção para vários). (pode repetir)
  - `--brand` TEXTO: Marca cujo dicionário de pronúncia vale.
  - `--project` CAMINHO: Onde gravar o projeto (padrão: output/dublagem/<nome>.<idioma>.dub.json).
  - `--fit` TEXTO: Quando a fala traduzida não cabe no tempo: voz (acelera a voz, o padrão), video (estica o vídeo naquele trecho, até 1,3x) ou misto (acelera a voz até 1,15x e estica o vídeo no resto). (padrão voz)
  - `--overwrite`: Prepara de novo mesmo que o projeto .dub.json já exista, apagando as traduções revisadas e as falas travadas. Sem isto, o comando recusa.
  - `--device` TEXTO: auto | cpu | cuda (padrão auto)
- **`dmaker dub render PROJECT`**: Gera a dublagem: sintetiza as traduções com a voz de cada falante e monta com o fundo original.
  - `--out` CAMINHO: Arquivo de saída (padrão: output/dublagem/<nome>.<idioma>.<ext>).
  - `--steps` NÚMERO: Passos de síntese do OmniVoice (padrão 16).
  - `--draft` / `--no-draft`: Rascunho: 8 passos no OmniVoice (metade do tempo).
  - `--fit` TEXTO: Quando a fala traduzida não cabe no tempo: voz (acelera a voz, o padrão), video (estica o vídeo naquele trecho, até 1,3x) ou misto (acelera a voz até 1,15x e estica o vídeo no resto). Vale só para esta geração; sem isso vale o `fit_mode` do projeto.
  - `--stems` / `--no-stems`: Exporta também as trilhas separadas (voz dublada, fundo e voz original) em WAV.
  - `--zip`: Com --stems, junta as trilhas num .zip.
  - `--device` TEXTO: auto | cpu | cuda (padrão auto)
- **`dmaker dub retranslate PROJECT`**: Traduz de novo as falas do projeto que não estão travadas (`locked`), sem tocar nas travadas.
  - `--device` TEXTO: auto | cpu | cuda (padrão auto)
- **`dmaker dub run FILE`**: Prepara e gera a dublagem de uma vez (é o que `dmaker dub ARQUIVO --to en` faz).
  - `--to` TEXTO: Idioma alvo (en, es, fr, de, it, pt...). (obrigatória)
  - `--from` TEXTO: Idioma da fala original. (padrão pt)
  - `--speaker` TEXTO: per_speaker (padrão: separa quem fala e usa uma voz clonada por pessoa), per_segment (clona a voz de cada fala) ou single (um clone para o arquivo).
  - `--speakers` NÚMERO: Quantas pessoas falam (força a separação de falantes; sem isso o áudio decide). Só no modo per_speaker.
  - `--voice` TEXTO: Voz da biblioteca no lugar da clonada.
  - `--keep-original` NÚMERO: Mantém a voz original por baixo, em dB (ex.: -18).
  - `--glossary` TEXTO: Termo que não se traduz (repita a opção). (pode repetir)
  - `--brand` TEXTO: Marca cujo dicionário de pronúncia vale.
  - `--out` CAMINHO: Arquivo de saída da dublagem.
  - `--project` CAMINHO: Onde gravar o projeto .dub.json.
  - `--steps` NÚMERO: Passos de síntese do OmniVoice (padrão 16).
  - `--draft` / `--no-draft`: Rascunho: 8 passos no OmniVoice (metade do tempo).
  - `--fit` TEXTO: Quando a fala traduzida não cabe no tempo: voz (acelera a voz, o padrão), video (estica o vídeo naquele trecho, até 1,3x) ou misto (acelera a voz até 1,15x e estica o vídeo no resto). (padrão voz)
  - `--overwrite`: Prepara de novo mesmo que o projeto .dub.json já exista, apagando as traduções revisadas e as falas travadas. Sem isto, o comando recusa.
  - `--device` TEXTO: auto | cpu | cuda (padrão auto)
- **`dmaker dub stems PROJECT`**: Exporta as trilhas separadas da dublagem (voz dublada, fundo e voz original) para remixar em outro editor.
  - `--out-dir` CAMINHO: Pasta das trilhas (padrão: output/dublagem/<nome>.<idioma>.trilhas).
  - `--zip`: Junta as três trilhas num .zip ao lado da pasta.
  - `--steps` NÚMERO: Passos de síntese do OmniVoice (padrão 16).
  - `--draft` / `--no-draft`: Rascunho: 8 passos no OmniVoice (metade do tempo).
  - `--device` TEXTO: auto | cpu | cuda (padrão auto)

#### dmaker html

Composições em HTML: confere um quadro de uma composição antes de renderizar o vídeo.

- **`dmaker html frame SRC`**: Renderiza um quadro da composição, direto no instante pedido, em PNG com fundo transparente.
  - `--at` NÚMERO: Instante da composição, em segundos. (padrão 0.0)
  - `--size` TEXTO: Tamanho da página, LARGURAxALTURA em px na base 1080 (como a área da região). (padrão 1080x1920)
  - `--out` CAMINHO: PNG de saída (padrão: output/html/<nome>_<instante>s.png).
  - `--duration` NÚMERO: Duração da composição em segundos (a página lê dmaker.duration). (padrão 5.0)
  - `--fps` NÚMERO: Quadros por segundo da composição. (padrão 30.0)
  - `--scale` NÚMERO: Pixels de saída por px da página (0,5 gera a metade). (padrão 1.0)
  - `--brand` TEXTO: Marca cujas cores e fonte a página recebe.
  - `--data` TEXTO: Dados para a página (dmaker.data), em JSON.
  - `--background` TEXTO: Cor lisa por baixo, para ver o transparente (ex.: #808080).

#### dmaker image

Imagens geradas a partir de uma descrição, no computador e sem internet (precisa do extra `imagem` e do modelo).

- **`dmaker image generate DESCRIPTION`**: Gera imagens a partir de uma descrição. Cada imagem leva minutos; a mesma geração volta do cache.
  - `--format` TEXTO: Formato da imagem: 9:16, 1:1, 4:5, 16:9 (perto de 1 megapixel). (padrão 9:16)
  - `--seed` NÚMERO: Semente: a mesma descrição com a mesma semente dá a mesma imagem. (padrão 1)
  - `--variations` NÚMERO: Quantas imagens gerar (de 1 a 4; as sementes seguem em sequência). (padrão 1)
  - `--portrait`: Põe a descrição no molde do retrato da persona realista (de frente, cintura para cima, luz uniforme).
  - `--steps` NÚMERO: Passos da difusão (o modelo é destilado para 4). (padrão 4)
  - `--out-dir` CAMINHO: Pasta de saída (padrão: output/imagens).
  - `--translate` / `--no-translate`: Traduz a descrição para o inglês antes de gerar (o gerador acerta bem mais os detalhes em inglês). --no-translate manda o texto como veio. (ligada por padrão)
  - `--english` TEXTO: O texto em inglês já pronto: vai ao modelo como está, sem tradução (a descrição continua nos metadados).

#### dmaker infographics

Infográficos prontos (contador, barra, linha, imagem, etiqueta, grifo, emoji): lista, vê um quadro e põe no projeto.

- **`dmaker infographics add PROJECT_NAME NAME`**: Põe o infográfico nas sobreposições do projeto e salva. Sem região, ele entra na área própria do modelo.
  - `--param` / `-p` TEXTO: Um parâmetro, como ate=10000 (repita para vários). (pode repetir)
  - `--data` TEXTO: Os parâmetros em JSON (os --param valem por cima).
  - `--start` NÚMERO: Quando entra, em segundos. (padrão 0.0)
  - `--end` NÚMERO: Quando sai (padrão: o fim do vídeo).
  - `--region` TEXTO: Região do projeto onde o modelo entra (ex.: topo).
- **`dmaker infographics frame NAME`**: Renderiza um quadro do infográfico com os valores pedidos, em PNG, pelo mesmo renderizador do vídeo.
  - `--param` / `-p` TEXTO: Um parâmetro, como ate=10000 (repita para vários). (pode repetir)
  - `--data` TEXTO: Os parâmetros em JSON (os --param valem por cima).
  - `--at` NÚMERO: Instante, em segundos (padrão: o modelo já desenhado).
  - `--size` TEXTO: LARGURAxALTURA da página, em px na base 1080 (padrão: o do modelo).
  - `--out` CAMINHO: PNG de saída (padrão: output/html/<nome>_<instante>s.png).
  - `--brand` TEXTO: Marca cujas cores, fonte e cantos o modelo recebe.
  - `--background` TEXTO: Cor lisa por baixo, para ver o transparente. (padrão #0F172A)
- **`dmaker infographics list [NAME]`**: Lista os infográficos prontos e, dado um nome, os parâmetros que ele aceita.

#### dmaker looks

Looks: acabamentos visuais prontos por nome (cinema, quente, frio...) e a folha de contato de cada um.

- **`dmaker looks list`**: Lista os looks aceitos em `look` (no projeto e no trecho) e o que cada um faz.
  - `--brand` TEXTO: Soma os looks desta marca (os dela valem no lugar).
- **`dmaker looks sheet NAME`**: Folha de contato: a mesma cena de teste sem acabamento e com o look (JPEG), da esquerda para a direita.
  - `--brand` TEXTO: Soma os looks desta marca.
  - `--out-dir` CAMINHO: Pasta de saída (padrão: output/looks).

#### dmaker manual

Manual: regenera as partes automáticas (referência, docs/ia) e exporta em PDF e HTML.

- **`dmaker manual build`**: Regenera o que o manual tira do código (comandos, ferramentas MCP, campos da spec, índice) e `docs/ia`.
  - `--check`: Só confere: sai com erro se `build` mudaria algum arquivo.
- **`dmaker manual export`**: Exporta o manual em HTML de página única e PDF, com as imagens e o sumário navegável.
  - `--pdf`: Só o PDF (sem nenhuma opção, gera os dois).
  - `--html`: Só o HTML de página única.
  - `--out` CAMINHO: Pasta de saída (padrão: output/manual).

#### dmaker markers

Marcadores da linha do tempo (trilha MK): ver, acrescentar, importar e exportar o .txt do Audacity e gerar regulares.

- **`dmaker markers add SPEC`**: Acrescenta um marcador (um instante com --at, ou uma região com --start e --end).
  - `--at` NÚMERO: Instante do marcador, em segundos do vídeo final.
  - `--start` NÚMERO: Início de uma região (use com --end).
  - `--end` NÚMERO: Fim de uma região (use com --start).
  - `--text` TEXTO: Texto do marcador.
  - `--color` TEXTO: Cor #RRGGBB.
  - `--group` TEXTO: Trilha de marcadores (vazio = a padrão).
- **`dmaker markers export SPEC`**: Exporta os marcadores no formato do Audacity (Arquivo > Importar > Rótulos), com seis casas decimais.
  - `--out` CAMINHO: Arquivo .txt de saída (padrão: output/<projeto>-marcadores.txt).
  - `--group` TEXTO: Só esta trilha (vazio = a padrão); sem a opção, todas.
  - `--newline` TEXTO: Quebra de linha: auto (a do sistema, como o Audacity), lf ou crlf. (padrão auto)
- **`dmaker markers import SPEC FILE`**: Importa o .txt de marcadores do Audacity (início, fim e texto separados por tabulação). Os tempos valem para o vídeo final; linha ilegível é pulada com aviso.
  - `--group` TEXTO: Trilha de marcadores que recebe (vazio = a padrão).
  - `--replace` / `--no-replace`: Troca o que a trilha já tinha em vez de acrescentar.
- **`dmaker markers list SPEC`**: Lista os marcadores do projeto, por trilha (grupo), com o tempo, a cor e o texto.
- **`dmaker markers regular SPEC`**: Gera marcadores regulares (a cada N segundos ou em N partes iguais), como o Regular Interval Labels do Audacity.
  - `--interval` NÚMERO: Segundos entre os marcadores (ou use --parts).
  - `--parts` NÚMERO: Quantas partes iguais (ou use --interval).
  - `--start` NÚMERO: Onde começar, em segundos. (padrão 0.0)
  - `--end` NÚMERO: Onde terminar (padrão: o fim do vídeo).
  - `--prefix` TEXTO: Texto antes do número (ex.: 'Parte ').
  - `--first-number` NÚMERO: Número do primeiro marcador. (padrão 1)
  - `--digits` NÚMERO: Casas do número (2 dá 01, 02...). (padrão 1)
  - `--group` TEXTO: Trilha de marcadores (vazio = a padrão).
  - `--color` TEXTO: Cor #RRGGBB.
  - `--kind` TEXTO: region (cobre o intervalo) ou instant (marca o começo). (padrão region)
  - `--replace` / `--no-replace`: Troca o que a trilha já tinha.
- **`dmaker markers remove SPEC REF`**: Remove um marcador pelo número ou pelo texto (`marker:refrão`, ou `marker:grupo/refrão`).

#### dmaker models

Modelos de IA em cache/models: ver o que está baixado e quanto ocupa, baixar, apagar e limpar sobras.

- **`dmaker models download MODEL_ID`**: Baixa o modelo (se faltar) e confere que ficou inteiro. Os de ~3 GB levam minutos.
- **`dmaker models list`**: Lista os modelos com estado, tamanho medido em disco, licença e para que servem, mais as sobras.
- **`dmaker models prune`**: Apaga as sobras: pastas e arquivos em cache/models que nenhum modelo do DMaker usa.
  - `--yes`: Apaga sem perguntar.
- **`dmaker models remove MODEL_ID`**: Apaga o modelo do disco, dizendo antes quais funções dependem dele.
  - `--yes`: Apaga sem perguntar.

#### dmaker persona

Personas: personagens reutilizáveis (ilustrados 2D, personagens 3D e fotos que falam) que falam no vídeo, em tela cheia ou num canto.

- **`dmaker persona create NAME`**: Cria uma persona.
  - `--kind` TEXTO: Tipo: 2d (ilustrada), 3d (personagem 3D) ou realistic (uma foto que fala). (padrão 2d)
  - `--voice` TEXTO: Id da voz (veja `dmaker voice list`).
  - `--photo` CAMINHO: A foto da persona realista (.jpg ou .png, lado menor de pelo menos 512 px).
  - `--skin` TEXTO: Tom de pele, #RRGGBB.
  - `--hair-color` TEXTO: Cor do cabelo, #RRGGBB.
  - `--hair-style` TEXTO: Estilo do cabelo: short, long ou bun.
  - `--eye-color` TEXTO: Cor dos olhos, #RRGGBB.
  - `--outfit-color` TEXTO: Cor da roupa, #RRGGBB.
- **`dmaker persona edit PERSONA_ID`**: Muda o nome, a voz ou a aparência de uma persona sua (só o que for dado muda).
  - `--name` TEXTO: Novo nome.
  - `--voice` TEXTO: Nova voz (id da biblioteca).
  - `--skin` TEXTO: Tom de pele, #RRGGBB.
  - `--hair-color` TEXTO: Cor do cabelo, #RRGGBB.
  - `--hair-style` TEXTO: Estilo do cabelo: short, long ou bun.
  - `--eye-color` TEXTO: Cor dos olhos, #RRGGBB.
  - `--outfit-color` TEXTO: Cor da roupa, #RRGGBB.
- **`dmaker persona list`**: Lista as personas: as prontas e as suas.
- **`dmaker persona remove PERSONA_ID`**: Apaga uma persona sua. As prontas não podem ser apagadas.
- **`dmaker persona show PERSONA_ID`**: Mostra uma persona: aparência, voz e o que ela sabe fazer (expressões e gestos).

#### dmaker release

Monta os instaladores do DMaker (Windows e Linux) e os publica na aba Releases do GitHub.

- **`dmaker release build`**: Gera o instalador e as partes em releases/v<versão>, com o SHA-256 de cada arquivo e as notas da release.
  - `--plataforma` TEXTO: Sistema do instalador: windows, linux ou todas. (padrão todas)
  - `--pasta` CAMINHO: Raiz principal do DMaker: de lá vêm os binários, os modelos e a ferramenta do instalador, e nela ficam releases/v<versão> e os downloads. Padrão: o clone atual.
  - `--sem-modelo` TEXTO: Não leva este modelo no pacote (ele baixa no primeiro uso). Repita para vários. Ex.: --sem-modelo omnivoice. (pode repetir)
  - `--manter-trabalho`: Não apaga a pasta de trabalho no fim.
- **`dmaker release publish`**: Sobe os instaladores de releases/v<versão> para a release do GitHub (a tag precisa existir). Pode ser repetido.
  - `--versao` TEXTO: O nome da versão, o mesmo da tag (2 para a tag v2, pacote 2.0.0). (obrigatória)
  - `--pasta` CAMINHO: Raiz principal do DMaker, onde está releases/v<versão>. Padrão: o clone atual.

#### dmaker sfx

Efeitos sonoros curtos (whoosh, pop, clique...) para pôr num instante do vídeo: ver e gerar a biblioteca.

- **`dmaker sfx build`**: Sintetiza de novo os sons da biblioteca (determinístico: o mesmo código gera os mesmos arquivos) e o LICENSES. Só é preciso ao mudar uma receita em `sfx/synth.py`.
  - `--out` CAMINHO: Pasta de saída (padrão: assets/sfx, a biblioteca do DMaker).
- **`dmaker sfx list`**: Lista os sons da biblioteca (nomes que a spec aceita em `audio.sfx` e em `sound`).

#### dmaker transitions

Transições entre trechos: a lista e a folha de contato (prévia) de cada uma.

- **`dmaker transitions list`**: Lista as transições aceitas em `transition.type` e o que cada uma faz.
  - `--kind` TEXTO: movimento | xfade
- **`dmaker transitions sheet NAME`**: Folha de contato da transição: os quadros da troca entre dois clipes sintéticos (PNG).
  - `--curve` TEXTO: linear | ease | spring | all (padrão linear)
  - `--out-dir` CAMINHO: Pasta de saída (padrão: output/transitions).

#### dmaker voice

Voz: narração por texto, clonagem de voz e voz projetada por descrição (modelo local OmniVoice).

- **`dmaker voice clone NAME REFERENCE`**: Cria uma voz clonada a partir de uma gravação.
  - `--text` TEXTO: O que é dito na gravação (sem isso, o Whisper transcreve).
  - `--brand` TEXTO: Marca dona da voz.
  - `--language` TEXTO: (padrão pt)
- **`dmaker voice convert FILE`**: Troca a voz de uma gravação pela de uma voz da biblioteca, mantendo ritmo, pausas, entonação e o fundo.
  - `--voice` TEXTO: Voz da biblioteca que vai falar no lugar (clonada ou desenhada). (obrigatória)
  - `--start` NÚMERO: Início do trecho (s no arquivo).
  - `--end` NÚMERO: Fim do trecho (s no arquivo).
  - `--out` CAMINHO: Arquivo de saída (padrão: output/troca-de-voz/<nome>.<voz>-<id>.<ext>).
- **`dmaker voice design NAME`**: Cria uma voz descrevendo como ela soa (sem gravação).
  - `--gender` TEXTO: male | female (masculino | feminino)
  - `--age` TEXTO: child, teenager, young adult, middle-aged, elderly
  - `--pitch` TEXTO: very low pitch ... very high pitch (grave ... agudo)
  - `--accent` TEXTO: ex.: british accent, portuguese accent
  - `--whisper` / `--no-whisper`: Voz sussurrada.
  - `--instruct` TEXTO: Descrição completa, ex.: 'female, low pitch'.
  - `--brand` TEXTO: Marca dona da voz.
  - `--language` TEXTO: (padrão pt)
- **`dmaker voice fix FILE`**: Regrava um trecho de fala com a voz do próprio falante (corrige uma palavra sem gravar de novo).
  - `--text` TEXTO: O que deve ser dito no lugar (texto certo). (obrigatória)
  - `--find` TEXTO: Texto errado como foi dito (sem diferenciar acento nem maiúscula).
  - `--occurrence` NÚMERO: Qual ocorrência de --find (1, 2...).
  - `--start` NÚMERO: Início do trecho errado (s no arquivo).
  - `--end` NÚMERO: Fim do trecho errado (s no arquivo).
  - `--search-from` NÚMERO: Com --find, só transcreve a partir daqui (s); poupa tempo em vídeos longos.
  - `--search-to` NÚMERO: Com --find, só transcreve até aqui (s).
  - `--voice` TEXTO: Voz da biblioteca. Sem ela, clona a voz do próprio falante.
  - `--no-expand`: Fala só o trecho trocado, sem as palavras vizinhas.
  - `--save-voice` TEXTO: Guarda a voz clonada do falante na biblioteca com este nome.
  - `--language` TEXTO: Idioma da fala. (padrão pt)
  - `--brand` TEXTO: Marca cujo dicionário de pronúncia vale.
  - `--steps` NÚMERO: Passos de síntese do OmniVoice (padrão 16).
  - `--draft` / `--no-draft`: Rascunho: 8 passos no OmniVoice (metade do tempo).
  - `--seed` NÚMERO: Semente: mesma semente, mesma fala.
  - `--out` CAMINHO: Arquivo de saída (padrão: output/correcao/<nome>.corrigido.<ext>).
  - `--device` TEXTO: auto | cpu | cuda (padrão auto)
- **`dmaker voice list`**: Lista as vozes da biblioteca.
  - `--brand` TEXTO: Só as vozes dessa marca e as sem marca.
- **`dmaker voice preview VOICE_ID`**: Gera uma amostra curta da voz para ouvir antes de usar.
  - `--text` TEXTO: Frase de teste (padrão: uma frase curta no idioma da voz).
  - `--out` CAMINHO
- **`dmaker voice remove VOICE_ID`**: Apaga uma voz da biblioteca.
- **`dmaker voice say [TEXT]`**: Narra um texto. Sem --voice usa a voz automática do OmniVoice (ou a de DMAKER_DEFAULT_VOICE); as vozes prontas (dora, alex, santa) usam o Kokoro, rápido; clones e vozes projetadas usam o OmniVoice (lento na CPU). O resultado de cada fala fica em cache. Toda fala sai com marca d'água inaudível e o arquivo com uma etiqueta de procedência (confira com `dmaker voice verify`).
  - `--out` CAMINHO: Arquivo de saída: .wav, .mp3 ou .m4a.
  - `--voice` TEXTO: Id de uma voz (dmaker voice list): dora, alex, santa ou uma sua.
  - `--file` CAMINHO: Arquivo .txt com o roteiro.
  - `--language` TEXTO: Idioma (pt, en, es...). Padrão: o da voz, ou pt.
  - `--instruct` TEXTO: Descrição da voz, ex.: 'female, low pitch'.
  - `--speed` NÚMERO: Velocidade da fala (1.0 normal, 1.2 mais rápida). (padrão 1.0)
  - `--seed` NÚMERO: Semente: mesma semente, mesma fala.
  - `--steps` NÚMERO: Passos de síntese do OmniVoice (padrão 16, como no VoiceStudio; 32 para máxima qualidade).
  - `--srt` / `--no-srt`: Grava um .srt com o tempo de cada fala.
  - `--draft` / `--no-draft`: Rascunho: 8 passos no OmniVoice (metade do tempo, mais áspero).
  - `--raw` / `--no-raw`: Voz crua do modelo, sem o acabamento broadcast.
  - `--device` TEXTO: auto | cpu | cuda (padrão auto)
  - `--brand` TEXTO: Marca cujo dicionário de pronúncia vale (padrão: a da voz).
  - `--watermark` / `--no-watermark`: Marca d'água inaudível e etiqueta de procedência no arquivo (ligadas por padrão; --no-watermark ou DMAKER_WATERMARK=0 desligam as duas). (ligada por padrão)
- **`dmaker voice verify FILE`**: Confere se o arquivo tem voz gerada por IA do DMaker: lê a etiqueta de procedência e, sem ela, analisa a marca d'água do áudio. Responde em três níveis: encontrada, indício (inconclusivo) ou não encontrada.
  - `--audio`: Analisa também o áudio quando há etiqueta (demora cerca de meio segundo por segundo).
- **`dmaker voice words FILE`**: Lista o que foi dito com o tempo de cada trecho, para escolher o que corrigir com `voice fix`.
  - `--start` NÚMERO: Início do trecho a transcrever (s no arquivo).
  - `--end` NÚMERO: Fim do trecho a transcrever (s no arquivo).
  - `--language` TEXTO: Idioma da fala. (padrão pt)
  - `--words`: Uma palavra por linha, com início e fim.

#### dmaker voice lexicon

Dicionário de pronúncia: como a voz fala cada termo (global ou por marca).

- **`dmaker voice lexicon add TERM SPOKEN`**: Cadastra ou troca a pronúncia de um termo num idioma. Só a fala muda; legendas mantêm o texto escrito.
  - `--brand` TEXTO: Vale só para essa marca (padrão: global).
  - `--language` TEXTO: Idioma da fala em que vale (pt, en...). (padrão pt)
- **`dmaker voice lexicon list`**: Lista os termos: os globais e, com --brand, os da marca (que valem por cima).
  - `--brand` TEXTO: Mostra também os termos dessa marca.
  - `--language` TEXTO: Só esse idioma (padrão: todos).
- **`dmaker voice lexicon remove TERM`**: Tira um termo do dicionário, no idioma dado.
  - `--brand` TEXTO: Tira da marca (padrão: do global).
  - `--language` TEXTO: Idioma do termo a tirar. (padrão pt)

#### dmaker voice queue

Fila de narrações longas (audiobook, vários roteiros): roda em segundo plano e retoma de onde parou.

- **`dmaker voice queue add`**: Põe um roteiro no fim da fila. Quem executa é o `dmaker ui` aberto ou o `dmaker voice queue run`.
  - `--text` TEXTO: Texto a narrar (ou use --file).
  - `--file` CAMINHO: Roteiro em .txt, .md ou .docx, um capítulo por título.
  - `--voice` TEXTO: Id da voz (dmaker voice list). Sem ela, a voz padrão.
  - `--title` TEXTO: Nome do item e da pasta em output/narracoes.
  - `--draft` / `--no-draft`: Rascunho: 8 passos no OmniVoice (metade do tempo).
  - `--format` TEXTO: Formato dos áudios: wav ou mp3. (padrão wav)
  - `--language` TEXTO: Idioma (pt, en...). Padrão: o da voz.
  - `--speed` NÚMERO: Velocidade da fala (1.0 normal). (padrão 1.0)
  - `--brand` TEXTO: Marca cujo dicionário de pronúncia vale.
- **`dmaker voice queue cancel ITEM_ID`**: Cancela um item; o que estava em andamento para na próxima fala.
- **`dmaker voice queue list`**: Mostra a fila: estado, andamento e tempo estimado de cada item.
- **`dmaker voice queue pause ITEM_ID`**: Pausa um item sem perder o que já foi narrado.
- **`dmaker voice queue resume ITEM_ID`**: Devolve um item pausado à fila.
- **`dmaker voice queue run`**: Executa a fila em primeiro plano, um item por vez, e volta quando ela esvazia. Ctrl+C interrompe e o item em andamento retoma de onde parou na próxima execução.

<!-- dmaker:fim-gerado cli -->

### Ferramentas MCP

<!-- dmaker:gerado mcp -->

São 93 ferramentas. Um asterisco (\*) marca o parâmetro obrigatório. O texto completo de cada uma vem do próprio servidor (`dmaker mcp`).

- **`dmaker_guide`**: Manual de operação do DMaker: fluxo, referência da spec e regras da marca.
  Sem parâmetros.
- **`spec_schema`**: JSON Schema da spec de projeto (validação Pydantic).
  Sem parâmetros.
- **`search_manual`**: Busca no manual do DMaker, sem internet e por palavras: devolve os trechos que mais combinam com a pergunta, cada um com a seção, a nota e o texto, e a tarefa do manual que mais combina (o arquivo docs/ia dela traz o passo a passo).
  Parâmetros: `question`\* (texto), `limit` (inteiro, padrão 5).
- **`presets`**: Formatos de saída por plataforma, com tamanho, limite de duração e zonas seguras.
  Parâmetros: `platform` (texto).
- **`brands`**: Marcas (temas) disponíveis e suas cores, fontes e logos.
  Sem parâmetros.
- **`probe_media`**: Duração, tamanho, fps, áudio e orientação de vídeos, imagens e áudios.
  Parâmetros: `paths`\* (lista de texto).
- **`save_project`**: Valida e salva uma spec em projects/<name>/spec.json.
  Parâmetros: `name`\* (texto), `spec`\* (objeto).
- **`list_templates`**: Templates disponíveis (produto, depoimento, stories, vlog, tutorial, explicativo, casamento...) com os parâmetros de cada um.
  Sem parâmetros.
- **`new_from_template`**: Cria um projeto a partir de um template (ver `list_templates`) e parâmetros, sem escrever a spec inteira.
  Parâmetros: `template`\* (texto), `name`\* (texto), `params`\* (objeto).
- **`get_project`**: Lê a spec de um projeto (nome em projects/ ou caminho de spec.json).
  Parâmetros: `name_or_path`\* (texto).
- **`validate_project`**: Confere arquivos, calcula a duração final e lista avisos (limites da plataforma, marca).
  Parâmetros: `name_or_path`\* (texto).
- **`edit_project`**: Aplica uma edição pontual na linha do tempo e salva: split (cortar no cursor), remove, move, trim (aparar entrada/saída), duplicate, insert, overlay_span/overlay_remove/overlay_duplicate, set_field (muda um campo pelo caminho, ex.: "timeline.2.speed"), marker_add/marker_set/marker_remove (marcadores) e audio_effect (a cadeia de efeitos de áudio de um item: `action` add, remove, move, enable, disable, set ou preset (uma cadeia pronta do catálogo: `preset` é o id, ex. podcast_voice); ver `audio_effects`, ex.: {"type": "audio_effect", "action": "add", "target": "audio.voiceover.0", "effect": {"type": "amplify", "gain_db": 6}}).
  Parâmetros: `name`\* (texto), `op`\* (objeto).
- **`undo_edit`**: Desfaz a última edição gravada no projeto (de `edit_project`, das ferramentas de marcadores e de `undo_cut`): a spec volta exatamente a como estava antes.
  Parâmetros: `name`\* (texto).
- **`redo_edit`**: Refaz a última edição desfeita por `undo_edit`.
  Parâmetros: `name`\* (texto).
- **`edit_history`**: A lista dos passos do histórico de edições do projeto, do mais recente para o mais antigo: o que `undo_edit` desfaria (`undo`) e o que `redo_edit` refaria (`redo`), com o nome e a hora de cada um.
  Parâmetros: `name`\* (texto).
- **`audio_effects`**: O catálogo dos efeitos de áudio que qualquer item de áudio (clipe, voz gravada, narração, música, faixa externa, PiP) ou o master recebe em uma cadeia ordenada (`effects` na spec): para cada efeito, o tipo, o nome em português e no Audacity, o que faz e os parâmetros (tipo, unidade, padrão e faixa); também os campos comuns (`enabled`, `start`/`end` do intervalo) e os alvos aceitos.
  Parâmetros: `type` (texto), `brand` (texto).
- **`audio_effect_response`**: A resposta de frequência de um efeito de equalização (`bass_treble`, `graphic_eq`, `filter_curve_eq`, `highpass`, `lowpass`, `notch`, `low_shelf`, `high_shelf` ou `classic_filter`, ver `audio_effects`): o ganho em dB em cada frequência, de 20 Hz a 20 kHz em oitavas, por conta pura, sem rodar o ffmpeg.
  Parâmetros: `effect`\* (objeto), `points` (inteiro, padrão 256).
- **`audio_effect_presets`**: As macros de áudio (predefinições de efeitos): cadeias de efeitos com nome, que a pessoa salva uma vez e repete.
  Parâmetros: `action` (texto, padrão list), `label` (texto), `effects` (lista de objeto), `summary` (texto, padrão ), `id` (texto), `output` (objeto), `brand` (texto), `project` (texto), `target` (texto), `scope` (texto, padrão global).
- **`apply_macro`**: Aplica uma macro de áudio (ver `audio_effect_presets`) a uma pasta de arquivos de áudio ou a uma lista de arquivos: cada um passa pela cadeia da macro e sai em `out_dir`, no formato `format` (mp3, wav, flac, ogg, opus, m4a ou aiff; omitido, vale o da macro).
  Parâmetros: `macro`\* (texto), `inputs`\* (lista de texto), `out_dir`\* (texto), `format` (texto), `resume` (sim ou não, padrão não), `brand` (texto), `wait_seconds` (número, padrão 0).
- **`noise_profile`**: Pega o perfil de ruído de um trecho de um item de áudio, o primeiro passo da Redução de ruído (efeito `noise_reduction`, ver `audio_effects`).
  Parâmetros: `name`\* (texto), `profile` (texto), `target` (texto), `start` (número ou texto), `end` (número ou texto).
- **`audio_effect_action`**: Executa uma ação de um efeito de áudio (as que o catálogo `audio_effects` lista em `actions`): hoje `noise_gate` + `analyze_noise`, que mede o ruído de um trecho em que ninguém fala e sugere o limiar do gate (o nível do ruído mais 6 dB).
  Parâmetros: `name`\* (texto), `effect`\* (texto), `action`\* (texto), `target` (texto), `profile` (texto), `start` (número ou texto), `end` (número ou texto).
- **`audio_plugins`**: Plugins de efeito de terceiros (LV2 e LADSPA), como o Gerenciador de Plugins do Audacity.
  Parâmetros: `action` (texto, padrão list), `plugin` (texto).
- **`timeline_view`**: Vista da linha do tempo multitrilha do projeto (V2/V3... picture-in-picture, TX texto, GR imagem/barra de progresso, V1 trechos, A1 áudio dos clipes, A2... faixas externas, NAR narrações (duração real quando já sintetizadas, senão estimada), MUS música, CC legendas, MK marcadores: uma trilha por grupo, MK ou MK:<grupo>), com o intervalo de cada item já calculado.
  Parâmetros: `name`\* (texto).
- **`markers_import`**: Importa o `.txt` de marcadores do Audacity (uma linha por rótulo: início, fim e texto separados por tabulação, em segundos; a linha de frequência que começa com barra invertida, dos rótulos espectrais, também é lida) para o projeto, na trilha de marcadores `group` (vazio = a trilha padrão MK).
  Parâmetros: `name`\* (texto), `file`\* (texto), `group` (texto, padrão ), `replace` (sim ou não, padrão não).
- **`markers_export`**: Exporta os marcadores do projeto para o `.txt` do Audacity (início, fim e texto, com seis casas e ponto decimal; o instante repete o tempo nas duas colunas).
  Parâmetros: `name`\* (texto), `out` (texto), `group` (texto), `newline` ("auto" ou "lf" ou "crlf", padrão auto).
- **`markers_regular`**: Marcadores regulares (como o Regular Interval Labels do Audacity): a cada `interval` segundos OU em `parts` partes iguais, de `start` até `end` (padrão: o vídeo inteiro), numerados com `prefix`, a partir de `first_number` e com `digits` casas (prefixo 'Parte ' dá 'Parte 1', 'Parte 2').
  Parâmetros: `name`\* (texto), `interval` (número), `parts` (inteiro), `start` (número, padrão 0.0), `end` (número), `prefix` (texto, padrão ), `first_number` (inteiro, padrão 1), `digits` (inteiro, padrão 1), `group` (texto, padrão ), `color` (texto), `kind` ("region" ou "instant", padrão region), `replace` (sim ou não, padrão não).
- **`plan_multicam`**: Planeja o corte automático de um bloco `multicam` da spec: transcreve a câmera de áudio, reconhece as fases da cerimônia pela fala (termos ditos, ex.: consentimento, votos, alianças) e substitui o bloco pelos clipes concretos, alternando as câmeras pela cadência e atraindo os cortes para pausas da fala.
  Parâmetros: `name_or_path`\* (texto).
- **`autocut`**: Corta as pausas, os vícios de fala e as frases repetidas de uma gravação falada (use no lugar de transcrever e cortar clipe a clipe à mão).
  Parâmetros: `source`\* (texto), `name`\* (texto), `intensity` ("suave" ou "normal" ou "agressiva", padrão normal), `min_pause` (número, padrão 0.5), `breath` (número, padrão 0.15), `preset` (texto, padrão instagram/reels), `brand` (texto), `captions` (sim ou não, padrão sim), `language` (texto, padrão pt), `model` (texto, padrão small), `overwrite` (sim ou não, padrão não), `wait_seconds` (número, padrão 0).
- **`list_cuts`**: Lista o que o `autocut` removeu de um projeto: para cada corte, id, início e fim na gravação original, duração, motivo (silence, filler, repetition), as palavras tiradas e se já foi desfeito, mais a duração antes e depois.
  Parâmetros: `name_or_path`\* (texto).
- **`undo_cut`**: Desfaz um corte do `autocut` (id de list_cuts): o trecho removido volta ao projeto, juntando os clipes vizinhos, e as legendas voltam a incluir as palavras dele.
  Parâmetros: `name_or_path`\* (texto), `cut_id`\* (inteiro).
- **`validate_batch`**: Confere uma planilha de lote contra um modelo (template) SEM renderizar nada: campo obrigatório vazio, arquivo inexistente, número ou lista ilegível, texto que não cabe no espaço, travessão (regra da marca).
  Parâmetros: `template`\* (texto), `sheet`\* (texto), `name_column` (texto).
- **`run_batch`**: Gera vários vídeos de uma vez: um por linha da planilha, sobre o modelo.
  Parâmetros: `template`\* (texto), `sheet`\* (texto), `name` (texto), `name_column` (texto), `skip_invalid` (sim ou não, padrão não), `preview` (sim ou não, padrão não), `preset` (texto), `replace` (sim ou não, padrão não), `wait_seconds` (número, padrão 0).
- **`resume_batch`**: Retoma um lote pausado, interrompido ou com falhas: renderiza o que falta, o que falhou e o projeto que você corrigiu depois; o que já saiu com a mesma spec não é refeito. rows (números da tabela de batch_status) limita a certos vídeos e force=true refaz também os prontos.
  Parâmetros: `name`\* (texto), `rows` (lista de inteiro), `force` (sim ou não, padrão não), `wait_seconds` (número, padrão 0).
- **`pause_batch`**: Pede a um lote em andamento que pare depois do vídeo que está renderizando; nada é perdido e resume_batch continua de onde parou.
  Parâmetros: `name`\* (texto).
- **`batch_status`**: Relatório de um lote: para cada vídeo o estado (Pendente, Renderizando, Pronto, Falhou, Pulada), o arquivo de saída, o tempo e o motivo da falha; mais o resumo e a pasta de saída.
  Parâmetros: `name` (texto).
- **`list_projects`**: Projetos existentes em projects/.
  Sem parâmetros.
- **`render_project`**: Renderiza o projeto. preview=true gera uma versão rápida em baixa resolução para conferir. show_ui=true (padrão) abre a interface gráfica para o usuário acompanhar o andamento; use show_ui=false só se ele pedir para não abrir.
  Parâmetros: `name_or_path`\* (texto), `preview` (sim ou não, padrão não), `preset` (texto), `force` (sim ou não, padrão não), `guides` (sim ou não, padrão não), `no_captions` (sim ou não, padrão não), `segments` (texto), `wait_seconds` (número, padrão 600), `show_ui` (sim ou não, padrão sim).
- **`export_project`**: Exporta o projeto para vários presets (ex.: instagram/reels, youtube/shorts).
  Parâmetros: `name_or_path`\* (texto), `presets`\* (lista de texto), `wait_seconds` (número, padrão 900), `show_ui` (sim ou não, padrão sim).
- **`audio_presets`**: Formatos de arquivo de áudio (audio/wav, audio/mp3, audio/flac, audio/ogg, audio/opus, audio/m4a, audio/aiff) com o padrão de cada um (taxa, canais, profundidade ou taxa de bits) e os alvos de loudness (redes -14, podcast -16, broadcast -23 LUFS).
  Sem parâmetros.
- **`audio_export`**: Exporta o ÁUDIO do projeto para um arquivo, sem imagem: WAV, MP3, FLAC, OGG, Opus, M4A ou AIFF.
  Parâmetros: `name`\* (texto), `preset` (texto), `mode` ("mix" ou "regions" ou "stems" ou "selection", padrão mix), `out` (texto), `out_dir` (texto), `group` (texto), `pauses` (sim ou não, padrão não), `numbered` (sim ou não, padrão não), `start` (número ou texto), `end` (número ou texto), `tracks` (lista de texto), `loudness` (texto ou número), `sample_rate` (inteiro), `channels` (inteiro), `bit_depth` (inteiro), `bitrate_k` (inteiro), `bitrate_mode` ("cbr" ou "vbr" ou "abr"), `quality` (número), `wait_seconds` (número, padrão 600).
- **`import_raw_audio`**: Importa áudio bruto (PCM sem cabeçalho, o 'Import Raw Data' do Audacity) para um projeto: converte `src` num WAV na pasta do projeto e o põe em audio.voiceover (voz gravada) em `start` segundos.
  Parâmetros: `name`\* (texto), `src`\* (texto), `encoding` ("s8" ou "u8" ou "s16" ou "u16" ou "s24" ou "s32" ou "f32" ou "f64" ou "ulaw" ou "alaw", padrão s16), `byte_order` ("little" ou "big", padrão little), `channels` (inteiro, padrão 1), `sample_rate` (inteiro, padrão 44100), `offset_bytes` (inteiro, padrão 0), `percent` (número, padrão 100.0), `start` (número, padrão 0.0), `volume` (número, padrão 1.0), `wav_name` (texto), `overwrite` (sim ou não, padrão não).
- **`audio_analyzers`**: O catálogo dos analisadores de áudio (as funções Analyze do Audacity): Contraste (fala contra fundo, critério de 20 dB), Achar Clipping, Medir RMS, Espectro de Frequência (espectro, autocorrelação, cepstro; CSV e PNG), Marcar Sons, Achar Batidas e Exportar Amostras.
  Parâmetros: `type` (texto).
- **`audio_recordings`**: As gravações do microfone de um projeto (a interface grava pelo navegador e manda o som em pedaços de um segundo para `projects/<nome>/recordings/<id>/`).
  Parâmetros: `name`\* (texto), `action` (texto, padrão list), `id` (texto), `unfinished` (sim ou não, padrão não).
- **`audio_generators`**: O catálogo dos geradores de som (o menu Gerar do Audacity): Tom (senoidal, quadrada, dente de serra, quadrada sem aliasing), Chirp (varredura linear ou log), Ruído (branco, rosa, marrom), Tons DTMF, Silêncio, Pluck, Tambor de Risset, Faixa de ritmo e Importar amostras (um texto com um valor por linha).
  Parâmetros: `type` (texto).
- **`audio_generate`**: Gera um som solto e o grava num WAV (estéreo, ponto flutuante de 32 bits): `generator` é o tipo (veja `audio_generators`), `params` os parâmetros dele (os que faltam ficam no padrão), `duration` os segundos (sem ela vale a que o gerador pede) e `out` o arquivo .wav de destino.
  Parâmetros: `generator`\* (texto), `out`\* (texto), `params` (objeto), `duration` (número), `overwrite` (sim ou não, padrão não).
- **`audio_analyze`**: Analisa o áudio de um projeto sem mudar o som e devolve o resultado estruturado.
  Parâmetros: `name`\* (texto), `analyzer`\* (texto), `target` (texto), `file` (texto), `start` (número ou texto), `end` (número ou texto), `params` (objeto), `mark` (sim ou não), `group` (texto), `out` (texto).
- **`cut_on_beat`**: Cortar no ritmo: para cada fronteira entre dois clipes, acha a batida da música mais perto (dentro de `tolerance` segundos) e diz quanto o corte andaria.
  Parâmetros: `name`\* (texto), `source` (texto, padrão audio.music), `tolerance` (número, padrão 0.2), `apply` (sim ou não, padrão não), `group` (texto), `params` (objeto).
- **`audio_tempo`**: O andamento (BPM) do projeto e da música.
  Parâmetros: `name`\* (texto), `action` (texto, padrão show), `apply` (sim ou não, padrão não), `start` (número), `end` (número), `level` (texto, padrão beat).
- **`job_status`**: Situação de um render em segundo plano (running | done | error | cancelled) e o resultado quando pronto.
  Parâmetros: `job_id`\* (texto).
- **`list_jobs`**: Jobs de render desta sessão e, se a interface estiver aberta, os dela também.
  Sem parâmetros.
- **`quick_edit`**: Edição rápida de um único vídeo: corte, formato e opcionais (legendas, logo, gancho, CTA, música).
  Parâmetros: `src`\* (texto), `preset` (texto, padrão instagram/reels), `start` (número, padrão 0.0), `end` (número), `reframe` (texto, padrão auto), `brand` (texto), `captions` (sim ou não, padrão não), `logo` (sim ou não, padrão não), `hook` (texto), `cta` (texto), `music` (texto), `preview` (sim ou não, padrão não), `wait_seconds` (número, padrão 600).
- **`sync_sources`**: Sincroniza câmeras/gravadores do mesmo evento pelo áudio: devolve, para cada arquivo, o instante do relógio da fonte principal em que ele começa (para usar em sources.<nome>.sync).
  Parâmetros: `master`\* (texto), `others`\* (lista de texto), `master_stream` (inteiro, padrão 0), `stream` (inteiro, padrão 0).
- **`transcribe_media`**: Transcreve um vídeo/áudio (Whisper local); salva .srt e .json.
  Parâmetros: `path`\* (texto), `language` (texto, padrão pt), `model` (texto, padrão small), `device` (texto, padrão cpu), `full` (sim ou não, padrão não).
- **`read_captions`**: Lê as legendas automáticas do projeto (captions.auto.json). mode=compact (padrão) devolve um resumo (digest) e só as cues suspeitas (baixa confiança, termo da marca, cue longa/curta, substituição pendente); mode=full devolve tudo, com tempo por palavra (gasta muito mais tokens num vídeo longo).
  Parâmetros: `name_or_path`\* (texto), `mode` ("compact" ou "full", padrão compact), `limit` (inteiro, padrão 40).
- **`fix_captions`**: Corrige o texto de palavras das legendas automáticas: pares {"errado": "certo"} aplicados a todas as cues do projeto (sem acento/caixa).
  Parâmetros: `name_or_path`\* (texto), `replacements`\* (objeto).
- **`contact_sheet`**: Grade de quadros do vídeo inteiro numa única imagem, para revisar composição e texto.
  Parâmetros: `video`\* (texto), `cols` (inteiro, padrão 3), `rows` (inteiro, padrão 3), `width` (inteiro, padrão 320).
- **`qa_report`**: Relatório de QA em texto: checagens automáticas que não precisam de olho humano (zona segura, ritmo de leitura, sobreposições, contraste, legendas e, com output=true, a saída renderizada: duração, resolução, quadros pretos, silêncio, loudness, som estourado (clipping, com o instante) e, havendo música, o contraste entre a fala e a música).
  Parâmetros: `name_or_path`\* (texto), `output` (sim ou não, padrão sim).
- **`frames`**: Quadros em instantes específicos do vídeo (segundos), devolvidos como imagens.
  Parâmetros: `video`\* (texto), `times`\* (lista de número), `width` (inteiro, padrão 540).
- **`render_html_frame`**: Renderiza um quadro de uma composição HTML (a animação que você escreveu em HTML, CSS e JavaScript, inclusive three.js e Lottie) no instante `at`, direto nele, e devolve a imagem.
  Parâmetros: `src`\* (texto), `at` (número, padrão 0.0), `size` (texto, padrão 1080x1920), `duration` (número, padrão 5.0), `data` (objeto), `brand` (texto), `project` (texto), `background` (texto, padrão #808080).
- **`add_html_overlay`**: Põe uma composição HTML (type html) nas sobreposições do projeto e salva.
  Parâmetros: `name`\* (texto), `src`\* (texto), `start` (número, padrão 0.0), `end` (número), `region` (texto), `x` (número), `y` (número), `width` (número), `height` (número), `layer` ("front" ou "behind-person", padrão front), `data` (objeto), `motion_blur` (sim ou não, padrão não).
- **`list_infographics`**: Os infográficos animados prontos (contador, barra, linha, imagem, etiqueta, grifo, emoji): para cada um, o nome, a descrição e o esquema dos parâmetros (nome, tipo, padrão, limites e rótulo em português), para você usar sem ler o HTML.
  Sem parâmetros.
- **`add_infographic`**: Põe um infográfico pronto (ver `list_infographics`) nas sobreposições do projeto e salva.
  Parâmetros: `project`\* (texto), `name`\* (texto), `params` (objeto), `start` (número, padrão 0.0), `end` (número), `region` (texto), `x` (número), `y` (número), `width` (número), `height` (número), `layer` ("front" ou "behind-person", padrão front).
- **`render_infographic_frame`**: Renderiza um quadro de um infográfico pronto com os parâmetros pedidos e devolve a imagem, para conferir antes de pôr no projeto.
  Parâmetros: `name`\* (texto), `params` (objeto), `at` (número), `size` (texto), `brand` (texto), `project` (texto), `background` (texto, padrão #0F172A).
- **`render_card_preview`**: Gera um cartão (PNG) com o visual da marca, para aprovar o design antes do render.
  Parâmetros: `title`\* (texto), `subtitle` (texto), `brand` (texto, padrão medlycare), `preset` (texto, padrão instagram/reels), `variant` (texto).
- **`clean_cache`**: Limpa o cache de trechos intermediários (força regerar tudo no próximo render).
  Sem parâmetros.
- **`models`**: Gerencia os modelos de IA em cache/models (OmniVoice, Kokoro, Demucs, Whisper, recorte de pessoa). action=list: estado de cada modelo (baixado, parcial ou ausente), tamanho real em disco, licença, para que serve e quais funções dependem dele, mais as sobras (arquivos que nenhum modelo usa), o total ocupado e o espaço livre. action=download com model_id: baixa em segundo plano e confere o arquivo (devolve job_id, consulte com job_status; os de ~3 GB levam minutos). action=remove com model_id e action=prune (apaga as sobras) EXIGEM confirm=true: sem ele nada é apagado e o erro traz o aviso de quais funções deixam de funcionar.
  Parâmetros: `action` ("list" ou "download" ou "remove" ou "prune", padrão list), `model_id` (texto), `confirm` (sim ou não, padrão não), `wait_seconds` (número, padrão 0).
- **`list_voices`**: Vozes da biblioteca: as prontas (dora, alex, santa; motor kokoro, rápido) e as suas (clones e projetadas; motor omnivoice, lento).
  Parâmetros: `brand` (texto).
- **`clone_voice`**: Clona uma voz a partir de uma gravação de 3 a 15 s de fala limpa (usa só o começo, sem silêncio).
  Parâmetros: `name`\* (texto), `reference_audio`\* (texto), `reference_text` (texto), `brand` (texto), `language` (texto, padrão pt).
- **`design_voice`**: Cria uma voz descrevendo como ela soa, sem gravação.
  Parâmetros: `name`\* (texto), `gender` (texto), `age` (texto), `pitch` (texto), `accent` (texto), `whisper` (sim ou não, padrão não), `instruct` (texto), `brand` (texto), `language` (texto, padrão pt).
- **`synthesize_speech`**: Narra um texto com uma voz da biblioteca (voice = id; sem voice, o OmniVoice com voz automática, ou desenhada se houver instruct) e grava o áudio (.wav, .mp3 ou .m4a).
  Parâmetros: `text`\* (texto), `out` (texto), `voice` (texto), `language` (texto), `speed` (número, padrão 1.0), `instruct` (texto), `seed` (inteiro), `steps` (inteiro), `srt` (sim ou não, padrão não), `draft` (sim ou não, padrão não), `wait_seconds` (número, padrão 0), `brand` (texto).
- **`voice_queue_add`**: Põe uma narração longa (audiobook, manual narrado, vários roteiros) na fila de narrações, que roda um item por vez e retoma de onde parou se o processo cair.
  Parâmetros: `text` (texto), `file_path` (texto), `voice` (texto), `title` (texto), `draft` (sim ou não, padrão não), `format` ("wav" ou "mp3", padrão wav), `language` (texto), `speed` (número, padrão 1.0), `brand` (texto).
- **`voice_queue_list`**: Lista a fila de narrações: estado de cada item (Pendente, Rodando, Pausado, Cancelado, Concluído, Falhou), capítulo e fala em andamento, porcentagem, tempo estimado restante (medido nesta máquina) e os arquivos prontos. eta_label no topo é o tempo para esvaziar a fila.
  Sem parâmetros.
- **`verify_watermark`**: Confere se um áudio ou vídeo (wav, mp3, m4a, mp4...) tem voz gerada por IA pelo DMaker.
  Parâmetros: `path`\* (texto), `check_audio` (sim ou não, padrão não).
- **`pronunciation`**: Dicionário de pronúncia da narração: como a voz fala cada termo (ex.: DMaker -> Di-mêiker). action = list | add | remove.
  Parâmetros: `action`\* ("list" ou "add" ou "remove"), `term` (texto), `spoken` (texto), `brand` (texto), `language` (texto, padrão pt).
- **`list_personas`**: Personas: personagens reutilizáveis que falam no vídeo.
  Sem parâmetros.
- **`get_persona`**: Mostra uma persona: aparência, voz, expressões e gestos.
  Parâmetros: `persona_id`\* (texto).
- **`create_persona`**: Cria uma persona.
  Parâmetros: `name`\* (texto), `kind` (texto, padrão 2d), `voice` (texto), `appearance` (objeto), `photo` (texto).
- **`edit_persona`**: Muda uma persona sua: name, voice e/ou appearance (só os campos dados mudam).
  Parâmetros: `persona_id`\* (texto), `name` (texto), `voice` (texto), `appearance` (objeto).
- **`remove_persona`**: Apaga uma persona sua (as prontas não podem ser apagadas).
  Parâmetros: `persona_id`\* (texto).
- **`generate_image`**: Gera uma imagem a partir de uma descrição em texto, no computador e sem internet (FLUX.2 klein 4B no vídeo integrado Intel; precisa do extra `imagem` e de `dmaker models download gerador-imagem`).
  Parâmetros: `description`\* (texto), `format` (texto, padrão 9:16), `portrait` (sim ou não, padrão não), `seed` (inteiro, padrão 1), `variations` (inteiro, padrão 1), `steps` (inteiro, padrão 4), `output_dir` (texto), `wait_seconds` (número, padrão 0), `english` (texto), `translate` (sim ou não, padrão sim).
- **`narrate_into_project`**: Receita: narra um roteiro e já o põe no projeto, em uma chamada (no lugar de edit_project para audio.narration, edit_project para as legendas e validate_project).
  Parâmetros: `name_or_path`\* (texto), `text`\* (texto), `voice` (texto), `start` (número, padrão 0.0), `language` (texto, padrão pt), `speed` (número, padrão 1.0), `seed` (inteiro), `captions` (sim ou não, padrão sim).
- **`cut_pauses_and_caption`**: Receita: corta as pausas, os vícios e as repetições de uma gravação falada E deixa a legenda pronta, em uma chamada que espera o fim (no lugar de autocut, job_status e list_cuts).
  Parâmetros: `source`\* (texto), `name`\* (texto), `intensity` ("suave" ou "normal" ou "agressiva", padrão normal), `preset` (texto, padrão instagram/reels), `brand` (texto), `language` (texto, padrão pt), `model` (texto, padrão small), `overwrite` (sim ou não, padrão não), `wait_seconds` (número, padrão 1800).
- **`build_explainer_video`**: Receita: monta o vídeo explicativo (o rosto num quadro arredondado embaixo, a imagem de cada assunto em cima e o fundo trocando a cada assunto) em uma chamada, no lugar de probe_media, new_from_template e validate_project. subjects = lista de assuntos em ordem, cada um com 'fim' (segundo em que termina), 'fundo' (escuro, claro, bege, #RRGGBB ou caminho de imagem), 'imagem' (caminho), 'infografico' ({"nome": "contador", "parametros": {...}}, ver list_infographics) e 'sons' (lista de {"som": "whoosh", "em": 0, "volume": 1}: som = um efeito da biblioteca, whoosh, whip, pop, click, riser, impact, ding; em = segundos desde o começo do assunto, 0 se omitido, nunca depois do fim dele; volume de 0 a 1.5, 1 é o nível padrão, opcional; vira audio.sfx no tempo do vídeo): 'fim' vale para todos os assuntos ou para nenhum (sem ele, a gravação é dividida em partes iguais) e os outros são opcionais.
  Parâmetros: `name`\* (texto), `recording`\* (texto), `subjects`\* (lista de objeto), `captions` (sim ou não, padrão sim), `caption_mode` (texto), `brand` (texto).
- **`isolate_vocals`**: Isola a voz: separa a fala (voice) da música e do ruído de fundo (background) de um vídeo ou áudio, ou de um trecho dele (start/end em segundos no arquivo), com o Demucs local.
  Parâmetros: `path`\* (texto), `start` (número), `end` (número), `out_dir` (texto), `format` ("wav" ou "mp3", padrão wav), `wait_seconds` (número, padrão 0).
- **`speech_words`**: Lista as palavras ditas num vídeo ou áudio com o tempo de cada uma (Whisper local), para escolher o trecho de fix_speech. start/end (segundos no arquivo) limitam a transcrição; em vídeos longos, sempre use.
  Parâmetros: `path`\* (texto), `start` (número), `end` (número), `language` (texto, padrão pt), `wait_seconds` (número, padrão 0).
- **`fix_speech`**: Corrige uma fala sem gravar de novo: regrava um trecho do vídeo ou áudio com a voz clonada do próprio falante (ou de voice, da biblioteca) e emenda no original, que mantém a duração e o resto intacto.
  Parâmetros: `path`\* (texto), `text`\* (texto), `find` (texto), `occurrence` (inteiro), `start` (número), `end` (número), `search_from` (número), `search_to` (número), `voice` (texto), `expand` (sim ou não, padrão sim), `save_voice` (texto), `language` (texto, padrão pt), `brand` (texto), `steps` (inteiro), `draft` (sim ou não, padrão não), `seed` (inteiro), `out` (texto), `wait_seconds` (número, padrão 0).
- **`convert_voice`**: Troca a voz de uma gravação inteira pela de uma voz da biblioteca (clonada ou desenhada), mantendo as palavras, o ritmo, as pausas, a entonação e o fundo (música, ambiente).
  Parâmetros: `path`\* (texto), `voice`\* (texto), `start` (número), `end` (número), `out` (texto), `wait_seconds` (número, padrão 0).
- **`dub_prepare`**: Dublagem, passo 1: transcreve a fala de um vídeo ou áudio, parte em frases e traduz para target_language com o Ollama local (modelo em DMAKER_TRANSLATE_MODEL), e grava o projeto editável `.dub.json` (padrão output/dublagem/<nome>.<idioma>.dub.json).
  Parâmetros: `path`\* (texto), `target_language`\* (texto), `source_language` (texto, padrão pt), `speaker_mode` ("per_speaker" ou "per_segment" ou "single"), `voice` (texto), `keep_original_db` (número), `glossary` (lista de texto), `brand` (texto), `project` (texto), `fit_mode` ("voz" ou "video" ou "misto", padrão voz), `wait_seconds` (número, padrão 0), `num_speakers` (inteiro), `overwrite` (sim ou não, padrão não).
- **`dub_render`**: Dublagem, passo 2: gera a dublagem de um projeto `.dub.json` (de dub_prepare): sintetiza cada tradução na voz do falante, na duração que cabe, e monta com a música e o ruído de fundo do original; grava o vídeo (output/dublagem/<nome>.<idioma>.<ext>, out troca) e a legenda .srt no idioma alvo.
  Parâmetros: `project`\* (texto), `out` (texto), `draft` (sim ou não, padrão não), `steps` (inteiro), `fit_mode` ("voz" ou "video" ou "misto"), `wait_seconds` (número, padrão 0).
- **`dub_stems`**: Dublagem: exporta as trilhas separadas de um projeto `.dub.json` para remixar em outro editor (Premiere, DaVinci, CapCut): voz-dublada.wav (só as falas dubladas, posicionadas no tempo), fundo.wav (música e ruído) e voz-original.wav (a voz original isolada, sem atenuar).
  Parâmetros: `project`\* (texto), `out_dir` (texto), `make_zip` (sim ou não, padrão não), `draft` (sim ou não, padrão não), `steps` (inteiro), `wait_seconds` (número, padrão 0).
- **`dub_get`**: Lê um projeto de dublagem (.dub.json): as falas com tempo, original e tradução.
  Parâmetros: `project`\* (texto).
- **`dub_update_segment`**: Corrige uma fala de um projeto de dublagem: text troca a tradução (a pronúncia pode usar [[termo|pronúncia]]); locked=true impede que dub_retranslate a sobrescreva; speaker troca quem fala (um dos falantes do projeto, ex.: "Falante 2"; veja dub_get) e a fala passa a usar a voz dele.
  Parâmetros: `project`\* (texto), `segment_id`\* (texto), `text` (texto), `locked` (sim ou não), `speaker` (texto).
- **`dub_retranslate`**: Traduz de novo, com o Ollama, as falas de um projeto de dublagem que não estão travadas (locked); as travadas, com a sua revisão, ficam como estão.
  Parâmetros: `project`\* (texto), `wait_seconds` (número, padrão 0).

<!-- dmaker:fim-gerado mcp -->

### Campos da spec

<!-- dmaker:gerado spec -->

São 99 blocos e 826 campos. Cada bloco aparece com os campos que ele aceita; um campo fora desta lista é recusado na validação.

#### Project

A raiz do `spec.json`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `name` | texto | obrigatório | Nome do projeto: vira a pasta em projects/ e o nome dos arquivos de saída. |
| `version` | inteiro | 1 | Versão do formato da spec. |
| `output` | `Output` | os valores padrão do bloco | Formato de saída e qualidade. |
| `brand` | texto | nenhum | Marca instalada em assets/brands (cores, fonte, logos e regras de texto). |
| `theme` | objeto | nenhum | Tema montado na hora, no lugar de uma marca instalada. |
| `sources` | mapa de `SourceRef` | vazio | Fontes de uma sessão multicâmera, por nome. |
| `master` | texto | nenhum | Fonte que é o relógio principal da sessão (a primeira, se vazio). |
| `timeline` | lista de `ClipSegment` ou `ImageSegment` ou `CardSegment` ou `PersonaSegment` | vazio | Os trechos do vídeo, em ordem (clipe, imagem ou cartão); só um projeto com saída de áudio pode ficar sem nenhum. |
| `look` | texto | nenhum | Acabamento visual pronto, por nome, para todos os trechos. |
| `overlays` | lista de `TextOverlay` ou `ImageOverlay` ou `ProgressBar` ou `VideoOverlay` ou `AudiogramOverlay` ou `HtmlOverlay` ou `PersonaOverlay` | vazio | Textos, imagens, vídeos (picture-in-picture), barra de progresso, audiograma e animação em HTML por cima da linha do tempo. |
| `captions` | `Captions` | nenhum | Legendas: automáticas, de um .srt ou da narração. |
| `audio` | `AudioSettings` | os valores padrão do bloco | Música, faixas externas, narração, efeitos, volume e normalização. |
| `multicam` | `MulticamBlock` | nenhum | Bloco de corte automático de cerimônia, expandido por `dmaker plan`. |
| `tracks` | mapa de `TrackState` | vazio | Mudo, oculto e bloqueio por trilha da interface, por id de trilha. |
| `regions` | mapa de `Region` | vazio | Retângulos nomeados do quadro, em fração de 0 a 1. |
| `markers` | lista de `Marker` | vazio | Marcadores da trilha MK: instantes e regiões do vídeo final, com texto, cor e grupo; acompanham os cortes. |
| `base_dir` | texto | nenhum | Pasta de onde partem os caminhos relativos (preenchida ao carregar o projeto). |

#### AdjustableFade

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"adjustable_fade"` | `adjustable_fade` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `shape` | `"up"` ou `"down"` ou `"s_up"` ou `"s_down"` ou `"sine_up"` ou `"sine_down"` | `up` |  |
| `mid_adjust` | número, de -100 a 100 | 0.0 |  |
| `start_gain` | número, de -120 a 400 | 0.0 |  |
| `end_gain` | número, de -120 a 400 | 100.0 |  |
| `unit` | `"percent"` ou `"db"` | `percent` |  |

#### Amplify

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"amplify"` | `amplify` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `gain_db` | número, de -100 a 100 | 0.0 |  |
| `prevent_clipping` | sim ou não | não |  |

#### AudioCrossfade

Usado em `ClipSegment.audio_crossfade`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `duration` | número, maior que 0, até 5 | 0.5 | Quanto dura o cruzamento do som, em segundos: metade antes e metade depois do corte. |
| `curve` | `"constant_gain"` ou `"constant_power_1"` ou `"constant_power_2"` | `constant_power_1` | `constant_power_1` (padrão) e `constant_power_2` somam a potência (sons diferentes); `constant_gain` soma a amplitude (o mesmo som dos dois lados). |

#### AudioFormat

Usado em `Output.audio_format`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `sample_rate` | inteiro, de 8000 a 192000 | nenhum | Taxa de amostragem em Hz; vazio usa a do formato (48 kHz). |
| `channels` | `"1"` ou `"2"` | nenhum | 1 (mono) ou 2 (estéreo); vazio usa a do formato. |
| `bit_depth` | `"16"` ou `"24"` ou `"32"` | nenhum | 16, 24 ou 32 (ponto flutuante); só nos formatos sem perda (WAV, FLAC, AIFF). |
| `bitrate_mode` | `"cbr"` ou `"vbr"` ou `"abr"` | nenhum | `cbr` (taxa constante), `vbr` (qualidade variável) ou `abr` (taxa média); só nos formatos com perda. |
| `bitrate_k` | inteiro, de 8 a 512 | nenhum | Taxa de bits em kbps, no CBR e no ABR. |
| `quality` | número, de -1 a 10 | nenhum | Qualidade do modo VBR (MP3: 0 a 9, 0 é a melhor; OGG: -1 a 10). |

#### AudioMetadata

Usado em `Output.metadata`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `artist` | texto | nenhum | Etiqueta artista. |
| `title` | texto | nenhum | Etiqueta título. |
| `album` | texto | nenhum | Etiqueta álbum. |
| `track` | texto | nenhum | Etiqueta faixa (`12` ou `12/40`). |
| `year` | texto | nenhum | Etiqueta ano. |
| `genre` | texto | nenhum | Etiqueta gênero. |
| `comment` | texto | nenhum | Etiqueta comentário; texto vazio apaga o que o modelo da marca define. |

#### AudioSettings

Usado em `Project.audio`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `music` | `Music` | nenhum | Trilha de fundo. |
| `tracks` | lista de `AudioTrack` | vazio | Faixas externas sincronizadas (gravador de mesa, lapela). |
| `narration` | lista de `Narration` | vazio | Falas sintetizadas que entram como a voz do vídeo. |
| `voiceover` | lista de `VoiceoverClip` | vazio | Arquivos de áudio (corte de podcast, áudio de WhatsApp) que viram a voz do vídeo, sem trecho de vídeo. |
| `sfx` | lista de `SfxCue` | vazio | Efeitos sonoros marcados em instantes do vídeo final. |
| `voice_gain` | número, de 0 a 4 | 1.0 | Multiplicador do volume da voz. |
| `normalize` | `"two-pass"` ou `"fast"` ou `"off"` | `two-pass` | `two-pass` mede e ajusta em duas passadas (padrão das redes); `fast` numa só; `off` desliga. |
| `target_lufs` | número, de -30 a -5 | -14 | Loudness alvo da normalização, em LUFS. |
| `mute_clips` | sim ou não | não | Silencia o áudio dos clipes; a música e a narração ficam. |
| `master_effects` | lista de `Amplify` ou `Normalize` ou `Invert` ou `Reverse` ou `Repeat` ou `Delay` ou `Echo` ou `Reverb` ou `Distortion` ou `Phaser` ou `Tremolo` ou `Wahwah` ou `Vocoder` ou `Draw` ou `Compressor` ou `Limiter` ou `NoiseGate` ou `LoudnessNormalize` ou `Silence` ou `Cut` ou `Envelope` ou `Channels` ou `BassTreble` ou `LowShelf` ou `HighShelf` ou `Highpass` ou `Lowpass` ou `Notch` ou `ClassicFilter` ou `GraphicEq` ou `FilterCurveEq` ou `FadeIn` ou `FadeOut` ou `AdjustableFade` ou `StudioFadeOut` ou `ChangePitch` ou `ChangeSpeed` ou `ChangeTempo` ou `SlidingStretch` ou `Paulstretch` ou `Plugin` ou `NoiseReduction` ou `ClickRemoval` ou `ClipFix` ou `Repair` ou `SpectralDelete` ou `SpectralMultiTool` ou `SpectralParametricEq` ou `SpectralShelves` | vazio | Cadeia de efeitos da mistura inteira, depois da música, da voz e dos efeitos sonoros e antes da normalização final, que continua valendo por cima. |
| `sfx_gain_db` | número, de -120 a 24 | 0.0 | Ganho em dB do barramento dos efeitos sonoros (a trilha SFX); fica no padrão na spec e é o que `tracks.SFX` vira no render. |
| `sfx_pan` | número, de -1 a 1 | 0.0 | Equilíbrio do barramento dos efeitos sonoros, de -1 a 1. |
| `noise_profiles` | mapa de `NoiseProfile` | vazio |  |
| `ducks` | lista de `AutoDuck` | vazio |  |
| `generated` | lista de `GeneratedSound` | vazio | Sons sintetizados (tom, ruído, bipe, metrônomo...) no barramento dos efeitos sonoros (trilha SFX): soma depois do ducking e antes da normalização, sem abaixar a música. `dmaker audio generators` lista os geradores. |
| `tempo` | `Tempo` | nenhum | Andamento do projeto (BPM, compasso e onde cai o tempo 1): a grade da régua em compassos, do encaixe e das referências `beat:<n>` e `bar:<n>`. |

#### AudioTrack

Usado em `AudioSettings.tracks`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `source` | texto | obrigatório | Nome da fonte em `sources`. |
| `volume` | número, de 0 a 4 | 1.0 | Volume da faixa. |
| `audio_offset` | número, de -60 a 60 | 0.0 | Desloca a faixa externa em relação à sessão, em segundos da gravação: positivo atrasa o som da faixa (corrige um gravador que começou adiantado). |
| `pan` | número, de -1 a 1 | 0.0 | Equilíbrio esquerda/direita do item, de -1 (tudo à esquerda) a 1 (tudo à direita). Soma ao pan da trilha dele. |
| `effects` | lista de `Amplify` ou `Normalize` ou `Invert` ou `Reverse` ou `Repeat` ou `Delay` ou `Echo` ou `Reverb` ou `Distortion` ou `Phaser` ou `Tremolo` ou `Wahwah` ou `Vocoder` ou `Draw` ou `Compressor` ou `Limiter` ou `NoiseGate` ou `LoudnessNormalize` ou `Silence` ou `Cut` ou `Envelope` ou `Channels` ou `BassTreble` ou `LowShelf` ou `HighShelf` ou `Highpass` ou `Lowpass` ou `Notch` ou `ClassicFilter` ou `GraphicEq` ou `FilterCurveEq` ou `FadeIn` ou `FadeOut` ou `AdjustableFade` ou `StudioFadeOut` ou `ChangePitch` ou `ChangeSpeed` ou `ChangeTempo` ou `SlidingStretch` ou `Paulstretch` ou `Plugin` ou `NoiseReduction` ou `ClickRemoval` ou `ClipFix` ou `Repair` ou `SpectralDelete` ou `SpectralMultiTool` ou `SpectralParametricEq` ou `SpectralShelves` | vazio | Cadeia de efeitos de áudio do item, na ordem em que o som passa por eles (`dmaker audio effects` lista os efeitos). Cada efeito tem `type`, `enabled` (liga e desliga sem apagar), `start` e `end` (o intervalo, em segundos do item) e os parâmetros dele. |

#### AudiogramOverlay

Usado em `Project.overlays`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"audiogram"` | `audiogram` | Tipo do item: escolhe qual dos blocos vale. |
| `style` | `"wave"` ou `"bars"` ou `"circle"` | `bars` | `wave` (linha de onda), `bars` (barras simétricas) ou `circle` (barras em volta de um círculo, onde cabe a foto). |
| `follow` | `"auto"` ou `"voice"` ou `"mix"` | `auto` | O que o desenho acompanha: `voice` (só a voz), `mix` (o áudio final) ou `auto` (a voz, se houver). |
| `color` | texto | nenhum | Ajuste de cor e efeitos de acabamento. |
| `position` | `"top-left"` ou `"top-right"` ou `"bottom-left"` ou `"bottom-right"` ou `"top"` ou `"bottom"` ou `"center"` | nenhum | Canto ou borda onde fica. |
| `x` | número, de 0 a 1 | nenhum | Posição horizontal do centro, de 0 a 1 (use junto de `y`). |
| `y` | número, de 0 a 1 | nenhum | Posição vertical do centro, de 0 a 1 (use junto de `x`). |
| `region` | texto | nenhum | Nome de uma região declarada em `regions`: o item se encaixa nela no lugar de `position`, `x` e `y`. |
| `width` | número, maior que 0, até 1 | 0.8 | Largura, em fração da largura do quadro. |
| `height` | número, maior que 0, até 1 | nenhum | Altura, em fração do quadro; vazio usa a proporção do estilo. |
| `inner_radius` | número, de 0.1 a 0.95 | 0.6 | No `circle`, onde as barras nascem, em fração do raio externo. |
| `margin` | número, mínimo 0 | 40 | Margem da borda, em px na base 1080. |
| `safe_zone` | sim ou não | sim | Respeita a área que a interface do app cobre. |
| `start` | número, mínimo 0 | 0.0 | Quando o desenho aparece, em segundos. |
| `end` | número, mínimo 0 | nenhum | Quando some; vazio vai até o fim do vídeo. |

#### AutoDuck

Usado em `AudioSettings.ducks`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `background` | texto | obrigatório |  |
| `key` | texto | obrigatório |  |
| `amount_db` | número, de -100 a 0 | -12.0 |  |
| `threshold_db` | número, de -100 a 0 | -30.0 |  |
| `max_pause` | número, de 0 a 60 | 1.0 |  |
| `outer_fade_down` | número, de 0 a 10 | 0.5 |  |
| `inner_fade_down` | número, de 0 a 10 | 0.0 |  |
| `inner_fade_up` | número, de 0 a 10 | 0.0 |  |
| `outer_fade_up` | número, de 0 a 10 | 0.5 |  |

#### BassTreble

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"bass_treble"` | `bass_treble` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `bass_db` | número, de -30 a 30 | 0.0 |  |
| `treble_db` | número, de -30 a 30 | 0.0 |  |
| `volume_db` | número, de -30 a 30 | 0.0 |  |

#### CaptionAnchor

Usado em `HtmlOverlay.anchor`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `word` | texto | obrigatório |  |
| `occurrence` | inteiro, de 1 a 50 | 1 |  |
| `hold` | `"word"` ou `"line"` | `line` |  |
| `margin` | número, de 0 a 400 | 24.0 |  |

#### CaptionStyle

Usado em `Captions.style`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `mode` | `"karaoke"` ou `"classic"` ou `"boxed"` ou `"rounded"` | `karaoke` | `karaoke` destaca palavra a palavra; `classic` mostra a frase; `boxed` põe caixa retangular; `rounded` põe uma caixa arredondada por linha. |
| `font` | texto | nenhum | Fonte; vazio usa a da marca. |
| `weight` | `"light"` ou `"regular"` ou `"medium"` ou `"semibold"` ou `"bold"` ou `"extrabold"` | `bold` | Peso da fonte. |
| `size` | número, maior que 0 | 72 | Tamanho do texto, em px na base 1080. |
| `color` | texto | `white` | Cor do texto. |
| `highlight_color` | texto | nenhum | Cor da palavra ativa; vazio usa o destaque da marca. |
| `outline_color` | texto | nenhum | Cor do contorno. |
| `outline` | número, mínimo 0 | 5 | Espessura do contorno. |
| `shadow` | número, mínimo 0 | 2 | Tamanho da sombra. |
| `uppercase` | sim ou não | sim | Escreve a legenda em maiúsculas. |
| `max_words` | inteiro, de 1 a 12 | 4 | Palavras por linha. |
| `max_chars` | inteiro, de 4 a 80 | 22 | Caracteres por linha. |
| `y` | número, de 0 a 1 | nenhum | Altura da legenda no quadro (0 em cima, 1 embaixo). |
| `pop` | sim ou não | não | Aumenta a palavra ativa (desloca a linha). |
| `box_color` | texto | `#000000` | Cor da caixa de fundo (modos `boxed` e `rounded`). |
| `box_alpha` | número, de 0 a 1 | 0.6 | Opacidade da caixa: 0 some, 1 é sólida. |
| `follow_background` | sim ou não | sim | A legenda acompanha o tom claro ou escuro do cartão que está por baixo. |

#### Captions

Usado em `Project.captions`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `source` | texto | `auto` | `auto` transcreve; `narration` usa o texto da narração; ou o caminho de um .srt ou .json. |
| `language` | texto | `pt` | Idioma da fala. |
| `model` | texto | `small` | Modelo do Whisper: tiny, base, small, medium ou large-v3. |
| `device` | `"cpu"` ou `"cuda"` | `cpu` | Onde transcrever: `cpu` ou `cuda` (placa NVIDIA). |
| `vocabulary` | lista de texto | vazio | Nomes e termos que o Whisper costuma errar; soma com os da marca. |
| `replacements` | mapa de texto | vazio | Trocas fixas de texto, no formato errado: certo; somam com as da marca. |
| `offset` | número | 0.0 | Desloca todas as legendas, em segundos. |
| `enabled` | sim ou não | sim | Desliga as legendas sem apagar a configuração. |
| `style` | `CaptionStyle` | os valores padrão do bloco | Aparência das legendas. |

#### CardSegment

Usado em `Project.timeline`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `label` | texto | nenhum | Rótulo que aparece na linha do tempo da interface. |
| `transition` | `Transition` | nenhum | Como o item entra, vindo do anterior. |
| `fade_in` | número, mínimo 0 | 0.0 | Entrada gradual, em segundos. |
| `fade_out` | número, mínimo 0 | 0.0 | Saída gradual, em segundos. |
| `reframe` | `Reframe` | os valores padrão do bloco | Como o vídeo ou a imagem é ajustado ao formato de saída. |
| `color` | `ColorAdjust` | os valores padrão do bloco | Ajuste de cor e efeitos de acabamento. |
| `look` | texto | nenhum | Look do trecho: vence o do projeto, e `nenhum` desliga o do projeto. |
| `type` | `"card"` | `card` | Tipo do item: escolhe qual dos blocos vale. |
| `duration` | número, maior que 0 | 3.0 | Quanto tempo o cartão fica na tela, em segundos. |
| `title` | texto | texto vazio | Título do cartão (pode ficar vazio num cartão `flat` ou de layout). |
| `subtitle` | texto | nenhum | Subtítulo. |
| `variant` | `"light"` ou `"dark"` | nenhum | `light` ou `dark`; vazio usa o do tema. |
| `logo` | sim ou não | sim | Põe o logo da marca no cartão. |
| `background` | texto | nenhum | Cor, chave do tema ou imagem de fundo. |
| `motion` | `"none"` ou `"zoom-in"` | `zoom-in` | Movimento lento da câmera sobre o cartão. |
| `motion_amount` | número, de 0 a 0.3 | 0.04 | Intensidade do movimento (até 0,3). |
| `layout` | texto | nenhum | Layout de cartão definido pela marca, no lugar de título e subtítulo. |
| `fields` | mapa de texto ou lista de texto | vazio | Valores dos campos do layout. |
| `flat` | sim ou não | não | Cartão de cor lisa, sem decoração e sem exigir título. |

#### CarrierSound

Usado em `Vocoder.carrier`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `generator` | texto | `tone` |  |
| `params` | objeto | nenhum |  |

#### ChangePitch

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"change_pitch"` | `change_pitch` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `mode` | `"semitones"` ou `"notes"` ou `"percent"` | `semitones` |  |
| `semitones` | número, de -48 a 48 | 0.0 |  |
| `cents` | número, de -100 a 100 | 0.0 |  |
| `from_note` | `"C"` ou `"C#"` ou `"D"` ou `"D#"` ou `"E"` ou `"F"` ou `"F#"` ou `"G"` ou `"G#"` ou `"A"` ou `"A#"` ou `"B"` | `A` |  |
| `from_octave` | inteiro, de 0 a 8 | 4 |  |
| `to_note` | `"C"` ou `"C#"` ou `"D"` ou `"D#"` ou `"E"` ou `"F"` ou `"F#"` ou `"G"` ou `"G#"` ou `"A"` ou `"A#"` ou `"B"` | `B` |  |
| `to_octave` | inteiro, de 0 a 8 | 4 |  |
| `percent` | número, de -90 a 1500 | 0.0 |  |
| `preserve_formants` | sim ou não | não |  |

#### ChangeSpeed

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"change_speed"` | `change_speed` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `mode` | `"percent"` ou `"rpm"` | `percent` |  |
| `percent` | número, de -90 a 900 | 0.0 |  |
| `rpm_from` | número, de 1 a 200 | 45.0 |  |
| `rpm_to` | número, de 1 a 200 | 33.333333 |  |

#### ChangeTempo

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"change_tempo"` | `change_tempo` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `mode` | `"percent"` ou `"bpm"` ou `"duration"` | `percent` |  |
| `percent` | número, de -90 a 900 | 0.0 |  |
| `bpm_from` | número, de 1 a 999 | 120.0 |  |
| `bpm_to` | número, de 1 a 999 | 128.0 |  |
| `length_from` | número, maior que 0, até 36000 | 10.0 |  |
| `length_to` | número, maior que 0, até 36000 | 10.0 |  |

#### Channels

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"channels"` | `channels` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `mode` | `"mono"` ou `"swap"` ou `"left"` ou `"right"` | `mono` |  |

#### ClassicFilter

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"classic_filter"` | `classic_filter` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `family` | `"butterworth"` ou `"chebyshev1"` ou `"chebyshev2"` | `butterworth` |  |
| `mode` | `"lowpass"` ou `"highpass"` | `lowpass` |  |
| `order` | inteiro, de 1 a 10 | 1 |  |
| `frequency_hz` | número, de 1 a 20000 | 1000.0 |  |
| `ripple_db` | número, de 0.01 a 20 | 1.0 |  |
| `stopband_db` | número, de 1 a 120 | 30.0 |  |

#### ClickRemoval

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"click_removal"` | `click_removal` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `threshold` | inteiro, de 0 a 900 | 200 |  |
| `max_spike_width` | inteiro, de 0 a 40 | 20 |  |

#### ClipFix

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"clip_fix"` | `clip_fix` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `threshold_percent` | número, de 0 a 100 | 100.0 |  |
| `reduce_db` | número, de 0 a 100 | 0.0 |  |

#### ClipSegment

Usado em `Project.timeline`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `label` | texto | nenhum | Rótulo que aparece na linha do tempo da interface. |
| `transition` | `Transition` | nenhum | Como o item entra, vindo do anterior. |
| `fade_in` | número, mínimo 0 | 0.0 | Entrada gradual, em segundos. |
| `fade_out` | número, mínimo 0 | 0.0 | Saída gradual, em segundos. |
| `reframe` | `Reframe` | os valores padrão do bloco | Como o vídeo ou a imagem é ajustado ao formato de saída. |
| `color` | `ColorAdjust` | os valores padrão do bloco | Ajuste de cor e efeitos de acabamento. |
| `look` | texto | nenhum | Look do trecho: vence o do projeto, e `nenhum` desliga o do projeto. |
| `type` | `"clip"` | `clip` | Tipo do item: escolhe qual dos blocos vale. |
| `src` | texto | nenhum | Arquivo de vídeo (use `src` ou `source`, nunca os dois). |
| `source` | texto | nenhum | Nome de uma fonte em `sources`; `start` e `end` passam a ser tempos da sessão. |
| `start` | número, mínimo 0 | 0.0 | Início, em segundos no arquivo (ou na sessão). |
| `end` | número, mínimo 0 | nenhum | Fim, em segundos; vazio vai até o fim do arquivo. |
| `speed` | número, maior que 0, até 8 | 1.0 | Velocidade: 1 normal, 2 o dobro, 0,5 metade. |
| `volume` | número, de 0 a 4 | 1.0 | Volume do áudio do clipe. |
| `mute` | sim ou não | não | Tira o áudio do clipe. |
| `matte` | `Matte` | nenhum | Troca o fundo atrás da pessoa por uma cor lisa, sem chroma key. |
| `audio_mode` | `"original"` ou `"voice"` ou `"background"` | `original` | `original`, `voice` (só a voz, limpa de música e ruído) ou `background` (só o fundo). |
| `audio_fade` | número, de 0 a 0.5 | 0.0 | Fade de áudio nas duas pontas, sem escurecer a imagem; tira o estalo de um corte seco. |
| `audio_offset` | número, de -60 a 60 | 0.0 | Desloca o som do trecho em relação à imagem, em segundos da linha do tempo: positivo atrasa o som, negativo adianta. O som pode vir de fora de `start` e `end` na fonte; onde a fonte não tem som, sai silêncio. |
| `pan` | número, de -1 a 1 | 0.0 | Equilíbrio esquerda/direita do item, de -1 (tudo à esquerda) a 1 (tudo à direita). Soma ao pan da trilha dele. |
| `effects` | lista de `Amplify` ou `Normalize` ou `Invert` ou `Reverse` ou `Repeat` ou `Delay` ou `Echo` ou `Reverb` ou `Distortion` ou `Phaser` ou `Tremolo` ou `Wahwah` ou `Vocoder` ou `Draw` ou `Compressor` ou `Limiter` ou `NoiseGate` ou `LoudnessNormalize` ou `Silence` ou `Cut` ou `Envelope` ou `Channels` ou `BassTreble` ou `LowShelf` ou `HighShelf` ou `Highpass` ou `Lowpass` ou `Notch` ou `ClassicFilter` ou `GraphicEq` ou `FilterCurveEq` ou `FadeIn` ou `FadeOut` ou `AdjustableFade` ou `StudioFadeOut` ou `ChangePitch` ou `ChangeSpeed` ou `ChangeTempo` ou `SlidingStretch` ou `Paulstretch` ou `Plugin` ou `NoiseReduction` ou `ClickRemoval` ou `ClipFix` ou `Repair` ou `SpectralDelete` ou `SpectralMultiTool` ou `SpectralParametricEq` ou `SpectralShelves` | vazio | Cadeia de efeitos de áudio do item, na ordem em que o som passa por eles (`dmaker audio effects` lista os efeitos). Cada efeito tem `type`, `enabled` (liga e desliga sem apagar), `start` e `end` (o intervalo, em segundos do item) e os parâmetros dele. |
| `audio_crossfade` | `AudioCrossfade` | nenhum | Crossfade do som no corte com o clipe anterior (J-cut e L-cut): a imagem troca no quadro exato e o som cruza por `duration` segundos em volta do corte. |

#### ColorAdjust

Usado em `CardSegment.color`, `ClipSegment.color`, `ImageSegment.color`, `PersonaSegment.color`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `brightness` | número, de -1 a 1 | 0.0 | Brilho: 0 não muda, negativo escurece. |
| `contrast` | número, de 0 a 3 | 1.0 | Contraste: 1 não muda. |
| `saturation` | número, de 0 a 3 | 1.0 | Saturação: 1 não muda, 0 é preto e branco. |
| `gamma` | número, de 0.1 a 10 | 1.0 | Gama: 1 não muda. |
| `sharpen` | número, de 0 a 2 | 0.0 | Nitidez. |
| `denoise` | sim ou não | não | Reduz o ruído da imagem. |
| `vignette` | sim ou não ou número | não | Escurece as bordas: sim, ou uma intensidade de 0 a 1. |
| `lut` | texto | nenhum | Arquivo .cube de correção de cor. |
| `extra` | texto | nenhum | Filtro do ffmpeg escrito à mão (uso avançado). |
| `glow` | número, de 0 a 1 | 0.0 | Brilho suave nas luzes. |
| `aberration` | número, de 0 a 1 | 0.0 | Separa o vermelho e o azul nas bordas, como numa lente antiga. |
| `light_leak` | número, de 0 a 1 | 0.0 | Faixa de luz quente que cruza o quadro. |
| `grain` | número, de 0 a 1 | 0.0 | Granulação de filme; aumenta o tamanho do arquivo. |

#### Compressor

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"compressor"` | `compressor` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `threshold_db` | número, de -60 a 0 | -10.0 |  |
| `ratio` | número, de 1 a 20 | 10.0 |  |
| `knee_db` | número, de 0 a 18 | 5.0 |  |
| `attack_ms` | número, de 0.1 a 2000 | 30.0 |  |
| `release_ms` | número, de 1 a 9000 | 150.0 |  |
| `makeup_db` | número, de 0 a 36 | 0.0 |  |
| `lookahead_ms` | número, de 0 a 200 | 1.0 |  |

#### CurvePoint

Usado em `FilterCurveEq.points`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `hz` | número, de 20 a 20000 | obrigatório |  |
| `db` | número, de -40 a 40 | obrigatório |  |

#### Cut

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"cut"` | `cut` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `keep_length` | sim ou não | sim |  |

#### Delay

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"delay"` | `delay` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `delay_type` | `"regular"` ou `"bouncing"` ou `"reverse_bouncing"` | `regular` |  |
| `dry_db` | número, de -60 a 6 | 0.0 |  |
| `delay_seconds` | número, de 0.001 a 5 | 0.5 |  |
| `echoes` | inteiro, de 1 a 100 | 3 |  |
| `decay_db` | número, de -40 a 0 | -6.0 |  |
| `pitch_semitones` | número, de -12 a 12 | 0.0 |  |
| `pitch_every` | inteiro, de 1 a 100 | 1 |  |
| `extend_tail` | sim ou não | não |  |

#### Distortion

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"distortion"` | `distortion` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `kind` | `"hard_clip"` ou `"soft_clip"` ou `"soft_overdrive"` ou `"medium_overdrive"` ou `"hard_overdrive"` ou `"cubic"` ou `"even_harmonics"` ou `"expand_compress"` ou `"leveller"` ou `"rectifier"` ou `"hard_limiter"` ou `"bit_crusher"` | `hard_clip` |  |
| `drive_db` | número, de 0 a 48 | 0.0 |  |
| `threshold_db` | número, de -100 a 0 | -6.0 |  |
| `amount` | número, de 0 a 100 | 50.0 |  |
| `repeats` | inteiro, de 1 a 5 | 1 |  |
| `bits` | inteiro, de 1 a 24 | 8 |  |
| `downsample` | inteiro, de 1 a 64 | 1 |  |
| `dc_filter` | sim ou não | sim |  |
| `hiss_db` | número, de -100 a -20 | -100.0 |  |
| `output_db` | número, de -60 a 24 | 0.0 |  |

#### Draw

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"draw"` | `draw` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `channel` | `"both"` ou `"left"` ou `"right"` | `both` |  |
| `values` | lista de número (pelo menos 1) |  |  |

#### Echo

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"echo"` | `echo` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `delay_seconds` | número, de 0.001 a 5 | 1.0 |  |
| `decay` | número, de 0 a 1 | 0.5 |  |
| `extend_tail` | sim ou não | não |  |

#### EntrySound

Usado em `HtmlOverlay.sound`, `ImageOverlay.sound`, `TextOverlay.sound`, `Transition.sound`, `VideoOverlay.sound`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `sound` | texto | nenhum | Nome do efeito; vazio usa o som padrão do tipo. |
| `volume` | número, de 0 a 1.5 | 1.0 | Volume do efeito. |
| `offset` | número, de -2 a 2 | 0.0 | Antecipa (negativo) ou atrasa o som, em segundos. |

#### Envelope

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"envelope"` | `envelope` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `points` | lista de `EnvelopePoint` (pelo menos 1) |  |  |

#### EnvelopePoint

Usado em `Envelope.points`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `at` | número, mínimo 0 | obrigatório |  |
| `db` | número, de -120 a 24 | obrigatório |  |

#### FadeIn

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"fade_in"` | `fade_in` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `duration` | número, maior que 0, até 3600 | 1.0 |  |
| `curve` | `"linear"` ou `"logarithmic"` ou `"exponential"` ou `"sine"` ou `"quadratic"` | `linear` |  |

#### FadeOut

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"fade_out"` | `fade_out` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `duration` | número, maior que 0, até 3600 | 1.0 |  |
| `curve` | `"linear"` ou `"logarithmic"` ou `"exponential"` ou `"sine"` ou `"quadratic"` | `linear` |  |

#### FilterCurveEq

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"filter_curve_eq"` | `filter_curve_eq` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `points` | lista de `CurvePoint` (pelo menos 1) | os valores padrão do bloco |  |
| `scale` | `"log"` ou `"linear"` | `log` |  |
| `interpolation` | `"cubic"` ou `"cosine"` ou `"linear"` | `cubic` |  |
| `length` | inteiro, de 21 a 8191 | 8191 |  |

#### GeneratedSound

Usado em `AudioSettings.generated`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `generator` | texto | obrigatório | O tipo do gerador: tone, chirp, noise, dtmf, silence, pluck, risset_drum, rhythm_track ou sample_data. |
| `params` | objeto | vazio | Os parâmetros do gerador (frequência, amplitude em dBFS, andamento...); os que faltam ficam no padrão e a spec guarda todos. |
| `start` | número, mínimo 0 | 0.0 | Instante do vídeo final em que o som começa, em segundos. |
| `duration` | número, maior que 0, até 600 | obrigatório | Quanto o som dura, em segundos (até 600): o gerador enche exatamente esse tempo. |
| `volume` | número, de 0 a 4 | 1.0 | Ganho linear do item sobre o nível do gerador (1 é o nível dele); não se nivela contra a voz. |
| `pan` | número, de -1 a 1 | 0.0 | Equilíbrio esquerda/direita do item, de -1 (tudo à esquerda) a 1 (tudo à direita). Soma ao pan da trilha dele. |
| `effects` | lista de `Amplify` ou `Normalize` ou `Invert` ou `Reverse` ou `Repeat` ou `Delay` ou `Echo` ou `Reverb` ou `Distortion` ou `Phaser` ou `Tremolo` ou `Wahwah` ou `Vocoder` ou `Draw` ou `Compressor` ou `Limiter` ou `NoiseGate` ou `LoudnessNormalize` ou `Silence` ou `Cut` ou `Envelope` ou `Channels` ou `BassTreble` ou `LowShelf` ou `HighShelf` ou `Highpass` ou `Lowpass` ou `Notch` ou `ClassicFilter` ou `GraphicEq` ou `FilterCurveEq` ou `FadeIn` ou `FadeOut` ou `AdjustableFade` ou `StudioFadeOut` ou `ChangePitch` ou `ChangeSpeed` ou `ChangeTempo` ou `SlidingStretch` ou `Paulstretch` ou `Plugin` ou `NoiseReduction` ou `ClickRemoval` ou `ClipFix` ou `Repair` ou `SpectralDelete` ou `SpectralMultiTool` ou `SpectralParametricEq` ou `SpectralShelves` | vazio | Cadeia de efeitos de áudio do item, na ordem em que o som passa por eles (`dmaker audio effects` lista os efeitos). Cada efeito tem `type`, `enabled` (liga e desliga sem apagar), `start` e `end` (o intervalo, em segundos do item) e os parâmetros dele. |

#### GraphicEq

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"graphic_eq"` | `graphic_eq` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `gains_db` | lista de número, de -20 a 20 (pelo menos 31) | os valores padrão do bloco |  |
| `interpolation` | `"bands"` ou `"cubic"` ou `"cosine"` ou `"linear"` | `bands` |  |
| `length` | inteiro, de 21 a 8191 | 8191 |  |

#### HighShelf

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"high_shelf"` | `high_shelf` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `frequency_hz` | número, de 1 a 20000 | 4000.0 |  |
| `gain_db` | número, de -40 a 40 | 6.0 |  |
| `slope` | número, de 0.1 a 1 | 1.0 |  |

#### Highpass

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"highpass"` | `highpass` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `slope_db` | `"6"` ou `"12"` ou `"18"` ou `"24"` ou `"30"` ou `"36"` ou `"42"` ou `"48"` | 6 |  |
| `frequency_hz` | número, de 1 a 20000 | 100.0 |  |

#### HtmlOverlay

Usado em `Project.overlays`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"html"` | `html` | Tipo do item: escolhe qual dos blocos vale. |
| `src` | texto | nenhum | Arquivo `.html` (a página inteira nele) ou pasta com `index.html` e os arquivos que a página usa, relativo à pasta da spec. |
| `infographic` | texto | nenhum |  |
| `start` | número, mínimo 0 | 0.0 | Quando a animação entra, em segundos. |
| `end` | número, mínimo 0 | nenhum | Quando some; vazio vai até o fim do vídeo. |
| `region` | texto | nenhum | Nome de uma região declarada em `regions`: o item se encaixa nela no lugar de `position`, `x` e `y`. |
| `x` | número, de 0 a 1 | nenhum | Posição horizontal do centro, de 0 a 1 (use junto de `y`). |
| `y` | número, de 0 a 1 | nenhum | Posição vertical do centro, de 0 a 1 (use junto de `x`). |
| `width` | número, maior que 0, até 1 | 1.0 | Largura da área, em fração da largura do quadro (sem `region`). |
| `height` | número, maior que 0, até 1 | 1.0 | Altura da área, em fração da altura do quadro (sem `region`). |
| `size` | lista de qualquer valor (pelo menos 2) | nenhum | Largura e altura da página, em px na base 1080; vazio desenha no tamanho da área, sem escala. |
| `data` | objeto | vazio | Dicionário livre entregue à página como `dmaker.data`; entra na chave do cache. |
| `files` | mapa de texto | vazio |  |
| `anchor` | `CaptionAnchor` | nenhum |  |
| `motion_blur` | `MotionBlur` | nenhum | Borrão de movimento por subquadros: `true` liga com os valores padrão, um objeto ajusta, vazio desliga. |
| `layer` | `"front"` ou `"behind-person"` | `front` | `front` (padrão, na frente de tudo) ou `behind-person`, que passa a animação atrás da pessoa recortada. |
| `sound` | sim ou não ou texto ou `EntrySound` | nenhum | Efeito sonoro na entrada: `true` usa o som padrão do tipo, um nome escolhe outro. |

#### ImageOverlay

Usado em `Project.overlays`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"image"` | `image` | Tipo do item: escolhe qual dos blocos vale. |
| `src` | texto | `logo` | `logo`, `logo:symbol`, `logo:horizontal_dark`, `logo:symbol_dark` ou o caminho de um PNG. |
| `position` | `"top-left"` ou `"top-right"` ou `"bottom-left"` ou `"bottom-right"` ou `"top"` ou `"bottom"` ou `"center"` | `top-right` | Canto ou borda onde fica. |
| `x` | número, de 0 a 1 | nenhum | Posição horizontal do centro, de 0 a 1 (use junto de `y`). |
| `y` | número, de 0 a 1 | nenhum | Posição vertical do centro, de 0 a 1 (use junto de `x`). |
| `region` | texto | nenhum | Nome de uma região declarada em `regions`: o item se encaixa nela no lugar de `position`, `x` e `y`. |
| `width` | número, maior que 0, até 1 | 0.22 | Largura, em fração da largura do quadro. |
| `margin` | número, mínimo 0 | 40 | Margem da borda, em px na base 1080. |
| `safe_zone` | sim ou não | sim | Respeita a área que a interface do app cobre; `false` cola no canto. |
| `opacity` | número, de 0 a 1 | 1.0 | Opacidade: 1 sólida. |
| `start` | número, mínimo 0 | 0.0 | Quando aparece, em segundos. |
| `end` | número, mínimo 0 | nenhum | Quando some; vazio vai até o fim do vídeo. |
| `fade` | número, mínimo 0 | 0.3 | Entrada e saída graduais, em segundos. |
| `sound` | sim ou não ou texto ou `EntrySound` | nenhum | Efeito sonoro na entrada: `true` usa o som padrão do tipo, um nome escolhe outro. |
| `shape` | `"rect"` ou `"circle"` | `rect` | `rect` (padrão) ou `circle`, que recorta o maior quadrado central da imagem num círculo. |

#### ImageSegment

Usado em `Project.timeline`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `label` | texto | nenhum | Rótulo que aparece na linha do tempo da interface. |
| `transition` | `Transition` | nenhum | Como o item entra, vindo do anterior. |
| `fade_in` | número, mínimo 0 | 0.0 | Entrada gradual, em segundos. |
| `fade_out` | número, mínimo 0 | 0.0 | Saída gradual, em segundos. |
| `reframe` | `Reframe` | os valores padrão do bloco | Como o vídeo ou a imagem é ajustado ao formato de saída. |
| `color` | `ColorAdjust` | os valores padrão do bloco | Ajuste de cor e efeitos de acabamento. |
| `look` | texto | nenhum | Look do trecho: vence o do projeto, e `nenhum` desliga o do projeto. |
| `type` | `"image"` | `image` | Tipo do item: escolhe qual dos blocos vale. |
| `src` | texto | obrigatório | Arquivo da imagem. |
| `duration` | número, maior que 0 | 3.0 | Quanto tempo a imagem fica na tela, em segundos. |
| `motion` | `"none"` ou `"zoom-in"` ou `"zoom-out"` ou `"pan-left"` ou `"pan-right"` | `zoom-in` | Movimento de câmera sobre a imagem (zoom ou deslocamento). |
| `motion_amount` | número, de 0 a 0.6 | 0.12 | Intensidade do movimento (0,04 a 0,15 fica elegante). |

#### Invert

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"invert"` | `invert` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |

#### Limiter

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"limiter"` | `limiter` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `limit_type` | `"hard"` ou `"soft"` | `hard` |  |
| `ceiling_db` | número, de -24 a 0 | -1.0 |  |
| `input_gain_db` | número, de 0 a 36 | 0.0 |  |
| `lookahead_ms` | número, de 0.1 a 80 | 5.0 |  |
| `release_ms` | número, de 1 a 8000 | 50.0 |  |

#### LoudnessNormalize

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"loudness_normalize"` | `loudness_normalize` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `mode` | `"lufs"` ou `"rms"` | `lufs` |  |
| `target_db` | número, de -70 a 0 | -23.0 |  |
| `dual_mono` | sim ou não | sim |  |

#### LowShelf

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"low_shelf"` | `low_shelf` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `frequency_hz` | número, de 1 a 20000 | 200.0 |  |
| `gain_db` | número, de -40 a 40 | 6.0 |  |
| `slope` | número, de 0.1 a 1 | 1.0 |  |

#### Lowpass

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"lowpass"` | `lowpass` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `slope_db` | `"6"` ou `"12"` ou `"18"` ou `"24"` ou `"30"` ou `"36"` ou `"42"` ou `"48"` | 6 |  |
| `frequency_hz` | número, de 1 a 20000 | 1000.0 |  |

#### Marker

Usado em `Project.markers`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `at` | número, mínimo 0 | nenhum | Instante do marcador, em segundos do vídeo final (use `start` e `end` para uma região). |
| `start` | número, mínimo 0 | nenhum | Início de uma região, em segundos do vídeo final. |
| `end` | número, mínimo 0 | nenhum | Fim de uma região, em segundos do vídeo final (maior que `start`). |
| `text` | texto | texto vazio | O que o marcador diz; `marker:<texto>` o acha no edit_project. |
| `color` | texto | nenhum | Cor #RRGGBB na linha do tempo; vazio usa a do tema. |
| `group` | texto | texto vazio | Trilha de marcadores (vazio é a padrão, MK); sem `/`. |
| `low_hz` | número, mínimo 0 | nenhum | Frequência de baixo de um marcador espectral do Audacity. |
| `high_hz` | número, mínimo 0 | nenhum | Frequência de cima de um marcador espectral do Audacity. |

#### Matte

Usado em `ClipSegment.matte`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `background` | texto | `#FFFFFF` | Cor do fundo novo: hex ou chave do tema (`primary`, `accent`, `mint`, `white`). |
| `model` | `"resnet50"` ou `"mobilenetv3"` | `resnet50` | `resnet50` separa melhor; `mobilenetv3` é mais leve e rápido (bom para rascunho). |
| `downsample` | número, maior que 0, até 1 | nenhum | Reduz a resolução do recorte para acelerar; vazio escolhe sozinho. |

#### MotionBlur

Usado em `HtmlOverlay.motion_blur`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `subframes` | inteiro, de 2 a 16 | 5 | Quantos instantes são capturados por quadro (de 2 a 16); o tempo do render cresce na mesma proporção. |
| `shutter` | número, maior que 0, até 1 | 0.5 | Fração do intervalo entre quadros em que o obturador fica aberto: 0,5 é o de 180 graus do cinema, 1 borra de um quadro ao seguinte. |

#### MulticamBlock

Usado em `Project.multicam`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `at` | inteiro, mínimo 0 | obrigatório | Posição na linha do tempo onde entram os clipes planejados. |
| `cameras` | lista de texto (pelo menos 1) | obrigatório | Fontes que podem aparecer nos clipes. |
| `main` | texto | obrigatório | Câmera que fica mais tempo em tela. |
| `audio` | texto | obrigatório | Fonte cuja fala é transcrita para reconhecer as fases da cerimônia. |
| `cadence` | lista de qualquer valor (pelo menos 2) | os valores padrão do bloco | Segundos na câmera principal e na secundária, em cada rodada. |
| `phases` | `"casamento"` ou lista de `PhaseRuleSpec` | `casamento` | `casamento` usa as fases padrão do rito; ou uma lista de regras próprias. |
| `min_clip` | número, maior que 0 | 4.0 | Menor duração de um clipe, em segundos. |
| `snap_window` | número, mínimo 0 | 5.0 | Encaixa o corte numa pausa da fala a até esta distância, em segundos. |
| `pause` | número, mínimo 0 | 0.6 | Silêncio mínimo que conta como pausa, em segundos. |
| `start` | número | nenhum | Onde a cerimônia começa no relógio da sessão; vazio cobre tudo. |
| `end` | número | nenhum | Onde a cerimônia termina no relógio da sessão; vazio cobre tudo. |
| `transition_in` | `Transition` | nenhum | Transição do primeiro clipe planejado. |
| `label` | texto | nenhum | Rótulo na interface. |

#### Music

Usado em `AudioSettings.music`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `src` | texto | obrigatório | Arquivo da trilha. |
| `volume` | número, de 0 a 2 | 0.18 | Volume da música (0,1 a 0,3 costuma bastar). |
| `fade_in` | número, mínimo 0 | 1.0 | Entrada gradual, em segundos. |
| `fade_out` | número, mínimo 0 | 2.0 | Saída gradual, em segundos. |
| `start_at` | número, mínimo 0 | 0.0 | Ponto do arquivo onde a música começa, em segundos. |
| `spans` | lista de `MusicSpan` | vazio | Janelas do vídeo em que a música toca (trilha só na abertura e no encerramento, por exemplo). |
| `loop` | sim ou não | sim | Repete a música se ela acabar antes do vídeo. |
| `ducking` | sim ou não | sim | Abaixa a música quando há voz. |
| `duck_threshold` | número, maior que 0, até 1 | 0.02 | Nível da voz a partir do qual a música abaixa. |
| `duck_ratio` | número, de 1 a 20 | 6 | Quanto a música abaixa quando há voz. |
| `duck_release` | número, de 10 a 5000 | 350 | Tempo para a música voltar ao volume, em milissegundos. |
| `pan` | número, de -1 a 1 | 0.0 | Equilíbrio esquerda/direita do item, de -1 (tudo à esquerda) a 1 (tudo à direita). Soma ao pan da trilha dele. |
| `effects` | lista de `Amplify` ou `Normalize` ou `Invert` ou `Reverse` ou `Repeat` ou `Delay` ou `Echo` ou `Reverb` ou `Distortion` ou `Phaser` ou `Tremolo` ou `Wahwah` ou `Vocoder` ou `Draw` ou `Compressor` ou `Limiter` ou `NoiseGate` ou `LoudnessNormalize` ou `Silence` ou `Cut` ou `Envelope` ou `Channels` ou `BassTreble` ou `LowShelf` ou `HighShelf` ou `Highpass` ou `Lowpass` ou `Notch` ou `ClassicFilter` ou `GraphicEq` ou `FilterCurveEq` ou `FadeIn` ou `FadeOut` ou `AdjustableFade` ou `StudioFadeOut` ou `ChangePitch` ou `ChangeSpeed` ou `ChangeTempo` ou `SlidingStretch` ou `Paulstretch` ou `Plugin` ou `NoiseReduction` ou `ClickRemoval` ou `ClipFix` ou `Repair` ou `SpectralDelete` ou `SpectralMultiTool` ou `SpectralParametricEq` ou `SpectralShelves` | vazio | Cadeia de efeitos de áudio do item, na ordem em que o som passa por eles (`dmaker audio effects` lista os efeitos). Cada efeito tem `type`, `enabled` (liga e desliga sem apagar), `start` e `end` (o intervalo, em segundos do item) e os parâmetros dele. |
| `bpm` | número, de 20 a 400 | nenhum | Andamento da música em batidas por minuto (`dmaker audio tempo detect` o mede); vazio é desconhecido. |
| `beat_offset` | número, de 0 a 3600 | 0.0 | Onde cai o primeiro tempo dentro do arquivo da música, em segundos. |
| `stretch_to_tempo` | sim ou não | não | Estica a música, sem mudar o tom, até o andamento do projeto (`audio.tempo`); precisa do `bpm` da música. |

#### MusicSpan

Usado em `Music.spans`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `start` | número, mínimo 0 | 0.0 | Início da janela no vídeo final, em segundos. |
| `end` | número, mínimo 0 | nenhum | Fim da janela; vazio vai até o fim do vídeo. |
| `start_at` | número, mínimo 0 | 0.0 | Ponto do arquivo onde a música entra nesta janela (com `tail`, a folga antes do fim). |
| `fade_in` | número, mínimo 0 | 1.0 | Entrada gradual, em segundos. |
| `fade_out` | número, mínimo 0 | 2.0 | Saída gradual, em segundos. |
| `from_end` | sim ou não | não | Conta `start` e `end` a partir do fim do vídeo. |
| `tail` | sim ou não | não | Toca o final da música, terminando junto com a janela. |

#### Narration

Usado em `AudioSettings.narration`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `text` | texto | nenhum | O texto falado (use `text` ou `script`, nunca os dois). |
| `script` | texto | nenhum | Arquivo .txt com o roteiro, relativo à pasta do projeto. |
| `voice` | texto | nenhum | Id de uma voz da biblioteca (`dmaker voice list`); vazio usa a voz automática. |
| `instruct` | texto | nenhum | Descrição da voz, quando não há uma voz escolhida. |
| `start` | número, mínimo 0 | 0.0 | Instante do vídeo em que a fala começa, em segundos. |
| `volume` | número, de 0 a 4 | 1.0 | Volume da fala. |
| `speed` | número, de 0.5 a 2 | 1.0 | Velocidade da fala (1 normal). |
| `language` | texto | `pt` | Idioma da fala. |
| `seed` | inteiro | nenhum | Semente: a mesma semente repete a mesma fala. |
| `pan` | número, de -1 a 1 | 0.0 | Equilíbrio esquerda/direita do item, de -1 (tudo à esquerda) a 1 (tudo à direita). Soma ao pan da trilha dele. |
| `effects` | lista de `Amplify` ou `Normalize` ou `Invert` ou `Reverse` ou `Repeat` ou `Delay` ou `Echo` ou `Reverb` ou `Distortion` ou `Phaser` ou `Tremolo` ou `Wahwah` ou `Vocoder` ou `Draw` ou `Compressor` ou `Limiter` ou `NoiseGate` ou `LoudnessNormalize` ou `Silence` ou `Cut` ou `Envelope` ou `Channels` ou `BassTreble` ou `LowShelf` ou `HighShelf` ou `Highpass` ou `Lowpass` ou `Notch` ou `ClassicFilter` ou `GraphicEq` ou `FilterCurveEq` ou `FadeIn` ou `FadeOut` ou `AdjustableFade` ou `StudioFadeOut` ou `ChangePitch` ou `ChangeSpeed` ou `ChangeTempo` ou `SlidingStretch` ou `Paulstretch` ou `Plugin` ou `NoiseReduction` ou `ClickRemoval` ou `ClipFix` ou `Repair` ou `SpectralDelete` ou `SpectralMultiTool` ou `SpectralParametricEq` ou `SpectralShelves` | vazio | Cadeia de efeitos de áudio do item, na ordem em que o som passa por eles (`dmaker audio effects` lista os efeitos). Cada efeito tem `type`, `enabled` (liga e desliga sem apagar), `start` e `end` (o intervalo, em segundos do item) e os parâmetros dele. |

#### NoiseGate

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"noise_gate"` | `noise_gate` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `threshold_db` | número, de -96 a -6 | -40.0 |  |
| `reduction_db` | número, de 0 a 100 | 24.0 |  |
| `attack_ms` | número, de 1 a 1000 | 10.0 |  |
| `hold_ms` | número, de 0 a 5000 | 50.0 |  |
| `release_ms` | número, de 10 a 4000 | 100.0 |  |
| `stereo_link` | sim ou não | sim |  |

#### NoiseProfile

Usado em `AudioSettings.noise_profiles`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `target` | texto | obrigatório |  |
| `start` | número, mínimo 0 | obrigatório |  |
| `end` | número, maior que 0 | obrigatório |  |

#### NoiseReduction

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"noise_reduction"` | `noise_reduction` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `reduction_db` | número, de 0 a 48 | 12.0 |  |
| `sensitivity` | número, de 0 a 24 | 6.0 |  |
| `smoothing_bands` | inteiro, de 0 a 12 | 3 |  |
| `profile` | texto | `auto` |  |

#### Normalize

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"normalize"` | `normalize` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `peak_db` | número, de -100 a 0 | -1.0 |  |
| `remove_dc` | sim ou não | sim |  |
| `stereo_independent` | sim ou não | não |  |

#### Notch

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"notch"` | `notch` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `frequency_hz` | número, de 1 a 20000 | 60.0 |  |
| `q` | número, de 0.1 a 100 | 1.0 |  |

#### Output

Usado em `Project.output`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `preset` | texto | `instagram/reels` | Plataforma e formato (`dmaker presets` lista todos); `audio/mp3`, `audio/wav`... gravam só o som, sem imagem. |
| `path` | texto | nenhum | Arquivo de saída; vazio grava em output/ com o nome do projeto e do formato. |
| `fps` | número, maior que 0, até 120 | nenhum | Quadros por segundo; vazio usa o do formato. |
| `encoder` | `"x264"` ou `"auto"` ou `"nvenc"` ou `"amf"` ou `"qsv"` | `x264` | `x264` tem a melhor qualidade; `auto` usa a placa de vídeo quando o `dmaker doctor` achar uma. |
| `quality` | `"max"` ou `"high"` ou `"medium"` ou `"draft"` | `high` | `draft` é o mais rápido; `high` é o padrão; `max` é o mais lento e dá arquivo menor. |
| `thumbnail_at` | número, mínimo 0 | nenhum | Instante da capa, em segundos. |
| `guides` | sim ou não | não | Desenha as zonas seguras do formato por cima do vídeo. |
| `audio_format` | `AudioFormat` | nenhum | Só com um formato de áudio: taxa de amostragem, canais, profundidade ou taxa de bits do arquivo. |
| `metadata` | `AudioMetadata` | nenhum | Etiquetas do arquivo de áudio (artista, título, álbum...); completam o modelo `metadata` da marca. |

#### Paulstretch

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"paulstretch"` | `paulstretch` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `stretch_factor` | número, de 1 a 1000 | 10.0 |  |
| `time_resolution` | número, de 0.01 a 10 | 0.25 |  |

#### PersonaBackground

Usado em `PersonaSegment.background`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `color` | texto | nenhum | Ajuste de cor e efeitos de acabamento. |
| `image` | texto | nenhum |  |
| `clip` | texto | nenhum |  |
| `clip_start` | número, mínimo 0 | 0.0 |  |

#### PersonaMark

Usado em `PersonaOverlay.marks`, `PersonaSegment.marks`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `at` | número, mínimo 0 | obrigatório |  |
| `expression` | texto | nenhum |  |
| `gesture` | texto | nenhum |  |

#### PersonaOverlay

Usado em `Project.overlays`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"persona"` | `persona` | Tipo do item: escolhe qual dos blocos vale. |
| `persona` | texto | obrigatório |  |
| `speech` | `PersonaSpeech` | obrigatório |  |
| `start` | número, mínimo 0 | 0.0 |  |
| `end` | número, mínimo 0 | nenhum |  |
| `position` | `"top-left"` ou `"top-right"` ou `"bottom-left"` ou `"bottom-right"` ou `"top"` ou `"bottom"` ou `"center"` | `bottom-right` |  |
| `x` | número, de 0 a 1 | nenhum | Posição horizontal do centro, de 0 a 1 (use junto de `y`). |
| `y` | número, de 0 a 1 | nenhum | Posição vertical do centro, de 0 a 1 (use junto de `x`). |
| `width` | número, maior que 0, até 1 | 0.34 |  |
| `aspect` | texto | `3:4` |  |
| `margin` | número, mínimo 0 | 40 |  |
| `background` | texto | nenhum |  |
| `shape` | `"rect"` ou `"rounded"` ou `"circle"` | `rounded` |  |
| `radius` | número, de 0 a 0.5 | 0.08 |  |
| `fade` | número, mínimo 0 | 0.25 |  |
| `expression` | texto | `neutral` |  |
| `marks` | lista de `PersonaMark` | vazio |  |

#### PersonaSegment

Usado em `Project.timeline`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `label` | texto | nenhum | Rótulo que aparece na linha do tempo da interface. |
| `transition` | `Transition` | nenhum | Como o item entra, vindo do anterior. |
| `fade_in` | número, mínimo 0 | 0.0 | Entrada gradual, em segundos. |
| `fade_out` | número, mínimo 0 | 0.0 | Saída gradual, em segundos. |
| `reframe` | `Reframe` | os valores padrão do bloco | Como o vídeo ou a imagem é ajustado ao formato de saída. |
| `color` | `ColorAdjust` | os valores padrão do bloco | Ajuste de cor e efeitos de acabamento. |
| `look` | texto | nenhum | Look do trecho: vence o do projeto, e `nenhum` desliga o do projeto. |
| `type` | `"persona"` | `persona` | Tipo do item: escolhe qual dos blocos vale. |
| `persona` | texto | obrigatório |  |
| `speech` | `PersonaSpeech` | obrigatório |  |
| `duration` | número, maior que 0 | nenhum |  |
| `tail` | número, de 0 a 5 | 0.5 |  |
| `expression` | texto | `neutral` |  |
| `marks` | lista de `PersonaMark` | vazio |  |
| `background` | `PersonaBackground` | os valores padrão do bloco |  |

#### PersonaSpeech

Usado em `PersonaOverlay.speech`, `PersonaSegment.speech`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `text` | texto | nenhum |  |
| `audio` | texto | nenhum |  |
| `language` | texto | `pt` |  |
| `speed` | número, de 0.5 a 2 | 1.0 |  |
| `instruct` | texto | nenhum |  |
| `seed` | inteiro | nenhum |  |
| `volume` | número, de 0 a 4 | 1.0 |  |

#### PhaseRuleSpec

Usado em `MulticamBlock.phases`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `name` | texto | obrigatório | Nome da fase. |
| `match` | lista de texto (pelo menos 1) | obrigatório | Termos que, ditos na fala, marcam o começo da fase. |
| `main` | texto | nenhum | Câmera principal só nesta fase. |
| `cadence` | lista de qualquer valor (pelo menos 2) | os valores padrão do bloco | Cadência de troca só nesta fase. |
| `max_duration` | número, maior que 0 | nenhum | Quanto a fase pode durar, em segundos. |

#### Phaser

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"phaser"` | `phaser` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `stages` | inteiro, de 2 a 24 | 2 |  |
| `dry_wet` | número, de 0 a 255 | 128.0 |  |
| `lfo_hz` | número, de 0.001 a 4 | 0.4 |  |
| `phase_degrees` | número, de 0 a 359 | 0.0 |  |
| `depth` | número, de 0 a 255 | 100.0 |  |
| `feedback_percent` | número, de -100 a 100 | 0.0 |  |
| `output_db` | número, de -30 a 30 | -6.0 |  |

#### Plugin

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"plugin"` | `plugin` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `format` | `"lv2"` ou `"ladspa"` | `lv2` |  |
| `plugin` | texto | texto vazio |  |
| `params` | mapa de número | vazio |  |

#### ProgressBar

Usado em `Project.overlays`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"progress-bar"` | `progress-bar` | Tipo do item: escolhe qual dos blocos vale. |
| `color` | texto | nenhum | Cor da barra; vazio usa o destaque da marca. |
| `height` | número, maior que 0 | 10 | Espessura, em px. |
| `position` | `"top"` ou `"bottom"` | `bottom` | Em cima ou embaixo. |
| `track_alpha` | número, de 0 a 1 | 0.25 | Opacidade do fundo da barra. |

#### Reframe

Usado em `CardSegment.reframe`, `ClipSegment.reframe`, `ImageSegment.reframe`, `PersonaSegment.reframe`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `mode` | `"auto"` ou `"crop"` ou `"pad"` ou `"blur"` ou `"brand"` ou `"stretch"` | `auto` | `auto` decide; `crop` preenche e corta; `pad` põe barras; `blur` usa fundo desfocado; `brand` usa o fundo da marca; `stretch` estica. |
| `focus` | lista de qualquer valor (pelo menos 2) | os valores padrão do bloco | Ponto do assunto, de 0 a 1 em x e y; o corte mantém esse ponto visível. |
| `zoom` | número, de 1 a 3 | 1.0 | Aproxima o enquadramento (1 sem zoom). |
| `pad_color` | texto | `#000000` | Cor das barras do modo `pad`. |
| `blur` | número, de 1 a 100 | 28.0 | Força do desfoque do modo `blur`. |
| `margin` | número, de 0 a 0.3 | 0.05 | Margem do vídeo dentro do fundo do modo `brand`. |
| `radius` | número, de 0 a 0.2 | 0.018 | Cantos arredondados do modo `brand`. |
| `variant` | `"light"` ou `"dark"` | nenhum | `light` ou `dark` para o fundo do modo `brand`. |

#### Region

Usado em `Project.regions`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `x` | número, entre 0 e 1, sem os extremos | obrigatório | Centro da região na horizontal, de 0 a 1. |
| `y` | número, entre 0 e 1, sem os extremos | obrigatório | Centro da região na vertical, de 0 a 1. |
| `width` | número, maior que 0, até 1 | obrigatório | Largura, em fração do quadro. |
| `height` | número, maior que 0, até 1 | obrigatório | Altura, em fração do quadro. |

#### Repair

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"repair"` | `repair` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |

#### Repeat

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"repeat"` | `repeat` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `times` | inteiro, de 1 a 100 | 2 |  |

#### Reverb

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"reverb"` | `reverb` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `room_size` | número, de 0 a 100 | 75.0 |  |
| `pre_delay_ms` | número, de 0 a 200 | 10.0 |  |
| `reverberance` | número, de 0 a 100 | 50.0 |  |
| `damping` | número, de 0 a 100 | 50.0 |  |
| `tone_low` | número, de 0 a 100 | 100.0 |  |
| `tone_high` | número, de 0 a 100 | 100.0 |  |
| `wet_db` | número, de -60 a 10 | -1.0 |  |
| `dry_db` | número, de -60 a 10 | -1.0 |  |
| `stereo_width` | número, de 0 a 100 | 100.0 |  |
| `wet_only` | sim ou não | não |  |
| `extend_tail` | sim ou não | não |  |

#### Reverse

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"reverse"` | `reverse` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |

#### SfxCue

Usado em `AudioSettings.sfx`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `sound` | texto | obrigatório | Nome de um som da biblioteca (`dmaker sfx list`) ou caminho de um arquivo de áudio. |
| `at` | número, mínimo 0 | obrigatório | Instante no vídeo final, em segundos. |
| `volume` | número, de 0 a 1.5 | 1.0 | Volume do efeito (1 é o nível de referência). |

#### Silence

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"silence"` | `silence` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |

#### SlidingStretch

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"sliding_stretch"` | `sliding_stretch` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `tempo_start` | número, de -90 a 900 | 0.0 |  |
| `tempo_end` | número, de -90 a 900 | -50.0 |  |
| `pitch_start` | número, de -48 a 48 | 0.0 |  |
| `pitch_end` | número, de -48 a 48 | -12.0 |  |
| `preserve_formants` | sim ou não | não |  |

#### SourceRef

Usado em `Project.sources`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `src` | texto | nenhum | Arquivo da fonte. |
| `parts` | lista de texto | vazio | Lista de arquivos, em ordem, de uma câmera que grava em vários arquivos. |
| `sync` | `"auto"` ou número | 0.0 | `auto` descobre pelo áudio onde a fonte começa; ou o deslocamento em segundos. |
| `audio_stream` | inteiro, mínimo 0 | 0 | Qual faixa de áudio do arquivo usar (0 é a primeira). |
| `label` | texto | nenhum | Rótulo na interface. |

#### SpectralDelete

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"spectral_delete"` | `spectral_delete` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `low_hz` | número, de 0 a 24000 | nenhum |  |
| `high_hz` | número, de 0 a 24000 | nenhum |  |

#### SpectralMultiTool

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"spectral_multi_tool"` | `spectral_multi_tool` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `low_hz` | número, de 0 a 24000 | nenhum |  |
| `high_hz` | número, de 0 a 24000 | nenhum |  |

#### SpectralParametricEq

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"spectral_eq"` | `spectral_eq` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `low_hz` | número, de 0 a 24000 | nenhum |  |
| `high_hz` | número, de 0 a 24000 | nenhum |  |
| `gain_db` | número, de -60 a 30 | -20.0 |  |

#### SpectralShelves

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"spectral_shelves"` | `spectral_shelves` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `low_hz` | número, de 0 a 24000 | nenhum |  |
| `high_hz` | número, de 0 a 24000 | nenhum |  |
| `gain_db` | número, de -60 a 30 | -20.0 |  |

#### StudioFadeOut

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"studio_fade_out"` | `studio_fade_out` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `duration` | número, maior que 0, até 3600 | 3.0 |  |
| `final_cutoff` | número, de 50 a 5000 | 200.0 |  |

#### Take

Usado em `VoiceoverClip.takes`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `src` | texto | obrigatório | Arquivo de áudio do take, relativo à pasta da spec. |
| `offset` | número, mínimo 0 | 0.0 | Ponto de entrada do take no arquivo, em segundos. |
| `end` | número, maior que 0 | obrigatório | Ponto de saída do take no arquivo, em segundos. |
| `label` | texto | texto vazio | Nome do take na lista (por exemplo, Original ou Take 2). |

#### Tempo

Usado em `AudioSettings.tempo`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `bpm` | número, de 20 a 400 | obrigatório | Batidas por minuto do projeto (de 20 a 400). |
| `time_signature` | texto | `4/4` | Fórmula de compasso: tempos por compasso e figura, como `4/4`, `3/4` ou `6/8`. |
| `offset` | número, de 0 a 3600 | 0.0 | Segundo do vídeo final em que cai o tempo 1 do compasso 1. |

#### TextOverlay

Usado em `Project.overlays`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"text"` | `text` | Tipo do item: escolhe qual dos blocos vale. |
| `text` | texto | obrigatório | O texto na tela. |
| `secondary` | texto | nenhum | Segunda linha (o cargo, num `lower-third`). |
| `role` | `"hook"` ou `"title"` ou `"subtitle"` ou `"cta"` ou `"lower-third"` ou `"custom"` | `title` | Papel do texto: define aparência e posição (gancho, título, apoio, CTA, nome e cargo). |
| `start` | número, mínimo 0 | 0.0 | Quando aparece, em segundos. |
| `end` | número, mínimo 0 | nenhum | Quando some; vazio vai até o fim do vídeo. |
| `position` | `"top"` ou `"center"` ou `"bottom"` | nenhum | Posição vertical; vazio usa a do papel. |
| `x` | número, de 0 a 1 | nenhum | Posição horizontal do centro, de 0 a 1 (use junto de `y`). |
| `y` | número, de 0 a 1 | nenhum | Posição vertical do centro, de 0 a 1 (use junto de `x`). |
| `region` | texto | nenhum | Nome de uma região declarada em `regions`: o item se encaixa nela no lugar de `position`, `x` e `y`. |
| `animation` | `"none"` ou `"fade"` ou `"pop"` ou `"slide-up"` ou `"typewriter"` | nenhum | Como entra: `fade`, `pop`, `slide-up`, `typewriter` ou `none`. |
| `style` | `TextStyle` | os valores padrão do bloco | Aparência: sobrescreve a do papel. |
| `sound` | sim ou não ou texto ou `EntrySound` | nenhum | Efeito sonoro na entrada: `true` usa o som padrão do tipo, um nome escolhe outro. |
| `layer` | `"front"` ou `"behind-person"` | `front` | `front` (padrão, na frente de tudo) ou `behind-person`, que passa o texto atrás da pessoa recortada. |

#### TextStyle

Usado em `TextOverlay.style`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `font` | texto | nenhum | Fonte. |
| `weight` | `"light"` ou `"regular"` ou `"medium"` ou `"semibold"` ou `"bold"` ou `"extrabold"` | nenhum | Peso da fonte. |
| `size` | número, maior que 0 | nenhum | Tamanho, em px na base 1080. |
| `color` | texto | nenhum | Cor do texto. |
| `outline_color` | texto | nenhum | Cor do contorno. |
| `outline` | número, mínimo 0 | nenhum | Espessura do contorno. |
| `shadow` | número, mínimo 0 | nenhum | Tamanho da sombra. |
| `box` | sim ou não | nenhum | Põe uma caixa atrás do texto. |
| `box_color` | texto | nenhum | Cor da caixa. |
| `box_alpha` | número, de 0 a 1 | nenhum | Opacidade da caixa. |
| `box_radius` | número, mínimo 0 | nenhum | Raio dos cantos da caixa arredondada. |
| `box_padding` | número, mínimo 0 | nenhum | Margem entre o texto e a borda da caixa. |
| `box_shape` | `"block"` ou `"rounded"` | nenhum | `block` é um retângulo em volta do texto; `rounded` é uma caixa arredondada por linha. |
| `uppercase` | sim ou não | nenhum | Escreve em maiúsculas. |
| `align` | `"left"` ou `"center"` ou `"right"` | nenhum | Alinhamento do texto. |
| `max_width` | número, maior que 0, até 1 | nenhum | Largura máxima, em fração do quadro; só pode estreitar. |
| `spacing` | número | nenhum | Espaço entre as letras. |

#### TrackState

Usado em `Project.tracks`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `muted` | sim ou não | não | Trilha de áudio muda (vale no render). |
| `hidden` | sim ou não | não | Trilha oculta (vale no render). |
| `locked` | sim ou não | não | Trilha bloqueada: só a interface respeita. |
| `gain_db` | número, de -60 a 24 | 0.0 | Ganho da trilha de áudio, em dB (como o controle de ganho do cabeçalho de trilha do Audacity). Vale na prévia e no render. |
| `pan` | número, de -1 a 1 | 0.0 | Equilíbrio da trilha de áudio, de -1 (tudo à esquerda) a 1 (tudo à direita); com -1 o canal direito fica em silêncio. |
| `solo` | sim ou não | não | Solo: com alguma trilha de áudio em solo, as outras trilhas de áudio ficam mudas (na prévia e no render). |

#### Transition

Usado em `CardSegment.transition`, `ClipSegment.transition`, `ImageSegment.transition`, `MulticamBlock.transition_in`, `PersonaSegment.transition`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | texto | `fade` | `cut`, as de movimento (`crosszoom`, `whippan`, `blurslide`, `filmburn`, `lightleak`) ou uma do xfade (`fade`, `wipeleft`...). |
| `duration` | número, maior que 0, até 5 | 0.5 | Duração da troca, em segundos (0,3 a 0,6 costuma bastar). |
| `curve` | `"linear"` ou `"ease"` ou `"spring"` | `linear` | Ritmo da troca: `linear`, `ease` (parte e chega devagar) ou `spring` (mola). |
| `sound` | sim ou não ou texto ou `EntrySound` | nenhum | Efeito sonoro na entrada: `true` usa o som padrão do tipo, um nome escolhe outro. |

#### Tremolo

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"tremolo"` | `tremolo` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `waveform` | `"sine"` ou `"triangle"` ou `"sawtooth"` ou `"inverse_sawtooth"` ou `"square"` | `sine` |  |
| `frequency_hz` | número, de 0.001 a 100 | 4.0 |  |
| `phase_degrees` | número, de 0 a 360 | 0.0 |  |
| `depth` | número, de 0 a 100 | 40.0 |  |

#### VideoOverlay

Usado em `Project.overlays`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"video"` | `video` | Tipo do item: escolhe qual dos blocos vale. |
| `src` | texto | nenhum | Arquivo do vídeo (use `src` ou `source`). |
| `source` | texto | nenhum | Nome de uma fonte em `sources`; `offset` passa a ser tempo da sessão. |
| `start` | número, mínimo 0 | 0.0 | Quando aparece na linha do tempo, em segundos. |
| `end` | número, mínimo 0 | nenhum | Quando some; vazio vai até o fim do vídeo. |
| `offset` | número, mínimo 0 | 0.0 | Ponto de entrada no arquivo, em segundos. |
| `position` | `"top-left"` ou `"top-right"` ou `"bottom-left"` ou `"bottom-right"` ou `"top"` ou `"bottom"` ou `"center"` | `bottom-right` | Canto ou borda onde fica. |
| `x` | número, de 0 a 1 | nenhum | Posição horizontal do centro, de 0 a 1 (use junto de `y`). |
| `y` | número, de 0 a 1 | nenhum | Posição vertical do centro, de 0 a 1 (use junto de `x`). |
| `region` | texto | nenhum | Nome de uma região declarada em `regions`: o item se encaixa nela no lugar de `position`, `x` e `y`. |
| `width` | número, maior que 0, até 1 | 0.28 | Largura, em fração da largura do quadro (0,18 a 0,3 para webcam). |
| `aspect` | texto | nenhum | Proporção do quadro, como `16:9`; o círculo é 1:1. |
| `focus` | lista de qualquer valor (pelo menos 2) | os valores padrão do bloco | Ponto da fonte que o corte mantém visível, de 0 a 1 em x e y. |
| `shape` | `"rect"` ou `"rounded"` ou `"circle"` | `rounded` | `rect`, `rounded` ou `circle`. |
| `radius` | número, de 0 a 0.5 | 0.08 | Cantos arredondados do formato `rounded`. |
| `softness` | número, mínimo 0 | 0.0 | Suaviza a borda do recorte. |
| `border` | número, mínimo 0 | 6 | Espessura da borda. |
| `border_color` | texto | `white` | Cor da borda: chave do tema ou hex. |
| `shadow` | sim ou não | sim | Sombra atrás do quadro. |
| `opacity` | número, de 0 a 1 | 1.0 | Opacidade: 1 sólido. |
| `margin` | número, mínimo 0 | 40 | Margem da borda, em px na base 1080. |
| `volume` | número, de 0 a 4 | 1.0 | Volume do áudio do vídeo (0 deixa mudo). |
| `audio_offset` | número, de -60 a 60 | 0.0 | Desloca o som do picture-in-picture em relação à imagem dele, em segundos: positivo atrasa o som. |
| `effects` | lista de `Amplify` ou `Normalize` ou `Invert` ou `Reverse` ou `Repeat` ou `Delay` ou `Echo` ou `Reverb` ou `Distortion` ou `Phaser` ou `Tremolo` ou `Wahwah` ou `Vocoder` ou `Draw` ou `Compressor` ou `Limiter` ou `NoiseGate` ou `LoudnessNormalize` ou `Silence` ou `Cut` ou `Envelope` ou `Channels` ou `BassTreble` ou `LowShelf` ou `HighShelf` ou `Highpass` ou `Lowpass` ou `Notch` ou `ClassicFilter` ou `GraphicEq` ou `FilterCurveEq` ou `FadeIn` ou `FadeOut` ou `AdjustableFade` ou `StudioFadeOut` ou `ChangePitch` ou `ChangeSpeed` ou `ChangeTempo` ou `SlidingStretch` ou `Paulstretch` ou `Plugin` ou `NoiseReduction` ou `ClickRemoval` ou `ClipFix` ou `Repair` ou `SpectralDelete` ou `SpectralMultiTool` ou `SpectralParametricEq` ou `SpectralShelves` | vazio | Cadeia de efeitos de áudio do item, na ordem em que o som passa por eles (`dmaker audio effects` lista os efeitos). Cada efeito tem `type`, `enabled` (liga e desliga sem apagar), `start` e `end` (o intervalo, em segundos do item) e os parâmetros dele. |
| `animation` | `"none"` ou `"fade"` ou `"slide"` | `fade` | Como entra: `fade`, `slide` ou `none`. |
| `fade` | número, mínimo 0 | 0.3 | Entrada e saída graduais, em segundos. |
| `sound` | sim ou não ou texto ou `EntrySound` | nenhum | Efeito sonoro na entrada: `true` usa o som padrão do tipo, um nome escolhe outro. |

#### Vocoder

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"vocoder"` | `vocoder` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `carrier` | `CarrierSound` | os valores padrão do bloco |  |
| `carrier_track` | texto | nenhum |  |
| `carrier_ignores_mute` | sim ou não | não |  |
| `bands` | inteiro, de 1 a 50 | 40 |  |
| `distance` | número, de 1 a 120 | 20.0 |  |
| `original_level` | número, de 0 a 100 | 0.0 |  |
| `noise_level` | número, de 0 a 100 | 25.0 |  |
| `radar_level` | número, de 0 a 100 | 0.0 |  |
| `radar_hz` | número, de 1 a 1000 | 30.0 |  |
| `output_db` | número, de -30 a 30 | -3.0 |  |

#### VoiceoverClip

Usado em `AudioSettings.voiceover`.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `src` | texto | obrigatório | Arquivo de áudio, relativo à pasta da spec. |
| `start` | número, mínimo 0 | 0.0 | Instante do vídeo final em que o áudio começa, em segundos. |
| `offset` | número, mínimo 0 | 0.0 | Ponto de entrada no arquivo, em segundos. |
| `end` | número, mínimo 0 | nenhum | Ponto de saída no arquivo, em segundos; vazio vai até o fim dele. |
| `volume` | número, de 0 a 4 | 1.0 | Volume do áudio. |
| `pan` | número, de -1 a 1 | 0.0 | Equilíbrio esquerda/direita do item, de -1 (tudo à esquerda) a 1 (tudo à direita). Soma ao pan da trilha dele. |
| `effects` | lista de `Amplify` ou `Normalize` ou `Invert` ou `Reverse` ou `Repeat` ou `Delay` ou `Echo` ou `Reverb` ou `Distortion` ou `Phaser` ou `Tremolo` ou `Wahwah` ou `Vocoder` ou `Draw` ou `Compressor` ou `Limiter` ou `NoiseGate` ou `LoudnessNormalize` ou `Silence` ou `Cut` ou `Envelope` ou `Channels` ou `BassTreble` ou `LowShelf` ou `HighShelf` ou `Highpass` ou `Lowpass` ou `Notch` ou `ClassicFilter` ou `GraphicEq` ou `FilterCurveEq` ou `FadeIn` ou `FadeOut` ou `AdjustableFade` ou `StudioFadeOut` ou `ChangePitch` ou `ChangeSpeed` ou `ChangeTempo` ou `SlidingStretch` ou `Paulstretch` ou `Plugin` ou `NoiseReduction` ou `ClickRemoval` ou `ClipFix` ou `Repair` ou `SpectralDelete` ou `SpectralMultiTool` ou `SpectralParametricEq` ou `SpectralShelves` | vazio | Cadeia de efeitos de áudio do item, na ordem em que o som passa por eles (`dmaker audio effects` lista os efeitos). Cada efeito tem `type`, `enabled` (liga e desliga sem apagar), `start` e `end` (o intervalo, em segundos do item) e os parâmetros dele. |
| `takes` | lista de `Take` | vazio | Os outros takes deste trecho (o punch-in guarda a gravação antiga aqui); `voiceover_take_set` troca o que toca. |
| `take_label` | texto | texto vazio | Nome do take que toca agora na lista de takes (por exemplo, Original ou Take 2). |

#### Wahwah

Usado em `AudioSettings.master_effects`, `AudioTrack.effects`, `ClipSegment.effects`, `GeneratedSound.effects`, `Music.effects`, `Narration.effects` e outros.

| Campo | Tipo | Padrão | O que é |
| --- | --- | --- | --- |
| `type` | `"wahwah"` | `wahwah` | Tipo do item: escolhe qual dos blocos vale. |
| `enabled` | sim ou não | sim |  |
| `start` | número, mínimo 0 | nenhum |  |
| `end` | número, mínimo 0 | nenhum |  |
| `lfo_hz` | número, de 0.1 a 4 | 1.5 |  |
| `phase_degrees` | número, de 0 a 359 | 0.0 |  |
| `depth` | número, de 0 a 100 | 70.0 |  |
| `resonance` | número, de 0.1 a 10 | 2.5 |  |
| `offset` | número, de 0 a 100 | 30.0 |  |
| `output_db` | número, de -30 a 30 | -6.0 |  |

<!-- dmaker:fim-gerado spec -->

### Infográficos prontos

<!-- dmaker:gerado infograficos -->

São 7 modelos: `barra`, `contador`, `emoji`, `etiqueta`, `grifo`, `imagem`, `linha`. Na spec, `{"type": "html", "infographic": "contador", "region": "topo", "start": 1, "end": 6, "data": {"ate": 10000}}`: o nome troca o `src`, e `data` leva os parâmetros da tabela do modelo. Valor fora da tabela é apontado no `validate_project`, com o caminho do campo (`overlays[2].data.ate`).

#### `barra`: Barra

Uma barra que enche até um valor, com marcas de divisão e, se quiser, a marca de um limite com o seu rótulo (por exemplo 95 mg de cafeína numa barra até 400 mg).

Tamanho natural da página: 900x300 px (base 1080); duração sugerida: 4 s.

| Parâmetro | Tipo | Padrão | Valores aceitos | O que é |
| --- | --- | --- | --- | --- |
| `valor` | número | obrigatório | de 0 a 1000000000 | Valor. Até onde a barra enche. É o número que aparece contando junto. |
| `maximo` | número | `100` | de 1 a 1000000000 | Valor da barra cheia. O valor que corresponde ao fim da barra (400 numa barra de 0 a 400). |
| `limite` | número | vazio | de 0 a 1000000000 | Limite. Onde fica a marca do limite. Sem ele, não há marca. |
| `rotulo_limite` | texto | `limite` | até 30 caracteres | Nome do limite. O que está escrito junto da marca do limite, como "limite" ou "máximo por dia". |
| `rotulo` | texto | vazio | até 40 caracteres | Descrição do valor. Texto pequeno ao lado do número, como "de cafeína". |
| `sufixo` | texto | vazio | até 12 caracteres | Unidade. A unidade depois dos números, como "mg" ou "%". |
| `marcas` | inteiro | `4` | de 0 a 10 | Divisões da barra. Em quantas partes iguais a barra é dividida (4 em 400 marca 100, 200 e 300). 0 não marca. |
| `duracao` | número | `1.4` | de 0.1 a 30 | Tempo enchendo (s). Quantos segundos a barra leva para encher; depois disso ela fica parada. |
| `easing` | uma opção | `suave` | `suave`, `entrada-saida`, `linear` | Ritmo |
| `cor` | cor | `accent` | `#RRGGBB` ou uma cor da marca | Cor da barra |
| `cor_texto` | cor | `white` | `#RRGGBB` ou uma cor da marca | Cor dos textos |
| `sombra` | sim ou não | `sim` |  | Sombra suave |

#### `contador`: Contador

Um número que conta de um valor até outro, com prefixo e sufixo e formatação brasileira (10.000, 1.234,5). Termina exatamente no valor e fica parado.

Tamanho natural da página: 900x300 px (base 1080); duração sugerida: 4 s.

| Parâmetro | Tipo | Padrão | Valores aceitos | O que é |
| --- | --- | --- | --- | --- |
| `de` | número | `0` | de -1000000000 a 1000000000 | Começa em. O número com que a contagem começa. |
| `ate` | número | obrigatório | de -1000000000 a 1000000000 | Termina em. O número em que a contagem para. É o valor que fica na tela. |
| `prefixo` | texto | vazio | até 30 caracteres | Antes do número. Texto pequeno antes do número, como "+ de R$". |
| `sufixo` | texto | vazio | até 30 caracteres | Depois do número. Texto pequeno depois do número, como "mg" ou "%". |
| `casas` | inteiro | `0` | de 0 a 4 | Casas decimais. Quantas casas depois da vírgula (0 mostra só inteiros). |
| `duracao` | número | `1.2` | de 0.1 a 30 | Tempo contando (s). Quantos segundos a contagem leva; depois disso o número fica parado. |
| `easing` | uma opção | `suave` | `suave`, `entrada-saida`, `linear` | Ritmo da contagem. suave começa rápido e desacelera até o valor; entrada-saida acelera e desacelera; linear mantém a velocidade. |
| `cor` | cor | `accent` | `#RRGGBB` ou uma cor da marca | Cor do número. Uma cor da marca (accent, primary, white...) ou um hexadecimal #RRGGBB. |
| `cor_texto` | cor | `white` | `#RRGGBB` ou uma cor da marca | Cor do prefixo e do sufixo |
| `sombra` | sim ou não | `sim` |  | Sombra suave. Uma sombra leve atrás das letras, para ler sobre qualquer fundo. |

#### `emoji`: Emoji animado

Um emoji animado do Google Noto (joinha, check, coração, fogo, festa, lâmpada, café, gráfico subindo, surpresa, risada). Licença CC BY 4.0: dê o crédito "Animated Noto Emoji, Google, CC BY 4.0" na descrição do vídeo.

Tamanho natural da página: 400x400 px (base 1080); duração sugerida: 3 s.

| Parâmetro | Tipo | Padrão | Valores aceitos | O que é |
| --- | --- | --- | --- | --- |
| `emoji` | uma opção | obrigatório | `joinha`, `check`, `coracao`, `fogo`, `festa`, `lampada`, `cafe`, `grafico`, `surpresa`, `risada` | Emoji |
| `repetir` | sim ou não | `não` |  | Repetir enquanto fica. Desligado, o emoji toca uma vez e para na pose de repouso. Ligado, repete até a composição sair. |
| `entrada` | uma opção | `pop` | `pop`, `fade`, `nenhuma` | Como surge |
| `duracao` | número | `0.35` | de 0.05 a 5 | Tempo para surgir (s) |

#### `etiqueta`: Etiqueta

Um rótulo pequeno de borda arredondada que surge num ponto (como "QUARTO" ou "conteúdo ilustrativo"). O arredondado vem da marca.

Tamanho natural da página: 700x240 px (base 1080); duração sugerida: 3 s.

| Parâmetro | Tipo | Padrão | Valores aceitos | O que é |
| --- | --- | --- | --- | --- |
| `texto` | texto | obrigatório | até 40 caracteres | Texto |
| `x` | número | `0.5` | de 0 a 1 | Posição horizontal. Onde fica o centro da etiqueta, de 0 (borda esquerda da área) a 1 (borda direita). |
| `y` | número | `0.5` | de 0 a 1 | Posição vertical. De 0 (topo da área) a 1 (base). |
| `estilo` | uma opção | `cheia` | `cheia`, `contorno` | Estilo. cheia pinta o fundo da etiqueta; contorno deixa só a borda, sobre um fundo escuro suave. |
| `entrada` | uma opção | `pop` | `pop`, `fade`, `deslizar` | Como surge |
| `tamanho` | número | `56` | de 16 a 240 | Tamanho da letra (px) |
| `duracao` | número | `0.35` | de 0.05 a 5 | Tempo para surgir (s) |
| `cor` | cor | `accent` | `#RRGGBB` ou uma cor da marca | Cor da etiqueta |
| `cor_texto` | cor | vazio | `#RRGGBB` ou uma cor da marca | Cor do texto. Sem escolher, o modelo usa a cor da marca (ou o branco) que contrasta mais com a etiqueta. |
| `sombra` | sim ou não | `sim` |  | Sombra suave |

#### `grifo`: Grifo à mão

Um traço feito à mão que se desenha em volta de uma palavra ou de uma área: círculo, sublinhado, marca-texto ou risco. Com `palavra`, circula essa palavra da legenda no momento em que ela é dita.

Tamanho natural da página: 600x220 px (base 1080); duração sugerida: 3 s. Prende-se a uma palavra da legenda (`palavra`).

| Parâmetro | Tipo | Padrão | Valores aceitos | O que é |
| --- | --- | --- | --- | --- |
| `tipo` | uma opção | `circulo` | `circulo`, `sublinhado`, `marca-texto`, `risco` | Tipo de grifo |
| `palavra` | texto | vazio | até 40 caracteres | Palavra da legenda. A palavra a grifar. O grifo aparece quando ela é dita e ocupa o lugar dela na legenda. Vazio, o grifo ocupa a área do modelo. |
| `ocorrencia` | inteiro | `1` | de 1 a 50 | Qual vez que a palavra aparece. 1 é a primeira vez que a palavra é dita (depois do início da composição), 2 é a segunda, e assim por diante. |
| `permanencia` | uma opção | `linha` | `linha`, `palavra` | Até quando fica. linha deixa o grifo enquanto a linha da legenda está na tela; palavra o tira quando a palavra termina. |
| `recuo` | número | `32` | de 0 a 400 | Folga em volta (px). O espaço entre a palavra e a borda da área do modelo, para o traço caber. |
| `espessura` | número | `6` | de 1 a 30 | Espessura do traço (px) |
| `passadas` | inteiro | `2` | de 1 a 4 | Passadas do traço. Quantas vezes o traço passa sobre si mesmo (2 dá o jeito de caneta rabiscando). |
| `duracao` | número | `0.7` | de 0.1 a 10 | Tempo desenhando (s) |
| `cor` | cor | `accent` | `#RRGGBB` ou uma cor da marca | Cor do traço |

#### `imagem`: Imagem animada

Uma imagem (PNG com transparência, foto) que entra com slide, pop ou zoom e ganha um leve movimento de câmera (Ken Burns) enquanto fica na tela.

Tamanho natural da página: 800x600 px (base 1080); duração sugerida: 4 s.

| Parâmetro | Tipo | Padrão | Valores aceitos | O que é |
| --- | --- | --- | --- | --- |
| `arquivo` | arquivo | obrigatório |  | Imagem. O caminho do arquivo PNG, JPG ou WEBP (relativo à pasta do projeto, ou absoluto). O exemplo.png que vem junto do modelo serve para testar. |
| `entrada` | uma opção | `slide` | `slide`, `pop`, `zoom` | Como entra. slide desliza de um lado; pop cresce com um pequeno quique; zoom chega de perto e assenta. |
| `direcao` | uma opção | `esquerda` | `esquerda`, `direita`, `cima`, `baixo` | De onde vem o slide |
| `duracao` | número | `0.7` | de 0.1 a 5 | Tempo para entrar (s) |
| `ken_burns` | número | `0.06` | de 0 a 0.5 | Movimento de câmera. Quanto a imagem cresce devagar enquanto fica na tela (0,06 é 6%). 0 deixa a imagem parada. |
| `ajuste` | uma opção | `conter` | `conter`, `cobrir` | Encaixe na área. conter mostra a imagem inteira; cobrir preenche a área e corta o que sobra. |
| `cantos` | sim ou não | `não` |  | Cantos arredondados. Arredonda os cantos com o raio da marca. Em PNG com transparência, deixe desligado. |
| `sombra` | sim ou não | `sim` |  | Sombra suave |

#### `linha`: Linha

Uma linha que se desenha de um ponto até outro, com um rótulo na ponta (por exemplo, ligando o prédio ao mapa com "2 quadras da praia"). Os pontos são frações da área do modelo.

Tamanho natural da página: 900x500 px (base 1080); duração sugerida: 4 s.

| Parâmetro | Tipo | Padrão | Valores aceitos | O que é |
| --- | --- | --- | --- | --- |
| `de_x` | número | `0.12` | de 0 a 1 | Ponto de partida, posição horizontal. De 0 (borda esquerda da área) a 1 (borda direita). |
| `de_y` | número | `0.75` | de 0 a 1 | Ponto de partida, posição vertical. De 0 (topo da área) a 1 (base). |
| `ate_x` | número | `0.88` | de 0 a 1 | Ponto de chegada, posição horizontal |
| `ate_y` | número | `0.25` | de 0 a 1 | Ponto de chegada, posição vertical |
| `rotulo` | texto | vazio | até 40 caracteres | Rótulo na ponta. Texto que aparece na chegada da linha, quando ela termina de se desenhar. |
| `rotulo_inicio` | texto | vazio | até 40 caracteres | Rótulo na partida. Texto junto ao ponto de partida (opcional). |
| `pontas` | uma opção | `bolinha` | `bolinha`, `seta`, `nenhuma` | Pontas. bolinha põe uma bolinha em cada ponta; seta põe uma seta na chegada; nenhuma deixa a linha limpa. |
| `espessura` | número | `8` | de 2 a 40 | Espessura (px) |
| `tracejada` | sim ou não | `não` |  | Linha tracejada |
| `duracao` | número | `1` | de 0.1 a 30 | Tempo desenhando (s) |
| `easing` | uma opção | `entrada-saida` | `suave`, `entrada-saida`, `linear` | Ritmo |
| `cor` | cor | `accent` | `#RRGGBB` ou uma cor da marca | Cor da linha |
| `cor_texto` | cor | `white` | `#RRGGBB` ou uma cor da marca | Cor dos rótulos |
| `sombra` | sim ou não | `sim` |  | Sombra suave |

<!-- dmaker:fim-gerado infograficos -->

---

## Solução de problemas

| Sintoma | O que fazer |
| --- | --- |
| "FFmpeg/ffprobe não encontrados" | Rode `dmaker setup`; se persistir, confira `bin/ffmpeg/bin/ffmpeg.exe`, ou defina `DMAKER_FFMPEG_DIR` apontando para uma instalação existente. |
| Vídeo HEVC (ProRes, MOV de câmera) não toca na prévia da interface | Normal: o navegador não decodifica. A interface gera um proxy 540p em segundo plano (`cache/proxy`); espere o aviso sumir ou rode `dmaker proxies <projeto>`. O render final usa o arquivo original. |
| A legenda automática errou uma palavra | Veja "Corrigir uma palavra errada na legenda"; some `vocabulary` e `replacements` em `captions` para não errar de novo. |
| A fala gravada tem uma palavra errada | Veja "Corrigir uma palavra errada sem regravar". |
| Render muito lento | Use `--preview` para iterar; `"quality": "high"` (padrão) já é mais rápido que `"max"`; `"encoder": "auto"` usa a placa de vídeo se o `dmaker doctor` detectar uma; confira se o cache de mezaninos não foi limpo sem necessidade. |
| A interface está com código antigo | Ela mesma detecta e reinicia no próximo render, desde que não haja job em andamento. Senão, feche a janela (`Ctrl+C`) e rode `dmaker ui` de novo. |
| Job com erro | O painel de andamento ou `job_status` mostram a mensagem; erros do ffmpeg trazem as últimas linhas do `stderr` e o comando, para reproduzir com `--dry-run`. |
| "Extra inputs are not permitted" | A spec tem um campo que o modelo não reconhece (nome errado ou a mais). Confira o nome na referência de campos da spec. |
| O servidor MCP `dmaker` não conecta no Claude Code (`CONNECTION_CLOSED`, ou a mensagem "nao existe" com a pasta onde ele procurou o `.venv`) | O Claude Code tem que estar aberto na raiz do clone, que tem a pasta `.venv` (`dmaker setup` e a instalação a criam); uma sessão aberta num worktree não tem `.venv`. Numa sessão nova, aprove o servidor `dmaker` quando o Claude Code pedir. Veja "MCP em outras ferramentas". |
| Porta 8765 ocupada | `dmaker ui --port 8770`, ou defina `DMAKER_UI_URL` para onde a interface já roda, para a CLI e o MCP a encontrarem. |
| Cache grande, ou um trecho preso numa versão antiga | `dmaker clean` (mezaninos, proxies, formas de onda); `dmaker clean --jobs` limpa também o histórico; `dmaker render --force` ignora o cache só naquele render. |
| Disco cheio por causa dos modelos de IA | Veja "Ver, baixar e apagar os modelos de IA". |
| O Ollama não responde (`dmaker agent`, `dmaker ajuda`, dublagem) | Abra o aplicativo do Ollama ou rode `ollama serve`; confira o modelo com `ollama list`. O endereço vem de `DMAKER_OLLAMA_URL`. |
| O PDF não sai (`dmaker manual export`) | Faltam o Playwright ou o Chromium: `pip install -e ".[html]"` e `dmaker setup --html`. O HTML sai sem eles (`--html`). |
| A animação em HTML não renderiza ("O Chromium não está em bin/playwright") | Rode `pip install -e ".[html]"` e `dmaker setup --html`; `dmaker validate` avisa antes do render. |
| Aviso "a composição tentou acessar ... na internet" | A animação em HTML não tem rede: só os arquivos dela. Ponha o arquivo (imagem, JSON, biblioteca) na pasta da composição e aponte para ele. O render segue sem a requisição. |
| Aviso "o plugin ... não está instalado nesta máquina" (ou "desabilitado", "não pode ser usado") | O efeito de plugin é pulado e o render segue. Instale o plugin numa das pastas e rode `dmaker audio plugins scan`; veja "Usar plugins de efeito de terceiros (LV2 e LADSPA)". |
| Não acho como fazer algo | `dmaker ajuda "sua pergunta"`, ou peça à IA que use `search_manual`. |

---

## Anexos

### Estrutura de pastas

```
DMaker/
  src/dmaker/
    domain/       spec (modelo Pydantic), presets, brand, timeline, templates, multicam, tracks, looks, transitions
    media/        ffmpeg (comando + runner injetável), probe, fonts, audiosync, matting, separation, browser, html_render, html_site
    text/         ass, overlays, captions, transcribe (Whisper), translate (Ollama)
    visuals/      cards, motion, reframe_image, geometry, pip
    filtergraph/  grafos ffmpeg como funções puras
    voice/        síntese, vozes, pronúncia, correção de fala, dublagem (partes puras)
    pipeline/     etapas do render e serviços (projects, jobs, qa, lint, batch, dubbing, speech_fix...)
    manual/       o manual: partes geradas, docs/ia, busca e exportação
    ui/           servidor FastAPI, interface clássica (static/) e a nova (dist/)
    agent/        o operador local (Ollama)
    cli.py        adaptador Typer         mcp_server.py   adaptador MCP
  frontend/       a interface nova (Vue 3 + Vite + TypeScript)
  tests/          unitários, integração (ffmpeg real) e MCP (stdio)
  assets/         fonts/, brands/<nome>/, sfx/, html/ (three.js e lottie-web) e voices/ (as suas vozes)
  templates/      modelos de projeto parametrizados
  docs/           este manual, img/ (capturas) e ia/ (a versão para IA local)
  projects/       seus projetos; output/ renders, narrações, dublagens; cache/ intermediários e modelos
  scripts/setup.ps1  instalador
```

### Formato de `layouts.json`

Guardado na raiz do projeto (fora do controle de versão), um objeto com um layout nomeado por chave:

```json
{
  "Meu layout": {
    "version": 1,
    "areas": { "top-center": "player", "top-left": "filters", "bottom": "timeline", "top-right": "media" },
    "sizes": { "row-top": 0.42, "col-left": 240, "col-right": 240, "col-sidebar": 300 },
    "hidden": ["progress"]
  }
}
```

- `areas`: posição (`top-left`, `top-center`, `top-right`, `bottom`) para o painel que a ocupa (`player`, `filters`, `media`, `timeline`).
- `sizes`: `row-top` (fração da altura do player, 0,1 a 0,85), `col-left` e `col-right` (largura em pixels, 160 a 560) e `col-sidebar` (200 a 520).
- `hidden`: painéis ocultos (`player`, `filters`, `media`, `timeline`, `progress`).

Um layout fora do esperado é normalizado em silêncio (entradas inválidas descartadas, tamanhos cortados para o limite mais próximo) em vez de dar erro.

### Variáveis de ambiente

| Variável | Efeito | Padrão |
| --- | --- | --- |
| `DMAKER_HOME` | Raiz do projeto (onde ficam `bin/`, `assets/`, `cache/`, `projects/`, `output/`). Use se rodar o DMaker fora da pasta do repositório. | A pasta do `pyproject.toml`, senão a pasta atual |
| `DMAKER_DATA_DIR` | Onde nascem os dados gerados (cache, saída, projetos, vozes, léxico, layouts). | A própria raiz |
| `DMAKER_FFMPEG_DIR` | Onde procurar `ffmpeg.exe` e `ffprobe.exe` antes de `bin/ffmpeg` e do PATH. | (nenhum) |
| `DMAKER_UI_URL` | Onde a interface está ou deve subir, usado pela CLI e pelo MCP para mandar renders para lá. | `http://127.0.0.1:8765` |
| `DMAKER_OLLAMA_URL` | Endereço do Ollama usado por `dmaker agent` e `dmaker ajuda`. | `http://127.0.0.1:11434` |
| `DMAKER_AGENT_ENGINE` | Motor do agente local: `ollama` ou `openai` (llama.cpp server, LM Studio). | `ollama` |
| `DMAKER_AGENT_MODEL` | Modelo do agente local (nada fixo no código além do padrão). | `gpt-oss:20b` |
| `DMAKER_AGENT_URL` | Endereço do servidor do modelo do agente. | `http://127.0.0.1:11434` (Ollama) ou `http://127.0.0.1:8080` (openai) |
| `DMAKER_AGENT_NUM_CTX` | Contexto (tokens) pedido ao Ollama pelo agente. | `16384` |
| `DMAKER_AGENT_TIMEOUT` | Espera máxima, em segundos, por uma resposta do modelo. | `1800` |
| `DMAKER_AGENT_THINK` | Esforço de raciocínio pedido ao modelo (`low`, `medium`, `high`; `true` ou `false` para os modelos que só ligam e desligam); sem valor, vale o padrão do modelo. | (padrão do modelo) |
| `DMAKER_AGENT_TEMPERATURE` | Temperatura da resposta do agente; sem valor, vale a do modelo. | (padrão do modelo) |
| `DMAKER_AGENT_SEED` | Semente da resposta do agente; com a mesma semente a resposta se repete. Sem valor, é sorteada a cada resposta. | (sorteada) |
| `DMAKER_AGENT_FREE_HTML` | `1` libera o HTML livre nas composições do agente (só com um modelo que a avaliação aprovou). | desligado |
| `DMAKER_AGENT_EVAL` | `1` liga o teste lento da bateria de avaliação contra o modelo real. | desligado |
| `DMAKER_TRANSLATE_MODEL` | Modelo do Ollama que traduz a dublagem. | `gpt-oss:20b` |
| `DMAKER_DEFAULT_VOICE` | Voz usada quando a narração não escolhe uma (por exemplo `dora`, rápida, para rascunho). | (voz automática do OmniVoice) |
| `DMAKER_WATERMARK` | `0` desliga a marca d'água e a etiqueta de procedência da voz gerada. | ligada |
| `DMAKER_DIARIZATION` | `off` desliga a separação de falantes na dublagem (o padrão volta a `per_segment`). | ligada |

### Onde ficam os logs

Não há um arquivo de log único. Cada render guarda o seu rastro em `cache/jobs/<job>/` (grafo de filtros em `graph.pretty.txt`, texto e legendas em `overlay.ass`, comandos do ffmpeg em `cmd.txt`). O progresso e as mensagens de etapa de um job ficam acessíveis pela interface (painel de andamento) ou pelo MCP (`job_status` e `list_jobs`). Erros de render aparecem no terminal (CLI) ou na resposta da ferramenta (MCP), com as últimas linhas do `stderr` do ffmpeg.

### Como funciona por dentro

1. Cada trecho vira um **mezanino**: um intermediário já no tamanho e na taxa de quadros de saída, guardado em `cache/mez` com chave por conteúdo. Vídeo: corte, velocidade, enquadramento e cor no FFmpeg. Imagens e cartões: reenquadramento no Pillow e movimento de câmera calculado em ponto flutuante, quadro a quadro, com easing (o `zoompan` do FFmpeg recorta em pixels inteiros e faz a imagem tremer).
2. A **montagem** junta os mezaninos (`concat`, `xfade`, `acrossfade`), aplica as sobreposições de imagem, queima um ASS com todo o texto (títulos, legendas, barra de progresso), mistura a música com `sidechaincompress` e normaliza com `loudnorm`, medindo antes numa passada separada.
3. A **codificação** segue o preset da plataforma (libx264, CRF 18, `maxrate` por formato, AAC 48 kHz, `+faststart`), e a miniatura é extraída no fim.

As dependências externas (ffmpeg, Whisper, a sondagem de mídia, o Ollama, o navegador) entram por protocolo e injeção, então o pipeline inteiro roda em testes sem elas.

### Limites conhecidos

- O Whisper roda na CPU por padrão (`captions.device: "cpu"`); com placa NVIDIA e CUDA instalado, use `"cuda"`.
- Os limites de duração por plataforma são avisos, porque as redes mudam esses números.
- Um render final em 1080x1920 leva de 1 a 2 minutos por 20 s de vídeo com x264 `slow`; use `--preview` para iterar.
- Fontes de baixa resolução (prints de 1000 px) perdem nitidez em 1080p; o `dmaker validate` avisa.
- Encoders de hardware (QSV, NVENC, AMF) são detectados pelo `dmaker doctor` e usados com `"encoder": "auto"`. O padrão x264 é o de melhor qualidade (medido: o QSV de uma UHD 620 perde cerca de 7 dB de PSNR); `"quality": "max"` usa x264 `slow`. Placas GeForce MX (130, 150, 250) não têm NVENC.
- A animação em HTML é desenhada na CPU (o WebGL roda por software): perto de 70 ms por quadro em 1080x1920, e o borrão de movimento multiplica isso pelo número de subquadros. A página não acessa a internet.
- Voz e dublagem em CPU são lentas (dezenas de segundos por segundo de áudio); o rascunho (`--draft`) usa metade do tempo.

### Mantendo este manual em dia

O `docs/MANUAL.md` é a única fonte escrita à mão. A referência gerada, o índice de tarefas e a pasta `docs/ia` saem dele e do código com um comando:

```powershell
dmaker manual build
dmaker manual build --check
dmaker manual export
```

`build` reescreve os blocos marcados e os arquivos de `docs/ia`; `build --check` só confere (sai com erro se algo mudaria); `export` gera o PDF e o HTML de página única em `output/manual` (`--pdf` ou `--html` para um só; `--out` muda a pasta). Quem muda algo que o usuário vê (uma tela, um comando, um campo da spec) atualiza a tarefa correspondente neste manual e roda `dmaker manual build` antes de entregar; um teste reprova o projeto se o manual está desatualizado em relação ao código.
