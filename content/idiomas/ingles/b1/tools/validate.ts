/**
 * Validador do pacote Alpha Inglês — Nível Intermediário (B1). Regras em docs/grades/idiomas/GRADE-EN-B1.md (D8).
 *
 *   npx tsx tools/validate.ts [--strict] [--root <pacote>] [--a1 <content/en do A1>] [--a2 <content/en do A2>]
 *
 * Herda as regras do A1 e do A2 (schema v3, orientação, carga cognitiva, IPA, frases corretas e completas, Anki por
 * lista explícita, terminologia, sem Markdown em tabelas e frases, escuta idêntica ao áudio, concordância, erros
 * típicos do A2) e acrescenta:
 *  - LISTA BRANCA LÉXICA POR LIÇÃO contra o A1 + o A2 (só leitura) + vocábulos do B1 já ensinados + o LEX da lição;
 *    marcadores de derivação (+ness, +ful, +less, +ment, +tion, un+, dis+, re+) só a partir da lição que os ensina;
 *  - gates estruturais do B1 por lição, estruturas do B2 barradas e os erros típicos de brasileiro do B1;
 *  - unicidade contra o A1 e o A2 (vocábulo, id, cartão de frase e phrasal verb), trilha phrasal-verbs a partir do 46;
 *  - vozes por Tópico (os 6 + Kate no T8-l5/T14-l6 e Carmen no T13), idades e dias da semana coerentes com 2028;
 *  - T16, Exame de Progressão e Simulados B1 Preliminary (ativados quando os arquivos existirem, no fechamento).
 * No modo --strict, avisos também reprovam.
 */
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';
import {
  AnkiConfig, AssessmentConfig, checkLessonLoad, checkOrientationLesson, Exam, Lesson, PedagogyConfig, ScriptConfig, SeriesIndex, Track,
} from '../schema/index';

const args = process.argv.slice(2);
const opt = (name: string, def: string) => (args.includes(name) ? resolve(args[args.lastIndexOf(name) + 1]) : def);
const PKG = opt('--root', join(import.meta.dirname, '..'));
const ROOT = join(PKG, 'content', 'en');
const A1 = opt('--a1', join(import.meta.dirname, '..', '..', 'a1', 'content', 'en'));
const A2 = opt('--a2', join(import.meta.dirname, '..', '..', 'a2', 'content', 'en'));
const SID = 'intermediario';
const strict = args.includes('--strict');
const errors: string[] = [];
const warnings: string[] = [];
const err = (where: string, msg: string) => errors.push(`✗ ${where}: ${msg}`);
const warn = (where: string, msg: string) => warnings.push(`⚠ ${where}: ${msg}`);
const readAt = (base: string, rel: string) => JSON.parse(readFileSync(join(base, rel), 'utf8'));
const read = (rel: string) => readAt(ROOT, rel);

/* ─────────── configuração do manifesto ─────────── */
const cfg = read('_producao/manifest-en-config.json');
for (const [name, schema, value] of [
  ['anki', AnkiConfig, cfg.anki], ['pedagogy', PedagogyConfig, cfg.pedagogy],
  ['assessment', AssessmentConfig, cfg.assessment], ['script', ScriptConfig, cfg.script],
] as const) {
  const r = (schema as any).safeParse(value);
  if (!r.success) r.error.issues.forEach((i: any) => err(`manifesto.${name}`, `${i.path.join('.')}: ${i.message}`));
}
if (cfg.assessment?.vocabularyQuestions?.includes('reading')) err('manifesto.assessment', 'o inglês não usa questões de leitura (reading)');
if (cfg.anki?.decks?.map((d: any) => d.name).join('|') !== 'Frases|Vocabulario') err('manifesto.anki', 'subbaralhos Ingles::Frases e Ingles::Vocabulario');
const pedagogy = PedagogyConfig.parse(cfg.pedagogy);
const vocabKinds = cfg.assessment.vocabularyQuestions.length as number;

