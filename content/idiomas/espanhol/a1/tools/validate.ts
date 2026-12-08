/**
 * Validador do conteúdo do Espanhol (Método Alpha) — Nível Básico (A1).
 *
 *   npx tsx tools/validate.ts [--strict] [--root <pasta>]
 *
 * Confere: schema v3 (espelho em tools/schema.ts) · manifesto, entrada series[basico] e trilha · Tópicos de
 * orientação · carga cognitiva · registro global do vocabulário (sem repetição no Nível) · léxico por lição
 * (todo token em espanhol precisa ter sido ensinado até a lição) · regras de portunhol e de ortografia
 * (¿? ¡!, acentos, ser, contrações, artigos, gênero) · formato das frases e falas · Anki (lista explícita, 3+
 * palavras, sem repetição no Nível) · trilha falsos-amigos · IPA · elenco fixo · exercícios (escuta idêntica
 * ao áudio, enunciado sem a resposta, cada resposta aceita conferida na frase completa) · terminologia
 * ("Série", "curso", "aula") · Markdown proibido (tabelas em md, Markdown em frases e células) · ✗ só em avisos ·
 * guia final (T10) com os marcos reais · Exame de Progressão (banco materializado) · Simulados no formato do DELE A1
 * (estrutura oficial, extensão dos textos, figuras SVG, ineditismo em relação às lições, ao Exame e entre si).
 *
 * Saída: lista de erros e avisos. Código 1 se houver erro (ou aviso, com --strict).
 */
import fs from 'node:fs';
import path from 'node:path';
import {
  Lesson, PackManifest, Exam, checkOrientationLesson, checkLessonLoad, exerciseHasFigure,
  type LessonT, type ManifestT, type ExerciseT, type ExamT,
} from './schema';

/* ═══════════════ argumentos e saída ═══════════════ */
const args = process.argv.slice(2);
const STRICT = args.includes('--strict');
const ROOT = path.resolve(args.includes('--root') ? args[args.indexOf('--root') + 1] : process.cwd());
const CONTENT = path.join(ROOT, 'content/es');
const PROD = path.join(ROOT, '_producao');

type Issue = { level: 'error' | 'warning'; where: string; msg: string };
const issues: Issue[] = [];
const err = (where: string, msg: string) => issues.push({ level: 'error', where, msg });
const warn = (where: string, msg: string) => issues.push({ level: 'warning', where, msg });

function readJson<T = any>(file: string): T | undefined {
  try {
    return JSON.parse(fs.readFileSync(file, 'utf8')) as T;
  } catch (e) {
    err(path.relative(ROOT, file), `não foi possível ler o JSON: ${(e as Error).message}`);
    return undefined;
  }
}
const deepEqual = (a: unknown, b: unknown) => JSON.stringify(a) === JSON.stringify(b);

/* ═══════════════ elenco e constantes ═══════════════ */
const CAST: Record<string, { name: string; voice: 'female' | 'male' }> = {
  julia: { name: 'Júlia', voice: 'female' },
  thiago: { name: 'Thiago', voice: 'male' },
  lucia: { name: 'Lucía', voice: 'female' },
  javier: { name: 'Javier', voice: 'male' },
  carmen: { name: 'Carmen', voice: 'female' },
  mateo: { name: 'Mateo', voice: 'male' },
};
const TRACK_ID = 'falsos-amigos';
const TRACK_TAGS = ['falso-amigo', 'expresion'];
const BASES = ['A1', 'país/nacionalidade', 'exceção funcional', 'cognato transparente'];
/** Substantivos femininos que levam "el" no singular (a tônico). */
const EL_FEM = new Set(['agua', 'aula', 'hambre', 'águila', 'hacha', 'alma', 'área', 'arma', 'ave', 'ala']);

/* ═══════════════ texto ═══════════════ */
const nfc = (s: string) => s.normalize('NFC');
const stripAccents = (s: string) => s.normalize('NFD').replace(/[̀-ͯ]/g, '').normalize('NFC');
const EMAIL_RE = /[\p{L}\d._-]+@[\p{L}\d.-]+\.[a-z]{2,}/gu;
const SPELLED_RE = /(?<![\p{L}])(?:\p{Lu}-)+\p{Lu}(?![\p{L}])/gu;
const SYLLABLES_RE = /(?<![\p{L}])(?:\p{L}+-){2,}\p{L}+(?![\p{L}])/u; // te-LÉ-fo-no (metalinguagem)

