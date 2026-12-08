/**
 * Espelho do schema v3 (packages/schema/src), copiado de `claude/language-pack.ts` do Projeto
 * (versão de 29/11/2026: orientação, figuras SVG, grupos de pontuação).
 * Usado só pelo validador do conteúdo do espanhol, fora do monorepo.
 * Na integração, o validador passa a importar de `@lingua/schema`.
 */
import { z } from 'zod';

export const SCHEMA_VERSION = 3 as const;
export const SchemaVersion = z.literal(SCHEMA_VERSION);

type Ctx = { addIssue: (i: { code: 'custom'; path: (string | number)[]; message: string }) => void };

export function checkUnique(ctx: Ctx, items: { id: string }[], path: (string | number)[], label: string): Set<string> {
  const seen = new Set<string>();
  items.forEach((it, i) => {
    if (seen.has(it.id)) ctx.addIssue({ code: 'custom', path: [...path, i, 'id'], message: `${label} com id duplicado: "${it.id}"` });
    seen.add(it.id);
  });
  return seen;
}

export function checkRefs(ctx: Ctx, refs: string[] | undefined, known: Set<string>, path: (string | number)[], label: string): void {
  refs?.forEach((r, i) => {
    if (!known.has(r)) ctx.addIssue({ code: 'custom', path: [...path, i], message: `${label} inexistente: "${r}"` });
  });
}

/* ═══════════════ primitives ═══════════════ */
export const Id = z.string().min(1).regex(/^[a-z0-9][a-z0-9-_]*$/, 'use apenas a-z, 0-9, "-" e "_"');
export const LangTag = z.string().regex(/^[a-z]{2,3}(-[A-Za-z0-9]{2,8})*$/, 'tag BCP-47 inválida');
export const AssetPath = z
  .string()
  .min(1)
  .refine((p) => !p.startsWith('/') && !p.split('/').includes('..'), 'caminho deve ser relativo ao pacote');
