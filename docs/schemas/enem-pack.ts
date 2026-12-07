/**
 * Schema oficial da vertical ENEM — Método Alpha (v1.0)
 * Fonte única da verdade para `content/enem/` e `tools/validate-enem.ts`.
 * Independente do schema de idiomas (`docs/schemas/language-pack.ts`),
 * já preparado com gancho polimórfico `trackKind` para `content/especiais/` (ITA/IME e Olimpíadas).
 */

import { z } from 'zod';

export const SCHEMA_VERSION_ENEM = 1 as const;

/* ═══════════════════════════ Metadados Canônicos ═══════════════════════════ */

export const TrackKindSchema = z.enum(['enem', 'ita_ime', 'olimpiada']);
export type TrackKind = z.infer<typeof TrackKindSchema>;

export const EnemAreaIdSchema = z.enum(['linguagens', 'humanas', 'natureza', 'matematica']);
export type EnemAreaId = z.infer<typeof EnemAreaIdSchema>;

export const EnemSubjectIdSchema = z.enum([
  'matematica',
  'fisica',
  'quimica',
  'biologia',
  'portugues',
  'artes',
  'historia',
  'geografia',
  'filosofia',
  'sociologia',
]);
export type EnemSubjectId = z.infer<typeof EnemSubjectIdSchema>;

export const LessonProfileSchema = z.enum(['exatas_natureza', 'linguagens_humanas']);
export type LessonProfile = z.infer<typeof LessonProfileSchema>;

export const LevelSlugSchema = z.enum(['base', 'essencial', 'aprofundamento']);
export type LevelSlug = z.infer<typeof LevelSlugSchema>;

export const LEVEL_ORDER: readonly LevelSlug[] = ['base', 'essencial', 'aprofundamento'] as const;

export const LEVEL_CODE_MAP: Record<LevelSlug, 'base' | 'ess' | 'apr'> = {
  base: 'base',
  essencial: 'ess',
  aprofundamento: 'apr',
};

export const OptionLetterSchema = z.enum(['A', 'B', 'C', 'D', 'E']);
export type OptionLetter = z.infer<typeof OptionLetterSchema>;
export const OPTION_LETTERS: readonly OptionLetter[] = ['A', 'B', 'C', 'D', 'E'] as const;

export const TriDifficultySchema = z.enum(['facil', 'medio', 'dificil']);
export type TriDifficulty = z.infer<typeof TriDifficultySchema>;

export const LessonKindSchema = z.enum(['study', 'orientation']);
export type LessonKind = z.infer<typeof LessonKindSchema>;

export interface AreaMeta {
  id: EnemAreaId;
  title: string;
  officialExamQuestions: 45;
  recommendedMinutes: number;
  subjects: readonly EnemSubjectId[];
}

export const ENEM_AREAS_META: Record<EnemAreaId, AreaMeta> = {
  matematica: {
    id: 'matematica',
    title: 'Matemática e suas Tecnologias',
    officialExamQuestions: 45,
    recommendedMinutes: 165,
    subjects: ['matematica'],
  },
  natureza: {
    id: 'natureza',
    title: 'Ciências da Natureza e suas Tecnologias',
    officialExamQuestions: 45,
    recommendedMinutes: 150,
    subjects: ['fisica', 'quimica', 'biologia'],
  },
  linguagens: {
    id: 'linguagens',
    title: 'Linguagens, Códigos e suas Tecnologias',
    officialExamQuestions: 45,
    recommendedMinutes: 135,
    subjects: ['portugues', 'artes'],
  },
  humanas: {
    id: 'humanas',
    title: 'Ciências Humanas e suas Tecnologias',
    officialExamQuestions: 45,
    recommendedMinutes: 120,
    subjects: ['historia', 'geografia', 'filosofia', 'sociologia'],
  },
};

export interface SubjectMeta {
  id: EnemSubjectId;
  areaId: EnemAreaId;
  title: string;
  profile: LessonProfile;
  ankiDeck: string;
  sub3: string;
  progressionMinutes: 72 | 60;
}

export const ENEM_SUBJECTS_META: Record<EnemSubjectId, SubjectMeta> = {
  matematica: {
    id: 'matematica',
    areaId: 'matematica',
    title: 'Matemática',
    profile: 'exatas_natureza',
    ankiDeck: 'ENEM::Matematica',
    sub3: 'mat',
    progressionMinutes: 72,
  },
  fisica: {
    id: 'fisica',
    areaId: 'natureza',
    title: 'Física',
    profile: 'exatas_natureza',
    ankiDeck: 'ENEM::Fisica',
    sub3: 'fis',
    progressionMinutes: 72,
  },
  quimica: {
    id: 'quimica',
    areaId: 'natureza',
    title: 'Química',
    profile: 'exatas_natureza',
    ankiDeck: 'ENEM::Quimica',
    sub3: 'qui',
    progressionMinutes: 72,
  },
  biologia: {
    id: 'biologia',
    areaId: 'natureza',
    title: 'Biologia',
    profile: 'exatas_natureza',
    ankiDeck: 'ENEM::Biologia',
    sub3: 'bio',
    progressionMinutes: 72,
  },
  portugues: {
    id: 'portugues',
    areaId: 'linguagens',
    title: 'Português',
    profile: 'linguagens_humanas',
    ankiDeck: 'ENEM::Portugues',
    sub3: 'por',
    progressionMinutes: 60,
  },
  artes: {
    id: 'artes',
    areaId: 'linguagens',
    title: 'Artes',
    profile: 'linguagens_humanas',
    ankiDeck: 'ENEM::Artes',
    sub3: 'art',
    progressionMinutes: 60,
  },
  historia: {
    id: 'historia',
    areaId: 'humanas',
    title: 'História',
    profile: 'linguagens_humanas',
    ankiDeck: 'ENEM::Historia',
    sub3: 'his',
    progressionMinutes: 60,
  },
  geografia: {
    id: 'geografia',
    areaId: 'humanas',
    title: 'Geografia',
    profile: 'linguagens_humanas',
    ankiDeck: 'ENEM::Geografia',
    sub3: 'geo',
    progressionMinutes: 60,
  },
  filosofia: {
    id: 'filosofia',
    areaId: 'humanas',
    title: 'Filosofia',
    profile: 'linguagens_humanas',
    ankiDeck: 'ENEM::Filosofia',
    sub3: 'fil',
    progressionMinutes: 60,
  },
  sociologia: {
    id: 'sociologia',
    areaId: 'humanas',
    title: 'Sociologia',
    profile: 'linguagens_humanas',
    ankiDeck: 'ENEM::Sociologia',
    sub3: 'soc',
    progressionMinutes: 60,
  },
};

