/**
 * Validador do pacote Alpha Inglês — Nível Pré-Intermediário (A2). Regras em docs/grades/idiomas/GRADE-EN-A2.md.
 *
 *   npx tsx tools/validate.ts [--strict] [--root <pacote>] [--a1 <content/en do A1>]
 *
 * Herda as regras do A1 (schema v3, orientação, carga cognitiva, IPA, frases corretas e completas, Anki por lista
 * explícita, terminologia, sem Markdown em tabelas e frases, escuta idêntica ao áudio, concordância) e acrescenta:
 *  - LISTA BRANCA LÉXICA POR LIÇÃO: todo token em inglês precisa ser do A1 (o que o aluno já viu), um vocábulo do
 *    A2 ensinado até a lição, uma forma declarada na Gramática (_producao/lexico-a2.json) ou um nome próprio.
 *    Flexões regulares só valem quando liberadas (-ed no T1-l3, -er/-est no T4, -ly no T8).
 *  - gates estruturais do A2 por lição, estruturas do B1 barradas e os erros típicos de brasileiro do A2;
 *  - unicidade contra o A1 (vocábulo, id e cartão de frase), trilha phrasal-verbs a partir do 21;
 *  - vozes por Tópico (os 6 do elenco + Helena só no T3-l6 e no T6) e idades coerentes com a data da história.
 * No modo --strict, avisos também reprovam.
 */
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';
import {
  AnkiConfig, AssessmentConfig, checkLessonLoad, checkOrientationLesson, Exam, Lesson, PedagogyConfig, ScriptConfig, SeriesIndex, Track,
} from '../schema/index';

