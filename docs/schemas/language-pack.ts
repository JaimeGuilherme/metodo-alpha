/**
 * ESPELHO de packages/schema/src (version, primitives, manifest, lesson, exam, paths, cognitive-load) — schema v3:
 * Série → Tópico → Lição, Desafio do Tópico, Exame de Progressão, Simulados, Anki e regra de carga cognitiva.
 * Fonte da verdade: o código no repositório. Tipos TypeScript = z.infer<typeof Schema>.
 * Gerado em 28/11/2026 (fim do Chat 1: motor concluído).
 * Atualizado em 29/11/2026 (Chat 2, patch do motor): Tópicos de orientação (TopicKind, ORIENTATION_LIMITS,
 * checkOrientationLesson; `challenge` exigido só em Tópicos de estudo) e figuras SVG nos Simulados
 * (Figure, figure/optionFigures em multiple_choice e listening, exerciseHasFigure; figura só em Exam kind "mock").
 * + Grupos de pontuação nas provas (ExamScoreGroup / Exam.scoreGroups: mínimo oficial do JLPT para seções cronometradas separadamente).
 * Mudanças só aditivas: SCHEMA_VERSION continua 3 e todo o conteúdo existente continua válido.
 */

// ═════════════════════════════════════════ version.ts
/** Versão do formato dos pacotes. Módulo sem dependências: pode ir para o bundle do app. */
export const SCHEMA_VERSION = 3 as const;

// ═════════════════════════════════════════ primitives.ts
import { z } from 'zod';
import { SCHEMA_VERSION } from './version';

export { SCHEMA_VERSION };
export const SchemaVersion = z.literal(SCHEMA_VERSION);

/** Slug estável e único no pacote. NUNCA renomeie: o progresso do aluno é indexado por ele. */
export const Id = z
  .string()
  .min(1)
  .regex(/^[a-z0-9][a-z0-9-_]*$/, 'use apenas a-z, 0-9, "-" e "_" (ex.: "basico-t1-l1")');

/** Tag BCP-47: "en-US", "ja-JP", "pt-BR". */
export const LangTag = z.string().regex(/^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$/, 'tag BCP-47 inválida');

/** Caminho relativo à raiz do pacote, sem "..": "lessons/basico/t1/l1.json". */
export const AssetPath = z
  .string()
  .min(1)
  .refine((p) => !p.startsWith('/') && !p.split('/').includes('..'), 'caminho deve ser relativo ao pacote');

/** Markdown restrito (negrito, itálico, listas, código). */
export const Markdown = z.string();

/** Nome de ícone do Lucide em kebab-case: "flame", "book-open". */
export const LucideIcon = z.string().regex(/^[a-z0-9-]+$/);

/**
 * Texto no idioma-alvo com ruby inline opcional: "{私|わたし}は{寿司|すし}を{食|た}べます".
 * Lacunas de exercício usam [[id]].
 */
export const TargetText = z.string().min(1);

