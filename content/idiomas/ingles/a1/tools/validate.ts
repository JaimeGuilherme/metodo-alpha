/**
 * Validador do pacote Alpha Inglês — Nível Básico (A1).
 * Uso: npx tsx tools/validate.ts [--strict]
 *  - Schema v3 (Zod): Lesson, SeriesIndex, AnkiConfig, PedagogyConfig, AssessmentConfig, ScriptConfig.
 *  - Orientação: checkOrientationLesson (0 cartões, só Prática).
 *  - Carga cognitiva: checkLessonLoad.
 *  - Regras do A1 (GRADE-A1.md): exercícios, diálogos, IPA, frases corretas e completas, Anki por lista explícita
 *    (3+ palavras), escopo gramatical por Tópico, terminologia ("Nível", "método"), sem tabela Markdown,
 *    escuta idêntica ao áudio, vocabulário único no Nível, banco do Desafio ≥ 3× questões.
 * No modo --strict, avisos também reprovam.
 */
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import {
  AnkiConfig, AssessmentConfig, checkLessonLoad, checkOrientationLesson, Exam, Lesson, PedagogyConfig, ScriptConfig, SeriesIndex, Track,
} from '../schema/index';

const ROOT = join(import.meta.dirname, '..', 'content', 'en');
const strict = process.argv.includes('--strict');
const errors: string[] = [];
const warnings: string[] = [];
const err = (where: string, msg: string) => errors.push(`✗ ${where}: ${msg}`);
const warn = (where: string, msg: string) => warnings.push(`⚠ ${where}: ${msg}`);
const read = (rel: string) => JSON.parse(readFileSync(join(ROOT, rel), 'utf8'));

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