/** Tokens em minúsculas (sem e-mails, sequências soletradas e números). */
function tokens(text: string): string[] {
  let t = nfc(text).replace(EMAIL_RE, ' ').replace(SPELLED_RE, ' ').replace(/\d+(?:[:.,]\d+)*/g, ' ')
    .replace(/(?<![\p{L}])punto com(?![\p{L}])/giu, 'punto'); // e-mail ditado: "… punto com"
  return t.toLowerCase().split(/[^a-záéíóúüñ]+/u).filter(Boolean);
}
const normText = (t: string) => nfc(t).toLowerCase().replace(/[¿?¡!.,;:"“”«»()…—–-]/g, ' ').replace(/\s+/g, ' ').trim();
function wordCount(t: string): number {
  const x = t.replace(/\d[\d ]*\d|\d/g, ' 0 ');
  return normText(x).split(' ').filter(Boolean).length;
}
const SPELLED_SENTENCE = /^¿?(?:\p{Lu}-)+\p{Lu}[.?]?$/u;
const cardEligible = (t: string) => wordCount(t) >= 3 && !SPELLED_SENTENCE.test(t.trim()) && /[.?!]$/.test(t.trim());
const hasWords = (hay: string, needle: string) => {
  const h = ` ${normText(hay)} `;
  const n = normText(needle);
  return n.length > 0 && h.includes(` ${n} `);
};
const wordIn = (hay: string, w: string) => new RegExp(`(?<![\\p{L}])${w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?![\\p{L}])`, 'iu').test(hay);

/* ═══════════════ regras do espanhol ═══════════════ */
const PT_LEAK = [
  'não', 'você', 'vocês', 'muito', 'muita', 'muitos', 'muitas', 'também', 'obrigado', 'obrigada', 'com', 'em', 'uma',
  'um', 'ao', 'aos', 'sim', 'nós', 'ele', 'eles', 'elas', 'ela', 'isso', 'esse', 'essa', 'olá', 'oi', 'tchau', 'bom', 'boa',
  'dia', 'noite', 'até', 'logo', 'meu', 'minha', 'seu', 'sua', 'nome', 'sobrenome', 'apelido', 'brasileiro',
  'brasileira', 'espanhol', 'espanhola', 'português', 'desculpa', 'desculpe', 'quem', 'onde', 'qual', 'quando', 'bem',
  'sou', 'são', 'eu', 'só', 'na', 'do', 'das', 'é', 'à', 'tem', 'obrigadu', 'oito', 'sete', 'nove', 'dez', 'três',
  'anos', 'onze', 'doze', 'treze', 'catorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove', 'vinte',
  'trinta', 'quarenta', 'cinquenta', 'sessenta', 'oitenta', 'pais', 'pai', 'mãe', 'irmão', 'irmã', 'filho', 'filha',
  'avô', 'avó', 'neto', 'neta', 'caneta', 'lápis', 'cadeira', 'livro', 'caderno', 'óculos', 'chave', 'relógio',
  'escritório', 'garçom', 'namorado', 'namorada', 'noivo', 'noiva', 'senhor', 'senhora', 'dona', 'jornalista',
  'trabalho', 'trabalha', 'trabalhar', 'estudo', 'falo', 'fala', 'falar', 'acordo', 'almoço', 'jantar', 'janta', 'terça',
  'quarta', 'feira', 'hoje', 'amanhã', 'ontem', 'mês', 'janeiro', 'fevereiro', 'março', 'maio', 'junho', 'julho',
  'setembro', 'outubro', 'novembro', 'dezembro', 'viagem', 'viage', 'mensagem', 'mensage', 'bagagem', 'passagem',
  'bilhete', 'chegar', 'chego', 'chega', 'aeroporto', 'avião', 'sempre', 'jamais',
  // T5: irregulares do português
  'quero', 'querem', 'posso', 'pode', 'podem', 'durmo', 'dorme', 'volto', 'volta', 'peço', 'pede', 'faço', 'faz', 'fazer',
  'saio', 'sair', 'ponho', 'conheço', 'conhece', 'sei', 'vejo', 'vê', 'dou', 'vou', 'vai', 'venho', 'vem',
  'diz', 'cidade', 'praia', 'festa', 'vizinho', 'vizinha', 'barulho', 'perguntar', 'resposta',
  // T6: comida, bar, preços e mercado
  'quanto', 'quantos', 'custa', 'custam', 'custo', 'cem', 'duzentos', 'trezentos', 'quatrocentos', 'quinhentos',
  'seiscentos', 'setecentos', 'oitocentos', 'novecentos', 'reais', 'centavo', 'centavos', 'conta', 'garrafa', 'copo',
  'xícara', 'queijo', 'pão', 'leite', 'frango', 'peixe', 'ovo', 'ovos', 'suco', 'sorvete', 'batata', 'batatas',
  'laranja', 'laranjas', 'pacote', 'quilo', 'quilos', 'gorjeta', 'cardápio', 'chá', 'água', 'cerveja', 'vinho', 'prato',
  // T7: gostos, tempo livre e opiniões
  'gosto', 'gosta', 'gostam', 'gostas', 'gostar', 'adoro', 'comigo', 'jogar', 'jogo', 'joga', 'futebol', 'basquete', 'violão',
  'filme', 'filmes', 'legal', 'chato', 'chata', 'feio', 'feia', 'ruim', 'bom', 'boa', 'porquê', 'desculpa', 'ingresso',
  'ingressos', 'show', 'combinado',
  // T8: descrever, estados, corpo, roupas, cores e tempo
  'loiro', 'loira', 'ruivo', 'ruiva', 'magro', 'magra', 'cabelo', 'olhos', 'estou', 'fome', 'sede', 'pressa', 'contente',
  'chateado', 'chateada', 'perna', 'pernas', 'braço', 'dente', 'dentes', 'dor', 'dói', 'doem', 'febre', 'pé', 'pés', 'roupa',
  'roupas', 'calça', 'calças', 'sapato', 'sapatos', 'vermelho', 'vermelha', 'amarelo', 'amarela', 'preto', 'preta', 'branco',
  'branca', 'cinza', 'roxo', 'roxa', 'frio', 'chuva', 'chove', 'vento', 'inverno', 'outono', 'verão', 'casaco', 'tempo',
  // T9: planos, obrigações, pedidos, convites e mensagens
  'preciso', 'precisa', 'precisamos', 'precisar', 'preencher', 'assinar', 'assinatura', 'endereço', 'emprestar', 'empresta',
  'ajudar', 'ajuda', 'férias', 'passeio', 'convite', 'convidar', 'parabéns', 'aniversário', 'bolo', 'beijos', 'beijo',
  'abraço', 'abraços', 'prezado', 'prezada', 'estacionar',
];
const PT_MARKERS = new Set([...PT_LEAK, 'e', 'os', 'as', 'da', 'nas', 'pelo', 'pela', 'diz', 'qual', 'que', 'pessoa',
  'verbo', 'frase', 'palavra', 'quer', 'dizer', 'sempre', 'vai', 'ter', 'sobre', 'ou', 'mas', 'como', 'muda']);
const PT_LEAK_SET = new Set(PT_LEAK);
const PT_CHARS = /[ãõçâêôà]/i;

/** Pares de artigo + substantivo com gênero trocado (heterogenéricos e erros clássicos de brasileiro). */
const HETEROGENERIC: [RegExp, string][] = [
  [/(?<![\p{L}])(el|un)\s+leche(?![\p{L}])/iu, 'la leche'],
  [/(?<![\p{L}])(la|una)\s+viaje(?![\p{L}])/iu, 'el viaje'],
  [/(?<![\p{L}])(el|un)\s+sal(?![\p{L}])/iu, 'la sal'],
  [/(?<![\p{L}])(la|una)\s+color(?![\p{L}])/iu, 'el color'],
  [/(?<![\p{L}])(el|un)\s+nariz(?![\p{L}])/iu, 'la nariz'],
  [/(?<![\p{L}])(la|una)\s+dolor(?![\p{L}])/iu, 'el dolor'],
  [/(?<![\p{L}])(el|un)\s+sangre(?![\p{L}])/iu, 'la sangre'],
  [/(?<![\p{L}])(la|una)\s+(mensaje|equipaje|garaje|paisaje|lenguaje)(?![\p{L}])/iu, 'el (-aje é masculino)'],
  [/(?<![\p{L}])(la|una)\s+(árbol|puente|origen|equipo)(?![\p{L}])/iu, 'el árbol / el puente / el origen / el equipo'],
  [/(?<![\p{L}])(el|un)\s+(miel|señal|radio)(?![\p{L}])/iu, 'la miel / la señal / la radio'],
  [/(?<![\p{L}])(la|una)\s+agua(?![\p{L}])/iu, 'el agua: feminino, mas com el no singular (mucha agua, el agua fría)'],
  [/(?<![\p{L}])(el|un)\s+(costumbre|legumbre|sonrisa)(?![\p{L}])/iu, 'la costumbre / la legumbre / la sonrisa'],
];
const SER_ERRORS: RegExp[] = [
  /(?<![\p{L}])yo\s+(es|eres|son|somos|sois)(?![\p{L}])/iu,
  /(?<![\p{L}])tú\s+(soy|es|son|somos|sois)(?![\p{L}])/iu,
  /(?<![\p{L}])usted\s+(eres|soy|son|sois|somos)(?![\p{L}])/iu,
  /(?<![\p{L}])ustedes\s+(sois|somos|soy|eres|es)(?![\p{L}])/iu,
  /(?<![\p{L}])vosotr[oa]s\s+(son|somos|soy|eres|es)(?![\p{L}])/iu,
  /(?<![\p{L}])nosotr[oa]s\s+(son|sois|soy|eres|es)(?![\p{L}])/iu,
  /(?<![\p{L}])(él|ella)\s+(eres|soy|son|sois|somos)(?![\p{L}])/iu,
  /(?<![\p{L}])ell[oa]s\s+(sois|somos|soy|eres|es)(?![\p{L}])/iu,
];
const NATIONALITY_CAP = /(?<=[\p{Ll},]\s)(Brasileñ[oa]s?|Español(?:a|es|as)?|Portugu(?:és|esa|eses|esas)|Colombian[oa]s?|Mexican[oa]s?)(?![\p{L}])/u;
const COUNTRY_ARTICLE = /(?<![\p{L}])(del|el|la)\s+(Brasil|España|Colombia|México|Portugal)(?![\p{L}])/iu;

const PRONOUN_PERSON: Record<string, number[]> = {
  yo: [0], tú: [1], él: [2], ella: [2], usted: [2], nosotros: [3], nosotras: [3], vosotros: [4], vosotras: [4],
  ellos: [5], ellas: [5], ustedes: [5],
};
const REFLEX_PERSON: Record<string, number[]> = { me: [0], te: [1], se: [2, 5], nos: [3], os: [4] };
const ENDINGS = { ar: ['o', 'as', 'a', 'amos', 'áis', 'an'], er: ['o', 'es', 'e', 'emos', 'éis', 'en'], ir: ['o', 'es', 'e', 'imos', 'ís', 'en'] };
/** Presente regular (-ar, -er, -ir), com a troca g → j da 1ª pessoa (coger → cojo). */
function conjugate(inf: string): { form: string; person: number }[] {
  const cls = inf.slice(-2) as 'ar' | 'er' | 'ir';
  const stem = inf.slice(0, -2);
  return ENDINGS[cls].map((e, i) => ({ form: (i === 0 && cls !== 'ar' && stem.endsWith('g') ? stem.slice(0, -1) + 'j' : stem) + e, person: i }));
}
/** Irregulares já ensinados (T1–T3): entram na checagem de concordância. */
const IRREGULAR_PRESENT: Record<string, string[]> = {
  ser: ['soy', 'eres', 'es', 'somos', 'sois', 'son'],
  estar: ['estoy', 'estás', 'está', 'estamos', 'estáis', 'están'],
  tener: ['tengo', 'tienes', 'tiene', 'tenemos', 'tenéis', 'tienen'],
};

/* ── T5: irregulares do presente, gerados pela marca do cartão: querer (e>ie), seguir (e>i; yo sigo), ir (irregular) ── */
type Mark = { change?: 'e>ie' | 'o>ue' | 'u>ue' | 'e>i'; yo?: string; irregular?: boolean; persons?: number[] };
const IR_PRESENT = ['voy', 'vas', 'va', 'vamos', 'vais', 'van'];
const VOWEL_GROUP = /[aeiouáéíóú]+/g;
/** Formas de uma sílaba não levam acento (dais, veis). */
const stripMono = (f: string) => ((f.match(VOWEL_GROUP) ?? []).length === 1 ? stripAccents(f) : f);
function parseMark(term: string): { inf: string; mark: Mark; bad?: string } | null {
  const m = /^(\p{L}+)\s*\((.+)\)$/u.exec(nfc(term).trim());
  if (!m) return null;
  const mark: Mark = {};
  for (const part of m[2].split(';').map((x) => x.trim())) {
    if (/^(e>ie|o>ue|u>ue|e>i)$/.test(part)) mark.change = part as Mark['change'];
    else if (/^yo \p{L}+$/u.test(part)) mark.yo = part.slice(3);
    else if (part === 'irregular') mark.irregular = true;
    else if (part === 'impessoal') mark.persons = [2]; // verbo do tempo: só a 3ª do singular (llueve)
    else if (part === '3ª pessoa') mark.persons = [2, 5]; // como gustar: duele, duelen
    else return { inf: m[1], mark, bad: part };
  }
  return { inf: m[1], mark };
}
/** Presente pela marca: a troca vale na última vogal do radical, nas pessoas 1, 2, 3 e 6 (botas). */
function irregularPresent(inf: string, mark: Mark): string[] | null {
  if (mark.irregular) return inf === 'ir' ? [...IR_PRESENT] : null; // só o ir é totalmente irregular no A1
  const cls = inf.slice(-2) as 'ar' | 'er' | 'ir';
  if (!ENDINGS[cls]) return null;
  const stem = inf.slice(0, -2);
  let changed = stem;
  if (mark.change) {
    const [a, b] = mark.change.split('>');
    const i = stem.lastIndexOf(a);
    if (i < 0) return null;
    changed = stem.slice(0, i) + b + stem.slice(i + 1);
  }
  const forms = ENDINGS[cls].map((e, p) => {
    let st = [0, 1, 2, 5].includes(p) ? changed : stem;
    if (p === 0 && cls !== 'ar' && st.endsWith('g')) st = st.slice(0, -1) + 'j';
    return stripMono(st + e);
  });
  if (mark.yo) forms[0] = mark.yo;
  return forms;
}
const regularForms = (inf: string) => conjugate(inf).map((c) => stripMono(c.form));
const formsOf = (inf: string, mark?: Mark) => new Set([inf, ...(mark ? irregularPresent(inf, mark)! : regularForms(inf))]);
/** Verbos de movimento: ir/venir/volver + a + lugar (✗ voy en casa). */
const MOTION = new Set([...IR_PRESENT, ...formsOf('venir', { change: 'e>ie', yo: 'vengo' }), ...formsOf('volver', { change: 'o>ue' })]);
const ESTAR_FORMS = new Set(['estar', ...IRREGULAR_PRESENT.estar]);
const LLAMAR_FORMS = formsOf('llamar');
const SABER_FORMS = formsOf('saber', { yo: 'sé' });
const CONOCER_FORMS = formsOf('conocer', { yo: 'conozco' });
/** Verbos que pedem a pessoal antes de pessoa (Conozco a Carmen; Llamo a mi madre). */
const PERSONAL_A = new Set([...CONOCER_FORMS, ...formsOf('ver', { yo: 'veo' }), ...LLAMAR_FORMS,
  ...['visitar', 'ayudar', 'buscar', 'esperar', 'invitar'].flatMap((v) => [...formsOf(v)])]);
const DETERMINERS = new Set(['el', 'la', 'los', 'las', 'mi', 'mis', 'tu', 'tus', 'su', 'sus', 'nuestro', 'nuestra', 'nuestros',
  'nuestras', 'vuestro', 'vuestra', 'vuestros', 'vuestras', 'un', 'una', 'unos', 'unas', 'este', 'esta', 'estos', 'estas', 'ese',
  'esa', 'esos', 'esas', 'aquel', 'aquella', 'aquellos', 'aquellas']);
const PERSON_NOUNS = new Set([
  ...['padre', 'madre', 'hermano', 'hermana', 'hijo', 'hija', 'abuelo', 'abuela', 'marido', 'mujer', 'tío', 'tía', 'primo', 'prima',
    'nieto', 'nieta', 'amigo', 'amiga', 'compañero', 'compañera', 'novio', 'novia', 'médico', 'médica', 'vecino', 'vecina',
    'chico', 'chica', 'niño', 'niña', 'señor', 'señora', 'jefe', 'jefa', 'camarero', 'camarera', 'enfermero', 'enfermera',
    'profesor', 'profesora', 'familia'].flatMap((w) => [w, ...pluralizeSimple(w)]), 'padres', 'mujeres', 'señores', 'profesores']);
function pluralizeSimple(w: string) { return /[aeiouáéó]$/.test(w) ? [w + 's'] : []; }
const PLACE_NOUNS = new Set(['ciudad', 'barrio', 'calle', 'país', 'plaza', 'bar', 'restaurante', 'museo', 'pueblo', 'centro', 'playa', 'mercado']);
const TRANSPORT = new Set(['metro', 'autobús', 'tren', 'avión', 'coche', 'taxi', 'bicicleta', 'moto']);
const TIME_NOUNS = new Set(['minuto', 'minutos', 'hora', 'horas', 'día', 'días', 'semana', 'semanas', 'mes', 'meses', 'momento']);

/* ── T6: números grandes, quantidades, pronomes de objeto direto ── */
const NUM_TOKEN = /^(uno|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|trece|catorce|quince|dieci\p{L}+|veinte|veinti\p{L}+|treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa)$/u;
const HUNDREDS = /^(dos|tres|cuatro|seis|ocho|sete|nove)cient(os|as)$|^quinient(os|as)$/u;
/** Centenas montadas como em português ou pela regra (✗ cincocientos → quinientos). */
const NUMBER_FIX: Record<string, string> = {
  cincocientos: 'quinientos', cincocientas: 'quinientas', sietecientos: 'setecientos', sietecientas: 'setecientas',
  nuevecientos: 'novecientos', nuevecientas: 'novecientas', cientos: 'cien / doscientos… (uma palavra só)',
};
const CONTAINERS = new Set(['kilo', 'kilos', 'botella', 'botellas', 'lata', 'latas', 'paquete', 'paquetes', 'litro', 'litros',
  'docena', 'docenas', 'vaso', 'vasos', 'taza', 'tazas', 'copa', 'copas', 'barra', 'barras']);
const QUANTIFIERS = /^(much|cuánt)(o|a|os|as)$/u;
const SING_DET = new Set(['el', 'la', 'un', 'una', 'este', 'esta', 'ese', 'esa', 'aquel', 'aquella', 'mi', 'tu', 'su']);
const PLUR_DET = new Set(['los', 'las', 'unos', 'unas', 'estos', 'estas', 'esos', 'esas', 'aquellos', 'aquellas', 'mis', 'tus', 'sus']);
const TIME_ADV = new Set(['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'sábados', 'domingo', 'domingos', 'mañana',
  'mañanas', 'tarde', 'tardes', 'noche', 'noches', 'día', 'días', 'semana', 'semanas', 'mes', 'meses', 'año', 'años', 'fin', 'fines']);
const OBJ_PRON = new Set(['lo', 'la', 'los', 'las']);

/* ── T7: gustar/encantar, objeto indireto, conmigo, por qué × porque, jugar × tocar, buen/mal ── */
const LIKE = /^(gust|encant)(a|an)$|^duel(e|en)$|^apetec(e|en)$/u;
const LIKE_ANY = /^(gust|encant)(o|as|a|amos|áis|an|ar)$|^(duele|duelen|doler|apetece|apetecen|apetecer)$/u;
/** a + pessoa → pronome de objeto indireto esperado (A mí me gusta, A Lucía le gusta). */
const IO_FOR: Record<string, string> = { mí: 'me', ti: 'te', él: 'le', ella: 'le', usted: 'le', nosotros: 'nos', nosotras: 'nos',
  vosotros: 'os', vosotras: 'os', ellos: 'les', ellas: 'les', ustedes: 'les' };
const IO_PRON = new Set(['me', 'te', 'le', 'nos', 'os', 'les']);
const SPORTS = new Set(['fútbol', 'baloncesto', 'tenis', 'golf', 'voleibol', 'pádel']);
const INSTRUMENTS = new Set(['guitarra', 'piano', 'violín', 'batería', 'flauta']);
const JUGAR_FORMS = formsOf('jugar', { change: 'u>ue' });
const TOCAR_FORMS = formsOf('tocar');
/** Adjetivo de duas formas (divertido, divertida): gênero e número pela terminação, se a outra forma também foi ensinada. */
function adjInfo(w: string, lex: Lex): { g: 'm' | 'f'; pl: boolean } | undefined {
  const m = /^(\p{L}+)(o|a|os|as)$/u.exec(w);
  if (!m || !lex.adjs.has(w)) return undefined;
  const other = m[1] + ({ o: 'a', a: 'o', os: 'as', as: 'os' } as Record<string, string>)[m[2]];
  if (!lex.adjs.has(other)) return undefined;
  return { g: m[2].startsWith('o') ? 'm' : 'f', pl: m[2].endsWith('s') };
}
/** Adjetivo de uma forma (azul, verde, grande, triste): só o número (azul × azules). */
function adjNumber(w: string, lex: Lex): { pl: boolean } | undefined {
  if (!lex.adjs.has(w) || /^\p{L}+(o|a|os|as)$/u.test(w) && adjInfo(w, lex)) return undefined;
  if (pluralize(w).some((p) => p !== w && lex.adjs.has(p))) return { pl: false };
  for (const b of lex.adjs) if (b !== w && pluralize(b).includes(w)) return { pl: true };
  return undefined;
}
const CLITICS = new Set(['lo', 'la', 'los', 'las', 'me', 'te', 'se', 'nos', 'os']);
/** Verbos transitivos do A1 (objeto direto: lo/la/los/las, nunca él/ella depois do verbo). */
const TRANSITIVE = new Set([
  ...['comprar', 'llevar', 'tomar', 'buscar', 'necesitar', 'cocinar', 'pagar', 'invitar', 'dejar', 'llamar', 'esperar', 'mirar'].flatMap((v) => [...formsOf(v)]),
  ...['comer', 'beber', 'leer', 'escribir', 'abrir', 'aprender', 'compartir', 'responder', 'coger'].flatMap((v) => [...formsOf(v)]),
  ...formsOf('querer', { change: 'e>ie' }), ...formsOf('preferir', { change: 'e>ie' }), ...formsOf('cerrar', { change: 'e>ie' }),
  ...formsOf('encontrar', { change: 'o>ue' }), ...formsOf('pedir', { change: 'e>i' }), ...formsOf('servir', { change: 'e>i' }),
  ...formsOf('hacer', { yo: 'hago' }), ...formsOf('poner', { yo: 'pongo' }), ...formsOf('traer', { yo: 'traigo' }),
  ...formsOf('conocer', { yo: 'conozco' }), ...formsOf('ver', { yo: 'veo' }), ...formsOf('tener', { yo: 'tengo', change: 'e>ie' }),
]);
const EAT_FORMS = new Set([...formsOf('comer'), ...formsOf('comprar'), ...formsOf('cocinar'), ...formsOf('pedir', { change: 'e>i' }),
  ...formsOf('querer', { change: 'e>ie' }), ...formsOf('preferir', { change: 'e>ie' }), ...formsOf('tomar')]);

/* ── T8: ser × estar, tener hambre, hace calor, doler ── */
const SER_FORMS = new Set(['ser', 'soy', 'eres', 'es', 'somos', 'sois', 'son']);
/** Estados (com estar): ✗ soy cansada. */
const STATE_ADJ = /^(cansad|content|ocupad|enfadad|enferm|preocupad|nublad)(o|a|os|as)$/u;
/** Características (com ser): ✗ está alto. Moreno, guapo e delgado ficam de fora (estar moreno = bronzeado). */
const TRAIT_ADJ = /^(alt|baj|rubi|pelirroj|simpátic|brasileñ|colombian|mexican)(o|a|os|as)$|^(joven|jóvenes|mayor|mayores|español|española|españoles|españolas|portugués|portuguesa)$/u;
const PROFESSIONS = new Set(['médico', 'médica', 'enfermero', 'enfermera', 'arquitecto', 'arquitecta', 'camarero', 'camarera',
  'profesor', 'profesora', 'estudiante', 'periodista', 'informático', 'informática'].flatMap((w) => [w, ...pluralize(w)]));
const COUNTRIES = new Set(['brasil', 'españa', 'colombia', 'méxico', 'portugal']);
/** Fome, sede, sono, pressa, frio e calor se têm (tengo hambre); o gênero decide mucho/mucha. */
const FEELINGS: Record<string, 'm' | 'f'> = { hambre: 'f', sed: 'f', prisa: 'f', sueño: 'm', frío: 'm', calor: 'm', miedo: 'm' };
const WEATHER_NOUNS = new Set(['calor', 'sol', 'viento']);

/* ── T9: ir a + infinitivo, obrigações, mensagens ── */
const NECESITAR_FORMS = formsOf('necesitar');
const TENER_FORMS = new Set(['tener', ...IRREGULAR_PRESENT.tener]);
/** Saudação de carta: Querida Lucía: / Estimada señora: (com dois-pontos). */
const SALUTATION = /^[¡¿]?(Querid|Estimad)[oa]s?\s+[^.?!,:]+:$/u;
const FEMALE_NAMES = new Set(['júlia', 'lucía', 'carmen', 'ana', 'bruna', 'sonia', 'marta', 'elena', 'camila', 'sofía', 'señora']);
const MALE_NAMES = new Set(['thiago', 'javier', 'mateo', 'sergio', 'roberto', 'antonio', 'pablo', 'diego', 'lucas', 'señor']);
/** Trecho A1 da trilha falsos-amigos: 24 falsos amigos + 6 expressões (GRADE-ES-A1.md). */
const TRACK_A1: Record<string, number> = { 'falso-amigo': 24, expresion: 6 };

type Lex = {
  allowed: Set<string>; folded: Map<string, string>; alphabet: boolean; plural: boolean; names: Set<string>;
  nouns: Set<string>; adjs: Set<string>; // formas de substantivos e adjetivos já ensinados (muy × mucho)
  verbPerson: Map<string, Set<number>>; // forma verbal conjugada → pessoas possíveis (concordância)
  reflexive: Set<string>; // formas de verbos reflexivos (levantarse: levanto, levantas…)
  people: Set<string>; places: Set<string>; // nomes próprios de pessoa e de lugar (a pessoal; saber × conocer)
  infinitives: Set<string>; // infinitivos já ensinados (e com pronome colado: levantarme)
  regularized: Map<string, string>; // forma regularizada de um irregular → forma certa (✗ volvo → vuelvo)
  irA: boolean; // ir a + infinitivo liberado (T9)
  obj: boolean; // pronomes de objeto direto lo/la/los/las liberados (T6-l4)
};
/** Substantivos de evento: com eles, ser + lugar é correto (La fiesta es en mi casa). */
const EVENTS = new Set(['fiesta', 'clase', 'reunión', 'concierto', 'examen', 'boda', 'cumpleaños', 'cena', 'comida', 'partido', 'hora', 'exposición', 'obra']);
const LOC_WORDS = '(en|cerca|lejos|al\\s+lado|delante|detrás|encima|debajo|entre|a\\s+\\p{L}+\\s+calles?)';
const SER_LOC = new RegExp(`(?<![\\p{L}])(\\p{L}+)\\s+(es|son)\\s+${LOC_WORDS}(?![\\p{L}])`, 'iu');
const SER_LOC_START = new RegExp(`(?:^|[.!?]\\s*)[¿¡]?\\s*(es|son)\\s+${LOC_WORDS}(?![\\p{L}])`, 'iu');

const NUM_WORD = '(?:\\d+|cero|uno|un|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|trece|catorce|quince|dieci\\p{L}+|veinte|veinti\\p{L}+|treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa)(?:\\s+y\\s+\\p{L}+)?';
const AGE_WITH_SER = new RegExp(`(?<![\\p{L}])(soy|eres|es|somos|sois|son)\\s+${NUM_WORD}\\s+años(?![\\p{L}])`, 'iu');

/** Plural regular (regra do T2-l3). Palavras graves terminadas em -n/-s ficam de fora (jóvenes, exámenes: formas no registro). */
/** Substantivos do registro (singular e plural) → gênero e número, para as concordâncias do T6. */
const nounInfoCache = new WeakMap<object, { size: number; plural: boolean; map: Map<string, { g: 'm' | 'f'; pl: boolean }> }>();
function nounInfo(genders: NounGender, lex: Lex) {
  const c = nounInfoCache.get(genders);
  if (c && c.size === genders.size && c.plural === lex.plural) return c.map;
  const map = new Map<string, { g: 'm' | 'f'; pl: boolean }>();
  for (const [n, g] of genders) {
    if (!g) continue;
    const isPl = PLURAL_TERMS.has(n);
    map.set(n, { g, pl: isPl });
    if (lex.plural && !isPl) pluralize(n).filter((p) => p !== n).forEach((p) => map.set(p, { g, pl: true }));
  }
  nounInfoCache.set(genders, { size: genders.size, plural: lex.plural, map });
  return map;
}
function pluralize(w: string): string[] {
  if (w.includes(' ')) return [];
  if (/[aeiouáéó]$/.test(w)) return [w + 's'];
  if (/[íú]$/.test(w)) return [w + 's', w + 'es'];
  if (/z$/.test(w)) return [w.slice(0, -1) + 'ces'];
  const lastVowelAccented = /[áéíóú][^aeiouáéíóú]*$/.test(w);
  if (/[ns]$/.test(w)) {
    if (/[aeiou][íú]s$/.test(w)) return [w + 'es']; // país → países (hiato)
    if (lastVowelAccented) return [stripAccents(w) + 'es']; // inglés → ingleses, estación → estaciones
    if (!/[aeiouáéíóú].*[aeiouáéíóú]/.test(w)) return [w + 'es']; // mes → meses
    return w.endsWith('s') ? [w] : []; // paraguas (invariável); joven → no registro
  }
  return [w + 'es']; // papel → papeles, ordenador → ordenadores, reloj → relojes
}
type NounGender = Map<string, 'm' | 'f'>;
/** Substantivos ensinados no plural (las gafas, los padres, los pantalones, los ojos): o termo começa com los/las. */
const PLURAL_TERMS = new Set<string>();

/** É texto em espanhol (para alternativas e perguntas de múltipla escolha)? */
function isSpanish(s: string, lex: Lex): boolean {
  if (PT_CHARS.test(s) || SYLLABLES_RE.test(s)) return false;
  const toks = tokens(s);
  if (!toks.length) return false;
  if (toks.some((t) => PT_MARKERS.has(t))) return false;
  if (/[¿¡ñ]/.test(s)) return true;
  // proporção de palavras conhecidas, sem contar nomes próprios e, se houver, sem as palavras de 1–2 letras
  const content = toks.filter((t) => !lex.names.has(t));
  const long = content.filter((t) => t.length >= 3);
  const base = long.length ? long : content;
  if (!base.length) return false;
  return base.filter((t) => lex.allowed.has(t)).length / base.length >= 0.5;
}

/** Regras de ortografia, gramática e portunhol num texto em espanhol. */
function checkSpanish(s: string, where: string, lex: Lex, genders: NounGender, opts: { lexicon?: boolean } = {}) {
  const t = nfc(s);
  if (PT_CHARS.test(t)) err(where, `caractere do português em texto espanhol: "${s}"`);
  for (const tok of tokens(t)) {
    if (PT_LEAK_SET.has(tok)) err(where, `palavra do português (portunhol): "${tok}" em "${s}"`);
  }
  // ¿? e ¡! balanceados e na ordem
  for (const [open, close] of [['¿', '?'], ['¡', '!']] as const) {
    let depth = 0;
    let bad = false;
    for (const ch of t) {
      if (ch === open) depth++;
      if (ch === close) {
        if (depth === 0) bad = true;
        else depth--;
      }
    }
    if (bad || depth !== 0) err(where, `sinais ${open} ${close} desbalanceados: "${s}"`);
  }
  if (/¿\s*(?:(?:y|de|a|en|por|con|para)\s+)?(que|quien|quienes|como|donde|adonde|cual|cuales|cuando|cuanto|cuanta|cuantos|cuantas)(?![\p{L}])/iu.test(t)) {
    err(where, `palavra de pergunta sem acento (qué, quién, cómo, dónde, cuál…): "${s}"`);
  }
  if (tokens(t).length > 1 && /(?<![\p{L}])(tu|el|mi)(?=\s*[?!.,;:]|\s*$)/iu.test(t)) err(where, `tu/el/mi sem acento no fim da frase (tú/él/mí?): "${s}"`);
  if (/^[¿¡]?\s*si\s*,/iu.test(t)) err(where, `"Si," no começo da resposta: o advérbio é "Sí": "${s}"`);
  for (const re of SER_ERRORS) if (re.test(t)) err(where, `concordância do verbo ser: "${s}"`);
  if (/(?<![\p{L}])(a|de)\s+el(?![\p{L}])(?!\s+Salvador)/iu.test(t)) err(where, `contração obrigatória (a el → al, de el → del): "${s}"`);
  if (COUNTRY_ARTICLE.test(t)) err(where, `país sem artigo em espanhol (de Brasil, de España): "${s}"`);
  if (/(?<![\p{L}])(me|te|se)\s+llam(o|as|a)\s+es(?![\p{L}])/iu.test(t)) err(where, `"me llamo es": o verbo já é llamarse: "${s}"`);
  for (const [re, fix] of HETEROGENERIC) if (re.test(t)) err(where, `gênero errado (${fix}): "${s}"`);
  for (const [noun, g] of genders) {
    const sing = g === 'm' ? '(la|una|esta|esa|aquella)' : EL_FEM.has(noun) ? '(una|esta|esa)' : '(el|un|este|ese|aquel)';
    const plur = g === 'm' ? '(las|unas|estas|esas|aquellas|nuestras|vuestras)' : '(los|unos|estos|esos|aquellos|nuestros|vuestros)';
    const plurals = lex.plural ? pluralize(noun).filter((p) => p !== noun) : [];
    const isPluralNoun = PLURAL_TERMS.has(noun);
    const bad = new RegExp(`(?<![\\p{L}])${isPluralNoun ? plur : sing}\\s+${noun}(?![\\p{L}])`, 'iu').test(t)
      || plurals.some((p) => new RegExp(`(?<![\\p{L}])${plur}\\s+${p}(?![\\p{L}])`, 'iu').test(t));
    if (bad) err(where, `gênero errado de "${noun}" (${g === 'm' ? 'masculino' : 'feminino'}): "${s}"`);
  }
  if (NATIONALITY_CAP.test(t)) err(where, `nacionalidade com maiúscula no meio da frase: "${s}"`);
  if (/(?<![\p{L}])(el|la|los|las)\s+(mi|mis|tu|tus|su|sus|nuestr[oa]s?|vuestr[oa]s?)(?![\p{L}])/iu.test(t)) {
    err(where, `possessivo não leva artigo (✗ la mi maleta → ✓ mi maleta): "${s}"`);
  }
  if (AGE_WITH_SER.test(t) || /cuántos\s+años\s+(soy|eres|es|somos|sois|son)(?![\p{L}])/iu.test(t)) {
    err(where, `idade com tener, não com ser (tengo … años): "${s}"`);
  }
  if (/(?<![\p{L}])(?<!las\s)(?<!la\s)(veinte|diez)\s+y\s+(uno|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve)(?![\p{L}])/iu.test(t)) err(where, `até 29 o número é uma palavra só (veintiséis, dieciséis): "${s}"`);
  if (/(?<![\p{L}])(treinti|cuarenti|cincuenti|sesenti|setenti|ochenti|noventi)\p{L}+/iu.test(t)) {
    err(where, `a partir de 31: dezena + y + unidade (treinta y uno): "${s}"`);
  }
  if (/(?<![\p{L}-])e\s+(?!h?[iy]\p{L})\p{L}/iu.test(t)) err(where, `"e" do português: em espanhol é "y" (e só antes de i-/hi-): "${s}"`);
  /* ── T3: hay × está, existência, muy × mucho, localização, transporte ── */
  if (/(?<![\p{L}])hay\s+(el|la|los|las|mi|mis|tu|tus|su|sus|nuestr[oa]s?|vuestr[oa]s?|este|esta|estos|estas|ese|esa|esos|esas|aquel|aquella|aquellos|aquellas)(?![\p{L}])/iu.test(t)) {
    err(where, `hay não vai com artigo definido, possessivo ou demonstrativo (use está/están): "${s}"`);
  }
  if (/(?:^|[.!?]\s*)[¿¡]?\s*(un|una|unos|unas)\s+\p{L}+\s+(está|están)(?![\p{L}])/iu.test(t)) {
    err(where, `coisa nova com un/una: use hay (Hay un banco en la plaza): "${s}"`);
  }
  if (/(?:^|[.!?]\s*)[¿¡]?\s*(no\s+)?tienen?\s+(un|una|unos|unas|mucho|mucha|muchos|muchas|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez)\s+[^.?!]*?(?<![\p{L}])(en|cerca|por\s+aquí|al\s+lado|delante|detrás|encima|debajo)(?![\p{L}])/iu.test(t)) {
    err(where, `existência num lugar é com hay (✗ Tiene una cama en mi habitación → ✓ Hay una cama…): "${s}"`);
  }
  {
    const tk = tokens(t);
    tk.forEach((w, i) => {
      const next = tk[i + 1];
      if (!next) return;
      if (w === 'muy' && (lex.nouns.has(next) || /^much[oa]s?$/.test(next))) err(where, `muy vem antes de adjetivo ou advérbio; antes de substantivo, mucho/a/os/as: "${s}"`);
      if (/^much[oa]s?$/.test(w) && (lex.adjs.has(next) || next === 'bien')) err(where, `mucho não vem antes de adjetivo ou de bien: use muy: "${s}"`);
    });
  }
  const sl = SER_LOC.exec(t);
  if ((sl && !EVENTS.has(sl[1].toLowerCase())) || SER_LOC_START.test(t)) err(where, `localização de pessoas e coisas é com estar, não com ser: "${s}"`);
  const de = /¿\s*dónde\s+(es|son)\s+(el|la|los|las|mi|mis|tu|tus|su|sus)\s+(\p{L}+)/iu.exec(t);
  if (de && !EVENTS.has(de[3].toLowerCase())) err(where, `¿Dónde está…? (localização é com estar): "${s}"`);
  if (/(?<![\p{L}])en\s+la\s+(derecha|izquierda)(?![\p{L}])/iu.test(t)) err(where, `a la derecha / a la izquierda (não en la…): "${s}"`);
  if (/(?<![\p{L}])peg\p{L}*\s+(el|la|un|una)\s+(metro|autobús|tren|taxi|avión)(?![\p{L}])/iu.test(t)) err(where, `transporte: coger (Espanha) ou tomar (América), não pegar: "${s}"`);
  if (/(?<![\p{L}])(ir|voy|vas|va|vamos|vais|van)\s+de\s+(metro|autobús|tren|coche|taxi|avión|bicicleta)(?![\p{L}])/iu.test(t)) err(where, `meio de transporte com en (ir en metro): "${s}"`);
  if (/(?<![\p{L}])(encima|debajo|delante|detrás|cerca|lejos|al\s+lado)\s+(el|la|los|las|mi|mis|tu|tus|su|sus|un|una)(?![\p{L}])/iu.test(t)) {
    err(where, `preposição composta leva de (debajo de la mesa, al lado del sofá): "${s}"`);
  }
  /* ── T4: horas, dias, meses, datas, frequência, llegar, concordância verbal ── */
  if (/(?<![\p{L}])son\s+la\s+una(?![\p{L}])/iu.test(t) || /(?<![\p{L}])es\s+las\s+/iu.test(t)) err(where, `horas: es la una, son las dos (concordância): "${s}"`);
  if (/(?<![\p{L}])a\s+las\s+una(?![\p{L}])/iu.test(t)) err(where, `a la una (singular): "${s}"`);
  if (/(?<![\p{L}])a\s+la\s+(mañana|tarde|noche)(?![\p{L}])/iu.test(t)) err(where, `parte do dia sem hora: por la mañana / por la tarde / por la noche: "${s}"`);
  if (/(?<![\p{L}])en\s+(el\s+|los\s+)?(lunes|martes|miércoles|jueves|viernes|sábados?|domingos?|fin\s+de\s+semana)(?![\p{L}])/iu.test(t)) {
    err(where, `dias sem preposição: el lunes, los domingos, el fin de semana (✗ en el lunes): "${s}"`);
  }
  if (/(?<=[\p{Ll},]\s)(Lunes|Martes|Miércoles|Jueves|Viernes|Sábado|Domingo|Enero|Febrero|Marzo|Abril|Mayo|Junio|Julio|Agosto|Septiembre|Octubre|Noviembre|Diciembre)(?![\p{L}])/u.test(t)) {
    err(where, `dias e meses com minúscula em espanhol: "${s}"`);
  }
  if (/(?<![\p{L}])en\s+el\s+(\d+|uno|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|trece|catorce|quince|dieci\p{L}+|veinte|veinti\p{L}+|treinta(\s+y\s+uno)?|primero)\s+de(?![\p{L}])/iu.test(t)) {
    err(where, `data sem preposição: el 5 de mayo (✗ en el 5 de mayo): "${s}"`);
  }
  if (/(?<![\p{L}])nunca\s+no(?![\p{L}])/iu.test(t)) err(where, `nunca + verbo ou no + verbo + nunca (✗ nunca no): "${s}"`);
  if (/(?<![\p{L}])lleg\p{L}*\s+en\s+(?!(?:el\s+|un\s+)?(?:metro|autobús|tren|avión|coche|taxi|bicicleta|punto)(?![\p{L}]))/iu.test(t)) {
    err(where, `llegar a + lugar (✗ llegar en Madrid; en só com transporte: llegar en avión): "${s}"`);
  }
  /* ── T5: irregulares, ir/venir/volver + a + lugar, a pessoal, saber × conocer ── */
  {
    const tk = tokens(t);
    tk.forEach((w, i) => {
      const [n1, n2, n3] = [tk[i + 1], tk[i + 2], tk[i + 3]];
      const fix = lex.regularized.get(w);
      if (fix && !lex.allowed.has(w)) err(where, `forma regularizada de verbo irregular (✗ ${w} → ✓ ${fix}): "${s}"`);
      if (MOTION.has(w) && n1 === 'en' && n2 && (n2 === 'casa' || lex.names.has(n2)
        || (DETERMINERS.has(n2) && n3 && !TRANSPORT.has(n3) && !TIME_NOUNS.has(n3)))) {
        err(where, `ir/venir/volver + a + lugar (✗ voy en casa → ✓ voy a casa); en só com transporte (voy en metro): "${s}"`);
      }
      if (MOTION.has(w) && n1 === 'a' && n2 === 'la' && n3 === 'casa' && tk[i + 4] !== 'de') err(where, `para a própria casa é a casa, sem artigo (✗ voy a la casa → ✓ voy a casa): "${s}"`);
      if (ESTAR_FORMS.has(w) && n1 === 'en' && n2 === 'la' && n3 === 'casa' && tk[i + 4] !== 'de') err(where, `na própria casa é en casa, sem artigo (✗ estoy en la casa → ✓ estoy en casa): "${s}"`);
      if (PERSONAL_A.has(w) && n1 && !(LLAMAR_FORMS.has(w) && REFLEX_PERSON[tk[i - 1]])) {
        if (lex.people.has(n1) || n1 === 'don' || n1 === 'doña' || (DETERMINERS.has(n1) && n2 && PERSON_NOUNS.has(n2))) {
          err(where, `a pessoal: verbo + a + pessoa (✗ Conozco Carmen → ✓ Conozco a Carmen; Llamo a mi madre): "${s}"`);
        }
        if (n1 === 'a' && n2 && lex.places.has(n2)) err(where, `lugar não leva a pessoal (Conozco Madrid): "${s}"`);
      }
      const who = (a?: string, b?: string) => !!a && (lex.people.has(a) || lex.places.has(a) || a === 'don' || a === 'doña'
        || (DETERMINERS.has(a) && !!b && (PERSON_NOUNS.has(b) || PLACE_NOUNS.has(b))));
      if (SABER_FORMS.has(w) && (who(n1, n2) || (n1 === 'a' && who(n2, n3)))) {
        err(where, `pessoa ou lugar é com conocer (Conozco a Carmen, Conozco Madrid); saber é para informação e habilidade: "${s}"`);
      }
      if (CONOCER_FORMS.has(w) && n1 && lex.infinitives.has(n1)) err(where, `saber + infinitivo para habilidade (✗ Conozco nadar → ✓ Sé nadar): "${s}"`);
      if (!lex.irA && IR_PRESENT.includes(w) && n1 === 'a' && n2 && lex.infinitives.has(n2)) {
        err(where, `ir a + infinitivo é do T9 (Planes y Proyectos); no T5, use o presente: "${s}"`);
      }
    });
  }
  /* ── T6: números grandes, preços, quantidades, comida, bar, objeto direto ── */
  {
    const tk = tokens(t);
    const info = nounInfo(genders, lex);
    /** As palavras vêm juntas no texto, sem pontuação entre elas (não atravessam frases). */
    const adjacent = (...ws: string[]) => new RegExp(`(?<![\\p{L}])${ws.join('\\s+')}(?![\\p{L}])`, 'iu').test(t);
    tk.forEach((w, i) => {
      const [n1, n2] = [tk[i + 1], tk[i + 2]];
      if (NUMBER_FIX[w]) err(where, `número: ✗ ${w} → ✓ ${NUMBER_FIX[w]}: "${s}"`);
      if (w === 'un' && n1 === 'mil') err(where, `mil não leva un (✗ un mil → ✓ mil): "${s}"`);
      if (w === 'ciento' && !(n1 && NUM_TOKEN.test(n1))) err(where, `cien sozinho ou antes de substantivo (cien euros); ciento só antes de outro número (ciento veinte): "${s}"`);
      if (w === 'cien' && n1 && NUM_TOKEN.test(n1)) err(where, `ciento + número (ciento veinte, ✗ cien veinte): "${s}"`);
      if ((w === 'cien' || w === 'ciento' || w === 'mil' || HUNDREDS.test(w)) && n1 === 'y' && n2 && (NUM_TOKEN.test(n2) || HUNDREDS.test(n2))) {
        err(where, `sem y depois de centena ou mil (ciento uno, mil quinientos): "${s}"`);
      }
      if (w === 'miles' && i > 0 && (NUM_TOKEN.test(tk[i - 1]) || /^\d+$/.test(tk[i - 1]) || HUNDREDS.test(tk[i - 1]))) err(where, `mil é invariável (dos mil, ✗ dos miles): "${s}"`);
      const ni = n1 ? info.get(n1) : undefined;
      if (HUNDREDS.test(w) && ni && ni.pl && ((ni.g === 'f') !== w.endsWith('as'))) {
        err(where, `centena concorda com o substantivo (doscientos euros, doscientas personas): "${s}"`);
      }
      if (/^(uno|veintiuno)$/.test(w) && ni && ni.g === 'm' && !(tk[i - 1] === 'el')) err(where, `uno vira un antes de substantivo masculino (un euro, veintiún euros): "${s}"`);
      if (QUANTIFIERS.test(w) && ni) {
        const fem = /as?$/.test(w);
        const pl = /s$/.test(w);
        if (fem !== (ni.g === 'f') || pl !== ni.pl) err(where, `${w} concorda com o substantivo (mucho pan, mucha agua, muchos huevos, ¿cuántas manzanas?): "${s}"`);
      }
      if (w === 'cuánto' && ((n1 === 'cuesta' && n2 && PLUR_DET.has(n2)) || (n1 === 'cuestan' && n2 && SING_DET.has(n2)))) {
        err(where, `costar concorda com a coisa (¿Cuánto cuesta el pan? ¿Cuánto cuestan los huevos?): "${s}"`);
      }
      if (/^cuánt(os|as|a)$/.test(w) && n1 && /^cuestan?$/.test(n1)) err(where, `preço: ¿Cuánto cuesta? / ¿Cuánto cuestan? (cuánto invariável): "${s}"`);
      if (CONTAINERS.has(w) && n1 && n1 !== 'de' && info.has(n1) && !CONTAINERS.has(n1)) err(where, `quantidade + de + produto (un kilo de tomates, una botella de agua): "${s}"`);
      if (EAT_FORMS.has(w) && (n1 === 'pez' || n1 === 'peces' || (DETERMINERS.has(n1) && (n2 === 'pez' || n2 === 'peces')))) {
        err(where, `para comer é pescado; pez é o peixe vivo: "${s}"`);
      }
      // det + substantivo + verbo de 3ª pessoa: número igual (la tienda cierra, las tiendas cierran)
      const vi = n2 ? lex.verbPerson.get(n2) : undefined;
      if ((SING_DET.has(w) || PLUR_DET.has(w)) && n1 && ni && !TIME_ADV.has(n1) && vi && !lex.nouns.has(n2) && adjacent(w, n1, n2)) {
        const only2 = [...vi].every((p) => p === 2);
        const only5 = [...vi].every((p) => p === 5);
        if ((ni.pl && only2) || (!ni.pl && only5)) err(where, `concordância: "${w} ${n1} ${n2}" (substantivo e verbo em números diferentes): "${s}"`);
      }
      // objeto direto
      const nextIsVerb = n1 ? lex.verbPerson.has(n1) && !lex.nouns.has(n1) : false;
      if (OBJ_PRON.has(w) && nextIsVerb && !lex.obj) err(where, `pronome de objeto direto (lo/la/los/las) só a partir do T6-l4: "${s}"`);
      if (lex.obj && OBJ_PRON.has(w) && nextIsVerb && tk[i - 1] !== 'a') {
        // antecedente: o substantivo mais próximo antes do pronome, na mesma fala
        for (let j = i - 1; j >= 0; j--) {
          const a = info.get(tk[j]);
          if (!a || TIME_ADV.has(tk[j])) continue;
          const want = a.g === 'm' ? (a.pl ? 'los' : 'lo') : (a.pl ? 'las' : 'la');
          if (want !== w) err(where, `objeto direto concorda com o substantivo (${tk[j]} → ${want}): "${s}"`);
          break;
        }
      }
      const pronAfter = (n1 === 'lo' && n2 !== 'que') || ((n1 === 'la' || n1 === 'los' || n1 === 'las') && ((lex.verbPerson.has(n2 ?? '') && !lex.nouns.has(n2 ?? '')) || new RegExp(`(?<![\\p{L}])${w}\\s+${n1}(?=\\s*[.,!?;:…]|\\s*$)`, 'iu').test(t)));
      if (lex.verbPerson.has(w) && !lex.infinitives.has(w) && !lex.nouns.has(w) && pronAfter && adjacent(w, n1)) {
        err(where, `objeto direto vem antes do verbo conjugado (✗ compro lo → ✓ lo compro): "${s}"`);
      }
      if (TRANSITIVE.has(w) && /^(él|ella|ellos|ellas)$/.test(n1 ?? '') && !CLITICS.has(tk[i - 1])) {
        // só em frase afirmativa (¿Qué come ella? é inversão do sujeito, não objeto)
        const re = new RegExp(`(?:^|[.!?]\\s*)[^¿.!?]*?(?<![\\p{L}])${w}\\s+${n1}(?=\\s*[.,!;:…]|\\s*$)`, 'iu');
        if (re.test(t)) err(where, `objeto direto é lo/la/los/las antes do verbo (✗ Compro ella → ✓ La compro): "${s}"`);
      }
    });
  }
  /* ── T7: gustar, objeto indireto, conmigo, por qué × porque, jugar × tocar, buen/mal, adjetivo ── */
  {
    const tk = tokens(t);
    const info = nounInfo(genders, lex);
    const adjacent = (...ws: string[]) => new RegExp(`(?<![\\p{L}])${ws.join('\\s+')}(?![\\p{L}])`, 'iu').test(t);
    tk.forEach((w, i) => {
      const [p1, n1, n2] = [tk[i - 1], tk[i + 1], tk[i + 2]];
      if (LIKE_ANY.test(w) && n1 === 'de' && adjacent(w, n1)) err(where, `gustar sem de: me gusta el cine (✗ gusto de…): "${s}"`);
      if (w === 'gusto' && p1 === 'yo') err(where, `quem gosta vem com pronome: (a mí) me gusta… (✗ yo gusto): "${s}"`);
      if (p1 === 'yo' && w === 'me' && n1 && LIKE.test(n1)) err(where, `a mí me gusta (✗ yo me gusta): "${s}"`);
      if (LIKE.test(w) && n1) {
        const k = n1 === 'mucho' ? n2 : n1;
        const pl = w.endsWith('n');
        const ni = k ? info.get(k) : undefined;
        if (k && adjacent(w, ...(n1 === 'mucho' ? ['mucho', k] : [k]))) {
          const hurt = w.startsWith('duel');
          const verb = w.startsWith('apetec') ? 'apetecer' : 'gustar';
          if (!pl && (PLUR_DET.has(k) || ni?.pl)) err(where, hurt ? `doler concorda com o que dói: me duelen los pies (✗ me duele los pies): "${s}"` : (verb === 'gustar' ? `gustar concorda com a coisa: me gustan los… (✗ me gusta los…): "${s}"` : `apetecer concorda com a coisa: me apetecen unas tapas (✗ me apetece unas tapas): "${s}"`));
          if (pl && (SING_DET.has(k) || (ni && !ni.pl) || lex.infinitives.has(k))) err(where, hurt ? `doler concorda com o que dói: me duele la cabeza (✗ me duelen la cabeza): "${s}"` : (verb === 'gustar' ? `gustar concorda com a coisa: me gusta el… / me gusta bailar (✗ me gustan el…): "${s}"` : `apetecer concorda com a coisa: me apetece un café / me apetece venir (✗ me apetecen venir): "${s}"`));
        }
        if (n1 === 'muy' && !(n2 && (lex.adjs.has(n2) || n2 === 'bien'))) err(where, `depois do verbo é mucho (me gusta mucho; ✗ me gusta muy): "${s}"`);
        if (w.startsWith('encant') && n1 === 'mucho') err(where, `encantar já é gostar muito: me encanta (✗ me encanta mucho): "${s}"`);
      }
      if (LIKE.test(w) && OBJ_PRON.has(p1 ?? '')) err(where, `com gustar, o pronome é le/les (✗ la gusta → ✓ le gusta): "${s}"`);
      // a + pessoa + (no) + pronome + gusta
      if (w === 'a' && n1 && p1 !== 'y') { // a Diego y a Lucas les… (sujeito composto): sem cobrança
        let j = i + 2;
        let want = IO_FOR[n1];
        if (!want && lex.people.has(n1)) want = 'le';
        if (!want && DETERMINERS.has(n1) && n2 && PERSON_NOUNS.has(n2)) { want = /s$/.test(n2) ? 'les' : 'le'; j = i + 3; }
        if (want) {
          if (tk[j] === 'no') j++;
          const [c, v] = [tk[j], tk[j + 1]];
          if (c && LIKE_ANY.test(c) && adjacent(...tk.slice(i, j + 1))) err(where, `falta o pronome: a mí me gusta, a Lucía le gusta (✗ a mí gusta): "${s}"`);
          if (c && IO_PRON.has(c) && v && LIKE_ANY.test(v) && c !== want && adjacent(...tk.slice(i, j + 2))) {
            err(where, `pronome de objeto indireto concorda com a pessoa (a ${n1}… ${want}, não ${c}): "${s}"`);
          }
        }
      }
      if (w === 'con' && n1 && /^(mí|ti|tí|yo|tú)$/.test(n1)) err(where, `conmigo / contigo (✗ con ${n1}): "${s}"`);
      if (w === 'tí') err(where, `ti sem acento (para ti, a ti): "${s}"`);
      if (w === 'también' && n1 === 'no' && adjacent(w, n1)) err(where, `na negativa: tampoco (✗ también no → ✓ a mí tampoco): "${s}"`);
      if (JUGAR_FORMS.has(w) && n1 && (SPORTS.has(n1) || ((n1 === 'el' || n1 === 'la') && n2 && SPORTS.has(n2)))) err(where, `na Espanha: jugar al fútbol, jugar al tenis: "${s}"`);
      if (JUGAR_FORMS.has(w) && [n1, n2, tk[i + 3]].some((x) => x && INSTRUMENTS.has(x))) err(where, `instrumento é com tocar (toco la guitarra; jugar é para esporte e jogo): "${s}"`);
      if (TOCAR_FORMS.has(w) && (n1 === 'al' || (n1 === 'a' && n2 === 'la'))) err(where, `tocar + artigo, sem a (toco el piano, toco la guitarra): "${s}"`);
      const ni = n1 ? info.get(n1) : undefined;
      if ((w === 'bueno' || w === 'malo') && ni && ni.g === 'm' && !ni.pl && adjacent(w, n1)) err(where, `antes de substantivo masculino: buen / mal (un buen plan, ✗ un bueno plan): "${s}"`);
      if ((w === 'buen' || w === 'mal') && ni && (ni.g === 'f' || ni.pl)) err(where, `buen/mal só antes de masculino singular (una buena idea, unos buenos planes): "${s}"`);
      // substantivo + adjetivo, ou substantivo + ser/estar + (muy) + adjetivo
      const nw = TIME_ADV.has(w) ? undefined : info.get(w); // los domingos está cerrado: o sujeito é outro
      if (nw) {
        let k = i + 1;
        if (/^(es|son|está|están)$/.test(tk[k] ?? '')) { k++; if (tk[k] === 'muy') k++; }
        const a = tk[k] ? adjInfo(tk[k], lex) : undefined;
        if (a && adjacent(...tk.slice(i, k + 1)) && (a.g !== nw.g || a.pl !== nw.pl)) {
          err(where, `adjetivo concorda com o substantivo (${w} … ${tk[k]}): "${s}"`);
        }
        const an = !a && tk[k] ? adjNumber(tk[k], lex) : undefined;
        if (an && adjacent(...tk.slice(i, k + 1)) && an.pl !== nw.pl) {
          err(where, `adjetivo concorda com o substantivo em número (${w} … ${tk[k]}; los ojos azules): "${s}"`);
        }
      }
    });
  }
  /* ── T8: ser × estar, tener hambre/sed/sueño/prisa, hace calor, doler ── */
  {
    const tk = tokens(t);
    const info = nounInfo(genders, lex);
    const adjacent = (...ws: string[]) => new RegExp(`(?<![\\p{L}])${ws.join('\\s+')}(?![\\p{L}])`, 'iu').test(t);
    tk.forEach((w, i) => {
      const [p1, n1, n2] = [tk[i - 1], tk[i + 1], tk[i + 2]];
      if (ESTAR_FORMS.has(w) && n1 === 'con') {
        const k = /^much[oa]s?$/.test(n2 ?? '') ? tk[i + 3] : n2;
        if (k && FEELINGS[k] && adjacent(...tk.slice(i, tk.indexOf(k, i) + 1))) {
          err(where, `fome, sede, sono, pressa, frio e calor se têm: tengo hambre, tengo frío (✗ estoy con ${k}): "${s}"`);
        }
      }
      if (/^much[oa]s?$/.test(w) && n1 && FEELINGS[n1] && !info.has(n1) && adjacent(w, n1)) {
        const want = FEELINGS[n1] === 'f' ? 'mucha' : 'mucho';
        if (w !== want) err(where, `${want} ${n1} (${n1} é ${FEELINGS[n1] === 'f' ? 'feminino' : 'masculino'}): "${s}"`);
      }
      if (ESTAR_FORMS.has(w)) {
        const k = n1 === 'mucho' ? n2 : n1;
        const noun = !!p1 && (info.has(p1) || lex.nouns.has(p1));
        if (k && (WEATHER_NOUNS.has(k) || (k === 'frío' && !noun)) && adjacent(...(n1 === 'mucho' ? [w, 'mucho', k] : [w, k]))) {
          err(where, `o tempo é com hace: hace calor, hace frío, hace sol (✗ está ${k}): "${s}"`);
        }
      }
      if (/^hac(e|en)$/.test(w) && (n1 === 'nublado' || n1 === 'lluvia')) err(where, `está nublado / llueve (✗ hace ${n1}): "${s}"`);
      // doler: o corpo com artigo, não com possessivo
      if (/^duel(e|en)$/.test(w) && /^(mi|mis|tu|tus|su|sus)$/.test((n1 === 'mucho' ? n2 : n1) ?? '')) {
        err(where, `com doler, o corpo vai com artigo: me duele la cabeza (✗ me duele mi cabeza): "${s}"`);
      }
      if (/^(mi|mis|tu|tus|su|sus)$/.test(w) && n1 && /^duel(e|en)$/.test(n2 ?? '') && adjacent(w, n1, n2!)) {
        err(where, `a parte do corpo vem depois: me duele la cabeza (✗ mi cabeza duele): "${s}"`);
      }
      // ser × estar
      const adj = n1 === 'muy' ? n2 : n1;
      const chain = n1 === 'muy' ? [w, 'muy', adj ?? ''] : [w, adj ?? ''];
      if (SER_FORMS.has(w) && adj && STATE_ADJ.test(adj) && adjacent(...chain)) {
        err(where, `estado é com estar: estoy cansada, está enfermo (✗ ${w} ${adj}): "${s}"`);
      }
      if (ESTAR_FORMS.has(w) && adj && TRAIT_ADJ.test(adj) && adjacent(...chain)) {
        err(where, `característica é com ser: es alto, es simpática (✗ ${w} ${adj}): "${s}"`);
      }
      if (SER_FORMS.has(w) && adj === 'bien' && adjacent(...chain)) err(where, `estar bien (✗ ${w} bien): "${s}"`);
      if (ESTAR_FORMS.has(w) && n1 && PROFESSIONS.has(n1) && adjacent(w, n1)) err(where, `profissão é com ser: soy enfermera (✗ ${w} ${n1}): "${s}"`);
      if (ESTAR_FORMS.has(w) && n1 === 'de' && n2 && (COUNTRIES.has(n2) || lex.places.has(n2)) && adjacent(w, n1, n2)) {
        err(where, `origem é com ser: soy de Brasil (✗ ${w} de ${n2}): "${s}"`);
      }
    });
  }
  /* ── T9: ir a + infinitivo, necesitar sem de, tener que, hay que, saudação de carta ── */
  {
    const tk = tokens(t);
    const adjacent = (...ws: string[]) => new RegExp(`(?<![\\p{L}])${ws.join('\\s+')}(?![\\p{L}])`, 'iu').test(t);
    tk.forEach((w, i) => {
      const [p1, n1] = [tk[i - 1], tk[i + 1]];
      if (IR_PRESENT.includes(w) && n1 && lex.infinitives.has(n1) && adjacent(w, n1)) {
        err(where, `ir a + infinitivo: o a é obrigatório (✗ ${w} ${n1} → ✓ ${w} a ${n1}): "${s}"`);
      }
      if (NECESITAR_FORMS.has(w) && n1 === 'de' && adjacent(w, n1)) err(where, `necesitar vai sem de (✗ ${w} de → ✓ ${w} + substantivo ou infinitivo): "${s}"`);
      if (TENER_FORMS.has(w) && n1 === 'de' && tk[i + 2] && lex.infinitives.has(tk[i + 2]) && adjacent(w, n1, tk[i + 2])) {
        err(where, `obrigação: tener que + infinitivo (✗ ${w} de → ✓ ${w} que): "${s}"`);
      }
      if (w === 'hay' && n1 === 'que' && p1 && PRONOUN_PERSON[p1] && adjacent(p1, w, n1)) {
        err(where, `hay que é impessoal, sem sujeito (✗ ${p1} hay que → ✓ tengo que / hay que): "${s}"`);
      }
    });
    for (const line of t.split(/\n/)) {
      const sal = /^\s*[¡¿]?(querid|estimad)(o|a|os|as)\s+(?:(?:don|doña)\s+)?(\p{L}+)/iu.exec(line);
      if (!sal) continue;
      if (/^\s*[¡¿]?(Querid|Estimad)[oa]s?\s+[^.?!:,]+,/u.test(line)) err(where, `na mensagem em espanhol, a saudação termina com dois-pontos (Querida Lucía:): "${s}"`);
      const who = sal[3].toLowerCase();
      const fem = sal[2].toLowerCase().startsWith('a');
      if ((fem && MALE_NAMES.has(who)) || (!fem && FEMALE_NAMES.has(who))) err(where, `${sal[1].toLowerCase()}${fem ? 'a' : 'o'} concorda com a pessoa (Querida Lucía, Querido Mateo): "${s}"`);
    }
  }
  if (/¡\s*que(?![\p{L}])/iu.test(t)) err(where, `exclamação com qué tem acento (¡Qué pena!, ¡Qué guay!): "${s}"`);
  if (/¿\s*porque(?![\p{L}])/iu.test(t)) err(where, `na pergunta: ¿por qué…? (separado e com acento); porque é a resposta: "${s}"`);
  if (/(?<![\p{L}])por\s+que(?![\p{L}])/iu.test(t)) err(where, `por qué (pergunta, com acento) ou porque (resposta, junto): "${s}"`);
  if (/(?<![\p{L}])porqué(?![\p{L}])/iu.test(t)) err(where, `porqué é substantivo (fora do A1): use por qué ou porque: "${s}"`);
  for (const seg of t.split(/(?<=[.!?])\s+/)) {
    const m = /(?<![\p{L}])(\p{L}+\s+)?por\s+qué(?![\p{L}])/iu.exec(seg);
    if (m && !seg.includes('¿') && /[.!…]\s*$/.test(seg) && !(m[1] && SABER_FORMS.has(m[1].trim().toLowerCase()))) {
      err(where, `fora de pergunta, a causa é porque (junto e sem acento): "${s}"`);
    }
  }
  if (/\p{L}-(lo|la|los|las)(?![\p{L}])/u.test(t)) err(where, `pronome sem hífen: antes do verbo conjugado (lo compro) ou colado ao infinitivo (comprarlo): "${s}"`);
  if (/(?<![\p{L}])para\s+(yo|mi)(?=\s*[,.!?;:]|\s*$|\s+(un|una|el|la|los|las|también)(?![\p{L}]))/iu.test(t)) err(where, `depois de preposição: para mí (com acento; ✗ para yo, ✗ para mi): "${s}"`);
  if (/(?<![\p{L}])tazas?\s+de\s+(vino|cava|champán)(?![\p{L}])/iu.test(t)) err(where, `vinho vai na copa (taza = xícara de café ou chá): "${s}"`);
  if (/(?<![\p{L}])(hay|quiero|quieres|quiere|queremos|tomo|tomas|toma|pido|pides|pide|pedimos|tienen|tenéis)\s+de\s+sobremesa(?![\p{L}])/iu.test(t)
    || /(?<![\p{L}])(como|comes|come|comemos|coméis|comen|comer)\s+(la\s+|una\s+)?sobremesa(?![\p{L}])/iu.test(t)) {
    err(where, `la sobremesa é a conversa depois de comer; o doce é el postre (✗ ¿Qué hay de sobremesa? → ✓ ¿Qué hay de postre?): "${s}"`);
  }
  if (/\d+\.\d{1,2}\s*€/.test(t)) err(where, `preço com vírgula decimal (3,50 €): "${s}"`);
  if (/\d€/.test(t) || /€\s*\d/.test(t)) err(where, `preço: número, espaço e € depois (3,50 €): "${s}"`);
  {
    const tk = tokens(t);
    tk.forEach((w, i) => {
      const subj = PRONOUN_PERSON[w];
      if (subj) {
        let j = i + 1;
        if (tk[j] === 'no') j++;
        if (REFLEX_PERSON[tk[j]] && lex.reflexive.has(tk[j + 1])) j++;
        const ps = lex.verbPerson.get(tk[j]);
        const together = new RegExp(`(?<![\\p{L}])${tk.slice(i, j + 1).join('\\s+')}(?![\\p{L}])`, 'iu').test(t);
        if (ps && together && !subj.some((p) => ps.has(p))) err(where, `concordância: "${w} … ${tk[j]}" (sujeito e verbo em pessoas diferentes): "${s}"`);
        if (lex.reflexive.has(tk[j]) && !REFLEX_PERSON[tk[j - 1]]) err(where, `verbo reflexivo sem o pronome (me levanto, te duchas): "${s}"`);
      }
      const rp = REFLEX_PERSON[w];
      if (rp && lex.reflexive.has(tk[i + 1])) {
        const ps = lex.verbPerson.get(tk[i + 1]);
        if (ps && !rp.some((p) => ps.has(p))) err(where, `pronome reflexivo e verbo em pessoas diferentes ("${w} ${tk[i + 1]}"): "${s}"`);
      }
    });
  }
  for (const [noun] of genders) {
    const forms = [noun, ...(lex.plural ? pluralize(noun) : [])].filter((f) => f !== '').join('|');
    if (new RegExp(`(?<![\\p{L}])(lo|esto|eso|aquello)\\s+(${forms})(?![\\p{L}])`, 'iu').test(t)) {
      err(where, `lo/esto/eso/aquello não vêm antes de substantivo (el libro, este libro): "${s}"`);
    }
  }
  if (/[✗✓]/.test(t)) err(where, `marcador ✗/✓ em texto que vira áudio, cartão ou resposta: "${s}"`);
  if (opts.lexicon !== false) {
    let work = t;
    if (!lex.alphabet && SPELLED_RE.test(work)) err(where, `soletração antes do alfabeto (T1-l2): "${s}"`);
    for (const tok of tokens(work)) {
      if (lex.allowed.has(tok) || PT_LEAK_SET.has(tok) || lex.regularized.has(tok) || NUMBER_FIX[tok]) continue;
      const encl = /^(\p{L}+[aeií]r)(lo|la|los|las)$/u.exec(tok);
      if (encl && lex.infinitives.has(encl[1])) {
        if (!lex.obj) err(where, `pronome de objeto direto (lo/la/los/las) só a partir do T6-l4: "${s}"`);
        continue;
      }
      if (lex.alphabet && tok.length === 1) continue; // letra isolada (porta B, letra A) depois do alfabeto
      const near = lex.folded.get(stripAccents(tok));
      err(where, near ? `"${tok}": acento errado ou faltando (ensinado como "${near}") em "${s}"`
        : `"${tok}" ainda não foi ensinado (léxico até esta lição): "${s}"`);
    }
  }
}

/** Formato de frase do banco ou fala de diálogo. */
function checkSentenceFormat(s: { id: string; target: string; translation: string; audio?: { ttsText?: string } }, where: string) {
  const t = s.target;
  if (t !== t.trim() || /\s{2,}/.test(t)) err(where, `espaços sobrando: "${t}"`);
  if (!/^[¿¡]?[\p{Lu}\d]/u.test(t.trim())) err(where, `a frase deve começar com maiúscula (ou ¿/¡ + maiúscula): "${t}"`);
  if (!/([.?!]|…)$/.test(t.trim()) && !SALUTATION.test(t.trim())) {
    err(where, /^[¡¿]?(Querid|Estimad)[oa]s?\s/u.test(t.trim()) ? `na mensagem em espanhol, a saudação termina com dois-pontos (Querida Lucía:): "${t}"` : `a frase deve terminar com . ? ! (ou … em fala interrompida): "${t}"`);
  }
  for (const [field, val] of [['target', t], ['translation', s.translation]] as const) {
    if (/[*_`#|]|\[[^\]]*\]\(/.test(val)) err(where, `Markdown não é permitido em ${field}: "${val}"`);
    if (/[✗✓]/.test(val)) err(where, `marcador ✗/✓ em ${field}: "${val}"`);
  }
  const needsTts = /\d|@/.test(t) || SPELLED_RE.test(t);
  SPELLED_RE.lastIndex = 0;
  if (needsTts && !s.audio?.ttsText) err(where, `algarismos, @ ou soletração exigem audio.ttsText: "${t}"`);
}

/** Preços: o ttsText lê o valor por extenso, com palavras já ensinadas (3,50 € → tres euros con cincuenta). */
function checkPriceTts(s: { target: string; audio?: { ttsText?: string } }, where: string, lex: Lex, genders: NounGender) {
  if (!s.target.includes('€')) return;
  const tts = s.audio?.ttsText ?? '';
  if (!/(?<![\p{L}])euros?(?![\p{L}])/iu.test(tts)) err(where, `preço em €: o ttsText precisa ler "euro(s)": "${tts}"`);
  if (/\d|€/.test(tts)) err(where, `ttsText de preço por extenso, sem algarismos nem €: "${tts}"`);
  if (/(?<![\p{L}])(uno|veintiuno)\s+euros?(?![\p{L}])/iu.test(tts)) err(where, `un euro, veintiún euros (apócope): "${tts}"`);
  const tk = tokens(tts);
  tk.forEach((w, i) => {
    const one = tk[i - 1] === 'un' || tk[i - 1] === 'veintiún';
    const compound = tk[i - 1] === 'veintiún' || (tk[i - 1] === 'un' && tk[i - 2] === 'y');
    if (w === 'euro' && !(tk[i - 1] === 'un' && !compound)) err(where, `euro no singular só com un (un euro); nos demais, euros: "${tts}"`);
    if (w === 'euros' && one && !compound) err(where, `un euro (singular): "${tts}"`);
  });
  checkSpanish(tts, `${where}.ttsText`, lex, genders);
}

/* ═══════════════ textos em português ═══════════════ */
function checkPt(text: string | undefined, where: string, opts: { allowX?: boolean; md?: boolean } = {}) {
  if (!text) return;
  for (const term of ['série', 'séries', 'curso', 'cursos', 'aula', 'aulas', 'videoaula', 'videoaulas']) {
    if (wordIn(text, term)) err(where, `termo proibido nos textos do aluno ("${term}"): use Nível, método/guia autodidata, lição`);
  }
  if (opts.md !== false && /^\s*\|.*\|\s*$/m.test(text) && /^\s*\|?\s*:?-{3,}/m.test(text)) {
    err(where, 'tabela Markdown não é permitida (use o bloco "table")');
  }
  if (!opts.allowX && /[✗]/.test(text)) err(where, 'marcador ✗ só em callout "warning", notas e explicações de exercício');
}

/* ═══════════════ IPA ═══════════════ */
const IPA_CHARS = /^[abdefɡijklmnoprstuwxθʝɲɾʃˈˌ ,.]+$/u;
function checkIpa(ipa: string | undefined, where: string, term: string) {
  if (!ipa) return err(where, `vocábulo sem transcrição IPA: "${term}"`);
  if (!/^\/.+\/$/.test(ipa)) return err(where, `IPA entre barras: /…/ ("${ipa}")`);
  const body = ipa.slice(1, -1);
  if (!IPA_CHARS.test(body)) err(where, `IPA com símbolo fora do inventário amplo peninsular (use ɡ, ɾ, r, θ, x, ʝ, ɲ, tʃ): "${ipa}"`);
  if (/(?<!t)ʃ/.test(body)) err(where, `ʃ só em tʃ: "${ipa}"`);
  if (/g/.test(body)) err(where, `use ɡ (U+0261) no IPA, não g: "${ipa}"`);
  const variants = body.split(',').map((v) => v.trim());
  const termVariants = term.split(',').length;
  if (variants.length !== termVariants) err(where, `IPA com ${variants.length} forma(s) para ${termVariants} forma(s) do termo: "${ipa}"`);
  variants.forEach((v) => !v.includes('ˈ') && err(where, `IPA sem sílaba tônica marcada (ˈ): "${v}"`));
}

/* ═══════════════ validação ═══════════════ */
function main() {
  const manifest = readJson<ManifestT>(path.join(PROD, 'manifest-es-pt.json'));
  const seriesFile = readJson(path.join(PROD, 'series-basico.json'));
  const tracksFile = readJson(path.join(PROD, 'tracks-es.json'));
  const registry = readJson<any[]>(path.join(PROD, 'registro-a1.json')) ?? [];
  const lexFile = readJson<{ global: string[]; places?: string[]; pluralFrom?: string; conjugation?: Record<string, string>; irAFrom?: string; objFrom?: string; lessons: Record<string, string[]> }>(path.join(PROD, 'lexico-a1.json'));
  if (!manifest || !lexFile) return;

  const mp = PackManifest.safeParse(manifest);
  if (!mp.success) for (const i of mp.error.issues) err(`manifesto ${i.path.join('.')}`, i.message);
  if (manifest.targetLanguage !== 'es-ES') err('manifesto', 'targetLanguage deve ser es-ES (decisão 1)');
  if (manifest.anki?.rootDeck !== 'Espanhol' || !deepEqual(manifest.anki?.decks.map((d) => d.name), ['Frases', 'Vocabulario'])) {
    err('manifesto.anki', 'subbaralhos devem ser Espanhol::Frases e Espanhol::Vocabulario');
  }
  if (manifest.script.answer?.caseSensitive !== false || manifest.script.answer?.ignorePunctuation !== true || manifest.script.answer?.kanaInsensitive) {
    err('manifesto.script.answer', 'respostas: sem diferenciar maiúsculas, ignorando pontuação (¿¡), com acentos e ñ obrigatórios (decisão 8)');
  }
  const ped = manifest.pedagogy;
  if (!ped || ped.maxNewPerLesson.vocabulary !== 12 || ped.maxNewPerLesson.grammarPoints !== 3 || ped.maxNewItemsPerDay !== 20) {
    err('manifesto.pedagogy', 'pedagogy do espanhol: 12 vocábulos, 3 pontos de gramática, 20 itens por dia');
  }
  if (manifest.assessment?.vocabularyQuestions?.includes('reading')) err('manifesto.assessment', 'o espanhol não usa questões de leitura (sem anotação fonética)');
  const basico = manifest.series.find((s) => s.id === 'basico');
  if (!basico) return err('manifesto', 'series[basico] ausente');
  if (!deepEqual(seriesFile, basico)) err('_producao/series-basico.json', 'difere de series[basico] do manifesto');
  if (!deepEqual(tracksFile, manifest.tracks)) err('_producao/tracks-es.json', 'difere de tracks do manifesto');
  for (const t of [basico.title, basico.subtitle, basico.description, ...basico.topics.flatMap((t) => [t.title, t.summary, ...t.lessons.map((l) => l.title)])]) {
    checkPt(t, 'manifesto (textos do aluno)');
  }
  manifest.series.forEach((s) => checkPt([s.title, s.subtitle, s.description].join(' '), `manifesto series[${s.id}]`));

  // arquivos de lição no disco × manifesto
  const listed = new Set(basico.topics.flatMap((t) => t.lessons.map((l) => l.file)));
  const lessonsDir = path.join(CONTENT, 'lessons/basico');
  if (fs.existsSync(lessonsDir)) {
    for (const dir of fs.readdirSync(lessonsDir)) {
      for (const f of fs.readdirSync(path.join(lessonsDir, dir))) {
        const rel = `lessons/basico/${dir}/${f}`;
        if (!listed.has(rel)) err(rel, 'arquivo de lição fora do manifesto (regra: o manifesto lista exatamente o que existe)');
      }
    }
  }

  // estado acumulado do Nível
  const lex: Lex = {
    allowed: new Set(), folded: new Map(), alphabet: false, plural: false, names: new Set(), nouns: new Set(), adjs: new Set(),
    verbPerson: new Map(), reflexive: new Set(), people: new Set(), places: new Set(),
    infinitives: new Set(['ser', 'estar', 'tener', 'ir', 'tomar']), regularized: new Map(), irA: false, obj: false,
  };
  const addPerson = (form: string, person: number) => {
    const set = lex.verbPerson.get(form) ?? new Set<number>();
    set.add(person);
    lex.verbPerson.set(form, set);
  };
  Object.values(IRREGULAR_PRESENT).forEach((forms) => forms.forEach((f, i) => addPerson(f, i)));
  const verbs: { inf: string; reflexive: boolean }[] = []; // verbos regulares já ensinados
  const conjActive = new Set<string>(); // classes (-ar, -er, -ir) cuja conjugação já foi ensinada
  const conjugateVerb = (v: { inf: string; reflexive: boolean }) => {
    if (!conjActive.has(v.inf.slice(-2))) return;
    for (const { form, person } of conjugate(v.inf)) {
      addAllowed(form);
      addPerson(form, person);
      if (v.reflexive) lex.reflexive.add(form);
    }
    if (v.reflexive) ['me', 'te', 'se', 'nos', 'os'].forEach((p) => addAllowed(v.inf + p));
  };
  const addInfinitive = (inf: string, reflexive: boolean) => {
    lex.infinitives.add(inf);
    if (reflexive) ['me', 'te', 'se', 'nos', 'os'].forEach((p) => lex.infinitives.add(inf + p));
  };
  const inflectable: string[] = []; // substantivos e adjetivos já ensinados (para o plural automático)
  const addAllowed = (w: string) => {
    const x = nfc(w).toLowerCase();
    lex.allowed.add(x);
    lex.folded.set(stripAccents(x), x);
  };
  lexFile.global.forEach((g) => tokens(g).forEach((t) => { addAllowed(t); lex.names.add(t); }));
  const places = new Set((lexFile.places ?? []).flatMap((p) => tokens(p)));
  for (const p of places) if (!lex.names.has(p)) err('_producao/lexico-a1.json', `lugar "${p}" fora da lista global`);
  lex.names.forEach((n) => (places.has(n) ? lex.places : lex.people).add(n));
  ['julia', 'javier', 'example', 'ah', 'oh'].forEach((n) => lex.people.delete(n)); // e-mail ditado e interjeições
  if (!lexFile.irAFrom) err('_producao/lexico-a1.json', 'defina irAFrom (lição que libera ir a + infinitivo)');
  if (!lexFile.objFrom) err('_producao/lexico-a1.json', 'defina objFrom (lição que libera lo/la/los/las)');
  const genders: NounGender = new Map();
  const cardTexts = new Map<string, string>(); // texto normalizado → lição
  const vocabTerms = new Map<string, string>(); // termo normalizado → lição
  const vocabIds = new Map<string, string>();
  const registryById = new Map(registry.map((r) => [r.id, r]));
  const seenRegistry = new Set<string>();
  const trackLessons: string[] = [];
  const lexLessons = new Set(Object.keys(lexFile.lessons));
  const lessonsById = new Map<string, LessonT>(); // lições de estudo já validadas (fonte do Exame)
  const stats = { licoes: 0, topicos: new Set<string>(), gramatica: 0, dialogos: 0, falas: 0 };

  for (const topic of basico.topics) {
    const kind = topic.kind ?? 'study';
    let quizCount = 0;
    let vocabCount = 0;
    for (const entry of topic.lessons) {
      const where = entry.id;
      const file = path.join(CONTENT, entry.file);
      if (!fs.existsSync(file)) {
        err(where, `arquivo listado no manifesto não existe: ${entry.file}`);
        continue;
      }
      const raw = readJson(file);
      const parsed = Lesson.safeParse(raw);
      if (!parsed.success) {
        for (const i of parsed.error.issues) err(`${where} ${i.path.join('.')}`, i.message);
        continue;
      }
      const lesson: LessonT = parsed.data;
      if (lesson.id !== entry.id) err(where, `id do arquivo (${lesson.id}) ≠ manifesto (${entry.id})`);
      if (lesson.topicId !== topic.id) err(where, `topicId ${lesson.topicId} ≠ ${topic.id}`);
      if (lesson.title !== entry.title) err(where, 'título difere do manifesto');
      if (lesson.estimatedMinutes !== entry.estimatedMinutes || lesson.xp !== entry.xp) err(where, 'estimatedMinutes/xp diferem do manifesto');
      if ((entry.newItems ?? -1) !== lesson.vocabulary.length) err(where, `newItems do manifesto (${entry.newItems}) ≠ vocábulos (${lesson.vocabulary.length})`);
      if (entry.access !== 'free') err(where, 'todas as lições com access "free" até o Chat 4');
      if (!lexLessons.delete(lesson.id)) err(where, 'lição sem entrada no léxico (_producao/lexico-a1.json)');

      // textos em português da lição
      checkPt(lesson.title, `${where} title`);
      checkPt(lesson.summary, `${where} summary`);
      lesson.objectives.forEach((o) => checkPt(o, `${where} objectives`));
      lesson.grammar.forEach((g) => {
        checkPt(g.title, `${where} ${g.id}.title`);
        g.blocks.forEach((b, bi) => {
          const w = `${where} ${g.id}.blocks[${bi}]`;
          if (b.type === 'text') checkPt(b.md, w);
          if (b.type === 'callout') checkPt(b.md, w, { allowX: b.tone === 'warning' });
          if (b.type === 'table') {
            [...b.headers, ...b.rows.flat()].forEach((c) => {
              checkPt(c, w, { md: false });
              if (/[*_`]/.test(c)) err(w, `Markdown não é permitido nas células do bloco table: "${c}"`);
            });
          }
        });
      });
      lesson.exercises.forEach((e) => {
        checkPt(e.prompt, `${where} ${e.id}.prompt`);
        checkPt(e.explanation, `${where} ${e.id}.explanation`, { allowX: true });
      });

      if (kind === 'orientation') {
        for (const p of checkOrientationLesson(lesson)) err(where, p);
        if (topic.id === 'basico-t10') {
          const tags = (t: string) => registry.filter((r) => (r.tags ?? []).includes(t)).length;
          checkFinalGuide(lesson, where, {
            licoes: stats.licoes, topicos: stats.topicos.size, vocab: vocabTerms.size, gramatica: stats.gramatica,
            frases: cardTexts.size, dialogos: stats.dialogos, falas: stats.falas,
            trilha: tags('falso-amigo') + tags('expresion'), falsos: tags('falso-amigo'), expressoes: tags('expresion'),
          });
        }
        continue;
      }
      lessonsById.set(lesson.id, lesson);
      stats.licoes++;
      stats.topicos.add(topic.id);
      stats.gramatica += lesson.grammar.length;
      stats.dialogos += lesson.situations.length;
      stats.falas += lesson.situations.reduce((n, sit) => n + sit.lines.length, 0);

      /* ── carga cognitiva e estrutura ── */
      if (ped) for (const w of checkLessonLoad(lesson, ped)) warn(where, w);
      const integration = /^Integração/.test(lesson.title);
      if (integration && (lesson.vocabulary.length < 4 || lesson.vocabulary.length > 8)) warn(where, `lição de integração: 4 a 8 vocábulos (tem ${lesson.vocabulary.length})`);
      if (lesson.exercises.length < 10 || lesson.exercises.length > 14) err(where, `10 a 14 exercícios por lição (tem ${lesson.exercises.length})`);
      const quiz = lesson.exercises.filter((e) => !e.use || e.use.includes('quiz')).length;
      if (quiz < 8) err(where, `pelo menos 8 exercícios no banco do Desafio (use "quiz"); tem ${quiz}`);
      quizCount += quiz;
      vocabCount += lesson.vocabulary.length;
      if (!lesson.situations.length) err(where, 'lição sem diálogo (Situações)');
      if (integration && !lesson.situations.some((s) => s.lines.length >= 8 && s.lines.length <= 14)) err(where, 'lição de integração precisa de um diálogo longo (8 a 14 falas)');

      /* ── léxico: formas ensinadas nesta lição ── */
      const corpus: string[] = [];
      const sentById = new Map([...lesson.sentences, ...lesson.situations.flatMap((s) => s.lines)].map((s) => [s.id, s]));
      lesson.grammar.forEach((g) => g.blocks.forEach((b) => {
        if (b.type === 'text' || b.type === 'callout') corpus.push(b.md);
        if (b.type === 'table') corpus.push(...b.headers, ...b.rows.flat());
        if (b.type === 'pattern') corpus.push(b.label ?? '', ...b.slots.map((s) => s.text));
        if (b.type === 'example') corpus.push(sentById.get(b.sentenceId)?.target ?? '');
      }));
      lesson.vocabulary.forEach((v) => corpus.push(v.term, v.note ?? ''));
      const corpusTokens = new Set(tokens(corpus.join(' \n ')));
      for (const f of lexFile.lessons[lesson.id] ?? []) {
        if (!corpusTokens.has(nfc(f).toLowerCase())) err(`${where} léxico`, `forma declarada "${f}" não aparece na Gramática nem nas notas da lição (não foi ensinada)`);
        addAllowed(f);
      }
      if ((lexFile.lessons[lesson.id] ?? []).includes('eñe')) lex.alphabet = true;
      for (const [cls, from] of Object.entries(lexFile.conjugation ?? {})) {
        if (lesson.id === from) {
          conjActive.add(cls);
          verbs.forEach(conjugateVerb);
        }
      }
      if (lesson.id === lexFile.irAFrom) lex.irA = true;
      if (lesson.id === lexFile.objFrom) lex.obj = true;
      if (lesson.id === lexFile.pluralFrom) {
        lex.plural = true;
        inflectable.forEach((w) => pluralize(w).forEach(addAllowed));
      }

      /* ── vocabulário ── */
      let hasTrack = false;
      for (const v of lesson.vocabulary) {
        const w = `${where} ${v.id}`;
        checkPt(v.meaning, `${w}.meaning`);
        checkPt(v.note, `${w}.note`, { allowX: true });
        if (vocabIds.has(v.id)) err(w, `id de vocábulo repetido no Nível (já em ${vocabIds.get(v.id)})`);
        vocabIds.set(v.id, lesson.id);
        const key = normText(v.term);
        if (vocabTerms.has(key)) err(w, `vocábulo repetido no Nível: "${v.term}" (já em ${vocabTerms.get(key)})`);
        vocabTerms.set(key, lesson.id);
        const reg = registryById.get(v.id);
        if (!reg) err(w, 'vocábulo fora do registro global (_producao/registro-a1.json)');
        else {
          seenRegistry.add(v.id);
          if (reg.term !== v.term || reg.lesson !== lesson.id) err(w, 'registro global difere da lição (termo ou lição)');
          if (!BASES.includes(reg.basis)) err(w, `base do registro inválida: "${reg.basis}"`);
        }
        const forms: string[] = reg?.forms ?? [];
        checkIpa(v.transliteration, w, v.term);
        if (!v.pos) err(w, 'vocábulo sem classe gramatical (pos)');
        const variants = v.term.split(',').map((x) => x.trim());
        const pos = v.pos ?? '';
        if (pos.startsWith('subst.') && !pos.startsWith('subst. próprio') && !pos.includes('(sem artigo)')) {
          variants.forEach((x) => !/^(el|la|los|las) /.test(x) && err(w, `substantivo com artigo no termo (decisão 7): "${x}"`));
          const stem = variants[0].replace(/^(el|la|los|las) /, '');
          if (variants.length === 1 && /^(los|las) /.test(variants[0]) && !stem.includes(' ')) PLURAL_TERMS.add(nfc(stem).toLowerCase());
          if (pos === 'subst. m.' && variants.length === 1) {
            if (!/^(el|los) /.test(variants[0])) err(w, `pos "subst. m." com artigo feminino: "${v.term}"`);
            if (!stem.includes(' ')) genders.set(stem, 'm');
          } else if (pos === 'subst. f.' && variants.length === 1) {
            if (!/^(la|las) /.test(variants[0]) && !EL_FEM.has(stem)) err(w, `pos "subst. f." com artigo masculino: "${v.term}"`);
            if (!stem.includes(' ')) genders.set(stem, 'f');
          } else if (pos !== 'subst.') err(w, `pos de substantivo: "subst. m.", "subst. f." ou "subst." (com as duas formas): "${pos}"`);
        }
        if (pos === 'adj.' && /o$/.test(variants[0]) && !(variants.length === 2 && /a$/.test(variants[1]))) {
          err(w, `adjetivo nas duas formas (decisão 7, ex.: rubio, rubia): "${v.term}"`);
        }
        // termo e formas entram no léxico (sem a marca de irregularidade entre parênteses)
        const marked = pos === 'verbo' ? parseMark(v.term) : null;
        tokens(marked ? marked.inf : v.term).forEach(addAllowed);
        forms.forEach((f) => tokens(f).forEach(addAllowed));
        const stems = (pos.startsWith('subst.') && !pos.startsWith('subst. próprio') && !pos.includes('(sem artigo)')) || pos === 'adj.'
          ? variants.map((x) => nfc(x.replace(/^(el|la|los|las) /, '')).toLowerCase()) : [];
        inflectable.push(...stems);
        if (lex.plural) stems.forEach((w) => pluralize(w).forEach(addAllowed));
        let paradigm: string[] = [];
        if (pos === 'verbo' && !v.term.includes('(')) {
          const raw = nfc(v.term).toLowerCase();
          const reflexive = raw.endsWith('se');
          const verb = { inf: reflexive ? raw.slice(0, -2) : raw, reflexive };
          verbs.push(verb);
          conjugateVerb(verb);
          addInfinitive(verb.inf, reflexive);
          if (reflexive) addAllowed(verb.inf);
        } else if (pos === 'verbo' && v.term.includes('(')) {
          if (!marked || marked.bad) err(w, `marca de irregularidade inválida em "${v.term}" (use e>ie, o>ue, u>ue, e>i, yo + forma, irregular, impessoal, 3ª pessoa; separadas por ;)`);
          else {
            const raw = nfc(marked.inf).toLowerCase();
            const reflexive = raw.endsWith('se') && raw !== 'ser';
            const inf = reflexive ? raw.slice(0, -2) : raw;
            const forms = irregularPresent(inf, marked.mark);
            if (!forms) err(w, `não foi possível conjugar "${v.term}" pela marca`);
            else {
              const used = (p: number) => !marked.mark.persons || marked.mark.persons.includes(p);
              paradigm = forms.filter((_, p) => used(p));
              const regular = inf === 'ir' ? [] : regularForms(inf);
              const declared = new Set((lexFile.lessons[lesson.id] ?? []).map((f) => nfc(f).toLowerCase()));
              forms.forEach((f, p) => {
                if (!used(p)) return; // impessoal / 3ª pessoa: as outras formas não entram no léxico
                addAllowed(f);
                addPerson(f, p);
                if (reflexive) lex.reflexive.add(f);
                if (!regular.includes(f) && !declared.has(f)) err(`${w} léxico`, `forma irregular "${f}" de ${raw} não declarada no léxico da lição (FORMS)`);
                if (regular[p] && regular[p] !== f && !forms.includes(regular[p])) lex.regularized.set(regular[p], f);
              });
              addInfinitive(inf, reflexive);
              addAllowed(inf);
              if (reflexive) ['me', 'te', 'se', 'nos', 'os'].forEach((p) => addAllowed(inf + p));
              const irregular = forms.filter((f, p) => used(p) && !regular.includes(f));
              const onlyPersons = !!marked.mark.persons && !marked.mark.change && !marked.mark.yo && !marked.mark.irregular;
              if (!irregular.length && !onlyPersons) err(w, `"${v.term}" tem marca de irregular, mas conjuga como regular`);
            }
          }
        }
        const bucket = pos === 'adj.' ? lex.adjs : pos.startsWith('subst.') && !pos.startsWith('subst. próprio') ? lex.nouns : null;
        if (bucket) [...stems, ...stems.flatMap(pluralize), ...forms.map((f) => nfc(f).toLowerCase())].forEach((w) => bucket.add(w));
        // frase de exemplo com o termo
        if (!v.exampleSentenceIds?.length) err(w, 'vocábulo sem frase de exemplo (exampleSentenceIds)');
        const verbInf = pos === 'verbo' ? nfc(v.term).toLowerCase().replace(/se$/, '') : '';
        const candidates = [...variants.map((x) => x.replace(/^(el|la|los|las) /, '')), ...forms,
          ...(lex.plural ? stems.flatMap(pluralize) : []),
          ...(verbInf && !marked && conjActive.has(verbInf.slice(-2)) ? conjugate(verbInf).map((c) => c.form) : []),
          ...paradigm, ...(marked ? [nfc(marked.inf).toLowerCase().replace(/se$/, '')] : [])];
        for (const sid of v.exampleSentenceIds ?? []) {
          const s = sentById.get(sid);
          if (s && !candidates.some((c) => hasWords(s.target, c) || hasWords(s.audio?.ttsText ?? '', c))) err(w, `a frase de exemplo ${sid} não contém o termo (nem no texto nem na leitura do áudio): "${s.target}"`);
        }
        const tags = v.tags ?? [];
        if (tags.some((t) => TRACK_TAGS.includes(t))) {
          hasTrack = true;
          if (!v.note?.includes('≠')) err(w, 'item da trilha Falsos Amigos: a nota precisa do contraste "≠ português"');
        }
      }
      if (hasTrack) trackLessons.push(lesson.id);

      /* ── frases e falas ── */
      const allLines = [
        ...lesson.sentences.map((s) => ({ s, where: `${where} ${s.id}` })),
        ...lesson.situations.flatMap((sit) => sit.lines.map((l) => ({ s: l, where: `${where} ${sit.id}/${l.id}` }))),
      ];
      for (const { s, where: w } of allLines) {
        checkSentenceFormat(s, w);
        checkPriceTts(s, w, lex, genders);
        checkSpanish(s.target, w, lex, genders);
        checkPt(s.translation, `${w}.translation`);
        checkPt(s.literal, `${w}.literal`);
        checkPt(s.note, `${w}.note`, { allowX: true });
      }
      for (const sit of lesson.situations) {
        const w = `${where} ${sit.id}`;
        checkPt(sit.title, `${w}.title`);
        checkPt(sit.context, `${w}.context`);
        if (sit.lines.length < 2 && sit.speakers.length > 1) err(w, 'diálogo com menos de 2 falas');
        for (const sp of sit.speakers) {
          const c = CAST[sp.id];
          if (!c) err(w, `personagem fora do elenco fixo: "${sp.id}"`);
          else if (c.name !== sp.name || c.voice !== sp.voice) err(w, `personagem ${sp.id}: nome/voz devem ser ${c.name}/${c.voice}`);
        }
      }

      /* ── Anki ── */
      const auto = lesson.flashcards?.auto;
      if (!auto || auto.situations !== false || auto.vocabulary !== true || auto.characters !== false || !Array.isArray(auto.sentences) || lesson.flashcards?.custom?.length) {
        err(`${where} flashcards`, 'use flashcards.auto { sentences: [lista explícita], situations: false, vocabulary: true, characters: false }, sem custom');
      } else {
        const listed = new Set(auto.sentences);
        for (const sid of auto.sentences) {
          const s = sentById.get(sid);
          if (!s) continue;
          if (!cardEligible(s.target)) err(`${where} flashcards`, `${sid} na lista do Anki precisa de 3+ palavras e . ? ! no fim: "${s.target}"`);
          const k = normText(s.target);
          if (cardTexts.has(k)) err(`${where} flashcards`, `${sid} repete um cartão do Nível (${cardTexts.get(k)}): "${s.target}"`);
          cardTexts.set(k, `${lesson.id}/${sid}`);
        }
        for (const { s } of allLines) {
          if (cardEligible(s.target) && !listed.has(s.id) && !cardTexts.has(normText(s.target))) {
            err(`${where} flashcards`, `${s.id} tem 3+ palavras e não virou cartão (nem antes no Nível): "${s.target}"`);
          }
        }
      }
      for (const v of lesson.vocabulary) {
        if ((v.tags ?? []).some((t) => TRACK_TAGS.includes(t))) {
          const ok = (v.exampleSentenceIds ?? []).some((sid) => {
            const s = sentById.get(sid);
            return s && cardTexts.has(normText(s.target));
          });
          if (!ok) err(`${where} ${v.id}`, 'a frase de contexto do item da trilha precisa virar cartão em Espanhol::Frases');
        }
      }

      /* ── exercícios ── */
      for (const e of lesson.exercises) checkExerciseEs(e, lesson, sentById, `${where} ${e.id}`, lex, genders);
    }
    if (kind === 'study' && topic.lessons.length) {
      const need = 3 * (topic.challenge?.questionCount ?? 20);
      const bank = quizCount + 3 * vocabCount;
      if (bank < need) err(topic.id, `banco do Desafio com ${bank} questões (mínimo ${need})`);
    }
  }
  for (const id of lexLessons) err('_producao/lexico-a1.json', `lição "${id}" no léxico, mas fora do manifesto`);
  checkProgressionExam(basico.exam, lessonsById, registry, lex, genders);
  checkMockExams(manifest, lessonsById, lex, genders);
  for (const r of registry) if (!seenRegistry.has(r.id)) err('_producao/registro-a1.json', `item "${r.id}" sem lição correspondente`);

  // trilha: trecho A1 com a contagem exata (24 falsos amigos + 6 expressões) quando os 9 Tópicos de estudo existem
  const trackCount: Record<string, number> = { 'falso-amigo': 0, expresion: 0 };
  for (const r of registry) for (const tag of TRACK_TAGS) if ((r.tags ?? []).includes(tag)) trackCount[tag]++;
  const studyTopics = basico.topics.filter((t) => (t.kind ?? 'study') === 'study');
  const complete = studyTopics.length === 9 && studyTopics.every((t) => t.lessons.length > 0);
  for (const [tag, n] of Object.entries(TRACK_A1)) {
    if (trackCount[tag] > n) err('trilha falsos-amigos', `trecho A1 com ${trackCount[tag]} itens "${tag}" (o máximo é ${n})`);
    if (complete && trackCount[tag] !== n) err('trilha falsos-amigos', `trecho A1 fechado: ${n} itens "${tag}" esperados, tem ${trackCount[tag]} (total 30 = 24 falsos amigos + 6 expressões)`);
  }
  const track = manifest.tracks?.find((t) => t.id === TRACK_ID);
  if (!track) err('manifesto.tracks', `trilha "${TRACK_ID}" ausente`);
  else if (!deepEqual(track.lessonIds, trackLessons)) {
    err('manifesto.tracks', `trilha ${TRACK_ID} incoerente: esperado [${trackLessons.join(', ')}], tem [${track.lessonIds.join(', ')}]`);
  }
}