export const HexColor = z.string().regex(/^#[0-9a-fA-F]{6}$/, 'cor no formato #RRGGBB');

export const AudioRef = z.strictObject({
  src: AssetPath.optional(),
  ttsText: z.string().optional(),
  durationMs: z.number().int().positive().optional(),
});

export const Register = z.enum(['casual', 'neutral', 'polite', 'formal']);
export const Skill = z.enum(['grammar', 'vocabulary', 'reading', 'listening', 'writing', 'phonetic']);
export const Access = z.enum(['free', 'premium']);

export type ID = z.infer<typeof Id>;
export type LangTag = z.infer<typeof LangTag>;
export type AssetPath = z.infer<typeof AssetPath>;
export type TargetText = z.infer<typeof TargetText>;
export type AudioRef = z.infer<typeof AudioRef>;
export type Register = z.infer<typeof Register>;
export type Skill = z.infer<typeof Skill>;
export type Access = z.infer<typeof Access>;

// ═════════════════════════════════════════ manifest.ts
import { z } from 'zod';
import { Access, AssetPath, HexColor, Id, LangTag, LucideIcon, SchemaVersion, Skill } from './primitives';
import { checkRefs, checkUnique } from './refs';

/* ═══════════════════════════ Regras de desbloqueio ═══════════════════════════ */

/** Todas as condições informadas precisam ser verdadeiras (AND). */
export const UnlockRule = z.strictObject({
  completedLessons: z.array(Id).optional(),
  completedTopics: z.array(Id).optional(),
  completedSeries: z.array(Id).optional(),
  minExamScore: z.strictObject({ examId: Id, percent: z.number().min(0).max(100) }).optional(),
  minXp: z.number().int().nonnegative().optional(),
});

/* ═══════════════════════════ Escrita, fonética e traços ═══════════════════════════ */

export const PhoneticConfig = z.strictObject({
  kind: z.enum(['furigana', 'pinyin', 'ipa', 'custom']),
  label: z.string().min(1),
  /** Modo inicial (o aluno pode trocar): sempre, progressivo, ao tocar, nunca. */
  defaultMode: z.enum(['always', 'progressive', 'tap', 'never']),
  /** 'char': oculta quando todos os caracteres da base são conhecidos; 'base': quando a palavra inteira é conhecida. */
  knownUnit: z.enum(['char', 'base']),
  /**
   * Modo progressivo: a leitura de uma unidade continua visível por mais N lições
   * concluídas depois da lição que a introduziu. Padrão: 3.
   */
  graceLessons: z.number().int().nonnegative().optional(),
  transliterationLabel: z.string().optional(),
});

/** Ordem dos traços. Arquivos em `<basePath>/<codepoint hex 5 dígitos>.svg` (padrão KanjiVG: 食 → 098df.svg). */
export const StrokeOrderConfig = z.strictObject({
  provider: z.literal('kanjivg'),
  basePath: AssetPath,
  /** Crédito exibido junto ao visualizador (exigido pela licença CC BY-SA do KanjiVG). */
  attribution: z.string().min(1),
  attributionUrl: z.string().url().optional(),
});

/** Como comparar respostas digitadas. */
export const AnswerConfig = z.strictObject({
  caseSensitive: z.boolean().optional(),
  ignorePunctuation: z.boolean().optional(),
  /** Japonês: aceita katakana no lugar de hiragana e vice-versa. */
  kanaInsensitive: z.boolean().optional(),
});

export const ScriptConfig = z.strictObject({
  tokenization: z.enum(['whitespace', 'explicit']),
  direction: z.enum(['ltr', 'rtl']).optional(),
  fontFamilies: z.array(z.string()).optional(),
  phonetic: PhoneticConfig.optional(),
  strokeOrder: StrokeOrderConfig.optional(),
  answer: AnswerConfig.optional(),
});

/* ═══════════════════════════ Proficiência, avaliação e Anki ═══════════════════════════ */

/** Sistema oficial de proficiência e seus níveis, do mais fácil ao mais difícil. */
export const ProficiencyFramework = z.strictObject({
  name: z.string().min(1), // "JLPT" | "CEFR"
  levels: z.array(z.string().min(1)).min(1), // ["N5","N4","N3","N2","N1"]
});

export const VocabularyQuestionKind = z.enum(['meaning', 'reverse', 'reading', 'listening']);

/** Particularidades do idioma na hora de avaliar (Desafio do Tópico e Exame de Progressão). */
export const AssessmentConfig = z.strictObject({
  /**
   * Furigana durante testes:
   *  - 'learner': respeita o que o aluno já internalizou (modo progressivo)
   *  - 'always' | 'hidden'
   */
  furigana: z.enum(['learner', 'always', 'hidden']),
  /** Peso relativo de cada habilidade no sorteio de questões. */
  skillMix: z.partialRecord(Skill, z.number().nonnegative()).optional(),
  /** Questões geradas automaticamente a partir do vocabulário do tópico. 'reading' só faz sentido com anotação fonética. */
  vocabularyQuestions: z.array(VocabularyQuestionKind).optional(),
});

export const CardKind = z.enum(['sentence', 'word', 'character']);

export const AnkiDeck = z.strictObject({
  key: Id,
  /** Nome do subbaralho (sem "::"): "Frases", "Kanji_e_Kana". */
  name: z.string().min(1).refine((n) => !n.includes('::'), 'o nome do subbaralho não pode conter "::"'),
  description: z.string().optional(),
});

/**
 * Exportação para o Anki. Baralho final: `<rootDeck>::<deck.name>` (ex.: "Japones::Frases").
 * `routing` diz para qual subbaralho vai cada tipo de cartão.
 *
 * REGRA DOS 2 SUBBARALHOS (todos os idiomas): exatamente 2 subbaralhos —
 *  1. Frases/Sentenças (`routing.sentence`): gramática e compreensão de estrutura;
 *  2. Vocabulário (`routing.word`, e também `routing.character`): palavras e caracteres.
 * Diagramas de ordem dos traços só existem no subbaralho de Vocabulário.
 */
export const AnkiConfig = z
  .strictObject({
    rootDeck: z.string().min(1).refine((n) => !n.includes('::'), 'use só o nome raiz, sem "::"'),
    decks: z.array(AnkiDeck).min(1),
    routing: z.strictObject({ sentence: Id, word: Id, character: Id.optional() }),
    /** Cria um nível extra por Série: "Japones::Frases::Basico". Padrão: false (usa tags). */
    subdeckBySeries: z.boolean().optional(),
  })
  .superRefine((a, ctx) => {
    const keys = checkUnique(ctx, a.decks.map((d) => ({ id: d.key })), ['decks'], 'Subbaralho');
    if (a.decks.length !== 2) {
      ctx.addIssue({ code: 'custom', path: ['decks'], message: 'regra dos 2 subbaralhos: defina exatamente 2 (Frases e Vocabulário)' });
    }
    if (a.routing.sentence === a.routing.word) {
      ctx.addIssue({ code: 'custom', path: ['routing', 'word'], message: 'frases e vocabulário precisam ir para subbaralhos diferentes' });
    }
    if (a.routing.character && a.routing.character !== a.routing.word) {
      ctx.addIssue({ code: 'custom', path: ['routing', 'character'], message: 'caracteres vão para o mesmo subbaralho do vocabulário' });
    }
    for (const kind of ['sentence', 'word', 'character'] as const) {
      const target = a.routing[kind];
      if (target && !keys.has(target)) {
        ctx.addIssue({ code: 'custom', path: ['routing', kind], message: `Subbaralho inexistente: "${target}"` });
      }
    }
  });

/**
 * Regra de carga cognitiva (oficial do projeto): limite de itens NOVOS por lição e por dia,
 * para não "entubar" o aluno. O validador avisa quando uma lição passa do limite; o
 * Cronograma não agenda num mesmo dia lições que somem mais itens novos que o teto diário.
 * Itens novos = vocabulário + caracteres (kana/kanji) introduzidos.
 */
export const PedagogyConfig = z.strictObject({
  maxNewPerLesson: z.strictObject({
    vocabulary: z.number().int().positive(),
    characters: z.number().int().positive().optional(),
    grammarPoints: z.number().int().positive().optional(),
  }),
  /** Teto saudável de itens novos por dia (lições + Anki). */
  maxNewItemsPerDay: z.number().int().positive(),
});

/* ═══════════════════════════ Séries → Tópicos → Lições ═══════════════════════════ */

/** Lição: unidade focada de estudo (um arquivo JSON). Termina com a Prática da lição. */
export const LessonIndexEntry = z.strictObject({
  id: Id,
  title: z.string().min(1),
  file: AssetPath,
  estimatedMinutes: z.number().positive(),
  xp: z.number().int().nonnegative(),
  access: Access,
  hash: z.string().optional(),
  /**
   * Itens novos da lição (vocabulário + caracteres). Preenchido AUTOMATICAMENTE no build
   * a partir do arquivo da lição; não escreva à mão. O Cronograma usa para respeitar o teto diário.
   */
  newItems: z.number().int().nonnegative().optional(),
});

/**
 * Desafio do Tópico: prova curta que libera o próximo Tópico.
 * Sorteia `questionCount` questões dos bancos de TODAS as lições do Tópico
 * (+ questões geradas do vocabulário), a cada tentativa um sorteio novo.
 */
export const TopicChallenge = z.strictObject({
  questionCount: z.number().int().positive(),
  passPercent: z.number().min(0).max(100),
  timeLimitSec: z.number().int().positive().optional(),
  /** XP na primeira aprovação. Padrão do app: 50. */
  xp: z.number().int().nonnegative().optional(),
  /** Gera questões do vocabulário (tipos em assessment.vocabularyQuestions). Padrão: true. */
  autoVocabulary: z.boolean().optional(),
  /** Distribui as questões entre as habilidades (pesos em assessment.skillMix). Padrão: true. */
  balanceBySkill: z.boolean().optional(),
});

/**
 * Tipo do Tópico:
 *  - study (padrão): lições de conteúdo + Desafio do Tópico obrigatório;
 *  - orientation: guia curto ("Comece por aqui", "Reta final"). Sem Desafio, sem itens novos,
 *    sem cartões no Anki e sem questões no banco do Desafio/Exame (só fixação na Prática).
 *    Fica concluído quando as lições são concluídas e NÃO bloqueia o Tópico seguinte.
 */
export const TopicKind = z.enum(['study', 'orientation']);

/** Limites dos Tópicos de orientação (schema + content:validate). */
export const ORIENTATION_LIMITS = { lessons: 2, minutesPerLesson: 10, exercises: [2, 5] as const };

export const TopicIndex = z
  .strictObject({
    id: Id,
    /** Padrão: "study". */
    kind: TopicKind.optional(),
    order: z.number().int(),
    /** "Fundamentos e Escrita", "Apresentações e Dia a Dia"… */
    title: z.string().min(1),
    summary: z.string().optional(),
    /** Pode ficar vazio enquanto o Tópico está em produção ("Em breve"). */
    lessons: z.array(LessonIndexEntry),
    /** Obrigatório em Tópicos de estudo; proibido em Tópicos de orientação. */
    challenge: TopicChallenge.optional(),
    /** Padrão: Tópico de ESTUDO anterior concluído (Desafio aprovado). Orientação nunca bloqueia. */
    unlock: UnlockRule.optional(),
  })
  .superRefine((t, ctx) => {
    const issue = (path: (string | number)[], message: string) => ctx.addIssue({ code: 'custom', path, message });
    if ((t.kind ?? 'study') === 'study') {
      if (!t.challenge) issue(['challenge'], 'Tópico de estudo precisa de Desafio ("challenge")');
      return;
    }
    if (t.challenge) issue(['challenge'], 'Tópico de orientação não tem Desafio: remova "challenge"');
    if (t.lessons.length > ORIENTATION_LIMITS.lessons) issue(['lessons'], `Tópico de orientação: no máximo ${ORIENTATION_LIMITS.lessons} lições`);
    t.lessons.forEach((l, i) => {
      if (l.estimatedMinutes > ORIENTATION_LIMITS.minutesPerLesson) {
        issue(['lessons', i, 'estimatedMinutes'], `lição de orientação: no máximo ${ORIENTATION_LIMITS.minutesPerLesson} min`);
      }
      if (l.newItems) issue(['lessons', i, 'newItems'], 'lição de orientação não tem itens novos');
    });
  });

/** Exame de Progressão: conclui a Série e serve de nivelamento (pular a Série). */
export const ProgressionExamEntry = z.strictObject({
  id: Id,
  title: z.string().min(1),
  file: AssetPath,
  timeLimitSec: z.number().int().positive(),
  passPercent: z.number().min(0).max(100),
  /** XP na primeira aprovação. Padrão do app: 100. */
  xp: z.number().int().nonnegative().optional(),
  access: Access,
});

export const SeriesIndex = z.strictObject({
  id: Id,
  order: z.number().int(),
  /** Nome amigável: "Básico", "Pré-Intermediário", "Intermediário", "Avançado", "Domínio". */
  title: z.string().min(1),
  subtitle: z.string().optional(),
  description: z.string().optional(),
  /** Nível oficial atingido ao concluir a Série (deve existir em proficiency.levels). */
  proficiencyLevel: z.string().min(1),
  /** Texto do selo. Padrão: "Equivalente ao <framework> <nível>". */
  proficiencyLabel: z.string().optional(),
  /** Padrão: Série anterior concluída. */
  unlock: UnlockRule.optional(),
  /** Pode ficar vazio enquanto a Série está em produção ("Em breve"). */
  topics: z.array(TopicIndex),
  exam: ProgressionExamEntry.optional(),
});

/** Simulado Geral no formato da prova oficial (aba "Simulados"). */
export const MockExamEntry = z.strictObject({
  id: Id,
  title: z.string().min(1),
  file: AssetPath,
  proficiencyLevel: z.string().min(1),
  timeLimitSec: z.number().int().positive(),
  access: Access,
});

export const Track = z.strictObject({
  id: Id,
  title: z.string().min(1),
  icon: LucideIcon.optional(),
  lessonIds: z.array(Id),
});

export const AchievementMetric = z.enum([
  'xp_total',
  'streak_days',
  'lessons_completed',
  'topics_completed',
  'series_completed',
  'challenges_passed',
  'progression_exams_passed',
  'mock_exams_completed',
  'exercises_correct',
  'characters_learned',
  'study_minutes',
  'pomodoros_completed',
  'flashcards_exported',
]);

export const AchievementDef = z.strictObject({
  id: Id,
  title: z.string().min(1),
  description: z.string(),
  icon: LucideIcon,
  criteria: z.strictObject({
    metric: AchievementMetric,
    threshold: z.number().positive(),
    scope: Id.optional(),
  }),
});

/* ═══════════════════════════ Manifesto ═══════════════════════════ */

export const PackManifest = z
  .strictObject({
    $schema: z.string().optional(),
    schemaVersion: SchemaVersion,
    id: Id,
    version: z.string().regex(/^\d+\.\d+\.\d+$/, 'versão semver: "1.0.0"'),
    title: z.string().min(1),
    targetLanguage: LangTag,
    instructionLanguage: LangTag,
    proficiency: ProficiencyFramework,
    script: ScriptConfig,
    assessment: AssessmentConfig.optional(),
    anki: AnkiConfig.optional(),
    pedagogy: PedagogyConfig.optional(),
    series: z.array(SeriesIndex).min(1),
    mockExams: z.array(MockExamEntry).optional(),
    tracks: z.array(Track).optional(),
    achievements: z.array(AchievementDef).optional(),
    theme: z.strictObject({ accent: HexColor }).optional(),
    access: z.strictObject({ productId: z.string().optional() }).optional(),
  })
  .superRefine((m, ctx) => {
    const levels = new Set(m.proficiency.levels);
    const seriesIds = checkUnique(ctx, m.series, ['series'], 'Série');
    const topicIds = new Set<string>();
    const lessonIds = new Set<string>();
    const examIds = new Set<string>();
    const unique = (set: Set<string>, id: string, path: (string | number)[], label: string) => {
      if (set.has(id)) ctx.addIssue({ code: 'custom', path, message: `${label} com id duplicado: "${id}"` });
      set.add(id);
    };

    m.series.forEach((s, si) => {
      if (!levels.has(s.proficiencyLevel)) {
        ctx.addIssue({ code: 'custom', path: ['series', si, 'proficiencyLevel'], message: `"${s.proficiencyLevel}" não está em proficiency.levels` });
      }
      s.topics.forEach((t, ti) => {
        unique(topicIds, t.id, ['series', si, 'topics', ti, 'id'], 'Tópico');
        t.lessons.forEach((l, li) => unique(lessonIds, l.id, ['series', si, 'topics', ti, 'lessons', li, 'id'], 'Lição'));
      });
      if (s.exam) unique(examIds, s.exam.id, ['series', si, 'exam', 'id'], 'Prova');
    });
    m.mockExams?.forEach((e, i) => {
      unique(examIds, e.id, ['mockExams', i, 'id'], 'Prova');
      if (!levels.has(e.proficiencyLevel)) {
        ctx.addIssue({ code: 'custom', path: ['mockExams', i, 'proficiencyLevel'], message: `"${e.proficiencyLevel}" não está em proficiency.levels` });
      }
    });

    const checkRule = (rule: z.infer<typeof UnlockRule> | undefined, path: (string | number)[]) => {
      if (!rule) return;
      checkRefs(ctx, rule.completedLessons, lessonIds, [...path, 'completedLessons'], 'Lição');
      checkRefs(ctx, rule.completedTopics, topicIds, [...path, 'completedTopics'], 'Tópico');
      checkRefs(ctx, rule.completedSeries, seriesIds, [...path, 'completedSeries'], 'Série');
      if (rule.minExamScore) checkRefs(ctx, [rule.minExamScore.examId], examIds, [...path, 'minExamScore', 'examId'], 'Prova');
    };
    m.series.forEach((s, si) => {
      checkRule(s.unlock, ['series', si, 'unlock']);
      s.topics.forEach((t, ti) => checkRule(t.unlock, ['series', si, 'topics', ti, 'unlock']));
    });
    m.tracks?.forEach((track, i) => checkRefs(ctx, track.lessonIds, lessonIds, ['tracks', i, 'lessonIds'], 'Lição'));
    if (m.achievements) checkUnique(ctx, m.achievements, ['achievements'], 'Medalha');
    if (m.assessment?.vocabularyQuestions?.includes('reading') && !m.script.phonetic) {
      ctx.addIssue({ code: 'custom', path: ['assessment', 'vocabularyQuestions'], message: '"reading" exige script.phonetic' });
    }
    if (m.anki?.routing.character === undefined && m.script.strokeOrder) {
      ctx.addIssue({ code: 'custom', path: ['anki', 'routing', 'character'], message: 'idioma com traços precisa de um subbaralho para "character"' });
    }
  });

export type UnlockRule = z.infer<typeof UnlockRule>;
export type PhoneticConfig = z.infer<typeof PhoneticConfig>;
export type StrokeOrderConfig = z.infer<typeof StrokeOrderConfig>;
export type AnswerConfig = z.infer<typeof AnswerConfig>;
export type ScriptConfig = z.infer<typeof ScriptConfig>;
export type ProficiencyFramework = z.infer<typeof ProficiencyFramework>;
export type VocabularyQuestionKind = z.infer<typeof VocabularyQuestionKind>;
export type AssessmentConfig = z.infer<typeof AssessmentConfig>;
export type CardKind = z.infer<typeof CardKind>;
export type AnkiDeck = z.infer<typeof AnkiDeck>;
export type PedagogyConfig = z.infer<typeof PedagogyConfig>;
export type AnkiConfig = z.infer<typeof AnkiConfig>;
export type LessonIndexEntry = z.infer<typeof LessonIndexEntry>;
export type TopicChallenge = z.infer<typeof TopicChallenge>;
export type TopicKind = z.infer<typeof TopicKind>;
export type TopicIndex = z.infer<typeof TopicIndex>;
export type ProgressionExamEntry = z.infer<typeof ProgressionExamEntry>;
export type SeriesIndex = z.infer<typeof SeriesIndex>;
export type MockExamEntry = z.infer<typeof MockExamEntry>;
export type Track = z.infer<typeof Track>;
export type AchievementMetric = z.infer<typeof AchievementMetric>;
export type AchievementDef = z.infer<typeof AchievementDef>;
export type PackManifest = z.infer<typeof PackManifest>;

// ═════════════════════════════════════════ lesson.ts
import { z } from 'zod';
import { AssetPath, AudioRef, Id, Markdown, Register, SchemaVersion, Skill, TargetText } from './primitives';
import { CardKind, ORIENTATION_LIMITS } from './manifest';
import { checkRefs, checkUnique } from './refs';

/* ═══════════════════════════ Frases e diálogos ═══════════════════════════ */

const sentenceFields = {
  id: Id,
  target: TargetText,
  translation: z.string().min(1),
  transliteration: z.string().optional(),
  literal: z.string().optional(),
  /** Peças p/ ordenação. Obrigatório se o pacote usa tokenization = 'explicit' e a frase cai em ordenação. */
  tokens: z.array(TargetText).min(2).optional(),
  audio: AudioRef.optional(),
  register: Register.optional(),
  /** Trechos (texto puro, sem marcação ruby) a destacar. */
  highlight: z.array(z.string().min(1)).optional(),
  note: Markdown.optional(),
  tags: z.array(z.string()).optional(),
};

export const Sentence = z.strictObject(sentenceFields);

export const Speaker = z.strictObject({
  id: Id,
  name: z.string().min(1),
  /** Ajuda a escolher a voz da síntese quando não há mp3. */
  voice: z.enum(['female', 'male', 'neutral']).optional(),
});

/** Uma fala do diálogo é uma frase completa (com áudio próprio) + quem fala. */
export const SituationLine = z.strictObject({
  ...sentenceFields,
  speaker: Id,
  /** Posição da fala no mp3 contínuo da situação (sincroniza o destaque). */
  startMs: z.number().int().nonnegative().optional(),
  endMs: z.number().int().positive().optional(),
});

/**
 * Texto/Situação: diálogo longo com áudio contínuo (treino de escuta real)
 * + estudo frase a frase (áudio individual, tradução, notas e furigana).
 */
export const Situation = z.strictObject({
  id: Id,
  title: z.string().min(1),
  /** Contexto da cena, no idioma de instrução. */
  context: Markdown.optional(),
  estimatedMinutes: z.number().positive().optional(),
  /** mp3 da conversa inteira. Sem ele, o app encadeia o áudio de cada fala. */
  audio: AudioRef.optional(),
  speakers: z.array(Speaker).min(1),
  lines: z.array(SituationLine).min(1),
});

/* ═══════════════════════════ Vocabulário e caracteres ═══════════════════════════ */

export const VocabItem = z.strictObject({
  id: Id,
  term: TargetText,
  meaning: z.string().min(1),
  pos: z.string().optional(),
  transliteration: z.string().optional(),
  audio: AudioRef.optional(),
  exampleSentenceIds: z.array(Id).optional(),
  /** Nota de uso: phrasal verb, verbo irregular (go–went–gone), falsos cognatos, registro… Vai para o Anki. */
  note: Markdown.optional(),
  tags: z.array(z.string()).optional(),
});

/** Caractere novo (kana/kanji): ordem dos traços, leituras, significado e palavras de exemplo. */
export const CharacterItem = z.strictObject({
  id: Id,
  char: z.string().min(1).refine((c) => [...c].length === 1, 'use um único caractere'),
  script: z.enum(['hiragana', 'katakana', 'kanji', 'other']),
  meaning: z.string().optional(),
  /** Leituras por tipo: [{ type: "on", values: ["ショク"] }, { type: "kun", values: ["た.べる"] }]. */
  readings: z.array(z.strictObject({ type: z.string().min(1), values: z.array(z.string().min(1)).min(1) })).optional(),
  romaji: z.string().optional(),
  strokeCount: z.number().int().positive().optional(),
  /** Sobrescreve o arquivo padrão do provedor de traços. */
  strokes: AssetPath.optional(),
  /** Palavras com o caractere: isolado, compostos (2+ kanji) e mistas (kanji + kana). */
  examples: z
    .array(z.strictObject({ word: TargetText, meaning: z.string().min(1), vocabId: Id.optional() }))
    .optional(),
  mnemonic: Markdown.optional(),
});

/* ═══════════════════════════ Gramática ═══════════════════════════ */

export const PatternSlot = z.strictObject({
  text: TargetText,
  role: z.string().optional(),
  fixed: z.boolean(),
});

export const ExplanationBlock = z.discriminatedUnion('type', [
  z.strictObject({ type: z.literal('text'), md: Markdown }),
  z.strictObject({ type: z.literal('pattern'), label: z.string().optional(), slots: z.array(PatternSlot).min(1) }),
  z.strictObject({ type: z.literal('table'), headers: z.array(z.string()), rows: z.array(z.array(TargetText)) }),
  z.strictObject({ type: z.literal('callout'), tone: z.enum(['tip', 'warning', 'culture']), md: Markdown }),
  z.strictObject({ type: z.literal('example'), sentenceId: Id }),
]);

export const VariationDimension = z.strictObject({
  key: z.string().min(1),
  label: z.string().min(1),
  values: z.array(z.strictObject({ key: z.string().min(1), label: z.string().min(1) })).min(1),
});

/** Mesma estrutura variando por verbo/contexto. Com 2 dimensões vira uma grade. */
export const VariationGroup = z.strictObject({
  id: Id,
  title: z.string().min(1),
  pivot: z.strictObject({ label: z.string(), value: TargetText, meaning: z.string().optional() }).optional(),
  dimensions: z.array(VariationDimension).min(1),
  variants: z.array(z.strictObject({ coords: z.record(z.string(), z.string()), sentenceId: Id })).min(1),
});

export const GrammarPoint = z.strictObject({
  id: Id,
  title: z.string().min(1),
  estimatedMinutes: z.number().positive().optional(),
  blocks: z.array(ExplanationBlock).min(1),
  variations: z.array(VariationGroup).optional(),
  /** Exercícios de prática logo após a explicação (ids do banco da lição). */
  practice: z.array(Id).optional(),
});

/* ═══════════════════════════ Figuras (só Simulados) ═══════════════════════════ */

/**
 * Ilustração leve em SVG para questões que, na prova oficial, dependem de apoio visual
 * (mapa, relógio, gráfico, posição de objetos, cena da escuta). SÓ em Simulados (Exam kind "mock"):
 * lições, Desafios, Exames de Progressão e Teste de Proficiência continuam só com texto + áudio.
 * Tamanho, ausência de bitmap/fonte embutida e cores do tema são conferidos pelo content:validate.
 */
export const Figure = z.strictObject({
  src: AssetPath.refine((p) => /\.svg$/i.test(p), 'figura: use apenas arquivos .svg'),
  /** Descrição textual da figura: leitor de tela e revisão comentada. */
  alt: z.string().min(1),
});

/* ═══════════════════════════ Exercícios ═══════════════════════════ */

const exerciseBase = {
  id: Id,
  skill: Skill,
  prompt: z.string().optional(),
  difficulty: z.union([z.literal(1), z.literal(2), z.literal(3), z.literal(4), z.literal(5)]).optional(),
  explanation: Markdown.optional(),
  points: z.number().positive().optional(),
  /**
   * Onde a questão pode aparecer. Padrão: as duas.
   *  - practice: Prática da lição (e prática inline da gramática)
   *  - quiz: banco do Desafio do Tópico e do Exame de Progressão
   */
  use: z.array(z.enum(['practice', 'quiz'])).min(1).optional(),
};

const correctIndexes = z.array(z.number().int().nonnegative()).min(1);

/** Figura da questão e/ou uma figura por alternativa (as alternativas de texto viram os rótulos 1, 2, 3…). */
const figureFields = {
  figure: Figure.optional(),
  optionFigures: z.array(Figure).min(2).optional(),
};

export const Exercise = z.discriminatedUnion('type', [
  z.strictObject({
    ...exerciseBase,
    type: z.literal('multiple_choice'),
    /** Texto-base de leitura (aviso, e-mail, diálogo escrito) exibido antes da pergunta. */
    passage: TargetText.optional(),
    question: TargetText,
    options: z.array(TargetText).min(2),
    correct: correctIndexes,
    shuffle: z.boolean().optional(),
    ...figureFields,
  }),
  z.strictObject({
    ...exerciseBase,
    type: z.literal('fill_blank'),
    text: TargetText,
    blanks: z
      .array(z.strictObject({ id: z.string().min(1), accept: z.array(z.string().min(1)).min(1), caseSensitive: z.boolean().optional() }))
      .min(1),
    wordBank: z.array(TargetText).optional(),
  }),
  z.strictObject({
    ...exerciseBase,
    type: z.literal('ordering'),
    tokens: z.array(TargetText).min(2).optional(),
    sentenceId: Id.optional(),
    distractors: z.array(TargetText).optional(),
    acceptAlternatives: z.array(z.array(TargetText)).optional(),
  }),
  z.strictObject({
    ...exerciseBase,
    type: z.literal('listening'),
    sentenceId: Id,
    mode: z.enum(['choose_text', 'choose_translation', 'dictation']),
    /** Pergunta no idioma-alvo, exibida junto ao áudio (formato das provas oficiais). */
    question: TargetText.optional(),
    options: z.array(TargetText).min(2).optional(),
    correct: correctIndexes.optional(),
    accept: z.array(z.string().min(1)).optional(),
    maxPlays: z.number().int().positive().optional(),
    ...figureFields,
  }),
]);

/** A questão usa figura (da questão ou das alternativas)? */
export function exerciseHasFigure(ex: z.infer<typeof Exercise>): boolean {
  return (ex.type === 'multiple_choice' || ex.type === 'listening') && !!(ex.figure || ex.optionFigures);
}

/** Coerência interna de um exercício (índices, lacunas, modo, figuras). */
export function checkExercise(ctx: z.core.$RefinementCtx, ex: z.infer<typeof Exercise>, path: (string | number)[]): void {
  const issue = (message: string, sub: (string | number)[] = []) => ctx.addIssue({ code: 'custom', path: [...path, ...sub], message });
  switch (ex.type) {
    case 'multiple_choice':
      ex.correct.forEach((c, i) => c >= ex.options.length && issue(`índice ${c} fora das opções`, ['correct', i]));
      if (ex.optionFigures && ex.optionFigures.length !== ex.options.length) issue('optionFigures precisa ter uma figura por alternativa', ['optionFigures']);
      break;
    case 'fill_blank': {
      const markers = new Set([...ex.text.matchAll(/\[\[([^\]]+)\]\]/g)].map((m) => m[1]));
      ex.blanks.forEach((b, i) => !markers.has(b.id) && issue(`lacunas: [[${b.id}]] não aparece no texto`, ['blanks', i, 'id']));
      if (markers.size !== ex.blanks.length) issue('número de [[lacunas]] no texto difere de "blanks"', ['blanks']);
      break;
    }
    case 'ordering':
      if (!ex.tokens && !ex.sentenceId) issue('informe "tokens" ou "sentenceId"');
      break;
    case 'listening':
      if (ex.mode === 'dictation' && !ex.accept?.length) issue('modo "dictation" exige "accept"', ['accept']);
      if (ex.mode !== 'dictation') {
        if (!ex.options || !ex.correct) issue(`modo "${ex.mode}" exige "options" e "correct"`);
        else ex.correct.forEach((c, i) => c >= ex.options!.length && issue(`índice ${c} fora das opções`, ['correct', i]));
      }
      if (ex.optionFigures) {
        if (ex.mode === 'dictation') issue('ditado não tem alternativas em figura', ['optionFigures']);
        else if (ex.options && ex.optionFigures.length !== ex.options.length) issue('optionFigures precisa ter uma figura por alternativa', ['optionFigures']);
      }
      break;
  }
}