export const Markdown = z.string();
export const LucideIcon = z.string().regex(/^[a-z0-9-]+$/);
export const TargetText = z.string().min(1);
export const HexColor = z.string().regex(/^#[0-9a-fA-F]{6}$/);
export const AudioRef = z.strictObject({
  src: AssetPath.optional(),
  ttsText: z.string().optional(),
  durationMs: z.number().int().positive().optional(),
});
export const Register = z.enum(['casual', 'neutral', 'polite', 'formal']);
export const Skill = z.enum(['grammar', 'vocabulary', 'reading', 'listening', 'writing', 'phonetic']);
export const Access = z.enum(['free', 'premium']);

/* ═══════════════ manifest ═══════════════ */
export const UnlockRule = z.strictObject({
  completedLessons: z.array(Id).optional(),
  completedTopics: z.array(Id).optional(),
  completedSeries: z.array(Id).optional(),
  minExamScore: z.strictObject({ examId: Id, percent: z.number().min(0).max(100) }).optional(),
  minXp: z.number().int().nonnegative().optional(),
});
export const PhoneticConfig = z.strictObject({
  kind: z.enum(['furigana', 'pinyin', 'ipa', 'custom']),
  label: z.string().min(1),
  defaultMode: z.enum(['always', 'progressive', 'tap', 'never']),
  knownUnit: z.enum(['char', 'base']),
  graceLessons: z.number().int().nonnegative().optional(),
  transliterationLabel: z.string().optional(),
});
export const StrokeOrderConfig = z.strictObject({
  provider: z.literal('kanjivg'),
  basePath: AssetPath,
  attribution: z.string().min(1),
  attributionUrl: z.string().url().optional(),
});
export const AnswerConfig = z.strictObject({
  caseSensitive: z.boolean().optional(),
  ignorePunctuation: z.boolean().optional(),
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
export const ProficiencyFramework = z.strictObject({ name: z.string().min(1), levels: z.array(z.string().min(1)).min(1) });
export const VocabularyQuestionKind = z.enum(['meaning', 'reverse', 'reading', 'listening']);
export const AssessmentConfig = z.strictObject({
  furigana: z.enum(['learner', 'always', 'hidden']),
  skillMix: z.partialRecord(Skill, z.number().nonnegative()).optional(),
  vocabularyQuestions: z.array(VocabularyQuestionKind).optional(),
});
export const CardKind = z.enum(['sentence', 'word', 'character']);
export const AnkiDeck = z.strictObject({
  key: Id,
  name: z.string().min(1).refine((n) => !n.includes('::'), 'o nome do subbaralho não pode conter "::"'),
  description: z.string().optional(),
});
export const AnkiConfig = z
  .strictObject({
    rootDeck: z.string().min(1).refine((n) => !n.includes('::')),
    decks: z.array(AnkiDeck).min(1),
    routing: z.strictObject({ sentence: Id, word: Id, character: Id.optional() }),
    subdeckBySeries: z.boolean().optional(),
  })
  .superRefine((a, ctx) => {
    const keys = checkUnique(ctx as Ctx, a.decks.map((d) => ({ id: d.key })), ['decks'], 'Subbaralho');
    if (a.decks.length !== 2) ctx.addIssue({ code: 'custom', path: ['decks'], message: 'regra dos 2 subbaralhos: defina exatamente 2 (Frases e Vocabulário)' });
    if (a.routing.sentence === a.routing.word) ctx.addIssue({ code: 'custom', path: ['routing', 'word'], message: 'frases e vocabulário precisam ir para subbaralhos diferentes' });
    if (a.routing.character && a.routing.character !== a.routing.word) ctx.addIssue({ code: 'custom', path: ['routing', 'character'], message: 'caracteres vão para o mesmo subbaralho do vocabulário' });
    for (const kind of ['sentence', 'word', 'character'] as const) {
      const target = a.routing[kind];
      if (target && !keys.has(target)) ctx.addIssue({ code: 'custom', path: ['routing', kind], message: `Subbaralho inexistente: "${target}"` });
    }
  });
export const PedagogyConfig = z.strictObject({
  maxNewPerLesson: z.strictObject({
    vocabulary: z.number().int().positive(),
    characters: z.number().int().positive().optional(),
    grammarPoints: z.number().int().positive().optional(),
  }),
  maxNewItemsPerDay: z.number().int().positive(),
});
export const LessonIndexEntry = z.strictObject({
  id: Id,
  title: z.string().min(1),
  file: AssetPath,
  estimatedMinutes: z.number().positive(),
  xp: z.number().int().nonnegative(),
  access: Access,
  hash: z.string().optional(),
  newItems: z.number().int().nonnegative().optional(),
});
export const TopicChallenge = z.strictObject({
  questionCount: z.number().int().positive(),
  passPercent: z.number().min(0).max(100),
  timeLimitSec: z.number().int().positive().optional(),
  xp: z.number().int().nonnegative().optional(),
  autoVocabulary: z.boolean().optional(),
  balanceBySkill: z.boolean().optional(),
});
export const TopicKind = z.enum(['study', 'orientation']);
export const ORIENTATION_LIMITS = { lessons: 2, minutesPerLesson: 10, exercises: [2, 5] as const };
export const TopicIndex = z
  .strictObject({
    id: Id,
    kind: TopicKind.optional(),
    order: z.number().int(),
    title: z.string().min(1),
    summary: z.string().optional(),
    lessons: z.array(LessonIndexEntry),
    challenge: TopicChallenge.optional(),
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
      if (l.estimatedMinutes > ORIENTATION_LIMITS.minutesPerLesson) issue(['lessons', i, 'estimatedMinutes'], `lição de orientação: no máximo ${ORIENTATION_LIMITS.minutesPerLesson} min`);
      if (l.newItems) issue(['lessons', i, 'newItems'], 'lição de orientação não tem itens novos');
    });
  });
export const ProgressionExamEntry = z.strictObject({
  id: Id,
  title: z.string().min(1),
  file: AssetPath,
  timeLimitSec: z.number().int().positive(),
  passPercent: z.number().min(0).max(100),
  xp: z.number().int().nonnegative().optional(),
  access: Access,
});
export const SeriesIndex = z.strictObject({
  id: Id,
  order: z.number().int(),
  title: z.string().min(1),
  subtitle: z.string().optional(),
  description: z.string().optional(),
  proficiencyLevel: z.string().min(1),
  proficiencyLabel: z.string().optional(),
  unlock: UnlockRule.optional(),
  topics: z.array(TopicIndex),
  exam: ProgressionExamEntry.optional(),
});
export const MockExamEntry = z.strictObject({
  id: Id,
  title: z.string().min(1),
  file: AssetPath,
  proficiencyLevel: z.string().min(1),
  timeLimitSec: z.number().int().positive(),
  access: Access,
});
export const Track = z.strictObject({ id: Id, title: z.string().min(1), icon: LucideIcon.optional(), lessonIds: z.array(Id) });
export const AchievementMetric = z.enum([
  'xp_total', 'streak_days', 'lessons_completed', 'topics_completed', 'series_completed', 'challenges_passed',
  'progression_exams_passed', 'mock_exams_completed', 'exercises_correct', 'characters_learned', 'study_minutes',
  'pomodoros_completed', 'flashcards_exported',
]);
export const AchievementDef = z.strictObject({
  id: Id,
  title: z.string().min(1),
  description: z.string(),
  icon: LucideIcon,
  criteria: z.strictObject({ metric: AchievementMetric, threshold: z.number().positive(), scope: Id.optional() }),
});
export const PackManifest = z
  .strictObject({
    $schema: z.string().optional(),
    schemaVersion: SchemaVersion,
    id: Id,
    version: z.string().regex(/^\d+\.\d+\.\d+$/),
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
    const seriesIds = checkUnique(ctx as Ctx, m.series, ['series'], 'Série');
    const topicIds = new Set<string>();
    const lessonIds = new Set<string>();
    const examIds = new Set<string>();
    const unique = (set: Set<string>, id: string, path: (string | number)[], label: string) => {
      if (set.has(id)) ctx.addIssue({ code: 'custom', path, message: `${label} com id duplicado: "${id}"` });
      set.add(id);
    };
    m.series.forEach((s, si) => {
      if (!levels.has(s.proficiencyLevel)) ctx.addIssue({ code: 'custom', path: ['series', si, 'proficiencyLevel'], message: `"${s.proficiencyLevel}" não está em proficiency.levels` });
      s.topics.forEach((t, ti) => {
        unique(topicIds, t.id, ['series', si, 'topics', ti, 'id'], 'Tópico');
        t.lessons.forEach((l, li) => unique(lessonIds, l.id, ['series', si, 'topics', ti, 'lessons', li, 'id'], 'Lição'));
      });
      if (s.exam) unique(examIds, s.exam.id, ['series', si, 'exam', 'id'], 'Prova');
    });
    m.mockExams?.forEach((e, i) => {
      unique(examIds, e.id, ['mockExams', i, 'id'], 'Prova');
      if (!levels.has(e.proficiencyLevel)) ctx.addIssue({ code: 'custom', path: ['mockExams', i, 'proficiencyLevel'], message: `"${e.proficiencyLevel}" não está em proficiency.levels` });
    });
    const checkRule = (rule: z.infer<typeof UnlockRule> | undefined, path: (string | number)[]) => {
      if (!rule) return;
      checkRefs(ctx as Ctx, rule.completedLessons, lessonIds, [...path, 'completedLessons'], 'Lição');
      checkRefs(ctx as Ctx, rule.completedTopics, topicIds, [...path, 'completedTopics'], 'Tópico');
      checkRefs(ctx as Ctx, rule.completedSeries, seriesIds, [...path, 'completedSeries'], 'Série');
      if (rule.minExamScore) checkRefs(ctx as Ctx, [rule.minExamScore.examId], examIds, [...path, 'minExamScore', 'examId'], 'Prova');
    };
    m.series.forEach((s, si) => {
      checkRule(s.unlock, ['series', si, 'unlock']);
      s.topics.forEach((t, ti) => checkRule(t.unlock, ['series', si, 'topics', ti, 'unlock']));
    });
    m.tracks?.forEach((track, i) => checkRefs(ctx as Ctx, track.lessonIds, lessonIds, ['tracks', i, 'lessonIds'], 'Lição'));
    if (m.achievements) checkUnique(ctx as Ctx, m.achievements, ['achievements'], 'Medalha');
    if (m.assessment?.vocabularyQuestions?.includes('reading') && !m.script.phonetic) {
      ctx.addIssue({ code: 'custom', path: ['assessment', 'vocabularyQuestions'], message: '"reading" exige script.phonetic' });
    }
    if (m.anki?.routing.character === undefined && m.script.strokeOrder) {
      ctx.addIssue({ code: 'custom', path: ['anki', 'routing', 'character'], message: 'idioma com traços precisa de um subbaralho para "character"' });
    }
  });

/* ═══════════════ lesson ═══════════════ */
const sentenceFields = {
  id: Id,
  target: TargetText,
  translation: z.string().min(1),
  transliteration: z.string().optional(),
  literal: z.string().optional(),
  tokens: z.array(TargetText).min(2).optional(),
  audio: AudioRef.optional(),
  register: Register.optional(),
  highlight: z.array(z.string().min(1)).optional(),
  note: Markdown.optional(),
  tags: z.array(z.string()).optional(),
};
export const Sentence = z.strictObject(sentenceFields);
export const Speaker = z.strictObject({ id: Id, name: z.string().min(1), voice: z.enum(['female', 'male', 'neutral']).optional() });
export const SituationLine = z.strictObject({
  ...sentenceFields,
  speaker: Id,
  startMs: z.number().int().nonnegative().optional(),
  endMs: z.number().int().positive().optional(),
});
export const Situation = z.strictObject({
  id: Id,
  title: z.string().min(1),
  context: Markdown.optional(),
  estimatedMinutes: z.number().positive().optional(),
  audio: AudioRef.optional(),
  speakers: z.array(Speaker).min(1),
  lines: z.array(SituationLine).min(1),
});
export const VocabItem = z.strictObject({
  id: Id,
  term: TargetText,
  meaning: z.string().min(1),
  pos: z.string().optional(),
  transliteration: z.string().optional(),
  audio: AudioRef.optional(),
  exampleSentenceIds: z.array(Id).optional(),
  note: Markdown.optional(),
  tags: z.array(z.string()).optional(),
});
export const CharacterItem = z.strictObject({
  id: Id,
  char: z.string().min(1).refine((c) => [...c].length === 1),
  script: z.enum(['hiragana', 'katakana', 'kanji', 'other']),
  meaning: z.string().optional(),
  readings: z.array(z.strictObject({ type: z.string().min(1), values: z.array(z.string().min(1)).min(1) })).optional(),
  romaji: z.string().optional(),
  strokeCount: z.number().int().positive().optional(),
  strokes: AssetPath.optional(),
  examples: z.array(z.strictObject({ word: TargetText, meaning: z.string().min(1), vocabId: Id.optional() })).optional(),
  mnemonic: Markdown.optional(),
});
export const PatternSlot = z.strictObject({ text: TargetText, role: z.string().optional(), fixed: z.boolean() });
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
  practice: z.array(Id).optional(),
});
export const Figure = z.strictObject({
  src: AssetPath.refine((p) => /\.svg$/i.test(p), 'figura: use apenas arquivos .svg'),
  alt: z.string().min(1),
});
const exerciseBase = {
  id: Id,
  skill: Skill,
  prompt: z.string().optional(),
  difficulty: z.union([z.literal(1), z.literal(2), z.literal(3), z.literal(4), z.literal(5)]).optional(),
  explanation: Markdown.optional(),
  points: z.number().positive().optional(),
  use: z.array(z.enum(['practice', 'quiz'])).min(1).optional(),
};
const correctIndexes = z.array(z.number().int().nonnegative()).min(1);
const figureFields = { figure: Figure.optional(), optionFigures: z.array(Figure).min(2).optional() };
export const Exercise = z.discriminatedUnion('type', [
  z.strictObject({
    ...exerciseBase,
    type: z.literal('multiple_choice'),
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
    blanks: z.array(z.strictObject({ id: z.string().min(1), accept: z.array(z.string().min(1)).min(1), caseSensitive: z.boolean().optional() })).min(1),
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
    question: TargetText.optional(),
    options: z.array(TargetText).min(2).optional(),
    correct: correctIndexes.optional(),
    accept: z.array(z.string().min(1)).optional(),
    maxPlays: z.number().int().positive().optional(),
    ...figureFields,
  }),
]);
export type ExerciseT = z.infer<typeof Exercise>;
export function exerciseHasFigure(ex: ExerciseT): boolean {
  return (ex.type === 'multiple_choice' || ex.type === 'listening') && !!(ex.figure || ex.optionFigures);
}
export function checkExercise(ctx: Ctx, ex: ExerciseT, path: (string | number)[]): void {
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
export function exerciseSentenceRefs(ex: ExerciseT): string[] {
  return 'sentenceId' in ex && ex.sentenceId ? [ex.sentenceId] : [];
}
export const Flashcard = z.strictObject({
  id: Id,
  kind: CardKind,
  front: TargetText,
  back: z.string().min(1),
  reading: z.string().optional(),
  extra: Markdown.optional(),
  audio: AudioRef.optional(),
  tags: z.array(z.string()).optional(),
});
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
export const Lesson = z
  .strictObject({
    $schema: z.string().optional(),
    schemaVersion: SchemaVersion,
    id: Id,
    topicId: Id,
    title: z.string().min(1),
    summary: z.string().optional(),
    objectives: z.array(z.string().min(1)).min(1),
    estimatedMinutes: z.number().positive(),
    xp: z.number().int().nonnegative(),
    introduces: z.strictObject({ phoneticUnits: z.array(z.string().min(1)).optional() }).optional(),
    characters: z.array(CharacterItem).optional(),
    vocabulary: z.array(VocabItem),
    grammar: z.array(GrammarPoint),
    sentences: z.array(Sentence),
    situations: z.array(Situation),
    exercises: z.array(Exercise),
    flashcards: FlashcardSpec.optional(),
  })
  .superRefine((t, ctx) => {
    const c = ctx as unknown as Ctx;
    const allSentences = [
      ...t.sentences.map((s, i) => ({ id: s.id, path: ['sentences', i, 'id'] as (string | number)[] })),
      ...t.situations.flatMap((sit, si) => sit.lines.map((l, li) => ({ id: l.id, path: ['situations', si, 'lines', li, 'id'] as (string | number)[] }))),
    ];
    const sentenceIds = new Set<string>();
    for (const s of allSentences) {
      if (sentenceIds.has(s.id)) c.addIssue({ code: 'custom', path: s.path, message: `Frase/fala com id duplicado: "${s.id}"` });
      sentenceIds.add(s.id);
    }
    const vocabIds = checkUnique(c, t.vocabulary, ['vocabulary'], 'Vocábulo');
    const exerciseIds = checkUnique(c, t.exercises, ['exercises'], 'Exercício');
    checkUnique(c, t.grammar, ['grammar'], 'Ponto gramatical');
    checkUnique(c, t.situations, ['situations'], 'Situação');
    if (t.characters) checkUnique(c, t.characters, ['characters'], 'Caractere');
    void vocabIds;
    t.vocabulary.forEach((v, i) => checkRefs(c, v.exampleSentenceIds, sentenceIds, ['vocabulary', i, 'exampleSentenceIds'], 'Frase'));
    t.grammar.forEach((g, gi) => {
      g.blocks.forEach((b, bi) => b.type === 'example' && checkRefs(c, [b.sentenceId], sentenceIds, ['grammar', gi, 'blocks', bi, 'sentenceId'], 'Frase'));
      g.variations?.forEach((v, vi) => v.variants.forEach((variant, i) => checkRefs(c, [variant.sentenceId], sentenceIds, ['grammar', gi, 'variations', vi, 'variants', i, 'sentenceId'], 'Frase')));
      checkRefs(c, g.practice, exerciseIds, ['grammar', gi, 'practice'], 'Exercício');
    });
    t.situations.forEach((sit, si) => {
      const speakers = checkUnique(c, sit.speakers, ['situations', si, 'speakers'], 'Personagem');
      sit.lines.forEach((l, li) => checkRefs(c, [l.speaker], speakers, ['situations', si, 'lines', li, 'speaker'], 'Personagem'));
    });
    t.exercises.forEach((ex, i) => {
      checkExercise(c, ex, ['exercises', i]);
      checkRefs(c, exerciseSentenceRefs(ex), sentenceIds, ['exercises', i, 'sentenceId'], 'Frase');
      if (exerciseHasFigure(ex)) c.addIssue({ code: 'custom', path: ['exercises', i], message: 'figuras só em Simulados (Exam kind "mock"): lições usam texto + áudio' });
    });
    const auto = t.flashcards?.auto;
    if (auto && Array.isArray(auto.sentences)) checkRefs(c, auto.sentences, sentenceIds, ['flashcards', 'auto', 'sentences'], 'Frase');
    if (t.flashcards?.custom) checkUnique(c, t.flashcards.custom, ['flashcards', 'custom'], 'Flashcard');
  });
export type LessonT = z.infer<typeof Lesson>;
export type ManifestT = z.infer<typeof PackManifest>;

export function checkOrientationLesson(l: LessonT): string[] {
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
  const off = !!a && a.vocabulary === false && a.characters === false && a.situations === false &&
    (a.sentences === undefined || (Array.isArray(a.sentences) && a.sentences.length === 0));
  if (!off || l.flashcards?.custom?.length) out.push('orientação não gera cartões: use flashcards.auto { vocabulary/characters/situations: false, sentences: [] } e sem custom');
  return out;
}

export function lessonLoad(lesson: Pick<LessonT, 'vocabulary' | 'characters' | 'grammar'>) {
  const vocabulary = lesson.vocabulary.length;
  const characters = lesson.characters?.length ?? 0;
  return { vocabulary, characters, grammarPoints: lesson.grammar.length, newItems: vocabulary + characters };
}
export function checkLessonLoad(lesson: Pick<LessonT, 'vocabulary' | 'characters' | 'grammar'>, pedagogy: z.infer<typeof PedagogyConfig>): string[] {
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

/* ═══════════════ exam.ts (espelho de packages/schema/src/exam.ts) ═══════════════ */
export const ExamSection = z.strictObject({
  id: Id,
  title: z.string().min(1),
  skill: Skill.optional(),
  timeLimitSec: z.number().int().positive().optional(),
  weight: z.number().positive(),
  exerciseIds: z.array(Id).optional(),
  fromLessons: z.union([z.literal('series'), z.array(Id).min(1)]).optional(),
  draw: z.number().int().positive().optional(),
  shuffle: z.boolean().optional(),
  maxScore: z.number().positive().optional(),
  minScore: z.number().nonnegative().optional(),
});
export const ExamScoreGroup = z.strictObject({
  id: Id,
  title: z.string().min(1),
  sectionIds: z.array(Id).min(1),
  minScore: z.number().nonnegative(),
});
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
    scoring: z.strictObject({ scaleMax: z.number().positive(), passScore: z.number().nonnegative() }).optional(),
    sections: z.array(ExamSection).min(1),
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
      if (s.draw && !s.fromLessons && s.exerciseIds && s.draw > s.exerciseIds.length) ctx.addIssue({ code: 'custom', path: [...p, 'draw'], message: '"draw" maior que o pool de questões' });
    });
    e.exercises.forEach((ex, i) => {
      checkExercise(ctx, ex, ['exercises', i]);
      checkRefs(ctx, exerciseSentenceRefs(ex), sentenceIds, ['exercises', i, 'sentenceId'], 'Frase');
      if (e.kind !== 'mock' && exerciseHasFigure(ex)) ctx.addIssue({ code: 'custom', path: ['exercises', i], message: 'figuras só em Simulados (kind "mock"): o Exame de Progressão é só texto + áudio' });
    });
  });
export type ExamT = z.infer<typeof Exam>;