/* ═══════════════ T10: o guia final com os marcos reais e os números oficiais do DELE A1 ═══════════════ */
function checkFinalGuide(lesson: LessonT, where: string, m: Record<string, number>) {
  const text = lesson.grammar.flatMap((g) => g.blocks.map((b) => ('md' in b ? b.md : b.type === 'table' ? b.rows.flat().join(' ') : ''))).join('\n');
  if (/⟪|⟫/.test(text)) err(where, 'marcador do guia sem valor (o build preenche ⟪…⟫ com os números das lições)');
  const expect: [string, string][] = [
    [`${m.licoes} lições`, 'lições de estudo'], [`${m.topicos} Tópicos`, 'Tópicos de estudo'], [`${m.vocab} vocábulos`, 'vocábulos do registro'],
    [`${m.gramatica} pontos de gramática`, 'pontos de gramática'], [`${m.frases} cartões de frases`, 'cartões em Espanhol::Frases'],
    [`${m.dialogos} diálogos e textos`, 'diálogos e textos'], [`${m.falas} falas`, 'falas'],
    [`${m.trilha} itens da trilha`, 'itens da trilha'], [`${m.falsos} falsos amigos`, 'falsos amigos'], [`${m.expressoes} expressões`, 'expressões'],
  ];
  for (const [phrase, label] of expect) if (!text.includes(phrase)) err(where, `marco do A1 diferente das lições (${label}: esperado "${phrase}")`);
  // números oficiais do DELE A1 (Especificaciones DELE A1 2020, Instituto Cervantes)
  for (const fact of ['15 a 25 palavras', '30 a 40 palavras', '25 min, 2 tarefas', '3 tarefas']) {
    if (!text.includes(fact)) err(where, `roteiro de autoavaliação sem o dado oficial do DELE A1: "${fact}"`);
  }
  if (lesson.exercises.length !== 3) err(where, `guia final: 3 exercícios de fixação (tem ${lesson.exercises.length})`);
}