export function exerciseSentenceRefs(ex: z.infer<typeof Exercise>): string[] {
  return 'sentenceId' in ex && ex.sentenceId ? [ex.sentenceId] : [];
}

/* ═══════════════════════════ Flashcards ═══════════════════════════ */

export const Flashcard = z.strictObject({
  id: Id,
  /** Define o subbaralho (via anki.routing do manifesto). */
  kind: CardKind,
  front: TargetText,
  back: z.string().min(1),
  reading: z.string().optional(),
  extra: Markdown.optional(),
  audio: AudioRef.optional(),
  tags: z.array(z.string()).optional(),
});

/**
 * Cartões automáticos:
 *  - sentence  ← frases do banco (`sentences`) e falas das situações (`situations`)
 *  - word      ← vocabulário (palavras isoladas, compostas e mistas)
 *  - character ← caracteres novos (kana/kanji, com ordem dos traços)
 */
export const FlashcardSpec = z.strictObject({
  auto: z
    .strictObject({
      sentences: z.union([z.literal('all'), z.array(Id)]).optional(),
      situations: z.boolean().optional(),
      vocabulary: z.boolean().optional(),
      characters: z.boolean().optional(),
      reverse: z.boolean().optional(),
    })
    .optional(),
  custom: z.array(Flashcard).optional(),
});

