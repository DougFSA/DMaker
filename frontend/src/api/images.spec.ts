import { afterEach, describe, expect, it, vi } from 'vitest'
import { stubFetch } from '@/test/fetch'
import { imagesApi } from './images'

afterEach(() => vi.unstubAllGlobals())

describe('cliente do gerador de imagem', () => {
  it('pede a estimativa antes de gerar, com o molde do retrato', async () => {
    const fetch = stubFetch({})
    const request = { description: 'loira jovem', portrait: true, format: '9:16', variations: 2 }
    await imagesApi.estimate(request)
    expect(fetch.last()).toMatchObject({ url: '/api/images/estimate', method: 'POST', body: request })
  })

  it('traduz a descrição só pelo texto, no clique', async () => {
    const fetch = stubFetch({ english: 'blonde young woman', translated: true })
    await imagesApi.translate('loira jovem')
    expect(fetch.last()).toMatchObject({ url: '/api/images/translate', method: 'POST', body: { description: 'loira jovem' } })
  })

  it('gerar leva o texto em inglês e o desligar da tradução quando a tela manda', async () => {
    const fetch = stubFetch({ job_id: 'j1', estimate_seconds: 700, english: 'blonde', translation_warning: null })
    const request = { description: 'loira jovem', english: 'blonde young woman', translate: false }
    await imagesApi.generate(request)
    expect(fetch.last()).toMatchObject({ body: request })
  })

  it('gerar é um job com o mesmo pedido', async () => {
    const fetch = stubFetch({ job_id: 'j1', estimate_seconds: 700 })
    const request = { description: 'loira jovem', portrait: true, variations: 1 }
    await imagesApi.generate(request)
    expect(fetch.last()).toMatchObject({ url: '/api/images/generate', method: 'POST', body: request })
  })

  it('cria a persona realista com a chave da imagem escolhida', async () => {
    const fetch = stubFetch({})
    await imagesApi.createRealisticFromImage('Clara', null, 'abc123')
    expect(fetch.last()).toMatchObject({
      url: '/api/personas/realistic/from-image',
      method: 'POST',
      body: { name: 'Clara', voice: null, image: 'abc123' },
    })
  })
})