/* ═══════════════ Exame de Progressão (basico-exame): banco materializado de T1–T9 + textos e diálogos próprios ═══════════════ */
const EXAM_ENTRY = { id: 'basico-exame', title: 'Exame de Progressão — Nível Básico (A1)', file: 'exams/progression/basico.json', timeLimitSec: 3600, passPercent: 60, xp: 100, access: 'free' };
const EXAM_SECTIONS = [
  { id: 'vocabulario', title: 'Vocabulario', skill: 'vocabulary', timeLimitSec: 900, draw: 20, maxScore: 30, minScore: 12 },
  { id: 'gramatica-lectura', title: 'Gramática y Lectura', skill: 'grammar', timeLimitSec: 1500, draw: 20, maxScore: 40, minScore: 16 },
  { id: 'comprension-auditiva', title: 'Comprensión Auditiva', skill: 'listening', timeLimitSec: 1200, draw: 15, maxScore: 30, minScore: 12 },
];
const OWN_READING = 6;
const OWN_LISTENING = 8;
/** Seção do Exame para um exercício de lição (mesma regra do build). */
function examSectionOf(ex: ExerciseT): string | null {
  if (!(ex.use ?? ['practice', 'quiz']).includes('quiz')) return null;
  if (ex.type === 'listening') return ex.mode === 'choose_text' ? 'comprension-auditiva' : null;
  if (ex.skill === 'vocabulary') return 'vocabulario';
  if (ex.skill === 'grammar' || ex.skill === 'reading') return 'gramatica-lectura';
  return null;
}
/** Forma nuclear (cognato idêntico): primeira forma, sem artigo, acento e pontuação. */
function core(text: string, pt = false): string {
  let t = stripAccents(nfc(text).split(/[,;(]/)[0].toLowerCase()).replace(/[¿?¡!.]/g, '').trim();
  t = t.replace(pt ? /^(o|a|os|as) / : /^(el|la|los|las) /, '');
  return t.trim();
}
const CAST_NAMES = new Set(Object.values(CAST).map((c) => c.name));

function checkProgressionExam(entry: ManifestT['series'][number]['exam'], lessons: Map<string, LessonT>, registry: any[], lex: Lex, genders: NounGender) {
  const W = 'basico-exame';
  if (!entry) return err('manifesto', 'series[basico].exam ausente (Exame de Progressão)');
  if (!deepEqual(entry, EXAM_ENTRY)) err(`${W} manifesto`, `entrada do Exame difere do aprovado: ${JSON.stringify(EXAM_ENTRY)}`);
  checkPt(entry.title, `${W} title`);
  const file = path.join(CONTENT, entry.file);
  if (!fs.existsSync(file)) return err(W, `arquivo do Exame não existe: ${entry.file}`);
  const parsed = Exam.safeParse(readJson(file));
  if (!parsed.success) {
    for (const i of parsed.error.issues) err(`${W} ${i.path.join('.')}`, i.message);
    return;
  }
  const exam: ExamT = parsed.data;
  if (exam.id !== entry.id || exam.title !== entry.title || exam.timeLimitSec !== entry.timeLimitSec || exam.passPercent !== entry.passPercent) err(W, 'id, título, tempo ou aprovação diferem da entrada do manifesto');
  if (exam.kind !== 'progression' || exam.seriesId !== 'basico' || exam.proficiencyLevel !== 'A1') err(W, 'kind "progression", seriesId "basico" e proficiencyLevel "A1"');
  if (!deepEqual(exam.scoring, { scaleMax: 100, passScore: 60 })) err(W, 'pontuação: escala 100, aprovação 60');
  if (exam.scoreGroups) err(W, 'o Exame do espanhol usa o mínimo de cada seção (sem scoreGroups)');
  checkPt(exam.title, `${W} title`);
  checkPt(exam.instructions, `${W} instructions`);
  // seções
  if (exam.sections.length !== EXAM_SECTIONS.length) err(W, `3 seções (Vocabulario, Gramática y Lectura, Comprensión Auditiva); tem ${exam.sections.length}`);
  EXAM_SECTIONS.forEach((want, i) => {
    const s = exam.sections[i];
    if (!s) return;
    const got = { id: s.id, title: s.title, skill: s.skill, timeLimitSec: s.timeLimitSec, draw: s.draw, maxScore: s.maxScore, minScore: s.minScore };
    if (!deepEqual(got, want)) err(`${W} ${s.id}`, `seção difere do aprovado: ${JSON.stringify(want)} (tem ${JSON.stringify(got)})`);
    if (s.weight !== want.maxScore) err(`${W} ${s.id}`, 'peso da seção = pontuação máxima');
    if (s.fromLessons) err(`${W} ${s.id}`, 'banco materializado: use exerciseIds + draw (sem fromLessons)');
    if (s.shuffle !== true) err(`${W} ${s.id}`, 'shuffle: true (sorteio novo a cada tentativa)');
    const pool = s.exerciseIds?.length ?? 0;
    if (pool < 3 * want.draw) err(`${W} ${s.id}`, `banco com ${pool} questões (mínimo ${3 * want.draw}, 3 × o sorteio)`);
  });
  const sumTime = exam.sections.reduce((n, s) => n + (s.timeLimitSec ?? 0), 0);
  if (sumTime !== exam.timeLimitSec) err(W, `tempo total (${exam.timeLimitSec}s) ≠ soma das seções (${sumTime}s)`);
  if (exam.sections.reduce((n, s) => n + (s.maxScore ?? 0), 0) !== 100) err(W, 'a soma das pontuações máximas deve ser 100');
  // cada questão em exatamente uma seção, na seção certa
  const owner = new Map<string, string>();
  for (const s of exam.sections) for (const id of s.exerciseIds ?? []) {
    if (owner.has(id)) err(W, `questão ${id} em duas seções (${owner.get(id)} e ${s.id})`);
    owner.set(id, s.id);
  }
  const sentById = new Map((exam.sentences ?? []).map((s) => [s.id, s]));
  const fakeLesson = { id: W } as unknown as LessonT;
  const copied = new Set<string>();
  const passages = new Set<string>();
  const dialogues = new Set<string>();
  const lessonPassages = new Set([...lessons.values()].flatMap((l) => l.exercises.flatMap((e) => (e.type === 'multiple_choice' && e.passage ? [normText(e.passage)] : []))));
  const vocabById = new Map([...lessons.values()].flatMap((l) => l.vocabulary.map((v) => [v.id, v] as const)));
  let vg = 0;
  for (const e of exam.exercises) {
    const w = `${W} ${e.id}`;
    const sec = owner.get(e.id);
    if (!sec) { err(w, 'questão fora de todas as seções'); continue; }
    if (exerciseHasFigure(e)) err(w, 'o Exame de Progressão é só texto + áudio (sem figuras)');
    if (e.use && !e.use.includes('quiz')) err(w, 'questão do Exame com use "quiz"');
    if (e.type === 'listening' && e.maxPlays !== 2) err(w, 'escuta do Exame: maxPlays 2');
    const m = /^t(\d+)l(\d+)-(.+)$/.exec(e.id);
    if (m) {
      // cópia de uma questão de lição: idêntica à original
      const src = lessons.get(`basico-t${m[1]}-l${m[2]}`);
      const orig = src?.exercises.find((x) => x.id === m[3]);
      if (!src || !orig) { err(w, 'questão copiada de uma lição que não existe'); continue; }
      copied.add(`${src.id}/${orig.id}`);
      const tag = `t${m[1]}l${m[2]}-`;
      const copy: any = { ...e, id: orig.id };
      if (copy.sentenceId) copy.sentenceId = String(copy.sentenceId).replace(tag, '');
      if (orig.type === 'listening') delete copy.maxPlays;
      if (!deepEqual(normKeys(copy), normKeys(orig))) err(w, `cópia diferente da questão original (${src.id} ${orig.id})`);
      if (examSectionOf(orig) !== sec) err(w, `questão na seção errada (${sec}; esperado ${examSectionOf(orig)})`);
      if ('sentenceId' in e && e.sentenceId) {
        const s = sentById.get(e.sentenceId);
        const os = [...src.sentences, ...src.situations.flatMap((x) => x.lines)].find((x) => x.id === e.sentenceId!.replace(tag, ''));
        if (!s || !os || s.target !== os.target || s.translation !== os.translation || !deepEqual(s.audio, os.audio)) err(w, 'frase copiada diferente da frase da lição');
      }
      continue;
    }
    const g = /^vg-(.+)$/.exec(e.id);
    if (g) {
      vg++;
      const v = vocabById.get(`v-${g[1]}`);
      if (!v || e.type !== 'multiple_choice') { err(w, 'questão de significado sem vocábulo de origem'); continue; }
      if (sec !== 'vocabulario' || e.skill !== 'vocabulary') err(w, 'questão de significado vai na seção Vocabulario');
      if (e.question !== v.term.replace(/\s*\(.*\)$/, '')) err(w, `a pergunta deve ser o termo "${v.term}"`);
      if (e.correct.length !== 1 || e.options[e.correct[0]] !== v.meaning) err(w, 'a resposta certa deve ser o significado do vocábulo');
      if (core(v.term) === core(v.meaning, true)) err(w, `cognato idêntico ("${v.term}" = "${v.meaning}"): fica fora das questões de significado`);
      if (e.options.length !== 4) err(w, 'questão de significado: 4 alternativas');
      const cores = e.options.map((o) => core(o, true));
      if (new Set(cores).size !== cores.length) err(w, 'alternativas com o mesmo sentido');
      if (new Set(e.options).size !== e.options.length) err(w, 'alternativas repetidas');
      checkSpanish(e.question, `${w}.question`, lex, genders);
      e.options.forEach((o) => checkPt(o, `${w}.options`));
      checkPt(e.prompt, `${w}.prompt`);
      continue;
    }
    const r = /^ex-(r\d+)-q\d+$/.exec(e.id);
    if (r && e.type === 'multiple_choice') {
      if (sec !== 'gramatica-lectura' || e.skill !== 'reading') err(w, 'texto próprio vai na seção Gramática y Lectura (skill reading)');
      if (!e.passage) { err(w, 'questão de leitura sem texto'); continue; }
      const key = normText(e.passage);
      if (lessonPassages.has(key)) err(w, 'texto de leitura repetido de uma lição (o Exame usa textos próprios)');
      if (!passages.has(key)) checkSpanish(e.passage, `${w}.passage`, lex, genders);
      passages.add(key);
      if (!/^¿/.test(e.question)) err(w, `pergunta da leitura em espanhol, com ¿…?: "${e.question}"`);
      checkSpanish(e.question, `${w}.question`, lex, genders);
      e.correct.forEach((c) => checkSpanish(e.options[c], `${w}.options[${c}]`, lex, genders));
      if (new Set(e.options).size !== e.options.length) err(w, 'alternativas repetidas');
      checkPt(e.prompt, `${w}.prompt`);
      continue;
    }
    const a = /^ex-(a\d+)-q\d+$/.exec(e.id);
    if (a && e.type === 'listening') {
      if (sec !== 'comprension-auditiva') err(w, 'diálogo próprio vai na seção Comprensión Auditiva');
      if (!e.question || !/^¿/.test(e.question)) err(w, 'diálogo do Exame: pergunta em espanhol, com ¿…? (question)');
      const s = sentById.get(e.sentenceId);
      if (!s) continue;
      if (!dialogues.has(s.id)) {
        dialogues.add(s.id);
        const sw = `${W} ${s.id}`;
        checkSentenceFormat(s, sw);
        checkPt(s.translation, `${sw}.translation`);
        const turns = [...s.target.matchAll(/(?:^|\s)(\p{Lu}\p{L}+):\s+(.+?)(?=\s+\p{Lu}\p{L}+:\s|$)/gu)];
        if (turns.length < 6) err(sw, `diálogo longo: pelo menos 6 falas (tem ${turns.length})`);
        const who = new Set(turns.map((t) => t[1]));
        for (const n of who) if (!CAST_NAMES.has(n)) err(sw, `personagem fora do elenco fixo: "${n}"`);
        if (who.size < 2) err(sw, 'diálogo com pelo menos 2 personagens');
        const ptTurns = [...s.translation.matchAll(/(?:^|\s)(\p{Lu}\p{L}+):\s/gu)].map((t) => t[1]);
        if (!deepEqual(ptTurns, turns.map((t) => t[1]))) err(sw, 'a tradução do diálogo traduz fala a fala, com os mesmos nomes, na mesma ordem');
        const tts = turns.map((t) => t[2]).join(' ');
        if (s.audio?.ttsText !== tts) err(sw, 'o ttsText do diálogo lê só as falas, sem os nomes de quem fala');
        turns.forEach((t) => checkSpanish(t[2], sw, lex, genders));
      }
      checkExerciseEs(e, fakeLesson, sentById, w, lex, genders);
      continue;
    }
    err(w, 'id fora do padrão do Exame (tNlM-…, vg-…, ex-rN-qN, ex-aN-qN)');
  }
  // banco materializado completo: toda questão elegível de T1–T9 está no Exame
  for (const l of lessons.values()) for (const ex of l.exercises) {
    if (examSectionOf(ex) && !copied.has(`${l.id}/${ex.id}`)) err(W, `questão ${l.id} ${ex.id} (quiz) fica fora do banco do Exame`);
  }
  const eligibleVg = [...vocabById.values()].filter((v) => core(v.term) !== core(v.meaning, true)).length;
  if (vg !== eligibleVg) err(W, `questões de significado: ${vg} (esperado ${eligibleVg}, um por vocábulo que não é cognato idêntico)`);
  if (passages.size !== OWN_READING) err(W, `${OWN_READING} textos curtos próprios de leitura (tem ${passages.size})`);
  if (dialogues.size !== OWN_LISTENING) err(W, `${OWN_LISTENING} diálogos longos próprios de escuta (tem ${dialogues.size})`);
  for (const s of exam.sentences ?? []) if (![...exam.exercises].some((e) => 'sentenceId' in e && e.sentenceId === s.id)) err(`${W} ${s.id}`, 'frase do Exame sem questão');
}

/* ═══════════════ Simulados no formato do DELE A1 (dele-a1-1, dele-a1-2) ═══════════════
 * Formato oficial (Especificaciones DELE A1 2020 e Modelo 0 v2020, Instituto Cervantes): só as provas de compreensão,
 * prova fixa na ordem oficial, 25 + 25 itens, 45 + 25 min, aprovação 30/50 e 15 em cada prova, escuta 2 vezes.
 */
const MOCKS = [{ id: 'dele-a1-1', n: 1 }, { id: 'dele-a1-2', n: 2 }];
const mockEntry = (id: string, n: number) => ({ id, title: `Simulado no formato do DELE A1 #${n}`, file: `exams/mock/${id}.json`, proficiencyLevel: 'A1', timeLimitSec: 4200, access: 'free' });
const MOCK_SECTIONS = [
  { id: 'comprension-lectura', title: 'Comprensión de lectura', skill: 'reading', timeLimitSec: 2700, weight: 25, maxScore: 25, minScore: 15 },
  { id: 'comprension-auditiva', title: 'Comprensión auditiva', skill: 'listening', timeLimitSec: 1500, weight: 25, maxScore: 25, minScore: 15 },
];
/** Tarefas oficiais: prefixo do id, seção, número de itens e número do primeiro item. */
const MOCK_TASKS = [
  { t: 'l1', sec: 0, items: 5, from: 1 }, { t: 'l2', sec: 0, items: 6, from: 6 }, { t: 'l3', sec: 0, items: 6, from: 12 }, { t: 'l4', sec: 0, items: 8, from: 18 },
  { t: 'a1', sec: 1, items: 5, from: 1 }, { t: 'a2', sec: 1, items: 5, from: 6 }, { t: 'a3', sec: 1, items: 8, from: 11 }, { t: 'a4', sec: 1, items: 7, from: 19 },
];
/** Extensão dos textos (palavras), pelas Especificaciones DELE A1 2020. */
const MOCK_WORDS: Record<string, [number, number]> = {
  'Leitura T1 (texto epistolar)': [150, 175], 'Leitura T2 (texto curto)': [20, 30], 'Leitura T3 (anúncio)': [20, 30], 'Leitura T3 (enunciado da pessoa)': [10, 25],
  'Leitura T4 (texto)': [175, 210], 'Audição T1 (diálogo)': [30, 40], 'Audição T2 (mensagem)': [15, 30], 'Audição T3 (enunciado do monólogo)': [15, 25], 'Audição T4 (conversa)': [160, 185],
};
const MOCK_FIGURES = 26; // 3 na Leitura T1 + 15 na Audição T1 + 8 na Audição T2
const LETTERS = 'ABCDEFGHIJK'.split('');
const MEDIA_FORBIDDEN = /\.(png|jpe?g|gif|webp|bmp|tiff?|mp4|webm|mov|avi|mkv)$/i;
const words = (t: string) => t.split(/\s+/).filter((w) => /[\p{L}\d]/u.test(w)).length;
function checkWords(text: string, kind: string, where: string) {
  const [lo, hi] = MOCK_WORDS[kind];
  const n = words(text);
  if (n < lo || n > hi) err(where, `extensão fora do formato oficial: ${kind} com ${n} palavras (${lo} a ${hi})`);
}
/** Pedaços de texto para a checagem de ineditismo (perguntas, textos e falas; as alternativas de resposta ficam de fora): frases de 4+ palavras, sem o nome de quem fala. */
function pieces(text: string): string[] {
  return text.split(/\n+|(?<=[.!?…:])\s+/u).map((p) => p.replace(/^\p{Lu}\p{L}+:\s+/u, '').replace(/^[A-K]\.\s+/, ''))
    .map(normText).filter((p) => p.split(' ').length >= 4);
}
const DIALOGUE_TURN = /(?:^|\s)(\p{Lu}\p{L}+):\s+(.+?)(?=\s+\p{Lu}\p{L}+:\s|$)/gu;

/** Figura SVG dos Simulados: as mesmas regras do content:validate (seção 12 do ARQUITETURA-CORE.md). */
function checkSvgFigure(file: string, where: string) {
  const buf = fs.readFileSync(file);
  const s = buf.toString('utf8');
  if (buf.length > 8192) err(where, `figura com ${buf.length} bytes (máximo 8 KB; meta até 5 KB)`);
  else if (buf.length > 5120) warn(where, `figura com ${buf.length} bytes (meta até 5 KB)`);
  if (!/^<svg\b[^>]*\sviewBox="[^"]+"/.test(s.trim())) err(where, 'SVG sem viewBox no elemento raiz');
  if (/<image\b|data:|base64/i.test(s)) err(where, 'bitmap embutido (<image>, data:) não é permitido');
  if (/@font-face|<font\b/i.test(s)) err(where, 'fonte embutida não é permitida');
  if (/<script\b|\son[a-z]+\s*=/i.test(s)) err(where, 'script ou evento no SVG');
  if (/(?:href|src)\s*=\s*"(?:https?:)?\/\//i.test(s) || /url\(\s*['"]?(?:https?:)?\/\//i.test(s)) err(where, 'recurso externo no SVG');
  if (/<foreignObject\b/i.test(s)) err(where, 'foreignObject não é permitido');
  const allowed = new Set(['currentcolor', 'none', 'var(--fig-accent)', 'var(--fig-muted)']);
  for (const m of s.matchAll(/(?<![\w-])(fill|stroke|stop-color|color)\s*(?:=\s*"([^"]*)"|:\s*([^;"]+))/gi)) {
    const v = (m[2] ?? m[3]).trim().toLowerCase();
    if (allowed.has(v)) continue;
    if (/^(white|#fff|#ffffff|rgb\(\s*255\s*,\s*255\s*,\s*255\s*\))$/.test(v)) err(where, `fundo ou cor branca fixa (${m[1]}: ${v}): no Dark Mode o SVG usa currentColor e as variáveis do tema`);
    else warn(where, `cor fixa (${m[1]}: ${v}): use currentColor, var(--fig-accent) ou var(--fig-muted)`);
  }
  if (!/currentColor/.test(s)) warn(where, 'SVG sem currentColor (o traço precisa herdar a cor do tema)');
}

function checkMockExams(manifest: ManifestT, lessons: Map<string, LessonT>, lex: Lex, genders: NounGender) {
  const expected = MOCKS.map((m) => mockEntry(m.id, m.n));
  if (!deepEqual(manifest.mockExams ?? [], expected)) err('manifesto.mockExams', `Simulados no formato do DELE A1 diferentes do aprovado: ${JSON.stringify(expected)}`);
  const file = readJson(path.join(PROD, 'mock-entries-es.json'));
  if (!deepEqual(file, manifest.mockExams ?? [])) err('_producao/mock-entries-es.json', 'difere de mockExams do manifesto');
  const mockDir = path.join(CONTENT, 'exams/mock');
  const figDir = path.join(mockDir, 'figures');
  if (fs.existsSync(mockDir)) {
    for (const f of fs.readdirSync(mockDir)) {
      if (f === 'figures') continue;
      if (!expected.some((e) => e.file === `exams/mock/${f}`)) err(`exams/mock/${f}`, 'arquivo de Simulado fora do manifesto');
    }
  }
  // ineditismo: frases de 4+ palavras das lições e do Exame de Progressão
  const known = new Map<string, string>();
  const add = (t: string | undefined, origin: string) => t && pieces(t).forEach((p) => known.has(p) || known.set(p, origin));
  for (const l of lessons.values()) {
    for (const s of [...l.sentences, ...l.situations.flatMap((x) => x.lines)]) add(s.target, l.id);
    for (const e of l.exercises) {
      if (e.type === 'multiple_choice') [e.passage, e.question].forEach((t) => add(t, l.id));
      if (e.type === 'listening') add(e.question, l.id);
      if (e.type === 'fill_blank') add(e.text.replace(/\[\[[^\]]+\]\]/g, ''), l.id);
    }
  }
  const prog = readJson<any>(path.join(CONTENT, EXAM_ENTRY.file));
  for (const s of prog?.sentences ?? []) add(s.target, 'basico-exame');
  for (const e of prog?.exercises ?? []) [e.passage, e.question].forEach((t: string) => add(t, 'basico-exame'));
  const fromMocks = new Map<string, string>();
  const referenced = new Set<string>();

  for (const { id, n } of MOCKS) {
    const W = id;
    const entry = expected[n - 1];
    const f = path.join(CONTENT, entry.file);
    if (!fs.existsSync(f)) { err(W, `arquivo do Simulado não existe: ${entry.file}`); continue; }
    const parsed = Exam.safeParse(readJson(f));
    if (!parsed.success) { for (const i of parsed.error.issues) err(`${W} ${i.path.join('.')}`, i.message); continue; }
    const exam: ExamT = parsed.data;
    if (exam.id !== id || exam.kind !== 'mock' || exam.proficiencyLevel !== 'A1' || exam.seriesId) err(W, 'Simulado: id do arquivo, kind "mock", proficiencyLevel "A1" e sem seriesId');
    if (exam.title !== entry.title || exam.timeLimitSec !== entry.timeLimitSec) err(W, 'título ou tempo diferem da entrada do manifesto');
    if (exam.passPercent !== 60 || !deepEqual(exam.scoring, { scaleMax: 50, passScore: 30 })) err(W, 'pontuação: escala 50, aprovação 30 (60%)');
    if (exam.scoreGroups) err(W, 'cada prova tem cronômetro e mínimo próprios: sem scoreGroups');
    checkPt(exam.title, `${W} title`);
    checkPt(exam.instructions, `${W} instructions`);
    for (const must of ['não oficial', 'sem vínculo com o Instituto Cervantes', 'Reta Final A1']) {
      if (!exam.instructions?.includes(must)) err(`${W} instructions`, `as instruções precisam dizer "${must}"`);
    }
    // seções: prova fixa na ordem oficial
    if (exam.sections.length !== 2) err(W, `2 provas (Comprensión de lectura e Comprensión auditiva); tem ${exam.sections.length}`);
    MOCK_SECTIONS.forEach((want, i) => {
      const s = exam.sections[i];
      if (!s) return;
      const got = { id: s.id, title: s.title, skill: s.skill, timeLimitSec: s.timeLimitSec, weight: s.weight, maxScore: s.maxScore, minScore: s.minScore };
      if (!deepEqual(got, want)) err(`${W} ${s.id}`, `prova difere do formato aprovado: ${JSON.stringify(want)} (tem ${JSON.stringify(got)})`);
      if (s.draw || s.fromLessons) err(`${W} ${s.id}`, 'prova fixa: sem draw e sem fromLessons');
      if (s.shuffle !== false) err(`${W} ${s.id}`, 'prova fixa na ordem oficial: shuffle false');
      const ids = MOCK_TASKS.filter((t) => t.sec === i).flatMap((t) => Array.from({ length: t.items }, (_, k) => `${t.t}-${t.from + k}`));
      if (!deepEqual(s.exerciseIds, ids)) err(`${W} ${s.id}`, `itens fora da ordem oficial das tarefas (esperado ${ids.join(', ')})`);
    });
    if (exam.sections.reduce((a, s) => a + (s.timeLimitSec ?? 0), 0) !== exam.timeLimitSec) err(W, 'tempo total ≠ soma das provas');
    if (exam.exercises.length !== 50) err(W, `50 itens (tem ${exam.exercises.length})`);

    const sentById = new Map((exam.sentences ?? []).map((s) => [s.id, s]));
    const usedSent = new Set<string>();
    const exById = new Map(exam.exercises.map((e) => [e.id, e]));
    const figSrcs = new Map<string, string>(); // src → alt
    const seen = new Set<string>();
    const inedit = (t: string | undefined, where: string) => {
      if (!t) return;
      for (const p of pieces(t)) {
        if (seen.has(p)) continue;
        seen.add(p);
        if (known.has(p)) err(where, `frase repetida de ${known.get(p)} (o Simulado é inédito): "${p}"`);
        const other = fromMocks.get(p);
        if (other && other !== id) err(where, `frase repetida do ${other} (os Simulados são inéditos entre si): "${p}"`);
        fromMocks.set(p, id);
      }
    };
    const figures = (e: ExerciseT, count: number, w: string) => {
      const figs = 'optionFigures' in e ? e.optionFigures : undefined;
      if (!figs || figs.length !== count) { err(w, `${count} alternativas em figura (optionFigures)`); return []; }
      if (!deepEqual((e as any).options, LETTERS.slice(0, count))) err(w, `alternativas em figura com os rótulos ${LETTERS.slice(0, count).join(', ')}`);
      const alts = figs.map((x) => x.alt);
      if (new Set(alts).size !== alts.length) err(w, 'figuras com a mesma descrição (alt) na mesma questão');
      for (const fg of figs) {
        if (!fg.src.startsWith(`exams/mock/figures/${id}-`)) err(w, `figura fora da pasta do Simulado: ${fg.src} (exams/mock/figures/${id}-…)`);
        const prev = figSrcs.get(fg.src);
        if (prev !== undefined && prev !== fg.alt) err(w, `a mesma figura com duas descrições: ${fg.src}`);
        figSrcs.set(fg.src, fg.alt);
        if (words(fg.alt) < 2) err(w, `descrição (alt) curta demais: "${fg.alt}"`);
        checkPt(fg.alt, `${w}.alt`);
      }
      return figs;
    };
    const mcText = (e: ExerciseT, w: string) => {
      if (e.type !== 'multiple_choice') return err(w, 'questão de leitura: multiple_choice');
      if (e.skill !== 'reading') err(w, 'skill "reading" na prova de leitura');
      if (e.shuffle !== false) err(w, 'prova fixa: shuffle false nas alternativas');
    };
    const dialogue = (sid: string, w: string, minTurns: number, maxTurns: number, kind: string) => {
      const s = sentById.get(sid);
      if (!s) return undefined;
      checkSentenceFormat(s, w);
      checkPt(s.translation, `${w}.translation`);
      const turns = [...s.target.matchAll(DIALOGUE_TURN)];
      if (turns.length < minTurns || turns.length > maxTurns) err(w, `${kind}: de ${minTurns} a ${maxTurns} falas (tem ${turns.length})`);
      const who = new Set(turns.map((t) => t[1]));
      for (const nm of who) if (!CAST_NAMES.has(nm)) err(w, `personagem fora do elenco fixo: "${nm}"`);
      if (who.size < 2) err(w, 'diálogo com pelo menos 2 personagens');
      const ptTurns = [...s.translation.matchAll(/(?:^|\s)(\p{Lu}\p{L}+):\s/gu)].map((t) => t[1]);
      if (!deepEqual(ptTurns, turns.map((t) => t[1]))) err(w, 'a tradução traduz fala a fala, com os mesmos nomes, na mesma ordem');
      const spoken = turns.map((t) => t[2]).join(' ');
      if (s.audio?.ttsText !== spoken) err(w, 'o ttsText lê só as falas, sem os nomes de quem fala');
      turns.forEach((t) => checkSpanish(t[2], w, lex, genders));
      inedit(s.target, w);
      return { s, spoken };
    };
    const listening = (e: ExerciseT, w: string) => {
      if (e.type !== 'listening' || e.mode !== 'choose_text') { err(w, 'questão de audição: listening choose_text'); return undefined; }
      if (e.skill !== 'listening') err(w, 'skill "listening" na prova de audição');
      if (e.maxPlays !== 2) err(w, 'cada áudio toca no máximo 2 vezes (maxPlays 2)');
      usedSent.add(e.sentenceId);
      return e;
    };
    const matching = (items: ExerciseT[], letters: number, unused: number, w: string) => {
      const used = items.map((e) => ('correct' in e && e.correct ? e.correct : [])).flat();
      if (items.some((e) => !('correct' in e) || e.correct?.length !== 1)) err(w, 'uma resposta certa por item');
      if (new Set(used).size !== used.length) err(w, 'relacionar: a mesma opção certa em dois itens');
      if (letters - new Set(used).size !== unused) err(w, `relacionar: ${unused} opções sobrando (sobram ${letters - new Set(used).size})`);
    };

    for (const e of exam.exercises) {
      const w = `${W} ${e.id}`;
      if (!deepEqual(e.use, ['quiz'])) err(w, 'questão de Simulado com use ["quiz"]');
      checkPt(e.prompt, `${w}.prompt`);
      checkPt(e.explanation, `${w}.explanation`, { allowX: true });
      if (!e.explanation) err(w, 'explicação para a revisão comentada');
      if (!MOCK_TASKS.some((t) => new RegExp(`^${t.t}-\\d+$`).test(e.id))) err(w, 'id fora do padrão das tarefas (l1-1 … a4-25)');
    }
    const task = (t: string) => {
      const def = MOCK_TASKS.find((x) => x.t === t)!;
      return Array.from({ length: def.items }, (_, k) => exById.get(`${t}-${def.from + k}`)).filter((x): x is ExerciseT => !!x);
    };
    // Leitura T1: texto epistolar + 5 perguntas de 3 opções; a última com 3 figuras
    const l1 = task('l1');
    l1.forEach((e, i) => {
      const w = `${W} ${e.id}`;
      mcText(e, w);
      if (e.type !== 'multiple_choice') return;
      if (e.passage !== l1[0]?.['passage' as keyof ExerciseT]) err(w, 'Leitura T1: o mesmo texto nas 5 perguntas');
      if (!/^¿.+\?$/.test(e.question)) err(w, `pergunta em espanhol, com ¿…?: "${e.question}"`);
      checkSpanish(e.question, `${w}.question`, lex, genders);
      inedit(e.question, w);
      if (e.correct.length !== 1) err(w, 'uma resposta certa');
      if (i < 4) {
        if (e.options.length !== 3) err(w, 'Leitura T1: 3 opções (A, B, C)');
        if ('optionFigures' in e && e.optionFigures) err(w, 'Leitura T1: só a última pergunta tem figuras');
        if (new Set(e.options).size !== e.options.length) err(w, 'alternativas repetidas');
        e.options.forEach((o) => checkSpanish(o, `${w}.options`, lex, genders));
      } else figures(e, 3, w);
    });
    if (l1[0]?.type === 'multiple_choice' && l1[0].passage) {
      checkWords(l1[0].passage, 'Leitura T1 (texto epistolar)', `${W} l1`);
      checkSpanish(l1[0].passage, `${W} l1.passage`, lex, genders);
      inedit(l1[0].passage, `${W} l1`);
    }
    // Leitura T2 e T3: 9 textos (A–I) para 6 enunciados
    for (const [t, kind] of [['l2', 'Leitura T2 (texto curto)'], ['l3', 'Leitura T3 (anúncio)']] as const) {
      const items = task(t);
      const passage = items[0]?.type === 'multiple_choice' ? items[0].passage ?? '' : '';
      const labeled = [...passage.matchAll(/^([A-Z])\. (.+)$/gmu)];
      if (labeled.length !== 9 || labeled.some((m, i) => m[1] !== LETTERS[i])) err(`${W} ${t}`, `9 textos rotulados de A a I no passage (tem ${labeled.length})`);
      labeled.forEach((m) => {
        checkWords(m[2], kind, `${W} ${t} ${m[1]}`);
        checkSpanish(m[2], `${W} ${t} ${m[1]}`, lex, genders);
        inedit(m[2], `${W} ${t} ${m[1]}`);
      });
      items.forEach((e) => {
        const w = `${W} ${e.id}`;
        mcText(e, w);
        if (e.type !== 'multiple_choice') return;
        if (e.passage !== passage) err(w, 'o mesmo conjunto de 9 textos em todos os itens da tarefa');
        if (!deepEqual(e.options, LETTERS.slice(0, 9))) err(w, 'opções A a I (os textos do passage)');
        let q = e.question;
        if (t === 'l3') {
          const m = /^(\p{Lu}\p{L}+): (.+)$/u.exec(q);
          if (!m) { err(w, 'Leitura T3: "Nome: o que a pessoa diz"'); return; }
          if (!lex.names.has(m[1].toLowerCase())) err(w, `pessoa fora do elenco e das pessoas citadas: "${m[1]}"`);
          q = m[2];
          checkWords(q, 'Leitura T3 (enunciado da pessoa)', w);
        }
        if (!/^[\p{Lu}¿¡].*[.?!]$/u.test(q)) err(w, `enunciado com maiúscula e pontuação final: "${q}"`);
        checkSpanish(q, `${w}.question`, lex, genders);
        inedit(q, w);
      });
      matching(items, 9, 3, `${W} ${t}`);
    }
    // Leitura T4: texto de 175–210 palavras, 8 perguntas de 3 opções
    const l4 = task('l4');
    if (l4[0]?.type === 'multiple_choice' && l4[0].passage) {
      checkWords(l4[0].passage, 'Leitura T4 (texto)', `${W} l4`);
      checkSpanish(l4[0].passage, `${W} l4.passage`, lex, genders);
      inedit(l4[0].passage, `${W} l4`);
    }
    l4.forEach((e) => {
      const w = `${W} ${e.id}`;
      mcText(e, w);
      if (e.type !== 'multiple_choice') return;
      if (e.passage !== (l4[0] as any).passage) err(w, 'Leitura T4: o mesmo texto nas 8 perguntas');
      if (e.options.length !== 3 || e.correct.length !== 1) err(w, 'Leitura T4: 3 opções e uma certa');
      if (new Set(e.options).size !== e.options.length) err(w, 'alternativas repetidas');
      if (!/^¿.+\?$/.test(e.question)) err(w, `pergunta em espanhol, com ¿…?: "${e.question}"`);
      [e.question, ...e.options].forEach((x) => checkSpanish(x, `${w}`, lex, genders));
      inedit(e.question, w);
    });
    // Audição T1: 5 diálogos curtos, pergunta e 3 figuras
    task('a1').forEach((e) => {
      const w = `${W} ${e.id}`;
      const x = listening(e, w);
      if (!x) return;
      const d = dialogue(x.sentenceId, `${W} ${x.sentenceId}`, 2, 4, 'Audição T1 (diálogo curto)');
      if (d) checkWords(d.spoken, 'Audição T1 (diálogo)', `${W} ${x.sentenceId}`);
      if (!x.question || !/^¿.+\?$/.test(x.question)) err(w, 'Audição T1: pergunta em espanhol, com ¿…?');
      else { checkSpanish(x.question, `${w}.question`, lex, genders); inedit(x.question, w); }
      figures(x, 3, w);
    });
    // Audição T2: 5 mensagens para 5 de 8 figuras (A–H)
    const a2 = task('a2');
    const set8 = JSON.stringify(('optionFigures' in (a2[0] ?? {}) ? (a2[0] as any).optionFigures : []));
    a2.forEach((e) => {
      const w = `${W} ${e.id}`;
      const x = listening(e, w);
      if (!x) return;
      const s = sentById.get(x.sentenceId);
      if (s) {
        checkSentenceFormat(s, `${W} ${s.id}`);
        checkPt(s.translation, `${W} ${s.id}.translation`);
        if (/^\p{Lu}\p{L}+:\s/u.test(s.target)) err(`${W} ${s.id}`, 'Audição T2: mensagem ou aviso de uma voz só (sem "Nome:")');
        checkWords(s.target, 'Audição T2 (mensagem)', `${W} ${s.id}`);
        checkSpanish(s.target, `${W} ${s.id}`, lex, genders);
        inedit(s.target, `${W} ${s.id}`);
      }
      figures(x, 8, w);
      if (JSON.stringify(x.optionFigures) !== set8) err(w, 'Audição T2: as mesmas 8 figuras (A–H) nos 5 itens');
    });
    matching(a2, 8, 3, `${W} a2`);
    // Audição T3: 8 enunciados de um monólogo, 8 inícios para 8 de 11 finais
    const a3 = task('a3');
    const endings = a3[0]?.type === 'listening' ? a3[0].options ?? [] : [];
    if (endings.length !== 11 || new Set(endings).size !== 11) err(`${W} a3`, `Audição T3: 11 finais diferentes (tem ${new Set(endings).size})`);
    endings.forEach((o) => checkSpanish(o, `${W} a3.options`, lex, genders));
    a3.forEach((e) => {
      const w = `${W} ${e.id}`;
      const x = listening(e, w);
      if (!x) return;
      if (!deepEqual(x.options, endings)) err(w, 'Audição T3: os mesmos 11 finais em todos os itens');
      const s = sentById.get(x.sentenceId);
      if (!s || !x.question || !x.correct) return;
      checkSentenceFormat(s, `${W} ${s.id}`);
      checkPt(s.translation, `${W} ${s.id}.translation`);
      checkWords(s.target, 'Audição T3 (enunciado do monólogo)', `${W} ${s.id}`);
      checkSpanish(s.target, `${W} ${s.id}`, lex, genders);
      inedit(s.target, `${W} ${s.id}`);
      if (!x.question.endsWith('…')) err(w, 'Audição T3: o começo da frase termina com …');
      const begin = x.question.replace(/…$/, '');
      if (`${begin} ${x.options![x.correct[0]]}` !== s.target) err(w, `o começo + o final certo precisam formar a frase do áudio ("${s.target}")`);
    });
    matching(a3, 11, 3, `${W} a3`);
    // Audição T4: conversa de 160–185 palavras, 7 frases para completar com 8 opções
    const a4 = task('a4');
    const box = a4[0]?.type === 'listening' ? a4[0].options ?? [] : [];
    if (box.length !== 8 || new Set(box).size !== 8) err(`${W} a4`, 'Audição T4: caixa com 8 opções diferentes');
    let conv: { s: { target: string }; spoken: string } | undefined;
    a4.forEach((e, i) => {
      const w = `${W} ${e.id}`;
      const x = listening(e, w);
      if (!x) return;
      if (i === 0) {
        conv = dialogue(x.sentenceId, `${W} ${x.sentenceId}`, 8, 20, 'Audição T4 (conversa)');
        if (conv) checkWords(conv.spoken, 'Audição T4 (conversa)', `${W} ${x.sentenceId}`);
      } else if (x.sentenceId !== (a4[0] as any).sentenceId) err(w, 'Audição T4: os 7 itens são sobre a mesma conversa');
      if (!deepEqual(x.options, box)) err(w, 'Audição T4: a mesma caixa de 8 opções em todos os itens');
      if (!x.question || (x.question.match(/___/g) ?? []).length !== 1) { err(w, 'Audição T4: frase com uma lacuna ___'); return; }
      if (!x.correct) return;
      const answer = x.options![x.correct[0]];
      checkSpanish(x.question.replace('___', answer), `${w} (frase completa)`, lex, genders);
      inedit(x.question.replace('___', answer), w);
      if (conv && !wordIn(conv.spoken, answer)) err(w, `a resposta "${answer}" precisa estar na conversa (informação do texto)`);
    });
    matching(a4, 8, 1, `${W} a4`);
    for (const s of exam.sentences ?? []) if (!usedSent.has(s.id)) err(`${W} ${s.id}`, 'frase do Simulado sem questão');
    // figuras: 26 por Simulado, cada uma conferida pelas regras do SVG
    if (figSrcs.size !== MOCK_FIGURES) err(W, `${MOCK_FIGURES} figuras SVG por Simulado (3 na Leitura T1, 15 na Audição T1, 8 na Audição T2); tem ${figSrcs.size}`);
    for (const src of figSrcs.keys()) {
      referenced.add(src);
      const fp = path.join(CONTENT, src);
      if (!fs.existsSync(fp)) err(`${W} ${src}`, 'figura listada não existe');
      else checkSvgFigure(fp, src);
    }
  }
  if (fs.existsSync(figDir)) {
    for (const f of fs.readdirSync(figDir)) {
      const rel = `exams/mock/figures/${f}`;
      if (!f.endsWith('.svg')) err(rel, 'na pasta de figuras, só .svg');
      else if (!referenced.has(rel)) err(rel, 'figura órfã (nenhuma questão usa)');
    }
  }
  const walk = (dir: string): string[] => fs.readdirSync(dir, { withFileTypes: true }).flatMap((d) => (d.isDirectory() ? walk(path.join(dir, d.name)) : [path.join(dir, d.name)]));
  if (fs.existsSync(CONTENT)) for (const f of walk(CONTENT)) if (MEDIA_FORBIDDEN.test(f)) err(path.relative(ROOT, f), 'mídia proibida no pacote (bitmap ou vídeo): figuras só em SVG');
}
/** Remove chaves undefined para comparar cópia × original. */
const normKeys = (o: unknown) => JSON.parse(JSON.stringify(o));