/**
 * Decisão 1 (v1.0): Allowlist científica fechada para a palavra "série" / "séries".
 * Em `enem`, apenas as 4 expressões científicas homologadas (e plurais diretos) são aceitas.
 * Em `ita_ime` e `olimpiada` (`content/especiais/`), estende-se facilmente para séries matemáticas.
 */
const ENEM_SCIENTIFIC_SERIE_ALLOWLIST = [
  'em série',
  'série homóloga',
  'séries homólogas',
  'série triboelétrica',
  'série radioativa',
  'séries radioativas',
] as const;

const ESPECIAIS_SCIENTIFIC_SERIE_ALLOWLIST = [
  ...ENEM_SCIENTIFIC_SERIE_ALLOWLIST,
  'série geométrica',
  'séries geométricas',
  'série numérica',
  'séries numéricas',
  'série harmônica',
  'série telescópica',
  'série de potências',
  'séries de potências',
  'série de Taylor',
  'série de Maclaurin',
  'série de Fourier',
  'série convergente',
  'série divergente',
] as const;

export const SCIENTIFIC_SERIE_ALLOWLIST: Record<TrackKind, readonly string[]> = {
  enem: ENEM_SCIENTIFIC_SERIE_ALLOWLIST,
  ita_ime: ESPECIAIS_SCIENTIFIC_SERIE_ALLOWLIST,
  olimpiada: ESPECIAIS_SCIENTIFIC_SERIE_ALLOWLIST,
};

/* ═══════════════════════════ Primitivas ═══════════════════════════ */

export const IdSchema = z
  .string()
  .min(1)
  .regex(/^[a-z0-9][a-z0-9-_]*$/, 'ID inválido: use apenas a-z, 0-9, "-" e "_"');

export const TopicIdSchema = z
  .string()
  .regex(/^(t\d{2}|tfim)$/, 'topicId deve seguir o padrão "t00", "t01".."t99" ou "tfim"');

export const RelativeAssetPathSchema = z
  .string()
  .min(1)
  .refine(
    (p) => !p.startsWith('/') && !p.includes('\\') && !p.split('/').includes('..'),
    'caminho deve ser relativo com "/" e sem ".."'
  );

export const RelativeSvgPathSchema = RelativeAssetPathSchema.refine(
  (p) => p.endsWith('.svg'),
  'figura deve apontar para um arquivo .svg'
);

export const RelativeJsonPathSchema = RelativeAssetPathSchema.refine(
  (p) => p.endsWith('.json'),
  'referência deve apontar para um arquivo .json'
);

export function buildExpectedLessonId(
  subjectId: EnemSubjectId,
  levelId: LevelSlug,
  topicId: string,
  lessonNumberStr: string
): string {
  const sub3 = ENEM_SUBJECTS_META[subjectId].sub3;
  const levelCode = LEVEL_CODE_MAP[levelId];
  return `${sub3}-${levelCode}-${topicId}-l${lessonNumberStr}`;
}

export const SvgFigureSchema = z
  .object({
    src: RelativeSvgPathSchema,
    alt: z.string().trim().min(15, 'alt descritivo do SVG deve ter no mínimo 15 caracteres'),
    caption: z.string().trim().min(3).optional(),
  })
  .strict();
export type SvgFigure = z.infer<typeof SvgFigureSchema>;

/* ═══════════════════════════ Questões ENEM (A–E) ═══════════════════════════ */

export const EnemOptionsSchema = z
  .object({
    A: z.string().trim().min(1, 'Alternativa A não pode ser vazia'),
    B: z.string().trim().min(1, 'Alternativa B não pode ser vazia'),
    C: z.string().trim().min(1, 'Alternativa C não pode ser vazia'),
    D: z.string().trim().min(1, 'Alternativa D não pode ser vazia'),
    E: z.string().trim().min(1, 'Alternativa E não pode ser vazia'),
  })
  .strict();
export type EnemOptions = z.infer<typeof EnemOptionsSchema>;

export const DistractorTrapKindSchema = z.enum([
  'extrapolacao',
  'reducionismo',
  'contradicao',
  'anacronismo',
  'senso_comum',
  'fuga_ao_comando',
  'erro_conceitual',
]);
export type DistractorTrapKind = z.infer<typeof DistractorTrapKindSchema>;

export const DistractorItemSchema = z
  .object({
    isCorrect: z.boolean(),
    trapKind: DistractorTrapKindSchema.optional(),
    explanation: z.string().trim().min(25, 'Explicação de distrator/gabarito deve ter no mínimo 25 caracteres'),
  })
  .strict();
export type DistractorItem = z.infer<typeof DistractorItemSchema>;

