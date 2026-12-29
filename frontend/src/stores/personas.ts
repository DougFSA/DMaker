import { defineStore } from 'pinia'
import { computed, reactive, ref } from 'vue'
import {
  api,
  errorMessage,
  type GeneratedImage,
  type ImageEstimate,
  type ImageJobResult,
  type ImageRequest,
  type Persona,
  type PersonaChanges,
  type PersonaDraft,
  type PersonaEngineInfo,
  type PersonaEstimate,
  type PersonaPreviewResult,
  type PersonaUse,
} from '@/api'
import { useConfirmStore } from './confirm'
import { createJobRun, type JobRun } from './jobRun'
import { useToastsStore } from './toasts'

/**
 * As personas: o cadastro (as prontas, só leitura, e as do usuário), o que cada tipo aceita e a prévia da persona
 * falando, que é um job por persona e sobrevive a trocar de tela.
 */
export const usePersonasStore = defineStore('personas', () => {
  const toasts = useToastsStore()
  const confirmations = useConfirmStore()

  const personas = ref<Persona[]>([])
  const engines = ref<PersonaEngineInfo[]>([])
  const loading = ref(false)
  const failure = ref('')
  const saving = ref(false)
  const previews = reactive<Record<string, JobRun<PersonaPreviewResult>>>({})
  const previewResults = ref<Record<string, PersonaPreviewResult>>({})
  const estimates = ref<Record<string, PersonaEstimate>>({})
  // A foto gerada pela descrição (DMK-80): um job só por vez, as miniaturas dele e a estimativa antes de começar.
  const imageRun = createJobRun<ImageJobResult>()
  const imageEstimate = ref<ImageEstimate | null>(null)
  const generatedImages = ref<GeneratedImage[]>([])
  // O texto em inglês que vai ao modelo (DMK-81): editável na tela, preenchido por "Traduzir" ou ao gerar. Vazio, e a
  // descrição em português, quer dizer "ainda não traduzi". O aviso é o de que não deu para traduzir.
  const imageEnglish = ref('')
  const imageTranslating = ref(false)
  const imageTranslationNote = ref('')
  const imageTranslationWarning = ref('')
  // Verdadeiro quando a tradução já foi tentada e não deixou texto (já era inglês, ou não deu): gerar não tenta de novo.
  const imageTranslationSettled = ref(false)

  const builtin = computed(() => personas.value.filter((persona) => persona.builtin))
  const mine = computed(() => personas.value.filter((persona) => !persona.builtin))

  function engineOf(kind: string): PersonaEngineInfo | undefined {
    return engines.value.find((engine) => engine.kind === kind)
  }

  async function load(): Promise<void> {
    loading.value = true
    failure.value = ''
    try {
      const catalog = await api.personas.list()
      personas.value = catalog.personas
      engines.value = catalog.engines
    } catch (error) {
      failure.value = errorMessage(error)
    } finally {
      loading.value = false
    }
  }

  /** Cria a persona; devolve-a, ou `null` com o motivo num aviso (aparência inválida, nome repetido...). */
  async function create(draft: PersonaDraft): Promise<Persona | null> {
    saving.value = true
    try {
      const created = await api.personas.create(draft)
      toasts.push({ tone: 'success', title: 'Persona criada', description: created.name })
      await load()
      return created
    } catch (error) {
      toasts.push({ tone: 'error', title: 'Não consegui criar a persona', description: errorMessage(error) })
      return null
    } finally {
      saving.value = false
    }
  }

  /** Cria a persona realista com a foto enviada; a mensagem do servidor (foto pequena, formato) vai no aviso. */
  async function createRealistic(name: string, voice: string | null, photo: File): Promise<Persona | null> {
    saving.value = true
    try {
      const created = await api.personas.createRealistic(name, voice, photo)
      toasts.push({ tone: 'success', title: 'Persona criada', description: created.name })
      await load()
      return created
    } catch (error) {
      toasts.push({ tone: 'error', title: 'Não consegui criar a persona', description: errorMessage(error) })
      return null
    } finally {
      saving.value = false
    }
  }

  /** Pede o tempo da geração (e o que falta instalar) antes de começar; falhar aqui só some a frase. */
  async function loadImageEstimate(request: ImageRequest): Promise<void> {
    try {
      imageEstimate.value = await api.images.estimate(request)
    } catch {
      imageEstimate.value = null
    }
  }

  /** A tradução é do texto que estava na tela: mudar a descrição a deixa velha, então o campo e os avisos zeram. */
  function clearImageTranslation(): void {
    imageEnglish.value = ''
    imageTranslationNote.value = ''
    imageTranslationWarning.value = ''
    imageTranslationSettled.value = false
  }

  /**
   * Traduz a descrição para o inglês e põe o resultado no campo editável. Só roda no clique (cada chamada sem tradução
   * guardada carrega 3,4 GB no Ollama), nunca a cada tecla. Quando não dá para traduzir, o aviso do servidor fica na tela
   * e o campo vazio faz a descrição ir como veio.
   */
  async function translateDescription(description: string): Promise<void> {
    imageTranslating.value = true
    imageTranslationNote.value = ''
    imageTranslationWarning.value = ''
    imageTranslationSettled.value = false
    try {
      const answer = await api.images.translate(description)
      imageEnglish.value = answer.english ?? ''
      imageTranslationWarning.value = answer.warning ?? ''
      imageTranslationSettled.value = !answer.english
      if (answer.english) {
        imageTranslationNote.value = answer.from_cache
          ? 'Tradução guardada de antes: o Ollama não foi chamado.'
          : `Traduzido por ${answer.model} em ${answer.seconds.toLocaleString('pt-BR')} s.`
      } else if (!answer.warning) {
        imageTranslationNote.value = 'A descrição já está em inglês: vai ao modelo como está.'
      }
    } catch (error) {
      imageEnglish.value = ''
      imageTranslationWarning.value = errorMessage(error)
      imageTranslationSettled.value = true
    } finally {
      imageTranslating.value = false
    }
  }

  /**
   * Gera as imagens da descrição e guarda as miniaturas quando o job acaba; o erro fica em `imageRun.error`. Com o campo
   * em inglês vazio, traduz primeiro e mostra no campo o texto usado; o que está no campo (inclusive editado à mão) é o
   * que vai ao modelo, sem o servidor traduzir de novo.
   */
  async function generateImages(request: ImageRequest): Promise<void> {
    generatedImages.value = []
    if (!imageEnglish.value.trim() && !imageTranslationSettled.value) {
      await translateDescription(request.description)
    }
    const english = imageEnglish.value.trim()
    const result = await imageRun.run(() =>
      api.images.generate({ ...request, english: english || null, translate: false }),
    )
    if (result) generatedImages.value = result.images
  }

  /** Cria a persona realista com a imagem escolhida entre as geradas; a mensagem do servidor vai no aviso. */
  async function createRealisticFromImage(name: string, voice: string | null, image: string): Promise<Persona | null> {
    saving.value = true
    try {
      const created = await api.images.createRealisticFromImage(name, voice, image)
      toasts.push({ tone: 'success', title: 'Persona criada', description: created.name })
      generatedImages.value = []
      await load()
      return created
    } catch (error) {
      toasts.push({ tone: 'error', title: 'Não consegui criar a persona', description: errorMessage(error) })
      return null
    } finally {
      saving.value = false
    }
  }

  /** Pede o tempo da prévia antes de começar; falhar aqui não atrapalha a prévia, só some a frase. */
  async function loadEstimate(persona: Persona, phrase: string): Promise<void> {
    try {
      estimates.value = { ...estimates.value, [persona.id]: await api.personas.previewEstimate(persona.id, phrase) }
    } catch {
      const rest = { ...estimates.value }
      delete rest[persona.id]
      estimates.value = rest
    }
  }

  async function update(id: string, changes: PersonaChanges): Promise<Persona | null> {
    saving.value = true
    try {
      const updated = await api.personas.update(id, changes)
      toasts.push({ tone: 'success', title: 'Persona salva', description: updated.name })
      await load()
      return updated
    } catch (error) {
      toasts.push({ tone: 'error', title: 'Não consegui salvar a persona', description: errorMessage(error) })
      return null
    } finally {
      saving.value = false
    }
  }

  /** Pergunta antes de apagar (não tem volta); devolve se apagou. */
  async function remove(persona: Persona): Promise<boolean> {
    const accepted = await confirmations.ask({
      title: `Apagar ${persona.name}?`,
      description: 'A persona some do cadastro. Projetos que a usam deixam de renderizar até você trocá-la.',
      confirmLabel: 'Apagar',
      tone: 'danger',
    })
    if (!accepted) return false
    try {
      await api.personas.remove(persona.id)
      delete previews[persona.id]
      toasts.push({ tone: 'success', title: 'Persona apagada', description: persona.name })
      await load()
      return true
    } catch (error) {
      toasts.push({ tone: 'error', title: 'Não consegui apagar a persona', description: errorMessage(error) })
      return false
    }
  }

  /** Põe a persona num projeto e avisa onde ela entrou; devolve se deu certo. */
  async function use(persona: Persona, request: PersonaUse): Promise<boolean> {
    try {
      await api.personas.use(persona.id, request)
      const where = request.placement === 'overlay' ? 'no canto' : 'em tela cheia'
      toasts.push({ tone: 'success', title: 'Persona no projeto', description: `${persona.name} fala ${where} em ${request.project}.` })
      return true
    } catch (error) {
      toasts.push({ tone: 'error', title: 'Não consegui pôr a persona no projeto', description: errorMessage(error) })
      return false
    }
  }

  /** Renderiza a prévia da persona falando a frase e guarda o vídeo quando o job acaba. */
  async function preview(persona: Persona, phrase: string): Promise<void> {
    const run = (previews[persona.id] ??= createJobRun<PersonaPreviewResult>())
    const result = await run.run(() => api.personas.preview(persona.id, phrase))
    if (result) previewResults.value = { ...previewResults.value, [persona.id]: result }
  }

  return {
    personas,
    engines,
    loading,
    failure,
    saving,
    previews,
    previewResults,
    estimates,
    imageRun,
    imageEstimate,
    generatedImages,
    imageEnglish,
    imageTranslating,
    imageTranslationNote,
    imageTranslationWarning,
    builtin,
    mine,
    engineOf,
    load,
    create,
    createRealistic,
    loadEstimate,
    loadImageEstimate,
    clearImageTranslation,
    translateDescription,
    generateImages,
    createRealisticFromImage,
    update,
    remove,
    use,
    preview,
  }
})