function checkExerciseEs(e: ExerciseT, lesson: LessonT, sentById: Map<string, { id: string; target: string; translation: string }>, where: string, lex: Lex, genders: NounGender) {
  const prompt = e.prompt ?? '';
  const revealed = (ans: string) => ans.length >= 2 && wordIn(prompt, ans);
  const X = (s: string) => /[✗✓]/.test(s) && err(where, `marcador ✗/✓ em alternativa ou enunciado: "${s}"`);
  if (!e.use) err(where, 'defina "use" explicitamente');
  switch (e.type) {
    case 'multiple_choice': {
      e.options.forEach(X);
      X(e.question);
      if (new Set(e.options).size !== e.options.length) err(where, 'alternativas repetidas');
      if (new Set(e.correct).size !== e.correct.length) err(where, 'índices corretos repetidos');
      if (e.passage) checkSpanish(e.passage, `${where}.passage`, lex, genders);
      if (isSpanish(e.question, lex)) checkSpanish(e.question, `${where}.question`, lex, genders);
      else checkPt(e.question, `${where}.question`);
      for (const c of e.correct) {
        const opt = e.options[c];
        if (isSpanish(opt, lex)) checkSpanish(opt, `${where}.options[${c}]`, lex, genders);
        if (revealed(opt) || (opt.length >= 2 && normText(e.question) === normText(opt))) err(where, `o enunciado mostra a resposta: "${opt}"`);
      }
      break;
    }
    case 'fill_blank': {
      X(e.text);
      const first = Object.fromEntries(e.blanks.map((b) => [b.id, b.accept[0]]));
      for (const b of e.blanks) {
        for (const a of b.accept) {
          if (revealed(a)) err(where, `o enunciado mostra a resposta: "${a}"`);
          const filled = e.text.replace(/\[\[([^\]]+)\]\]/g, (_, id) => (id === b.id ? a : first[id]));
          checkSpanish(filled, `${where} (resposta "${a}")`, lex, genders);
        }
      }
      break;
    }
    case 'ordering': {
      const s = e.sentenceId ? sentById.get(e.sentenceId) : undefined;
      if (s && s.target.split(/\s+/).length < 3) err(where, 'ordenação com menos de 3 peças');
      e.tokens?.forEach((t) => checkSpanish(t, `${where}.tokens`, lex, genders));
      break;
    }
    case 'listening': {
      const s = sentById.get(e.sentenceId);
      if (!s) break;
      e.options?.forEach(X);
      if (e.options && new Set(e.options).size !== e.options.length) err(where, 'alternativas repetidas');
      if (e.question) checkSpanish(e.question, `${where}.question`, lex, genders);
      if (e.mode === 'choose_text' && e.options && e.correct && e.question) {
        // pergunta sobre o áudio (Exame): a resposta certa é uma resposta, não a transcrição
        e.correct.forEach((c) => checkSpanish(e.options![c], `${where}.options[${c}]`, lex, genders));
        if (e.correct.some((c) => normText(e.options![c]) === normText(s.target))) err(where, 'escuta com pergunta: a resposta não pode ser a transcrição do áudio');
      } else if (e.mode === 'choose_text' && e.options && e.correct) {
        const ok = e.correct.every((c) => e.options![c] === s.target);
        if (!ok) err(where, `escuta: a alternativa certa precisa ser idêntica ao áudio ("${s.target}")`);
        e.options.forEach((o) => checkSpanish(o, `${where}.options`, lex, genders));
      }
      if (e.mode === 'choose_translation' && e.options && e.correct) {
        if (!e.correct.every((c) => e.options![c] === s.translation)) err(where, `escuta: a tradução certa precisa ser a tradução da frase ("${s.translation}")`);
        e.options.forEach((o) => checkPt(o, `${where}.options`));
      }
      if (e.mode === 'dictation') {
        for (const a of e.accept ?? []) {
          if (revealed(a)) err(where, `o enunciado mostra a resposta: "${a}"`);
          if (/\p{L}/u.test(a)) checkSpanish(a, `${where}.accept`, lex, genders);
        }
      }
      break;
    }
  }
}

main();
const errors = issues.filter((i) => i.level === 'error');
const warnings = issues.filter((i) => i.level === 'warning');
for (const i of issues) console.log(`${i.level === 'error' ? '✗ ERRO ' : '⚠ AVISO'}  ${i.where}: ${i.msg}`);
console.log(`\n${errors.length} erro(s), ${warnings.length} aviso(s)${STRICT ? ' [modo estrito]' : ''}`);
process.exit(errors.length || (STRICT && warnings.length) ? 1 : 0);