export const QuestionUseSchema = z
  .array(z.enum(['practice', 'quiz']))
  .min(1)
  .max(2)
  .refine((arr) => new Set(arr).size === arr.length, 'use[] não pode conter valores duplicados');

export const MatrixRefSchema = z
  .string()
  .regex(/^(MAT|CNT|LCT|CHT)-C\d+-H\d+$/, 'matrixRef deve seguir o padrão "<MAT|CNT|LCT|CHT>-C<N>-H<M>"');

export const QuestionExatasSchema = z
  .object({
    id: IdSchema,
    stage: z.enum(['fixation', 'enem']),
    use: QuestionUseSchema,
    difficulty: TriDifficultySchema,
    matrixRef: MatrixRefSchema.optional(),
    context: z.string().trim().min(20, 'context deve ter no mínimo 20 caracteres').optional(),
    sourceCitation: z.string().trim().min(5).optional(),
    figure: SvgFigureSchema.optional(),
    command: z.string().trim().min(15, 'command deve ter no mínimo 15 caracteres'),
    options: EnemOptionsSchema,
    answer: OptionLetterSchema,
    resolution: z.string().trim().min(60, 'resolution passo a passo deve ter no mínimo 60 caracteres'),
  })
  .strict()
  .superRefine((q, ctx) => {
    if (q.stage === 'enem' && (!q.context || q.context.trim().length < 20)) {
      ctx.addIssue({
        code: 'custom',
        path: ['context'],
        message: 'Questões com stage "enem" exigem texto-base motivador (context >= 20 chars)',
      });
    }
  });
export type QuestionExatas = z.infer<typeof QuestionExatasSchema>;

export const QuestionHumanasSchema = z
  .object({
    id: IdSchema,
    stage: z.enum(['fixation', 'enem']),
    use: QuestionUseSchema,
    difficulty: TriDifficultySchema,
    matrixRef: MatrixRefSchema.optional(),
    context: z.string().trim().min(20, 'context deve ter no mínimo 20 caracteres'),
    sourceCitation: z.string().trim().min(5).optional(),
    figure: SvgFigureSchema.optional(),
    command: z.string().trim().min(15, 'command deve ter no mínimo 15 caracteres'),
    options: EnemOptionsSchema,
    answer: OptionLetterSchema,
    resolutionSummary: z.string().trim().min(40, 'resolutionSummary deve ter no mínimo 40 caracteres'),
    distractorAnalysis: z
      .object({
        A: DistractorItemSchema,
        B: DistractorItemSchema,
        C: DistractorItemSchema,
        D: DistractorItemSchema,
        E: DistractorItemSchema,
      })
      .strict(),
  })
  .strict()
  .superRefine((q, ctx) => {
    for (const letter of OPTION_LETTERS) {
      const item = q.distractorAnalysis[letter];
      if (letter === q.answer) {
        if (!item.isCorrect) {
          ctx.addIssue({
            code: 'custom',
            path: ['distractorAnalysis', letter, 'isCorrect'],
            message: `A alternativa gabarito (${letter}) deve ter isCorrect: true em distractorAnalysis`,
          });
        }
        if (item.trapKind !== undefined) {
          ctx.addIssue({
            code: 'custom',
            path: ['distractorAnalysis', letter, 'trapKind'],
            message: `A alternativa correta (${letter}) não pode receber trapKind`,
          });
        }
      } else {
        if (item.isCorrect) {
          ctx.addIssue({
            code: 'custom',
            path: ['distractorAnalysis', letter, 'isCorrect'],
            message: `O distrator (${letter}) deve ter isCorrect: false porque o gabarito é ${q.answer}`,
          });
        }
        if (!item.trapKind) {
          ctx.addIssue({
            code: 'custom',
            path: ['distractorAnalysis', letter, 'trapKind'],
            message: `O distrator (${letter}) exige classificação obrigatória de trapKind`,
          });
        }
      }
    }
  });
export type QuestionHumanas = z.infer<typeof QuestionHumanasSchema>;

/* ═══════════════════════════ Cartões Anki ENEM ═══════════════════════════ */

export const AnkiCardKindSchema = z.enum(['formula', 'definicao', 'marco', 'relacao', 'pegadinha']);
export type AnkiCardKind = z.infer<typeof AnkiCardKindSchema>;

export const AnkiCardEnemSchema = z
  .object({
    id: IdSchema,
    kind: AnkiCardKindSchema,
    front: z.string().trim().min(5, 'Frente do cartão Anki deve ter no mínimo 5 caracteres'),
    back: z.string().trim().min(3, 'Verso do cartão Anki deve ter no mínimo 3 caracteres'),
    tags: z.array(z.string().trim().min(1)).optional(),
  })
  .strict();
export type AnkiCardEnem = z.infer<typeof AnkiCardEnemSchema>;

/* ═══════════════════════════ Lições (2 Perfis) ═══════════════════════════ */

const BaseLessonFields = {
  schemaVersion: z.literal(SCHEMA_VERSION_ENEM).optional(),
  id: IdSchema,
  subjectId: EnemSubjectIdSchema,
  levelId: LevelSlugSchema,
  topicId: TopicIdSchema,
  kind: LessonKindSchema,
  title: z.string().trim().min(4),
  subtitle: z.string().trim().min(8),
  estimatedMinutes: z.number().int().min(3).max(45),
  pomodoros: z.union([z.literal(1), z.literal(2)]),
  learningGoals: z.array(z.string().trim().min(10)).min(2).max(4),
  prerequisites: z.array(IdSchema).optional(),
  ankiCards: z.array(AnkiCardEnemSchema),
};

