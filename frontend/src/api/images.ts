/* Cliente do gerador de imagem: a estimativa, a geração (um job que a tela acompanha pelo SSE) e a persona realista
   criada com uma das imagens geradas (image_routes.py, persona_routes.py). */
import { http } from './http'
import type { JobStartResponse } from './types'
import type { ImageEstimate, ImageRequest } from './types/images'
import type { Persona } from './types/personas'

export const imagesApi = {
  /** Quanto leva e se falta algo, antes de gerar. */
  estimate: (request: ImageRequest) => http.post<ImageEstimate>('/api/images/estimate', request),
  /** Gera as imagens (job); o resultado traz as miniaturas para escolher. */
  generate: (request: ImageRequest) => http.post<JobStartResponse & { estimate_seconds: number }>('/api/images/generate', request),
  /** Cria a persona realista com uma das imagens geradas como foto (a chave vem do resultado do job). */
  createRealisticFromImage: (name: string, voice: string | null, image: string) =>
    http.post<Persona>('/api/personas/realistic/from-image', { name, voice, image }),
}
