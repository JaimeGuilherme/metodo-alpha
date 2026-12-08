/**
 * Validador Estrito da Vertical ENEM — Método Alpha (`tools/validate-enem.ts`)
 *
 * Uso:
 *   npx tsx tools/validate-enem.ts --strict
 *   npx tsx tools/validate-enem.ts --strict --subject matematica
 *   npx tsx tools/validate-enem.ts --strict --root <caminho>
 *   npx tsx tools/validate-enem.ts --strict --self-test
 *
 * Aplica as 8 camadas bloqueantes definidas em `docs/ARQUITETURA-ENEM.md` v1.0:
 *   1. Integridade de Manifesto, IDs e Arquivos (zero JSON órfão, zero ponteiro quebrado)
 *   2. Conformidade de Perfil, Orientação e Carga Cognitiva (Zod 4)
 *   3. Validador Real de LaTeX via KaTeX (`katex.renderToString`, `strict: "error"`, cifrão `R\$`)
 *   4. Regras Estritas de Questões ENEM (5 opções A–E distintas, sem placeholders/tabelas MD, distratores, balanceamento)
 *   5. Proibição Absoluta de Palavras Banidas + Allowlist Científica Fechada para "série"
 *   6. Qualidade do Anki (front <= 160, back <= 280, <= 3 linhas, sem duplicatas, pré-compilação MathJax)
 *   7. Auditoria de Mídia e SVG (zero raster/áudio/vídeo, SVG <= 5 KB em --strict / <= 8 KB máx, viewBox, Dark Mode)
 *   8. Ineditismo entre Lições/Exames de Progressão e Simulados de Área (IDs e fingerprints normalizados)
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import katexNamespace from 'katex';
import {
  AreaMockExamSchema,
  buildExpectedLessonId,
  ENEM_AREAS_META,
  ENEM_SUBJECTS_META,
  EnemManifestSchema,
  EnemSubjectIdSchema,
  LessonExatasNaturezaSchema,
  LessonLinguagensHumanasSchema,
  OPTION_LETTERS,
  ProgressionExamSchema,
  SCIENTIFIC_SERIE_ALLOWLIST,
  SubjectManifestSchema,
  type AreaMockExam,
  type AnkiCardEnem,
  type EnemManifest,
  type EnemSubjectId,
  type OptionLetter,
  type ProgressionExam,
  type QuestionExatas,
  type QuestionHumanas,
  type SubjectManifest,
  type SvgFigure,
  type TrackKind,
} from '../docs/schemas/enem-pack.ts';

const renderKatex: (
  tex: string,
  options: { displayMode?: boolean; throwOnError?: boolean; strict?: 'error' | 'warn' | 'ignore' }
) => string =
  typeof (katexNamespace as unknown as { renderToString?: unknown }).renderToString === 'function'
    ? (katexNamespace as unknown as { renderToString: typeof katexNamespace.renderToString }).renderToString
    : (katexNamespace as unknown as { default: { renderToString: typeof katexNamespace.renderToString } }).default
        .renderToString;

/* ═══════════════════════════ Tipos de Diagnóstico ═══════════════════════════ */

export type ValidationLayer = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8;
export type IssueSeverity = 'error' | 'warning';

export interface ValidationIssue {
  severity: IssueSeverity;
  layer: ValidationLayer;
  code: string;
  file: string;
  jsonPath?: string;
  message: string;
}

export interface ValidationStats {
  publishedSubjects: number;
  emBreveSubjects: number;
  lessonsChecked: number;
  progressionExamsChecked: number;
  mockExamsChecked: number;
  questionsChecked: number;
  ankiCardsChecked: number;
  latexExpressionsCompiled: number;
  svgsChecked: number;
}

export interface ValidationResult {
  ok: boolean;
  strict: boolean;
  errors: ValidationIssue[];
  warnings: ValidationIssue[];
  stats: ValidationStats;
}

export interface ValidateOptions {
  strict?: boolean;
  subjectFilter?: EnemSubjectId;
}

/* ═══════════════════════════ Constantes das Regras ═══════════════════════════ */

const FORBIDDEN_MEDIA_EXTENSIONS = new Set([
  '.png',
  '.jpg',
  '.jpeg',
  '.webp',
  '.gif',
  '.bmp',
  '.ico',
  '.tiff',
  '.avif',
  '.mp4',
  '.webm',
  '.mkv',
  '.avi',
  '.mov',
  '.mp3',
  '.wav',
  '.ogg',
  '.m4a',
  '.flac',
  '.pdf',
]);

const SVG_SOFT_LIMIT_BYTES = 5 * 1024; // 5 KB (bloqueia em --strict)
const SVG_HARD_LIMIT_BYTES = 8 * 1024; // 8 KB (erro fatal sempre)

const ANKI_FRONT_MAX_CLEAN_CHARS = 160;
const ANKI_BACK_MAX_CLEAN_CHARS = 280;
const ANKI_BACK_MAX_LINES = 3;

const NON_PROSE_JSON_KEYS = new Set([
  'schemaVersion',
  'id',
  'subjectId',
  'areaId',
  'levelId',
  'topicId',
  'profile',
  'kind',
  'type',
  'mode',
  'stage',
  'difficulty',
  'matrixRef',
  'answer',
  'src',
  'file',
  'subjectPath',
  'ankiDeck',
  'status',
  'trackKind',
  'trapKind',
  'tags',
  'prerequisites',
  'unlockRequires',
  'use',
  'latex',
  'symbol',
  'unitSI',
]);

const BANNED_CORE_WORDS_REGEX = /(?<![\p{L}\p{N}_])(minicursos?|cursos?|videoaulas?|aulas?)(?![\p{L}\p{N}_])/giu;

const PASSIVE_TEACHING_REGEX =
  /(?<![\p{L}\p{N}_])(assista(?:\s+a[os]?)?|assistir\s+ao\s+v[ií]deo|no\s+v[ií]deo|neste\s+v[ií]deo|professor\s+tira-d[uú]vidas|tira-d[uú]vidas|fale\s+com\s+o\s+tutor|pergunte\s+ao\s+tutor|nosso\s+tutor)(?![\p{L}\p{N}_])/giu;

const BANNED_SERIE_REGEX = /(?<![\p{L}\p{N}_])s[eé]ries?(?![\p{L}\p{N}_])/giu;

const SCHOOL_LANGUAGE_REGEX =
  /(?<![\p{L}\p{N}_])(ensino\s+fundamental|ensino\s+m[eé]dio|fundamental\s+(?:I{1,2}|[12])|[1-9]\s*(?:º|°|ª)\s*ano|escolas?|escolar(?:es)?|col[eé]gios?)(?![\p{L}\p{N}_])/giu;

const UPPERCASE_CODE_PLACEHOLDER_REGEX = /(?<![\p{L}\p{N}_])(?:TODO|FIXME|TBD|XXX)(?![\p{L}\p{N}_])|(?<![\p{L}\p{N}_])(?:todo|fixme|tbd)\s*:/u;

const PROSE_PLACEHOLDER_REGEX =
  /(?<![\p{L}\p{N}_])(em\s+breve|a\s+preencher|ver\s+texto|inserir\s+resolu[cç][aã]o|lorem\s+ipsum)(?![\p{L}\p{N}_])/iu;

function findPlaceholderMatch(text: string): string | null {
  const m1 = text.match(UPPERCASE_CODE_PLACEHOLDER_REGEX);
  if (m1) return m1[0];
  const m2 = text.match(PROSE_PLACEHOLDER_REGEX);
  if (m2) return m2[0];
  return null;
}

const MARKDOWN_TABLE_SEPARATOR_REGEX = /^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$/m;

/* ═══════════════════════════ Utilitários ═══════════════════════════ */

function toPosixRel(rootDir: string, targetPath: string): string {
  return path.relative(rootDir, targetPath).split(path.sep).join('/');
}

function walkDirectory(dir: string): string[] {
  if (!fs.existsSync(dir)) return [];
  const results: string[] = [];
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === '.gitkeep' || entry.name.startsWith('.')) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      results.push(...walkDirectory(full));
    } else if (entry.isFile()) {
      results.push(full);
    }
  }
  return results;
}