export const TheoryBlockSchema = z.discriminatedUnion('type', [
  z
    .object({
      type: z.literal('concept'),
      title: z.string().trim().min(3),
      intuition: z.string().trim().min(20),
      formalDefinition: z.string().trim().min(20),
      figure: SvgFigureSchema.optional(),
    })
    .strict(),
  z
    .object({
      type: z.literal('equation'),
      title: z.string().trim().min(3),
      latex: z.string().trim().min(1),
      variables: z
        .array(
          z
            .object({
              symbol: z.string().trim().min(1),
              meaning: z.string().trim().min(2),
              unitSI: z.string().trim().min(1),
            })
            .strict()
        )
        .min(1),
      proportionality: z.string().trim().min(15),
      conditions: z.string().trim().min(10),
    })
    .strict(),
  z
    .object({
      type: z.literal('mechanism'),
      title: z.string().trim().min(3),
      steps: z.array(z.string().trim().min(8)).min(2),
      summary: z.string().trim().min(15),
      figure: SvgFigureSchema.optional(),
    })
    .strict(),
  z
    .object({
      type: z.literal('decisionRule'),
      scenario: z.string().trim().min(10),
      rule: z.string().trim().min(10),
    })
    .strict(),
]);

export const WorkedExampleSchema = z
  .object({
    id: IdSchema,
    title: z.string().trim().min(4),
    statement: z.string().trim().min(20),
    figure: SvgFigureSchema.optional(),
    extractedData: z.array(z.string().trim().min(3)).min(1),
    strategy: z.string().trim().min(15),
    steps: z
      .array(
        z
          .object({
            reasoning: z.string().trim().min(8),
            expression: z.string().trim().min(1),
          })
          .strict()
      )
      .min(2),
    sanityCheck: z.string().trim().min(10),
    conclusion: z.string().trim().min(5),
  })
  .strict();

export const EnemTrapSchema = z
  .object({
    id: IdSchema,
    title: z.string().trim().min(4),
    mistake: z.string().trim().min(15),
    fix: z.string().trim().min(15),
  })
  .strict();

export const LessonExatasNaturezaSchema = z
  .object({
    ...BaseLessonFields,
    profile: z.literal('exatas_natureza'),
    theory: z
      .object({
        hook: z.string().trim().min(20),
        blocks: z.array(TheoryBlockSchema).min(1).max(5),
      })
      .strict(),
    workedExamples: z.array(WorkedExampleSchema),
    enemTraps: z.array(EnemTrapSchema),
    fixationExercises: z.array(QuestionExatasSchema),
    enemQuestions: z.array(QuestionExatasSchema),
  })
  .strict()
  .superRefine((lesson, ctx) => {
    const expectedProfile = ENEM_SUBJECTS_META[lesson.subjectId].profile;
    if (expectedProfile !== 'exatas_natureza') {
      ctx.addIssue({
        code: 'custom',
        path: ['profile'],
        message: `A matéria "${lesson.subjectId}" exige o perfil "${expectedProfile}", não "exatas_natureza"`,
      });
    }

    for (let i = 0; i < lesson.fixationExercises.length; i++) {
      if (lesson.fixationExercises[i].stage !== 'fixation') {
        ctx.addIssue({
          code: 'custom',
          path: ['fixationExercises', i, 'stage'],
          message: 'Exercícios em fixationExercises devem ter stage: "fixation"',
        });
      }
    }
    for (let i = 0; i < lesson.enemQuestions.length; i++) {
      if (lesson.enemQuestions[i].stage !== 'enem') {
        ctx.addIssue({
          code: 'custom',
          path: ['enemQuestions', i, 'stage'],
          message: 'Questões em enemQuestions devem ter stage: "enem"',
        });
      }
    }

    if (lesson.kind === 'orientation') {
      if (lesson.topicId !== 't00' && lesson.topicId !== 'tfim') {
        ctx.addIssue({
          code: 'custom',
          path: ['topicId'],
          message: 'Lições de orientação só podem pertencer aos tópicos "t00" ou "tfim"',
        });
      }
      if (lesson.estimatedMinutes > 10 || lesson.pomodoros !== 1) {
        ctx.addIssue({
          code: 'custom',
          path: ['estimatedMinutes'],
          message: 'Lições de orientação devem ter estimatedMinutes <= 10 e pomodoros === 1',
        });
      }
      if (lesson.ankiCards.length !== 0) {
        ctx.addIssue({
          code: 'custom',
          path: ['ankiCards'],
          message: 'Lições de orientação devem ter exatamente 0 cartões Anki (ankiCards: [])',
        });
      }
      const allQs = [...lesson.fixationExercises, ...lesson.enemQuestions];
      if (allQs.length < 2 || allQs.length > 4) {
        ctx.addIssue({
          code: 'custom',
          path: ['fixationExercises'],
          message: `Lições de orientação exigem de 2 a 4 questões no total (encontradas: ${allQs.length})`,
        });
      }
      for (const q of allQs) {
        if (q.use.includes('quiz')) {
          ctx.addIssue({
            code: 'custom',
            path: ['fixationExercises'],
            message: `Questão "${q.id}" em lição de orientação só pode ter use: ["practice"] (proibido "quiz")`,
          });
        }
      }
    } else {
      if (lesson.topicId === 't00' || lesson.topicId === 'tfim') {
        ctx.addIssue({
          code: 'custom',
          path: ['kind'],
          message: `Tópico "${lesson.topicId}" é reservado para kind: "orientation"`,
        });
      }
      if (lesson.estimatedMinutes < 15) {
        ctx.addIssue({
          code: 'custom',
          path: ['estimatedMinutes'],
          message: 'Lições de estudo exigem estimatedMinutes entre 15 e 45',
        });
      }
      if (lesson.theory.blocks.length > 4) {
        ctx.addIssue({
          code: 'custom',
          path: ['theory', 'blocks'],
          message: 'Teto de carga cognitiva: máximo de 4 blocos conceituais por lição de estudo',
        });
      }
      if (lesson.workedExamples.length < 2) {
        ctx.addIssue({
          code: 'custom',
          path: ['workedExamples'],
          message: 'Lições de estudo exatas_natureza exigem no mínimo 2 exemplos resolvidos (workedExamples)',
        });
      }
      if (lesson.enemTraps.length < 2) {
        ctx.addIssue({
          code: 'custom',
          path: ['enemTraps'],
          message: 'Lições de estudo exatas_natureza exigem no mínimo 2 pegadinhas clássicas (enemTraps)',
        });
      }
      if (lesson.fixationExercises.length < 3 || lesson.fixationExercises.length > 5) {
        ctx.addIssue({
          code: 'custom',
          path: ['fixationExercises'],
          message: `Lições de estudo exigem de 3 a 5 exercícios de fixação (encontrados: ${lesson.fixationExercises.length})`,
        });
      }
      if (lesson.enemQuestions.length < 4 || lesson.enemQuestions.length > 6) {
        ctx.addIssue({
          code: 'custom',
          path: ['enemQuestions'],
          message: `Lições de estudo exigem de 4 a 6 questões formato ENEM (encontradas: ${lesson.enemQuestions.length})`,
        });
      }
      const hasQuiz = [...lesson.fixationExercises, ...lesson.enemQuestions].some((q) => q.use.includes('quiz'));
      if (!hasQuiz) {
        ctx.addIssue({
          code: 'custom',
          path: ['enemQuestions'],
          message: 'Lições de estudo devem fornecer questões com "quiz" em use[] para o Desafio do Tópico',
        });
      }
    }
  });