const args = process.argv.slice(2);
const opt = (name: string, def: string) => (args.includes(name) ? resolve(args[args.indexOf(name) + 1]) : def);
const PKG = opt('--root', join(import.meta.dirname, '..'));
const ROOT = join(PKG, 'content', 'en');
const A1 = opt('--a1', join(import.meta.dirname, '..', '..', 'a1', 'content', 'en'));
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
/** Recursos gramaticais liberados por lição (declarados no léxico como "+ed", "+er", "+est", "+ly", "'ve", "'ll"). */
const FEATURES = new Set(['+ed', '+er', '+est', '+ly', "'ve", "'ll"]);
const dbl = (w: string) => w.length > 3 && w.at(-1) === w.at(-2);
function known(w: string, allowed: Set<string>): boolean {
  if (allowed.has(w)) return true;
  const c = w.match(/^(.+)'(s|m|re|ve|ll|d)$/);
  if (c) {
    if (c[2] === 've' && !allowed.has("'ve")) return false;
    if (c[2] === 'll' && !allowed.has("'ll")) return false;
    return known(c[1], allowed);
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
  return cands.some((x) => allowed.has(x));
}
function lexCheck(where: string, text: string, allowed: Set<string>, p: Pos) {
  for (const t of new Set(tokenize(text))) if (!known(t, allowed)) err(where, `palavra fora da lista branca "${t}" (ainda não foi ensinada até ${posLabel(p)}) → "${text}"`);
}

/* ─────────── escopo gramatical do A2 ─────────── */
const IRREG_PP = 'been|gone|seen|eaten|done|taken|given|written|known|met|made|had|bought|brought|read|heard|lost|found|left|told|said|come|become|begun|broken|forgotten|drunk|sung|swum|run|flown|worn|sold|spent|slept|thought|won|ridden|driven|spoken|stolen|built|paid|sent';
/** -ed que não é particípio (base terminada em -ed, substantivos e adjetivos). */
const ED_BASE = new Set(['need', 'bed', 'red', 'feed', 'speed', 'hundred', 'ted', 'fred', 'seed', 'shed', 'bleed', 'proceed']);
/** Particípios usados como adjetivo depois de be (não são voz passiva). */
const ADJ_PART = new Set(['born', 'married', 'closed', 'tired', 'interested', 'bored', 'excited', 'surprised', 'worried', 'scared', 'relaxed',
  'crowded', 'located', 'retired', 'lost', 'broken', 'gone', 'done', 'called', 'finished', 'pleased', 'delayed', 'united', 'named', 'dressed', 'frightened', 'embarrassed', 'opened']);
const ING_ADJ = new Set(['boring', 'interesting', 'amazing', 'exciting', 'morning', 'evening', 'nothing', 'something', 'anything', 'everything',
  'thing', 'king', 'ring', 'spring', 'bring', 'sing', 'swing', 'wing', 'string', 'sting', 'building', 'ceiling', 'living', 'thanksgiving', 'surprising', 'tiring', 'relaxing', 'frightening', 'worrying']);
/** Passado e particípio dos irregulares (para conferir a frase de exemplo do vocábulo). */
const IRREG_FORMS: Record<string, string[]> = {
  go: ['went', 'gone'], get: ['got', 'gotten'], give: ['gave', 'given'], come: ['came'], take: ['took', 'taken'], make: ['made'],
  forget: ['forgot', 'forgotten'], lose: ['lost'], grow: ['grew', 'grown'], become: ['became'], begin: ['began', 'begun'],
  break: ['broke', 'broken'], hurt: ['hurt'], win: ['won'], spend: ['spent'], lend: ['lent'], throw: ['threw', 'thrown'],
  find: ['found'], put: ['put'], lie: ['lay', 'lain'], drop: ['dropped'], shout: ['shouted'], fall: ['fell', 'fallen'],
};
const isEdPart = (w: string) => w.endsWith('ed') && !ED_BASE.has(w);
type Gate = { re: RegExp; at: [number, number]; what: string; allow?: { re: RegExp; at: [number, number] }[] };
const GATES: Gate[] = [
  { re: /\b(was|were|wasn't|weren't)\s+(not\s+)?(?!(?:boring|interesting|amazing|exciting|surprising|relaxing|tiring|frightening|worrying|morning|evening|nothing|something|anything|everything)\b)([a-z]+ing)\b/i, at: [2, 5], what: 'past continuous (T2-l5)' },
  { re: /\bgoing to\b/i, at: [3, 1], what: 'going to (T3-l1)' },
  { re: /\bmay\s+(i|we|you|he|she|it|they|be|have|not|rain|snow|go|come|need)\b/, at: [3, 5], what: 'may modal (T3-l5)' },
  { re: new RegExp(`\\b(have|has|haven't|hasn't)\\s+(never\\s+|ever\\s+|just\\s+|already\\s+|not\\s+)?(${IRREG_PP}|[a-z]+ed)\\b|'ve\\s+(never\\s+|just\\s+|already\\s+)?(${IRREG_PP}|[a-z]+ed)\\b|'s\\s+(never\\s+|just\\s+|already\\s+)?(been|gone)\\b`, 'i'), at: [6, 1], what: 'present perfect (T6)' },
  { re: /\b(have|has|'ve|'s|haven't|hasn't)\s+(just|already)\s+[a-z]+|\b(have|has|haven't|hasn't)\b[^.?!]*\byet\b/i, at: [6, 3], what: 'just/already/yet com present perfect (T6-l3)' },
  { re: /\bhow long (have|has)\b|\b(have|has|'ve|'s)\s+(been|lived|known|worked|had)\b[^.?!]*\b(since|for (a long time|(two|three|four|five|six|seven|eight|nine|ten|twenty|many|\d+) (years?|months?|weeks?|days?)))\b/i, at: [6, 4], what: 'for/since com present perfect (T6-l4)' },
  { re: /\b(have|has|had)\s+to\s+[a-z]+/i, at: [7, 1], what: 'have to / had to (T7-l1)' },
  { re: /\bwhy don't we\b|\bhow about\b|\bwhat about\b/i, at: [9, 1], what: "Why don't we…? / How about…? (T9-l1)" },
  { re: /\bif\b[^.?!]*,\s*(i|you|we|they|he|she|it|[a-z]+)('ll|\s+will|\s+won't)\b|\b(will|won't|'ll)\b[^.?!]*\bif\b/i, at: [10, 2], what: '1º condicional: if + presente, will (T10-l2)' },
  { re: /\b(before|after)\s+[a-z]+ing\b/i, at: [10, 2], what: 'before/after + -ing (T10-l2)' },
];
const NEVER_A2: [RegExp, string][] = [
  [/\bused to\b/i, 'used to (B1)'],
  [new RegExp(`\\bhad\\s+(never\\s+|already\\s+|just\\s+)?(${IRREG_PP.replace('|had', '')}|[a-z]+ed)\\b`, 'i'), 'past perfect (B1)'],
  [/\b(have|has|'ve)\s+been\s+[a-z]+ing\b/i, 'present perfect continuous (B1)'],
  [/\bwill have\b/i, 'future perfect (B1)'],
  [/\b(said|told\s+\w+)\s+that\b/i, 'discurso indireto (B1)'],
  [/\b(man|woman|person|people|friend|friends|girl|boy|place|thing|things|house|restaurant|city|book|movie|teacher|doctor|student|apartment)\s+(who|which)\s+[a-z]+/i, 'oração relativa (B1)'],
];
function scopeCheck(where: string, text: string, p: Pos) {
  const t = text.replace(/[’]/g, "'");
  const low = t.toLowerCase();
  for (const [re, what] of NEVER_A2) if (re.test(t)) err(where, `fora do A2: ${what} → "${text}"`);
  // voz passiva: be + particípio que não é adjetivo
  for (const m of low.matchAll(new RegExp(`\\b(is|are|was|were|be|been|being|isn't|aren't|wasn't|weren't)\\s+(not\\s+)?(${IRREG_PP}|[a-z]+ed)\\b`, 'g'))) {
    const w = m[3];
    if (ADJ_PART.has(w) || (w.endsWith('ed') && ED_BASE.has(w))) continue;
    if (m[1] === 'been') continue; // present perfect de be (gate próprio)
    err(where, `fora do A2: voz passiva (be + ${w}) (B1) → "${text}"`);
  }
  // would só em would like / would love / I'd like, e Would you…? a partir do T7-l5
  for (const m of low.matchAll(/\bwould\b(\s+\w+)?(\s+\w+)?/g)) {
    const next = (m[1] ?? '').trim(), after = (m[2] ?? '').trim();
    if (next === 'like' || next === 'love' || (next === 'you' && ['like', 'love'].includes(after))) continue;
    if (next === 'you' && reached(p, 7, 5)) continue;
    err(where, `fora do A2: would (condicional, B1) → "${text}"`);
  }
  for (const m of low.matchAll(/\b(i|we|you|he|she|they)'d\s+([a-z]+)/g)) if (!['like', 'love'].includes(m[2])) err(where, `fora do A2: 'd + ${m[2]} (would/had, B1) → "${text}"`);
  for (const g of GATES) {
    let s = t;
    for (const a of g.allow ?? []) if (reached(p, ...a.at)) s = s.replace(a.re, ' ');
    if (!reached(p, ...g.at) && g.re.test(s)) err(where, `${g.what} antes da hora (${posLabel(p)}) → "${text}"`);
  }
}

/* ─────────── erros proibidos em frases e falas (só em callout ou alternativa errada) ─────────── */
const V3 = 'has|goes|does|works|lives|starts|finishes|gets|wakes|comes|reads|studies|eats|sleeps|watches|speaks|arrives|walks|takes|teaches|learns|writes|asks|answers|opens|closes|uses|washes|cleans|likes|wants|needs|knows|drinks|costs|buys|pays|orders|plays|loves|hates|dances|sings|travels|relaxes|draws|calls|helps|meets|visits|sees|gives|shows|waits|tells|thinks|swims|drives|cooks|rides|runs|paints|skis|says|brings|signs|wears|rains|snows|means|remembers|understands|hears|finds|leaves|looks|hurries|sends|smiles|talks|makes|sits|stands|stays|enjoys|invites|decides|plans|moves|carries|tries|laughs|cries|rests|receives|chats|texts|happens';
const STATIVE_ING = 'liking|loving|hating|wanting|needing|knowing|understanding|remembering|meaning|hearing|believing|owning|preferring';
const BASE = 'work|study|eat|drink|sleep|read|write|swim|run|play|talk|make|wear|cook|watch|dance|sing|live|wait|look|go|come|sit|stand|rain|snow|send|smile|stay|enjoy|visit|travel';
const UNC = 'water|bread|rice|milk|sugar|cheese|money|meat|homework|music|news|ice|noise|internet|furniture|traffic|luggage|information|advice';
const IRREG_PAST = 'went|came|saw|ate|drank|made|took|gave|did|had|got|bought|brought|thought|found|lost|left|met|told|said|wrote|read|forgot|began|ran|knew|spoke|sat|stood|sent|slept|wore|won|flew|fell|broke|heard|paid|sold|spent|swam|sang|drove|rode';
const REGULARIZED = 'goed|comed|eated|drinked|buyed|bringed|thinked|finded|losed|leaved|meeted|teached|catched|runned|swimmed|writed|speaked|taked|gived|maked|haved|sayed|seed|knowed|telled|feeled|sleeped|getted|sitted|standed|weared|breaked|falled|flyed|drived|rided|sended|singed|spended|winned';
const COMP = 'bigger|smaller|cheaper|taller|shorter|older|younger|newer|faster|slower|hotter|colder|warmer|cooler|longer|higher|lower|safer|easier|happier|busier|dirtier|noisier|quieter|darker|brighter|deeper|later|earlier|better|worse|nicer|larger';
const ADJ1 = 'big|small|cheap|tall|short|old|young|new|fast|slow|hot|cold|warm|cool|good|bad|nice|long|high|low|safe|easy|happy|busy|dirty|noisy|quiet|dark|bright|deep|late|early|large';
const PLURAL_COUNT = 'people|friends|things|cars|books|apples|eggs|bananas|tomatoes|potatoes|bottles|boxes|cookies|sandwiches|children|cups|dollars|hours|days|weeks|years|tickets|photos|songs|games|movies';
const AGREEMENT: [RegExp, string][] = [
  // herdados do A1
  [/\b(he|she|it)\s+(don't|do not)\b/i, 'he/she/it pede doesn\'t'],
  [/(?<!\b(?:does|doesn't|does not|did|didn't|did not|to|will|can|could|should|must|might|may)\s+)\b(he|she|it)\s+have\b(?!\s+to\b)/i, 'he/she/it pede has'],
  [new RegExp(`\\b(doesn't|does not|didn't|did not)\\s+(${V3})\\b`, 'i'), 'depois de doesn\'t/didn\'t, o verbo fica na forma básica'],
  [new RegExp(`\\b(does|did)\\s+(he|she|it|\\w+)\\s+(${V3})\\b`, 'i'), 'em Does…?/Did…?, o verbo fica na forma básica'],
  [new RegExp(`\\bhow many\\s+(${UNC})\\b`, 'i'), 'incontável pede How much'],
  [new RegExp(`\\bhow much\\s+(${PLURAL_COUNT})\\b`, 'i'), 'contável no plural pede How many'],
  [new RegExp(`\\b(a|an)\\s+(${UNC})\\b`, 'i'), 'incontável não leva a/an'],
  [new RegExp(`\\b(water|bread|rice|milk|sugar|cheese|money|meat|homework|music|furniture|traffic|luggage)s\\b`, 'i'), 'incontável não tem plural'],
  [/\b(loves?|likes?|hates?|calls?|helps?|meets?|visits?|invites?|with|for)\s+(he|she|we|they)\b/i, 'depois de verbo ou preposição, use o pronome objeto (him, her, us, them)'],
  [/\b(likes?|loves?|enjoy(s|ed)?)\s+very much\b/i, 'very much vai no fim: I like it very much'],
  [/\b(can|can't|cannot|could|couldn't|should|shouldn't|must|mustn't|might|will|won't)\s+to\s+[a-z]+/i, 'depois de modal, o verbo vem sem to'],
  [/\bmay\s+to\s+[a-z]+/, 'depois de modal, o verbo vem sem to'],
  [new RegExp(`\\b(can|can't|cannot|could|should|must|might|will|won't)\\s+(${V3}|${IRREG_PAST})\\b`, 'i'), 'depois de modal, o verbo fica na forma básica'],
  [/\b(do|does|don't|doesn't)\s+(i|you|he|she|it|we|they|[a-z]+)\s+can\b|\b(don't|doesn't)\s+can\b/i, 'can não usa do/does: Can you…? / I can\'t'],
  [/\bi know (swim|drive|cook|ride|speak|play|dance|sing|ski|paint)\b/i, '"saber fazer" é can: I can swim'],
  [/(^|[.!?]\s+)(is|isn't|was|wasn't)\s+(raining|snowing|sunny|cloudy|windy|cold|hot)\b|\bhere (is|was) (raining|snowing|cold|hot|sunny|windy)\b/i, 'clima pede o sujeito it: It was cold'],
  [new RegExp(`\\b(am|is|are|was|were|i'm|you're|he's|she's|it's|we're|they're|isn't|aren't|wasn't|weren't)\\s+(not\\s+)?(${STATIVE_ING})\\b`, 'i'), 'verbo de estado não vai para -ing'],
  [new RegExp(`\\b(i'm|you're|he's|she's|we're|they're|i am|you are|he is|she is|we are|they are)\\s+(not\\s+)?(${BASE})\\b`, 'i'), 'be + verbo pede -ing: I\'m working'],
  [new RegExp(`\\b(am|is|are)\\s+(i|you|he|she|we|they)\\s+(${BASE})\\b`, 'i'), 'na pergunta, be + sujeito + verbo -ing'],
  [/\b(mak|tak|writ|danc|com|hav|driv|rid|us|clos|smil|liv|leav|mov|shar|giv|decid|invit|receiv)eing\b|\b(runing|swiming|siting|stoping|geting|puting|shoping|begining|planing|chating)\b/i, 'grafia do -ing (making, running, planning)'],
  [/(?<!\band\s)\bi\s+(is|are)\b|\b(he|she|it)\s+(am|are)\b|\b(you|we|they)\s+(am|is)\b/i, 'concordância do be (I am, she is, they are)'],
  [/\bplay(s|ed)?\s+the\s+(soccer|basketball|baseball|tennis|video games)\b/i, 'esporte não leva the: play soccer'],
  [new RegExp(`\\bthere (are|were)\\s+(some\\s+|any\\s+)?(${UNC})\\b|\\bthere (aren't|weren't)\\s+(any\\s+)?(${UNC})\\b`, 'i'), 'incontável é singular: there was/is'],
  // passado (T1–T2)
  [/(?<!\band\s)\b(i|he|she|it)\s+were\b(?!\s+(you|we|they)\b)/i,'concordância do passado de be (I/he/she/it was)'],
  [/\b(you|we|they|people)\s+was\b/i, 'concordância do passado de be (you/we/they were)'],
  [/\bthere were\s+(a|an|one)\b/i, 'singular pede there was'],
  [/\bthere was\s+(many|two|three|four|five|some\s+\w+s)\b/i, 'plural pede there were'],
  [new RegExp(`\\b(${REGULARIZED})\\b`, 'i'), 'verbo irregular com -ed (went, came, ate…)'],
  [new RegExp(`\\b(did|didn't|did not)\\s+(\\w+\\s+)?(${IRREG_PAST}|[a-z]{2,}ed)\\b`, 'i'), 'depois de did/didn\'t, o verbo fica na forma básica (sem -ed)'],
  [/\b(was|were|wasn't|weren't)\s+(go|come|eat|have|do|make|take|see|know|visit|study|work|live|stay|play|watch|cook|call|arrive|enjoy)\b/i, 'be + verbo base não é passado: I went / I visited'],
  [/\bwhat did happen\b|\bwho did (call|help|visit|invite|come|win)\b/i, 'pergunta de sujeito sem did: What happened? Who called?'],
  [/\b(yesterday|last (night|week|weekend|year|month))\s+(i|we|you|they|he|she)\s+(am|is|are)\b/i, 'tempo passado pede was/were'],
  // futuro (T3)
  [/(?<!\b(?:am|is|are|was|were|isn't|aren't|wasn't|weren't|not)\s+)\b(i|you|we|they|he|she|it)\s+going to\b/i, 'falta o be: I\'m going to'],
  [/\bwill\s+(going|goes|went|gone|is|are|am)\b|\bwon't\s+(going|goes|went)\b/i, 'will + verbo na forma básica'],
  [/\bgoing to\s+(went|goes|going)\b/i, 'going to + verbo na forma básica'],
  [/\bi\s+go to\s+(rent|buy|move|save|share|spend|sell|look for)\b/i, 'plano futuro pede going to: I\'m going to rent'],
  [/(^|[.!?]\s+)(is|isn't|was|wasn't)\s+going to\s+(rain|snow|be)\b/i, 'clima pede o sujeito it: It\'s going to rain'],
  [/\bgonna\b|\bwanna\b/i, 'gonna/wanna só na fala: escreva going to / want to'],
  [/\b(i|we|you|they)\s+think\s+(it|he|she|they|we|you|i)\s+(won't|will not)\b/i, 'negue o think: I don\'t think it will'],
  [/\bprobably\s+(i|you|he|she|it|we|they)\s+(will|won't)\b/i, 'probably vem depois de will e antes de won\'t: He\'ll probably… / He probably won\'t…'],
  [/\b(will|won't)\s+probably\s+not\b/i, 'probably vem depois de will e antes de won\'t: He\'ll probably… / He probably won\'t…'],
  [/\bshall\s+(you|he|she|they|it)\b/i, 'shall só com I e we (Shall I…? / Shall we…?)'],
  [/\b(i|we)\s+(meet|see|visit)\s+[^.?!]*\b(tomorrow|tonight|next (week|weekend|month|monday|tuesday|wednesday|thursday|friday|saturday|sunday))\b/i, 'compromisso marcado pede present continuous: I\'m meeting Emma tomorrow'],
  // passado (T2)
  [/\b(go|goes|went|going|come|comes|came|coming|get|gets|got|getting|arrive|arrived)\s+to\s+home\b/i, 'home sem to: I went home'],
  [/\bin the end of\b/i, 'no fim de algo é at the end of (in the end = no final das contas)'],
  [/\bi was born in\s+\d{4},\s*(january|february|march|april|may|june|july|august|september|october|november|december)\b/i, 'data em inglês: in May 1998 / on May 5, 1998'],
  // comparações (T4)
  [new RegExp(`\\b(more|less)\\s+(${ADJ1}|${COMP})\\b`, 'i'), 'adjetivo curto: bigger (não more big / more bigger)'],
  [new RegExp(`\\b(${COMP})\\s+that\\b`, 'i'), 'comparativo pede than'],
  [new RegExp(`\\bthe most\\s+(${ADJ1}|[a-z]+est)\\b`, 'i'), 'superlativo curto: the biggest'],
  [/\bthe (better|worse) (of|in)\b|\bbadder\b|\bgooder\b|\bmore good\b/i, 'irregulares: better, the best, worse, the worst'],
  [/\b(too much|very)\s+(expensive|big|small|cold|hot|late|early)\s+(for|to)\b/i, 'too + adjetivo (sem much)'],
  [/\benough\s+(big|small|cheap|good|old|warm|fast|tall)\b/i, 'adjetivo + enough: big enough'],
  [new RegExp(`\\bthe\\s+([a-z]+est|best|worst|most\\s+[a-z]+)(\\s+[a-z]+)?\\s+of\\s+(chicago|the city|the world|brazil|new york|the us|america|the country|illinois|pilsen|the building)\\b`, 'i'), 'superlativo + lugar pede in: the tallest tower in Chicago'],
  [/\btoo much\s+(expensive|cheap|big|small|cold|hot|warm|late|early|far|old|young|noisy|dangerous|difficult|tired|heavy|long|short|busy|dirty|quiet|crowded)\b/i, 'too + adjetivo (sem much): too expensive'],
  [/\bas\s+[a-z]+(er|ier)\s+as\b|\bas\s+(big|small|cheap|expensive|good|bad|tall|old|quiet|noisy|safe|hot|cold|warm)\s+than\b/i, 'igualdade: as big as (adjetivo simples e as)'],
  // quantidade, movimento e need (T5)
  [/\benough of\s+(money|time|space|boxes|food|people|chairs|water|bread|things)\b/i, 'enough + substantivo, sem of: enough money'],
  [new RegExp(`\\ba little\\s+(${PLURAL_COUNT}|onions|boxes)\\b`, 'i'), 'contável no plural pede a few'],
  [/\b(get|gets|got|getting)\s+in\s+(the|a|my|our|your)\s+(bus|train|plane|subway|bike)\b/i, 'ônibus, trem e avião: get on (get in é para carro e táxi)'],
  [/\b(get|gets|got|getting)\s+out\s+(the|a|my|our|your)\s+(car|taxi)\b/i, 'sair do carro: get out of the car'],
  [/\bcross(es|ed|ing)?\s+by\b/i, 'atravessar: walk across / cross the street (sem by)'],
  [/\b(need|needs|needed)\s+of\b/i, 'need sem of: I need a truck'],
  // present perfect (T6)
  [new RegExp(`\\b(i|you|we|they|he|she)\\s+(already|just)\\s+(have|has)\\s+(${IRREG_PP}|[a-z]+ed)\\b`, 'i'), 'just/already ficam entre have e o particípio: I\'ve already eaten'],
  [/\b(has|have|'s|'ve)\s+gone\s+to\b[^.?!]*\b(twice|once|(two|three|four|five|many)\s+times)\b/i, 'experiência (foi e voltou) pede been: She\'s been to NY twice'],
  [/\bhow long time\b/i, 'How long…? (sem time)'],
  [new RegExp(`\\b(have|has|'ve|'s|haven't|hasn't)\\s+(?!(?:been|lived|known|worked|had)\\b)(${IRREG_PP}|[a-z]+ed)\\b[^.?!]*\\b(since|for (a long time|(two|three|four|five|six|seven|eight|nine|ten|twenty|many|\\d+) (years?|months?|weeks?|days?)))\\b`, 'i'), 'no A2, for/since só com be, live, know, work e have (decisão D1 da grade)'],
  [new RegExp(`\\b(have|has|'ve|haven't|hasn't)\\s+((i|you|we|they|he|she|it)\\s+)?(ever\\s+|never\\s+|just\\s+|already\\s+)?(went|came|saw|ate|did|took|gave|wrote|ran|began|drank|spoke|broke|knew|was|were|flew|swam)\\b`, 'i'), 'present perfect pede o particípio (gone, seen, eaten…)'],
  [/\b(have|has|'ve|haven't|hasn't)\b[^.?!]*\b(yesterday|ago|last (night|week|weekend|year|month|monday|tuesday|wednesday|thursday|friday|saturday|sunday)|in (19|20)\d\d)\b/i, 'tempo definido pede past simple (I visited NY last year)'],
  [/\bsince\s+(one|two|three|four|five|six|seven|eight|nine|ten|\d+)\s+(years?|months?|weeks?|days?|hours?)\b/i, 'duração pede for: for three years'],
  [/\b(i|you|we|they)\s+(live|work|am|know|are)\b[^.?!]*\bsince\b|\b(he|she)\s+(lives|works|is|knows)\b[^.?!]*\bsince\b/i, 'com since, use o present perfect: I\'ve lived here since…'],
  // modais (T7)
  [/(?<!\b(?:does|doesn't|did|didn't|not|will|won't|can|can't|might|should)\s+)\b(he|she|it|bia|emma|tom|rafa|linda|sam|helena)\s+have to\b/i, 'he/she pede has to'],
  [/\b(you|i|we|they)\s+don't must\b|\bdoesn't must\b/i, 'must não usa do: You mustn\'t'],
  [/\bcould\s+(you|i|we|he|she|they)\s+to\s+[a-z]+/i, 'Could you…? sem to: Could you help me?'],
  [/\b(i|you|we|they|he|she)\s+could\s+(?!not\b)[a-z]+\b[^.?!]*\b(yesterday|last (night|week|weekend|monday|tuesday|wednesday|thursday|friday|saturday|sunday)|this morning)\b/i, 'uma vez só que deu certo pede passado simples: I opened it yesterday'],
  [/\b(i'm|i am|you're|you are|he's|he is|she's|she is|we're|we are|they're|they are|is|was|were)\s+with\s+(a\s+)?(headache|stomachache|toothache|fever|flu|cough|cold)\b/i, '"estou com" dor/febre pede have: I have a headache'],
  [/\b(foots|tooths|mans|womans|childs)\b/i, 'plural irregular: feet, teeth, men, women, children'],
  [/\b(broke|break|breaks|hurt|hurts|cut|cuts)\s+the\s+(arm|leg|foot|hand|back|head|finger|nose|ear|tooth)\b/i, 'parte do corpo pede possessivo: I hurt my arm'],
  // sentimentos, verbo + to/-ing e too/either (T8)
  [/\b(i'm|i am)\s+(so\s+|very\s+|really\s+)?(boring|tiring)\b/i, 'como a pessoa se sente pede -ed: I\'m bored (I\'m boring = sou chato)'],
  [/\bafraid\s+(from|with)\b/i, 'afraid of'],
  [/\b(enjoy|enjoys|enjoyed|enjoying|finish|finishes|finished|mind|minds)\s+to\s+[a-z]+/i, 'enjoy/finish + -ing: I enjoy running'],
  [/\b(decide|decides|decided|want|wants|wanted|hope|hopes|hoped|plan|plans|planned|need|needs|needed|learn|learns|learned|forget|forgets|forgot|promise|promised)\s+(?!(?:something|anything|nothing|everything|morning|evening|building|thing)\b)[a-z]+ing\b/i, 'decide/want/hope/plan/learn + to: I decided to run'],
  [/\b(don't|doesn't|didn't|can't|isn't|aren't|wasn't|weren't|won't)\b[^.?!]*\btoo\s*[.!?]/i, 'na negativa, either: I don\'t like it either'],
  [/\bcongratulation\b(?!s)/i, 'sempre no plural: Congratulations!'],
  [/\bproud\s+(for|with)\b/i, 'proud of: I\'m proud of you'],
  // convites, desculpas, viagem e telefone (T9)
  [/\b(how|what)\s+about\s+(go|eat|watch|play|have|see|visit|make|take|meet|do|try|cook|order|get|come|walk|ride|stay)\b/i, 'How about + -ing: How about going…?'],
  [/\bwhy (we|you) don't\b/i, 'pergunta: Why don\'t we…?'],
  [/\bsorry\s+(for|about)\s+(be|come|arrive|forget|miss|call|wake)\b/i, 'sorry for + -ing: Sorry for being late / Sorry I\'m late'],
  [/\b(do|did|does|doing)\s+(the|a|my|our|your)\s+check[- ]?(in|out)\b/i, 'check in é verbo: I\'d like to check in'],
  [/\bwho(\s+is|'s)\s+speaking\b/i, 'ao telefone: Who\'s calling?'],
  [/\bcall\s+(you|him|her|them|me|us|it)\s+back\b/i, 'pronome no meio do phrasal verb fica para o B1: I\'ll call back'],
  [/\b(advices|informations|furnitures)\b/i, 'incontável não tem plural'],
  // condicional, tempo e retrospectiva (T10)
  [/\bif\s+(i|you|we|they|he|she|it|[a-z]+)\s+(will|won't)\b|\bif\s+(i|you|we|they|he|she|it)'ll\b/i, 'depois de if, presente: If it snows, we\'ll…'],
  [/\b(when|before|after|until|as soon as)\s+(i|you|we|they|he|she|it)(\s+will|\s+won't|'ll)\b/i, 'depois de when/before/after/until, presente: When I arrive, I\'ll call'],
  [/\b(before|after)\s+to\s+[a-z]+/i, 'before/after + -ing: before leaving'],
  [/\b(am|is|are|i'm|you're|he's|she's|we're|they're)\s+(not\s+)?[a-z]+ing\b[^.?!]*\bsince\b/i, 'com since, present perfect: I\'ve lived here since…'],
  [/\bhappy birthday for\b/i, 'Happy birthday! / Happy birthday to you (sem for)'],
  [/\b(i|you|we|they|he|she)\s+(have|has|had)\s+(good\s+|a lot of\s+)?luck\b/i, 'ter sorte é be lucky: You\'re lucky / I was lucky'],
  // quantidade e indefinidos (T5)
  [new RegExp(`\\bmuch\\s+(${PLURAL_COUNT})\\b`, 'i'), 'contável no plural pede many / a lot of'],
  [new RegExp(`\\bmany\\s+(${UNC})\\b`, 'i'), 'incontável pede much / a lot of'],
  [new RegExp(`\\ba few\\s+(${UNC})\\b`, 'i'), 'incontável pede a little'],
  [/\b(nobody|no one|nothing)\s+(don't|doesn't|didn't|isn't|wasn't)\b/i, 'nobody/nothing já é negativo'],
  [/\b(everybody|everyone|somebody|someone|nobody)\s+(are|were|have)\b/i, 'everybody/someone pede verbo no singular'],
  [/\b(don't|doesn't|didn't|can't|won't|isn't|wasn't)\s+(\w+\s+)?(nothing|nobody|nowhere|no one)\b/i, 'dupla negativa: I don\'t know anything'],
  // -ed/-ing, advérbios e possessivos (T8)
  [/\binteresting in\b/i, 'interested in (a pessoa) × interesting (a coisa)'],
  [/\b(runs?|speaks?|plays?|sings?|dances?|swims?|cooks?|drives?|ran|spoke|played|sang|danced|swam|cooked|drove)\s+(very\s+|really\s+)?good\b/i, 'advérbio: well (não good)'],
  [/\b(speaks?|spoke)\s+(very\s+|really\s+)?well\s+(english|spanish|portuguese)\b/i, 'objeto antes do advérbio: speaks English well'],
  [/\b(it's|it is|is)\s+(my|your|our|their)\s*[.!?]/i, 'pronome possessivo: It\'s mine'],
  [/\bthe (mine|yours|hers|ours|theirs)\b/i, 'pronome possessivo sem the'],
  [/\b(i'm|i am|we're|we are)\s+agree\b/i, 'agree é verbo: I agree'],
];
function agreementCheck(where: string, text: string) {
  const t = text.replace(/[’]/g, "'");
  for (const [re, what] of AGREEMENT) if (re.test(t)) err(where, `erro de concordância (${what}) → "${text}"`);
  for (const m of t.toLowerCase().matchAll(/(?<!\b(?:am|is|are|was|were|isn't|aren't|wasn't|weren't)\s+)\b(i|you|he|she|we|they)\s+([a-z]+ing)\b/g))
    if (!ING_ADJ.has(m[2])) err(where, `falta o be antes do -ing (${m[1]} ${m[2]}) → "${text}"`);
}

/* ─────────── elenco e linha do tempo (GRADE-EN-A2.md, D4) ─────────── */
const CAST = ['bia', 'rafa', 'emma', 'tom', 'linda', 'sam'];
/** Voz convidada: Helena só no T3-l6 e no T6. */
const guestAllowed = (id: string, p: Pos) => id === 'helena' && ((p.t === 3 && p.l === 6) || p.t === 6);
const BIRTH: Record<string, string> = { bia: '2000-05-05', rafa: '1998-12-12', emma: '1997-10-21', sam: '2004-06-08' };
/** Período da história de cada Tópico (ano de 2027). */
const STORY: Record<number, [string, string]> = {
  1: ['2027-01-04', '2027-01-31'], 2: ['2027-01-15', '2027-02-28'], 3: ['2027-02-15', '2027-03-31'], 4: ['2027-03-01', '2027-03-31'],
  5: ['2027-04-01', '2027-04-30'], 6: ['2027-05-01', '2027-05-31'], 7: ['2027-06-01', '2027-07-31'], 8: ['2027-08-01', '2027-10-31'],
  9: ['2027-10-01', '2027-11-30'], 10: ['2027-12-01', '2027-12-31'],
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
  for (const m of text.matchAll(/\b(Bia|Rafa|Emma|Sam)\s+(?:is|was|turned|turns)\s+(\d+|twenty(?:-\w+)?|thirty(?:-\w+)?)\b/g)) { const n = parseNum(m[2]); if (n) claims.push([m[1].toLowerCase(), n]); }
  if (speaker) for (const m of text.matchAll(/\bI'm\s+(\d+|twenty(?:-\w+)?|thirty(?:-\w+)?)(?=\s+years old|[.!?,])/g)) { const n = parseNum(m[1]); if (n) claims.push([speaker, n]); }
  for (const [who, n] of claims) {
    const b = BIRTH[who]; if (!b) continue;
    const ok = [ageOn(b, span[0]), ageOn(b, span[1])];
    if (!ok.includes(n)) err(where, `idade incoerente: ${who} tem ${ok[0]}${ok[1] !== ok[0] ? ` ou ${ok[1]}` : ''} anos no T${p.t} (texto diz ${n})`);
  }
}

/* ─────────── A1 (só leitura): léxico, vocabulário e cartões ─────────── */
const a1Registry: any[] = existsSync(join(A1, '_producao/registro-a1.json')) ? readAt(A1, '_producao/registro-a1.json') : [];
if (!a1Registry.length) err('A1', `registro do A1 não encontrado em ${A1} (use --a1)`);
const a1Terms = new Map(a1Registry.map((x) => [norm(x.term), x.lesson]));
const a1Ids = new Set(a1Registry.map((x) => x.id));
const a1Tokens = new Set<string>();
const a1Cards = new Map<string, string>();
const a1Dir = join(A1, 'lessons', 'basico');
if (existsSync(a1Dir)) for (const t of readdirSync(a1Dir)) for (const f of readdirSync(join(a1Dir, t))) {
  const l = readAt(a1Dir, join(t, f));
  const byId = new Map<string, any>();
  l.sentences.forEach((s: any) => { byId.set(s.id, s); tokenize(s.target).forEach((x) => a1Tokens.add(x)); });
  l.situations.forEach((sit: any) => sit.lines.forEach((x: any) => { byId.set(x.id, x); tokenize(x.target).forEach((y) => a1Tokens.add(y)); }));
  l.vocabulary.forEach((v: any) => tokenize(v.term).forEach((x) => a1Tokens.add(x)));
  l.exercises.forEach((e: any) => e.passage && tokenize(e.passage).forEach((x) => a1Tokens.add(x)));
  for (const id of l.flashcards?.auto?.sentences ?? []) if (byId.has(id)) a1Cards.set(norm(byId.get(id).target), `A1 ${l.id}`);
}
if (!a1Tokens.size) err('A1', `lições do A1 não encontradas em ${a1Dir}`);
const PV_A1 = ['come in', 'sit down', 'stand up', 'look at', 'listen to', 'write down', 'turn on', 'turn off', 'get on', 'get off', 'wake up', 'get up',
  'go out', 'come back', 'go back', 'put on', 'take off', 'look for', 'try on', 'hurry up'];
/** Trilha phrasal-verbs, trecho A2 (itens 21–45) e as 2 reservas. */
const PV_A2 = ['wait for', 'get back', 'give back', 'grow up', 'come on', 'pick up', 'go away', 'throw away', 'find out', 'get in', 'get out',
  'clean up', 'stay up', 'look after', 'take out', 'turn up', 'turn down', 'lie down', 'work out', 'slow down', 'put away', 'check in',
  'check out', 'fill in', 'call back'];
const PV_RESERVE = ['get together', 'go on'];

/* ─────────── Série (Nível), léxico e lições ─────────── */
const seriesRaw = read('_producao/series-pre-intermediario.json');
const sr = SeriesIndex.safeParse(seriesRaw);
if (!sr.success) sr.error.issues.forEach((i) => err('series-pre-intermediario', `${i.path.join('.')}: ${i.message}`));
if (seriesRaw.id !== 'pre-intermediario' || seriesRaw.proficiencyLevel !== 'A2') err('series-pre-intermediario', 'id "pre-intermediario" e proficiencyLevel "A2"');
walkStrings(seriesRaw, (s, p) => STUDENT_TERMS.forEach(([re, m]) => re.test(s) && err(`series-pre-intermediario.${p}`, m)));
const lexFile = read('_producao/lexico-a2.json');
const lexLessons = new Map<string, string[]>(Object.entries(lexFile.lessons ?? {}));
const allowed = new Set<string>([...a1Tokens, ...a1Registry.flatMap((x) => tokenize(x.term)), ...(lexFile.proper ?? []).flatMap((x: string) => tokenize(x))]);

const registry: any[] = read('_producao/registro-a2.json');
const globalTerms = new Map<string, string>();
const globalVocabIds = new Map<string, string>();
const globalCards = new Map<string, string>(a1Cards);
const pvLessons = new Set<string>();
const pvOrder: string[] = [];
const pvChecks: { where: string; text: string }[] = [];
const stats: any = { study: 0, grammar: 0, lessons: 0, vocab: 0, sentences: 0, lines: 0, situations: 0, exercises: 0, quiz: 0, lex: 0, cards: { frases: 0, vocabulario: 0 } };
const fileIds = new Set<string>();

let studyNum = 0;
const topicIds = (seriesRaw.topics as any[]).map((t) => t.id);
const expectedTopics = ['t00', ...Array.from({ length: 10 }, (_, i) => `t${i + 1}`), 't11'].map((x) => `pre-intermediario-${x}`);
if (topicIds.join() !== expectedTopics.join()) err('series-pre-intermediario', `Tópicos aprovados: ${expectedTopics.join(', ')}`);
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
    if (!declared) err(W, 'lição sem entrada no léxico (_producao/lexico-a2.json): rode o build');
    lexLessons.delete(l.id);
    const grammarText = l.grammar.flatMap((g) => [g.title, ...g.blocks.flatMap((b: any) =>
      b.type === 'table' ? [...b.headers, ...b.rows.flat()] : b.type === 'pattern' ? b.slots.map((x: any) => x.text) : b.md ? [b.md] : [])]).join('\n');
    const grammarTokens = new Set(tokenize(grammarText));
    for (const f of declared ?? []) {
      if (FEATURES.has(f)) { allowed.add(f); continue; }
      if (f !== f.toLowerCase() || /\s/.test(f)) err(`${W}.lexico`, `forma declarada em minúsculas e sem espaço: "${f}"`);
      if (!grammarTokens.has(f.toLowerCase())) err(`${W}.lexico`, `forma declarada "${f}" não aparece na Gramática da lição (declare só o que a lição ensina)`);
      if (a1Tokens.has(f.toLowerCase())) warn(`${W}.lexico`, `forma "${f}" já é do A1: não precisa ser declarada`);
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
      scopeCheck(where, text, p); agreementCheck(where, text); lexCheck(where, text, allowed, p); ageCheck(where, text, speaker, p);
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
      // Me too depois de uma fala negativa pede Me neither
      sit.lines.forEach((x: any, i: number) => {
        const prev = sit.lines[i - 1]?.target ?? '';
        if (/^me too\b/i.test(x.target.trim()) && /\b(don't|doesn't|didn't|can't|isn't|aren't|wasn't|weren't|won't|never)\b/i.test(prev))
          err(`${W}.${sit.id}.${x.id}`, `resposta a uma negativa pede Me neither → "${prev}" / "${x.target}"`);
      });
    }

    // vocabulário: IPA, exemplo, classe, unicidade no Nível e contra o A1, phrasal verbs
    for (const v of l.vocabulary) {
      const VW = `${W}.vocabulary.${v.id}`;
      if (!v.transliteration || !/^\/[^/]+\/$/.test(v.transliteration)) err(VW, 'IPA americano obrigatório entre barras em transliteration');
      if (v.transliteration && /[A-Z]|[ãõçéêáíóúg]/.test(v.transliteration)) err(VW, `IPA com letra que não é do IPA (use ɡ, não g): ${v.transliteration}`);
      if (!v.pos) err(VW, 'classe gramatical (pos) obrigatória');
      if (!v.exampleSentenceIds?.length) err(VW, 'vocábulo precisa de frase de exemplo');
      v.exampleSentenceIds?.forEach((id) => {
        const s = byId.get(id); if (!s) return;
        const t = norm(v.term).replace(/…/g, '').trim();
        const [w0, ...rest] = t.split(' ');
        const forms = [w0, w0 + 's', w0 + 'es', w0.replace(/y$/, 'ies'), w0 + 'ing', w0.replace(/e$/, '') + 'ing', w0 + w0.slice(-1) + 'ing',
          w0 + 'ed', w0 + 'd', w0.replace(/y$/, 'ied'), w0 + w0.slice(-1) + 'ed', ...(IRREG_FORMS[w0] ?? [])];
        if (!forms.some((f) => norm(s.target).includes([f, ...rest].join(' ')))) warn(VW, `a frase de exemplo ${id} não contém "${v.term}"`);
      });
      if (v.tags?.includes('phrasal-verb') && v.pos !== 'phrasal verb') err(VW, 'tag "phrasal-verb" exige pos "phrasal verb"');
      if (v.pos === 'phrasal verb') {
        pvLessons.add(l.id); pvOrder.push(norm(v.term));
        if (!v.tags?.includes('phrasal-verb')) err(VW, 'phrasal verb precisa da tag "phrasal-verb"');
        if (!v.note) err(VW, 'phrasal verb precisa de nota de uso');
        if (PV_A1.includes(norm(v.term))) err(VW, `phrasal verb do A1 (a trilha do A2 começa do 21): "${v.term}"`);
        else if (!PV_A2.includes(norm(v.term)) && !PV_RESERVE.includes(norm(v.term))) err(VW, `phrasal verb fora da trilha aprovada do A2: "${v.term}"`);
        v.exampleSentenceIds?.forEach((id) => { const s = byId.get(id); if (s) pvChecks.push({ where: VW, text: s.target }); });
      }
      scopeCheck(VW, v.term, p);
      const key = norm(v.term);
      if (a1Terms.has(key)) err(VW, `vocábulo já ensinado no A1 (${a1Terms.get(key)}): sentido novo vai na nota, não vira cartão`);
      if (a1Ids.has(v.id)) err(VW, `id de vocábulo já usado no A1: ${v.id}`);
      if (globalTerms.has(key)) err(VW, `vocábulo repetido no Nível (já em ${globalTerms.get(key)})`);
      globalTerms.set(key, W);
      if (globalVocabIds.has(v.id)) err(VW, `id de vocábulo repetido (já em ${globalVocabIds.get(v.id)})`);
      globalVocabIds.set(v.id, W);
      const reg = registry.find((x) => x.id === v.id);
      if (!reg || reg.lesson !== l.id || reg.term !== v.term || reg.cefr !== 'A2') err(VW, 'registro global desatualizado (rode o build)');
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

    // Anki: lista explícita = frases do banco + falas com 3+ palavras, sem repetir no Nível nem no A1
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
for (const id of lexLessons.keys()) err('_producao/lexico-a2.json', `lição "${id}" no léxico, mas fora do manifesto`);
// arquivos de lição fora do manifesto
const lessonsDir = join(ROOT, 'lessons', 'pre-intermediario');
if (existsSync(lessonsDir)) for (const t of readdirSync(lessonsDir)) for (const f of readdirSync(join(lessonsDir, t))) {
  const rel = `lessons/pre-intermediario/${t}/${f}`;
  if (!fileIds.has(rel)) err(rel, 'arquivo de lição fora do manifesto');
}
// mídia proibida no pacote (vídeo e bitmap)
const walk = (d: string): string[] => readdirSync(d).flatMap((f) => (statSync(join(d, f)).isDirectory() ? walk(join(d, f)) : [join(d, f)]));
for (const f of walk(ROOT)) if (/\.(png|jpe?g|gif|webp|bmp|mp4|webm|mov|avi)$/i.test(f)) err(f, 'mídia proibida no pacote: figuras só em SVG, áudio por síntese ou .mp3');

// Anki: frase de contexto de phrasal verb vira cartão
for (const c of pvChecks) if (!globalCards.has(norm(c.text))) err(c.where, `a frase de contexto do phrasal verb precisa virar cartão em Ingles::Frases: "${c.text}"`);
// trilha: ordem da numeração (21, 22, …) e coerência com o manifesto
const mainOrder = pvOrder.filter((x) => PV_A2.includes(x));
mainOrder.forEach((x, i) => { if (PV_A2[i] !== x) err('tracks.phrasal-verbs', `ordem da trilha: o item ${21 + i} é "${PV_A2[i]}", não "${x}"`); });
const tracks = existsSync(join(ROOT, '_producao/tracks-en-a2.json')) ? read('_producao/tracks-en-a2.json') : [];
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
if ((seriesRaw.topics as any[]).some((t) => t.id === 'pre-intermediario-t9' && t.lessons.length))
  for (const pv of PV_A2) if (!pvOrder.includes(pv)) err('tracks.phrasal-verbs', `trecho A2 da trilha incompleto: falta "${pv}"`);
if (registry.length !== globalVocabIds.size) err('registro-a2', `registro com ${registry.length} itens, lições com ${globalVocabIds.size}`);

/* ─────────── T11: marcos calculados das lições (GRADE-EN-A2.md, T11) ─────────── */
{
  const t11 = (seriesRaw.topics as any[]).find((t) => t.id === 'pre-intermediario-t11');
  const entry = t11?.lessons?.[0];
  if (stats.study >= 53 && !entry) err('pre-intermediario-t11', 'falta a lição de orientação da Reta Final A2');
  if (entry && existsSync(join(ROOT, entry.file))) {
    const l = read(entry.file);
    const text = l.grammar.flatMap((g: any) => g.blocks.map((b: any) => b.md ?? '')).join('\n').replace(/\*/g, '');
    const want: [number, string][] = [[stats.study, 'lições de estudo'], [stats.vocab, 'palavras e expressões novas'], [pvOrder.length, 'phrasal verbs'],
      [stats.grammar, 'pontos de gramática'], [stats.situations, 'diálogos'], [stats.sentences, 'frases de exemplo']];
    for (const [n, label] of want) if (!text.includes(`${n} ${label}`)) err(entry.id, `marco desatualizado: o texto precisa dizer "${n} ${label}" (calculado das lições)`);
    if (!/roteiro de autoavaliação/i.test(text) || !/Writing, Parte 6/.test(text) || !/Writing, Parte 7/.test(text) || !/Speaking, Parte 1/.test(text) || !/Speaking, Parte 2/.test(text))
      err(entry.id, 'falta o roteiro de autoavaliação (Writing Partes 6 e 7, Speaking Partes 1 e 2)');
    if (!/item 46/.test(text)) err(entry.id, 'ponte para o B1: a trilha continua do item 46');
  }
}

/* ─────────── Exame de Progressão (GRADE-EN-A2.md, D5: 55 questões, 60 min, 60/100, mínimos 12/16/12) ─────────── */
const END: Pos = { t: 10, l: 99 };
/** Texto em inglês de prova (Exame e Simulados): escopo do A2 inteiro, concordância e lista branca do Nível. */
const checkedTexts = new Set<string>();
const fullCheck = (where: string, text: string, speaker?: string) => {
  const key = `${where.split('.')[0]}|${speaker ?? ''}|${text}`;
  if (checkedTexts.has(key)) return;
  checkedTexts.add(key);
  scopeCheck(where, text, END); agreementCheck(where, text); lexCheck(where, text, allowed, END); ageCheck(where, text, speaker, END);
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
    if (examEntry.id !== 'pre-intermediario-exame' || examEntry.file !== 'exams/progression/pre-intermediario.json') err(XW, 'id aprovado: pre-intermediario-exame, em exams/progression/pre-intermediario.json');
    if (ex.id !== examEntry.id || ex.timeLimitSec !== examEntry.timeLimitSec || ex.passPercent !== examEntry.passPercent) err(XW, 'entrada series[pre-intermediario].exam difere do arquivo (id, timeLimitSec ou passPercent)');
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
    // banco: as questões quiz de T1–T10 copiadas sem alteração (o Desafio e o Exame cobram o mesmo conteúdo)
    const quizSource = new Map<string, any>();
    for (const t of seriesRaw.topics as any[]) for (const e of t.lessons) {
      if (!existsSync(join(ROOT, e.file))) continue;
      const l = read(e.file);
      const prefix = l.id.replace('pre-intermediario-', '').replace(/-/g, '');
      for (const q of l.exercises) if (!q.use || q.use.includes('quiz')) quizSource.set(`${prefix}-${q.id}`, q);
    }
    let own = 0, copied = 0, voc = 0;
    for (const x of ex.sentences ?? []) {
      if (/[✗✓*_`]/.test(x.target + x.translation)) err(`${XW}.${x.id}`, 'frase com marcador ou Markdown');
      if (!x.id.startsWith('ex-')) continue; // frases das lições: já validadas na lição de origem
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
    if (own !== 34) err(XW, `conteúdo próprio: 6 textos × 3 questões + 8 diálogos × 2 questões = 34 (tem ${own})`);
    stats.examQuestions = (ex.exercises ?? []).length;
    stats.examParts = { copied, voc, own };
  }
} else if (stats.study >= 53) err('exame', 'falta o Exame de Progressão (series[pre-intermediario].exam)');

/* ─────────── Simulados no formato A2 Key (GRADE-EN-A2.md, D6 e D7.8) ─────────── */
const DISCLAIMER = 'Simulado no formato do A2 Key (KET). Não oficial e sem vínculo com a Cambridge University Press & Assessment.';
const MOCK_PARTS: Record<string, number> = { rp1: 6, rp2: 7, rp3: 5, rp4: 6, rp5: 6, lp1: 5, lp2: 5, lp3: 5, lp4: 5, lp5: 5 };
/** Reading Parte 5: só palavra gramatical (artigo, preposição, pronome, auxiliar, modal, conjunção, quantificador, interrogativo). */
const GRAMMAR_WORDS = new Set(('a an the to for of in on at from with by about than as if when because so but and or how what who where why whose ' +
  'my your his her its our their me him us them it i you he she we they this that these those there ' +
  'is are was were be been am have has had do does did will would can could should must may might ' +
  'any some much many more most too very not no all every just already yet ever never since ago').split(' '));
/** Padrão dos SVGs (ARQUITETURA §12): ≤ 5 KB (erro > 8 KB), viewBox, currentColor, sem bitmap/fonte/script/externo/foreignObject/fundo branco. */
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
/** Textos já usados nas lições do A1 e do A2 e nos dois Exames: os Simulados são inéditos. */
const usedTexts = new Map<string, string>();
const addUsed = (t: string | undefined, from: string) => { if (t && words(t).length >= 4 && !usedTexts.has(norm(t))) usedTexts.set(norm(t), from); };
const addLesson = (l: any, from: string) => {
  l.sentences.forEach((s: any) => addUsed(s.target, from));
  l.situations.forEach((sit: any) => sit.lines.forEach((x: any) => addUsed(x.target, from)));
  l.exercises.forEach((x: any) => { addUsed(x.question, from); addUsed(x.passage, from); });
};
if (existsSync(a1Dir)) for (const t of readdirSync(a1Dir)) for (const f of readdirSync(join(a1Dir, t))) addLesson(JSON.parse(readFileSync(join(a1Dir, t, f), 'utf8')), 'lições do A1');
for (const t of seriesRaw.topics as any[]) for (const e of t.lessons) if (existsSync(join(ROOT, e.file))) addLesson(read(e.file), 'lições do A2');
for (const [base, rel, from] of [[A1, 'exams/progression/basico.json', 'Exame do A1'], [ROOT, examEntry?.file ?? '', 'Exame do A2']] as const) {
  if (!rel || !existsSync(join(base, rel))) { if (rel) err('simulados', `${from} não encontrado (${rel}) para a checagem de ineditismo`); continue; }
  const e = readAt(base, rel);
  (e.sentences ?? []).forEach((s: any) => s.target.split('\n').forEach((line: string) => addUsed(line.replace(/^[A-Z][a-z]+: /, ''), from)));
  (e.exercises ?? []).forEach((x: any) => { addUsed(x.question, from); addUsed(x.passage, from); });
}
const novel = (where: string, t: string, mockSeen: Map<string, string>, mid: string) => {
  const k = norm(t);
  if (words(t).length < 4) return;
  if (usedTexts.has(k)) err(where, `texto já usado nas ${usedTexts.get(k)}: "${t.slice(0, 60)}"`);
  const other = mockSeen.get(k);
  if (other && other !== mid) err(where, `texto repetido do Simulado ${other}: "${t.slice(0, 60)}"`);
  mockSeen.set(k, mid);
};
const mockEntriesPath = '_producao/mock-exams-en-a2.json';
const mockEntries: any[] = existsSync(join(ROOT, mockEntriesPath)) ? read(mockEntriesPath) : [];
if (stats.study >= 53 && mockEntries.map((e) => e.id).join() !== 'a2-key-1,a2-key-2') err('simulados', 'o A2 tem 2 Simulados (a2-key-1 e a2-key-2) em _producao/mock-exams-en-a2.json');
const allFigs = new Set<string>();
const mockSeen = new Map<string, string>();
stats.mockFigures = 0;
for (const entry of mockEntries) {
  const MW = `simulado ${entry.id}`;
  if (!/^a2-key-[12]$/.test(entry.id)) err(MW, 'ids aprovados: a2-key-1 e a2-key-2');
  if (entry.file !== `exams/mock/${entry.id}.json`) err(MW, `arquivo esperado: exams/mock/${entry.id}.json`);
  if (!existsSync(join(ROOT, entry.file))) { err(MW, `arquivo inexistente: ${entry.file}`); continue; }
  const raw = read(entry.file);
  const r = Exam.safeParse(raw);
  if (!r.success) r.error.issues.forEach((i) => err(MW, `${i.path.join('.')}: ${i.message}`));
  const ex: any = r.success ? r.data : raw;
  if (ex.id !== entry.id || ex.timeLimitSec !== entry.timeLimitSec || entry.proficiencyLevel !== 'A2' || ex.proficiencyLevel !== 'A2') err(MW, 'entrada difere do arquivo (id, tempo ou nível A2)');
  if (ex.kind !== 'mock') err(MW, 'Simulado é kind "mock"');
  if (ex.timeLimitSec !== 4200 || ex.passPercent !== 60 || ex.scoring?.scaleMax !== 100 || ex.scoring?.passScore !== 60) err(MW, 'total aprovado: 70 min, 60/100');
  if (ex.scoreGroups) err(MW, 'cada parte tem cronômetro e mínimo próprios: sem scoreGroups');
  if (!`${ex.title}\n${ex.instructions ?? ''}`.includes(DISCLAIMER)) err(MW, `falta o aviso obrigatório: "${DISCLAIMER}"`);
  if (!/Writing/.test(ex.instructions ?? '') || !/Speaking/.test(ex.instructions ?? '') || !/fora da nota/i.test(ex.instructions ?? '')) err(MW, 'as instruções precisam dizer que Writing e Speaking ficam fora da nota');
  if (/(^|\n)\s*\|.*\|/.test(ex.instructions ?? '')) err(MW, 'tabela Markdown nas instruções');
  const expected: Record<string, [number, number, number, number]> = { reading: [30, 2400, 60, 24], listening: [25, 1800, 40, 16] };
  const owner = new Map<string, string>();
  if ((ex.sections ?? []).map((s: any) => s.id).join() !== 'reading,listening') err(MW, 'seções: reading e listening, nessa ordem');
  for (const sec of ex.sections ?? []) {
    const e = expected[sec.id];
    if (!e) continue;
    if (sec.exerciseIds?.length !== e[0] || sec.timeLimitSec !== e[1] || sec.maxScore !== e[2] || sec.minScore !== e[3]) err(`${MW}.${sec.id}`, `formato aprovado: ${e[0]} questões, ${e[1] / 60} min, 0–${e[2]} (mín. ${e[3]})`);
    if (sec.draw || sec.fromLessons || sec.shuffle !== false) err(`${MW}.${sec.id}`, 'Simulado é prova fixa: shuffle false, sem draw nem fromLessons');
    for (const id of sec.exerciseIds ?? []) owner.set(id, sec.id);
    // as partes vêm na ordem do A2 Key
    const parts = (sec.exerciseIds ?? []).map((id: string) => id.split('-')[0]);
    if (parts.join() !== [...parts].sort().join()) err(`${MW}.${sec.id}`, 'questões fora da ordem das partes');
  }
  const counts: Record<string, number> = {};
  const sents = new Map<string, any>((ex.sentences ?? []).map((x: any) => [x.id, x]));
  const fixedCorrect: number[] = [];
  let p5Options: string | undefined;
  const p5Answers = new Set<number>();
  let figs = 0;
  const rp5: any[] = [];
  for (const q of ex.exercises ?? []) {
    const QW = `${MW}.${q.id}`;
    const part = q.id.split('-')[0];
    counts[part] = (counts[part] ?? 0) + 1;
    if (!(part in MOCK_PARTS)) { err(QW, 'id fora das partes aprovadas (rp1–rp5, lp1–lp5)'); continue; }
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
      if (part.startsWith('l') || part === 'rp5') err(QW, 'tipo de questão fora do formato da parte');
      if (q.options.length !== 3) err(QW, 'Reading: 3 alternativas');
      if (new Set(q.options).size !== q.options.length) err(QW, 'alternativas repetidas');
      if (part === 'rp2' && q.shuffle !== false) err(QW, 'Parte 2: alternativas A/B/C na ordem dos textos (shuffle false)');
      if (part === 'rp4' && q.skill !== 'vocabulary') err(QW, 'Parte 4: lacunas de vocabulário (skill vocabulary)');
      if (['rp1', 'rp2', 'rp3', 'rp4'].includes(part) && !q.passage) err(QW, 'Reading Partes 1 a 4: texto no passage');
      if (!/^Gap \(\d\)$/.test(q.question)) texts.push(q.question);
      if (q.passage) texts.push(part === 'rp2' ? q.passage.replace(/^[ABC]\. /gm, '') : q.passage);
      q.options.forEach((o: string) => fullCheck(QW, o.replace(/^[ABC]\. /, '')));
    }
    if (q.type === 'fill_blank') {
      if (part !== 'rp5') err(QW, 'resposta digitada na Reading só na Parte 5');
      if ((q.text.match(/\[\[1\]\]/g) ?? []).length !== 1 || q.blanks.length !== 1) err(QW, 'Parte 5: uma lacuna por questão');
      for (const a of q.blanks[0]?.accept ?? []) if (!GRAMMAR_WORDS.has(a.toLowerCase())) err(QW, `Parte 5: só palavra gramatical (não "${a}")`);
      rp5.push(q);
    } else if (part === 'rp5') err(QW, 'Parte 5: lacuna aberta (fill_blank)');
    if (q.type === 'listening') {
      if (!part.startsWith('l')) err(QW, 'escuta só na Listening');
      if (q.maxPlays !== 2) err(QW, 'escuta com maxPlays: 2');
      if (!q.question) err(QW, 'escuta do Simulado precisa de pergunta escrita');
      if (q.mode === 'choose_translation') err(QW, 'sem tradução no Simulado');
      if ((q.mode === 'dictation') !== (part === 'lp2')) err(QW, 'resposta digitada só (e sempre) na Listening Parte 2');
      if (!sents.has(q.sentenceId)) err(QW, `áudio ausente: ${q.sentenceId}`);
      if (q.mode === 'choose_text') {
        if (new Set(q.options).size !== q.options.length) err(QW, 'alternativas repetidas');
        if (part === 'lp5') {
          if (q.options.length !== 8) err(QW, 'Parte 5: 8 opções (A–H)');
          const k = JSON.stringify(q.options);
          if (p5Options && p5Options !== k) err(QW, 'Parte 5: as 8 opções são as mesmas nas 5 questões');
          p5Options = k;
          if (p5Answers.has(q.correct[0])) err(QW, 'Parte 5: cada opção é resposta de uma questão só');
          p5Answers.add(q.correct[0]);
          q.options.forEach((o: string) => fullCheck(QW, o));
        } else {
          if (q.options.length !== 3) err(QW, 'Listening Partes 1, 3 e 4: 3 alternativas');
          fixedCorrect.push(q.correct[0]);
          if (part !== 'lp1') q.options.forEach((o: string) => fullCheck(QW, o));
        }
      }
      texts.push(q.mode === 'dictation' ? q.question.replace('[[1]]', q.accept?.[0] ?? '') : q.question);
      if (q.mode === 'dictation' && !/\[\[1\]\]/.test(q.question)) err(QW, 'Parte 2: a anotação marca a lacuna com [[1]]');
    }
    for (const t of texts) { fullCheck(QW, t); novel(QW, t, t === q.question ? new Map() : mockSeen, entry.id); }
  }
  // Parte 5: o texto inteiro, com todas as lacunas preenchidas, passa pelas checagens do A2
  if (rp5.length) {
    let full = rp5[0].text.replace('[[1]]', rp5[0].blanks[0]?.accept?.[0] ?? '');
    rp5.slice(1).forEach((q, i) => { full = full.replace(`(${i + 2}) ___`, q.blanks[0]?.accept?.[0] ?? ''); });
    if (/___|\[\[/.test(full)) err(`${MW}.rp5`, 'Parte 5: as lacunas precisam ser (1) ___ … (6) ___, na ordem');
    fullCheck(`${MW}.rp5`, full);
    novel(`${MW}.rp5`, full, mockSeen, entry.id);
  }
  for (const [p, n] of Object.entries(MOCK_PARTS)) if ((counts[p] ?? 0) !== n) err(MW, `${p}: ${n} questões (tem ${counts[p] ?? 0})`);
  // resposta certa espalhada nas escutas de ordem fixa (nada de "sempre a A")
  for (const k of [0, 1, 2]) if (fixedCorrect.length && !fixedCorrect.includes(k)) err(MW, `Listening Partes 1, 3 e 4: a alternativa ${'ABC'[k]} nunca é a certa`);
  for (const x of ex.sentences ?? []) {
    if (/[✗✓*_`]/.test(x.target + x.translation)) err(`${MW}.${x.id}`, 'frase com marcador ou Markdown');
    if (/\d/.test(x.audio?.ttsText ?? '')) err(`${MW}.${x.id}`, 'ttsText com algarismos: escreva números e horários por extenso');
    if (!(ex.exercises ?? []).some((q: any) => q.sentenceId === x.id)) err(`${MW}.${x.id}`, 'áudio sem questão');
    for (const line of x.target.split('\n')) { const txt = checkLine(`${MW}.${x.id}`, line); if (txt) novel(`${MW}.${x.id}`, txt, mockSeen, entry.id); }
  }
  walkStrings(raw, (str, p) => STUDENT_TERMS.forEach(([re, m]) => re.test(str) && err(`${MW}.${p}`, m)));
  if (figs !== 15) err(MW, `15 figuras por Simulado, só na Listening Parte 1 (tem ${figs})`);
  stats.mockFigures += figs;
  console.log(`  ${entry.id}: ${(ex.exercises ?? []).length} questões (Reading ${ex.sections?.[0]?.exerciseIds?.length}, Listening ${ex.sections?.[1]?.exerciseIds?.length}), ${figs} figuras SVG`);
}
const figDir = join(ROOT, 'exams/mock/figures');
if (existsSync(figDir)) for (const f of readdirSync(figDir)) if (!allFigs.has(`exams/mock/figures/${f}`)) err('simulados', `figura sem uso: ${f}`);
// arquivos de prova fora das entradas
for (const [dir, ok] of [['exams/mock', new Set(mockEntries.map((e) => e.file))], ['exams/progression', new Set(examEntry ? [examEntry.file] : [])]] as const) {
  const d = join(ROOT, dir);
  if (existsSync(d)) for (const f of readdirSync(d)) if (f.endsWith('.json') && !ok.has(`${dir}/${f}`)) err(`${dir}/${f}`, 'arquivo de prova fora do manifesto e das entradas de Simulado');
}

/* ─────────── relatório ─────────── */
console.log(`  ${stats.lessons} lições · ${stats.vocab} vocábulos · ${stats.sentences} frases · ${stats.situations} diálogos (${stats.lines} falas) · ${stats.exercises} exercícios (${stats.quiz} quiz)`);
console.log(`  Lista branca: ${a1Tokens.size} formas do A1 + ${stats.lex} formas declaradas na Gramática do A2 + vocábulos do A2`);
console.log(`  Phrasal verbs: ${pvOrder.length} em ${pvLessons.size} lição(ões) (${pvOrder.join(', ') || '—'})`);
if (stats.examQuestions) console.log(`  Exame de Progressão: ${stats.examQuestions} questões no banco (${stats.examParts.copied} das lições, ${stats.examParts.voc} de significado, ${stats.examParts.own} próprias)`);
if (stats.mockFigures) console.log(`  Simulados A2 Key: ${mockEntries.length} provas, ${stats.mockFigures} figuras SVG`);
console.log(`  Anki: ${stats.cards.frases} cartões em Ingles::Frases · ${stats.cards.vocabulario} em Ingles::Vocabulario`);
errors.forEach((e) => console.log(e));
warnings.forEach((w) => console.log(w));
console.log(`\n${errors.length} erro(s), ${warnings.length} aviso(s)${strict ? ' [--strict]' : ''}`);
process.exit(errors.length || (strict && warnings.length) ? 1 : 0);