function normalizeTextFingerprint(input: string): string {
  return input
    .normalize('NFKC')
    .toLowerCase()
    .replace(/\\\$/g, '$')
    .replace(/\s+/g, ' ')
    .replace(/[.,;:!?'"“”‘’()[\]{}]/g, '')
    .trim();
}

function normalizeOptionText(input: string): string {
  return input
    .normalize('NFKC')
    .toLowerCase()
    .replace(/\s+/g, ' ')
    .replace(/[.;,\s]+$/g, '')
    .trim();
}

function escapeRegex(literal: string): string {
  return literal.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function maskAllowlistedSerieExpressions(text: string, trackKind: TrackKind): string {
  const allowlist = [...SCIENTIFIC_SERIE_ALLOWLIST[trackKind]].sort((a, b) => b.length - a.length);
  let masked = text;
  for (const phrase of allowlist) {
    const flexibleSpacePattern = phrase
      .trim()
      .split(/\s+/)
      .map((token) => {
        // Aceita variação com ou sem acento em "série(s)" apenas para casar caso o autor omita acento?
        // Não: exige ortografia portuguesa correta ("série" com acento!), apenas case-insensitive.
        return escapeRegex(token);
      })
      .join('\\s+');
    const regex = new RegExp(`(?<![\\p{L}\\p{N}_])(?:${flexibleSpacePattern})(?![\\p{L}\\p{N}_])`, 'giu');
    masked = masked.replace(regex, '[TERMO_CIENTIFICO_PERMITIDO]');
  }
  return masked;
}

/**
 * Desconta comandos estruturais de LaTeX para medir o comprimento cognitivo real do cartão Anki.
 */
export function countCleanAnkiChars(text: string): number {
  let s = text;
  s = s.replace(/\\\$/g, '$');
  s = s.replace(/\$\$/g, ' ');
  s = s.replace(/\$/g, ' ');
  s = s.replace(/\\text\{([^{}]*)\}/g, '$1');
  s = s.replace(/\\(?:mathrm|mathbf|mathit|mathsf|operatorname)\{([^{}]*)\}/g, '$1');
  s = s.replace(/\\(?:left|right|big|Big|bigl|bigr|displaystyle|textstyle)\b/g, '');
  s = s.replace(/\\[,;:!]/g, ' ');
  s = s.replace(/\\[a-zA-Z]+/g, 'X');
  s = s.replace(/[{}^_]/g, '');
  s = s.replace(/<br\s*\/?>/gi, ' ');
  s = s.replace(/<\/?(?:b|strong|i|em|code)>/gi, '');
  s = s.replace(/\*\*([^*]+)\*\*/g, '$1');
  s = s.replace(/\*([^*]+)\*/g, '$1');
  s = s.replace(/\s+/g, ' ').trim();
  return s.length;
}

/**
 * Simula a conversão LaTeX ($...$ e $$...$$) → MathJax nativo do Anki (\(...\) e \[...\])
 * garantindo que todos os fragmentos convertidos compilam sem erro.
 */
export function convertLatexToAnkiMathJax(text: string): { converted: string; expressions: string[] } {
  const expressions: string[] = [];
  let out = '';
  let i = 0;

  while (i < text.length) {
    if (text[i] === '\\' && text[i + 1] === '$') {
      out += '$';
      i += 2;
      continue;
    }
    if (text[i] === '$') {
      if (text[i + 1] === '$') {
        const close = findClosingDoubleDollar(text, i + 2);
        if (close === -1) {
          throw new Error('Delimitador "$$" não fechado durante conversão MathJax do Anki');
        }
        const expr = text.slice(i + 2, close).trim();
        if (!expr) {
          throw new Error('Expressão "$$...$$" vazia no cartão Anki');
        }
        expressions.push(expr);
        out += `\\[${expr}\\]`;
        i = close + 2;
        continue;
      } else {
        const close = findClosingSingleDollar(text, i + 1);
        if (close === -1) {
          throw new Error('Delimitador "$" não fechado durante conversão MathJax do Anki');
        }
        const expr = text.slice(i + 1, close).trim();
        if (!expr) {
          throw new Error('Expressão "$...$" vazia no cartão Anki');
        }
        expressions.push(expr);
        out += `\\(${expr}\\)`;
        i = close + 1;
        continue;
      }
    }
    out += text[i];
    i++;
  }

  return { converted: out, expressions };
}

function findClosingDoubleDollar(text: string, startIdx: number): number {
  let i = startIdx;
  while (i < text.length - 1) {
    if (text[i] === '\\' && text[i + 1] === '$') {
      i += 2;
      continue;
    }
    if (text[i] === '$' && text[i + 1] === '$') {
      return i;
    }
    i++;
  }
  return -1;
}

function findClosingSingleDollar(text: string, startIdx: number): number {
  let i = startIdx;
  while (i < text.length) {
    if (text[i] === '\\' && text[i + 1] === '$') {
      i += 2;
      continue;
    }
    if (text[i] === '$') {
      if (text[i + 1] === '$') {
        return -2; // colisão com $$
      }
      return i;
    }
    i++;
  }
  return -1;
}

/* ═══════════════════════════ Motor Principal das 8 Camadas ═══════════════════════════ */

export function validateEnemDirectory(rootDir: string, options: ValidateOptions = {}): ValidationResult {
  const strict = options.strict ?? true;
  const subjectFilter = options.subjectFilter;

  const issues: ValidationIssue[] = [];
  const stats: ValidationStats = {
    publishedSubjects: 0,
    emBreveSubjects: 0,
    lessonsChecked: 0,
    progressionExamsChecked: 0,
    mockExamsChecked: 0,
    questionsChecked: 0,
    ankiCardsChecked: 0,
    latexExpressionsCompiled: 0,
    svgsChecked: 0,
  };

  const addIssue = (
    severity: IssueSeverity,
    layer: ValidationLayer,
    code: string,
    file: string,
    message: string,
    jsonPath?: string
  ) => {
    issues.push({ severity, layer, code, file, jsonPath, message });
  };

  if (!fs.existsSync(rootDir)) {
    addIssue('error', 1, 'L1_ROOT_NOT_FOUND', rootDir, `Diretório raiz ENEM não encontrado: "${rootDir}"`);
    return finalizeResult(issues, stats, strict);
  }

  const manifestAbs = path.join(rootDir, 'manifest.json');
  if (!fs.existsSync(manifestAbs)) {
    addIssue('error', 1, 'L1_MISSING_MANIFEST', 'manifest.json', 'Arquivo mestre content/enem/manifest.json não encontrado');
    return finalizeResult(issues, stats, strict);
  }

  const referencedJsonFiles = new Set<string>(['manifest.json']);
  const referencedSvgFiles = new Map<string, { refByFile: string; refPath: string; alt: string }[]>();
  const globalIds = new Map<string, string>();

  // Bancos para a Camada 8 (Ineditismo entre Lições/Exames e Simulados)
  const studyBankQuestionIds = new Map<string, string>();
  const studyBankStemFingerprints = new Map<string, string>();

  const registerGlobalId = (id: unknown, file: string, jsonPath: string) => {
    if (typeof id !== 'string' || !id) return;
    const loc = `${file}#${jsonPath}`;
    const existing = globalIds.get(id);
    if (existing) {
      addIssue(
        'error',
        1,
        'L1_DUPLICATE_ID',
        file,
        `ID globalmente duplicado "${id}" (já declarado em ${existing})`,
        jsonPath
      );
    } else {
      globalIds.set(id, loc);
    }
  };

  const registerSvgRef = (fig: unknown, ownerRelFile: string, baseSubdir: string, jsonPath: string) => {
    if (!fig || typeof fig !== 'object') return;
    const maybeFig = fig as Partial<SvgFigure>;
    if (typeof maybeFig.src !== 'string') return;
    const normalizedSrc = maybeFig.src.startsWith(`${baseSubdir}/`)
      ? maybeFig.src
      : `${baseSubdir}/${maybeFig.src}`;
    const list = referencedSvgFiles.get(normalizedSrc) ?? [];
    list.push({
      refByFile: ownerRelFile,
      refPath: jsonPath,
      alt: typeof maybeFig.alt === 'string' ? maybeFig.alt : '',
    });
    referencedSvgFiles.set(normalizedSrc, list);
  };

  let rawManifest: unknown;
  try {
    rawManifest = JSON.parse(fs.readFileSync(manifestAbs, 'utf-8'));
  } catch (err) {
    addIssue(
      'error',
      1,
      'L1_INVALID_JSON',
      'manifest.json',
      `JSON malformado em manifest.json: ${(err as Error).message}`
    );
    return finalizeResult(issues, stats, strict);
  }

  const manifestParsed = EnemManifestSchema.safeParse(rawManifest);
  if (!manifestParsed.success) {
    for (const zIssue of manifestParsed.error.issues) {
      addIssue(
        'error',
        2,
        'L2_ZOD_SCHEMA',
        'manifest.json',
        zIssue.message,
        zIssue.path.join('.') || '<root>'
      );
    }
  }

  const trackKind: TrackKind =
    manifestParsed.success
      ? manifestParsed.data.trackKind
      : typeof (rawManifest as Record<string, unknown>)?.trackKind === 'string' &&
          ((rawManifest as Record<string, unknown>).trackKind === 'ita_ime' ||
            (rawManifest as Record<string, unknown>).trackKind === 'olimpiada')
        ? ((rawManifest as Record<string, unknown>).trackKind as TrackKind)
        : 'enem';

  // Varre LaTeX e palavras banidas no manifest.json
  scanRecursiveStrings(rawManifest, 'manifest.json', '', trackKind, stats, addIssue);

  const manifestObj = (manifestParsed.success ? manifestParsed.data : rawManifest) as Partial<EnemManifest>;
  const subjectsList = Array.isArray(manifestObj?.subjects) ? manifestObj.subjects : [];

  /* ─────────── Camada 3 & 5: Varredura Recursiva de LaTeX e Termos Proibidos ─────────── */

  function validateQuestionCommon(
    q: Record<string, unknown>,
    profile: 'exatas_natureza' | 'linguagens_humanas',
    relFile: string,
    basePath: string,
    svgBaseSubdir: string,
    isMockExam: boolean
  ) {
    stats.questionsChecked++;
    registerGlobalId(q.id, relFile, `${basePath}.id`);

    if (q.figure) {
      registerSvgRef(q.figure, relFile, svgBaseSubdir, `${basePath}.figure`);
    }

    // Camada 4: 5 alternativas distintas
    const opts = q.options as Record<string, unknown> | undefined;
    if (opts && typeof opts === 'object') {
      const seenOptions = new Map<string, string>();
      for (const letter of OPTION_LETTERS) {
        const val = opts[letter];
        if (typeof val !== 'string' || !val.trim()) {
          addIssue(
            'error',
            4,
            'L4_MISSING_OPTION',
            relFile,
            `Alternativa ${letter} ausente ou vazia`,
            `${basePath}.options.${letter}`
          );
          continue;
        }
        const norm = normalizeOptionText(val);
        const prevLetter = seenOptions.get(norm);
        if (prevLetter) {
          addIssue(
            'error',
            4,
            'L4_DUPLICATE_OPTIONS',
            relFile,
            `Alternativas ${prevLetter} e ${letter} possuem texto idêntico ou equivalente ("${val.trim()}")`,
            `${basePath}.options.${letter}`
          );
        } else {
          seenOptions.set(norm, letter);
        }
      }
    }

    // Camada 4: Placeholders e tabelas Markdown proibidas
    const textFieldsToAudit: [string, unknown][] = [
      ['context', q.context],
      ['command', q.command],
      ['resolution', q.resolution],
      ['resolutionSummary', q.resolutionSummary],
    ];
    if (opts && typeof opts === 'object') {
      for (const letter of OPTION_LETTERS) {
        textFieldsToAudit.push([`options.${letter}`, opts[letter]]);
      }
    }
    for (const [subPath, fieldVal] of textFieldsToAudit) {
      if (typeof fieldVal !== 'string') continue;
      const phMatch = findPlaceholderMatch(fieldVal);
      if (phMatch) {
        addIssue(
          'error',
          4,
          'L4_PLACEHOLDER_TEXT',
          relFile,
          `Placeholder proibido detectado ("${phMatch}") em questão`,
          `${basePath}.${subPath}`
        );
      }
      if (MARKDOWN_TABLE_SEPARATOR_REGEX.test(fieldVal)) {
        addIssue(
          'error',
          4,
          'L4_MARKDOWN_TABLE',
          relFile,
          'Tabela Markdown proibida em enunciado/resolução (use texto estruturado ou SVG)',
          `${basePath}.${subPath}`
        );
      }
    }

    // Camada 4: Distratores em linguagens_humanas (explicações distintas entre A–E)
    if (profile === 'linguagens_humanas' && q.distractorAnalysis && typeof q.distractorAnalysis === 'object') {
      const da = q.distractorAnalysis as Record<string, { isCorrect?: boolean; trapKind?: string; explanation?: string }>;
      const seenExplanations = new Map<string, string>();
      for (const letter of OPTION_LETTERS) {
        const entry = da[letter];
        if (!entry || typeof entry.explanation !== 'string') continue;
        const ph = findPlaceholderMatch(entry.explanation);
        if (ph) {
          addIssue(
            'error',
            4,
            'L4_PLACEHOLDER_TEXT',
            relFile,
            `Placeholder proibido ("${ph}") na análise da alternativa ${letter}`,
            `${basePath}.distractorAnalysis.${letter}.explanation`
          );
        }
        const normExp = normalizeTextFingerprint(entry.explanation);
        const prev = seenExplanations.get(normExp);
        if (prev) {
          addIssue(
            'error',
            4,
            'L4_DISTRACTOR_DUPLICATE',
            relFile,
            `Justificativa repetida entre as alternativas ${prev} e ${letter} em distractorAnalysis`,
            `${basePath}.distractorAnalysis.${letter}.explanation`
          );
        } else {
          seenExplanations.set(normExp, letter);
        }
      }
    }

    // Registro / Checagem da Camada 8 (Ineditismo)
    const qId = typeof q.id === 'string' ? q.id : '';
    const ctxStr = typeof q.context === 'string' ? q.context : '';
    const cmdStr = typeof q.command === 'string' ? q.command : '';
    const combinedFingerprint = normalizeTextFingerprint(`${ctxStr} || ${cmdStr}`);
    const cmdFingerprint = cmdStr.trim().length >= 25 ? normalizeTextFingerprint(cmdStr) : '';

    if (!isMockExam) {
      if (qId) studyBankQuestionIds.set(qId, `${relFile}#${basePath}`);
      if (combinedFingerprint.length >= 20) {
        studyBankStemFingerprints.set(combinedFingerprint, `${relFile}#${basePath}`);
      }
      if (cmdFingerprint.length >= 25) {
        studyBankStemFingerprints.set(`cmd:${cmdFingerprint}`, `${relFile}#${basePath}`);
      }
    } else {
      if (qId && studyBankQuestionIds.has(qId)) {
        addIssue(
          'error',
          8,
          'L8_MOCK_DUPLICATE_ID',
          relFile,
          `Simulado reutiliza ID de questão "${qId}" já presente no banco de Lições/Exames (${studyBankQuestionIds.get(qId)})`,
          `${basePath}.id`
        );
      }
      const dupCombined = studyBankStemFingerprints.get(combinedFingerprint);
      const dupCmd = cmdFingerprint ? studyBankStemFingerprints.get(`cmd:${cmdFingerprint}`) : undefined;
      const origin = dupCombined ?? dupCmd;
      if (origin) {
        addIssue(
          'error',
          8,
          'L8_MOCK_DUPLICATE_STEM',
          relFile,
          `Violação de ineditismo: questão do Simulado possui enunciado idêntico/derivado do banco de estudo (${origin})`,
          basePath
        );
      } else {
        // Também impede repetição interna dentro do mesmo ou entre diferentes Simulados
        if (combinedFingerprint.length >= 20) {
          studyBankStemFingerprints.set(combinedFingerprint, `${relFile}#${basePath}`);
        }
      }
    }
  }

  function auditAnswerBalance(
    answers: OptionLetter[],
    relFile: string,
    contextLabel: string,
    maxShare: number,
    severityOnExceed: IssueSeverity
  ) {
    if (answers.length < 10) return;
    const counts: Record<OptionLetter, number> = { A: 0, B: 0, C: 0, D: 0, E: 0 };
    for (const ans of answers) {
      if (ans in counts) counts[ans]++;
    }
    for (const letter of OPTION_LETTERS) {
      const share = counts[letter] / answers.length;
      if (share > maxShare) {
        addIssue(
          severityOnExceed,
          4,
          'L4_ANSWER_IMBALANCE',
          relFile,
          `Desbalanceamento de gabarito em ${contextLabel}: letra "${letter}" concentra ${counts[letter]}/${answers.length} (${(share * 100).toFixed(1)}%, limite ${(maxShare * 100).toFixed(0)}%)`
        );
      }
    }
  }

  function validateAnkiCards(
    cards: unknown[],
    subjectId: EnemSubjectId,
    lessonId: string,
    lessonKind: string,
    relFile: string,
    subjectFrontRegistry: Map<string, string>
  ) {
    if (lessonKind === 'orientation') {
      if (cards.length > 0) {
        addIssue(
          'error',
          6,
          'L6_ANKI_COUNT',
          relFile,
          `Lição de orientação não pode conter cartões Anki (encontrados: ${cards.length})`,
          'ankiCards'
        );
      }
      return;
    }

    if (cards.length < 4 || cards.length > 14) {
      addIssue(
        'error',
        6,
        'L6_ANKI_COUNT',
        relFile,
        `Lição de estudo exige entre 4 e 10 cartões Anki (erro fatal fora de 4..14; encontrados: ${cards.length})`,
        'ankiCards'
      );
    } else if (cards.length > 10) {
      addIssue(
        'warning',
        6,
        'L6_ANKI_COUNT',
        relFile,
        `Lição de estudo excede a meta de 10 cartões Anki (${cards.length} cartões; bloqueante em --strict)`,
        'ankiCards'
      );
    }

    cards.forEach((rawCard, idx) => {
      if (!rawCard || typeof rawCard !== 'object') return;
      stats.ankiCardsChecked++;
      const card = rawCard as Partial<AnkiCardEnem>;
      const cardPath = `ankiCards[${idx}]`;
      registerGlobalId(card.id, relFile, `${cardPath}.id`);

      const front = typeof card.front === 'string' ? card.front : '';
      const back = typeof card.back === 'string' ? card.back : '';

      if (front.includes('\t') || back.includes('\t')) {
        addIssue(
          'error',
          6,
          'L6_ANKI_TSV_TAB',
          relFile,
          'Caractere de tabulação (\\t) proibido em cartão Anki (quebra exportação TSV)',
          cardPath
        );
      }

      const cleanFront = countCleanAnkiChars(front);
      if (cleanFront > ANKI_FRONT_MAX_CLEAN_CHARS) {
        addIssue(
          'error',
          6,
          'L6_ANKI_LENGTH',
          relFile,
          `Frente do cartão Anki muito longa: ${cleanFront} caracteres limpos (máx. ${ANKI_FRONT_MAX_CLEAN_CHARS})`,
          `${cardPath}.front`
        );
      }

      const cleanBack = countCleanAnkiChars(back);
      if (cleanBack > ANKI_BACK_MAX_CLEAN_CHARS) {
        addIssue(
          'error',
          6,
          'L6_ANKI_LENGTH',
          relFile,
          `Verso do cartão Anki muito longo: ${cleanBack} caracteres limpos (máx. ${ANKI_BACK_MAX_CLEAN_CHARS})`,
          `${cardPath}.back`
        );
      }

      const backLines = back
        .split(/(?:\r?\n|<br\s*\/?>)/i)
        .map((l) => l.trim())
        .filter(Boolean);
      if (backLines.length > ANKI_BACK_MAX_LINES) {
        addIssue(
          'error',
          6,
          'L6_ANKI_LINES',
          relFile,
          `Verso do cartão Anki possui ${backLines.length} linhas/itens (máx. ${ANKI_BACK_MAX_LINES})`,
          `${cardPath}.back`
        );
      }

      if (/<table\b/i.test(front) || /<table\b/i.test(back) || MARKDOWN_TABLE_SEPARATOR_REGEX.test(back)) {
        addIssue(
          'error',
          6,
          'L6_ANKI_TABLE',
          relFile,
          'Tabelas HTML ou Markdown são proibidas em cartões Anki',
          cardPath
        );
      }

      const normFront = normalizeTextFingerprint(front);
      if (normFront) {
        const prevCardLoc = subjectFrontRegistry.get(normFront);
        if (prevCardLoc) {
          addIssue(
            'error',
            6,
            'L6_ANKI_DUPLICATE',
            relFile,
            `Cartão Anki duplicado na matéria "${subjectId}" (mesma frente já existe em ${prevCardLoc})`,
            `${cardPath}.front`
          );
        } else {
          subjectFrontRegistry.set(normFront, `${relFile}#${cardPath}`);
        }
      }

      // Simulação da conversão LaTeX -> MathJax Anki + validação GUID
      const guid = `alpha-enem:${subjectId}:${lessonId}:${card.id ?? ''}`;
      if (!/^alpha-enem:[a-z]+:[a-z0-9-]+:[a-z0-9-_]+$/.test(guid)) {
        addIssue('error', 6, 'L6_ANKI_GUID', relFile, `GUID Anki inválido gerado: "${guid}"`, `${cardPath}.id`);
      }

      for (const [sideName, sideText] of [
        ['front', front],
        ['back', back],
      ] as const) {
        try {
          const { expressions } = convertLatexToAnkiMathJax(sideText);
          for (const expr of expressions) {
            renderKatex(expr, { displayMode: false, throwOnError: true, strict: 'error' });
          }
        } catch (err) {
          addIssue(
            'error',
            6,
            'L6_ANKI_MATHJAX',
            relFile,
            `Falha na pré-compilação MathJax do cartão Anki (${sideName}): ${(err as Error).message}`,
            `${cardPath}.${sideName}`
          );
        }
      }
    });
  }

  /* ─────────── Validação de Matérias Publicadas ─────────── */

  for (const subjEntry of subjectsList) {
    if (!subjEntry || typeof subjEntry !== 'object') continue;
    if (subjEntry.status === 'em_breve') {
      stats.emBreveSubjects++;
      continue;
    }
    stats.publishedSubjects++;

    if (subjectFilter && subjEntry.id !== subjectFilter) {
      // Ainda registra o subjectPath e seus filhos para não acusar falso órfão caso não filtremos o disco
      continue;
    }

    const subjectId = subjEntry.id;
    const expectedSubjectRel = `${subjectId}/subject.json`;
    if (subjEntry.subjectPath !== expectedSubjectRel) {
      addIssue(
        'error',
        1,
        'L1_INVALID_SUBJECT_PATH',
        'manifest.json',
        `subjectPath de "${subjectId}" deve ser "${expectedSubjectRel}" (recebido: "${subjEntry.subjectPath ?? ''}")`
      );
    }

    const subjectRel = subjEntry.subjectPath ?? expectedSubjectRel;
    referencedJsonFiles.add(subjectRel);
    const subjectAbs = path.join(rootDir, subjectRel);

    if (!fs.existsSync(subjectAbs)) {
      addIssue(
        'error',
        1,
        'L1_MISSING_FILE',
        'manifest.json',
        `Arquivo subject.json referenciado não existe em disco: "${subjectRel}"`
      );
      continue;
    }

    let rawSubject: unknown;
    try {
      rawSubject = JSON.parse(fs.readFileSync(subjectAbs, 'utf-8'));
    } catch (err) {
      addIssue('error', 1, 'L1_INVALID_JSON', subjectRel, `JSON inválido: ${(err as Error).message}`);
      continue;
    }

    const subjParsed = SubjectManifestSchema.safeParse(rawSubject);
    if (!subjParsed.success) {
      for (const zIssue of subjParsed.error.issues) {
        addIssue('error', 2, 'L2_ZOD_SCHEMA', subjectRel, zIssue.message, zIssue.path.join('.') || '<root>');
      }
    }

    scanRecursiveStrings(rawSubject, subjectRel, '', trackKind, stats, addIssue);

    const subjData = (subjParsed.success ? subjParsed.data : rawSubject) as Partial<SubjectManifest>;
    const subjectMeta = ENEM_SUBJECTS_META[subjectId];
    const subjectAnkiFronts = new Map<string, string>();

    const levels = Array.isArray(subjData.levels) ? subjData.levels : [];
    for (const level of levels) {
      if (!level || typeof level !== 'object') continue;
      const seenTopicIds = new Set<string>();
      const topics = Array.isArray(level.topics) ? level.topics : [];

      for (const topic of topics) {
        if (!topic || typeof topic !== 'object') continue;
        if (seenTopicIds.has(topic.id)) {
          addIssue(
            'error',
            1,
            'L1_DUPLICATE_TOPIC',
            subjectRel,
            `Tópico duplicado "${topic.id}" dentro do nível "${level.id}"`
          );
        }
        seenTopicIds.add(topic.id);

        const topicQuizAnswers: OptionLetter[] = [];
        const lessons = Array.isArray(topic.lessons) ? topic.lessons : [];

        for (const lessonEntry of lessons) {
          if (!lessonEntry || typeof lessonEntry !== 'object') continue;
          const expectedDirPrefix = `levels/${level.id}/${topic.id}/`;
          const fileMatch = typeof lessonEntry.file === 'string' ? lessonEntry.file.match(/^levels\/(n[123])\/(t\d{2}|tfim)\/l(\d{2})\.json$/) : null;

          if (!fileMatch || !lessonEntry.file.startsWith(expectedDirPrefix)) {
            addIssue(
              'error',
              1,
              'L1_INVALID_LESSON_PATH',
              subjectRel,
              `Caminho de lição "${lessonEntry.file}" deve seguir "${expectedDirPrefix}l<MM>.json"`
            );
          }

          const lessonNumber = fileMatch ? fileMatch[3] : '01';
          const expectedLessonId = buildExpectedLessonId(subjectId, level.id, topic.id, lessonNumber);
          if (lessonEntry.id !== expectedLessonId) {
            addIssue(
              'error',
              1,
              'L1_INVALID_ID_PATTERN',
              subjectRel,
              `ID de lição "${lessonEntry.id}" fora do padrão canônico esperado "${expectedLessonId}"`
            );
          }

          const lessonRel = `${subjectId}/${lessonEntry.file}`;
          referencedJsonFiles.add(lessonRel);
          const lessonAbs = path.join(rootDir, lessonRel);

          if (!fs.existsSync(lessonAbs)) {
            addIssue(
              'error',
              1,
              'L1_MISSING_FILE',
              subjectRel,
              `Arquivo de lição referenciado não existe em disco: "${lessonRel}"`
            );
            continue;
          }

          stats.lessonsChecked++;
          let rawLesson: unknown;
          try {
            rawLesson = JSON.parse(fs.readFileSync(lessonAbs, 'utf-8'));
          } catch (err) {
            addIssue('error', 1, 'L1_INVALID_JSON', lessonRel, `JSON inválido: ${(err as Error).message}`);
            continue;
          }

          const lessonObj = rawLesson as Record<string, unknown>;
          registerGlobalId(lessonObj.id, lessonRel, 'id');

          if (lessonObj.id !== expectedLessonId) {
            addIssue(
              'error',
              1,
              'L1_INVALID_ID_PATTERN',
              lessonRel,
              `Campo "id" ("${String(lessonObj.id)}") diverge do padrão esperado para o arquivo ("${expectedLessonId}")`,
              'id'
            );
          }
          if (lessonObj.subjectId !== subjectId || lessonObj.levelId !== level.id || lessonObj.topicId !== topic.id) {
            addIssue(
              'error',
              1,
              'L1_HEADER_MISMATCH',
              lessonRel,
              `Cabeçalho da lição (subjectId/levelId/topicId) diverge da posição em subject.json (${subjectId}/${level.id}/${topic.id})`
            );
          }
          if (lessonObj.kind !== topic.kind || lessonObj.kind !== lessonEntry.kind) {
            addIssue(
              'error',
              2,
              'L2_KIND_MISMATCH',
              lessonRel,
              `Campo "kind" ("${String(lessonObj.kind)}") diverge do tópico ("${topic.kind}")`,
              'kind'
            );
          }

          // Camada 2: Conformidade de Perfil (Zod 4)
          if (lessonObj.profile !== subjectMeta.profile) {
            addIssue(
              'error',
              2,
              'L2_PROFILE_MISMATCH',
              lessonRel,
              `Matéria "${subjectId}" exige profile "${subjectMeta.profile}", mas a lição declarou "${String(lessonObj.profile)}"`,
              'profile'
            );
          } else {
            const schema =
              subjectMeta.profile === 'exatas_natureza'
                ? LessonExatasNaturezaSchema
                : LessonLinguagensHumanasSchema;
            const parsedLesson = schema.safeParse(rawLesson);
            if (!parsedLesson.success) {
              for (const zIssue of parsedLesson.error.issues) {
                addIssue(
                  'error',
                  2,
                  'L2_ZOD_SCHEMA',
                  lessonRel,
                  zIssue.message,
                  zIssue.path.join('.') || '<root>'
                );
              }
            }
          }

          // Camada 3 e Camada 5: LaTeX (KaTeX) e Palavras Proibidas
          scanRecursiveStrings(rawLesson, lessonRel, '', trackKind, stats, addIssue);

          // Registra IDs internos e figuras SVG de blocos/exemplos/fontes
          if (lessonObj.theory && typeof lessonObj.theory === 'object') {
            const blocks = (lessonObj.theory as { blocks?: unknown[] }).blocks;
            if (Array.isArray(blocks)) {
              blocks.forEach((b, bIdx) => {
                if (b && typeof b === 'object' && 'figure' in b && (b as { figure?: unknown }).figure) {
                  registerSvgRef((b as { figure?: unknown }).figure, lessonRel, subjectId, `theory.blocks[${bIdx}].figure`);
                }
              });
            }
          }
          if (Array.isArray(lessonObj.workedExamples)) {
            lessonObj.workedExamples.forEach((we, wIdx) => {
              if (!we || typeof we !== 'object') return;
              const weObj = we as Record<string, unknown>;
              registerGlobalId(weObj.id, lessonRel, `workedExamples[${wIdx}].id`);
              if (weObj.figure) {
                registerSvgRef(weObj.figure, lessonRel, subjectId, `workedExamples[${wIdx}].figure`);
              }
            });
          }
          if (Array.isArray(lessonObj.enemTraps)) {
            lessonObj.enemTraps.forEach((tr, tIdx) => {
              if (!tr || typeof tr !== 'object') return;
              registerGlobalId((tr as Record<string, unknown>).id, lessonRel, `enemTraps[${tIdx}].id`);
            });
          }
          if (Array.isArray(lessonObj.sourceAnalyses)) {
            lessonObj.sourceAnalyses.forEach((sa, sIdx) => {
              if (!sa || typeof sa !== 'object') return;
              const saObj = sa as Record<string, unknown>;
              registerGlobalId(saObj.id, lessonRel, `sourceAnalyses[${sIdx}].id`);
              if (saObj.figure) {
                registerSvgRef(saObj.figure, lessonRel, subjectId, `sourceAnalyses[${sIdx}].figure`);
              }
            });
          }

          // Camada 4: Questões da lição
          const fixList = Array.isArray(lessonObj.fixationExercises) ? lessonObj.fixationExercises : [];
          fixList.forEach((q, qIdx) => {
            if (!q || typeof q !== 'object') return;
            const qRec = q as Record<string, unknown>;
            validateQuestionCommon(qRec, subjectMeta.profile, lessonRel, `fixationExercises[${qIdx}]`, subjectId, false);
            if (Array.isArray(qRec.use) && qRec.use.includes('quiz') && typeof qRec.answer === 'string') {
              topicQuizAnswers.push(qRec.answer as OptionLetter);
            }
          });

          const enemList = Array.isArray(lessonObj.enemQuestions) ? lessonObj.enemQuestions : [];
          enemList.forEach((q, qIdx) => {
            if (!q || typeof q !== 'object') return;
            const qRec = q as Record<string, unknown>;
            validateQuestionCommon(qRec, subjectMeta.profile, lessonRel, `enemQuestions[${qIdx}]`, subjectId, false);
            if (Array.isArray(qRec.use) && qRec.use.includes('quiz') && typeof qRec.answer === 'string') {
              topicQuizAnswers.push(qRec.answer as OptionLetter);
            }
          });

          // Camada 6: Anki
          const cards = Array.isArray(lessonObj.ankiCards) ? lessonObj.ankiCards : [];
          validateAnkiCards(
            cards,
            subjectId,
            String(lessonObj.id ?? expectedLessonId),
            String(lessonObj.kind ?? topic.kind),
            lessonRel,
            subjectAnkiFronts
          );
        }

        // Balanceamento de gabaritos no banco do Tópico (>= 10 questões quiz -> máx. 40% na mesma letra)
        if (topic.kind === 'study' && topicQuizAnswers.length >= 10) {
          auditAnswerBalance(
            topicQuizAnswers,
            subjectRel,
            `Tópico ${subjectId}/${level.id}/${topic.id}`,
            0.4,
            'warning'
          );
        }
      }

      // Exame de Progressão do Nível (se publicado)
      if (level.progressionExam) {
        const expectedExamFile = `exams/progression/${level.id}.json`;
        if (level.progressionExam.file !== expectedExamFile) {
          addIssue(
            'error',
            1,
            'L1_INVALID_EXAM_PATH',
            subjectRel,
            `Caminho do Exame de Progressão deve ser "${expectedExamFile}" (recebido: "${level.progressionExam.file}")`
          );
        }
        const examRel = `${subjectId}/${level.progressionExam.file}`;
        referencedJsonFiles.add(examRel);
        const examAbs = path.join(rootDir, examRel);

        if (!fs.existsSync(examAbs)) {
          addIssue(
            'error',
            1,
            'L1_MISSING_FILE',
            subjectRel,
            `Exame de Progressão referenciado não existe em disco: "${examRel}"`
          );
        } else {
          stats.progressionExamsChecked++;
          let rawExam: unknown;
          try {
            rawExam = JSON.parse(fs.readFileSync(examAbs, 'utf-8'));
          } catch (err) {
            addIssue('error', 1, 'L1_INVALID_JSON', examRel, `JSON inválido: ${(err as Error).message}`);
            rawExam = null;
          }

          if (rawExam && typeof rawExam === 'object') {
            const examObj = rawExam as Record<string, unknown>;
            registerGlobalId(examObj.id, examRel, 'id');

            const parsedExam = ProgressionExamSchema.safeParse(rawExam);
            if (!parsedExam.success) {
              for (const zIssue of parsedExam.error.issues) {
                addIssue('error', 2, 'L2_ZOD_SCHEMA', examRel, zIssue.message, zIssue.path.join('.') || '<root>');
              }
            }

            if (examObj.subjectId !== subjectId || examObj.levelId !== level.id) {
              addIssue(
                'error',
                1,
                'L1_HEADER_MISMATCH',
                examRel,
                `Exame de Progressão declara subjectId/levelId divergente de ${subjectId}/${level.id}`
              );
            }

            scanRecursiveStrings(rawExam, examRel, '', trackKind, stats, addIssue);

            const pool = Array.isArray(examObj.questionPool) ? examObj.questionPool : [];
            const examAnswers: OptionLetter[] = [];
            pool.forEach((q, qIdx) => {
              if (!q || typeof q !== 'object') return;
              const qRec = q as Record<string, unknown>;
              validateQuestionCommon(qRec, subjectMeta.profile, examRel, `questionPool[${qIdx}]`, subjectId, false);
              if (typeof qRec.answer === 'string') examAnswers.push(qRec.answer as OptionLetter);
            });

            auditAnswerBalance(examAnswers, examRel, `Exame de Progressão ${examObj.id}`, 0.35, 'error');
          }
        }
      }
    }
  }

  /* ─────────── Validação dos Simulados de Área (45q) ─────────── */

  if (!subjectFilter) {
    const mockEntries = Array.isArray(manifestObj?.mockExams) ? manifestObj.mockExams : [];
    for (const mockEntry of mockEntries) {
      if (!mockEntry || typeof mockEntry !== 'object') continue;
      const expectedPrefix = `simulados/${mockEntry.areaId}/`;
      if (typeof mockEntry.file !== 'string' || !mockEntry.file.startsWith(expectedPrefix)) {
        addIssue(
          'error',
          1,
          'L1_INVALID_MOCK_PATH',
          'manifest.json',
          `Simulado "${mockEntry.id}" deve residir em "${expectedPrefix}<id>.json" (recebido: "${String(mockEntry.file)}")`
        );
      }

      const mockRel = mockEntry.file;
      referencedJsonFiles.add(mockRel);
      const mockAbs = path.join(rootDir, mockRel);

      if (!fs.existsSync(mockAbs)) {
        addIssue(
          'error',
          1,
          'L1_MISSING_FILE',
          'manifest.json',
          `Arquivo de Simulado referenciado não existe em disco: "${mockRel}"`
        );
        continue;
      }

      stats.mockExamsChecked++;
      let rawMock: unknown;
      try {
        rawMock = JSON.parse(fs.readFileSync(mockAbs, 'utf-8'));
      } catch (err) {
        addIssue('error', 1, 'L1_INVALID_JSON', mockRel, `JSON inválido: ${(err as Error).message}`);
        continue;
      }

      const mockObj = rawMock as Record<string, unknown>;
      registerGlobalId(mockObj.id, mockRel, 'id');

      const parsedMock = AreaMockExamSchema.safeParse(rawMock);
      if (!parsedMock.success) {
        for (const zIssue of parsedMock.error.issues) {
          addIssue('error', 2, 'L2_ZOD_SCHEMA', mockRel, zIssue.message, zIssue.path.join('.') || '<root>');
        }
      }

      scanRecursiveStrings(rawMock, mockRel, '', trackKind, stats, addIssue);

      const mockQuestions = Array.isArray(mockObj.questions) ? mockObj.questions : [];
      const mockAnswers: OptionLetter[] = [];
      mockQuestions.forEach((item, qIdx) => {
        if (!item || typeof item !== 'object') return;
        const entry = item as { subjectId?: string; question?: Record<string, unknown> };
        const qSubj = entry.subjectId as EnemSubjectId | undefined;
        const profile =
          qSubj && qSubj in ENEM_SUBJECTS_META ? ENEM_SUBJECTS_META[qSubj].profile : 'exatas_natureza';
        if (entry.question && typeof entry.question === 'object') {
          validateQuestionCommon(
            entry.question,
            profile,
            mockRel,
            `questions[${qIdx}].question`,
            'simulados',
            true
          );
          if (typeof entry.question.answer === 'string') {
            mockAnswers.push(entry.question.answer as OptionLetter);
          }
        }
      });

      auditAnswerBalance(mockAnswers, mockRel, `Simulado ${String(mockObj.id)}`, 0.35, 'error');
    }
  }

  /* ─────────── Camada 1 & Camada 7: Varredura Física de Disco (Órfãos, Mídia Proibida e SVGs) ─────────── */

  const scanRoot = subjectFilter ? path.join(rootDir, subjectFilter) : rootDir;
  const allDiskFiles = walkDirectory(scanRoot);
  const diskSvgRelFiles = new Set<string>();

  for (const absFile of allDiskFiles) {
    const relFile = toPosixRel(rootDir, absFile);
    const ext = path.extname(absFile).toLowerCase();

    if (FORBIDDEN_MEDIA_EXTENSIONS.has(ext)) {
      addIssue(
        'error',
        7,
        'L7_FORBIDDEN_MEDIA',
        relFile,
        `Mídia binária/raster proibida em content/enem/: "${relFile}" (permitido apenas JSON e SVG vetorial leve)`
      );
      continue;
    }

    if (ext === '.json') {
      if (!referencedJsonFiles.has(relFile)) {
        addIssue(
          'error',
          1,
          'L1_ORPHAN_JSON',
          relFile,
          `Arquivo JSON órfão em disco (não referenciado em manifest.json / subject.json): "${relFile}"`
        );
      }
      continue;
    }

    if (ext === '.svg') {
      diskSvgRelFiles.add(relFile);
      continue;
    }

    addIssue(
      'error',
      7,
      'L7_UNEXPECTED_FILE_TYPE',
      relFile,
      `Tipo de arquivo não permitido em content/enem/: "${ext}"`
    );
  }

  // Confere se todos os SVGs referenciados existem em disco
  for (const [svgRel, refs] of referencedSvgFiles.entries()) {
    const svgAbs = path.join(rootDir, svgRel);
    if (!fs.existsSync(svgAbs)) {
      for (const r of refs) {
        addIssue(
          'error',
          7,
          'L7_MISSING_SVG',
          r.refByFile,
          `Figura SVG referenciada não existe em disco: "${svgRel}"`,
          r.refPath
        );
      }
    }
  }

  // Audita cada SVG em disco (tamanho, viewBox, segurança, Dark Mode, órfãos e termos proibidos em <text>)
  for (const svgRel of diskSvgRelFiles) {
    stats.svgsChecked++;
    if (!referencedSvgFiles.has(svgRel)) {
      addIssue(
        'warning',
        7,
        'L7_ORPHAN_SVG',
        svgRel,
        `Figura SVG órfã em disco (não referenciada por nenhuma lição ou prova): "${svgRel}"`
      );
    }

    const svgAbs = path.join(rootDir, svgRel);
    const buf = fs.readFileSync(svgAbs);
    const byteLen = buf.byteLength;

    if (byteLen > SVG_HARD_LIMIT_BYTES) {
      addIssue(
        'error',
        7,
        'L7_SVG_SIZE',
        svgRel,
        `SVG excede o limite máximo absoluto de 8 KB (${byteLen} bytes)`
      );
    } else if (byteLen > SVG_SOFT_LIMIT_BYTES) {
      addIssue(
        'warning',
        7,
        'L7_SVG_SIZE',
        svgRel,
        `SVG excede o teto estrito de 5 KB (${byteLen} bytes; bloqueante em --strict)`
      );
    }

    const svgText = buf.toString('utf-8');
    if (!/<svg\b[^>]*>/i.test(svgText) || !/<\/svg>\s*$/i.test(svgText.trim())) {
      addIssue('error', 7, 'L7_SVG_STRUCTURE', svgRel, 'Arquivo SVG inválido: tag raiz <svg>...</svg> ausente');
    }
    if (!/\bviewBox\s*=\s*["'][^"']+["']/i.test(svgText)) {
      addIssue('error', 7, 'L7_SVG_STRUCTURE', svgRel, 'Atributo obrigatório viewBox ausente no <svg>');
    }

    if (
      /<script\b/i.test(svgText) ||
      /<image\b/i.test(svgText) ||
      /<foreignObject\b/i.test(svgText) ||
      /@font-face\b/i.test(svgText) ||
      /data:image\//i.test(svgText) ||
      /\bon[a-z]+\s*=/i.test(svgText)
    ) {
      addIssue(
        'error',
        7,
        'L7_SVG_FORBIDDEN_CONTENT',
        svgRel,
        'SVG contém elemento/atributo proibido (<script>, <image>, <foreignObject>, @font-face, data:image ou handler inline)'
      );
    }

    const strippedXmlns = svgText
      .replace(/http:\/\/www\.w3\.org\/2000\/svg/g, '')
      .replace(/http:\/\/www\.w3\.org\/1999\/xlink/g, '');
    if (/https?:\/\//i.test(strippedXmlns)) {
      addIssue('error', 7, 'L7_SVG_FORBIDDEN_CONTENT', svgRel, 'SVG não pode carregar recursos externos http(s)://');
    }

    // Auditoria Dark Mode: proíbe fundo branco fixo (#fff, #ffffff, white) e preto puro fixo (#000, #000000, black)
    const hardcodedWhiteRegex =
      /(?:fill|background(?:-color)?|stop-color)\s*[:=]\s*["']?\s*(?:#fff(?:fff)?\b|white\b|rgb\(\s*255\s*,\s*255\s*,\s*255\s*\))/i;
    const hardcodedBlackRegex =
      /(?:stroke|fill|color)\s*[:=]\s*["']?\s*(?:#000(?:000)?\b|black\b|rgb\(\s*0\s*,\s*0\s*,\s*0\s*\))/i;

    if (hardcodedWhiteRegex.test(svgText)) {
      addIssue(
        'error',
        7,
        'L7_SVG_DARK_MODE',
        svgRel,
        'SVG incompatível com Dark Mode: fundo/preenchimento branco hardcoded (#fff/#ffffff/white) proibido'
      );
    }
    if (hardcodedBlackRegex.test(svgText)) {
      addIssue(
        'error',
        7,
        'L7_SVG_DARK_MODE',
        svgRel,
        'SVG incompatível com Dark Mode: traço/preenchimento preto puro (#000/#000000/black) proibido — use currentColor ou var(--fig-...)'
      );
    }

    // Audita textos internos do SVG na Camada 5
    const textMatches = svgText.matchAll(/<(?:text|tspan|title|desc)\b[^>]*>([\s\S]*?)<\/(?:text|tspan|title|desc)>/gi);
    for (const m of textMatches) {
      const inner = m[1].replace(/<[^>]+>/g, ' ').trim();
      if (inner) {
        checkBannedWordsInText(inner, svgRel, '<svg:text>', trackKind, addIssue);
      }
    }
  }

  return finalizeResult(issues, stats, strict);
}

function finalizeResult(issues: ValidationIssue[], stats: ValidationStats, strict: boolean): ValidationResult {
  const errors = issues.filter((i) => i.severity === 'error');
  const warnings = issues.filter((i) => i.severity === 'warning');
  const ok = strict ? errors.length === 0 && warnings.length === 0 : errors.length === 0;
  return { ok, strict, errors, warnings, stats };
}

/* ═══════════════════════════ Helpers das Camadas 3 e 5 ═══════════════════════════ */

type AddIssueFn = (
  severity: IssueSeverity,
  layer: ValidationLayer,
  code: string,
  file: string,
  message: string,
  jsonPath?: string
) => void;

function scanRecursiveStrings(
  node: unknown,
  relFile: string,
  currentPath: string,
  trackKind: TrackKind,
  stats: ValidationStats,
  addIssue: AddIssueFn,
  currentKey?: string
) {
  if (typeof node === 'string') {
    if (currentKey === 'latex') {
      validatePureLatexField(node, relFile, currentPath, true, stats, addIssue);
      return;
    }
    if (currentKey === 'symbol') {
      validatePureLatexField(node, relFile, currentPath, false, stats, addIssue);
      return;
    }
    if (currentKey && NON_PROSE_JSON_KEYS.has(currentKey)) {
      return;
    }
    validateLatexInProse(node, relFile, currentPath, stats, addIssue);
    checkBannedWordsInText(node, relFile, currentPath, trackKind, addIssue);
    return;
  }

  if (Array.isArray(node)) {
    node.forEach((item, idx) => {
      const nextPath = currentPath ? `${currentPath}[${idx}]` : `[${idx}]`;
      scanRecursiveStrings(item, relFile, nextPath, trackKind, stats, addIssue);
    });
    return;
  }

  if (node && typeof node === 'object') {
    for (const [key, val] of Object.entries(node as Record<string, unknown>)) {
      const nextPath = currentPath ? `${currentPath}.${key}` : key;
      scanRecursiveStrings(val, relFile, nextPath, trackKind, stats, addIssue, key);
    }
  }
}

function validatePureLatexField(
  expr: string,
  relFile: string,
  jsonPath: string,
  displayMode: boolean,
  stats: ValidationStats,
  addIssue: AddIssueFn
) {
  const trimmed = expr.trim();
  if (!trimmed) {
    addIssue('error', 3, 'L3_EMPTY_MATH', relFile, 'Campo LaTeX puro vazio', jsonPath);
    return;
  }
  if (trimmed.startsWith('$') || trimmed.endsWith('$')) {
    addIssue(
      'error',
      3,
      'L3_RAW_LATEX_DELIMITERS',
      relFile,
      'Campos "latex" e "symbol" devem conter apenas LaTeX puro, sem delimitadores $ ou $$',
      jsonPath
    );
    return;
  }
  try {
    renderKatex(trimmed, { displayMode, throwOnError: true, strict: 'error' });
    stats.latexExpressionsCompiled++;
  } catch (err) {
    addIssue(
      'error',
      3,
      'L3_KATEX_ERROR',
      relFile,
      `Erro de sintaxe KaTeX: ${(err as Error).message}`,
      jsonPath
    );
  }
}

function validateLatexInProse(
  text: string,
  relFile: string,
  jsonPath: string,
  stats: ValidationStats,
  addIssue: AddIssueFn
) {
  // Detecta erro clássico de cifrão monetário não escapado: R$ 150 ou US$ 20
  if (/(?<!\\)\b(?:R|US)\$\s*\d/.test(text)) {
    addIssue(
      'error',
      3,
      'L3_UNESCAPED_CURRENCY',
      relFile,
      'Cifrão monetário não escapado detectado (escreva "R\\$ 150,00" em vez de "R$ 150,00")',
      jsonPath
    );
  }

  let i = 0;
  while (i < text.length) {
    if (text[i] === '\\' && text[i + 1] === '$') {
      i += 2;
      continue;
    }

    if (text[i] === '$') {
      if (text[i + 1] === '$') {
        const closeIdx = findClosingDoubleDollar(text, i + 2);
        if (closeIdx === -1) {
          addIssue(
            'error',
            3,
            'L3_UNCLOSED_MATH',
            relFile,
            'Delimitador de bloco LaTeX "$$" não fechado',
            jsonPath
          );
          return;
        }
        const expr = text.slice(i + 2, closeIdx).trim();
        if (!expr) {
          addIssue('error', 3, 'L3_EMPTY_MATH', relFile, 'Bloco LaTeX "$$...$$" vazio', jsonPath);
        } else {
          try {
            renderKatex(expr, { displayMode: true, throwOnError: true, strict: 'error' });
            stats.latexExpressionsCompiled++;
          } catch (err) {
            addIssue(
              'error',
              3,
              'L3_KATEX_ERROR',
              relFile,
              `Erro KaTeX em bloco "$$${expr}$$": ${(err as Error).message}`,
              jsonPath
            );
          }
        }
        i = closeIdx + 2;
        continue;
      } else {
        const closeIdx = findClosingSingleDollar(text, i + 1);
        if (closeIdx === -2) {
          addIssue(
            'error',
            3,
            'L3_MISMATCHED_MATH',
            relFile,
            'Delimitadores LaTeX desbalanceados ("$" aberto e fechado com "$$")',
            jsonPath
          );
          return;
        }
        if (closeIdx === -1) {
          addIssue(
            'error',
            3,
            'L3_UNCLOSED_MATH',
            relFile,
            'Delimitador LaTeX inline "$" não fechado (se for cifrão monetário, escape com "R\\$")',
            jsonPath
          );
          return;
        }
        const expr = text.slice(i + 1, closeIdx).trim();
        if (!expr) {
          addIssue('error', 3, 'L3_EMPTY_MATH', relFile, 'Expressão LaTeX inline "$...$" vazia', jsonPath);
        } else {
          try {
            renderKatex(expr, { displayMode: false, throwOnError: true, strict: 'error' });
            stats.latexExpressionsCompiled++;
          } catch (err) {
            addIssue(
              'error',
              3,
              'L3_KATEX_ERROR',
              relFile,
              `Erro KaTeX em expressão "$${expr}$": ${(err as Error).message}`,
              jsonPath
            );
          }
        }
        i = closeIdx + 1;
        continue;
      }
    }
    i++;
  }
}

function checkBannedWordsInText(
  text: string,
  relFile: string,
  jsonPath: string,
  trackKind: TrackKind,
  addIssue: AddIssueFn
) {
  BANNED_CORE_WORDS_REGEX.lastIndex = 0;
  const coreMatch = BANNED_CORE_WORDS_REGEX.exec(text);
  if (coreMatch) {
    addIssue(
      'error',
      5,
      'L5_BANNED_WORD',
      relFile,
      `Palavra proibida "${coreMatch[0]}" encontrada (use "Método"/"guia autodidata" em vez de "curso" e "Lição" em vez de "aula")`,
      jsonPath
    );
  }

  PASSIVE_TEACHING_REGEX.lastIndex = 0;
  const passiveMatch = PASSIVE_TEACHING_REGEX.exec(text);
  if (passiveMatch) {
    addIssue(
      'error',
      5,
      'L5_PASSIVE_TEACHING',
      relFile,
      `Expressão de ensino passivo/vídeo/tutoria proibida: "${passiveMatch[0]}"`,
      jsonPath
    );
  }

  const masked = maskAllowlistedSerieExpressions(text, trackKind);
  BANNED_SERIE_REGEX.lastIndex = 0;
  const serieMatch = BANNED_SERIE_REGEX.exec(masked);
  if (serieMatch) {
    addIssue(
      'error',
      5,
      'L5_BANNED_SERIE',
      relFile,
      `Termo proibido "${serieMatch[0]}" fora da allowlist científica fechada (${SCIENTIFIC_SERIE_ALLOWLIST[trackKind].join(', ')}) — use sempre "Nível"`,
      jsonPath
    );
  }

  SCHOOL_LANGUAGE_REGEX.lastIndex = 0;
  const schoolMatch = SCHOOL_LANGUAGE_REGEX.exec(text);
  if (schoolMatch) {
    addIssue(
      'error',
      5,
      'L5_SCHOOL_LANGUAGE',
      relFile,
      `Linguagem escolar proibida detectada: "${schoolMatch[0]}" (use apenas Nível 1, Nível 2 e Nível 3 do Plano Base)`,
      jsonPath
    );
  }
}

/* ═══════════════════════════ Suíte Automatizada de Injeção de Erros (--self-test) ═══════════════════════════ */

function buildValidFixtureTree(dir: string) {
  const writeJson = (rel: string, data: unknown) => {
    const full = path.join(dir, rel);
    fs.mkdirSync(path.dirname(full), { recursive: true });
    fs.writeFileSync(full, JSON.stringify(data, null, 2), 'utf-8');
  };
  const writeText = (rel: string, content: string) => {
    const full = path.join(dir, rel);
    fs.mkdirSync(path.dirname(full), { recursive: true });
    fs.writeFileSync(full, content, 'utf-8');
  };

  // SVG leve (<= 5 KB) compatível com Dark Mode
  writeText(
    'matematica/figures/reta-proporcao.svg',
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 80" fill="none">
  <line x1="20" y1="40" x2="220" y2="40" stroke="currentColor" stroke-width="2" />
  <circle cx="70" cy="40" r="5" fill="var(--fig-accent, currentColor)" />
  <circle cx="170" cy="40" r="5" fill="var(--fig-accent, currentColor)" />
  <text x="65" y="25" fill="currentColor" font-size="12">A</text>
  <text x="165" y="25" fill="currentColor" font-size="12">B</text>
</svg>`
  );

  // Manifesto com Matemática e História publicadas + 1 Simulado de Matemática (45q)
  const baseManifest = JSON.parse(
    fs.readFileSync(path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../content/enem/manifest.json'), 'utf-8')
  ) as EnemManifest;

  baseManifest.subjects = baseManifest.subjects.map((s) => {
    if (s.id === 'matematica') {
      return { ...s, status: 'published', subjectPath: 'matematica/subject.json' };
    }
    if (s.id === 'historia') {
      return { ...s, status: 'published', subjectPath: 'historia/subject.json' };
    }
    return s;
  });

  baseManifest.mockExams = [
    {
      id: 'enem-mat-01',
      areaId: 'matematica',
      title: 'Simulado ENEM Matemática #1',
      file: 'simulados/matematica/enem-mat-01.json',
      questionCount: 45,
      timeLimitMinutes: 165,
    },
  ];
  writeJson('manifest.json', baseManifest);

  const makeEmptyLevel = (slug: 'n2' | 'n3', prefix: string) => ({
    id: slug,
    title: slug === 'n2' ? 'Nível 2' : 'Nível 3',
    summary: 'Tópicos planejados em breve com simetria total entre os três níveis do Plano Base.',
    topics: [
      { id: 't00', kind: 'orientation', title: 'Comece por Aqui', summary: 'Guia inicial de estudo do Nível.', lessons: [] },
      { id: 't01', kind: 'study', title: `${prefix} I`, summary: 'Primeiro tópico estruturante do Nível.', lessons: [], challenge: { questionCount: 10, passPercent: 70 } },
      { id: 't02', kind: 'study', title: `${prefix} II`, summary: 'Segundo tópico estruturante do Nível.', lessons: [], challenge: { questionCount: 10, passPercent: 70 } },
      { id: 't03', kind: 'study', title: `${prefix} III`, summary: 'Terceiro tópico estruturante do Nível.', lessons: [], challenge: { questionCount: 10, passPercent: 70 } },
      { id: 'tfim', kind: 'orientation', title: 'Reta Final do Nível', summary: 'Checklist antes do Exame de Progressão.', lessons: [] },
    ],
  });

  // subject.json de Matemática
  writeJson('matematica/subject.json', {
    schemaVersion: 1,
    subjectId: 'matematica',
    areaId: 'matematica',
    title: 'Matemática',
    profile: 'exatas_natureza',
    ankiDeck: 'ENEM::Matematica',
    levels: [
      {
        id: 'n1',
        title: 'Nível 1',
        summary: 'Fundamentos aritméticos, algébricos, geométricos e leitura de dados para o ENEM.',
        topics: [
          {
            id: 't00',
            kind: 'orientation',
            title: 'Comece por Aqui',
            summary: 'Como estudar Matemática de forma autodidata no Método Alpha.',
            lessons: [
              {
                id: 'mat-n1-t00-l01',
                title: 'Como estudar Matemática no Método Alpha',
                kind: 'orientation',
                estimatedMinutes: 8,
                file: 'levels/n1/t00/l01.json',
              },
            ],
          },
          {
            id: 't01',
            kind: 'study',
            title: 'Razão, Proporção e Escalas Iniciais',
            summary: 'Domínio das grandezas proporcionais e conversões essenciais.',
            lessons: [
              {
                id: 'mat-n1-t01-l01',
                title: 'Razão e Proporção Direta no Cotidiano',
                kind: 'study',
                estimatedMinutes: 35,
                file: 'levels/n1/t01/l01.json',
              },
            ],
            challenge: { questionCount: 10, passPercent: 70 },
          },
          {
            id: 't02',
            kind: 'study',
            title: 'Porcentagem e Fatores Multiplicativos',
            summary: 'Aumentos, descontos sucessivos e taxas relativas.',
            lessons: [],
            challenge: { questionCount: 10, passPercent: 70 },
          },
          {
            id: 't03',
            kind: 'study',
            title: 'Equações e Modelagem do 1º Grau',
            summary: 'Tradução de enunciados em equações lineares.',
            lessons: [],
            challenge: { questionCount: 10, passPercent: 70 },
          },
          {
            id: 'tfim',
            kind: 'orientation',
            title: 'Reta Final do Nível 1',
            summary: 'Checklist estratégico antes do Exame de Progressão.',
            lessons: [],
          },
        ],
        progressionExam: {
          id: 'mat-n1-exame',
          title: 'Exame de Progressão — Matemática Nível 1',
          file: 'exams/progression/n1.json',
          questionCount: 24,
          timeLimitMinutes: 72,
          passPercent: 70,
          minEasyPercent: 80,
        },
      },
      makeEmptyLevel('n2', 'Matemática Nível 2'),
      makeEmptyLevel('n3', 'Matemática Nível 3'),
    ],
  });

  const makeExatasQuestion = (
    id: string,
    stage: 'fixation' | 'enem',
    use: ('practice' | 'quiz')[],
    difficulty: 'facil' | 'medio' | 'dificil',
    answer: OptionLetter,
    seedNum: number
  ): QuestionExatas => ({
    id,
    stage,
    use,
    difficulty,
    matrixRef: 'MAT-C3-H12',
    ...(stage === 'enem'
      ? {
          context: `Em um experimento de calibração número ${seedNum}, uma bomba hidráulica opera com vazão constante abastecendo um reservatório cilíndrico cujo custo operacional fixo é de R\\$ ${120 + seedNum},00 por turno.`,
        }
      : {}),
    command: `Considerando a taxa de transferência do ensaio ${seedNum}, qual é o volume acumulado em litros após $${seedNum + 2}\\text{ minutos}$ de operação contínua?`,
    options: {
      A: `$${(seedNum + 2) * 10}\\text{ L}$`,
      B: `$${(seedNum + 2) * 15}\\text{ L}$`,
      C: `$${(seedNum + 2) * 20}\\text{ L}$`,
      D: `$${(seedNum + 2) * 25}\\text{ L}$`,
      E: `$${(seedNum + 2) * 30}\\text{ L}$`,
    },
    answer,
    resolution: `Como a vazão é constante no ensaio ${seedNum}, aplicamos a proporcionalidade direta $V = Q \\cdot \\Delta t$. Substituindo o intervalo $\\Delta t = ${seedNum + 2}\\text{ min}$, obtemos exatamente o volume correspondente à alternativa ${answer}, descartando os distratores que multiplicam por fatores incorretos.`,
  });

  // Lição de Orientação T00
  writeJson('matematica/levels/n1/t00/l01.json', {
    id: 'mat-n1-t00-l01',
    subjectId: 'matematica',
    levelId: 'n1',
    topicId: 't00',
    kind: 'orientation',
    profile: 'exatas_natureza',
    title: 'Como estudar Matemática no Método Alpha',
    subtitle: 'Papel, caneta, Pomodoro 25/5, coerência na TRI e revisão ativa no Anki',
    estimatedMinutes: 8,
    pomodoros: 1,
    learningGoals: [
      'Compreender como a TRI valoriza o domínio consistente dos itens fáceis e médios.',
      'Organizar cada sessão de estudo com papel, caneta e ciclos Pomodoro de 25 minutos.',
    ],
    theory: {
      hook: 'No ENEM, acertar com consistência os fundamentos vale mais pontos na TRI do que acertar questões difíceis no chute.',
      blocks: [
        {
          type: 'mechanism',
          title: 'Fluxo de uma Lição Autodidata de Exatas',
          steps: [
            'Leia a teoria enxuta identificando unidades e condições de validade de cada equação.',
            'Refaça no papel os dois exemplos resolvidos antes de avançar para a bateria de questões.',
            'Exporte os cartões atômicos para o baralho ENEM::Matematica no Anki.',
          ],
          summary: 'Estudo ativo com resolução escrita garante retenção real sem depender de passividade.',
        },
      ],
    },
    workedExamples: [],
    enemTraps: [],
    fixationExercises: [
      makeExatasQuestion('mat-n1-t00-l01-f01', 'fixation', ['practice'], 'facil', 'A', 1),
      makeExatasQuestion('mat-n1-t00-l01-f02', 'fixation', ['practice'], 'facil', 'B', 2),
    ],
    enemQuestions: [],
    ankiCards: [],
  });

  // Lição de Estudo T01 (inclui termos científicos permitidos na allowlist de "série" e equação química KaTeX!)
  writeJson('matematica/levels/n1/t01/l01.json', {
    id: 'mat-n1-t01-l01',
    subjectId: 'matematica',
    levelId: 'n1',
    topicId: 't01',
    kind: 'study',
    profile: 'exatas_natureza',
    title: 'Razão e Proporção Direta no Cotidiano',
    subtitle: 'Constante de proporcionalidade, unidades e aplicações interdisciplinares',
    estimatedMinutes: 35,
    pomodoros: 2,
    learningGoals: [
      'Modelar razões entre grandezas de mesma espécie ou de espécies diferentes com unidades corretas.',
      'Aplicar proporcionalidade direta em escalas, tarifas em R\\$ e relações físicas e químicas.',
    ],
    theory: {
      hook: 'Mais de um quinto da prova de Matemática do ENEM reduz-se a comparar duas grandezas por divisão e interpretar a constante de proporcionalidade.',
      blocks: [
        {
          type: 'concept',
          title: 'Razão e Proporcionalidade Interdisciplinar',
          intuition: 'Comparar duas grandezas pela divisão revela quanto uma cresce para cada unidade da outra.',
          formalDefinition:
            'A razão entre $a$ e $b$ (com $b \\neq 0$) é o quociente $\\frac{a}{b}$. Na Física, resistores associados em série compartilham a mesma corrente; na Química Orgânica, cada série homóloga varia por grupos $\\text{CH}_2$, assim como a série triboelétrica ordena cargas, a série radioativa encadeia decaimentos e a estequiometria de $\\text{N}_2\\text{(g)} + 3\\,\\text{H}_2\\text{(g)} \\rightleftharpoons 2\\,\\text{NH}_3\\text{(g)}$ obedece à proporção $1:3:2$.',
          figure: {
            src: 'figures/reta-proporcao.svg',
            alt: 'Segmento de reta horizontal com os pontos A e B destacados em proporção.',
          },
        },
        {
          type: 'equation',
          title: 'Lei da Proporcionalidade Direta',
          latex: '\\frac{y}{x} = k \\iff y = k \\cdot x',
          variables: [
            { symbol: 'y', meaning: 'Grandeza dependente (ex.: custo em R\\$)', unitSI: 'unidade de y' },
            { symbol: 'x', meaning: 'Grandeza independente', unitSI: 'unidade de x' },
            { symbol: 'k', meaning: 'Constante de proporcionalidade', unitSI: 'unidade de y / unidade de x' },
          ],
          proportionality: 'Dobrar $x$ implica dobrar $y$ exatamente na mesma razão quando $k$ permanece constante.',
          conditions: 'Válida somente quando $y(0) = 0$ (ausência de taxa fixa inicial).',
        },
      ],
    },
    workedExamples: [
      {
        id: 'mat-n1-t01-l01-ex01',
        title: 'Consumo proporcional sem taxa fixa',
        statement: 'Uma gráfica cobra R\\$ 45,00 pela impressão de 30 apostilas idênticas. Qual será o valor cobrado por 80 apostilas sob a mesma tarifa unitária?',
        extractedData: ['Custo inicial: R\\$ 45,00 para $30$ unidades', 'Quantidade desejada: $80$ unidades'],
        strategy: 'Calcular a constante $k$ (preço unitário por apostila) e multiplicar por $80$.',
        steps: [
          { reasoning: 'Determinamos a razão custo por unidade:', expression: '$k = \\frac{45}{30} = 1{,}50\\text{ R\\$/unidade}$' },
          { reasoning: 'Multiplicamos o valor unitário pelas 80 unidades:', expression: '$C = 1{,}50 \\times 80 = \\text{R\\$ } 120{,}00$' },
        ],
        sanityCheck: 'Como $80$ é um pouco menos que o triplo de $30$, o resultado deve ficar pouco abaixo de $3 \\times 45 = 135$. R\\$ 120,00 é coerente.',
        conclusion: 'O valor cobrado por 80 apostilas será R\\$ 120,00.',
      },
      {
        id: 'mat-n1-t01-l01-ex02',
        title: 'Escala linear de planta arquitetônica',
        statement: 'Na planta de um laboratório na escala $1:50$, uma bancada mede $6\\text{ cm}$. Qual é o comprimento real dessa bancada em metros?',
        extractedData: ['Escala $E = 1:50$', 'Medida no desenho $d = 6\\text{ cm}$'],
        strategy: 'Aplicar a definição $E = \\frac{d}{D}$ e converter o resultado de centímetros para metros.',
        steps: [
          { reasoning: 'Isolamos a dimensão real $D$ na proporção:', expression: '$\\frac{1}{50} = \\frac{6}{D} \\implies D = 300\\text{ cm}$' },
          { reasoning: 'Convertemos centímetros para metros dividindo por $100$:', expression: '$D = \\frac{300}{100} = 3\\text{ m}$' },
        ],
        sanityCheck: 'Uma bancada real de $3\\text{ m}$ é fisicamente plausível para um laboratório.',
        conclusion: 'O comprimento real da bancada é $3\\text{ m}$.',
      },
    ],
    enemTraps: [
      {
        id: 'mat-n1-t01-l01-tr01',
        title: 'Aplicar regra de três direta quando há taxa fixa',
        mistake: 'Se uma corrida tem bandeirada de R\\$ 6,00 mais R\\$ 3,00/km, dobrar a distância dobraria o preço total.',
        fix: 'Verifique sempre se $y = 0$ quando $x = 0$; se houver valor fixo inicial, use $y = ax + b$.',
      },
      {
        id: 'mat-n1-t01-l01-tr02',
        title: 'Esquecer de igualar unidades na razão de escala',
        mistake: 'Montar $\\frac{1}{50\\,000} = \\frac{4\\text{ cm}}{D\\text{ km}}$ misturando centímetros e quilômetros.',
        fix: 'Mantenha $d$ e $D$ em centímetros na proporção e converta para $\\text{m}$ ou $\\text{km}$ apenas no último passo.',
      },
    ],
    fixationExercises: [
      makeExatasQuestion('mat-n1-t01-l01-f01', 'fixation', ['practice', 'quiz'], 'facil', 'A', 11),
      makeExatasQuestion('mat-n1-t01-l01-f02', 'fixation', ['practice', 'quiz'], 'facil', 'B', 12),
      makeExatasQuestion('mat-n1-t01-l01-f03', 'fixation', ['practice', 'quiz'], 'medio', 'C', 13),
    ],
    enemQuestions: [
      makeExatasQuestion('mat-n1-t01-l01-q01', 'enem', ['practice', 'quiz'], 'facil', 'D', 21),
      makeExatasQuestion('mat-n1-t01-l01-q02', 'enem', ['practice', 'quiz'], 'medio', 'E', 22),
      makeExatasQuestion('mat-n1-t01-l01-q03', 'enem', ['practice', 'quiz'], 'medio', 'A', 23),
      makeExatasQuestion('mat-n1-t01-l01-q04', 'enem', ['practice', 'quiz'], 'dificil', 'B', 24),
    ],
    ankiCards: [
      {
        id: 'mat-n1-t01-l01-c01',
        kind: 'formula',
        front: 'Qual equação define grandezas diretamente proporcionais $y$ e $x$?',
        back: '$\\frac{y}{x} = k \\iff y = k \\cdot x$ (válida apenas quando $y(0) = 0$).',
      },
      {
        id: 'mat-n1-t01-l01-c02',
        kind: 'definicao',
        front: 'O que representa uma escala cartográfica linear $1:N$?',
        back: '$1$ unidade de comprimento no mapa equivale a $N$ da mesma unidade no tamanho real ($E = d/D$).',
      },
      {
        id: 'mat-n1-t01-l01-c03',
        kind: 'pegadinha',
        front: 'Cuidado ENEM: quando NÃO posso aplicar regra de três simples direta em preços?',
        back: 'Quando há taxa fixa inicial ($b \\neq 0$ em $y = ax + b$, como bandeirada ou assinatura fixa).',
      },
      {
        id: 'mat-n1-t01-l01-c04',
        kind: 'relacao',
        front: 'Como converter centímetros para quilômetros em problemas de escala?',
        back: '$1\\text{ km} = 1\\,000\\text{ m} = 100\\,000\\text{ cm} = 10^5\\text{ cm}$ (desloque a vírgula $5$ casas à esquerda).',
      },
    ],
  });

  // Exame de Progressão Base de Matemática (24 questões balanceadas: 10 facil, 9 medio, 5 dificil; 5A/5B/5C/5D/4E)
  const progPool: QuestionExatas[] = [];
  for (let i = 0; i < 24; i++) {
    const diff = i < 10 ? 'facil' : i < 19 ? 'medio' : 'dificil';
    const letter = OPTION_LETTERS[i % 5];
    progPool.push(
      makeExatasQuestion(
        `mat-n1-exame-q${String(i + 1).padStart(2, '0')}`,
        'enem',
        ['quiz'],
        diff,
        letter,
        100 + i
      )
    );
  }
  writeJson('matematica/exams/progression/n1.json', {
    schemaVersion: 1,
    id: 'mat-n1-exame',
    kind: 'progression',
    subjectId: 'matematica',
    levelId: 'n1',
    profile: 'exatas_natureza',
    title: 'Exame de Progressão — Matemática Nível 1',
    instructions: 'Resolva as 24 questões em até 72 minutos. Aprovação exige 70% geral e 80% nos itens fáceis.',
    drawCount: 24,
    timeLimitMinutes: 72,
    scoring: {
      passPercent: 70,
      minEasyPercent: 80,
      strataMix: { facil: 0.4, medio: 0.4, dificil: 0.2 },
    },
    questionPool: progPool,
  });

  // Simulado de Matemática (45 questões 100% inéditas e balanceadas: 9 de cada letra A–E)
  const mockQuestions = Array.from({ length: 45 }, (_, i) => {
    const diff = i < 18 ? 'facil' : i < 36 ? 'medio' : 'dificil';
    const letter = OPTION_LETTERS[i % 5];
    return {
      subjectId: 'matematica' as const,
      question: {
        id: `enem-mat-01-q${String(i + 1).padStart(2, '0')}`,
        stage: 'enem' as const,
        use: ['quiz' as const],
        difficulty: diff,
        matrixRef: 'MAT-C5-H21',
        context: `No município fictício Alfa-${i + 1}, a cooperativa agrícola monitora a colheita diária de grãos armazenados em silos com capacidade nominal de $${(i + 3) * 50}\\text{ toneladas}$ e custo logístico de R\\$ ${500 + i * 10},00.`,
        command: `Para o lote logístico número ${i + 1}, qual é a massa efetivamente transportada quando o índice de ocupação atinge $80\\%$ da capacidade nominal do silo?`,
        options: {
          A: `$${(i + 3) * 20}\\text{ t}$`,
          B: `$${(i + 3) * 30}\\text{ t}$`,
          C: `$${(i + 3) * 40}\\text{ t}$`,
          D: `$${(i + 3) * 45}\\text{ t}$`,
          E: `$${(i + 3) * 55}\\text{ t}$`,
        },
        answer: letter,
        resolution: `Calculamos $80\\%$ da capacidade nominal do silo do lote ${i + 1} multiplicando por $0{,}80$: $0{,}80 \\times ${(i + 3) * 50} = ${(i + 3) * 40}\\text{ t}$, valor associado ao gabarito oficial ${letter} desta questão inédita do simulado.`,
      },
    };
  });

  writeJson('simulados/matematica/enem-mat-01.json', {
    schemaVersion: 1,
    id: 'enem-mat-01',
    kind: 'mock',
    areaId: 'matematica',
    title: 'Simulado ENEM Matemática e suas Tecnologias #1',
    instructions: 'Caderno oficial objetivo com 45 questões inéditas e tempo recomendado de 165 minutos.',
    shuffle: false,
    questionCount: 45,
    timeLimitMinutes: 165,
    questions: mockQuestions,
  });

  // Matéria linguagens_humanas (História) para testar o 2º perfil completo
  writeJson('historia/subject.json', {
    schemaVersion: 1,
    subjectId: 'historia',
    areaId: 'humanas',
    title: 'História',
    profile: 'linguagens_humanas',
    ankiDeck: 'ENEM::Historia',
    levels: [
      {
        id: 'n1',
        title: 'Nível 1',
        summary: 'Tempo histórico, fontes, cidadania antiga e formação do mundo moderno.',
        topics: [
          { id: 't00', kind: 'orientation', title: 'Comece por Aqui', summary: 'Leitura crítica de fontes históricas.', lessons: [] },
          {
            id: 't01',
            kind: 'study',
            title: 'Fontes Históricas, Memória e Patrimônio',
            summary: 'Conceitos fundamentais de historiografia e patrimônio no ENEM.',
            lessons: [
              {
                id: 'his-n1-t01-l01',
                title: 'Patrimônio Material, Imaterial e Memória Social',
                kind: 'study',
                estimatedMinutes: 25,
                file: 'levels/n1/t01/l01.json',
              },
            ],
            challenge: { questionCount: 10, passPercent: 70 },
          },
          { id: 't02', kind: 'study', title: 'Antiguidade Clássica', summary: 'Cidadania em Atenas e instituições romanas.', lessons: [], challenge: { questionCount: 10, passPercent: 70 } },
          { id: 't03', kind: 'study', title: 'Mundo Medieval e Moderno', summary: 'Feudalismo, renascimento e expansão marítima.', lessons: [], challenge: { questionCount: 10, passPercent: 70 } },
          { id: 'tfim', kind: 'orientation', title: 'Reta Final do Nível 1', summary: 'Checklist para o Exame de Progressão.', lessons: [] },
        ],
      },
      makeEmptyLevel('n2', 'História Nível 2'),
      makeEmptyLevel('n3', 'História Nível 3'),
    ],
  });

  const makeHumanasQuestion = (idx: number, answer: OptionLetter): QuestionHumanas => {
    const traps = ['extrapolacao', 'reducionismo', 'anacronismo', 'contradicao', 'senso_comum'] as const;
    const da = {} as QuestionHumanas['distractorAnalysis'];
    OPTION_LETTERS.forEach((letter, lIdx) => {
      if (letter === answer) {
        da[letter] = {
          isCorrect: true,
          explanation: `Na questão ${idx}, a alternativa ${letter} articula corretamente o documento citado à preservação da identidade coletiva dos grupos sociais.`,
        };
      } else {
        da[letter] = {
          isCorrect: false,
          trapKind: traps[lIdx % traps.length],
          explanation: `Na questão ${idx}, o distrator ${letter} falha por incorrer na armadilha ${traps[lIdx % traps.length]}, distorcendo o recorte temporal e conceitual do excerto.`,
        };
      }
    });

    return {
      id: `his-n1-t01-l01-q0${idx}`,
      stage: 'enem',
      use: ['practice', 'quiz'],
      difficulty: idx <= 2 ? 'facil' : idx <= 5 ? 'medio' : 'dificil',
      matrixRef: 'CHT-C1-H1',
      context: `Documento historiográfico número ${idx}: O reconhecimento dos saberes tradicionais, festas populares e modos de fazer como patrimônio cultural amplia a noção de memória para além dos monumentos de pedra e cal da elite.`,
      sourceCitation: `IPHAN. Dossiê de Patrimônio Imaterial Brasileiro, registro didático ${idx}, 2024.`,
      command: `Com base na leitura do registro ${idx}, a política pública descrita tem como objetivo historiográfico central:`,
      options: {
        A: `Valorizar práticas culturais identitárias historicamente invisibilizadas no registro ${idx}.`,
        B: `Substituir integralmente os museus físicos por acervos privados estrangeiros no caso ${idx}.`,
        C: `Hierarquizar manifestações eruditas europeias acima das tradições populares locais no item ${idx}.`,
        D: `Eliminar todas as transformações históricas das festas regionais desde o período colonial ${idx}.`,
        E: `Restringir o conceito jurídico de patrimônio apenas às edificações militares imperiais ${idx}.`,
      },
      answer,
      resolutionSummary: `O texto ${idx} evidencia a democratização da memória nacional ao legitimar saberes e práticas imateriais de grupos populares.`,
      distractorAnalysis: da,
    };
  };

  writeJson('historia/levels/n1/t01/l01.json', {
    id: 'his-n1-t01-l01',
    subjectId: 'historia',
    levelId: 'n1',
    topicId: 't01',
    kind: 'study',
    profile: 'linguagens_humanas',
    title: 'Patrimônio Material, Imaterial e Memória Social',
    subtitle: 'Como o ENEM cobra disputas de memória, identidade e preservação cultural',
    estimatedMinutes: 25,
    pomodoros: 1,
    learningGoals: [
      'Diferenciar patrimônio cultural material e imaterial segundo a Constituição de 1988.',
      'Identificar disputas de memória e silenciamentos históricos em fontes cobradas pelo INEP.',
    ],
    coreConcepts: {
      contextFrame: 'A ampliação do conceito antropológico de cultura no século XX deslocou o foco exclusivo dos monumentos oficiais para os saberes e celebrações dos diversos grupos formadores da sociedade.',
      concepts: [
        {
          title: 'Patrimônio Cultural Material vs. Imaterial',
          explanation: 'Enquanto o tombamento protege bens físicos edificados ou arqueológicos, o registro salvaguarda saberes, ofícios, celebrações e formas de expressão vivas.',
          keyTerms: [
            { term: 'Tombamento', definition: 'Instrumento jurídico de proteção voltado à conservação de bens culturais materiais.' },
            { term: 'Registro Imaterial', definition: 'Reconhecimento oficial de saberes, festas e modos de fazer em constante recriação comunitária.' },
          ],
        },
      ],
      enemAngle: 'O ENEM cobra recorrentemente o patrimônio imaterial como ferramenta de cidadania e reconhecimento de populações indígenas, afro-brasileiras e ribeirinhas.',
    },
    relationMap: {
      mode: 'comparison',
      title: 'Instrumentos de Salvaguarda Cultural no Brasil',
      items: ['Patrimônio Material', 'Patrimônio Imaterial'],
      rows: [
        { criterion: 'Natureza do bem', values: ['Edificações, sítios urbanos e acervos físicos', 'Saberes, celebrações, rituais e modos de fazer'] },
        { criterion: 'Instrumento legal (IPHAN)', values: ['Tombamento e conservação física', 'Registro em Livros de Saberes e Celebrações'] },
      ],
    },
    sourceAnalyses: [
      {
        id: 'his-n1-t01-l01-sa01',
        title: 'Artigo 216 da Constituição Federal de 1988',
        sourceText: 'Constituem patrimônio cultural brasileiro os bens de natureza material e imaterial, tomados individualmente ou em conjunto, portadores de referência à identidade, à ação, à memória dos diferentes grupos formadores da sociedade brasileira.',
        citation: 'BRASIL. Constituição da República Federativa do Brasil, art. 216, 1988.',
        contextClues: ['"material e imaterial"', '"diferentes grupos formadores da sociedade brasileira"'],
        guidedReading: {
          voiceAndContext: 'Texto constitucional promulgado na redemocratização brasileira de 1988.',
          centralThesis: 'Pluralização jurídica do patrimônio nacional para incluir práticas imateriais de todos os grupos sociais.',
          conceptLink: 'Conecta-se diretamente à superação da historiografia elitista centrada apenas em heróis e monumentos oficiais.',
        },
      },
    ],
    enemQuestions: [
      makeHumanasQuestion(1, 'A'),
      makeHumanasQuestion(2, 'B'),
      makeHumanasQuestion(3, 'C'),
      makeHumanasQuestion(4, 'D'),
      makeHumanasQuestion(5, 'E'),
      makeHumanasQuestion(6, 'A'),
    ],
    ankiCards: [
      {
        id: 'his-n1-t01-l01-c01',
        kind: 'relacao',
        front: 'Patrimônio Material vs. Patrimônio Imaterial: qual o instrumento do IPHAN para cada um?',
        back: '**Material:** Tombamento (conserva o bem físico). **Imaterial:** Registro (salvaguarda saberes e celebrações vivas).',
      },
      {
        id: 'his-n1-t01-l01-c02',
        kind: 'marco',
        front: 'Qual marco legal consolidou o patrimônio imaterial dos diversos grupos formadores no Brasil?',
        back: 'O Artigo 216 da Constituição Federal de 1988 (regulamentado pelo Decreto 3.551/2000).',
      },
      {
        id: 'his-n1-t01-l01-c03',
        kind: 'definicao',
        front: 'O que caracteriza a memória social nos estudos históricos cobrados pelo ENEM?',
        back: 'Construção coletiva e seletiva em disputa constante entre grupos sociais pelo que deve ser lembrado ou silenciado.',
      },
      {
        id: 'his-n1-t01-l01-c04',
        kind: 'pegadinha',
        front: 'Cuidado ENEM: registrar um patrimônio imaterial significa "congelar" a tradição sem mudanças?',
        back: '**Não:** práticas imateriais são dinâmicas e recriadas continuamente pelas comunidades detentoras.',
      },
    ],
  });
}

function runSelfTests(): void {
  console.log('🧪 Iniciando suíte de testes de injeção de erro (8 camadas bloqueantes)...\n');

  interface TestCase {
    name: string;
    expectedLayer: ValidationLayer;
    expectedCode: string;
    mutate: (dir: string) => void;
  }

  const mutateJson = (dir: string, rel: string, mutator: (obj: any) => void) => {
    const p = path.join(dir, rel);
    const data = JSON.parse(fs.readFileSync(p, 'utf-8'));
    mutator(data);
    fs.writeFileSync(p, JSON.stringify(data, null, 2), 'utf-8');
  };

  // 0. Teste Baseline Positivo
  const baselineDir = fs.mkdtempSync(path.join(os.tmpdir(), 'alpha-enem-base-'));
  try {
    buildValidFixtureTree(baselineDir);
    const baseRes = validateEnemDirectory(baselineDir, { strict: true });
    if (!baseRes.ok) {
      console.error('❌ Falha inesperada na árvore baseline válida:', baseRes.errors, baseRes.warnings);
      process.exit(1);
    }
    console.log(
      `  ✅ [Baseline Válido] 0 erros, 0 avisos (lições=${baseRes.stats.lessonsChecked}, questões=${baseRes.stats.questionsChecked}, LaTeX=${baseRes.stats.latexExpressionsCompiled}, Anki=${baseRes.stats.ankiCardsChecked}, SVGs=${baseRes.stats.svgsChecked})`
    );
  } finally {
    fs.rmSync(baselineDir, { recursive: true, force: true });
  }

  const testCases: TestCase[] = [
    // CAMADA 1
    {
      name: 'Camada 1A — Arquivo JSON referenciado inexistente em disco',
      expectedLayer: 1,
      expectedCode: 'L1_MISSING_FILE',
      mutate: (dir) => {
        fs.unlinkSync(path.join(dir, 'matematica/levels/n1/t01/l01.json'));
      },
    },
    {
      name: 'Camada 1B — Arquivo JSON órfão em levels/ fora do subject.json',
      expectedLayer: 1,
      expectedCode: 'L1_ORPHAN_JSON',
      mutate: (dir) => {
        fs.writeFileSync(path.join(dir, 'matematica/levels/n1/t01/l99.json'), '{"orphan":true}', 'utf-8');
      },
    },
    {
      name: 'Camada 1C — ID de lição fora do padrão canônico <sub3>-<nivel>-t<NN>-l<MM>',
      expectedLayer: 1,
      expectedCode: 'L1_INVALID_ID_PATTERN',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.id = 'matematica-nivel1-licao1';
        });
      },
    },
    {
      name: 'Camada 1D — ID globalmente duplicado entre questões',
      expectedLayer: 1,
      expectedCode: 'L1_DUPLICATE_ID',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.enemQuestions[1].id = d.enemQuestions[0].id;
        });
      },
    },

    // CAMADA 2
    {
      name: 'Camada 2A — Violação de perfil (matéria exatas_natureza usando linguagens_humanas)',
      expectedLayer: 2,
      expectedCode: 'L2_PROFILE_MISMATCH',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.profile = 'linguagens_humanas';
        });
      },
    },
    {
      name: 'Camada 2B — Violação de lição de orientação (uso de "quiz" no banco)',
      expectedLayer: 2,
      expectedCode: 'L2_ZOD_SCHEMA',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t00/l01.json', (d) => {
          d.fixationExercises[0].use = ['practice', 'quiz'];
        });
      },
    },
    {
      name: 'Camada 2C — Matéria sem os 3 Níveis simétricos obrigatórios (Decisão 3)',
      expectedLayer: 2,
      expectedCode: 'L2_ZOD_SCHEMA',
      mutate: (dir) => {
        mutateJson(dir, 'historia/subject.json', (d) => {
          d.levels = d.levels.slice(0, 2);
        });
      },
    },
    {
      name: 'Camada 2D — Simulado contendo matéria fora da Área (ex.: Física em Matemática)',
      expectedLayer: 2,
      expectedCode: 'L2_ZOD_SCHEMA',
      mutate: (dir) => {
        mutateJson(dir, 'simulados/matematica/enem-mat-01.json', (d) => {
          d.questions[0].subjectId = 'fisica';
        });
      },
    },

    // CAMADA 3
    {
      name: 'Camada 3A — Erro de sintaxe LaTeX real detectado pelo KaTeX (chave não fechada)',
      expectedLayer: 3,
      expectedCode: 'L3_KATEX_ERROR',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.workedExamples[0].steps[0].expression = '$k = \\frac{45}{30$';
        });
      },
    },
    {
      name: 'Camada 3B — Cifrão monetário R$ não escapado como R\\$',
      expectedLayer: 3,
      expectedCode: 'L3_UNESCAPED_CURRENCY',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.workedExamples[0].statement = 'Uma gráfica cobra R$ 45,00 por lote impresso.';
        });
      },
    },
    {
      name: 'Camada 3C — Macro LaTeX inexistente em bloco equation',
      expectedLayer: 3,
      expectedCode: 'L3_KATEX_ERROR',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.theory.blocks[1].latex = 'y = \\macroInexistenteAlpha{x}';
        });
      },
    },

    // CAMADA 4
    {
      name: 'Camada 4A — Alternativas A–E duplicadas na mesma questão',
      expectedLayer: 4,
      expectedCode: 'L4_DUPLICATE_OPTIONS',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.enemQuestions[0].options.D = d.enemQuestions[0].options.B;
        });
      },
    },
    {
      name: 'Camada 4B — Resolução contendo placeholder ("TODO" / "em breve")',
      expectedLayer: 4,
      expectedCode: 'L4_PLACEHOLDER_TEXT',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.enemQuestions[0].resolution =
            'TODO: detalhar a passagem final desta questão contextualizada com calma na revisão.';
        });
      },
    },
    {
      name: 'Camada 4C — Distratores de Linguagens/Humanas com explicações copiadas/repetidas',
      expectedLayer: 4,
      expectedCode: 'L4_DISTRACTOR_DUPLICATE',
      mutate: (dir) => {
        mutateJson(dir, 'historia/levels/n1/t01/l01.json', (d) => {
          d.enemQuestions[0].distractorAnalysis.C.explanation =
            d.enemQuestions[0].distractorAnalysis.B.explanation;
        });
      },
    },
    {
      name: 'Camada 4D — Desbalanceamento de gabaritos (> 35% na mesma letra em Simulado)',
      expectedLayer: 4,
      expectedCode: 'L4_ANSWER_IMBALANCE',
      mutate: (dir) => {
        mutateJson(dir, 'simulados/matematica/enem-mat-01.json', (d) => {
          for (let i = 0; i < 25; i++) {
            d.questions[i].question.answer = 'A';
          }
        });
      },
    },

    // CAMADA 5
    {
      name: 'Camada 5A — Palavras proibidas "curso" e "aula"',
      expectedLayer: 5,
      expectedCode: 'L5_BANNED_WORD',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.theory.hook = 'Neste curso completo, esta aula mostra como dominar proporções.';
        });
      },
    },
    {
      name: 'Camada 5B — Palavra proibida "série" em sentido escolar/geral',
      expectedLayer: 5,
      expectedCode: 'L5_BANNED_SERIE',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.theory.hook = 'Conteúdo cobrado desde a 3ª série e revisado nesta série de exercícios.';
        });
      },
    },
    {
      name: 'Camada 5C — Allowlist fechada: "série geométrica" bloqueada em trackKind="enem" (reservada a especiais/)',
      expectedLayer: 5,
      expectedCode: 'L5_BANNED_SERIE',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.theory.hook = 'Calcularemos o limite formal de uma série geométrica convergente.';
        });
      },
    },
    {
      name: 'Camada 5D — Expressão de ensino passivo / vídeo ("assista ao vídeo")',
      expectedLayer: 5,
      expectedCode: 'L5_PASSIVE_TEACHING',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.enemTraps[0].fix = 'Se tiver dúvida, assista ao vídeo complementar e fale com o tutor.';
        });
      },
    },
    {
      name: 'Camada 5E — Linguagem escolar proibida ("Ensino Médio", "3º ano", "escola")',
      expectedLayer: 5,
      expectedCode: 'L5_SCHOOL_LANGUAGE',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.theory.hook = 'Este tópico substitui o conteúdo visto na escola durante o 1º ano do Ensino Médio.';
        });
      },
    },

    // CAMADA 6
    {
      name: 'Camada 6A — Cartão Anki longo (frente > 160 chars / verso > 280 chars)',
      expectedLayer: 6,
      expectedCode: 'L6_ANKI_LENGTH',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.ankiCards[0].front = 'Qual é a explicação detalhada '.repeat(8);
        });
      },
    },
    {
      name: 'Camada 6B — Verso do cartão Anki com mais de 3 linhas',
      expectedLayer: 6,
      expectedCode: 'L6_ANKI_LINES',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.ankiCards[0].back = 'Linha 1\nLinha 2\nLinha 3\nLinha 4 proibida';
        });
      },
    },
    {
      name: 'Camada 6C — Cartão Anki com frente duplicada na mesma matéria',
      expectedLayer: 6,
      expectedCode: 'L6_ANKI_DUPLICATE',
      mutate: (dir) => {
        mutateJson(dir, 'matematica/levels/n1/t01/l01.json', (d) => {
          d.ankiCards[1].front = d.ankiCards[0].front;
        });
      },
    },

    // CAMADA 7
    {
      name: 'Camada 7A — Imagem raster (.png) proibida em content/enem/',
      expectedLayer: 7,
      expectedCode: 'L7_FORBIDDEN_MEDIA',
      mutate: (dir) => {
        fs.writeFileSync(path.join(dir, 'matematica/figures/proibido.png'), Buffer.from([0x89, 0x50, 0x4e, 0x47]));
      },
    },
    {
      name: 'Camada 7B — SVG acima de 5 KB bloqueado no modo --strict (Decisão 5)',
      expectedLayer: 7,
      expectedCode: 'L7_SVG_SIZE',
      mutate: (dir) => {
        const padding = '<!-- comentario vetorial extenso -->'.repeat(160);
        fs.writeFileSync(
          path.join(dir, 'matematica/figures/reta-proporcao.svg'),
          `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 50">${padding}<line x1="0" y1="25" x2="100" y2="25" stroke="currentColor"/></svg>`,
          'utf-8'
        );
      },
    },
    {
      name: 'Camada 7C — SVG incompatível com Dark Mode (fundo branco #ffffff fixo)',
      expectedLayer: 7,
      expectedCode: 'L7_SVG_DARK_MODE',
      mutate: (dir) => {
        fs.writeFileSync(
          path.join(dir, 'matematica/figures/reta-proporcao.svg'),
          `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 50"><rect width="100" height="50" fill="#ffffff"/><line x1="0" y1="25" x2="100" y2="25" stroke="currentColor"/></svg>`,
          'utf-8'
        );
      },
    },
    {
      name: 'Camada 7D — SVG sem viewBox e com tag proibida <script>/<image>',
      expectedLayer: 7,
      expectedCode: 'L7_SVG_STRUCTURE',
      mutate: (dir) => {
        fs.writeFileSync(
          path.join(dir, 'matematica/figures/reta-proporcao.svg'),
          `<svg xmlns="http://www.w3.org/2000/svg" width="100" height="50"><script>alert(1)</script></svg>`,
          'utf-8'
        );
      },
    },

    // CAMADA 8
    {
      name: 'Camada 8A — Violação de ineditismo: Simulado copiando enunciado de Lição com outro ID',
      expectedLayer: 8,
      expectedCode: 'L8_MOCK_DUPLICATE_STEM',
      mutate: (dir) => {
        const lesson = JSON.parse(fs.readFileSync(path.join(dir, 'matematica/levels/n1/t01/l01.json'), 'utf-8'));
        mutateJson(dir, 'simulados/matematica/enem-mat-01.json', (d) => {
          d.questions[10].question.context = lesson.enemQuestions[0].context;
          d.questions[10].question.command = lesson.enemQuestions[0].command;
        });
      },
    },
    {
      name: 'Camada 8B — Violação de ineditismo: Simulado reutilizando ID de questão de Lição',
      expectedLayer: 8,
      expectedCode: 'L8_MOCK_DUPLICATE_ID',
      mutate: (dir) => {
        mutateJson(dir, 'simulados/matematica/enem-mat-01.json', (d) => {
          d.questions[5].question.id = 'mat-n1-t01-l01-q01';
        });
      },
    },
  ];

  let passed = 0;
  for (const tc of testCases) {
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'alpha-enem-inj-'));
    try {
      buildValidFixtureTree(tmp);
      tc.mutate(tmp);
      const res = validateEnemDirectory(tmp, { strict: true });
      const allIssues = [...res.errors, ...res.warnings];
      const matched = allIssues.find(
        (iss) => iss.layer === tc.expectedLayer && iss.code === tc.expectedCode
      );
      if (res.ok || !matched) {
        console.error(`  ❌ FALHOU: ${tc.name}`);
        console.error(`     Esperado: layer=${tc.expectedLayer}, code=${tc.expectedCode}`);
        console.error(`     Recebido:`, allIssues);
        process.exit(1);
      }
      passed++;
      console.log(`  ✅ [${tc.expectedCode}] ${tc.name}`);
    } finally {
      fs.rmSync(tmp, { recursive: true, force: true });
    }
  }

  // Teste extra: confirma que em trackKind="ita_ime" (`especiais/`), "série geométrica" passa na allowlist estendida!
  const espTmp = fs.mkdtempSync(path.join(os.tmpdir(), 'alpha-especiais-'));
  try {
    buildValidFixtureTree(espTmp);
    mutateJson(espTmp, 'manifest.json', (m) => {
      m.trackKind = 'ita_ime';
    });
    mutateJson(espTmp, 'matematica/levels/n1/t01/l01.json', (d) => {
      d.theory.hook = 'No módulo avançado estudamos a convergência da série geométrica e da série numérica.';
    });
    const espRes = validateEnemDirectory(espTmp, { strict: true });
    if (!espRes.ok) {
      console.error('  ❌ FALHOU gancho especiais/ para série geométrica/numérica:', espRes.errors, espRes.warnings);
      process.exit(1);
    }
    console.log(
      '  ✅ [Gancho especiais/] "série geométrica" e "série numérica" aceitas automaticamente em trackKind="ita_ime"\n'
    );
  } finally {
    fs.rmSync(espTmp, { recursive: true, force: true });
  }

  console.log(`🎯 Todos os ${passed}/${testCases.length} testes de injeção de erro + baseline + gancho especiais/ passaram com 100% de precisão!`);
}

