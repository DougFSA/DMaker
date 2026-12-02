/* Tipos da API do gerador de imagem (image_routes.py). */

/** O pedido de geração: a tela manda a descrição e o molde do retrato; sem `seed`, cada clique dá imagens novas. */
export interface ImageRequest {
  description: string
  format?: string
  portrait?: boolean
  variations?: number
  seed?: number | null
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