/** Estruturas além do A1 (nunca no Nível Básico) e as que só podem aparecer a partir de um Tópico. */
const NEVER_A1: [RegExp, string][] = [
  [/\b(was|were|wasn't|weren't)\b/, 'passado de to be (A2)'],
  [/\b(will|won't|gonna)\b|'ll\b/, 'futuro com will (A2)'],
  [/\bgoing to\b/, 'going to (A2)'],
  [/\b(could|couldn't|should|shouldn't|must|might|been)\b/, 'modal/tempo além do A1'],
  [/\bthan\b/, 'comparativo (A2)'],
  [/\b(did|didn't|went|came|saw|said|made|took|ate|drank|bought|gave|had|knew|thought|told|found|met|ran|wrote|spoke|sat|stood)\b/, 'past simple (A2)'],
];
const ED_OK = new Set(['red', 'bed', 'need', 'speed', 'tired', 'married', 'closed', 'interested', 'ted', 'fred', 'united', 'hundred']);
const ING_OK = new Set(['morning', 'evening', 'nothing', 'something', 'anything', 'everything', 'thing', 'things', 'ring', 'king', 'spring', 'building', 'ceiling', 'string', 'wing', 'living', 'thanksgiving', 'sing', 'bring', 'swing', 'sting']);
/** from = Tópico; lesson = lição do Tópico a partir da qual vale (para itens ensinados no meio do Tópico). */
type Gate = { re: RegExp; from: number; lesson?: number; what: string; allow?: { re: RegExp; from: number; lesson?: number }[] };
const GATES: Gate[] = [
  { re: /\b(a|an)\b/, from: 2, what: 'artigo a/an (T2)' }, // minúsculo: a letra "A" soletrada não conta
  { re: /\b(this|that|these|those)\b/i, from: 2, what: 'this/that/these/those (T2)' },
  { re: /\b(my|your)\b/i, from: 2, what: 'possessivos (T2)', allow: [{ re: /\b(my|your) (first name|last name|name|e-?mail|phone number)\b/gi, from: 1 }] },
  { re: /\b(his|her|its|our|their)\b/i, from: 2, what: 'possessivos (T2)' },
  { re: /\bthere(\s+(is|are|isn't|aren't)|'s)\b/i, from: 3, what: 'there is/are (T3)' },
  { re: /\b(do|don't)\b/i, from: 4, what: 'present simple com do (T4)', allow: [{ re: /how do you spell it/gi, from: 1 }, { re: /what do you do/gi, from: 2 }, { re: /(^|[.!?]\s+)(don't|do not)\b/gi, from: 2 }] },
  { re: /\b(have|haven't)\b/i, from: 4, what: 'have (T4)' },
  { re: /\b(does|doesn't|has|hasn't)\b/i, from: 5, what: 'present simple com he/she (T5)' },
  { re: /\b(always|usually|often|sometimes|never)\b/i, from: 5, what: 'advérbios de frequência (T5)' },
  { re: /\b(he|she|it|bia|emma|tom|rafa|linda|sam|kate|davi|carol)\s+(goes|works|lives|starts|finishes|gets|wakes|comes|reads|studies|eats|drinks|sleeps|watches|speaks|arrives|walks|takes|likes|wants|needs|knows)\b/i, from: 5, what: 'present simple na 3ª pessoa (T5)' },
  { re: /\b(me|him|us|them)\b/i, from: 7, lesson: 3, what: 'pronomes objeto (T7-l3)' },
  { re: /\b(because|but|why)\b/i, from: 7, lesson: 4, what: 'but/because/Why (T7-l4)' },
  { re: /\blet's\b/i, from: 7, lesson: 5, what: "Let's (T7-l5)" },
  // can verbo só no T8; antes: a fórmula Can I/we have…? (T6) e o substantivo can = lata (T6-l4)
  { re: /\b(can|can't|cannot)\b/i, from: 8, what: 'can (T8)', allow: [{ re: /\bcan (i|we) have\b/gi, from: 6 }, { re: /^can$|\bcans? of\b/gi, from: 6 }] },
  { re: /\bwould\b|'d\b/i, from: 99, what: 'would', allow: [{ re: /\bwould you like\b|\b(i|we)'d like\b|\b(i|we) would like\b/gi, from: 6 }] },
];
/** Erros de concordância (e de contável × incontável) que nunca podem aparecer numa frase ou fala (só em alternativa errada ou callout). */
const V3 = 'has|goes|does|works|lives|starts|finishes|gets|wakes|comes|reads|studies|eats|sleeps|watches|speaks|arrives|walks|takes|teaches|learns|writes|asks|answers|opens|closes|uses|washes|cleans|likes|wants|needs|knows|drinks|costs|buys|pays|orders|plays|loves|hates|dances|sings|travels|relaxes|draws|calls|helps|meets|visits|sees|gives|shows|waits|tells|thinks|swims|drives|cooks|rides|runs|paints|skis|says|brings|signs|wears|rains|snows|means|remembers|understands|hears|finds|leaves|looks|hurries|sends|smiles|talks|makes|sits|stands';
/** Verbos de estado (não vão para -ing) e verbos básicos que, depois de be, pediriam -ing. */
const STATIVE_ING = 'liking|loving|hating|wanting|needing|knowing|understanding|remembering|meaning|hearing|believing|owning|preferring';
const BASE = 'work|study|eat|drink|sleep|read|write|swim|run|play|talk|make|wear|cook|watch|dance|sing|live|wait|look|go|come|sit|stand|rain|snow|send|smile';
/** Incontáveis do A1 (sem a/an e sem plural). */
const UNC = 'water|bread|rice|milk|sugar|cheese|money|meat|homework|music';
const AGREEMENT: [RegExp, string][] = [
  [/\b(he|she|it)\s+(don't|do not)\b/i, 'he/she/it pede doesn\'t'],
  [/(?<!\b(?:does|doesn't|does not)\s+)\b(he|she|it)\s+have\b/i, 'he/she/it pede has'],
  [new RegExp(`\\b(doesn't|does not)\\s+(${V3})\\b`, 'i'), 'depois de doesn\'t, o verbo fica na forma básica'],
  [new RegExp(`\\bdoes\\s+(he|she|it|\\w+)\\s+(${V3})\\b`, 'i'), 'em Does…?, o verbo fica na forma básica'],
  // contável × incontável (T6)
  [new RegExp(`\\bhow many\\s+(${UNC})\\b`, 'i'), 'incontável pede How much'],
  [/\bhow much\s+(apples|eggs|bananas|tomatoes|potatoes|bottles|cans|boxes|cookies|sandwiches|people|children|books|cups)\b/i, 'contável no plural pede How many'],
  [new RegExp(`\\b(a|an)\\s+(${UNC})\\b`, 'i'), 'incontável não leva a/an'],
  [new RegExp(`\\b(${UNC})s\\b`, 'i'), 'incontável não tem plural'],
  // pronomes (T7): depois de verbo ou preposição vem o pronome objeto; esportes sem "the"
  [/\b(loves?|likes?|hates?|calls?|helps?|meets?|visits?|with|for)\s+(he|she|we|they)\b/i, 'depois de verbo ou preposição, use o pronome objeto (him, her, us, them)'],
  [/\b(likes?|loves?)\s+very much\b/i, 'very much vai no fim: I like it very much / I really like…'],
  // can (T8): verbo base sem to, sem -s e sem do/does
  [/\b(can|can't|cannot)\s+to\s+[a-z]+/i, 'depois de can, o verbo vem sem to'],
  [new RegExp(`\\b(can|can't|cannot)\\s+(${V3})\\b`, 'i'), 'depois de can, o verbo fica na forma básica (sem -s)'],
  [new RegExp(`\\b(can|can't)\\s+(i|you|he|she|it|we|they|[a-z]+)\\s+(${V3})\\b`, 'i'), 'na pergunta com can, o verbo fica na forma básica: Can she cook?'],
  [/\b(do|does|don't|doesn't)\s+(i|you|he|she|it|we|they|[a-z]+)\s+can\b|\b(don't|doesn't)\s+can\b/i, 'can não usa do/does: Can you…? / I can\'t'],
  [/\bi know (swim|drive|cook|ride|speak|play|dance|sing|ski|paint)\b/i, '"saber fazer" é can: I can swim'],
  // present continuous (T9)
  [/(^|[.!?]\s+)(is|isn't)\s+(raining|snowing|sunny|cloudy|windy|cold|hot)\b|\bhere is (raining|snowing|cold|hot|sunny|windy)\b/i, 'clima pede o sujeito it: It\'s raining'],
  [new RegExp(`\\b(am|is|are|i'm|you're|he's|she's|it's|we're|they're|isn't|aren't)\\s+(not\\s+)?(${STATIVE_ING})\\b`, 'i'), 'verbo de estado não vai para -ing: I like it'],
  [new RegExp(`\\b(i'm|you're|he's|she's|we're|they're|i am|you are|he is|she is|we are|they are)\\s+(not\\s+)?(${BASE})\\b`, 'i'), 'be + verbo pede -ing: I\'m working'],
  [new RegExp(`\\b(am|is|are)\\s+(i|you|he|she|we|they)\\s+(${BASE})\\b`, 'i'), 'na pergunta, be + sujeito + verbo -ing: Are you working?'],
  [/\b(mak|tak|writ|danc|com|hav|driv|rid|us|clos|smil|liv|leav|mov|shar|giv)eing\b|\b(runing|swiming|siting|stoping|geting|puting|shoping|begining)\b/i, 'grafia do -ing (making, running, sitting)'],
  [/(?<!\band\s)\bi\s+(is|are)\b|\b(he|she|it)\s+(am|are)\b|\b(you|we|they)\s+(am|is)\b/i, 'concordância do be (I am, she is, they are)'],
  [/\bplay(s)?\s+the\s+(soccer|basketball|baseball|tennis|video games)\b/i, 'esporte não leva the: play soccer'],
  [new RegExp(`\\bthere are\\s+(some\\s+|any\\s+)?(${UNC})\\b|\\bthere aren't\\s+(any\\s+)?(${UNC})\\b`, 'i'), 'incontável é singular: there is/isn\'t'],
];
function agreementCheck(where: string, text: string) {
  for (const [re, what] of AGREEMENT) if (re.test(text)) err(where, `erro de concordância (${what}) → "${text}"`);
  // falta o be: "I working", "She wearing" (fora de pergunta com be antes do sujeito)
  for (const m of text.toLowerCase().replace(/[’]/g, "'").matchAll(/(?<!\b(?:am|is|are|isn't|aren't)\s+)\b(i|you|he|she|we|they)\s+([a-z]+ing)\b/g))
    if (!ING_AFTER_BE.has(m[2])) err(where, `falta o be antes do -ing (${m[1]} ${m[2]}) → "${text}"`);
}

/** Liberado? Tópico posterior, ou o mesmo Tópico a partir da lição indicada. */
const reached = (topicNum: number, lessonNum: number, from: number, lesson = 0) => topicNum > from || (topicNum === from && lessonNum >= lesson);
/** Adjetivos e substantivos em -ing que podem vir depois de be (It's boring). O resto (is + -ing) é present continuous (T9). */
const ING_AFTER_BE = new Set([...ING_OK, 'boring', 'interesting', 'amazing', 'exciting']);
function scopeCheck(where: string, text: string, topicNum: number, lessonNum = 99) {
  let t = text.replace(/[’]/g, "'");
  for (const [re, what] of NEVER_A1) if (re.test(t.toLowerCase())) err(where, `fora do A1: ${what} → "${text}"`);
  for (const w of t.toLowerCase().match(/\b[a-z]+ed\b/g) ?? []) if (!ED_OK.has(w)) warn(where, `possível past simple/particípio "${w}" → "${text}"`);
  for (const w of t.toLowerCase().match(/\b[a-z]+ing\b/g) ?? []) if (!ING_OK.has(w) && topicNum < 7) err(where, `forma -ing "${w}" antes do T7/T9 → "${text}"`);
  if (topicNum < 9) for (const m of t.toLowerCase().matchAll(/\b(am|is|are|isn't|aren't|i'm|you're|he's|she's|it's|we're|they're|that's|what's|who's)\s+(?:not\s+)?([a-z]+ing)\b/g))
    if (!ING_AFTER_BE.has(m[2])) err(where, `present continuous (be + ${m[2]}) antes do T9 → "${text}"`);
  for (const g of GATES) {
    let s = t;
    for (const a of g.allow ?? []) if (reached(topicNum, lessonNum, a.from, a.lesson)) s = s.replace(a.re, ' ');
    if (!reached(topicNum, lessonNum, g.from, g.lesson) && g.re.test(s)) err(where, `${g.what} antes da hora (Tópico ${topicNum}, lição ${lessonNum}) → "${text}"`);
  }
}
function walkStrings(v: unknown, cb: (s: string, path: string) => void, path = '') {
  if (typeof v === 'string') cb(v, path);
  else if (Array.isArray(v)) v.forEach((x, i) => walkStrings(x, cb, `${path}[${i}]`));
  else if (v && typeof v === 'object') for (const [k, x] of Object.entries(v)) walkStrings(x, cb, path ? `${path}.${k}` : k);
}

/* ─────────── Série (Nível) e lições ─────────── */
const seriesRaw = read('_producao/series-basico.json');
const sr = SeriesIndex.safeParse(seriesRaw);
if (!sr.success) sr.error.issues.forEach((i) => err('series-basico', `${i.path.join('.')}: ${i.message}`));
walkStrings(seriesRaw, (s, p) => STUDENT_TERMS.forEach(([re, m]) => re.test(s) && err(`series-basico.${p}`, m)));

const registry: any[] = read('_producao/registro-a1.json');
const globalTerms = new Map<string, string>();
const globalVocabIds = new Map<string, string>();
const globalCards = new Map<string, string>(); // texto normalizado → frase que virou cartão
const pvLessons = new Set<string>();
let pvCount = 0;
const pvChecks: { where: string; text: string }[] = [];
const stats: any = { examQuestions: 0, lessons: 0, vocab: 0, sentences: 0, lines: 0, situations: 0, exercises: 0, quiz: 0, cards: { frases: 0, vocabulario: 0 } };

let studyNum = 0;
for (const topic of seriesRaw.topics as any[]) {
  const kind = topic.kind ?? 'study';
  if (kind === 'study') studyNum++;
  const topicNum = kind === 'study' ? studyNum : 0;
  let bankQuiz = 0, bankVocab = 0;
  topic.lessons.forEach((entry: any, li: number) => {
    const W = entry.id;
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

    // terminologia, tabelas Markdown e marcadores de erro
    walkStrings(raw, (s, p) => {
      STUDENT_TERMS.forEach(([re, m]) => re.test(s) && err(`${W}.${p}`, m));
      if (/(^|\n)\s*\|.*\|/.test(s)) err(`${W}.${p}`, 'tabela Markdown (o app não renderiza): use o bloco "table"');
    });

    l.grammar.forEach((g) => g.blocks.forEach((b) => {
      if (b.type === 'table') [b.headers, ...b.rows].flat().forEach((c) => /[*_`]/.test(c) && err(`${W}.${g.id}`, `célula de tabela com Markdown (o bloco table mostra texto puro): "${c}"`));
    }));

    if (kind === 'orientation') {
      checkOrientationLesson(l).forEach((m) => err(W, m));
      return;
    }

    checkLessonLoad(l, pedagogy).forEach((m) => warn(W, m));
    const quiz = l.exercises.filter((e) => !e.use || e.use.includes('quiz')).length;
    if (l.exercises.length < 10 || l.exercises.length > 14) warn(W, `10 a 14 exercícios por lição (tem ${l.exercises.length})`);
    if (quiz < 8) warn(W, `≥ 8 exercícios no banco do Desafio (tem ${quiz})`);
    if (!l.situations.length) warn(W, 'toda lição de estudo tem pelo menos 1 diálogo');
    bankQuiz += quiz; bankVocab += l.vocabulary.length;

    // frases e falas: corretas, completas, sem marcador de erro
    const all = [...l.sentences.map((s) => ({ ...s, where: `${W}.sentences.${s.id}` })),
      ...l.situations.flatMap((sit) => sit.lines.map((x) => ({ ...x, where: `${W}.${sit.id}.${x.id}` })))];
    const byId = new Map(all.map((s) => [s.id, s]));
    for (const s of all) {
      if (!/[.?!…]["”']?$/.test(s.target.trim())) err(s.where, `frase precisa terminar em . ? ! (ou … numa fala interrompida) → "${s.target}"`);
      if (/[✗✓]/.test(s.target + s.translation)) err(s.where, 'frase com marcador ✗/✓: erros só em callout ou alternativa de exercício');
      if (/[*_`]/.test(s.target + s.translation)) err(s.where, 'Markdown em frase ou tradução (o cartão e o áudio mostram texto puro)');
      scopeCheck(s.where, s.target, topicNum, li + 1);
      agreementCheck(s.where, s.target);
    }
    for (const sit of l.situations) {
      const ids = new Set(sit.speakers.map((p) => p.id));
      for (const p of sit.speakers) if (!['bia', 'rafa', 'emma', 'tom', 'linda', 'sam'].includes(p.id)) err(`${W}.${sit.id}`, `personagem fora do elenco fixo: ${p.id}`);
      if (!ids.size) err(`${W}.${sit.id}`, 'diálogo sem personagens');
    }

    // vocabulário: IPA, exemplo, classe, unicidade no Nível, phrasal verbs
    for (const v of l.vocabulary) {
      const VW = `${W}.vocabulary.${v.id}`;
      if (!v.transliteration || !/^\/[^/]+\/$/.test(v.transliteration)) err(VW, 'IPA americano obrigatório entre barras em transliteration');
      if (v.transliteration && /[A-Z]|[ãõçéêáíóú]/.test(v.transliteration)) err(VW, `IPA com letra que não é do IPA: ${v.transliteration}`);
      if (!v.pos) err(VW, 'classe gramatical (pos) obrigatória');
      if (!v.exampleSentenceIds?.length) err(VW, 'vocábulo precisa de frase de exemplo');
      v.exampleSentenceIds?.forEach((id) => {
        const s = byId.get(id); if (!s) return;
        const t = norm(v.term).replace(/…/g, '').trim();
        const [w0, ...rest] = t.split(' ');
        const inflected = [w0, w0 + 's', w0 + 'es', w0.replace(/y$/, 'ies'), w0 === 'have' ? 'has' : w0, w0 + 'ing', w0.replace(/e$/, '') + 'ing', w0 + w0.slice(-1) + 'ing'].map((f) => [f, ...rest].join(' '));
        if (!inflected.some((f) => norm(s.target).includes(f))) warn(VW, `a frase de exemplo ${id} não contém "${v.term}"`);
      });
      if (v.tags?.includes('phrasal-verb') && v.pos !== 'phrasal verb') err(VW, 'tag "phrasal-verb" exige pos "phrasal verb"');
      if (v.pos === 'phrasal verb') {
        pvLessons.add(l.id); pvCount++;
        if (!v.tags?.includes('phrasal-verb')) err(VW, 'phrasal verb precisa da tag "phrasal-verb"');
        if (!v.note) err(VW, 'phrasal verb precisa de nota de uso');
        v.exampleSentenceIds?.forEach((id) => { const s = byId.get(id); if (s) pvChecks.push({ where: VW, text: s.target }); });
      }
      scopeCheck(VW, v.term, topicNum, li + 1);
      const key = norm(v.term);
      if (globalTerms.has(key)) err(VW, `vocábulo repetido no Nível (já em ${globalTerms.get(key)})`);
      globalTerms.set(key, W);
      if (globalVocabIds.has(v.id)) err(VW, `id de vocábulo repetido (já em ${globalVocabIds.get(v.id)})`);
      globalVocabIds.set(v.id, W);
      const reg = registry.find((x) => x.id === v.id);
      if (!reg || reg.lesson !== l.id || reg.term !== v.term) err(VW, 'registro global desatualizado (rode o build)');
    }

    // exercícios: textos em inglês no escopo, escuta idêntica ao áudio, alternativas únicas
    for (const e of l.exercises) {
      const EW = `${W}.exercises.${e.id}`;
      if (e.type === 'multiple_choice') {
        if (new Set(e.options).size !== e.options.length) err(EW, 'alternativas repetidas');
        if (e.passage) scopeCheck(EW, e.passage, topicNum, li + 1);
      }
      if (e.type === 'fill_blank') {
        // cada resposta aceita é conferida dentro da frase completa (as outras lacunas com a 1ª resposta)
        const fill = (pick: (b: any) => string) => e.blanks.reduce((t, b) => t.replace(`[[${b.id}]]`, pick(b)), e.text);
        e.blanks.forEach((b) => b.accept.forEach((a) => {
          const full = fill((x) => (x.id === b.id ? a : x.accept[0]));
          scopeCheck(EW, full, topicNum, li + 1);
          agreementCheck(EW, full);
        }));
      }
      if (e.type === 'ordering') {
        const s = e.sentenceId ? byId.get(e.sentenceId) : undefined;
        if (s && words(s.target).length < 2) err(EW, 'frase curta demais para ordenação');
        if (e.tokens) scopeCheck(EW, e.tokens.join(' '), topicNum, li + 1);
      }
      if (e.type === 'listening') {
        const s = byId.get(e.sentenceId)!;
        if (e.mode === 'choose_text' && e.options && e.correct && e.options[e.correct[0]] !== s.target) err(EW, `a alternativa certa precisa ser idêntica ao áudio: "${s.target}"`);
        if (e.mode === 'dictation' && e.accept && !e.accept.some((a) => norm(a) === norm(s.target)) && !e.accept.some((a) => norm(s.target).includes(norm(a)))) err(EW, 'o ditado precisa aceitar a frase ouvida');
        if (e.options && new Set(e.options).size !== e.options.length) err(EW, 'alternativas repetidas');
      }
    }

    // Anki: lista explícita = frases do banco + falas com 3+ palavras; diálogos e vocabulário configurados
    const auto = l.flashcards?.auto;
    if (!auto || auto.situations !== false || auto.vocabulary !== true || !Array.isArray(auto.sentences)) {
      err(W, 'Anki do inglês: flashcards.auto = { sentences: [lista explícita], situations: false, vocabulary: true }');
    } else {
      const listed = new Set(auto.sentences);
      for (const id of listed) { const s = byId.get(id); if (s && words(s.target).length < 3) err(`${W}.flashcards`, `cartão com menos de 3 palavras: "${s.target}"`); }
      for (const id of listed) {
        const s = byId.get(id); if (!s) continue;
        const k = norm(s.target);
        if (globalCards.has(k)) err(`${W}.flashcards`, `cartão repetido no Nível: "${s.target}" (já é cartão em ${globalCards.get(k)})`);
        globalCards.set(k, `${W}:${id}`);
      }
      for (const s of all) if (words(s.target).length >= 3 && !listed.has(s.id) && !globalCards.has(norm(s.target))) err(`${W}.flashcards`, `frase com 3+ palavras fora da lista do Anki: ${s.id}`);
      if (l.flashcards?.custom?.length) err(`${W}.flashcards`, 'sem cartões custom no A1');
      stats.cards.frases += listed.size;
    }
    stats.cards.vocabulario += l.vocabulary.length;
    stats.vocab += l.vocabulary.length; stats.sentences += l.sentences.length;
    stats.situations += l.situations.length; stats.lines += l.situations.reduce((n, s) => n + s.lines.length, 0);
    stats.exercises += l.exercises.length; stats.quiz += quiz;
  });
  if (kind === 'study' && topic.lessons.length) {
    const bank = bankQuiz + bankVocab; // questões quiz + ao menos 1 questão gerada por vocábulo
    const need = 3 * topic.challenge.questionCount;
    if (bank < need) warn(topic.id, `banco do Desafio com ${bank} questões (mínimo ${need})`);
    console.log(`  ${topic.id}: banco do Desafio ≥ ${bank} questões (${bankQuiz} quiz + ${bankVocab} vocábulos × ${vocabKinds} tipos de questão gerada)`);
  }
}
for (const c of pvChecks) if (!globalCards.has(norm(c.text))) err(c.where, `a frase de contexto do phrasal verb precisa virar cartão em Ingles::Frases: "${c.text}"`);
const tracks = existsSync(join(ROOT, '_producao/tracks-en.json')) ? read('_producao/tracks-en.json') : [];
const allLessonIds = new Set((seriesRaw.topics as any[]).flatMap((t) => t.lessons.map((x: any) => x.id)));
for (const t of tracks) {
  const r = Track.safeParse(t);
  if (!r.success) r.error.issues.forEach((i) => err(`tracks.${t.id}`, `${i.path.join('.')}: ${i.message}`));
  for (const id of t.lessonIds) if (!allLessonIds.has(id)) err(`tracks.${t.id}`, `lição inexistente no manifesto: ${id}`);
}
const pvTrack = tracks.find((t: any) => t.id === 'phrasal-verbs');
if (pvLessons.size && !pvTrack) err('tracks', 'falta a trilha "phrasal-verbs" no manifesto');
if (pvTrack) {
  for (const id of pvLessons) if (!pvTrack.lessonIds.includes(id)) err('tracks.phrasal-verbs', `lição com phrasal verb fora da trilha: ${id}`);
  for (const id of pvTrack.lessonIds) if (!pvLessons.has(id)) err('tracks.phrasal-verbs', `lição sem phrasal verb na trilha: ${id}`);
}
/** Trilha de phrasal verbs, trecho A1 (GRADE-A1.md): quando o T9 existe, o Nível tem exatamente os 18 + 2 de reserva. */
const PV_A1 = ['come in', 'sit down', 'stand up', 'look at', 'listen to', 'write down', 'turn on', 'turn off', 'get on', 'get off', 'wake up', 'get up',
  'go out', 'come back', 'go back', 'put on', 'take off', 'look for', 'try on', 'hurry up'];
if ((seriesRaw.topics as any[]).some((t) => t.id === 'basico-t9' && t.lessons.length)) {
  const got = new Set(registry.filter((x) => x.phrasalVerb).map((x) => x.term));
  for (const pv of PV_A1) if (!got.has(pv)) err('tracks.phrasal-verbs', `trecho A1 da trilha incompleto: falta "${pv}"`);
  for (const pv of got) if (!PV_A1.includes(pv)) err('tracks.phrasal-verbs', `phrasal verb fora da lista do A1: "${pv}"`);
}
if (registry.length !== globalVocabIds.size) err('registro-a1', `registro com ${registry.length} itens, lições com ${globalVocabIds.size}`);

/* ─────────── Exame de Progressão (GRADE-A1.md: 55 questões, 60 min, 60/100, mínimos 12/16/12) ─────────── */
const examEntry = seriesRaw.exam;
if (examEntry) {
  const XW = 'exame';
  if (!existsSync(join(ROOT, examEntry.file))) err(XW, `arquivo inexistente: ${examEntry.file} (o manifesto só lista o que existe)`);
  else {
    const raw = read(examEntry.file);
    const r = Exam.safeParse(raw);
    if (!r.success) r.error.issues.forEach((i) => err(XW, `${i.path.join('.')}: ${i.message}`));
    {
      const ex: any = r.success ? r.data : raw; // as regras do Nível rodam mesmo com erro de schema
      if (ex.id !== examEntry.id || ex.timeLimitSec !== examEntry.timeLimitSec || ex.passPercent !== examEntry.passPercent) err(XW, 'entrada series[basico].exam difere do arquivo (id, timeLimitSec ou passPercent)');
      if (ex.kind !== 'progression' || ex.seriesId !== seriesRaw.id) err(XW, 'kind "progression" e seriesId do Nível');
      const expected: Record<string, [number, number, number, number]> = { vocabulary: [20, 900, 30, 12], 'grammar-reading': [20, 1500, 40, 16], listening: [15, 1200, 30, 12] };
      let draws = 0, time = 0, max = 0;
      const owner = new Map<string, string>();
      for (const sec of ex.sections) {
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
      const sents = new Map<string, any>((ex.sentences ?? []).map((x: any) => [x.id, x]));
      for (const x of ex.sentences ?? []) {
        if (/[✗✓*_`]/.test(x.target + x.translation)) err(`${XW}.${x.id}`, 'frase com marcador ou Markdown');
        for (const line of x.target.split('\n')) {
          const txt = line.replace(/^[A-Z][a-z]+: /, '');
          if (!/[.?!…]["”']?$/.test(txt.trim())) err(`${XW}.${x.id}`, `frase precisa terminar em . ? ! → "${txt}"`);
          scopeCheck(`${XW}.${x.id}`, txt, 9); agreementCheck(`${XW}.${x.id}`, txt);
        }
      }
      walkStrings(raw, (str, p) => STUDENT_TERMS.forEach(([re, m]) => re.test(str) && err(`${XW}.${p}`, m)));
      for (const e of ex.exercises) {
        const EW = `${XW}.${e.id}`;
        if (!owner.has(e.id)) err(EW, 'questão fora de todas as seções');
        if (e.type === 'listening') {
          if (e.mode !== 'choose_text') err(EW, 'no Exame, a escuta é só choose_text (ditado e tradução ficam nos Desafios)');
          const snt = sents.get(e.sentenceId);
          if (snt && !e.question && e.options && e.correct && e.options[e.correct[0]] !== snt.target) err(EW, 'a alternativa certa precisa ser idêntica ao áudio');
          if (owner.get(e.id) !== 'listening') err(EW, 'escuta fora da seção Listening');
        }
        if (e.type === 'multiple_choice') {
          if (new Set(e.options).size !== e.options.length) err(EW, 'alternativas repetidas');
          if (e.passage) scopeCheck(EW, e.passage, 9);
          if (e.id.startsWith('ex-')) { scopeCheck(EW, e.question, 9); agreementCheck(EW, e.question); }
        }
        if (e.skill === 'vocabulary' && owner.get(e.id) !== 'vocabulary') err(EW, 'questão de vocabulário fora da seção Vocabulary');
      }
      stats.examQuestions = ex.exercises.length;
    }
  }
} else if (stats.lessons >= 49) err('exame', 'falta o Exame de Progressão (series[basico].exam)');

/* ─────────── Simulados CEFR A1 (GRADE-A1.md: Reading 30q/35 min/0–60 mín. 24; Listening 25q/25 min/0–40 mín. 16) ─────────── */
const MOCK_PARTS: Record<string, number> = { rp1: 5, rp2: 5, rp3: 6, rp4: 5, rp5: 5, rp6: 4, lp1: 5, lp2: 5, lp3: 5, lp4: 5, lp5: 5 };
/** Padrão dos SVGs (ARQUITETURA §12 e checkSvgFigure): ≤ 5 KB (erro > 8 KB), viewBox, currentColor, sem bitmap/fonte/script/externo/foreignObject/fundo branco. */
function checkSvg(where: string, rel: string) {
  const path = join(ROOT, rel);
  if (!existsSync(path)) return err(where, `figura inexistente: ${rel}`);
  const svg = readFileSync(path, 'utf8');
  const kb = Buffer.byteLength(svg) / 1024;
  if (kb > 8) err(where, `${rel}: ${kb.toFixed(1)} KB (máximo 8 KB)`); else if (kb > 5) warn(where, `${rel}: ${kb.toFixed(1)} KB (meta ≤ 5 KB)`);
  if (!/<svg[^>]*\sviewBox=/.test(svg)) err(where, `${rel}: SVG sem viewBox`);
  if (!/currentColor/.test(svg)) err(where, `${rel}: use currentColor (tema claro/escuro)`);
  if (/<image|data:image|@font-face|<script|<foreignObject|href="(https?:)?\/\//i.test(svg)) err(where, `${rel}: bitmap, fonte, script, foreignObject ou recurso externo`);
  if (/(fill|stroke)="(#fff(fff)?|white)"|fill:\s*(#fff(fff)?|white)/i.test(svg)) err(where, `${rel}: fundo/cor branca fixa`);
  for (const m of svg.matchAll(/(?:fill|stroke)="([^"]+)"/g)) if (!['none', 'currentColor'].includes(m[1])) warn(where, `${rel}: cor fixa "${m[1]}" (use currentColor ou var(--fig-accent))`);
}
/** Textos já usados nas lições e no Exame (para garantir conteúdo inédito nos Simulados). */
const usedTexts = new Set<string>();
const addUsed = (t?: string) => { if (t && words(t).length >= 4) usedTexts.add(norm(t)); };
for (const t of seriesRaw.topics as any[]) for (const e of t.lessons) {
  if (!existsSync(join(ROOT, e.file))) continue;
  const l = read(e.file);
  l.sentences.forEach((s: any) => addUsed(s.target));
  l.situations.forEach((sit: any) => sit.lines.forEach((x: any) => addUsed(x.target)));
  l.exercises.forEach((x: any) => { addUsed(x.question); addUsed(x.passage); });
}
if (examEntry && existsSync(join(ROOT, examEntry.file))) {
  const ex = read(examEntry.file);
  (ex.sentences ?? []).forEach((s: any) => s.target.split('\n').forEach((line: string) => addUsed(line.replace(/^[A-Z][a-z]+: /, ''))));
  ex.exercises.filter((x: any) => x.id.startsWith('ex-')).forEach((x: any) => { addUsed(x.question); addUsed(x.passage); });
}
const mockEntriesPath = '_producao/mock-exams-en.json';
const mockEntries: any[] = existsSync(join(ROOT, mockEntriesPath)) ? read(mockEntriesPath) : [];
if (stats.lessons >= 49 && mockEntries.length !== 2) err('simulados', 'o A1 tem 2 Simulados (cefr-a1-1 e cefr-a1-2) em _producao/mock-exams-en.json');
const allFigs = new Set<string>();
stats.mockFigures = 0;
for (const entry of mockEntries) {
  const MW = `simulado ${entry.id}`;
  if (!/^cefr-a1-[12]$/.test(entry.id)) err(MW, 'ids aprovados: cefr-a1-1 e cefr-a1-2 (substituem o Simulado demo)');
  if (!existsSync(join(ROOT, entry.file))) { err(MW, `arquivo inexistente: ${entry.file}`); continue; }
  const raw = read(entry.file);
  const r = Exam.safeParse(raw);
  if (!r.success) r.error.issues.forEach((i) => err(MW, `${i.path.join('.')}: ${i.message}`));
  const ex: any = r.success ? r.data : raw;
  if (ex.id !== entry.id || ex.timeLimitSec !== entry.timeLimitSec || entry.proficiencyLevel !== 'A1' || ex.proficiencyLevel !== 'A1') err(MW, 'entrada do manifesto difere do arquivo (id, tempo ou nível A1)');
  if (ex.kind !== 'mock') err(MW, 'Simulado é kind "mock"');
  if (ex.timeLimitSec !== 3600 || ex.passPercent !== 60 || ex.scoring?.scaleMax !== 100 || ex.scoring?.passScore !== 60) err(MW, 'total aprovado: 60 min, 60/100');
  if (ex.scoreGroups) err(MW, 'cada parte tem cronômetro e mínimo próprios: sem scoreGroups');
  if (/(^|\n)\s*\|.*\|/.test(ex.instructions ?? '')) err(MW, 'tabela Markdown nas instruções');
  const expected: Record<string, [number, number, number, number]> = { reading: [30, 2100, 60, 24], listening: [25, 1500, 40, 16] };
  const owner = new Map<string, string>();
  for (const sec of ex.sections) {
    const e = expected[sec.id];
    if (!e) { err(`${MW}.${sec.id}`, 'seção fora do formato aprovado'); continue; }
    if (sec.exerciseIds?.length !== e[0] || sec.timeLimitSec !== e[1] || sec.maxScore !== e[2] || sec.minScore !== e[3]) err(`${MW}.${sec.id}`, `formato aprovado: ${e[0]} questões, ${e[1] / 60} min, 0–${e[2]} (mín. ${e[3]})`);
    if (sec.draw || sec.fromLessons) err(`${MW}.${sec.id}`, 'Simulado é prova fixa: sem draw nem fromLessons');
    for (const id of sec.exerciseIds ?? []) owner.set(id, sec.id);
  }
  const counts: Record<string, number> = {};
  const sents = new Map<string, any>((ex.sentences ?? []).map((x: any) => [x.id, x]));
  let figs = 0;
  for (const q of ex.exercises) {
    const QW = `${MW}.${q.id}`;
    const part = q.id.split('-')[0];
    counts[part] = (counts[part] ?? 0) + 1;
    if (!(part in MOCK_PARTS)) err(QW, 'id fora das partes aprovadas (rp1–rp6, lp1–lp5)');
    if (owner.get(q.id) !== (part.startsWith('r') ? 'reading' : 'listening')) err(QW, 'questão na seção errada (ou fora das seções)');
    const qf = [q.figure, ...(q.optionFigures ?? [])].filter(Boolean);
    if (qf.length && !['lp1', 'lp4'].includes(part)) err(QW, 'figura só na Listening Parte 1 e Parte 4');
    if (part === 'lp1' && q.optionFigures?.length !== 3) err(QW, 'Parte 1: 3 alternativas em figura');
    if (part === 'lp4' && !q.figure) err(QW, 'Parte 4: figura numerada obrigatória');
    for (const f of qf) {
      if (!f.alt || f.alt.length < 8) err(QW, `figura sem descrição (alt): ${f.src}`);
      if (!allFigs.has(f.src)) { allFigs.add(f.src); figs++; checkSvg(QW, f.src); }
    }
    if (q.type === 'listening') {
      if (q.maxPlays !== 2) err(QW, 'escuta com maxPlays: 2');
      if (!q.question) err(QW, 'escuta do Simulado precisa de pergunta');
      if (q.mode === 'choose_translation') err(QW, 'sem tradução no Simulado');
      if (q.mode === 'dictation' && part !== 'lp2') err(QW, 'resposta digitada só na Listening Parte 2');
    }
    if (q.type === 'fill_blank' && part !== 'rp6') err(QW, 'resposta digitada só na Reading Parte 6 (formulário)');
    // escopo A1 e ineditismo do texto em inglês
    const texts: string[] = [];
    if (q.type === 'multiple_choice') { texts.push(q.question); if (q.passage) texts.push(q.passage); q.options.forEach((o: string) => scopeCheck(QW, o, 9)); }
    if (q.type === 'listening') texts.push(q.question);
    if (q.type === 'fill_blank') texts.push(q.text.replace('[[1]]', q.blanks[0].accept[0]));
    for (const t of texts) {
      if (!/^Gap \(\d\)$/.test(t)) { scopeCheck(QW, t, 9); agreementCheck(QW, t); }
      if (usedTexts.has(norm(t))) err(QW, `texto já usado nas lições ou no Exame: "${t.slice(0, 60)}"`);
    }
    if (q.type === 'listening' && q.mode === 'choose_text' && q.options && sents.get(q.sentenceId) && new Set(q.options).size !== q.options.length) err(QW, 'alternativas repetidas');
  }
  for (const [p, n] of Object.entries(MOCK_PARTS)) if ((counts[p] ?? 0) !== n) err(MW, `${p}: ${n} questões (tem ${counts[p] ?? 0})`);
  for (const x of ex.sentences ?? []) {
    if (/[✗✓*_`]/.test(x.target + x.translation)) err(`${MW}.${x.id}`, 'frase com marcador ou Markdown');
    for (const line of x.target.split('\n')) {
      const m = line.match(/^([A-Z][a-z]+): (.*)$/);
      if (!m) { err(`${MW}.${x.id}`, `fala sem "Nome: " → "${line}"`); continue; }
      if (!['Bia', 'Rafa', 'Emma', 'Tom', 'Linda', 'Sam'].includes(m[1])) err(`${MW}.${x.id}`, `personagem fora do elenco fixo: ${m[1]}`);
      const txt = m[2];
      if (!/[.?!…]["”']?$/.test(txt.trim())) err(`${MW}.${x.id}`, `frase precisa terminar em . ? ! → "${txt}"`);
      scopeCheck(`${MW}.${x.id}`, txt, 9); agreementCheck(`${MW}.${x.id}`, txt);
      if (usedTexts.has(norm(txt))) err(`${MW}.${x.id}`, `fala já usada nas lições ou no Exame: "${txt}"`);
    }
  }
  walkStrings(raw, (str, p) => STUDENT_TERMS.forEach(([re, m]) => re.test(str) && err(`${MW}.${p}`, m)));
  if (figs < 15 || figs > 20) err(MW, `≈ 18 figuras por Simulado (tem ${figs})`);
  stats.mockFigures += figs;
  console.log(`  ${entry.id}: ${ex.exercises.length} questões (Reading ${ex.sections[0]?.exerciseIds?.length}, Listening ${ex.sections[1]?.exerciseIds?.length}), ${figs} figuras SVG`);
}
const figDir = join(ROOT, 'exams/mock/figures');
if (existsSync(figDir)) for (const f of readdirSync(figDir)) if (f.startsWith('cefr-a1-') && !allFigs.has(`exams/mock/figures/${f}`)) err('simulados', `figura sem uso: ${f}`);

/* ─────────── relatório ─────────── */
console.log(`  ${stats.lessons} lições · ${stats.vocab} vocábulos · ${stats.sentences} frases · ${stats.situations} diálogos (${stats.lines} falas) · ${stats.exercises} exercícios (${stats.quiz} quiz)`);
console.log(`  Phrasal verbs: ${pvCount} em ${pvLessons.size} lição(ões)`);
if (stats.examQuestions) console.log(`  Exame de Progressão: ${stats.examQuestions} questões no banco`);
if (stats.mockFigures) console.log(`  Simulados: ${mockEntries.length} provas, ${stats.mockFigures} figuras SVG`);
console.log(`  Anki: ${stats.cards.frases} cartões em Ingles::Frases · ${stats.cards.vocabulario} em Ingles::Vocabulario`);
errors.forEach((e) => console.log(e));
warnings.forEach((w) => console.log(w));
console.log(`\n${errors.length} erro(s), ${warnings.length} aviso(s)${strict ? ' [--strict]' : ''}`);
process.exit(errors.length || (strict && warnings.length) ? 1 : 0);