export type LessonExatasNatureza = z.infer<typeof LessonExatasNaturezaSchema>;

export const RelationMapSchema = z
  .discriminatedUnion('mode', [
    z
      .object({
        mode: z.literal('cause_consequence'),
        title: z.string().trim().min(4),
        antecedents: z.array(z.string().trim().min(8)).min(1),
        centralProcess: z.string().trim().min(15),
        consequences: z.array(z.string().trim().min(8)).min(1),
        continuitiesToday: z.string().trim().min(15),
      })
      .strict(),
    z
      .object({
        mode: z.literal('comparison'),
        title: z.string().trim().min(4),
        items: z.array(z.string().trim().min(2)).min(2).max(4),
        rows: z
          .array(
            z
              .object({
                criterion: z.string().trim().min(3),
                values: z.array(z.string().trim().min(3)).min(2).max(4),
              })
              .strict()
          )
          .min(2),
      })
      .strict(),
  ])
  .superRefine((rm, ctx) => {
    if (rm.mode === 'comparison') {
      rm.rows.forEach((row, idx) => {
        if (row.values.length !== rm.items.length) {
          ctx.addIssue({
            code: 'custom',
            path: ['rows', idx, 'values'],
            message: `Linha "${row.criterion}" possui ${row.values.length} valores, mas items tem ${rm.items.length} colunas`,
          });
        }
      });
    }
  });

export const SourceAnalysisSchema = z
  .object({
    id: IdSchema,
    title: z.string().trim().min(4),
    sourceText: z.string().trim().min(25),
    citation: z.string().trim().min(8),
    figure: SvgFigureSchema.optional(),
    contextClues: z.array(z.string().trim().min(8)).min(1),
    guidedReading: z
      .object({
        voiceAndContext: z.string().trim().min(15),
        centralThesis: z.string().trim().min(15),
        conceptLink: z.string().trim().min(15),
      })
      .strict(),
  })
  .strict();