/* ═══════════════════════════ Lição ═══════════════════════════ */

/**
 * Lição = unidade focada dentro de um Tópico:
 * caracteres → vocabulário → gramática → situações → Prática da lição.
 * A Prática usa os exercícios com use ⊇ "practice"; o Desafio do Tópico sorteia
 * dos exercícios com use ⊇ "quiz" de todas as lições do Tópico.
 */
export const Lesson = z
  .strictObject({
    $schema: z.string().optional(),
    schemaVersion: SchemaVersion,
    id: Id,
    /** Tópico dono da lição (o validador confere com o manifesto). */
    topicId: Id,
    title: z.string().min(1),
    summary: z.string().optional(),
    objectives: z.array(z.string().min(1)).min(1),
    estimatedMinutes: z.number().positive(),
    xp: z.number().int().nonnegative(),
    /** Unidades fonéticas ensinadas aqui (ex.: kanji/kana) → alimentam o furigana progressivo. */
    introduces: z.strictObject({ phoneticUnits: z.array(z.string().min(1)).optional() }).optional(),
    characters: z.array(CharacterItem).optional(),
    vocabulary: z.array(VocabItem),
    grammar: z.array(GrammarPoint),
    /** Banco de frases de exemplo (gramática, vocabulário, exercícios). */
    sentences: z.array(Sentence),
    situations: z.array(Situation),
    exercises: z.array(Exercise),
    flashcards: FlashcardSpec.optional(),
  })
  .superRefine((t, ctx) => {
    // Frases do banco e falas dos diálogos compartilham o mesmo espaço de ids.
    const allSentences = [
      ...t.sentences.map((s, i) => ({ id: s.id, path: ['sentences', i, 'id'] as (string | number)[] })),
      ...t.situations.flatMap((sit, si) => sit.lines.map((l, li) => ({ id: l.id, path: ['situations', si, 'lines', li, 'id'] as (string | number)[] }))),
    ];
    const sentenceIds = new Set<string>();
    for (const s of allSentences) {
      if (sentenceIds.has(s.id)) ctx.addIssue({ code: 'custom', path: s.path, message: `Frase/fala com id duplicado: "${s.id}"` });
      sentenceIds.add(s.id);
    }
    const vocabIds = checkUnique(ctx, t.vocabulary, ['vocabulary'], 'Vocábulo');
    const exerciseIds = checkUnique(ctx, t.exercises, ['exercises'], 'Exercício');
    checkUnique(ctx, t.grammar, ['grammar'], 'Ponto gramatical');
    checkUnique(ctx, t.situations, ['situations'], 'Situação');
    if (t.characters) {
      checkUnique(ctx, t.characters, ['characters'], 'Caractere');
      t.characters.forEach((c, i) => c.examples?.forEach((e, ei) => e.vocabId && checkRefs(ctx, [e.vocabId], vocabIds, ['characters', i, 'examples', ei, 'vocabId'], 'Vocábulo')));
    }

    t.vocabulary.forEach((v, i) => checkRefs(ctx, v.exampleSentenceIds, sentenceIds, ['vocabulary', i, 'exampleSentenceIds'], 'Frase'));

    t.grammar.forEach((g, gi) => {
      g.blocks.forEach((b, bi) => b.type === 'example' && checkRefs(ctx, [b.sentenceId], sentenceIds, ['grammar', gi, 'blocks', bi, 'sentenceId'], 'Frase'));
      g.variations?.forEach((v, vi) =>
        v.variants.forEach((variant, i) => checkRefs(ctx, [variant.sentenceId], sentenceIds, ['grammar', gi, 'variations', vi, 'variants', i, 'sentenceId'], 'Frase')),
      );
      checkRefs(ctx, g.practice, exerciseIds, ['grammar', gi, 'practice'], 'Exercício');
    });

    t.situations.forEach((sit, si) => {
      const speakers = checkUnique(ctx, sit.speakers, ['situations', si, 'speakers'], 'Personagem');
      sit.lines.forEach((l, li) => checkRefs(ctx, [l.speaker], speakers, ['situations', si, 'lines', li, 'speaker'], 'Personagem'));
    });

    t.exercises.forEach((ex, i) => {
      checkExercise(ctx, ex, ['exercises', i]);
      checkRefs(ctx, exerciseSentenceRefs(ex), sentenceIds, ['exercises', i, 'sentenceId'], 'Frase');
      if (exerciseHasFigure(ex)) {
        ctx.addIssue({ code: 'custom', path: ['exercises', i], message: 'figuras só em Simulados (Exam kind "mock"): lições usam texto + áudio' });
      }
    });

    const auto = t.flashcards?.auto;
    if (auto && Array.isArray(auto.sentences)) checkRefs(ctx, auto.sentences, sentenceIds, ['flashcards', 'auto', 'sentences'], 'Frase');
    if (t.flashcards?.custom) checkUnique(ctx, t.flashcards.custom, ['flashcards', 'custom'], 'Flashcard');
  });

