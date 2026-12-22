/* Tipos da API do gerador de imagem (image_routes.py). */

/** O pedido de geração: a tela manda a descrição e o molde do retrato; sem `seed`, cada clique dá imagens novas. */
export interface ImageRequest {
  description: string
  format?: string
  portrait?: boolean
  variations?: number
  seed?: number | null
  /** O texto em inglês que vai ao modelo (o do campo da tela, já editado); sem ele, gerar traduz a descrição. */
  english?: string | null
  /** Falso manda a descrição como veio, sem traduzir. */
  translate?: boolean
}

/** A descrição em inglês (`english` é nulo quando ela já está em inglês ou quando não deu para traduzir). */
export interface ImageTranslation {
  english: string | null
  translated: boolean
  model: string | null
  /** O aviso em português de que não deu para traduzir (a imagem sai com o texto como veio). */
  warning: string | null
  from_cache: boolean
  seconds: number
}

/** A resposta de iniciar a geração: o job e o texto em inglês que foi ao modelo (ou o aviso, se não traduziu). */
export interface ImageGenerationStart {
  job_id: string
  estimate_seconds: number
  english: string | null
  translation_warning: string | null
}

/** Quanto a geração deve levar neste computador, antes de começar, e se falta o extra ou o modelo. */
export interface ImageEstimate {
  seconds: number
  load_seconds: number
  seconds_per_image: number
  images: number
  cached: number
  device: 'gpu' | 'cpu'
  device_label: string
  description: string
  /** A mensagem em português do que falta (pacotes ou modelo), ou nulo se está tudo pronto. */
  unavailable: string | null
}

export interface GeneratedImage {
  key: string
  seed: number
  from_cache: boolean
  thumb_url: string
  url: string
}

export interface ImageJobResult {
  model: string
  ai_generated: boolean
  images: GeneratedImage[]
}