/* ═══════════════════════════ Interface CLI ═══════════════════════════ */

function parseCliArgs(argv: string[]) {
  let strict = false;
  let selfTest = false;
  let subjectFilter: EnemSubjectId | undefined;
  let rootDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../content/enem');

  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === '--strict') {
      strict = true;
    } else if (arg === '--self-test') {
      selfTest = true;
    } else if (arg === '--subject') {
      const val = argv[++i];
      const parsed = EnemSubjectIdSchema.safeParse(val);
      if (!parsed.success) {
        console.error(`Matéria inválida em --subject: "${val ?? ''}".`);
        process.exit(2);
      }
      subjectFilter = parsed.data;
    } else if (arg === '--root') {
      const val = argv[++i];
      if (!val) {
        console.error('Informe um diretório após --root.');
        process.exit(2);
      }
      rootDir = path.resolve(val);
    }
  }

  return { strict, selfTest, subjectFilter, rootDir };
}

function main() {
  const { strict, selfTest, subjectFilter, rootDir } = parseCliArgs(process.argv.slice(2));

  if (selfTest) {
    runSelfTests();
    return;
  }

  const result = validateEnemDirectory(rootDir, { strict, subjectFilter });

  console.log(`\n🔎 Validador ENEM (${strict ? 'MODO ESTRITO' : 'modo padrão'}) — Raiz: ${rootDir}`);
  console.log(
    `   Matérias: ${result.stats.publishedSubjects} publicada(s), ${result.stats.emBreveSubjects} em breve | ` +
      `Lições: ${result.stats.lessonsChecked} | Exames: ${result.stats.progressionExamsChecked} | ` +
      `Simulados: ${result.stats.mockExamsChecked} | Questões: ${result.stats.questionsChecked} | ` +
      `Anki: ${result.stats.ankiCardsChecked} | LaTeX: ${result.stats.latexExpressionsCompiled} | SVGs: ${result.stats.svgsChecked}\n`
  );

  for (const err of result.errors) {
    const loc = err.jsonPath ? `${err.file}#${err.jsonPath}` : err.file;
    console.error(`❌ [ERRO][Camada ${err.layer} · ${err.code}] ${loc}\n   └─ ${err.message}`);
  }

  for (const warn of result.warnings) {
    const loc = warn.jsonPath ? `${warn.file}#${warn.jsonPath}` : warn.file;
    console.warn(`⚠️ [AVISO][Camada ${warn.layer} · ${warn.code}] ${loc}\n   └─ ${warn.message}`);
  }

  if (result.ok) {
    console.log(`✅ Validação concluída com sucesso: ${result.errors.length} erro(s), ${result.warnings.length} aviso(s).`);
    process.exit(0);
  } else {
    console.error(
      `\n🚫 Validação reprovada: ${result.errors.length} erro(s), ${result.warnings.length} aviso(s)${
        strict && result.errors.length === 0 ? ' (avisos bloqueiam no modo --strict)' : ''
      }.`
    );
    process.exit(1);
  }
}

const isDirectExecution =
  process.argv[1] !== undefined && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));

if (isDirectExecution) {
  main();
}