/**
 * Regras de uma lição de Tópico de ORIENTAÇÃO (o content:validate aplica conforme o kind do Tópico,
 * porque a lição não sabe em que tipo de Tópico está): sem caracteres, vocabulário, frases ou
 * diálogos; 2–5 exercícios só de Prática (nunca no banco do Desafio/Exame); flashcards
 * explicitamente desligados (0 cartões no Anki). Devolve a lista de problemas (vazia = ok).
 */
export function checkOrientationLesson(l: z.infer<typeof Lesson>): string[] {
  const out: string[] = [];
  const [minEx, maxEx] = ORIENTATION_LIMITS.exercises;
  if (l.characters?.length || l.introduces?.phoneticUnits?.length) out.push('orientação não ensina caracteres');
  if (l.vocabulary.length) out.push('orientação não tem vocabulário');
  if (l.sentences.length || l.situations.length) out.push('orientação não tem frases nem diálogos (evita cartões e questões)');
  if (l.estimatedMinutes > ORIENTATION_LIMITS.minutesPerLesson) out.push(`orientação: no máximo ${ORIENTATION_LIMITS.minutesPerLesson} min`);
  if (l.exercises.length < minEx || l.exercises.length > maxEx) out.push(`orientação: ${minEx} a ${maxEx} exercícios de fixação (tem ${l.exercises.length})`);
  for (const ex of l.exercises) {
    if (!ex.use || ex.use.length !== 1 || ex.use[0] !== 'practice') out.push(`exercício ${ex.id}: em orientação use só ["practice"]`);
  }
  const a = l.flashcards?.auto;
  const off =
    !!a && a.vocabulary === false && a.characters === false && a.situations === false &&
    (a.sentences === undefined || (Array.isArray(a.sentences) && a.sentences.length === 0));
  if (!off || l.flashcards?.custom?.length) {
    out.push('orientação não gera cartões: use flashcards.auto { vocabulary/characters/situations: false, sentences: [] } e sem custom');
  }
  return out;
}