export const LessonLinguagensHumanasSchema = z
  .object({
    ...BaseLessonFields,
    profile: z.literal('linguagens_humanas'),
    coreConcepts: z
      .object({
        contextFrame: z.string().trim().min(20),
        concepts: z
          .array(
            z
              .object({
                title: z.string().trim().min(3),
                explanation: z.string().trim().min(20),
                keyTerms: z
                  .array(
                    z
                      .object({
                        term: z.string().trim().min(2),
                        definition: z.string().trim().min(10),
                      })
                      .strict()
                  )
                  .min(1),
              })
              .strict()
          )
          .min(1)
          .max(5),
        enemAngle: z.string().trim().min(20),
      })
      .strict(),
    relationMap: RelationMapSchema,
    sourceAnalyses: z.array(SourceAnalysisSchema),
    enemQuestions: z.array(QuestionHumanasSchema),
  })
  .strict()
  .superRefine((lesson, ctx) => {
    const expectedProfile = ENEM_SUBJECTS_META[lesson.subjectId].profile;
    if (expectedProfile !== 'linguagens_humanas') {
      ctx.addIssue({
        code: 'custom',
        path: ['profile'],
        message: `A matéria "${lesson.subjectId}" exige o perfil "${expectedProfile}", não "linguagens_humanas"`,
      });
    }

    if (lesson.kind === 'orientation') {
      if (lesson.topicId !== 't00' && lesson.topicId !== 'tfim') {
        ctx.addIssue({
          code: 'custom',
          path: ['topicId'],
          message: 'Lições de orientação só podem pertencer aos tópicos "t00" ou "tfim"',
        });
      }
      if (lesson.estimatedMinutes > 10 || lesson.pomodoros !== 1) {
        ctx.addIssue({
          code: 'custom',
          path: ['estimatedMinutes'],
          message: 'Lições de orientação devem ter estimatedMinutes <= 10 e pomodoros === 1',
        });
      }
      if (lesson.ankiCards.length !== 0) {
        ctx.addIssue({
          code: 'custom',
          path: ['ankiCards'],
          message: 'Lições de orientação devem ter exatamente 0 cartões Anki (ankiCards: [])',
        });
      }
      if (lesson.enemQuestions.length < 2 || lesson.enemQuestions.length > 4) {
        ctx.addIssue({
          code: 'custom',
          path: ['enemQuestions'],
          message: `Lições de orientação exigem de 2 a 4 questões (encontradas: ${lesson.enemQuestions.length})`,
        });
      }
      for (const q of lesson.enemQuestions) {
        if (q.use.includes('quiz')) {
          ctx.addIssue({
            code: 'custom',
            path: ['enemQuestions'],
            message: `Questão "${q.id}" em lição de orientação só pode ter use: ["practice"] (proibido "quiz")`,
          });
        }
      }
    } else {
      if (lesson.topicId === 't00' || lesson.topicId === 'tfim') {
        ctx.addIssue({
          code: 'custom',
          path: ['kind'],
          message: `Tópico "${lesson.topicId}" é reservado para kind: "orientation"`,
        });
      }
      if (lesson.estimatedMinutes < 15) {
        ctx.addIssue({
          code: 'custom',
          path: ['estimatedMinutes'],
          message: 'Lições de estudo exigem estimatedMinutes entre 15 e 45',
        });
      }
      if (lesson.coreConcepts.concepts.length > 4) {
        ctx.addIssue({
          code: 'custom',
          path: ['coreConcepts', 'concepts'],
          message: 'Teto de carga cognitiva: máximo de 4 eixos conceituais por lição de estudo',
        });
      }
      if (lesson.sourceAnalyses.length < 1 || lesson.sourceAnalyses.length > 2) {
        ctx.addIssue({
          code: 'custom',
          path: ['sourceAnalyses'],
          message: `Lições de estudo linguagens_humanas exigem de 1 a 2 análises de fonte (encontradas: ${lesson.sourceAnalyses.length})`,
        });
      }
      if (lesson.enemQuestions.length < 6 || lesson.enemQuestions.length > 8) {
        ctx.addIssue({
          code: 'custom',
          path: ['enemQuestions'],
          message: `Lições de estudo linguagens_humanas exigem de 6 a 8 questões A–E (encontradas: ${lesson.enemQuestions.length})`,
        });
      }
      const hasQuiz = lesson.enemQuestions.some((q) => q.use.includes('quiz'));
      if (!hasQuiz) {
        ctx.addIssue({
          code: 'custom',
          path: ['enemQuestions'],
          message: 'Lições de estudo devem fornecer questões com "quiz" em use[] para o Desafio do Tópico',
        });
      }
    }
  });
export type LessonLinguagensHumanas = z.infer<typeof LessonLinguagensHumanasSchema>;

export const EnemLessonSchema = z.union([LessonExatasNaturezaSchema, LessonLinguagensHumanasSchema]);
export type EnemLesson = z.infer<typeof EnemLessonSchema>;

/* ═══════════════════════════ Manifesto de Matéria (`subject.json`) ═══════════════════════════ */

export const TopicChallengeConfigSchema = z
  .object({
    questionCount: z.literal(10),
    passPercent: z.literal(70),
  })
  .strict();

export const LessonIndexEntrySchema = z
  .object({
    id: IdSchema,
    title: z.string().trim().min(4),
    kind: LessonKindSchema,
    estimatedMinutes: z.number().int().min(3).max(45),
    file: RelativeJsonPathSchema,
  })
  .strict();

export const TopicIndexSchema = z
  .object({
    id: TopicIdSchema,
    kind: LessonKindSchema,
    title: z.string().trim().min(3),
    summary: z.string().trim().min(10),
    lessons: z.array(LessonIndexEntrySchema),
    challenge: TopicChallengeConfigSchema.optional(),
  })
  .strict()
  .superRefine((topic, ctx) => {
    if (topic.kind === 'orientation') {
      if (topic.id !== 't00' && topic.id !== 'tfim') {
        ctx.addIssue({
          code: 'custom',
          path: ['id'],
          message: 'Tópico de orientação deve usar id "t00" ou "tfim"',
        });
      }
      if (topic.challenge !== undefined) {
        ctx.addIssue({
          code: 'custom',
          path: ['challenge'],
          message: 'Tópico de orientação não pode ter Desafio do Tópico (challenge)',
        });
      }
      if (topic.lessons.length > 2) {
        ctx.addIssue({
          code: 'custom',
          path: ['lessons'],
          message: 'Tópico de orientação aceita no máximo 2 lições',
        });
      }
    } else {
      if (topic.id === 't00' || topic.id === 'tfim') {
        ctx.addIssue({
          code: 'custom',
          path: ['id'],
          message: `ID "${topic.id}" é exclusivo de tópico de orientação`,
        });
      }
      if (!topic.challenge) {
        ctx.addIssue({
          code: 'custom',
          path: ['challenge'],
          message: 'Tópico de estudo exige configuração de Desafio do Tópico (challenge: { questionCount: 10, passPercent: 70 })',
        });
      }
    }
  });

export const ProgressionExamIndexSchema = z
  .object({
    id: IdSchema,
    title: z.string().trim().min(5),
    file: RelativeJsonPathSchema,
    questionCount: z.literal(24),
    timeLimitMinutes: z.union([z.literal(72), z.literal(60)]),
    passPercent: z.literal(70),
    minEasyPercent: z.literal(80),
  })
  .strict();

