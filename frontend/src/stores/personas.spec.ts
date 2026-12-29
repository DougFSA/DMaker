import { flushPromises } from '@vue/test-utils'
import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { FakeEventSource } from '@/test/fetch'
import { reply, routedFetch, type RoutedFetch } from '@/test/routedFetch'
import { usePersonasStore } from './personas'

const TRANSLATION = {
  english: 'blonde young woman, light eyes, ponytail',
  translated: true,
  model: 'gemma3:4b',
  warning: null,
  from_cache: false,
  seconds: 12.3,
}
const REQUEST = { description: 'loira jovem, olhos claros, rabo de cavalo', portrait: true, format: '9:16', variations: 1 }

let http: RoutedFetch

/** Gera e termina o job de mentira (o resultado do servidor chega pelo SSE), devolvendo quando a store acaba. */
async function generate(store: ReturnType<typeof usePersonasStore>): Promise<void> {
  const done = store.generateImages(REQUEST)
  await flushPromises()
  FakeEventSource.latest().emit({ kind: 'end', t: 9, status: 'done', error: null, result: { model: 'm', ai_generated: true, images: [] } })
  await done
}

beforeEach(() => {
  setActivePinia(createPinia())
  FakeEventSource.reset()
  vi.stubGlobal('EventSource', FakeEventSource)
  http = routedFetch({
    'POST /api/images/translate': TRANSLATION,
    'POST /api/images/generate': { job_id: 'img1', estimate_seconds: 700, english: TRANSLATION.english, translation_warning: null },
  })
})
afterEach(() => vi.unstubAllGlobals())

describe('traduzir a descrição da imagem', () => {
  it('põe o inglês no campo e guarda quem traduziu', async () => {
    const store = usePersonasStore()
    await store.translateDescription(REQUEST.description)
    expect(store.imageEnglish).toBe(TRANSLATION.english)
    expect(store.imageTranslationNote).toContain('gemma3:4b')
    expect(store.imageTranslationWarning).toBe('')
    expect(store.imageTranslating).toBe(false)
  })

  it('o aviso do servidor fica à vista e o campo fica vazio', async () => {
    http.set('POST /api/images/translate', { ...TRANSLATION, english: null, translated: false, warning: 'Não deu para traduzir a descrição (sem Ollama).' })
    const store = usePersonasStore()
    store.imageEnglish = 'sobra de antes'
    await store.translateDescription(REQUEST.description)
    expect(store.imageEnglish).toBe('')
    expect(store.imageTranslationWarning).toContain('Não deu para traduzir')
  })

  it('um erro de rede vira aviso, não exceção', async () => {
    http.set('POST /api/images/translate', reply(500, { detail: 'o servidor caiu' }))
    const store = usePersonasStore()
    await store.translateDescription(REQUEST.description)
    expect(store.imageTranslationWarning).toContain('o servidor caiu')
    expect(store.imageTranslating).toBe(false)
  })
})

describe('gerar a foto com o texto em inglês', () => {
  it('campo vazio: traduz uma vez, gera com o texto e não deixa o servidor traduzir de novo', async () => {
    const store = usePersonasStore()
    await generate(store)
    await flushPromises()
    expect(http.to('POST /api/images/translate')).toHaveLength(1)
    expect(http.to('POST /api/images/generate')[0]!.body).toMatchObject({ english: TRANSLATION.english, translate: false })
    expect(store.imageEnglish).toBe(TRANSLATION.english)
  })

  it('campo preenchido: gera com o que está no campo e não chama a tradução', async () => {
    const store = usePersonasStore()
    store.imageEnglish = '  blonde young woman, light blue eyes '
    await generate(store)
    expect(http.to('POST /api/images/translate')).toHaveLength(0)
    expect(http.to('POST /api/images/generate')[0]!.body).toMatchObject({ english: 'blonde young woman, light blue eyes' })
  })

  it('a tradução que não deu certo não é tentada de novo a cada geração', async () => {
    http.set('POST /api/images/translate', { ...TRANSLATION, english: null, translated: false, warning: 'Não deu para traduzir.' })
    const store = usePersonasStore()
    await generate(store)
    await generate(store)
    expect(http.to('POST /api/images/translate')).toHaveLength(1)
    expect(http.to('POST /api/images/generate')[1]!.body).toMatchObject({ english: null, translate: false })
  })

  it('mudar a descrição zera o campo, o aviso e a decisão de não tentar de novo', async () => {
    http.set('POST /api/images/translate', { ...TRANSLATION, english: null, translated: false, warning: 'Não deu para traduzir.' })
    const store = usePersonasStore()
    await store.translateDescription(REQUEST.description)
    store.imageEnglish = 'resto'
    store.clearImageTranslation()
    expect(store.imageEnglish).toBe('')
    expect(store.imageTranslationWarning).toBe('')
    http.set('POST /api/images/translate', TRANSLATION)
    await generate(store)
    expect(http.to('POST /api/images/translate')).toHaveLength(2)
  })
})