export type Sentence = z.infer<typeof Sentence>;
export type Speaker = z.infer<typeof Speaker>;
export type SituationLine = z.infer<typeof SituationLine>;
export type Situation = z.infer<typeof Situation>;
export type VocabItem = z.infer<typeof VocabItem>;
export type CharacterItem = z.infer<typeof CharacterItem>;
export type PatternSlot = z.infer<typeof PatternSlot>;
export type ExplanationBlock = z.infer<typeof ExplanationBlock>;
export type VariationDimension = z.infer<typeof VariationDimension>;
export type VariationGroup = z.infer<typeof VariationGroup>;
export type GrammarPoint = z.infer<typeof GrammarPoint>;
export type Figure = z.infer<typeof Figure>;
export type Exercise = z.infer<typeof Exercise>;
export type Flashcard = z.infer<typeof Flashcard>;
export type FlashcardSpec = z.infer<typeof FlashcardSpec>;
export type Lesson = z.infer<typeof Lesson>;

// ═════════════════════════════════════════ exam.ts
import { z } from 'zod';
import { Id, Markdown, SchemaVersion, Skill } from './primitives';
import { checkExercise, Exercise, exerciseHasFigure, exerciseSentenceRefs, Sentence } from './lesson';
import { checkRefs, checkUnique } from './refs';