/* ─────────── utilidades ─────────── */
const words = (s: string) => s.split(/\s+/).filter((t) => /[A-Za-z0-9]/.test(t));
const norm = (s: string) => s.toLowerCase().replace(/[’]/g, "'").replace(/[.,!?;:"()…]/g, '').replace(/\s+/g, ' ').trim();
const STUDENT_TERMS: [RegExp, string][] = [
  [/\bs[ée]ries?\b/i, 'use "Nível" (nunca "Série") nos textos do aluno'],
  [/\bcursos?\b/i, 'o produto é um "método"/"guia autodidata", não "curso"'],
  [/\b(video)?aulas?\b/i, 'sem "aula"/"videoaula": o produto é um método autodidata'],
];
function walkStrings(v: unknown, cb: (s: string, path: string) => void, path = '') {
  if (typeof v === 'string') cb(v, path);
  else if (Array.isArray(v)) v.forEach((x, i) => walkStrings(x, cb, `${path}[${i}]`));
  else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) walkStrings(x, cb, path ? `${path}.${k}` : k);
}
type Pos = { t: number; l: number };
/** Liberado? Tópico posterior, ou o mesmo Tópico a partir da lição indicada. */
const reached = (p: Pos, t: number, l = 0) => p.t > t || (p.t === t && p.l >= l);
const posLabel = (p: Pos) => `T${p.t}-l${p.l}`;

/* ─────────── lista branca léxica ─────────── */
const tokenize = (s: string) => (s.replace(/[’]/g, "'").replace(/(\d)(s|st|nd|rd|th)\b/g, '$1').match(/[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'-]*/g) ?? [])
  .map((t) => t.toLowerCase().replace(/^'+|'+$/g, ''))
  .flatMap((t) => (/^[a-z](-[a-z])+$/.test(t) ? [] : t.split('-'))) // letras soletradas (B-I-A) não contam
  .filter(Boolean);
/** Recursos do A2 (já liberados no B1) e marcadores de derivação do B1 (liberados pelo LEX do T11-l3). */
const A2_FEATURES = ['+ed', '+er', '+est', '+ly', "'ve", "'ll"];
const B1_FEATURES = ['+ness', '+ful', '+less', '+ment', '+tion', 'un+', 'dis+', 're+'];
const FEATURES = new Set([...A2_FEATURES, ...B1_FEATURES]);
const dbl = (w: string) => w.length > 3 && w.at(-1) === w.at(-2);
function known(w: string, allowed: Set<string>, depth = 0): boolean {
  if (allowed.has(w)) return true;
  if (depth > 2) return false;
  const c = w.match(/^(.+)'(s|m|re|ve|ll|d)$/);
  if (c) {
    if (c[2] === 've' && !allowed.has("'ve")) return false;
    if (c[2] === 'll' && !allowed.has("'ll")) return false;
    return known(c[1], allowed, depth + 1);
  }
  const cands: string[] = [];
  if (w.endsWith('s')) cands.push(w.slice(0, -1));
  if (w.endsWith('es')) cands.push(w.slice(0, -2));
  if (w.endsWith('ies')) cands.push(w.slice(0, -3) + 'y');
  if (w.endsWith('ing')) { const s = w.slice(0, -3); cands.push(s, s + 'e'); if (dbl(s)) cands.push(s.slice(0, -1)); }
  if (allowed.has('+ed') && w.endsWith('ed')) {
    const s = w.slice(0, -2); cands.push(s, w.slice(0, -1));
    if (w.endsWith('ied')) cands.push(w.slice(0, -3) + 'y');
    if (dbl(s)) cands.push(s.slice(0, -1));
  }
  for (const [suf, feat] of [['est', '+est'], ['er', '+er']] as const) if (allowed.has(feat) && w.endsWith(suf)) {
    const s = w.slice(0, -suf.length); cands.push(s, s + 'e');
    if (w.endsWith('i' + suf)) cands.push(w.slice(0, -suf.length - 1) + 'y');
    if (dbl(s)) cands.push(s.slice(0, -1));
  }
  if (allowed.has('+ly') && w.endsWith('ly')) { cands.push(w.slice(0, -2)); if (w.endsWith('ily')) cands.push(w.slice(0, -3) + 'y'); }
  // derivação do B1 (T11-l3)
  for (const [suf, feat] of [['ness', '+ness'], ['ful', '+ful'], ['less', '+less'], ['ment', '+ment']] as const) if (allowed.has(feat) && w.endsWith(suf)) {
    const s = w.slice(0, -suf.length); cands.push(s); if (s.endsWith('i')) cands.push(s.slice(0, -1) + 'y');
  }
  if (allowed.has('+tion') && w.endsWith('tion')) { const s = w.replace(/a?tion$/, ''); cands.push(s, s + 'e', w.slice(0, -3), w.slice(0, -3) + 'e'); }
  const sub = cands.filter((x) => x.length > 1);
  if (sub.some((x) => allowed.has(x))) return true;
  for (const [pre, feat] of [['un', 'un+'], ['dis', 'dis+'], ['re', 're+']] as const)
    if (allowed.has(feat) && w.startsWith(pre) && w.length > pre.length + 2 && known(w.slice(pre.length), allowed, depth + 1)) return true;
  if (B1_FEATURES.some((f) => allowed.has(f))) return sub.some((x) => x !== w && known(x, allowed, depth + 1));
  return false;
}
function lexCheck(where: string, text: string, allowed: Set<string>, p: Pos) {
  for (const t of new Set(tokenize(text))) if (!known(t, allowed)) err(where, `palavra fora da lista branca "${t}" (ainda não foi ensinada até ${posLabel(p)}) → "${text}"`);
}

/* ─────────── escopo gramatical do B1 ─────────── */
const IRREG_PP = 'been|gone|seen|eaten|done|taken|given|written|known|met|made|had|bought|brought|read|heard|lost|found|left|told|said|come|become|begun|broken|forgotten|drunk|sung|swum|run|flown|worn|sold|spent|slept|thought|won|ridden|driven|spoken|stolen|built|paid|sent|grown|thrown|fallen|chosen|kept|felt|put|cut|hurt|shut|set|understood|taught|caught|held|hung|burnt|burned|sat|stood|lent|lain|woken|forgiven|got|gotten';
const PP_RE = `(?:${IRREG_PP}|[a-z]+ed)`;
/** -ed que não é particípio (base terminada em -ed, substantivos e adjetivos). */
const ED_BASE = new Set(['need', 'bed', 'red', 'feed', 'speed', 'hundred', 'ted', 'fred', 'seed', 'shed', 'bleed', 'proceed', 'ed']);
/** Particípios usados como adjetivo depois de be (não são voz passiva). */
const ADJ_PART = new Set(['born', 'married', 'closed', 'tired', 'interested', 'bored', 'excited', 'surprised', 'worried', 'scared', 'relaxed',
  'crowded', 'located', 'retired', 'lost', 'broken', 'gone', 'done', 'called', 'finished', 'pleased', 'delayed', 'united', 'named', 'dressed',
  'frightened', 'embarrassed', 'opened', 'stressed', 'confused', 'disappointed', 'amazed', 'shocked', 'terrified', 'organized', 'qualified', 'involved',
  'allowed', 'supposed', 'divorced', 'engaged', 'packed', 'booked', 'sold', 'hurt', 'used', 'fed', 'stuck', 'addicted', 'motivated', 'determined', 'satisfied', 'focused', 'exhausted']);
const ING_ADJ = new Set(['boring', 'interesting', 'amazing', 'exciting', 'morning', 'evening', 'nothing', 'something', 'anything', 'everything',
  'thing', 'king', 'ring', 'spring', 'bring', 'sing', 'swing', 'wing', 'string', 'sting', 'building', 'ceiling', 'living', 'thanksgiving', 'surprising',
  'tiring', 'relaxing', 'frightening', 'worrying', 'stressful', 'shocking', 'disappointing', 'confusing', 'embarrassing', 'annoying', 'during', 'evening']);
/** Passado e particípio dos irregulares (para conferir a frase de exemplo do vocábulo). */
const IRREG_FORMS: Record<string, string[]> = {
  go: ['went', 'gone'], get: ['got', 'gotten'], give: ['gave', 'given'], come: ['came'], take: ['took', 'taken'], make: ['made'],
  forget: ['forgot', 'forgotten'], lose: ['lost'], grow: ['grew', 'grown'], become: ['became'], begin: ['began', 'begun'],
  break: ['broke', 'broken'], hurt: ['hurt'], win: ['won'], spend: ['spent'], lend: ['lent'], throw: ['threw', 'thrown'],
  find: ['found'], put: ['put'], lie: ['lay', 'lain'], fall: ['fell', 'fallen'], cut: ['cut'], keep: ['kept'], feel: ['felt'],
  run: ['ran'], set: ['set'], burn: ['burned', 'burnt'], hold: ['held'], hang: ['hung'], sell: ['sold'], see: ['saw', 'seen'],
  bring: ['brought'], catch: ['caught'], pay: ['paid'], quit: ['quit'], build: ['built'], choose: ['chose', 'chosen'],
  rebuild: ['rebuilt'], steal: ['stole', 'stolen'], spread: ['spread'], stand: ['stood'], hand: ['handed'], understand: ['understood'],
  wear: ['wore', 'worn'], write: ['wrote', 'written'], know: ['knew', 'known'], tell: ['told'], say: ['said'], leave: ['left'],
};
const isPart = (w: string) => new RegExp(`^${PP_RE}$`).test(w) && !(w.endsWith('ed') && ED_BASE.has(w.slice(0, -2)));
type Gate = { re: RegExp; at: [number, number]; what: string };
const GATES: Gate[] = [
  { re: /\bused to\s+[a-z]+|\buse to\s+[a-z]+/i, at: [1, 1], what: 'used to (T1-l1)' },
  { re: /\b(have|has|'ve|'s|haven't|hasn't)\s+(not\s+)?been\s+(?!(?:boring|interesting|amazing|exciting|surprising|relaxing|tiring|morning|evening|nothing|something|anything|everything)\b)[a-z]+ing\b/i, at: [1, 2], what: 'present perfect continuous (T1-l2)' },
  { re: new RegExp(`\\b(had|hadn't)\\s+(never\\s+|already\\s+|just\\s+|not\\s+)?(${IRREG_PP.replace('|had', '')}|[a-z]+ed)\\b|\\b(i|you|he|she|we|they|it)'d\\s+(never\\s+|already\\s+|just\\s+)?(${IRREG_PP.replace('|had', '')}|[a-z]+ed)\\b`, 'i'), at: [2, 1], what: 'past perfect (T2-l1)' },
  { re: /\bby the time\b/i, at: [2, 1], what: 'by the time (T2-l1)' },
  { re: /\b(be|been|being|am|is|are|was|were|'m|'re|'s|isn't|aren't|wasn't|weren't)\s+(not\s+)?able to\b|\bmanag(e|es|ed|ing) to\b/i, at: [3, 1], what: 'be able to / manage to (T3-l1)' },
  { re: /\b(want|wants|wanted|expect|expects|expected|ask|asks|asked|tell|tells|told|would like|'d like)\s+(me|you|him|her|us|them|bia|rafa|emma|tom|linda|sam)\s+(not\s+)?to\s+[a-z]+/i, at: [3, 2], what: 'verbo + objeto + to (T3-l2)' },
  { re: /\b(make|makes|made|making)\s+(me|you|him|her|us|them)\s+(wait|work|cry|laugh|feel|think|do|go|stay|clean|pay|study|run|eat|leave|come|try|change|sleep|stop)\b/i, at: [3, 2], what: 'make + objeto + verbo (T3-l2)' },
  { re: /\b(could|can) you tell me\s+(where|what|when|why|how|who|if|whether)\b|\bdo you know\s+(where|what|when|why|how|who|if|whether)\b/i, at: [3, 3], what: 'pergunta indireta (T3-l3)' },
  { re: /\b(person|people|man|men|woman|women|friend|friends|girl|boy|guy|teacher|doctor|students?|colleagues?|roommates?|landlord|owner|artists?|lawyers?|journalists?|architects?|dancers?|employees?|clients?|strangers?|residents?|someone|somebody|anyone|anybody|everyone|everybody|neighbor|boss|customer|designer|engineer|nurse|waiter|manager|kids?|children)\s+(who|that)\s+(?!(?:is|was)\s+(?:it|that|this)\b)[a-z']+/i, at: [4, 1], what: 'oração relativa com who/that (T4-l1)' },
  { re: /\b[a-z]+\s+which\s+[a-z']+/i, at: [4, 2], what: 'oração relativa com which (T4-l2)' },
  { re: /\b(?!(?:know|knows|knew|ask|asked|wonder|tell me|is|was)\b)[a-z]+\s+whose\s+[a-z]+/i, at: [4, 3], what: 'oração relativa com whose (T4-l3)' },
  { re: /\b(city|town|place|house|apartment|restaurant|street|neighborhood|room|park|café|cafe|country|village|building|office|store|club|school|hotel|beach|bar)\s+where\s+(i|you|he|she|we|they|it|my|your|his|her|our|their|the|a|people|bia|rafa|emma|tom|linda|sam)\b/i, at: [4, 3], what: 'oração relativa com where (T4-l3)' },
  { re: /\bthe\s+(day|year|time|month|moment|week|night|morning|summer|winter)\s+when\b/i, at: [4, 3], what: 'oração relativa com when (T4-l3)' },
  { re: /\b(would|'d)\s+rather\b|\bwould you mind\b|\bdo you mind if\b/i, at: [6, 4], what: "would rather / Would you mind…? (T6-l4)" },
  { re: /\bunless\b/i, at: [6, 3], what: 'unless (T6-l3)' },
  { re: /\b(said|told\s+(me|him|her|us|them|bia|rafa|emma|tom|linda|sam))\s+(that\s+)?(he|she|they|i|we|you|it|bia|rafa|emma|tom|linda|sam)\s+[a-z']+/i, at: [7, 1], what: 'discurso indireto (T7-l1)' },
  { re: /\basked\s+(me|him|her|us|them|bia|rafa|emma|tom|linda|sam)?\s*(if|whether|where|what|when|why|how|who)\b/i, at: [7, 3], what: 'pergunta relatada (T7-l3)' },
  { re: /\b(told|asked)\s+(me|him|her|us|them|bia|rafa|emma|tom|linda|sam)\s+not\s+to\b/i, at: [7, 4], what: 'ordem relatada com not to (T7-l4)' },
  { re: /\b(it|that|this|he|she|they|there|you)\s+(must|can't|cannot)\s+be\s+(?!(?:done|made|left|used|paid|sent|kept|cleaned|washed|fixed|turned)\b)[a-z]+/i, at: [8, 1], what: 'dedução com must/can\'t be (T8-l1)' },
  { re: /\bought to\b|\b(had|'d)\s+better\b/i, at: [8, 2], what: 'ought to / had better (T8-l2)' },
  { re: /\b(myself|yourself|himself|herself|itself|ourselves|yourselves|themselves)\b/i, at: [8, 3], what: 'pronomes reflexivos (T8-l3)' },
  { re: /\b(neither|either|each|both)\s+of\b/i, at: [8, 4], what: 'each/both/either/neither of (T8-l4)' },
  { re: /\b(turn|pick|take|put|give|throw|clean|call|fill|write|try|check|set|hand|make|pull|back|use|drop|sort|bring|pay|see|cheer|calm|warm|hang|look|cut)\s+(it|them|me|him|her|us)\s+(up|down|off|on|out|back|in|away|over)\b/i, at: [9, 2], what: 'phrasal verb separável com pronome no meio (T9-l2)' },
  { re: /,\s*(isn't|aren't|wasn't|weren't|don't|doesn't|didn't|won't|can't|haven't|hasn't|is|are|was|were|do|does|did|will|can|have|has)\s+(it|he|she|they|you|we|i|there)\s*\?/i, at: [9, 3], what: 'question tag (T9-l3)' },
  { re: /\b(have|has|had|having|get|gets|got|getting)\s+(my|your|his|her|our|their|the)\s+([a-z]+\s+)?(cut|fixed|repaired|cleaned|checked|painted|washed|delivered|changed|installed|done)\b/i, at: [9, 4], what: 'have/get something done (T9-l4)' },
  { re: /\b(remember|remembers|remembered|stop|stops|stopped|try|tries|tried)\s+(?!(?:something|anything|nothing|everything|morning|evening|thing)\b)[a-z]+ing\b|\bstop(s|ped)?\s+to\s+[a-z]+/i, at: [11, 1], what: 'remember/stop/try + -ing ou to (T11-l1)' },
  { re: /\b(without|instead of)\s+(?!(?:something|anything|nothing|everything|morning|evening)\b)[a-z]+ing\b/i, at: [11, 2], what: 'preposição + -ing (T11-l2)' },
  { re: /\bin order to\b|\bso that\b/i, at: [11, 4], what: 'in order to / so that (T11-l4)' },
  { re: /\b(although|even though|however)\b/i, at: [14, 2], what: 'although / even though / however (T14-l2)' },
  { re: /(^|[.!?]\s+)(so|neither|nor)\s+(do|does|did|am|is|are|was|were|have|has|can|will)\s+(i|we|you|he|she|they)\b/i, at: [14, 4], what: 'So do I / Neither do I (T14-l4)' },
  { re: /\bneither\b[^.?!]*\bnor\b|\beither\s+[a-z]+\s+or\b/i, at: [14, 4], what: 'neither… nor / either… or (T14-l4)' },
];
/** Estruturas do B2, barradas no Nível inteiro (GRADE-EN-B1.md, D1). */
const NEVER_B1: [RegExp, string][] = [
  [new RegExp(`\\b(would|could|should|must|might|may)(n't)?\\s+have\\s+${PP_RE}\\b|\\b(would|could|should|must|might)'ve\\s+${PP_RE}\\b`, 'i'), 'modal perfeito / 3º condicional (B2)'],
  [/\b(wish|wishes|wished)\s+(i|you|he|she|we|they|it)\s+(was|were|had|could|would|knew|lived|[a-z]+ed)\b|\bif only\b/i, 'wish / if only (B2)'],
  [new RegExp(`\\bwill have\\s+${PP_RE}\\b|\\b(had|'d)\\s+been\\s+[a-z]+ing\\b`, 'i'), 'future perfect / past perfect continuous (B2)'],
  [/\b(am|is|are|was|were|be|been|'m|'re|'s|get|gets|got|getting)\s+(not\s+)?used to\b/i, 'be/get used to (B2)'],
  [/\b(despite|in spite of)\b/i, 'despite / in spite of (B2; no B1, although/even though/however)'],
  [/\bit\s+(is|was)\s+(said|believed|thought|known|reported)\s+that\b/i, 'passiva impessoal It is said that (B2)'],
  [/\b(suggest(ed|s)?|warn(ed|s)?|admit(ted|s)?|den(ied|ies|y)|insist(ed|s)?|recommend(ed|s)?)\b/i, 'verbo de relato do B2 (no B1, só say, tell e ask)'],
  [/(^|[.!?]\s+)(never|rarely|seldom|hardly ever|not only)\s+(have|has|had|did|do|does|will|would|can)\s+(i|you|he|she|we|they)\b/i, 'inversão (B2)'],
  [/\b(when\s+(i|we|she|he|they)\s+(was|were)\s+(a\s+)?(child|kid|kids|children|young|little|teenager|teenagers)|in those days)\b[^.?!]*\b(would|'d)\s+(?!(?:like|love|rather)\b)[a-z]+|\b(would|'d)\s+(?!(?:like|love|rather)\b)[a-z]+\b[^.?!]*\bwhen\s+(i|we|she|he|they)\s+(was|were)\s+(a\s+)?(child|kid|kids|young|little|teenager)\b/i, 'would de hábito passado (B2; no B1, used to)'],
];
function scopeCheck(where: string, text: string, p: Pos) {
  const t = text.replace(/[’]/g, "'");
  const low = t.toLowerCase();
  for (const [re, what] of NEVER_B1) if (re.test(t)) err(where, `fora do B1: ${what} → "${text}"`);
  // future continuous (B2): will be + -ing que não é adjetivo
  for (const m of low.matchAll(/\b(will|won't|'ll)\s+(not\s+)?be\s+([a-z]+ing)\b/g)) if (!ING_ADJ.has(m[3])) err(where, `fora do B1: future continuous (B2) → "${text}"`);
  // relativas explicativas (B2): vírgula + who/which numa frase que não é pergunta
  for (const seg of t.split(/(?<=[.!?])\s+/)) if (!seg.trim().endsWith('?') && /[A-Za-z],\s*(who|which)\s+/i.test(seg)) err(where, `fora do B1: oração relativa explicativa (B2) → "${text}"`);
  // voz passiva: be + particípio que não é adjetivo
  for (const m of low.matchAll(new RegExp(`\\b(can|could|must|should|might|may|will|won't|'ll|to)?\\s*\\b(am|is|are|was|were|be|been|being|isn't|aren't|wasn't|weren't|'m|'re)\\s+(not\\s+)?(${IRREG_PP}|[a-z]+ed)\\b`, 'g'))) {
    const w = m[4];
    if (ADJ_PART.has(w) || (w.endsWith('ed') && ED_BASE.has(w.slice(0, -2)))) continue;
    const be = m[2], modal = m[1];
    if (be === 'been') { if (/^(been|gone)$/.test(w)) continue; const before = low.slice(0, m.index! + m[0].indexOf('been')); if (/\b(have|has|'ve|'s|had|haven't|hasn't)\s+(never\s+|just\s+|already\s+|not\s+)?$/.test(before) && !isPart(w)) continue; err(where, `fora do B1: passiva com been (perfeita, B2) → "${text}"`); continue; }
    if (be === 'being') { err(where, `fora do B1: passiva contínua (B2) → "${text}"`); continue; }
    if (be === 'be' && modal && /^(will|won't|'ll)$/.test(modal)) { if (!reached(p, 12, 2)) err(where, `passiva com will be + particípio antes da hora (${posLabel(p)}) → "${text}"`); continue; }
    if (be === 'be' && modal && modal !== 'to') { if (!reached(p, 5, 3)) err(where, `passiva com modal antes da hora (${posLabel(p)}) → "${text}"`); continue; }
    if (/^(was|were|wasn't|weren't)$/.test(be)) { if (!reached(p, 5, 2)) err(where, `passiva do passado (be + ${w}) antes da hora (${posLabel(p)}) → "${text}"`); continue; }
    if (!reached(p, 5, 1)) err(where, `passiva (be + ${w}) antes da hora (${posLabel(p)}) → "${text}"`);
  }
  // would e 'd: would like/love e Would you…? (A2) sempre; would hipotético a partir do T6-l1
  for (const m of low.matchAll(/\bwould\b(\s+\w+)?(\s+\w+)?/g)) {
    const next = (m[1] ?? '').trim(), after = (m[2] ?? '').trim();
    if (['like', 'love', 'rather'].includes(next) || next === 'you' || (next === 'not' && ['like', 'love'].includes(after))) continue;
    if (!reached(p, 6, 1)) err(where, `would hipotético (2º condicional) antes da hora (${posLabel(p)}) → "${text}"`);
  }
  for (const m of low.matchAll(/\b(i|we|you|he|she|they|it)'d\s+(never\s+|already\s+|just\s+)?([a-z]+)/g)) {
    const w = m[3];
    if (['like', 'love', 'rather', 'better'].includes(w)) continue;
    if (isPart(w) && !['put', 'cut', 'set', 'hurt', 'read', 'come', 'run'].includes(w)) continue; // past perfect (gate próprio)
    if (!reached(p, 6, 1)) err(where, `'d + ${w} (would hipotético) antes da hora (${posLabel(p)}) → "${text}"`);
  }
  for (const g of GATES) if (!reached(p, ...g.at) && g.re.test(t)) err(where, `${g.what} antes da hora (${posLabel(p)}) → "${text}"`);
}

/* ─────────── erros proibidos em frases e falas (só em callout ou alternativa errada) ─────────── */
const V3 = 'has|goes|does|works|lives|starts|finishes|gets|wakes|comes|reads|studies|eats|sleeps|watches|speaks|arrives|walks|takes|teaches|learns|writes|asks|answers|opens|closes|uses|washes|cleans|likes|wants|needs|knows|drinks|costs|buys|pays|orders|plays|loves|hates|dances|sings|travels|relaxes|draws|calls|helps|meets|visits|sees|gives|shows|waits|tells|thinks|swims|drives|cooks|rides|runs|paints|skis|says|brings|signs|wears|rains|snows|means|remembers|understands|hears|finds|leaves|looks|hurries|sends|smiles|talks|makes|sits|stands|stays|enjoys|invites|decides|plans|moves|carries|tries|laughs|cries|rests|receives|chats|texts|happens|smokes|quits|exercises|gives';
const STATIVE_ING = 'liking|loving|hating|wanting|needing|knowing|understanding|remembering|meaning|hearing|believing|owning|preferring|belonging';
const BASE = 'work|study|eat|drink|sleep|read|write|swim|run|play|talk|make|wear|cook|watch|dance|sing|live|wait|look|go|come|sit|stand|rain|snow|send|smile|stay|enjoy|visit|travel';
const UNC = 'water|bread|rice|milk|sugar|cheese|money|meat|homework|music|news|ice|noise|internet|furniture|traffic|luggage|information|advice';
/** Passados irregulares diferentes da forma básica (read, quit, put, cut… ficam fora: são iguais à base). */
const IRREG_PAST = 'went|came|saw|ate|drank|made|took|gave|did|had|got|bought|brought|thought|found|lost|left|met|told|said|wrote|forgot|began|ran|knew|spoke|sat|stood|sent|slept|wore|won|flew|fell|broke|heard|paid|sold|spent|swam|sang|drove|rode|kept|felt|grew|threw|chose|caught|taught|held';
const REGULARIZED = 'goed|comed|eated|drinked|buyed|bringed|thinked|finded|losed|leaved|meeted|teached|catched|runned|swimmed|writed|speaked|taked|gived|maked|haved|sayed|seed|knowed|telled|feeled|sleeped|getted|sitted|standed|weared|breaked|falled|flyed|drived|rided|sended|singed|spended|winned|keeped|growed|throwed|choosed|holded|quitted';
const COMP = 'bigger|smaller|cheaper|taller|shorter|older|younger|newer|faster|slower|hotter|colder|warmer|cooler|longer|higher|lower|safer|easier|happier|busier|dirtier|noisier|quieter|darker|brighter|deeper|later|earlier|better|worse|nicer|larger';
const ADJ1 = 'big|small|cheap|tall|short|old|young|new|fast|slow|hot|cold|warm|cool|good|bad|nice|long|high|low|safe|easy|happy|busy|dirty|noisy|quiet|dark|bright|deep|late|early|large';
const PLURAL_COUNT = 'people|friends|things|cars|books|apples|eggs|bananas|tomatoes|potatoes|bottles|boxes|cookies|sandwiches|children|cups|dollars|hours|days|weeks|years|tickets|photos|songs|games|movies';
const PEOPLE_N = 'man|men|woman|women|person|people|friend|friends|girl|boy|guy|teacher|doctor|student|students|neighbor|boss|customer|designer|engineer|nurse|waiter|manager|kid|kids|colleague|colleagues|roommate|landlord|owner|artist|lawyer|journalist|architect|dancer|employee|employees|client|stranger|resident|residents';
const THING_N = 'book|books|car|house|movie|song|bag|phone|cake|thing|things|shirt|jacket|bike|apartment|present|gift|laptop|app|photo|letter|recipe|picture|mug|charger|headphones|scissors|dictionary|truck|watch|sweater|knife|pot|ladder|tool|tools|word|report|contract';
const NUM_W = '(a|an|one|two|three|four|five|six|seven|eight|nine|ten|twelve|twenty|\\d+|many|a few|several)';
const AGREEMENT: [RegExp, string][] = [
  // herdados do A1
  [/\b(he|she|it)\s+(don't|do not)\b/i, 'he/she/it pede doesn\'t'],
  [/(?<!\b(?:does|doesn't|does not|did|didn't|did not|to|will|can|could|should|must|might|may|would)\s+)\b(he|she|it)\s+have\b(?!\s+to\b)/i, 'he/she/it pede has'],
  [new RegExp(`\\b(doesn't|does not|didn't|did not)\\s+(${V3})\\b`, 'i'), 'depois de doesn\'t/didn\'t, o verbo fica na forma básica'],
  [new RegExp(`\\b(does|did)\\s+(he|she|it|\\w+)\\s+(${V3})\\b`, 'i'), 'em Does…?/Did…?, o verbo fica na forma básica'],
  [new RegExp(`\\bhow many\\s+(${UNC})\\b`, 'i'), 'incontável pede How much'],
  [new RegExp(`\\bhow much\\s+(${PLURAL_COUNT})\\b`, 'i'), 'contável no plural pede How many'],
  [new RegExp(`\\b(a|an)\\s+(${UNC})\\b`, 'i'), 'incontável não leva a/an'],
  [new RegExp(`\\b(water|bread|rice|milk|sugar|cheese|money|meat|homework|music|furniture|traffic|luggage)s\\b`, 'i'), 'incontável não tem plural'],
  [/\b(loves?|likes?|hates?|calls?|helps?|meets?|visits?|invites?|with|for)\s+(he|she|we|they)\b/i, 'depois de verbo ou preposição, use o pronome objeto (him, her, us, them)'],
  [/\b(likes?|loves?|enjoy(s|ed)?)\s+very much\b/i, 'very much vai no fim: I like it very much'],
  [/\b(can|can't|cannot|could|couldn't|should|shouldn't|must|mustn't|might|will|won't|would)\s+to\s+[a-z]+/i, 'depois de modal, o verbo vem sem to'],
  [/\bmay\s+to\s+[a-z]+/, 'depois de modal, o verbo vem sem to'],
  [new RegExp(`\\b(can|can't|cannot|could|should|must|might|will|won't|would)\\s+(${V3}|${IRREG_PAST})\\b`, 'i'), 'depois de modal, o verbo fica na forma básica'],
  [/\b(do|does|don't|doesn't)\s+(i|you|he|she|it|we|they|[a-z]+)\s+can\b|\b(don't|doesn't)\s+can\b/i, 'can não usa do: Can you…? / I can\'t'],
  [/\bi know (swim|drive|cook|ride|speak|play|dance|sing|ski|paint)\b/i, '"saber fazer" é can: I can swim'],
  [/(^|[.!?]\s+)(is|isn't|was|wasn't)\s+(raining|snowing|sunny|cloudy|windy|cold|hot)\b|\bhere (is|was) (raining|snowing|cold|hot|sunny|windy)\b/i, 'clima pede o sujeito it: It was cold'],
  [new RegExp(`\\b(am|is|are|was|were|been|i'm|you're|he's|she's|it's|we're|they're|isn't|aren't|wasn't|weren't)\\s+(not\\s+)?(${STATIVE_ING})\\b`, 'i'), 'verbo de estado não vai para -ing'],
  [new RegExp(`\\b(i'm|you're|he's|she's|we're|they're|i am|you are|he is|she is|we are|they are)\\s+(not\\s+)?(${BASE})\\b`, 'i'), 'be + verbo pede -ing: I\'m working'],
  [new RegExp(`\\b(am|is|are)\\s+(i|you|he|she|we|they)\\s+(${BASE})\\b`, 'i'), 'na pergunta, be + sujeito + verbo -ing'],
  [/\b(mak|tak|writ|danc|com|hav|driv|rid|us|clos|smil|liv|leav|mov|shar|giv|decid|invit|receiv|smok|quitt)eing\b|\b(runing|swiming|siting|stoping|geting|puting|shoping|begining|planing|chating|quiting)\b/i, 'grafia do -ing (making, running, planning)'],
  [/(?<!\band\s)\bi\s+(is|are)\b|\b(he|she|it)\s+(am|are)\b|\b(you|we|they)\s+(am|is)\b/i, 'concordância do be (I am, she is, they are)'],
  [/\bplay(s|ed)?\s+the\s+(soccer|basketball|baseball|tennis|video games)\b/i, 'esporte não leva the: play soccer'],
  [new RegExp(`\\bthere (are|were)\\s+(some\\s+|any\\s+)?(${UNC})\\b|\\bthere (aren't|weren't)\\s+(any\\s+)?(${UNC})\\b`, 'i'), 'incontável é singular: there was/is'],
  // passado e futuro (A2)
  [/(?<!\band\s)\b(i|he|she|it)\s+were\b(?!\s+(you|we|they)\b)(?<!\bif\s+(i|he|she|it)\s+were)/i, 'concordância do passado de be (I/he/she/it was)'],
  [/\b(you|we|they|people)\s+was\b/i, 'concordância do passado de be (you/we/they were)'],
  [/\bthere were\s+(a|an|one)\b/i, 'singular pede there was'],
  [/\bthere was\s+(many|two|three|four|five|some\s+\w+s)\b/i, 'plural pede there were'],
  [new RegExp(`\\b(${REGULARIZED})\\b`, 'i'), 'verbo irregular com -ed (went, came, ate…)'],
  [new RegExp(`\\b(did|didn't|did not)\\s+(\\w+\\s+)?(${IRREG_PAST}|[a-z]{2,}ed)\\b`, 'i'), 'depois de did/didn\'t, o verbo fica na forma básica (sem -ed)'],
  [/\b(was|were|wasn't|weren't)\s+(go|come|eat|have|do|make|take|see|know|visit|study|work|live|stay|play|watch|cook|call|arrive|enjoy)\b/i, 'be + verbo base não é passado: I went / I visited'],
  [/\bwhat did happen\b|\bwho did (call|help|visit|invite|come|win)\b/i, 'pergunta de sujeito sem did: What happened? Who called?'],
  [/\b(yesterday|last (night|week|weekend|year|month))\s+(i|we|you|they|he|she)\s+(am|is|are)\b/i, 'tempo passado pede was/were'],
  [/(?<!\b(?:am|is|are|was|were|isn't|aren't|wasn't|weren't|not)\s+)\b(i|you|we|they|he|she|it)\s+going to\b/i, 'falta o be: I\'m going to'],
  [/\bwill\s+(going|goes|went|gone|is|are|am)\b|\bwon't\s+(going|goes|went)\b/i, 'will + verbo na forma básica'],
  [/\bgoing to\s+(went|goes|going)\b/i, 'going to + verbo na forma básica'],
  [/\bgonna\b|\bwanna\b/i, 'gonna/wanna só na fala: escreva going to / want to'],
  [/\b(i|we|you|they)\s+think\s+(it|he|she|they|we|you|i)\s+(won't|will not)\b/i, 'negue o think: I don\'t think it will'],
  [/\bprobably\s+(i|you|he|she|it|we|they)\s+(will|won't)\b/i, 'probably vem depois de will e antes de won\'t'],
  [/\bshall\s+(you|he|she|they|it)\b/i, 'shall só com I e we (Shall I…? / Shall we…?)'],
  [/\b(go|goes|went|going|come|comes|came|coming|get|gets|got|getting|arrive|arrived)\s+to\s+home\b/i, 'home sem to: I went home'],
  [/\bin the end of\b/i, 'no fim de algo é at the end of (in the end = no final das contas)'],
  // comparações, quantidade e movimento (A2)
  [new RegExp(`\\b(more|less)\\s+(${ADJ1}|${COMP})\\b`, 'i'), 'adjetivo curto: bigger (não more big / more bigger)'],
  [new RegExp(`\\b(${COMP})\\s+that\\b`, 'i'), 'comparativo pede than'],
  [new RegExp(`\\bthe most\\s+(${ADJ1}|[a-z]+est)\\b`, 'i'), 'superlativo curto: the biggest'],
  [/\bthe (better|worse) (of|in)\b|\bbadder\b|\bgooder\b|\bmore good\b/i, 'irregulares: better, the best, worse, the worst'],
  [/\btoo much\s+(expensive|cheap|big|small|cold|hot|warm|late|early|far|old|young|noisy|dangerous|difficult|tired|heavy|long|short|busy|dirty|quiet|crowded)\b/i, 'too + adjetivo (sem much): too expensive'],
  [/\benough\s+(big|small|cheap|good|old|warm|fast|tall)\b/i, 'adjetivo + enough: big enough'],
  [/\benough of\s+(money|time|space|boxes|food|people|chairs|water|bread|things)\b/i, 'enough + substantivo, sem of: enough money'],
  [new RegExp(`\\ba little\\s+(${PLURAL_COUNT}|onions|boxes)\\b`, 'i'), 'contável no plural pede a few'],
  [/\b(get|gets|got|getting)\s+in\s+(the|a|my|our|your)\s+(bus|train|plane|subway|bike)\b/i, 'ônibus, trem e avião: get on (get in é para carro e táxi)'],
  [/\b(need|needs|needed)\s+of\b/i, 'need sem of: I need a truck'],
  [new RegExp(`\\bmuch\\s+(${PLURAL_COUNT})\\b`, 'i'), 'contável no plural pede many / a lot of'],
  [new RegExp(`\\bmany\\s+(${UNC})\\b`, 'i'), 'incontável pede much / a lot of'],
  [new RegExp(`\\ba few\\s+(${UNC})\\b`, 'i'), 'incontável pede a little'],
  [/\b(nobody|no one|nothing)\s+(don't|doesn't|didn't|isn't|wasn't)\b/i, 'nobody/nothing já é negativo'],
  [/\b(everybody|everyone|somebody|someone|nobody)\s+(are|were|have)\b/i, 'everybody/someone pede verbo no singular'],
  [/\b(don't|doesn't|didn't|can't|won't|isn't|wasn't)\s+(\w+\s+)?(nothing|nobody|nowhere|no one)\b/i, 'dupla negativa: I don\'t know anything'],
  // present perfect (A2; no B1, for/since vale para todos os verbos)
  [new RegExp(`\\b(i|you|we|they|he|she)\\s+(already|just)\\s+(have|has)\\s+${PP_RE}\\b`, 'i'), 'just/already ficam entre have e o particípio: I\'ve already eaten'],
  [/\b(has|have|'s|'ve)\s+gone\s+to\b[^.?!]*\b(twice|once|(two|three|four|five|many)\s+times)\b/i, 'experiência (foi e voltou) pede been: She\'s been to NY twice'],
  [/\bhow long time\b/i, 'How long…? (sem time)'],
  [new RegExp(`\\b(have|has|'ve|haven't|hasn't)\\s+((i|you|we|they|he|she|it)\\s+)?(ever\\s+|never\\s+|just\\s+|already\\s+)?(went|came|saw|ate|did|took|gave|wrote|ran|began|drank|spoke|broke|knew|was|were|flew|swam)\\b`, 'i'), 'present perfect pede o particípio (gone, seen, eaten…)'],
  [/\b(have|has|'ve|haven't|hasn't)\b[^.?!]*\b(yesterday|ago|last (night|week|weekend|year|month|monday|tuesday|wednesday|thursday|friday|saturday|sunday)|in (19|20)\d\d)\b/i, 'tempo definido pede past simple (I visited NY last year)'],
  [/\bsince\s+(one|two|three|four|five|six|seven|eight|nine|ten|\d+)\s+(years?|months?|weeks?|days?|hours?)\b/i, 'duração pede for: for three years'],
  [/\b(i|you|we|they)\s+(live|work|am|know|are)\b[^.?!]*\bsince\b|\b(he|she)\s+(lives|works|is|knows)\b[^.?!]*\bsince\b/i, 'com since, use o present perfect: I\'ve lived here since…'],
  // modais e saúde (A2)
  [/(?<!\b(?:does|doesn't|did|didn't|not|will|won't|can|can't|might|should|would)\s+)\b(he|she|it|bia|emma|tom|rafa|linda|sam)\s+have to\b/i, 'he/she pede has to'],
  [/\b(you|i|we|they)\s+don't must\b|\bdoesn't must\b/i, 'must não usa do: You mustn\'t'],
  [/\bcould\s+(you|i|we|he|she|they)\s+to\s+[a-z]+/i, 'Could you…? sem to: Could you help me?'],
  [/\b(i|you|we|they|he|she)\s+could\s+(?!not\b)[a-z]+\b[^.?!]*\b(yesterday|last (night|week|weekend|monday|tuesday|wednesday|thursday|friday|saturday|sunday)|this morning)\b/i, 'uma vez só que deu certo pede passado simples ou managed to'],
  [/\b(i'm|i am|you're|you are|he's|he is|she's|she is|we're|we are|they're|they are|is|was|were)\s+with\s+(a\s+)?(headache|stomachache|toothache|fever|flu|cough|cold)\b/i, '"estou com" dor/febre pede have: I have a headache'],
  [/\b(foots|tooths|mans|womans|childs)\b/i, 'plural irregular: feet, teeth, men, women, children'],
  // sentimentos e verbo + to/-ing (A2)
  [/\b(i'm|i am)\s+(so\s+|very\s+|really\s+)?(boring|tiring)\b/i, 'como a pessoa se sente pede -ed: I\'m bored (I\'m boring = sou chato)'],
  [/\b(enjoy|enjoys|enjoyed|enjoying|finish|finishes|finished|mind|minds|give up|gave up|gives up|quit|quits)\s+to\s+[a-z]+/i, 'enjoy/finish/mind/give up/quit + -ing: I gave up eating sugar'],
  [/\b(decide|decides|decided|want|wants|wanted|hope|hopes|hoped|plan|plans|planned|need|needs|needed|learn|learns|learned|promise|promised)\s+(?!(?:something|anything|nothing|everything|morning|evening|building|thing)\b)[a-z]+ing\b/i, 'decide/want/hope/plan/learn + to: I decided to run'],
  [/\b(don't|doesn't|didn't|can't|isn't|aren't|wasn't|weren't|won't)\b[^.?!]*\btoo\s*[.!?]/i, 'na negativa, either: I don\'t like it either'],
  [/\bcongratulation\b(?!s)/i, 'sempre no plural: Congratulations!'],
  [/\b(how|what)\s+about\s+(go|eat|watch|play|have|see|visit|make|take|meet|do|try|cook|order|get|come|walk|ride|stay)\b/i, 'How about + -ing: How about going…?'],
  [/\bwhy (we|you) don't\b/i, 'pergunta: Why don\'t we…?'],
  [/\b(advices|informations|furnitures)\b/i, 'incontável não tem plural'],
  [/\bif\s+(i|you|we|they|he|she|it|[a-z]+)\s+(will|won't)\b|\bif\s+(i|you|we|they|he|she|it)'ll\b/i, 'depois de if, presente: If it snows, we\'ll…'],
  [/\b(when|before|after|until|as soon as)\s+(i|you|we|they|he|she|it)(\s+will|\s+won't|'ll)\b/i, 'depois de when/before/after/until/as soon as, presente: As soon as I arrive, I\'ll call'],
  [/\b(before|after)\s+to\s+[a-z]+/i, 'before/after + -ing: before leaving'],
  [/\bhappy birthday for\b/i, 'Happy birthday! / Happy birthday to you (sem for)'],
  [/\binteresting in\b/i, 'interested in (a pessoa) × interesting (a coisa)'],
  [/\b(runs?|speaks?|plays?|sings?|dances?|swims?|cooks?|drives?|ran|spoke|played|sang|danced|swam|cooked|drove)\s+(very\s+|really\s+)?good\b/i, 'advérbio: well (não good)'],
  [/\b(speaks?|spoke)\s+(very\s+|really\s+)?well\s+(english|spanish|portuguese)\b/i, 'objeto antes do advérbio: speaks English well'],
  [/\b(it's|it is|is)\s+(my|your|our|their)\s*[.!?]/i, 'pronome possessivo: It\'s mine'],
  [/\bthe (mine|yours|hers|ours|theirs)\b/i, 'pronome possessivo sem the'],
  [/\b(i'm|i am|we're|we are)\s+agree\b/i, 'agree é verbo: I agree'],
  // ── B1 (GRADE-EN-B1.md, D8 item 4)
  // T1: used to, present perfect continuous, anymore
  [/(?<!\b(?:do|does|did|didn't|don't|doesn't|you|we|they|i)\s+)(?<!\bto\s)(?<!\b(?:which|that|thing|things|something|tool|one)\s+)\b(i|you|we|they|he|she|bia|rafa|emma|tom|linda|sam)\s+uses?\s+to\s+[a-z]+/i, 'hábito no presente é usually; hábito do passado é used to (I used to…)'],
  [/\b(did|didn't|did not)\s+(\w+\s+)?used to\b/i, 'depois de did/didn\'t: use to (I didn\'t use to…)'],
  [new RegExp(`\\b(i'm|i am|you're|you are|he's|he is|she's|she is|we're|we are|they're|they are)\\s+(not\\s+)?[a-z]+ing\\b[^.?!]*\\bfor\\s+${NUM_W}\\s+(years|months|weeks|days|hours)\\b`, 'i'), 'duração até agora pede present perfect continuous: I\'ve been studying for two years'],
  [/\b(don't|doesn't|didn't|can't)\s+(smoke|drink|work|live|play|eat|study|go|run|watch|sleep|travel|cook|use|have|see|call|drive)\b(\s+(?!(?:any|to|much|a|many|no)\b)[a-z]+){0,3}\s+more\s*[.!?]/i, '"não… mais" é anymore: I don\'t smoke anymore'],
  [/\bbec(a|o)mes?\s+to\b/i, 'become não leva to: It started to rain / It became cold'],
  // T2: past perfect e conectores
  [/\bwhen\s+(i|we|she|he|they)\s+(arrived|got there|got to the \w+)\b[^.?!]*,\s*the\s+(train|bus|plane|movie|show|party|meeting|concert|game)\s+(left|started|ended|finished)\b/i, 'o que aconteceu antes pede past perfect: the train had left'],
  [new RegExp(`\\bduring\\s+${NUM_W}\\s+(minutes?|hours?|days?|weeks?|months?|years?)\\b`, 'i'), 'duração pede for: for two hours (during + evento: during the storm)'],
  // T3: objeto + to, make/let, perguntas indiretas, look forward to
  [/\b(want|wants|wanted|would like|'d like)\s+that\s+(you|he|she|they|we|i|bia|rafa|emma|tom|linda|sam)\b/i, 'querer que alguém faça: want + objeto + to (I want you to come)'],
  [/\b(make|makes|made|let|lets)\s+(me|you|him|her|us|them)\s+to\s+[a-z]+/i, 'make/let + objeto + verbo sem to: She made me wait'],
  [/\b(tell me|you know|know|wonder|asked(\s+(me|him|her|us|them))?)\s+(where|what|when|why|how|who)\s+(is|are|was|were|does|do|did|can|will)\s+(the|a|an|my|your|his|her|our|their|this|that|he|she|it|they|you|we|i)\b/i, 'pergunta indireta/relatada fica na ordem direta: where the station is'],
  [/\blook(s|ed|ing)?\s+forward\s+to\s+(see|meet|hear|go|work|visit|talk|have|get|start|receive)\b/i, 'look forward to + -ing: I look forward to hearing from you'],
  // T4: relativas
  [new RegExp(`\\b(${PEOPLE_N})\\s+which\\b`, 'i'), 'para pessoas, who/that (não which)'],
  [new RegExp(`\\b(${PEOPLE_N}|${THING_N})\\s+(who|which|that)\\s+(he|she|they|it)\\s+(is|was|are|were|works|worked|lives|lived|has|had|makes|made|costs|cost)\\b`, 'i'), 'a relativa já é o sujeito: the man who works (sem he)'],
  [new RegExp(`\\b(${THING_N})\\s+(that|which)\\s+(i|you|we|they|he|she)\\s+[a-z]+\\s+(it|them)\\s*[.!?,]`, 'i'), 'na relativa de objeto, o objeto não se repete: the book that I bought'],
  // T5: passiva
  [/\b(was|were|is|are|has been|have been)\s+happened\b/i, 'happen não tem passiva: It happened'],
  [/\b(is|are|was|were|be|been|isn't|aren't|wasn't|weren't)\s+(build|make|write|take|give|sell|buy|find|send|invent|design|paint|grow|steal|break|choose|speak)\b/i, 'passiva pede o particípio: It was built'],
  // T6: condicionais e pedidos
  [/\bif\s+(i|you|we|they|he|she|it)\s+would\b|\bif\s+(i|you|we|they|he|she|it)'d\s+(?!better\b)[a-z]+/i, 'depois de if, sem would: If I had more time, I would…'],
  [/\bunless\s+(i|you|we|they|he|she|it|[a-z]+)\s+(don't|doesn't|didn't|can't|won't|isn't|aren't)\b/i, 'unless já é negativo: unless you hurry'],
  [/\b(would|do|does)\s+(you|he|she|they)\s+mind\s+to\s+[a-z]+/i, 'mind + -ing: Would you mind opening the window?'],
  [/\b(would|'d)\s+rather\s+to\s+[a-z]+/i, "would rather + verbo sem to: I'd rather stay"],
  // T7: discurso indireto
  [/\bsaid\s+(me|him|her|us|them)\b/i, 'say não leva objeto direto: He told me / He said (to me)'],
  [/\b(told|tell|tells)\s+that\b/i, 'tell pede objeto: She told me that…'],
  // T8: dedução, conselhos e reflexivos
  [/\b(he|she|it|that|this|they)\s+mustn't\s+be\b/i, 'dedução negativa: can\'t be (He can\'t be tired)'],
  [/\b(had|'d)\s+better\s+to\b/i, 'had better + verbo sem to'],
  [/\bought\s+(?!(not\s+)?to\b)[a-z]+/i, 'ought to + verbo'],
  [/\bi\s+(hurt|cut|burned|burnt|enjoyed|introduced)\s+me\b|\bwe\s+(hurt|cut|enjoyed)\s+us\b|\byou\s+(hurt|cut|enjoyed)\s+you\b/i, 'mesmo sujeito e objeto pede reflexivo: I hurt myself'],
  [/\bneither\b[^.?!]*\b(don't|doesn't|didn't|isn't|aren't|wasn't|weren't|can't|won't)\b/i, 'neither já é negativo: Neither of them likes it'],
  // T9: phrasal verbs separáveis, so/such
  [/\b(turn|pick|take|put|give|throw|clean|call|fill|write|try|check|set|hand|make|pull|back|use|drop|sort|bring|pay|see|cheer|calm|warm|hang|look|cut)\s+(up|down|off|on|out|back|in|away|over)\s+(it|them|him|her|me|us)\b/i, 'com pronome, o phrasal verb separável leva o pronome no meio: take it back'],
  [/\bso much\s+(expensive|cheap|big|small|good|bad|beautiful|interesting|important|difficult|tired|hot|cold|easy|nice|busy)\b/i, 'so + adjetivo (sem much): so expensive'],
  // T10: adjetivos extremos, too/enough + infinitivo
  [/\bvery\s+(fantastic|amazing|awful|terrible|wonderful|exhausted|delicious|perfect|huge|enormous|freezing|boiling|terrified|furious|brilliant|excellent)\b/i, 'adjetivo extremo pede absolutely/really (não very)'],
  [/\btoo\s+[a-z]+\s+for\s+(go|do|eat|walk|run|drive|work|study|sleep|play|swim|carry|buy|watch)\b/i, 'too + adjetivo + to: too tired to go'],
  [/\b(prefer|prefers|preferred)\s+more\b/i, 'prefer já compara: I prefer tea to coffee'],
  // T11: preposição + -ing, finalidade, formação
  [/\b(without|instead of)\s+(go|say|eat|pay|ask|tell|wait|think|do|make|take|call|study|work|sleep|look|talk|stop)\b/i, 'preposição + -ing: without saying'],
  [/\bfor\s+to\b/i, 'finalidade: to / in order to (sem for)'],
  [/\bunpossible\b/i, 'impossible (não unpossible)'],
  // T14: opinião e contraste
  [/\balthough\b[^.?!]*,\s*but\b/i, 'although não leva but na outra oração'],
  [/\bin my opinion,?\s+i think\b/i, 'escolha um: In my opinion… ou I think…'],
  // gerais do B1
  [/\bexplain(s|ed)?\s+(me|him|her|us|them)\b/i, 'explain something to someone: Can you explain it to me?'],
  [/\bdiscuss(es|ed|ing)?\s+about\b/i, 'discuss sem about: We discussed the plan'],
  [/\bdepend(s|ed|ing)?\s+(of|from)\b/i, 'depend on'],
  [/\bmarried\s+with\b/i, 'married to'],
];
function agreementCheck(where: string, text: string) {
  const t = text.replace(/[’]/g, "'");
  for (const [re, what] of AGREEMENT) if (re.test(t)) err(where, `erro de concordância (${what}) → "${text}"`);
  for (const m of t.toLowerCase().matchAll(/(?<!\b(?:am|is|are|was|were|isn't|aren't|wasn't|weren't|been|keep|keeps|kept)\s+)\b(i|you|he|she|we|they)\s+([a-z]+ing)\b/g))
    if (!ING_ADJ.has(m[2])) err(where, `falta o be antes do -ing (${m[1]} ${m[2]}) → "${text}"`);
}

/* ─────────── elenco e linha do tempo de 2028 (GRADE-EN-B1.md, D4 e D5) ─────────── */
const CAST = ['bia', 'rafa', 'emma', 'tom', 'linda', 'sam'];
/** Vozes convidadas: Kate no T8-l5 e no T14-l6; Carmen (a mãe do Sam) no T13. */
const guestAllowed = (id: string, p: Pos) =>
  (id === 'kate' && ((p.t === 8 && p.l === 5) || (p.t === 14 && p.l === 6))) || (id === 'carmen' && p.t === 13);
const BIRTH: Record<string, string> = { bia: '2000-05-05', rafa: '1998-12-12', emma: '1997-10-21', sam: '2004-06-08' };
/** Período da história de cada Tópico (ano de 2028). */
const STORY: Record<number, [string, string]> = {
  1: ['2028-01-01', '2028-01-31'], 2: ['2028-01-15', '2028-02-29'], 3: ['2028-02-15', '2028-03-31'], 4: ['2028-03-01', '2028-03-31'],
  5: ['2028-04-01', '2028-04-30'], 6: ['2028-04-15', '2028-05-31'], 7: ['2028-05-15', '2028-06-30'], 8: ['2028-06-15', '2028-08-31'],
  9: ['2028-07-01', '2028-08-31'], 10: ['2028-08-01', '2028-09-30'], 11: ['2028-09-01', '2028-10-31'], 12: ['2028-10-01', '2028-10-31'],
  13: ['2028-10-15', '2028-11-15'], 14: ['2028-11-01', '2028-11-30'], 15: ['2028-12-01', '2028-12-31'],
};
const NUMW: Record<string, number> = { twenty: 20, thirty: 30 };
const UNITW: Record<string, number> = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9 };
function parseNum(s: string): number | undefined {
  if (/^\d+$/.test(s)) return +s;
  const [a, b] = s.toLowerCase().split('-');
  if (!(a in NUMW)) return undefined;
  return NUMW[a] + (b ? UNITW[b] ?? NaN : 0);
}
const ageOn = (birth: string, day: string) => {
  const [by, bm, bd] = birth.split('-').map(Number); const [y, m, d] = day.split('-').map(Number);
  return y - by - (m < bm || (m === bm && d < bd) ? 1 : 0);
};
function ageCheck(where: string, text: string, speaker: string | undefined, p: Pos) {
  const span = STORY[p.t]; if (!span) return;
  const claims: [string, number][] = [];
  for (const m of text.matchAll(/\b(Bia|Rafa|Emma|Sam)\s+(?:is|was|turned|turns|is turning)\s+(\d+|twenty(?:-\w+)?|thirty(?:-\w+)?)\b/g)) { const n = parseNum(m[2]); if (n) claims.push([m[1].toLowerCase(), n]); }
  if (speaker) for (const m of text.matchAll(/\bI'm\s+(\d+|twenty(?:-\w+)?|thirty(?:-\w+)?)(?=\s+years old|[.!?,])/g)) { const n = parseNum(m[1]); if (n) claims.push([speaker, n]); }
  for (const [who, n] of claims) {
    const b = BIRTH[who]; if (!b) continue;
    const ok = [ageOn(b, span[0]), ageOn(b, span[1])];
    if (!ok.includes(n)) err(where, `idade incoerente: ${who} tem ${ok[0]}${ok[1] !== ok[0] ? ` ou ${ok[1]}` : ''} anos no T${p.t} (texto diz ${n})`);
  }
}
/** Dias da semana: "Friday, May fifth" (2028, salvo ano explícito) precisa bater com o calendário. */
const MONTHS = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december'];
const DAYS = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday'];
const ORD = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth', 'thirteenth', 'fourteenth',
  'fifteenth', 'sixteenth', 'seventeenth', 'eighteenth', 'nineteenth', 'twentieth', 'twenty-first', 'twenty-second', 'twenty-third', 'twenty-fourth',
  'twenty-fifth', 'twenty-sixth', 'twenty-seventh', 'twenty-eighth', 'twenty-ninth', 'thirtieth', 'thirty-first'];
function weekdayCheck(where: string, text: string) {
  const re = new RegExp(`\\b(${DAYS.join('|')}),?\\s+(${MONTHS.join('|')})\\s+(\\d{1,2}|${ORD.join('|')})(?:st|nd|rd|th)?\\b(?:,\\s*(\\d{4}))?`, 'gi');
  for (const m of text.matchAll(re)) {
    const day = /^\d+$/.test(m[3]) ? +m[3] : ORD.indexOf(m[3].toLowerCase()) + 1;
    const year = m[4] ? +m[4] : 2028;
    const d = new Date(Date.UTC(year, MONTHS.indexOf(m[2].toLowerCase()), day));
    if (DAYS[d.getUTCDay()] !== m[1].toLowerCase()) err(where, `dia da semana errado: ${m[2]} ${day}, ${year} é ${DAYS[d.getUTCDay()]} (texto diz ${m[1]})`);
  }
}

/* ─────────── A1 e A2 (só leitura): léxico, vocabulário e cartões ─────────── */
const prevTokens = new Set<string>();
const prevCards = new Map<string, string>();
const prevTerms = new Map<string, string>();
const prevIds = new Set<string>();
const prevDirs: [string, string, string][] = [[A1, 'basico', 'A1'], [A2, 'pre-intermediario', 'A2']];
for (const [base, sid, lvl] of prevDirs) {
  const regFile = `_producao/registro-${lvl.toLowerCase()}.json`;
  const reg: any[] = existsSync(join(base, regFile)) ? readAt(base, regFile) : [];
  if (!reg.length) err(lvl, `registro do ${lvl} não encontrado em ${base} (use --${lvl.toLowerCase()})`);
  for (const x of reg) { prevTerms.set(norm(x.term), `${lvl} ${x.lesson}`); prevIds.add(x.id); tokenize(x.term).forEach((y) => prevTokens.add(y)); }
  const dir = join(base, 'lessons', sid);
  if (!existsSync(dir)) { err(lvl, `lições do ${lvl} não encontradas em ${dir}`); continue; }
  for (const t of readdirSync(dir)) for (const f of readdirSync(join(dir, t))) {
    const l = readAt(dir, join(t, f));
    const byId = new Map<string, any>();
    l.sentences.forEach((s: any) => { byId.set(s.id, s); tokenize(s.target).forEach((x) => prevTokens.add(x)); });
    l.situations.forEach((sit: any) => sit.lines.forEach((x: any) => { byId.set(x.id, x); tokenize(x.target).forEach((y) => prevTokens.add(y)); }));
    l.vocabulary.forEach((v: any) => tokenize(v.term).forEach((x) => prevTokens.add(x)));
    l.exercises.forEach((e: any) => e.passage && tokenize(e.passage).forEach((x) => prevTokens.add(x)));
    for (const id of l.flashcards?.auto?.sentences ?? []) if (byId.has(id)) prevCards.set(norm(byId.get(id).target), `${lvl} ${l.id}`);
  }
}
// formas declaradas na Gramática do A2 e os nomes próprios do A2
if (existsSync(join(A2, '_producao/lexico-a2.json'))) {
  const lx = readAt(A2, '_producao/lexico-a2.json');
  for (const forms of Object.values(lx.lessons ?? {}) as string[][]) for (const f of forms) if (!f.startsWith('+') && !f.startsWith("'")) prevTokens.add(f.toLowerCase());
  (lx.proper ?? []).forEach((x: string) => tokenize(x).forEach((y) => prevTokens.add(y)));
} else err('A2', 'léxico do A2 não encontrado (_producao/lexico-a2.json)');
const PV_A1 = ['come in', 'sit down', 'stand up', 'look at', 'listen to', 'write down', 'turn on', 'turn off', 'get on', 'get off', 'wake up', 'get up',
  'go out', 'come back', 'go back', 'put on', 'take off', 'look for', 'try on', 'hurry up'];
const PV_A2 = ['wait for', 'get back', 'give back', 'grow up', 'come on', 'pick up', 'go away', 'throw away', 'find out', 'get in', 'get out',
  'clean up', 'stay up', 'look after', 'take out', 'turn up', 'turn down', 'lie down', 'work out', 'slow down', 'put away', 'check in',
  'check out', 'fill in', 'call back'];
/** Trilha phrasal-verbs, trecho B1 (itens 46–90, GRADE-EN-B1.md) e as 2 reservas. */
const PV_B1 = ['get together', 'go on', 'give up', 'take up', 'cut down', 'break down', 'run away', 'put out', 'burn down', 'set up', 'hand in',
  'look forward to', 'get along', 'look up', 'make up', 'fill up', 'pull down', 'turn into', 'save up', 'end up', 'go ahead', 'hang up', 'hold on',
  'pass on', 'warm up', 'calm down', 'cheer up', 'get over', 'run out', 'take back', 'pay back', 'go up', 'sell out', 'dress up', 'log in', 'sign up',
  'back up', 'use up', 'set off', 'see off', 'drop off', 'sort out', 'point out', 'bring back', 'catch up'];
const PV_RESERVE = ['carry on', 'log out'];
const PV_KEY = (term: string) => norm(term).replace(/\s*\(.*$/, '').replace(/\s+(on|with|of)$/, (m) => (['cut down on', 'get along with', 'run out of', 'catch up with'].includes(norm(term).replace(/[()]/g, '')) ? '' : m));

/* ─────────── Série (Nível), léxico e lições ─────────── */
const seriesRaw = read(`_producao/series-${SID}.json`);
const sr = SeriesIndex.safeParse(seriesRaw);
if (!sr.success) sr.error.issues.forEach((i) => err(`series-${SID}`, `${i.path.join('.')}: ${i.message}`));
if (seriesRaw.id !== SID || seriesRaw.proficiencyLevel !== 'B1') err(`series-${SID}`, `id "${SID}" e proficiencyLevel "B1"`);
walkStrings(seriesRaw, (s, p) => STUDENT_TERMS.forEach(([re, m]) => re.test(s) && err(`series-${SID}.${p}`, m)));
const lexFile = read('_producao/lexico-b1.json');
const lexLessons = new Map<string, string[]>(Object.entries(lexFile.lessons ?? {}));
const allowed = new Set<string>([...prevTokens, ...A2_FEATURES, ...(lexFile.proper ?? []).flatMap((x: string) => tokenize(x))]);

const registry: any[] = read('_producao/registro-b1.json');
const globalTerms = new Map<string, string>();
const globalVocabIds = new Map<string, string>();
const globalCards = new Map<string, string>(prevCards);
const pvLessons = new Set<string>();
const pvOrder: string[] = [];
const pvChecks: { where: string; text: string }[] = [];
const stats: any = { study: 0, grammar: 0, lessons: 0, vocab: 0, sentences: 0, lines: 0, situations: 0, exercises: 0, quiz: 0, lex: 0, cards: { frases: 0, vocabulario: 0 } };
const fileIds = new Set<string>();

let studyNum = 0;
const topicIds = (seriesRaw.topics as any[]).map((t) => t.id);
const expectedTopics = ['t00', ...Array.from({ length: 15 }, (_, i) => `t${i + 1}`), 't16'].map((x) => `${SID}-${x}`);
if (topicIds.join() !== expectedTopics.join()) err(`series-${SID}`, `Tópicos aprovados: ${expectedTopics.join(', ')}`);
for (const topic of seriesRaw.topics as any[]) {
  const kind = topic.kind ?? 'study';
  if (kind === 'study') studyNum++;
  const topicNum = kind === 'study' ? studyNum : 0;
  let bankQuiz = 0, bankVocab = 0;
  topic.lessons.forEach((entry: any, li: number) => {
    const W = entry.id;
    const p: Pos = { t: topicNum, l: li + 1 };
    fileIds.add(entry.file);
    if (entry.id !== `${topic.id}-l${li + 1}`) err(W, `id esperado: ${topic.id}-l${li + 1}`);
    if (!existsSync(join(ROOT, entry.file))) return err(W, `arquivo inexistente: ${entry.file} (o manifesto só lista o que existe)`);
    const raw = read(entry.file);
    const r = Lesson.safeParse(raw);
    if (!r.success) return r.error.issues.forEach((i) => err(W, `${i.path.join('.')}: ${i.message}`));
    const l = r.data;
    stats.lessons++;
    if (l.topicId !== topic.id) err(W, `topicId "${l.topicId}" difere do Tópico "${topic.id}"`);
    for (const k of ['title', 'estimatedMinutes', 'xp'] as const) if (entry[k] !== l[k]) err(W, `manifesto.${k} difere do arquivo`);
    const newItems = l.vocabulary.length + (l.characters?.length ?? 0);
    if ((entry.newItems ?? 0) !== newItems) err(W, `newItems do manifesto (${entry.newItems ?? 0}) ≠ ${newItems}`);

    // terminologia, tabelas Markdown, células e ✗ fora de callout
    walkStrings(raw, (s, path) => {
      STUDENT_TERMS.forEach(([re, m]) => re.test(s) && err(`${W}.${path}`, m));
      if (/(^|\n)\s*\|.*\|/.test(s)) err(`${W}.${path}`, 'tabela Markdown (o app não renderiza): use o bloco "table"');
    });
    l.grammar.forEach((g) => g.blocks.forEach((b: any) => {
      if (b.type === 'table') [b.headers, ...b.rows].flat().forEach((c: string) => /[*_`]/.test(c) && err(`${W}.${g.id}`, `célula de tabela com Markdown (o bloco table mostra texto puro): "${c}"`));
      if (b.type === 'text' && /✗/.test(b.md)) err(`${W}.${g.id}`, 'marcador ✗ só em callout de aviso');
    }));

    // léxico declarado: cada forma precisa aparecer na Gramática da lição
    const declared = lexLessons.get(l.id);
    if (!declared) err(W, 'lição sem entrada no léxico (_producao/lexico-b1.json): rode o build');
    lexLessons.delete(l.id);
    const grammarText = l.grammar.flatMap((g) => [g.title, ...g.blocks.flatMap((b: any) =>
      b.type === 'table' ? [...b.headers, ...b.rows.flat()] : b.type === 'pattern' ? b.slots.map((x: any) => x.text) : b.md ? [b.md] : [])]).join('\n');
    const grammarTokens = new Set(tokenize(grammarText));
    for (const f of declared ?? []) {
      if (FEATURES.has(f)) {
        if (A2_FEATURES.includes(f)) warn(`${W}.lexico`, `marcador "${f}" já vem do A2: não precisa ser declarado`);
        allowed.add(f); continue;
      }
      if (f !== f.toLowerCase() || /\s/.test(f)) err(`${W}.lexico`, `forma declarada em minúsculas e sem espaço: "${f}"`);
      if (!grammarTokens.has(f.toLowerCase())) err(`${W}.lexico`, `forma declarada "${f}" não aparece na Gramática da lição (declare só o que a lição ensina)`);
      if (prevTokens.has(f.toLowerCase())) warn(`${W}.lexico`, `forma "${f}" já é do A1/A2: não precisa ser declarada`);
      allowed.add(f.toLowerCase());
      stats.lex++;
    }
    l.vocabulary.forEach((v) => tokenize(v.term).forEach((x) => allowed.add(x)));

    if (kind === 'orientation') {
      checkOrientationLesson(l).forEach((m) => err(W, m));
      return;
    }

    stats.study++; stats.grammar += l.grammar.length;
    checkLessonLoad(l, pedagogy).forEach((m) => warn(W, m));
    const quiz = l.exercises.filter((e) => !e.use || e.use.includes('quiz')).length;
    if (l.exercises.length < 10 || l.exercises.length > 14) warn(W, `10 a 14 exercícios por lição (tem ${l.exercises.length})`);
    if (quiz < 8) warn(W, `≥ 8 exercícios no banco do Desafio (tem ${quiz})`);
    if (!l.situations.length) warn(W, 'toda lição de estudo tem pelo menos 1 diálogo');
    if (l.grammar.length > pedagogy.maxNewPerLesson.grammarPoints) warn(W, `no máximo ${pedagogy.maxNewPerLesson.grammarPoints} pontos de gramática`);
    bankQuiz += quiz; bankVocab += l.vocabulary.length;

    const all = [...l.sentences.map((s) => ({ ...s, where: `${W}.sentences.${s.id}`, speaker: undefined as string | undefined })),
      ...l.situations.flatMap((sit) => sit.lines.map((x) => ({ ...x, where: `${W}.${sit.id}.${x.id}` })))];
    const byId = new Map(all.map((s) => [s.id, s]));
    const check = (where: string, text: string, speaker?: string) => {
      scopeCheck(where, text, p); agreementCheck(where, text); lexCheck(where, text, allowed, p); ageCheck(where, text, speaker, p); weekdayCheck(where, text);
    };
    for (const s of all) {
      if (!/[.?!…]["”']?$/.test(s.target.trim())) err(s.where, `frase precisa terminar em . ? ! (ou … numa fala interrompida) → "${s.target}"`);
      if (/[✗✓]/.test(s.target + s.translation)) err(s.where, 'frase com marcador ✗/✓: erros só em callout ou alternativa de exercício');
      if (/[*_`]/.test(s.target + s.translation)) err(s.where, 'Markdown em frase ou tradução (o cartão e o áudio mostram texto puro)');
      if (/\d/.test(s.target) && !s.audio?.ttsText) err(s.where, 'número em algarismos exige audio.ttsText');
      check(s.where, s.target, (s as any).speaker);
    }
    for (const sit of l.situations) {
      for (const sp of sit.speakers) if (!CAST.includes(sp.id) && !guestAllowed(sp.id, p)) err(`${W}.${sit.id}`, `personagem fora do elenco fixo neste Tópico: ${sp.id}`);
      if (!sit.speakers.length) err(`${W}.${sit.id}`, 'diálogo sem personagens');
      weekdayCheck(`${W}.${sit.id}.context`, sit.context ?? '');
      sit.lines.forEach((x: any, i: number) => {
        const prev = sit.lines[i - 1]?.target ?? '';
        if (/^me too\b/i.test(x.target.trim()) && /\b(don't|doesn't|didn't|can't|isn't|aren't|wasn't|weren't|won't|never)\b/i.test(prev))
          err(`${W}.${sit.id}.${x.id}`, `resposta a uma negativa pede Me neither → "${prev}" / "${x.target}"`);
      });
    }

    // vocabulário: IPA, exemplo, classe, unicidade no Nível e contra o A1/A2, phrasal verbs
    for (const v of l.vocabulary) {
      const VW = `${W}.vocabulary.${v.id}`;
      if (!v.transliteration || !/^\/[^/]+\/$/.test(v.transliteration)) err(VW, 'IPA americano obrigatório entre barras em transliteration');
      if (v.transliteration && /[A-Z]|[ãõçéêáíóúg]/.test(v.transliteration)) err(VW, `IPA com letra que não é do IPA (use ɡ, não g): ${v.transliteration}`);
      if (!v.pos) err(VW, 'classe gramatical (pos) obrigatória');
      if (!v.id.startsWith('v3-')) err(VW, 'ids de vocábulo do B1 começam com "v3-"');
      if (!v.exampleSentenceIds?.length) err(VW, 'vocábulo precisa de frase de exemplo');
      v.exampleSentenceIds?.forEach((id) => {
        const s = byId.get(id); if (!s) return err(VW, `frase de exemplo inexistente: ${id}`);
        const t = norm(v.term).replace(/…/g, '').replace(/\s*\(.*$/, '').replace(/[()]/g, '').trim();
        const [w0, ...rest] = t.split(' ');
        const forms = [w0, w0 + 's', w0 + 'es', w0.replace(/y$/, 'ies'), w0 + 'ing', w0.replace(/e$/, '') + 'ing', w0 + w0.slice(-1) + 'ing',
          w0 + 'ed', w0 + 'd', w0.replace(/y$/, 'ied'), w0 + w0.slice(-1) + 'ed', ...(IRREG_FORMS[w0] ?? [])];
        const target = norm(s.target);
        const ok = forms.some((f) => target.includes([f, ...rest].join(' ')) || (rest.length && new RegExp(`\\b${f}\\b(\\s+\\w+){1,2}\\s+${rest.join(' ')}\\b`).test(target)));
        if (!ok) warn(VW, `a frase de exemplo ${id} não contém "${v.term}"`);
      });
      if (v.tags?.includes('phrasal-verb') && v.pos !== 'phrasal verb') err(VW, 'tag "phrasal-verb" exige pos "phrasal verb"');
      if (v.pos === 'phrasal verb') {
        const key = PV_KEY(v.term);
        pvLessons.add(l.id); pvOrder.push(key);
        if (!v.tags?.includes('phrasal-verb')) err(VW, 'phrasal verb precisa da tag "phrasal-verb"');
        if (!v.note) err(VW, 'phrasal verb precisa de nota de uso');
        if (PV_A1.includes(key) || PV_A2.includes(key)) err(VW, `phrasal verb do A1/A2 (a trilha do B1 começa do 46): "${v.term}"`);
        else if (!PV_B1.includes(key) && !PV_RESERVE.includes(key)) err(VW, `phrasal verb fora da trilha aprovada do B1: "${v.term}"`);
        v.exampleSentenceIds?.forEach((id) => { const s = byId.get(id); if (s) pvChecks.push({ where: VW, text: s.target }); });
      }
      scopeCheck(VW, v.term, p);
      const key = norm(v.term);
      if (prevTerms.has(key)) err(VW, `vocábulo já ensinado (${prevTerms.get(key)}): sentido novo vai na nota, não vira cartão`);
      if (prevIds.has(v.id)) err(VW, `id de vocábulo já usado no A1/A2: ${v.id}`);
      if (globalTerms.has(key)) err(VW, `vocábulo repetido no Nível (já em ${globalTerms.get(key)})`);
      globalTerms.set(key, W);
      if (globalVocabIds.has(v.id)) err(VW, `id de vocábulo repetido (já em ${globalVocabIds.get(v.id)})`);
      globalVocabIds.set(v.id, W);
      const reg = registry.find((x) => x.id === v.id);
      if (!reg || reg.lesson !== l.id || reg.term !== v.term || reg.cefr !== 'B1') err(VW, 'registro global desatualizado (rode o build)');
    }

    // exercícios: inglês no escopo e na lista branca, escuta idêntica ao áudio, alternativas únicas, enunciado sem resposta
    for (const e of l.exercises as any[]) {
      const EW = `${W}.exercises.${e.id}`;
      if (e.type === 'multiple_choice') {
        if (new Set(e.options).size !== e.options.length) err(EW, 'alternativas repetidas');
        if (e.passage) check(EW, e.passage);
        if (/_{3,}/.test(e.question)) check(EW, e.question.replace(/_{3,}/, e.options[e.correct[0]]));
      }
      if (e.type === 'fill_blank') {
        const fill = (pick: (b: any) => string) => e.blanks.reduce((t: string, b: any) => t.replace(`[[${b.id}]]`, pick(b)), e.text);
        e.blanks.forEach((b: any) => b.accept.forEach((a: string) => check(EW, fill((x: any) => (x.id === b.id ? a : x.accept[0])))));
        for (const b of e.blanks) if (b.accept.some((a: string) => norm(e.prompt).split(' ').includes(norm(a)) && norm(a).length > 3)) err(EW, `o enunciado mostra a resposta ("${b.accept[0]}")`);
      }
      if (e.type === 'ordering') {
        const s = e.sentenceId ? byId.get(e.sentenceId) : undefined;
        if (e.sentenceId && !s) err(EW, `frase inexistente: ${e.sentenceId}`);
        if (s && words(s.target).length < 2) err(EW, 'frase curta demais para ordenação');
        if (e.tokens) check(EW, e.tokens.join(' '));
      }
      if (e.type === 'listening') {
        const s = byId.get(e.sentenceId);
        if (!s) { err(EW, `frase inexistente: ${e.sentenceId}`); continue; }
        if (e.mode === 'choose_text' && e.options && e.correct && e.options[e.correct[0]] !== s.target) err(EW, `a alternativa certa precisa ser idêntica ao áudio: "${s.target}"`);
        if (e.mode === 'dictation' && e.accept && !e.accept.some((a: string) => norm(a) === norm(s.target))) err(EW, 'o ditado precisa aceitar a frase ouvida');
        if (e.options && new Set(e.options).size !== e.options.length) err(EW, 'alternativas repetidas');
      }
    }

    // Anki: lista explícita = frases do banco + falas com 3+ palavras, sem repetir no Nível nem no A1/A2
    const auto = l.flashcards?.auto;
    if (!auto || auto.situations !== false || auto.vocabulary !== true || !Array.isArray(auto.sentences)) {
      err(W, 'Anki do inglês: flashcards.auto = { sentences: [lista explícita], situations: false, vocabulary: true }');
    } else {
      const listed = new Set(auto.sentences);
      for (const id of listed) {
        const s = byId.get(id); if (!s) { err(`${W}.flashcards`, `frase inexistente na lista: ${id}`); continue; }
        if (words(s.target).length < 3) err(`${W}.flashcards`, `cartão com menos de 3 palavras: "${s.target}"`);
        const k = norm(s.target);
        if (globalCards.has(k)) err(`${W}.flashcards`, `cartão repetido: "${s.target}" (já é cartão em ${globalCards.get(k)})`);
        globalCards.set(k, `${W}:${id}`);
      }
      for (const s of all) if (words(s.target).length >= 3 && !listed.has(s.id) && !globalCards.has(norm(s.target))) err(`${W}.flashcards`, `frase com 3+ palavras fora da lista do Anki: ${s.id}`);
      if (l.flashcards?.custom?.length) err(`${W}.flashcards`, 'sem cartões custom');
      stats.cards.frases += listed.size;
    }
    stats.cards.vocabulario += l.vocabulary.length;
    stats.vocab += l.vocabulary.length; stats.sentences += l.sentences.length;
    stats.situations += l.situations.length; stats.lines += l.situations.reduce((n, s) => n + s.lines.length, 0);
    stats.exercises += l.exercises.length; stats.quiz += quiz;
  });
  if (kind === 'study' && topic.lessons.length) {
    const bank = bankQuiz + bankVocab;
    const need = 3 * topic.challenge.questionCount;
    if (bank < need) warn(topic.id, `banco do Desafio com ${bank} questões (mínimo ${need})`);
    console.log(`  ${topic.id}: banco do Desafio ≥ ${bank} questões (${bankQuiz} quiz + ${bankVocab} vocábulos × ${vocabKinds} tipos de questão gerada)`);
  }
}
for (const id of lexLessons.keys()) err('_producao/lexico-b1.json', `lição "${id}" no léxico, mas fora do manifesto`);
// arquivos de lição fora do manifesto
const lessonsDir = join(ROOT, 'lessons', SID);
if (existsSync(lessonsDir)) for (const t of readdirSync(lessonsDir)) for (const f of readdirSync(join(lessonsDir, t))) {
  const rel = `lessons/${SID}/${t}/${f}`;
  if (!fileIds.has(rel)) err(rel, 'arquivo de lição fora do manifesto');
}
// mídia proibida no pacote (vídeo e bitmap)
const walk = (d: string): string[] => readdirSync(d).flatMap((f) => (statSync(join(d, f)).isDirectory() ? walk(join(d, f)) : [join(d, f)]));
for (const f of walk(ROOT)) if (/\.(png|jpe?g|gif|webp|bmp|mp4|webm|mov|avi)$/i.test(f)) err(f, 'mídia proibida no pacote: figuras só em SVG, áudio por síntese ou .mp3');

// Anki: frase de contexto de phrasal verb vira cartão
for (const c of pvChecks) if (!globalCards.has(norm(c.text))) err(c.where, `a frase de contexto do phrasal verb precisa virar cartão em Ingles::Frases: "${c.text}"`);
// trilha: ordem da numeração (46, 47, …) e coerência com o manifesto
const mainOrder = pvOrder.filter((x) => PV_B1.includes(x));
mainOrder.forEach((x, i) => { if (PV_B1[i] !== x) err('tracks.phrasal-verbs', `ordem da trilha: o item ${46 + i} é "${PV_B1[i]}", não "${x}"`); });
const tracks = existsSync(join(ROOT, '_producao/tracks-en-b1.json')) ? read('_producao/tracks-en-b1.json') : [];
const allLessonIds = new Set((seriesRaw.topics as any[]).flatMap((t) => t.lessons.map((x: any) => x.id)));
for (const t of tracks) {
  const r = Track.safeParse(t);
  if (!r.success) r.error.issues.forEach((i) => err(`tracks.${t.id}`, `${i.path.join('.')}: ${i.message}`));
  for (const id of t.lessonIds) if (!allLessonIds.has(id)) err(`tracks.${t.id}`, `lição inexistente no manifesto: ${id}`);
}
const pvTrack = tracks.find((t: any) => t.id === 'phrasal-verbs');
if (pvLessons.size && !pvTrack) err('tracks', 'falta a trilha "phrasal-verbs"');
if (pvTrack) {
  for (const id of pvLessons) if (!pvTrack.lessonIds.includes(id)) err('tracks.phrasal-verbs', `lição com phrasal verb fora da trilha: ${id}`);
  for (const id of pvTrack.lessonIds) if (!pvLessons.has(id)) err('tracks.phrasal-verbs', `lição sem phrasal verb na trilha: ${id}`);
}
if ((seriesRaw.topics as any[]).some((t) => t.id === `${SID}-t15` && t.lessons.length))
  for (const pv of PV_B1) if (!pvOrder.includes(pv)) err('tracks.phrasal-verbs', `trecho B1 da trilha incompleto: falta "${pv}"`);
if (registry.length !== globalVocabIds.size) err('registro-b1', `registro com ${registry.length} itens, lições com ${globalVocabIds.size}`);

/* ─────────── T16: marcos calculados das lições (GRADE-EN-B1.md, T16) ─────────── */
{
  const t16 = (seriesRaw.topics as any[]).find((t) => t.id === `${SID}-t16`);
  const entry = t16?.lessons?.[0];
  if (stats.study >= 90 && !entry) err(`${SID}-t16`, 'falta a lição de orientação da Reta Final B1');
  if (entry && existsSync(join(ROOT, entry.file))) {
    const l = read(entry.file);
    const text = l.grammar.flatMap((g: any) => g.blocks.map((b: any) => b.md ?? '')).join('\n').replace(/\*/g, '');
    const want: [number, string][] = [[stats.study, 'lições de estudo'], [stats.vocab, 'palavras e expressões novas'], [pvOrder.length, 'phrasal verbs'],
      [stats.grammar, 'pontos de gramática'], [stats.situations, 'diálogos'], [stats.sentences, 'frases de exemplo']];
    for (const [n, label] of want) if (!text.includes(`${n} ${label}`)) err(entry.id, `marco desatualizado: o texto precisa dizer "${n} ${label}" (calculado das lições)`);
    if (!/roteiro de autoavaliação/i.test(text) || !['Writing, Parte 1', 'Writing, Parte 2', 'Speaking, Parte 1', 'Speaking, Parte 2', 'Speaking, Parte 3', 'Speaking, Parte 4'].every((x) => text.includes(x)))
      err(entry.id, 'falta o roteiro de autoavaliação (Writing Partes 1 e 2, Speaking Partes 1 a 4)');
    if (!/item 91/.test(text)) err(entry.id, 'ponte para o B2: a trilha continua do item 91');
  }
}

/* ─────────── Exame de Progressão (GRADE-EN-B1.md, D7: 55 questões, 60 min, 60/100, mínimos 12/16/12) ─────────── */
const END: Pos = { t: 15, l: 99 };
/** Texto em inglês de prova (Exame e Simulados): escopo do B1 inteiro, concordância e lista branca do Nível. */
const checkedTexts = new Set<string>();
const fullCheck = (where: string, text: string, speaker?: string) => {
  const key = `${where.split('.')[0]}|${speaker ?? ''}|${text}`;
  if (checkedTexts.has(key)) return;
  checkedTexts.add(key);
  scopeCheck(where, text, END); agreementCheck(where, text); lexCheck(where, text, allowed, END); ageCheck(where, text, speaker, END); weekdayCheck(where, text);
};
const CAST_NAMES = ['Bia', 'Rafa', 'Emma', 'Tom', 'Linda', 'Sam'];
/** Fala de prova "Nome: texto": elenco fixo, pontuação e checagens completas. */
function checkLine(where: string, line: string) {
  const m = line.match(/^([A-Z][a-z]+): (.*)$/);
  if (!m) return err(where, `fala sem "Nome: " → "${line}"`);
  if (!CAST_NAMES.includes(m[1])) err(where, `personagem fora do elenco fixo: ${m[1]}`);
  if (!/[.?!…]["”']?$/.test(m[2].trim())) err(where, `frase precisa terminar em . ? ! → "${m[2]}"`);
  fullCheck(where, m[2], m[1].toLowerCase());
  return m[2];
}
const examEntry = seriesRaw.exam;
stats.examQuestions = 0;
if (examEntry) {
  const XW = 'exame';
  if (!existsSync(join(ROOT, examEntry.file))) err(XW, `arquivo inexistente: ${examEntry.file} (o manifesto só lista o que existe)`);
  else {
    const raw = read(examEntry.file);
    const r = Exam.safeParse(raw);
    if (!r.success) r.error.issues.forEach((i) => err(XW, `${i.path.join('.')}: ${i.message}`));
    const ex: any = r.success ? r.data : raw;
    if (examEntry.id !== `${SID}-exame` || examEntry.file !== `exams/progression/${SID}.json`) err(XW, `id aprovado: ${SID}-exame, em exams/progression/${SID}.json`);
    if (ex.id !== examEntry.id || ex.timeLimitSec !== examEntry.timeLimitSec || ex.passPercent !== examEntry.passPercent) err(XW, `entrada series[${SID}].exam difere do arquivo (id, timeLimitSec ou passPercent)`);
    if (examEntry.xp !== 100) err(XW, 'o Exame vale 100 XP');
    if (ex.kind !== 'progression' || ex.seriesId !== seriesRaw.id) err(XW, 'kind "progression" e seriesId do Nível');
    const expected: Record<string, [number, number, number, number]> = { vocabulary: [20, 900, 30, 12], 'grammar-reading': [20, 1500, 40, 16], listening: [15, 1200, 30, 12] };
    let draws = 0, time = 0, max = 0;
    const owner = new Map<string, string>();
    for (const sec of ex.sections ?? []) {
      const exp = expected[sec.id];
      if (!exp) { err(`${XW}.${sec.id}`, 'seção fora do formato aprovado'); continue; }
      const [d, t, m, mn] = exp;
      if (sec.draw !== d || sec.timeLimitSec !== t || sec.maxScore !== m || sec.minScore !== mn) err(`${XW}.${sec.id}`, `formato aprovado: ${d} questões, ${t / 60} min, 0–${m} (mín. ${mn})`);
      if (sec.fromLessons) err(`${XW}.${sec.id}`, 'sorteio materializado: use só exerciseIds + draw');
      const pool = sec.exerciseIds?.length ?? 0;
      if (pool < 3 * (sec.draw ?? 0)) warn(`${XW}.${sec.id}`, `banco com ${pool} questões (mínimo ${3 * (sec.draw ?? 0)})`);
      for (const id of sec.exerciseIds ?? []) { if (owner.has(id)) err(`${XW}.${sec.id}`, `questão ${id} também está em ${owner.get(id)}`); owner.set(id, sec.id); }
      draws += sec.draw ?? 0; time += sec.timeLimitSec ?? 0; max += sec.maxScore ?? 0;
      console.log(`  exame/${sec.title}: banco de ${pool} questões, sorteia ${sec.draw}`);
    }
    if (draws !== 55 || time !== ex.timeLimitSec || max !== ex.scoring?.scaleMax || ex.timeLimitSec !== 3600 || ex.passPercent !== 60 || ex.scoring?.passScore !== 60) err(XW, 'total aprovado: 55 questões, 60 min, 60/100');
    const quizSource = new Map<string, any>();
    for (const t of seriesRaw.topics as any[]) for (const e of t.lessons) {
      if (!existsSync(join(ROOT, e.file))) continue;
      const l = read(e.file);
      const prefix = l.id.replace(`${SID}-`, '').replace(/-/g, '');
      for (const q of l.exercises) if (!q.use || q.use.includes('quiz')) quizSource.set(`${prefix}-${q.id}`, q);
    }
    let own = 0, copied = 0, voc = 0;
    for (const x of ex.sentences ?? []) {
      if (/[✗✓*_`]/.test(x.target + x.translation)) err(`${XW}.${x.id}`, 'frase com marcador ou Markdown');
      if (!x.id.startsWith('ex-')) continue;
      for (const line of x.target.split('\n')) checkLine(`${XW}.${x.id}`, line);
      if (/\d/.test(x.audio?.ttsText ?? '')) err(`${XW}.${x.id}`, 'ttsText com algarismos: escreva números e horários por extenso');
    }
    walkStrings(raw, (str, p) => STUDENT_TERMS.forEach(([re, m]) => re.test(str) && err(`${XW}.${p}`, m)));
    const sents = new Map<string, any>((ex.sentences ?? []).map((x: any) => [x.id, x]));
    for (const e of ex.exercises ?? []) {
      const EW = `${XW}.${e.id}`;
      const rawE = (raw.exercises ?? []).find((x: any) => x.id === e.id);
      if (!owner.has(e.id)) err(EW, 'questão fora de todas as seções');
      if (e.figure || e.optionFigures) err(EW, 'o Exame de Progressão não tem figuras');
      if (e.type === 'listening') {
        if (e.mode !== 'choose_text') err(EW, 'no Exame, a escuta é só choose_text (ditado e tradução ficam nos Desafios)');
        if (e.maxPlays !== 2) err(EW, 'escuta do Exame com maxPlays: 2');
        const snt = sents.get(e.sentenceId);
        if (!snt) err(EW, `frase do áudio ausente no Exame: ${e.sentenceId}`);
        else if (!e.question && e.options && e.correct && e.options[e.correct[0]] !== snt.target) err(EW, 'a alternativa certa precisa ser idêntica ao áudio');
        if (owner.get(e.id) !== 'listening') err(EW, 'escuta fora da seção Listening');
      } else if (owner.get(e.id) === 'listening') err(EW, 'só escuta na seção Listening');
      if (e.type === 'multiple_choice' && new Set(e.options).size !== e.options.length) err(EW, 'alternativas repetidas');
      if (e.skill === 'vocabulary' && e.type !== 'listening' && owner.get(e.id) !== 'vocabulary') err(EW, 'questão de vocabulário fora da seção Vocabulary');
      if (e.id.startsWith('ex-voc-')) voc++;
      else if (e.id.startsWith('ex-')) {
        own++;
        if (e.passage) fullCheck(EW, e.passage);
        if (e.question) fullCheck(EW, e.question);
        (e.options ?? []).forEach((o: string) => fullCheck(EW, o));
      } else {
        copied++;
        const src = quizSource.get(e.id);
        if (!src) err(EW, 'questão copiada sem origem no banco quiz das lições (rode o build)');
        else {
          const { use, ...rest } = src;
          const { maxPlays, ...copy } = rawE ?? {};
          if (JSON.stringify({ ...rest, id: e.id }) !== JSON.stringify(copy)) err(EW, 'questão copiada difere da lição de origem (rode o build)');
        }
      }
    }
    if (own !== 44) err(XW, `conteúdo próprio: 8 textos × 3 questões + 10 diálogos × 2 questões = 44 (tem ${own})`);
    stats.examQuestions = (ex.exercises ?? []).length;
    stats.examParts = { copied, voc, own };
  }
} else if (stats.study >= 90) err('exame', `falta o Exame de Progressão (series[${SID}].exam)`);

/* ─────────── Simulados no formato B1 Preliminary (GRADE-EN-B1.md, D6 e D8 item 8) ─────────── */
const DISCLAIMER = 'Simulado no formato do B1 Preliminary (PET). Não oficial e sem vínculo com a Cambridge University Press & Assessment.';
const MOCK_PARTS: Record<string, number> = { rp1: 5, rp2: 5, rp3: 5, rp4: 5, rp5: 6, rp6: 6, lp1: 7, lp2: 6, lp3: 6, lp4: 6 };
/** Reading Parte 6: só palavra gramatical. */
const GRAMMAR_WORDS = new Set(('a an the to for of in on at from with by about than as if when because so but and or how what who where why whose which that ' +
  'my your his her its our their me him us them it i you he she we they this that these those there myself yourself himself herself itself ourselves themselves ' +
  'is are was were be been am have has had do does did will would can could should must may might ought ' +
  'any some much many more most too very not no all every each both either neither just already yet ever never since ago until unless although though while during ' +
  'such enough own other another one').split(' '));
function checkSvg(where: string, rel: string) {
  const path = join(ROOT, rel);
  if (!existsSync(path)) return err(where, `figura inexistente: ${rel}`);
  const svg = readFileSync(path, 'utf8');
  const kb = Buffer.byteLength(svg) / 1024;
  if (kb > 8) err(where, `${rel}: ${kb.toFixed(1)} KB (máximo 8 KB)`); else if (kb > 5) warn(where, `${rel}: ${kb.toFixed(1)} KB (meta ≤ 5 KB)`);
  if (!/<svg[^>]*\sviewBox=/.test(svg)) err(where, `${rel}: SVG sem viewBox`);
  if (!/currentColor/.test(svg)) err(where, `${rel}: use currentColor (tema claro/escuro)`);
  if (/<image|data:image|@font-face|<script|<foreignObject|href="(https?:)?\/\//i.test(svg)) err(where, `${rel}: bitmap, fonte, script, foreignObject ou recurso externo`);
  if (/(fill|stroke)="(#fff(fff)?|white)"|fill:\s*(#fff(fff)?|white)|<rect[^>]*width="100%"/i.test(svg)) err(where, `${rel}: fundo/cor branca fixa`);
  for (const m of svg.matchAll(/(?:fill|stroke)="([^"]+)"/g)) if (!['none', 'currentColor'].includes(m[1])) warn(where, `${rel}: cor fixa "${m[1]}" (use currentColor ou var(--fig-accent))`);
}
const mockEntriesPath = '_producao/mock-exams-en-b1.json';
const mockEntries: any[] = existsSync(join(ROOT, mockEntriesPath)) ? read(mockEntriesPath) : [];
if (stats.study >= 90 && mockEntries.map((e) => e.id).join() !== 'b1-preliminary-1,b1-preliminary-2') err('simulados', `o B1 tem 2 Simulados (b1-preliminary-1 e b1-preliminary-2) em ${mockEntriesPath}`);
const usedTexts = new Map<string, string>();
const addUsed = (t: string | undefined, from: string) => { if (t && words(t).length >= 4 && !usedTexts.has(norm(t))) usedTexts.set(norm(t), from); };
const addLesson = (l: any, from: string) => {
  l.sentences.forEach((s: any) => addUsed(s.target, from));
  l.situations.forEach((sit: any) => sit.lines.forEach((x: any) => addUsed(x.target, from)));
  l.exercises.forEach((x: any) => { addUsed(x.question, from); addUsed(x.passage, from); });
};
if (mockEntries.length) {
  for (const [base, sid, lvl] of prevDirs) { const dir = join(base, 'lessons', sid); if (existsSync(dir)) for (const t of readdirSync(dir)) for (const f of readdirSync(join(dir, t))) addLesson(readAt(dir, join(t, f)), `lições do ${lvl}`); }
  for (const t of seriesRaw.topics as any[]) for (const e of t.lessons) if (existsSync(join(ROOT, e.file))) addLesson(read(e.file), 'lições do B1');
  for (const [base, rel, from] of [[A1, 'exams/progression/basico.json', 'Exame do A1'], [A2, 'exams/progression/pre-intermediario.json', 'Exame do A2'], [ROOT, examEntry?.file ?? '', 'Exame do B1']] as const) {
    if (!rel || !existsSync(join(base, rel))) { err('simulados', `${from} não encontrado (${rel}) para a checagem de ineditismo`); continue; }
    const e = readAt(base, rel);
    (e.sentences ?? []).forEach((s: any) => s.target.split('\n').forEach((line: string) => addUsed(line.replace(/^[A-Z][a-z]+: /, ''), from)));
    (e.exercises ?? []).forEach((x: any) => { addUsed(x.question, from); addUsed(x.passage, from); });
  }
}
const novel = (where: string, t: string, mockSeen: Map<string, string>, mid: string) => {
  const k = norm(t);
  if (words(t).length < 4) return;
  if (usedTexts.has(k)) err(where, `texto já usado nas ${usedTexts.get(k)}: "${t.slice(0, 60)}"`);
  const other = mockSeen.get(k);
  if (other && other !== mid) err(where, `texto repetido do Simulado ${other}: "${t.slice(0, 60)}"`);
  mockSeen.set(k, mid);
};
const allFigs = new Set<string>();
const mockSeen = new Map<string, string>();
stats.mockFigures = 0;
for (const entry of mockEntries) {
  const MW = `simulado ${entry.id}`;
  if (!/^b1-preliminary-[12]$/.test(entry.id)) err(MW, 'ids aprovados: b1-preliminary-1 e b1-preliminary-2');
  if (entry.file !== `exams/mock/${entry.id}.json`) err(MW, `arquivo esperado: exams/mock/${entry.id}.json`);
  if (!existsSync(join(ROOT, entry.file))) { err(MW, `arquivo inexistente: ${entry.file}`); continue; }
  const raw = read(entry.file);
  const r = Exam.safeParse(raw);
  if (!r.success) r.error.issues.forEach((i) => err(MW, `${i.path.join('.')}: ${i.message}`));
  const ex: any = r.success ? r.data : raw;
  if (ex.id !== entry.id || ex.timeLimitSec !== entry.timeLimitSec || entry.proficiencyLevel !== 'B1' || ex.proficiencyLevel !== 'B1') err(MW, 'entrada difere do arquivo (id, tempo ou nível B1)');
  if (ex.kind !== 'mock') err(MW, 'Simulado é kind "mock"');
  if (ex.timeLimitSec !== 4500 || ex.passPercent !== 70 || ex.scoring?.scaleMax !== 100 || ex.scoring?.passScore !== 70) err(MW, 'total aprovado: 75 min, 70/100');
  if (ex.scoreGroups) err(MW, 'cada parte tem cronômetro e mínimo próprios: sem scoreGroups');
  if (!`${ex.title}\n${ex.instructions ?? ''}`.includes(DISCLAIMER)) err(MW, `falta o aviso obrigatório: "${DISCLAIMER}"`);
  if (!/Writing/.test(ex.instructions ?? '') || !/Speaking/.test(ex.instructions ?? '') || !/fora da nota/i.test(ex.instructions ?? '')) err(MW, 'as instruções precisam dizer que Writing e Speaking ficam fora da nota');
  if (/(^|\n)\s*\|.*\|/.test(ex.instructions ?? '')) err(MW, 'tabela Markdown nas instruções');
  const expected: Record<string, [number, number, number, number]> = { reading: [32, 2700, 50, 30], listening: [25, 1800, 50, 30] };
  const owner = new Map<string, string>();
  if ((ex.sections ?? []).map((s: any) => s.id).join() !== 'reading,listening') err(MW, 'seções: reading e listening, nessa ordem');
  for (const sec of ex.sections ?? []) {
    const e = expected[sec.id];
    if (!e) continue;
    if (sec.exerciseIds?.length !== e[0] || sec.timeLimitSec !== e[1] || sec.maxScore !== e[2] || sec.minScore !== e[3]) err(`${MW}.${sec.id}`, `formato aprovado: ${e[0]} questões, ${e[1] / 60} min, 0–${e[2]} (mín. ${e[3]})`);
    if (sec.draw || sec.fromLessons || sec.shuffle !== false) err(`${MW}.${sec.id}`, 'Simulado é prova fixa: shuffle false, sem draw nem fromLessons');
    for (const id of sec.exerciseIds ?? []) owner.set(id, sec.id);
    const parts = (sec.exerciseIds ?? []).map((id: string) => id.split('-')[0]);
    if (parts.join() !== [...parts].sort().join()) err(`${MW}.${sec.id}`, 'questões fora da ordem das partes');
  }
  const counts: Record<string, number> = {};
  const sents = new Map<string, any>((ex.sentences ?? []).map((x: any) => [x.id, x]));
  const fixedCorrect: number[] = [];
  const shared: Record<string, { opts?: string; answers: Set<number> }> = { rp2: { answers: new Set() }, rp4: { answers: new Set() } };
  let figs = 0;
  const rp6: any[] = [];
  for (const q of ex.exercises ?? []) {
    const QW = `${MW}.${q.id}`;
    const part = q.id.split('-')[0];
    counts[part] = (counts[part] ?? 0) + 1;
    if (!(part in MOCK_PARTS)) { err(QW, 'id fora das partes aprovadas (rp1–rp6, lp1–lp4)'); continue; }
    if (owner.get(q.id) !== (part.startsWith('r') ? 'reading' : 'listening')) err(QW, 'questão na seção errada (ou fora das seções)');
    const qf = [q.figure, ...(q.optionFigures ?? [])].filter(Boolean);
    if (qf.length && part !== 'lp1') err(QW, 'figura só na Listening Parte 1');
    if (part === 'lp1' && (q.optionFigures?.length !== 3 || q.figure)) err(QW, 'Parte 1: 3 alternativas em figura');
    for (const f of qf) {
      if (!f.alt || f.alt.length < 8) err(QW, `figura sem descrição (alt): ${f.src}`);
      if (!f.src.startsWith(`exams/mock/figures/${entry.id}-`)) err(QW, `figura fora do padrão de nome exams/mock/figures/${entry.id}-…: ${f.src}`);
      if (!allFigs.has(f.src)) { allFigs.add(f.src); figs++; checkSvg(QW, f.src); }
    }
    const texts: string[] = [];
    if (q.type === 'multiple_choice') {
      if (part.startsWith('l') || part === 'rp6') err(QW, 'tipo de questão fora do formato da parte');
      const nOpt: Record<string, number> = { rp1: 3, rp2: 8, rp3: 4, rp4: 8, rp5: 4 };
      if (q.options.length !== nOpt[part]) err(QW, `${part}: ${nOpt[part]} alternativas`);
      if (new Set(q.options).size !== q.options.length) err(QW, 'alternativas repetidas');
      if (part in shared) {
        const s = shared[part], k = JSON.stringify(q.options);
        if (q.shuffle !== false) err(QW, `${part}: opções A–H em ordem fixa (shuffle false)`);
        if (s.opts && s.opts !== k) err(QW, `${part}: as 8 opções são as mesmas nas 5 questões`);
        s.opts = k;
        if (s.answers.has(q.correct[0])) err(QW, `${part}: cada opção é resposta de uma questão só`);
        s.answers.add(q.correct[0]);
      }
      if (part === 'rp5' && q.skill !== 'vocabulary') err(QW, 'Parte 5: lacunas de vocabulário (skill vocabulary)');
      if (['rp1', 'rp3', 'rp4', 'rp5'].includes(part) && !q.passage) err(QW, 'Reading Partes 1, 3, 4 e 5: texto no passage');
      if (!/^Gap \(\d\)$/.test(q.question)) texts.push(q.question);
      if (q.passage) texts.push(q.passage);
      q.options.forEach((o: string) => fullCheck(QW, o.replace(/^[A-H]\. /, '')));
    }
    if (q.type === 'fill_blank') {
      if (part !== 'rp6') err(QW, 'resposta digitada na Reading só na Parte 6');
      if ((q.text.match(/\[\[1\]\]/g) ?? []).length !== 1 || q.blanks.length !== 1) err(QW, 'Parte 6: uma lacuna por questão');
      for (const a of q.blanks[0]?.accept ?? []) if (!GRAMMAR_WORDS.has(a.toLowerCase())) err(QW, `Parte 6: só palavra gramatical (não "${a}")`);
      rp6.push(q);
    } else if (part === 'rp6') err(QW, 'Parte 6: lacuna aberta (fill_blank)');
    if (q.type === 'listening') {
      if (!part.startsWith('l')) err(QW, 'escuta só na Listening');
      if (q.maxPlays !== 2) err(QW, 'escuta com maxPlays: 2');
      if (!q.question) err(QW, 'escuta do Simulado precisa de pergunta escrita');
      if (q.mode === 'choose_translation') err(QW, 'sem tradução no Simulado');
      if ((q.mode === 'dictation') !== (part === 'lp3')) err(QW, 'resposta digitada só (e sempre) na Listening Parte 3');
      if (!sents.has(q.sentenceId)) err(QW, `áudio ausente: ${q.sentenceId}`);
      if (q.mode === 'choose_text') {
        if (new Set(q.options).size !== q.options.length) err(QW, 'alternativas repetidas');
        if (q.options.length !== 3) err(QW, 'Listening Partes 1, 2 e 4: 3 alternativas');
        fixedCorrect.push(q.correct[0]);
        if (part !== 'lp1') q.options.forEach((o: string) => fullCheck(QW, o));
      }
      texts.push(q.mode === 'dictation' ? q.question.replace('[[1]]', q.accept?.[0] ?? '') : q.question);
      if (q.mode === 'dictation' && !/\[\[1\]\]/.test(q.question)) err(QW, 'Parte 3: a anotação marca a lacuna com [[1]]');
    }
    for (const t of texts) { fullCheck(QW, t); novel(QW, t, t === q.question ? new Map() : mockSeen, entry.id); }
  }
  if (rp6.length) {
    let full = rp6[0].text.replace('[[1]]', rp6[0].blanks[0]?.accept?.[0] ?? '');
    rp6.slice(1).forEach((q, i) => { full = full.replace(`(${i + 2}) ___`, q.blanks[0]?.accept?.[0] ?? ''); });
    if (/___|\[\[/.test(full)) err(`${MW}.rp6`, 'Parte 6: as lacunas precisam ser (1) ___ … (6) ___, na ordem');
    fullCheck(`${MW}.rp6`, full);
    novel(`${MW}.rp6`, full, mockSeen, entry.id);
  }
  for (const [p, n] of Object.entries(MOCK_PARTS)) if ((counts[p] ?? 0) !== n) err(MW, `${p}: ${n} questões (tem ${counts[p] ?? 0})`);
  for (const k of [0, 1, 2]) if (fixedCorrect.length && !fixedCorrect.includes(k)) err(MW, `Listening Partes 1, 2 e 4: a alternativa ${'ABC'[k]} nunca é a certa`);
  for (const x of ex.sentences ?? []) {
    if (/[✗✓*_`]/.test(x.target + x.translation)) err(`${MW}.${x.id}`, 'frase com marcador ou Markdown');
    if (/\d/.test(x.audio?.ttsText ?? '')) err(`${MW}.${x.id}`, 'ttsText com algarismos: escreva números e horários por extenso');
    if (!(ex.exercises ?? []).some((q: any) => q.sentenceId === x.id)) err(`${MW}.${x.id}`, 'áudio sem questão');
    for (const line of x.target.split('\n')) { const txt = checkLine(`${MW}.${x.id}`, line); if (txt) novel(`${MW}.${x.id}`, txt, mockSeen, entry.id); }
  }
  walkStrings(raw, (str, p) => STUDENT_TERMS.forEach(([re, m]) => re.test(str) && err(`${MW}.${p}`, m)));
  if (figs !== 21) err(MW, `21 figuras por Simulado, só na Listening Parte 1 (tem ${figs})`);
  stats.mockFigures += figs;
  console.log(`  ${entry.id}: ${(ex.exercises ?? []).length} questões (Reading ${ex.sections?.[0]?.exerciseIds?.length}, Listening ${ex.sections?.[1]?.exerciseIds?.length}), ${figs} figuras SVG`);
}
const figDir = join(ROOT, 'exams/mock/figures');
if (existsSync(figDir)) for (const f of readdirSync(figDir)) if (!allFigs.has(`exams/mock/figures/${f}`)) err('simulados', `figura sem uso: ${f}`);
for (const [dir, ok] of [['exams/mock', new Set(mockEntries.map((e) => e.file))], ['exams/progression', new Set(examEntry ? [examEntry.file] : [])]] as const) {
  const d = join(ROOT, dir);
  if (existsSync(d)) for (const f of readdirSync(d)) if (f.endsWith('.json') && !ok.has(`${dir}/${f}`)) err(`${dir}/${f}`, 'arquivo de prova fora do manifesto e das entradas de Simulado');
}

/* ─────────── relatório ─────────── */
console.log(`  ${stats.lessons} lições · ${stats.vocab} vocábulos · ${stats.sentences} frases · ${stats.situations} diálogos (${stats.lines} falas) · ${stats.exercises} exercícios (${stats.quiz} quiz)`);
console.log(`  Lista branca: ${prevTokens.size} formas do A1/A2 + ${stats.lex} formas declaradas na Gramática do B1 + vocábulos do B1`);
console.log(`  Phrasal verbs: ${pvOrder.length} em ${pvLessons.size} lição(ões) (${pvOrder.join(', ') || '—'})`);
if (stats.examQuestions) console.log(`  Exame de Progressão: ${stats.examQuestions} questões no banco (${stats.examParts.copied} das lições, ${stats.examParts.voc} de significado, ${stats.examParts.own} próprias)`);
if (stats.mockFigures) console.log(`  Simulados B1 Preliminary: ${mockEntries.length} provas, ${stats.mockFigures} figuras SVG`);
console.log(`  Anki: ${stats.cards.frases} cartões em Ingles::Frases · ${stats.cards.vocabulario} em Ingles::Vocabulario`);
errors.forEach((e) => console.log(e));
warnings.forEach((w) => console.log(w));
console.log(`\n${errors.length} erro(s), ${warnings.length} aviso(s)${strict ? ' [--strict]' : ''}`);
process.exit(errors.length || (strict && warnings.length) ? 1 : 0);