export const LevelIndexSchema = z
  .object({
    id: LevelSlugSchema,
    title: z.string().trim().min(5),
    summary: z.string().trim().min(15),
    unlockRequires: z.array(z.string().min(3)).optional(),
    topics: z.array(TopicIndexSchema).min(3),
    progressionExam: ProgressionExamIndexSchema.optional(),
  })
  .strict()
  .superRefine((level, ctx) => {
    const studyTopics = level.topics.filter((t) => t.kind === 'study');
    if (studyTopics.length < 3 || studyTopics.length > 10) {
      ctx.addIssue({
        code: 'custom',
        path: ['topics'],
        message: `Cada Nível deve ter entre 3 e 10 Tópicos de estudo (encontrados: ${studyTopics.length})`,
      });
    }
  });

export const SubjectManifestSchema = z
  .object({
    schemaVersion: z.literal(SCHEMA_VERSION_ENEM),
    subjectId: EnemSubjectIdSchema,
    areaId: EnemAreaIdSchema,
    title: z.string().trim().min(3),
    profile: LessonProfileSchema,
    ankiDeck: z.string().regex(/^ENEM::[A-Za-z]+$/),
    levels: z.array(LevelIndexSchema).length(3, 'Decisão 3 (v1.0): Toda matéria deve declarar exatamente os 3 Níveis'),
  })
  .strict()
  .superRefine((subj, ctx) => {
    const meta = ENEM_SUBJECTS_META[subj.subjectId];
    if (subj.areaId !== meta.areaId) {
      ctx.addIssue({
        code: 'custom',
        path: ['areaId'],
        message: `areaId incorreto para "${subj.subjectId}": esperado "${meta.areaId}"`,
      });
    }
    if (subj.profile !== meta.profile) {
      ctx.addIssue({
        code: 'custom',
        path: ['profile'],
        message: `profile incorreto para "${subj.subjectId}": esperado "${meta.profile}"`,
      });
    }
    if (subj.ankiDeck !== meta.ankiDeck) {
      ctx.addIssue({
        code: 'custom',
        path: ['ankiDeck'],
        message: `ankiDeck incorreto para "${subj.subjectId}": esperado "${meta.ankiDeck}"`,
      });
    }
    LEVEL_ORDER.forEach((expectedSlug, idx) => {
      if (subj.levels[idx]?.id !== expectedSlug) {
        ctx.addIssue({
          code: 'custom',
          path: ['levels', idx, 'id'],
          message: `Ordem obrigatória dos 3 Níveis: esperado "${expectedSlug}" na posição ${idx}`,
        });
      }
      const exam = subj.levels[idx]?.progressionExam;
      if (exam && exam.timeLimitMinutes !== meta.progressionMinutes) {
        ctx.addIssue({
          code: 'custom',
          path: ['levels', idx, 'progressionExam', 'timeLimitMinutes'],
          message: `Exame de Progressão de "${subj.subjectId}" exige ${meta.progressionMinutes} minutos`,
        });
      }
    });
  });
export type SubjectManifest = z.infer<typeof SubjectManifestSchema>;

/* ═══════════════════════════ Exame de Progressão e Simulado de Área ═══════════════════════════ */

const ProgressionScoringSchema = z
  .object({
    passPercent: z.literal(70),
    minEasyPercent: z.literal(80),
    strataMix: z
      .object({
        facil: z.literal(0.4),
        medio: z.literal(0.4),
        dificil: z.literal(0.2),
      })
      .strict(),
  })
  .strict();

export const ProgressionExamSchema = z
  .discriminatedUnion('profile', [
    z
      .object({
        schemaVersion: z.literal(SCHEMA_VERSION_ENEM),
        id: IdSchema,
        kind: z.literal('progression'),
        subjectId: EnemSubjectIdSchema,
        levelId: LevelSlugSchema,
        profile: z.literal('exatas_natureza'),
        title: z.string().trim().min(5),
        instructions: z.string().trim().min(20),
        drawCount: z.literal(24),
        timeLimitMinutes: z.literal(72),
        scoring: ProgressionScoringSchema,
        questionPool: z.array(QuestionExatasSchema).min(24),
      })
      .strict(),
    z
      .object({
        schemaVersion: z.literal(SCHEMA_VERSION_ENEM),
        id: IdSchema,
        kind: z.literal('progression'),
        subjectId: EnemSubjectIdSchema,
        levelId: LevelSlugSchema,
        profile: z.literal('linguagens_humanas'),
        title: z.string().trim().min(5),
        instructions: z.string().trim().min(20),
        drawCount: z.literal(24),
        timeLimitMinutes: z.literal(60),
        scoring: ProgressionScoringSchema,
        questionPool: z.array(QuestionHumanasSchema).min(24),
      })
      .strict(),
  ])
  .superRefine((exam, ctx) => {
    const meta = ENEM_SUBJECTS_META[exam.subjectId];
    if (exam.profile !== meta.profile) {
      ctx.addIssue({
        code: 'custom',
        path: ['profile'],
        message: `Exame de Progressão de "${exam.subjectId}" exige profile "${meta.profile}"`,
      });
    }
    const counts = { facil: 0, medio: 0, dificil: 0 };
    for (const q of exam.questionPool) {
      counts[q.difficulty]++;
    }
    if (counts.facil < 10 || counts.medio < 9 || counts.dificil < 4) {
      ctx.addIssue({
        code: 'custom',
        path: ['questionPool'],
        message: `Banco do Exame de Progressão insuficiente por estrato TRI (mínimo 10 facil, 9 medio, 4 dificil; atual: facil=${counts.facil}, medio=${counts.medio}, dificil=${counts.dificil})`,
      });
    }
  });