/**
 * Seção de prova. Questões vêm de:
 *  - `exerciseIds`: banco próprio da prova, e/ou
 *  - `fromLessons`: bancos das lições ("series" = todas as lições da Série do Exame de Progressão)
 */
export const ExamSection = z.strictObject({
  id: Id,
  title: z.string().min(1),
  skill: Skill.optional(),
  timeLimitSec: z.number().int().positive().optional(),
  weight: z.number().positive(),
  exerciseIds: z.array(Id).optional(),
  fromLessons: z.union([z.literal('series'), z.array(Id).min(1)]).optional(),
  /** Sorteia N questões → cada tentativa é diferente. Obrigatório com fromLessons. */
  draw: z.number().int().positive().optional(),
  shuffle: z.boolean().optional(),
  /** Pontuação real por seção (ex.: JLPT: 0–60 por seção, mínimo 19). */
  maxScore: z.number().positive().optional(),
  minScore: z.number().nonnegative().optional(),
});

/**
 * Grupo de pontuação: soma seções com cronômetro próprio e aplica UM mínimo ao conjunto, como no JLPT N5/N4/N3
 * (言語知識（文字・語彙） 20 min + 言語知識（文法）・読解 40 min = uma nota de 0–120, mínimo 38; 聴解 0–60, mínimo 19).
 * Com grupos, TODA seção pertence a exatamente um grupo, tem `maxScore` e não tem `minScore` próprio.
 */
export const ExamScoreGroup = z.strictObject({
  id: Id,
  title: z.string().min(1),
  sectionIds: z.array(Id).min(1),
  minScore: z.number().nonnegative(),
});

/**
 * Prova cronometrada.
 *  - kind "progression": Exame de Progressão (conclui a Série / nivelamento para pulá-la)
 *  - kind "mock":   Simulado Geral no formato oficial (aba Simulados) — o ÚNICO lugar com figuras SVG
 */