export type ProgressionExam = z.infer<typeof ProgressionExamSchema>;

export const MockQuestionExatasSchema = z
  .object({
    subjectId: z.enum(['matematica', 'fisica', 'quimica', 'biologia']),
    question: QuestionExatasSchema,
  })
  .strict();

export const MockQuestionHumanasSchema = z
  .object({
    subjectId: z.enum(['portugues', 'artes', 'historia', 'geografia', 'filosofia', 'sociologia']),
    question: QuestionHumanasSchema,
  })
  .strict();

export const AreaMockExamSchema = z
  .object({
    schemaVersion: z.literal(SCHEMA_VERSION_ENEM),
    id: IdSchema,
    kind: z.literal('mock'),
    areaId: EnemAreaIdSchema,
    title: z.string().trim().min(5),
    instructions: z.string().trim().min(20),
    shuffle: z.literal(false),
    questionCount: z.literal(45),
    timeLimitMinutes: z.number().int(),
    questions: z.array(z.union([MockQuestionExatasSchema, MockQuestionHumanasSchema])).length(45),
  })
  .strict()
  .superRefine((mock, ctx) => {
    const areaMeta = ENEM_AREAS_META[mock.areaId];
    if (mock.timeLimitMinutes !== areaMeta.recommendedMinutes) {
      ctx.addIssue({
        code: 'custom',
        path: ['timeLimitMinutes'],
        message: `Simulado da área "${mock.areaId}" exige timeLimitMinutes === ${areaMeta.recommendedMinutes}`,
      });
    }
    const allowedSubjects = new Set<string>(areaMeta.subjects);
    mock.questions.forEach((entry, idx) => {
      if (!allowedSubjects.has(entry.subjectId)) {
        ctx.addIssue({
          code: 'custom',
          path: ['questions', idx, 'subjectId'],
          message: `Matéria "${entry.subjectId}" não pertence ao Simulado da área "${mock.areaId}" (permitidas: ${areaMeta.subjects.join(', ')})`,
        });
      }
      if (entry.question.stage !== 'enem') {
        ctx.addIssue({
          code: 'custom',
          path: ['questions', idx, 'question', 'stage'],
          message: 'Todas as 45 questões de um Simulado de Área devem ter stage: "enem"',
        });
      }
    });
  });
export type AreaMockExam = z.infer<typeof AreaMockExamSchema>;

/* ═══════════════════════════ Manifesto Mestre (`content/enem/manifest.json`) ═══════════════════════════ */

export const EnemManifestSchema = z
  .object({
    schemaVersion: z.literal(SCHEMA_VERSION_ENEM),
    trackKind: TrackKindSchema,
    title: z.string().trim().min(5),
    description: z.string().trim().min(15),
    pedagogy: z
      .object({
        maxConceptsPerLesson: z.literal(4),
        minAnkiCardsPerStudyLesson: z.literal(4),
        maxAnkiCardsPerStudyLesson: z.literal(10),
        maxNewCardsPerDay: z.literal(20),
        defaultPomodoroMinutes: z.literal(25),
        defaultBreakMinutes: z.literal(5),
      })
      .strict(),
    areas: z
      .array(
        z
          .object({
            id: EnemAreaIdSchema,
            title: z.string().trim().min(5),
            officialExamQuestions: z.literal(45),
            recommendedMinutes: z.number().int().positive(),
            subjects: z.array(EnemSubjectIdSchema).min(1),
          })
          .strict()
      )
      .length(4),
    subjects: z
      .array(
        z
          .object({
            id: EnemSubjectIdSchema,
            areaId: EnemAreaIdSchema,
            title: z.string().trim().min(3),
            profile: LessonProfileSchema,
            ankiDeck: z.string().regex(/^ENEM::[A-Za-z]+$/),
            status: z.enum(['published', 'em_breve']),
            subjectPath: RelativeJsonPathSchema.optional(),
          })
          .strict()
      )
      .length(10),
    mockExams: z.array(
      z
        .object({
          id: IdSchema,
          areaId: EnemAreaIdSchema,
          title: z.string().trim().min(5),
          file: RelativeJsonPathSchema,
          questionCount: z.literal(45),
          timeLimitMinutes: z.number().int().positive(),
        })
        .strict()
    ),
  })
  .strict()
  .superRefine((manifest, ctx) => {
    const seenSubjects = new Set<string>();
    manifest.subjects.forEach((s, idx) => {
      if (seenSubjects.has(s.id)) {
        ctx.addIssue({
          code: 'custom',
          path: ['subjects', idx, 'id'],
          message: `Matéria duplicada no manifesto: "${s.id}"`,
        });
      }
      seenSubjects.add(s.id);
      const meta = ENEM_SUBJECTS_META[s.id];
      if (s.areaId !== meta.areaId || s.profile !== meta.profile || s.ankiDeck !== meta.ankiDeck) {
        ctx.addIssue({
          code: 'custom',
          path: ['subjects', idx],
          message: `Metadados divergentes da tabela canônica para "${s.id}"`,
        });
      }
      if (s.status === 'published' && !s.subjectPath) {
        ctx.addIssue({
          code: 'custom',
          path: ['subjects', idx, 'subjectPath'],
          message: `Matéria publicada "${s.id}" exige subjectPath (ex.: "${s.id}/subject.json")`,
        });
      }
      if (s.status === 'em_breve' && s.subjectPath) {
        ctx.addIssue({
          code: 'custom',
          path: ['subjects', idx, 'subjectPath'],
          message: `Regra "Em breve" real: matéria "${s.id}" com status "em_breve" não deve apontar subjectPath`,
        });
      }
    });
  });
export type EnemManifest = z.infer<typeof EnemManifestSchema>;