export const Exam = z
  .strictObject({
    $schema: z.string().optional(),
    schemaVersion: SchemaVersion,
    id: Id,
    kind: z.enum(['progression', 'mock']),
    seriesId: Id.optional(),
    proficiencyLevel: z.string().optional(),
    title: z.string().min(1),
    instructions: Markdown.optional(),
    timeLimitSec: z.number().int().positive(),
    passPercent: z.number().min(0).max(100),
    /** Pontuação na escala oficial (ex.: JLPT N5: total 180, aprovação 80). */
    scoring: z.strictObject({ scaleMax: z.number().positive(), passScore: z.number().nonnegative() }).optional(),
    sections: z.array(ExamSection).min(1),
    /** Notas oficiais por grupo de seções (opcional; sem grupos, cada seção usa o próprio minScore). */
    scoreGroups: z.array(ExamScoreGroup).optional(),
    sentences: z.array(Sentence).optional(),
    exercises: z.array(Exercise),
  })
  .superRefine((e, ctx) => {
    if (e.kind === 'progression' && !e.seriesId) ctx.addIssue({ code: 'custom', path: ['seriesId'], message: 'Exame de Progressão (kind "progression") exige seriesId' });
    if (e.kind === 'mock' && !e.proficiencyLevel) ctx.addIssue({ code: 'custom', path: ['proficiencyLevel'], message: 'Simulado (kind "mock") exige proficiencyLevel' });

    const sentenceIds = checkUnique(ctx, e.sentences ?? [], ['sentences'], 'Frase');
    const exerciseIds = checkUnique(ctx, e.exercises, ['exercises'], 'Exercício');
    checkUnique(ctx, e.sections, ['sections'], 'Seção');

    e.sections.forEach((s, si) => {
      const p = ['sections', si];
      if (!s.exerciseIds?.length && !s.fromLessons) ctx.addIssue({ code: 'custom', path: p, message: 'informe "exerciseIds" e/ou "fromLessons"' });
      if (s.fromLessons && !s.draw) ctx.addIssue({ code: 'custom', path: [...p, 'draw'], message: '"fromLessons" exige "draw"' });
      if (s.fromLessons === 'series' && e.kind !== 'progression') ctx.addIssue({ code: 'custom', path: [...p, 'fromLessons'], message: '"series" só vale no Exame de Progressão' });
      checkRefs(ctx, s.exerciseIds, exerciseIds, [...p, 'exerciseIds'], 'Exercício');
      if (s.draw && !s.fromLessons && s.exerciseIds && s.draw > s.exerciseIds.length) {
        ctx.addIssue({ code: 'custom', path: [...p, 'draw'], message: '"draw" maior que o pool de questões' });
      }
    });
    if (e.scoreGroups) {
      checkUnique(ctx, e.scoreGroups, ['scoreGroups'], 'Grupo de pontuação');
      const owner = new Map<string, string>();
      const secById = new Map(e.sections.map((s) => [s.id, s]));
      e.scoreGroups.forEach((g, gi) => {
        let max = 0;
        g.sectionIds.forEach((sid, i) => {
          const sec = secById.get(sid);
          const p = ['scoreGroups', gi, 'sectionIds', i];
          if (!sec) return ctx.addIssue({ code: 'custom', path: p, message: `Seção inexistente: "${sid}"` });
          if (owner.has(sid)) ctx.addIssue({ code: 'custom', path: p, message: `seção "${sid}" em dois grupos (${owner.get(sid)} e ${g.id})` });
          owner.set(sid, g.id);
          if (sec.maxScore === undefined) ctx.addIssue({ code: 'custom', path: p, message: `seção "${sid}" precisa de maxScore para entrar num grupo` });
          if (sec.minScore !== undefined) ctx.addIssue({ code: 'custom', path: p, message: `seção "${sid}": com grupos, o mínimo fica no grupo (remova o minScore da seção)` });
          max += sec.maxScore ?? 0;
        });
        if (g.minScore > max) ctx.addIssue({ code: 'custom', path: ['scoreGroups', gi, 'minScore'], message: `mínimo do grupo (${g.minScore}) maior que a soma das seções (${max})` });
      });
      e.sections.forEach((s, si) => !owner.has(s.id) && ctx.addIssue({ code: 'custom', path: ['sections', si, 'id'], message: `com grupos, toda seção precisa estar em um grupo ("${s.id}" está fora)` }));
    }
    e.exercises.forEach((ex, i) => {
      checkExercise(ctx, ex, ['exercises', i]);
      checkRefs(ctx, exerciseSentenceRefs(ex), sentenceIds, ['exercises', i, 'sentenceId'], 'Frase');
      if (e.kind !== 'mock' && exerciseHasFigure(ex)) {
        ctx.addIssue({ code: 'custom', path: ['exercises', i], message: 'figuras só em Simulados (kind "mock"): o Exame de Progressão é só texto + áudio' });
      }
    });
  });

export type ExamSection = z.infer<typeof ExamSection>;
export type ExamScoreGroup = z.infer<typeof ExamScoreGroup>;
export type Exam = z.infer<typeof Exam>;

// ═════════════════════════════════════════ paths.ts
/**
 * Utilitários de caminho sem dependências (podem ir para o bundle do app).
 */

/** Codepoint em hex com 5 dígitos, minúsculo: 食 → "098df", あ → "03042" (padrão KanjiVG). */
export function codepointHex(char: string): string {
  const cp = char.codePointAt(0);
  if (cp === undefined) throw new Error('caractere vazio');
  return cp.toString(16).padStart(5, '0');
}

/** Caminho do SVG de traços de um caractere dentro do pacote. */
export function strokeFilePath(char: string, basePath: string, override?: string): string {
  return override ?? `${basePath.replace(/\/+$/, '')}/${codepointHex(char)}.svg`;
}

/** "Equivalente ao JLPT N5" (ou o rótulo customizado da Série). */
export function proficiencyBadge(framework: string, level: string, custom?: string): string {
  return custom ?? `Equivalente ao ${framework} ${level}`;
}

// ═════════════════════════════════════════ cognitive-load.ts
import type { Lesson } from './lesson';
import type { PedagogyConfig } from './manifest';

/**
 * Regra de carga cognitiva: quantos itens NOVOS uma lição apresenta.
 * Itens novos = vocabulário + caracteres (kana/kanji). Pontos de gramática têm limite próprio.
 */
export interface LessonLoad {
  vocabulary: number;
  characters: number;
  grammarPoints: number;
  /** vocabulary + characters (é o que conta para o teto diário). */
  newItems: number;
}

export function lessonLoad(lesson: Pick<Lesson, 'vocabulary' | 'characters' | 'grammar'>): LessonLoad {
  const vocabulary = lesson.vocabulary.length;
  const characters = lesson.characters?.length ?? 0;
  return { vocabulary, characters, grammarPoints: lesson.grammar.length, newItems: vocabulary + characters };
}

/** Avisos (não erros) de uma lição que passa dos limites do pacote. */
export function checkLessonLoad(lesson: Pick<Lesson, 'vocabulary' | 'characters' | 'grammar'>, pedagogy: PedagogyConfig): string[] {
  const load = lessonLoad(lesson);
  const { maxNewPerLesson: max, maxNewItemsPerDay } = pedagogy;
  const out: string[] = [];
  const over = (what: string, n: number, limit: number) => `carga cognitiva: ${n} ${what} novos (limite ${limit} por lição). Divida em ${Math.ceil(n / limit)} lições.`;
  if (load.vocabulary > max.vocabulary) out.push(over('vocábulos', load.vocabulary, max.vocabulary));
  if (max.characters && load.characters > max.characters) out.push(over('caracteres', load.characters, max.characters));
  if (max.grammarPoints && load.grammarPoints > max.grammarPoints) out.push(over('pontos de gramática', load.grammarPoints, max.grammarPoints));
  if (load.newItems > maxNewItemsPerDay) out.push(`carga cognitiva: ${load.newItems} itens novos numa lição só passam do teto diário (${maxNewItemsPerDay}).`);
  return out;
}
