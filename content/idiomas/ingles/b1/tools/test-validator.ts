/**
 * Teste negativo do validador do B1: injeta um erro por vez numa cópia do pacote e confere que
 * `validate.ts --strict` reprova com a mensagem esperada. O A1 e o A2 são lidos do lugar real (só leitura).
 *
 *   npx tsx tools/test-validator.ts            (todos os casos)
 *   ONLY="Kate|idade" npx tsx tools/test-validator.ts
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

const ROOT = path.resolve(import.meta.dirname, '..');
const A1 = path.resolve(ROOT, '..', 'a1', 'content', 'en');
const A2 = path.resolve(ROOT, '..', 'a2', 'content', 'en');
const TSX = path.join(ROOT, 'node_modules', 'tsx', 'dist', 'cli.mjs');
const L = (rel: string) => `content/en/lessons/intermediario/${rel}`;
const LEXICO = 'content/en/_producao/lexico-b1.json';
const SERIES = 'content/en/_producao/series-intermediario.json';
const REGISTRO = 'content/en/_producao/registro-b1.json';
const EXAM = 'content/en/exams/progression/intermediario.json';
const MOCK = (n: number) => `content/en/exams/mock/b1-preliminary-${n}.json`;
type J = any;
type Rewrite = (f: string, fn: (j: J) => void) => void;
type Case = { name: string; expect: string; mutate: (r: Rewrite, root: string) => void; args?: (tmp: string) => string[] };

const sent = (j: J, id: string) => j.sentences.find((s: J) => s.id === id);
const voc = (j: J, id: string) => j.vocabulary.find((v: J) => v.id === id);
const ex = (j: J, id: string) => j.exercises.find((e: J) => e.id === id);
const setS = (rel: string, id: string, target: string): Case['mutate'] => (r) => r(L(rel), (j) => { sent(j, id).target = target; });
/** Frase livre de cada posição: T1-l1 (t1l1-s1), T1-l2 (t1l2-s9), T1-l4 (t1l4-s16) e T1-l5 (t1l5-s16). */
const at1 = (t: string) => setS('t1/l1.json', 't1l1-s1', t);
const at2 = (t: string) => setS('t1/l2.json', 't1l2-s9', t);
const at4 = (t: string) => setS('t1/l4.json', 't1l4-s16', t);
const at5 = (t: string) => setS('t1/l5.json', 't1l5-s16', t);
const swapSpeaker = (rel: string, from: string, to: [string, string, string]): Case['mutate'] => (r) => r(L(rel), (j) => {
  const sit = j.situations[0];
  sit.speakers = sit.speakers.map((s: J) => (s.id === from ? { id: to[0], name: to[1], voice: to[2] } : s));
  sit.lines.forEach((l: J) => { if (l.speaker === from) l.speaker = to[0]; });
});

const cases: Case[] = [
  // ── lista branca léxica (A1 + A2 + B1 ensinado + LEX)
  { name: 'palavra nunca ensinada', expect: 'palavra fora da lista branca "volcano"', mutate: at1('I used to play near the volcano.') },
  { name: 'vocábulo do B1 antes da lição (still, T1-l4)', expect: 'palavra fora da lista branca "still"', mutate: at1('I still play soccer every day.') },
  { name: 'derivação +ness antes do T11-l3', expect: 'palavra fora da lista branca "sadness"', mutate: at5('I felt a lot of sadness in my first winter.') },
  { name: 'forma declarada fora da Gramática', expect: 'forma declarada "volcano" não aparece na Gramática', mutate: (r) => r(LEXICO, (j) => { j.lessons['intermediario-t1-l1'].push('volcano'); }) },
  { name: 'marcador do A2 redeclarado', expect: 'marcador "+ed" já vem do A2', mutate: (r) => r(LEXICO, (j) => { j.lessons['intermediario-t1-l1'].push('+ed'); }) },
  { name: 'léxico de lição fora do manifesto', expect: 'lição "intermediario-t17-l1" no léxico, mas fora do manifesto', mutate: (r) => r(LEXICO, (j) => { j.lessons['intermediario-t17-l1'] = []; }) },
  // ── erros típicos de brasileiro no B1 (D8, item 4)
  { name: 'I use to (presente)', expect: 'hábito no presente é usually', mutate: at1('I use to drink coffee in the morning.') },
  { name: "didn't used to", expect: "depois de did/didn't: use to", mutate: at1("Rafa didn't used to cook.") },
  { name: "I'm studying … for three years", expect: 'duração até agora pede present perfect continuous', mutate: at2("I'm studying English for three years.") },
  { name: 'since three years', expect: 'duração pede for: for three years', mutate: at2("I've been studying English since three years.") },
  { name: 'been knowing', expect: 'verbo de estado não vai para -ing', mutate: at2("I've been knowing Sam for two years.") },
  { name: "don't … more", expect: '"não… mais" é anymore', mutate: at4("I don't eat junk food more.") },
  { name: 'became to', expect: 'become não leva to', mutate: at5('It became to snow, and it got very cold.') },
  { name: 'during + duração', expect: 'duração pede for: for two hours', mutate: at2('The meeting went on during three hours.') },
  { name: 'When I arrived, the train left', expect: 'o que aconteceu antes pede past perfect', mutate: at5('When I arrived, the train left.') },
  { name: 'I want that you', expect: 'want + objeto + to', mutate: at5('I want that you read my draft.') },
  { name: 'made me to', expect: 'make/let + objeto + verbo sem to', mutate: at5('Linda made me to wait.') },
  { name: 'tell me where is', expect: 'pergunta indireta/relatada fica na ordem direta', mutate: at5('Can you tell me where is the station?') },
  { name: 'look forward to see', expect: 'look forward to + -ing', mutate: at5('I look forward to see you.') },
  { name: 'the man which', expect: 'para pessoas, who/that', mutate: at5('I know a man which plays the guitar.') },
  { name: 'the man who he', expect: 'a relativa já é o sujeito', mutate: at5('I know a man who he works at the hotel.') },
  { name: 'the book that I bought it', expect: 'o objeto não se repete', mutate: at5('This is the book that I bought it.') },
  { name: 'was happened', expect: 'happen não tem passiva', mutate: at5('It was happened last night.') },
  { name: 'was build', expect: 'passiva pede o particípio', mutate: at5('The house was build last year.') },
  { name: 'If I would', expect: 'depois de if, sem would', mutate: at5('If I would know the answer, I would tell you.') },
  { name: 'If … will', expect: 'depois de if, presente', mutate: at5('If it will snow, we will stay at home.') },
  { name: 'as soon as I will', expect: 'depois de when/before/after/until/as soon as, presente', mutate: at5('As soon as I will arrive, I will call you.') },
  { name: "unless you don't", expect: 'unless já é negativo', mutate: at5("Unless you don't hurry, we will be late.") },
  { name: 'He said me', expect: 'say não leva objeto direto', mutate: at5('He said me that he was tired.') },
  { name: 'She told that', expect: 'tell pede objeto', mutate: at5('She told that she was tired.') },
  { name: "mustn't de dedução", expect: "dedução negativa: can't be", mutate: at5("He mustn't be at home.") },
  { name: 'had better to', expect: 'had better + verbo sem to', mutate: at5('You had better to go home.') },
  { name: 'ought sem to', expect: 'ought to + verbo', mutate: at5('You ought go home.') },
  { name: 'I hurt me', expect: 'mesmo sujeito e objeto pede reflexivo', mutate: at5('I hurt me at the gym.') },
  { name: 'take back it', expect: 'com pronome, o phrasal verb separável leva o pronome no meio', mutate: at5('Please take back it.') },
  { name: 'Neither … don\'t', expect: 'neither já é negativo', mutate: at5("Neither of them don't like it.") },
  { name: 'very fantastic', expect: 'adjetivo extremo pede absolutely/really', mutate: at5('The party was very fantastic.') },
  { name: 'too tired for go', expect: 'too + adjetivo + to', mutate: at5("I'm too tired for go out.") },
  { name: 'without say', expect: 'preposição + -ing: without saying', mutate: at5('He left without say goodbye.') },
  { name: 'for to', expect: 'finalidade: to / in order to', mutate: at5('I went to the gym for to swim.') },
  { name: 'unpossible', expect: 'impossible (não unpossible)', mutate: at5('It was unpossible.') },
  { name: 'Although …, but', expect: 'although não leva but', mutate: at5('Although it was cold, but we went out.') },
  { name: 'In my opinion, I think', expect: 'escolha um: In my opinion', mutate: at5('In my opinion, I think the plan is good.') },
  { name: 'explain me', expect: 'explain something to someone', mutate: at5('Can you explain me the plan?') },
  { name: 'discuss about', expect: 'discuss sem about', mutate: at5('We discussed about the plan.') },
  { name: 'depend of', expect: 'depend on', mutate: at5('It depends of the weather.') },
  { name: 'married with', expect: 'married to', mutate: at5('Tom is married with Kate.') },
  { name: 'so much expensive', expect: 'so + adjetivo (sem much)', mutate: at5('The trains are so much expensive.') },
  // ── herdados do A2 continuam valendo
  { name: 'they was (A2)', expect: 'concordância do passado de be (you/we/they were)', mutate: at1('They was in Brooklyn for the holidays.') },
  { name: 'goed (A2)', expect: 'verbo irregular com -ed', mutate: at1('We goed home after the party.') },
  { name: 'Me too depois de negativa', expect: 'resposta a uma negativa pede Me neither', mutate: (r) => r(L('t1/l1.json'), (j) => {
    const sit = j.situations[0];
    sit.lines.find((x: J) => x.id === 't1l1-d1-7').target = "I don't miss Belo Horizonte.";
    sit.lines.find((x: J) => x.id === 't1l1-d1-8').target = "Me too. And what about you? What's your resolution?";
  }) },
  // ── gates do B1: estrutura antes da lição que a ensina
  { name: 'present perfect continuous no T1-l1', expect: 'present perfect continuous (T1-l2) antes da hora', mutate: at1("I've been playing soccer every day.") },
  { name: 'past perfect (T2-l1)', expect: 'past perfect (T2-l1) antes da hora', mutate: at5('Rafa had left when I arrived.') },
  { name: 'be able to (T3-l1)', expect: 'be able to / manage to (T3-l1) antes da hora', mutate: at5("I wasn't able to sleep.") },
  { name: 'want + objeto + to (T3-l2)', expect: 'verbo + objeto + to (T3-l2) antes da hora', mutate: at5('I want you to read my draft.') },
  { name: 'pergunta indireta (T3-l3)', expect: 'pergunta indireta (T3-l3) antes da hora', mutate: at5('Do you know where Sam lives?') },
  { name: 'relativa com who (T4-l1)', expect: 'oração relativa com who/that (T4-l1) antes da hora', mutate: at5('I have a friend who plays the guitar.') },
  { name: 'relativa com which (T4-l2)', expect: 'oração relativa com which (T4-l2) antes da hora', mutate: at5('This is the book which I bought.') },
  { name: 'passiva no presente (T5-l1)', expect: 'passiva (be + made) antes da hora', mutate: at5('Pizza is made in this kitchen.') },
  { name: 'passiva no passado (T5-l2)', expect: 'passiva do passado (be + built) antes da hora', mutate: at5('The house was built last year.') },
  { name: 'would hipotético (T6-l1)', expect: 'would hipotético (2º condicional) antes da hora', mutate: at5('I would buy a new car.') },
  { name: "'d hipotético (T6-l1)", expect: "'d + buy (would hipotético) antes da hora", mutate: at5("I'd buy a new car.") },
  { name: 'unless (T6-l3)', expect: 'unless (T6-l3) antes da hora', mutate: at5("Unless you hurry, we'll be late.") },
  { name: 'discurso indireto (T7-l1)', expect: 'discurso indireto (T7-l1) antes da hora', mutate: at5('Rafa said that he was tired.') },
  { name: 'dedução com must (T8-l1)', expect: "dedução com must/can't be (T8-l1) antes da hora", mutate: at5('It must be cold outside.') },
  { name: 'reflexivo (T8-l3)', expect: 'pronomes reflexivos (T8-l3) antes da hora', mutate: at5('I made it myself.') },
  { name: 'pronome no meio do phrasal verb (T9-l2)', expect: 'phrasal verb separável com pronome no meio (T9-l2) antes da hora', mutate: at5('Please turn it off.') },
  { name: 'question tag (T9-l3)', expect: 'question tag (T9-l3) antes da hora', mutate: at5("It's cold, isn't it?") },
  { name: 'have something done (T9-l4)', expect: 'have/get something done (T9-l4) antes da hora', mutate: at5('I had my hair cut last week.') },
  { name: 'although (T14-l2)', expect: 'although / even though / however (T14-l2) antes da hora', mutate: at5('Although it was cold, we went out.') },
  { name: 'So do I (T14-l4)', expect: 'So do I / Neither do I (T14-l4) antes da hora', mutate: at5('I love Chicago. So do I.') },
  // ── estruturas do B2, barradas no Nível inteiro
  { name: 'modal perfeito (B2)', expect: 'fora do B1: modal perfeito / 3º condicional (B2)', mutate: at5('I should have called you.') },
  { name: 'wish (B2)', expect: 'fora do B1: wish / if only (B2)', mutate: at5('I wish I had more time.') },
  { name: 'future continuous (B2)', expect: 'fora do B1: future continuous (B2)', mutate: at5("I'll be working tomorrow.") },
  { name: 'past perfect continuous (B2)', expect: 'fora do B1: future perfect / past perfect continuous (B2)', mutate: at5('I had been waiting for an hour.') },
  { name: 'be used to (B2)', expect: 'fora do B1: be/get used to (B2)', mutate: at5("I'm used to the cold.") },
  { name: 'despite (B2)', expect: 'fora do B1: despite / in spite of', mutate: at5('Despite the snow, we went out.') },
  { name: 'relativa explicativa (B2)', expect: 'fora do B1: oração relativa explicativa (B2)', mutate: at5('My sister, who lives in Brazil, is a doctor.') },
  { name: 'passiva perfeita (B2)', expect: 'fora do B1: passiva com been (perfeita, B2)', mutate: at5('The house has been painted.') },
  { name: 'verbo de relato do B2', expect: 'fora do B1: verbo de relato do B2', mutate: at5('He suggested a new plan.') },
  { name: 'would de hábito (B2)', expect: 'fora do B1: would de hábito passado', mutate: at5('When I was a kid, I would play outside every day.') },
  { name: 'It is said that (B2)', expect: 'fora do B1: passiva impessoal It is said that', mutate: at5('It is said that the city is cold.') },
  // ── unicidade contra o A1 e o A2
  { name: 'vocábulo do A1', expect: 'vocábulo já ensinado (A1', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v3-toy').term = 'home'; }) },
  { name: 'vocábulo do A2', expect: 'vocábulo já ensinado (A2', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v3-toy').term = 'holiday'; }) },
  { name: 'id do A2', expect: 'id de vocábulo já usado no A1/A2: v2-holiday', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v3-toy').id = 'v2-holiday'; }) },
  { name: 'id sem prefixo v3-', expect: 'ids de vocábulo do B1 começam com "v3-"', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v3-toy').id = 'b1-toy'; }) },
  { name: 'cartão do A2', expect: 'já é cartão em A2', mutate: at1('I was at home yesterday.') },
  { name: 'vocábulo repetido no Nível', expect: 'vocábulo repetido no Nível', mutate: (r) => r(L('t1/l2.json'), (j) => { voc(j, 'v3-podcast').term = 'toy'; }) },
  { name: 'cartão repetido no Nível', expect: 'cartão repetido: "Linda used to live in Brooklyn."', mutate: at2('Linda used to live in Brooklyn.') },
  // ── trilha phrasal-verbs (46 a 90)
  { name: 'phrasal verb do A2', expect: 'phrasal verb do A1/A2 (a trilha do B1 começa do 46)', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v3-get-together').term = 'pick up'; }) },
  { name: 'phrasal verb fora da trilha', expect: 'phrasal verb fora da trilha aprovada do B1: "come across"', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v3-get-together').term = 'come across'; }) },
  { name: 'ordem da trilha', expect: 'ordem da trilha: o item 47 é "go on", não "break down"', mutate: (r) => r(L('t1/l2.json'), (j) => { voc(j, 'v3-go-on').term = 'break down'; }) },
  { name: 'contexto do phrasal verb fora do Anki', expect: 'a frase de contexto do phrasal verb precisa virar cartão', mutate: (r) => r(L('t1/l1.json'), (j) => {
    j.flashcards.auto.sentences = j.flashcards.auto.sentences.filter((x: string) => x !== 't1l1-s6');
  }) },
  { name: 'phrasal verb sem tag', expect: 'phrasal verb precisa da tag "phrasal-verb"', mutate: (r) => r(L('t1/l3.json'), (j) => { delete voc(j, 'v3-give-up').tags; }) },
  { name: 'lição com PV fora da trilha', expect: 'lição com phrasal verb fora da trilha: intermediario-t1-l4', mutate: (r) => r('content/en/_producao/tracks-en-b1.json', (j) => {
    j[0].lessonIds = j[0].lessonIds.filter((x: string) => x !== 'intermediario-t1-l4');
  }) },
  // ── elenco e linha do tempo de 2028
  { name: 'Kate fora do T8-l5/T14-l6', expect: 'personagem fora do elenco fixo neste Tópico: kate', mutate: swapSpeaker('t1/l2.json', 'emma', ['kate', 'Kate', 'female']) },
  { name: 'Carmen fora do T13', expect: 'personagem fora do elenco fixo neste Tópico: carmen', mutate: swapSpeaker('t1/l3.json', 'linda', ['carmen', 'Carmen', 'female']) },
  { name: 'idade incoerente (Bia no T1)', expect: 'idade incoerente: bia tem 27 anos no T1', mutate: at1('Bia is twenty-eight.') },
  { name: 'idade incoerente (Rafa, I\'m)', expect: 'idade incoerente: rafa tem 29 anos no T1', mutate: (r) => r(L('t1/l1.json'), (j) => {
    j.situations[0].lines.find((x: J) => x.id === 't1l1-d1-2').target = "I'm thirty. First, I want to eat less candy.";
  }) },
  { name: 'dia da semana errado', expect: 'dia da semana errado: January 2, 2028 é sunday', mutate: at1('We met on Monday, January 2.') },
  // ── forma, Markdown, terminologia, IPA, áudio
  { name: '✗ em frase', expect: 'frase com marcador ✗/✓', mutate: at1('✗ I used to play soccer every day.') },
  { name: '✗ em texto comum', expect: 'marcador ✗ só em callout', mutate: (r) => r(L('t1/l1.json'), (j) => { j.grammar[0].blocks[0].md += ' ✗ I use to.'; }) },
  { name: 'Markdown em célula', expect: 'célula de tabela com Markdown', mutate: (r) => r(L('t1/l1.json'), (j) => { j.grammar[0].blocks[1].rows[0][1] = '**I used to play.**'; }) },
  { name: 'tabela Markdown', expect: 'tabela Markdown (o app não renderiza)', mutate: (r) => r(L('t1/l1.json'), (j) => { j.grammar[0].blocks[0].md += '\n\n| a | b |\n| --- | --- |'; }) },
  { name: 'Markdown em frase', expect: 'Markdown em frase ou tradução', mutate: at1('I *used to* play soccer every day.') },
  { name: '"curso" no texto do aluno', expect: 'não "curso"', mutate: (r) => r(L('t1/l1.json'), (j) => { ex(j, 'e1').prompt = 'Neste curso, complete a frase.'; }) },
  { name: '"aula" no texto do aluno', expect: 'sem "aula"/"videoaula"', mutate: (r) => r(L('t1/l2.json'), (j) => { ex(j, 'e1').prompt = 'Como na aula, complete a frase.'; }) },
  { name: '"Série" na entrada do Nível', expect: 'use "Nível" (nunca "Série")', mutate: (r) => r(SERIES, (j) => { j.description = 'A Série Intermediária do inglês.'; }) },
  { name: 'IPA com g', expect: 'use ɡ, não g', mutate: (r) => r(L('t1/l3.json'), (j) => { voc(j, 'v3-goal').transliteration = '/goʊl/'; }) },
  { name: 'IPA sem barras', expect: 'IPA americano obrigatório entre barras', mutate: (r) => r(L('t1/l3.json'), (j) => { voc(j, 'v3-goal').transliteration = 'ɡoʊl'; }) },
  { name: 'algarismos sem ttsText', expect: 'número em algarismos exige audio.ttsText', mutate: (r) => r(L('t1/l2.json'), (j) => { delete sent(j, 't1l2-s3').audio; }) },
  { name: 'frase sem pontuação final', expect: 'frase precisa terminar em . ? !', mutate: at1('I used to play soccer every day') },
  { name: 'vocábulo sem classe', expect: 'classe gramatical (pos) obrigatória', mutate: (r) => r(L('t1/l1.json'), (j) => { delete voc(j, 'v3-toy').pos; }) },
  { name: 'exemplo sem o vocábulo', expect: 'a frase de exemplo t1l1-s1 não contém "toy"', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v3-toy').exampleSentenceIds = ['t1l1-s1']; }) },
  // ── Anki
  { name: 'frase de 3+ palavras fora do Anki', expect: 'frase com 3+ palavras fora da lista do Anki: t1l1-s1', mutate: (r) => r(L('t1/l1.json'), (j) => {
    j.flashcards.auto.sentences = j.flashcards.auto.sentences.filter((x: string) => x !== 't1l1-s1');
  }) },
  { name: 'cartão com menos de 3 palavras', expect: 'cartão com menos de 3 palavras', mutate: at1('Not really.') },
  { name: 'cartão custom', expect: 'sem cartões custom', mutate: (r) => r(L('t1/l1.json'), (j) => { j.flashcards.custom = [{ id: 'c1', kind: 'sentence', front: 'I used to play.', back: 'Eu jogava.' }]; }) },
  // ── exercícios
  { name: 'escuta diferente do áudio', expect: 'a alternativa certa precisa ser idêntica ao áudio', mutate: (r) => r(L('t1/l1.json'), (j) => { ex(j, 'e10').options[0] = "Rafa didn't use to cook. Now he cooks every day."; }) },
  { name: 'ditado que não aceita a frase', expect: 'o ditado precisa aceitar a frase ouvida', mutate: (r) => r(L('t1/l1.json'), (j) => { ex(j, 'e12').accept = ['Linda lived in Brooklyn.']; }) },
  { name: 'alternativas repetidas', expect: 'alternativas repetidas', mutate: (r) => r(L('t1/l1.json'), (j) => { ex(j, 'e1').options[2] = ex(j, 'e1').options[1]; }) },
  { name: 'lacuna com erro do B1', expect: 'hábito no presente é usually', mutate: (r) => r(L('t1/l2.json'), (j) => {
    const e = ex(j, 'e2'); e.text = 'Emma [[1]] to run every morning.'; e.blanks[0].accept = ['uses'];
  }) },
  { name: 'enunciado mostra a resposta', expect: 'o enunciado mostra a resposta', mutate: (r) => r(L('t1/l6.json'), (j) => { ex(j, 'e8').prompt = 'Complete com disappeared.'; }) },
  // ── manifesto, registro, arquivos e provas
  { name: 'newItems desatualizado', expect: 'newItems do manifesto (12)', mutate: (r) => r(SERIES, (j) => { j.topics[1].lessons[0].newItems = 12; }) },
  { name: 'registro desatualizado', expect: 'registro global desatualizado', mutate: (r) => r(REGISTRO, (j) => { j[0].term = 'used to (passado)'; }) },
  { name: 'Tópicos fora da grade aprovada', expect: 'Tópicos aprovados', mutate: (r) => r(SERIES, (j) => { j.topics = j.topics.filter((t: J) => t.id !== 'intermediario-t16'); }) },
  { name: 'proficiencyLevel errado', expect: 'id "intermediario" e proficiencyLevel "B1"', mutate: (r) => r(SERIES, (j) => { j.proficiencyLevel = 'B2'; }) },
  { name: 'lição fora do manifesto', expect: 'arquivo de lição fora do manifesto', mutate: (_r, root) => {
    fs.copyFileSync(path.join(root, L('t1/l6.json')), path.join(root, L('t1/l7.json')));
  } },
  { name: 'orientação com frase', expect: 'orientação não tem frases nem diálogos', mutate: (r) => r(L('t00/l1.json'), (j) => {
    j.sentences = [{ id: 't00-s1', target: 'I used to study English.', translation: 'Eu estudava inglês.' }];
  }) },
  { name: 'mídia proibida no pacote', expect: 'mídia proibida no pacote', mutate: (_r, root) => { fs.writeFileSync(path.join(root, 'content/en/foto.png'), 'x'); } },
  { name: 'prova fora do manifesto', expect: 'arquivo de prova fora do manifesto', mutate: (_r, root) => {
    fs.mkdirSync(path.join(root, 'content/en/exams/mock'), { recursive: true });
    fs.writeFileSync(path.join(root, 'content/en/exams/mock/b1-preliminary-3.json'), '{}');
  } },
  // ── Lote 1 (T2 a T4): gates na fronteira de cada lição, erros do Tópico, trilha e elenco
  { name: 'be able to no T2-l6', expect: 'be able to / manage to (T3-l1) antes da hora', mutate: setS('t2/l6.json', 't2l6-s5', 'I was able to finish the book.') },
  { name: 'manage to no T2-l5', expect: 'be able to / manage to (T3-l1) antes da hora', mutate: setS('t2/l5.json', 't2l5-s15', 'Luckily, I managed to finish it.') },
  { name: 'want + objeto + to no T3-l1', expect: 'verbo + objeto + to (T3-l2) antes da hora', mutate: setS('t3/l1.json', 't3l1-s10', 'Tom wants me to lead the team.') },
  { name: 'make + objeto + verbo no T3-l1', expect: 'make + objeto + verbo (T3-l2) antes da hora', mutate: setS('t3/l1.json', 't3l1-s10', 'My boss made me work late.') },
  { name: 'pergunta indireta no T3-l2', expect: 'pergunta indireta (T3-l3) antes da hora', mutate: setS('t3/l2.json', 't3l2-s15', 'Could you tell me where the station is?') },
  { name: 'relativa com who no T3-l6', expect: 'oração relativa com who/that (T4-l1) antes da hora', mutate: setS('t3/l6.json', 't3l6-s3', 'I have a friend who lives in Pilsen.') },
  { name: 'relativa com which no T4-l1', expect: 'oração relativa com which (T4-l2) antes da hora', mutate: setS('t4/l1.json', 't4l1-s16', 'This is the laptop which I bought.') },
  { name: 'relativa com whose no T4-l2', expect: 'oração relativa com whose (T4-l3) antes da hora', mutate: setS('t4/l2.json', 't4l2-s12', "That's the artist whose mural I love.") },
  { name: 'relativa com where no T4-l2', expect: 'oração relativa com where (T4-l3) antes da hora', mutate: setS('t4/l2.json', 't4l2-s12', 'This is the street where I lived.') },
  { name: 'relativa com when no T4-l1', expect: 'oração relativa com when (T4-l3) antes da hora', mutate: setS('t4/l1.json', 't4l1-s16', 'I remember the day when we met.') },
  { name: 'look it up (pronome no meio) no T4-l2', expect: 'phrasal verb separável com pronome no meio (T9-l2) antes da hora', mutate: setS('t4/l2.json', 't4l2-s12', 'Look it up online.') },
  { name: 'passiva no T4-l6', expect: 'passiva (be + made) antes da hora', mutate: setS('t4/l6.json', 't4l6-s5', 'Tacos are made in the truck.') },
  { name: 'the mug that I bought it (T4)', expect: 'o objeto não se repete', mutate: setS('t4/l2.json', 't4l2-s12', 'This is the mug that I bought it.') },
  { name: 'the colleague which (T4)', expect: 'para pessoas, who/that', mutate: setS('t4/l3.json', 't4l3-s15', 'Emma is the colleague which sits next to me.') },
  { name: 'look forward to hear (T3-l4)', expect: 'look forward to + -ing', mutate: setS('t3/l4.json', 't3l4-s4', 'I look forward to hear from you.') },
  { name: 'tell me where is (T3-l3)', expect: 'pergunta indireta/relatada fica na ordem direta', mutate: setS('t3/l3.json', 't3l3-s9', 'Can you tell me where is the entrance?') },
  { name: 'made me to (T3-l2)', expect: 'make/let + objeto + verbo sem to', mutate: setS('t3/l2.json', 't3l2-s15', 'My boss made me to stay late.') },
  { name: 'ordem da trilha no T2 (53 × 54)', expect: 'ordem da trilha: o item 53 é "put out", não "burn down"', mutate: (r) => r(L('t2/l4.json'), (j) => { voc(j, 'v3-put-out').term = 'burn down'; }) },
  { name: 'Carmen no T4-l6', expect: 'personagem fora do elenco fixo neste Tópico: carmen', mutate: swapSpeaker('t4/l6.json', 'sam', ['carmen', 'Carmen', 'female']) },
  { name: 'idade incoerente (Bia no T3)', expect: 'idade incoerente: bia tem 27 anos no T3', mutate: setS('t3/l1.json', 't3l1-s10', 'Bia is twenty-eight.') },
  { name: 'dia da semana errado (T4)', expect: 'dia da semana errado: March 17, 2028 é friday', mutate: (r) => r(L('t4/l1.json'), (j) => {
    const s = sent(j, 't4l1-s16'); s.target = 'We met on Monday, March 17.'; s.audio = { ttsText: 'We met on Monday, March seventeenth.' };
  }) },
  { name: 'vocábulo do A2 no Lote 1 (customer)', expect: 'vocábulo já ensinado (A2', mutate: (r) => r(L('t4/l6.json'), (j) => { voc(j, 'v3-dancer').term = 'customer'; }) },
  // ── Lote 2 (T5 a T7): gates na fronteira de cada lição, erros do Tópico, trilha, elenco e 2028
  { name: 'passiva do passado no T5-l1', expect: 'passiva do passado (be + built) antes da hora', mutate: setS('t5/l1.json', 't5l1-s16', 'The bridge was built in Chicago.') },
  { name: 'passiva com modal no T5-l2', expect: 'passiva com modal antes da hora', mutate: setS('t5/l2.json', 't5l2-s14', 'Tickets can be paid online.') },
  { name: 'would hipotético no T5-l6', expect: 'would hipotético (2º condicional) antes da hora', mutate: setS('t5/l6.json', 't5l6-s5', 'If I had money, I would buy this tower.') },
  { name: "'d hipotético no T5-l5", expect: "'d + buy (would hipotético) antes da hora", mutate: setS('t5/l5.json', 't5l5-s17', "I'd buy the painting.") },
  { name: 'unless no T6-l2', expect: 'unless (T6-l3) antes da hora', mutate: setS('t6/l2.json', 't6l2-s14', 'We will go unless it rains.') },
  { name: 'would rather no T6-l3', expect: 'would rather / Would you mind…? (T6-l4) antes da hora', mutate: setS('t6/l3.json', 't6l3-s10', "I'd rather stay home.") },
  { name: 'Do you mind if no T6-l3', expect: 'would rather / Would you mind…? (T6-l4) antes da hora', mutate: setS('t6/l3.json', 't6l3-s10', 'Do you mind if I open the window?') },
  { name: 'discurso indireto no T6-l6', expect: 'discurso indireto (T7-l1) antes da hora', mutate: setS('t6/l6.json', 't6l6-s5', 'Bia said she was tired.') },
  { name: 'pergunta relatada no T7-l2', expect: 'pergunta relatada (T7-l3) antes da hora', mutate: setS('t7/l2.json', 't7l2-s9', 'She asked me where I lived.') },
  { name: 'ordem com not to no T7-l3', expect: 'ordem relatada com not to (T7-l4) antes da hora', mutate: setS('t7/l3.json', 't7l3-s11', 'She told me not to wait.') },
  { name: 'dedução com must be no T7-l6', expect: "dedução com must/can't be (T8-l1) antes da hora", mutate: setS('t7/l6.json', 't7l6-s4', 'She must be tired.') },
  { name: 'It was happened (T5)', expect: 'happen não tem passiva', mutate: setS('t5/l5.json', 't5l5-s17', 'The crime was happened at night.') },
  { name: 'was build (T5)', expect: 'passiva pede o particípio', mutate: setS('t5/l2.json', 't5l2-s14', 'The house was build in 1929.') },
  { name: 'If I would (T6)', expect: 'depois de if, sem would', mutate: setS('t6/l1.json', 't6l1-s13', 'If I would win, I would buy a car.') },
  { name: "unless it doesn't (T6)", expect: 'unless já é negativo', mutate: setS('t6/l3.json', 't6l3-s10', "We'll go unless it doesn't rain.") },
  { name: 'Would you mind to (T6-l4)', expect: 'mind + -ing', mutate: setS('t6/l4.json', 't6l4-s10', 'Would you mind to open the window?') },
  { name: "I'd rather to (T6-l4)", expect: 'would rather + verbo sem to', mutate: setS('t6/l4.json', 't6l4-s10', "I'd rather to stay home.") },
  { name: 'He said me (T7)', expect: 'say não leva objeto direto', mutate: setS('t7/l1.json', 't7l1-s16', 'He said me that he was tired.') },
  { name: 'She told that (T7)', expect: 'tell pede objeto', mutate: setS('t7/l1.json', 't7l1-s16', 'She told that she was happy.') },
  { name: 'asked me where was (T7-l3)', expect: 'pergunta indireta/relatada fica na ordem direta', mutate: setS('t7/l3.json', 't7l3-s11', 'He asked me where was the bank.') },
  { name: 'She said me to wait (T7-l4)', expect: 'say não leva objeto direto', mutate: setS('t7/l4.json', 't7l4-s14', 'She said me to wait.') },
  { name: 'ordem da trilha no T5 (61 × 62)', expect: 'ordem da trilha: o item 62 é "pull down", não "fill up"', mutate: (r) => r(L('t5/l2.json'), (j) => { voc(j, 'v3-pull-down').term = 'fill up'; }) },
  { name: 'Carmen no T7-l6', expect: 'personagem fora do elenco fixo neste Tópico: carmen', mutate: swapSpeaker('t7/l6.json', 'tom', ['carmen', 'Carmen', 'female']) },
  { name: 'idade incoerente (Bia no T5)', expect: 'idade incoerente: bia tem 27 anos no T5', mutate: setS('t5/l1.json', 't5l1-s16', 'Bia is twenty-eight.') },
  { name: 'dia da semana errado (T7)', expect: 'dia da semana errado: June 9, 2028 é friday', mutate: (r) => r(L('t7/l1.json'), (j) => {
    const s = sent(j, 't7l1-s16'); s.target = 'The party is on Thursday, June 9.'; s.audio = { ttsText: 'The party is on Thursday, June ninth.' };
  }) },
  { name: 'vocábulo do A1 no Lote 2 (teacher)', expect: 'vocábulo já ensinado (A1', mutate: (r) => r(L('t7/l6.json'), (j) => { voc(j, 'v3-principal').term = 'teacher'; }) },
  { name: 'vocábulo repetido no Nível (T5 × T7)', expect: 'vocábulo repetido no Nível', mutate: (r) => r(L('t7/l1.json'), (j) => { voc(j, 'v3-gossip').term = 'skyscraper'; }) },
  // ── Lote 3 (T8 a T10): gates na fronteira de cada lição, erros do Tópico, trilha, elenco e 2028
  { name: 'ought to no T8-l1', expect: 'ought to / had better (T8-l2) antes da hora', mutate: setS('t8/l1.json', 't8l1-s16', 'You ought to rest.') },
  { name: 'reflexivo no T8-l2', expect: 'pronomes reflexivos (T8-l3) antes da hora', mutate: setS('t8/l2.json', 't8l2-s16', 'I hurt myself.') },
  { name: 'both of no T8-l3', expect: 'each/both/either/neither of (T8-l4) antes da hora', mutate: setS('t8/l3.json', 't8l3-s16', 'Both of them are tired.') },
  { name: 'phrasal verb com pronome no meio no T9-l1', expect: 'phrasal verb separável com pronome no meio (T9-l2) antes da hora', mutate: setS('t9/l1.json', 't9l1-s16', 'I will take it back.') },
  { name: 'question tag no T9-l2', expect: 'question tag (T9-l3) antes da hora', mutate: setS('t9/l2.json', 't9l2-s16', "It's cheap, isn't it?") },
  { name: 'have something done no T9-l3', expect: 'have/get something done (T9-l4) antes da hora', mutate: setS('t9/l3.json', 't9l3-s16', 'I had my hair cut.') },
  { name: 'remember + -ing no T10-l6', expect: 'remember/stop/try + -ing ou to (T11-l1) antes da hora', mutate: setS('t10/l6.json', 't10l6-s6', 'I remember seeing her.') },
  { name: 'so that no T10-l5', expect: 'in order to / so that (T11-l4) antes da hora', mutate: setS('t10/l5.json', 't10l5-s16', 'We left early so that we could sleep.') },
  { name: "He mustn't be (T8)", expect: "dedução negativa: can't be", mutate: setS('t8/l1.json', 't8l1-s16', "That mustn't be Tom.") },
  { name: "You'd better to (T8)", expect: 'had better + verbo sem to', mutate: setS('t8/l2.json', 't8l2-s2', "You'd better to go to bed.") },
  { name: 'You ought sleep (T8)', expect: 'ought to + verbo', mutate: setS('t8/l2.json', 't8l2-s1', 'You ought sleep more.') },
  { name: 'I hurt me (T8)', expect: 'mesmo sujeito e objeto pede reflexivo', mutate: setS('t8/l3.json', 't8l3-s14', 'I hurt me when I fell.') },
  { name: "Neither of them don't (T8)", expect: 'neither já é negativo', mutate: setS('t8/l4.json', 't8l4-s5', "Neither of them don't sleep well.") },
  { name: 'so much expensive (T9)', expect: 'so + adjetivo (sem much)', mutate: setS('t9/l1.json', 't9l1-s1', 'The lamp was so much expensive.') },
  { name: 'take back it (T9)', expect: 'com pronome, o phrasal verb separá', mutate: setS('t9/l2.json', 't9l2-s1', "These shoes are too tight. I'll take back them.") },
  { name: 'very fantastic (T10)', expect: 'adjetivo extremo pede absolutely/really', mutate: setS('t10/l1.json', 't10l1-s1', 'The movie was very fantastic!') },
  { name: 'I prefer more (T10)', expect: 'prefer já compara', mutate: setS('t10/l2.json', 't10l2-s1', 'I prefer more comedies.') },
  { name: 'too tired for go (T10)', expect: 'too + adjetivo + to', mutate: setS('t10/l3.json', 't10l3-s1', 'I was too tired for go to the concert.') },
  { name: 'ordem da trilha no T8 (70 × 71)', expect: 'ordem da trilha: o item 71 é "calm down", não "warm up"', mutate: (r) => r(L('t8/l2.json'), (j) => { voc(j, 'v3-calm-down').term = 'warm up'; }) },
  { name: 'Kate fora do T8-l5', expect: 'personagem fora do elenco fixo neste Tópico: kate', mutate: swapSpeaker('t8/l4.json', 'emma', ['kate', 'Kate', 'female']) },
  { name: 'idade incoerente (Bia no T8)', expect: 'idade incoerente: bia tem 28 anos no T8', mutate: setS('t8/l1.json', 't8l1-s16', 'Bia is twenty-seven.') },
  { name: 'dia da semana errado (T10)', expect: 'dia da semana errado: September 23, 2028 é saturday', mutate: (r) => r(L('t10/l1.json'), (j) => {
    const s = sent(j, 't10l1-s12'); s.target = 'The festival is on Sunday, September 23.'; s.audio = { ttsText: 'The festival is on Sunday, September twenty-third.' };
  }) },
  { name: 'vocábulo do A1 no Lote 3 (pharmacy)', expect: 'vocábulo já ensinado (A1', mutate: (r) => r(L('t8/l5.json'), (j) => { voc(j, 'v3-prescription').term = 'pharmacy'; }) },
  { name: 'vocábulo repetido no Nível (T8 × T10)', expect: 'vocábulo repetido no Nível', mutate: (r) => r(L('t10/l1.json'), (j) => { voc(j, 'v3-plot').term = 'therapist'; }) },
  // ── Lote 4 (T11 a T13): gates na fronteira de cada lição, erros do Tópico, trilha, elenco (Carmen) e 2028
  { name: 'without + -ing no T11-l1', expect: 'preposição + -ing (T11-l2) antes da hora', mutate: setS('t11/l1.json', 't11l1-s16', 'He left without paying.') },
  { name: 'so that no T11-l3', expect: 'in order to / so that (T11-l4) antes da hora', mutate: setS('t11/l3.json', 't11l3-s16', "I backed up my files so that I wouldn't lose them.") },
  { name: 'passiva com will be no T12-l1', expect: 'passiva com will be + particípio antes da hora', mutate: setS('t12/l1.json', 't12l1-s16', 'A new park will be built.') },
  { name: 'although no T13-l6', expect: 'although / even though / however (T14-l2) antes da hora', mutate: setS('t13/l6.json', 't13l6-s6', 'Although it was late, we were happy.') },
  { name: 'un- antes do T11-l3 (unfair no T11-l2)', expect: 'palavra fora da lista branca "unfair"', mutate: setS('t11/l2.json', 't11l2-s16', "It's unfair.") },
  { name: 'without say (T11)', expect: 'preposição + -ing: without saying', mutate: setS('t11/l2.json', 't11l2-s1', 'He left the meeting without say anything.') },
  { name: 'for to (T11)', expect: 'finalidade: to / in order to (sem for)', mutate: setS('t11/l4.json', 't11l4-s5', 'She called the bank for to ask about the message.') },
  { name: 'unpossible (T11)', expect: 'impossible (não unpossible)', mutate: setS('t11/l3.json', 't11l3-s8', "It's unpossible to pay twice.") },
  { name: 'as soon as I will (T12)', expect: 'depois de when/before/after/until/as soon as, presente', mutate: setS('t12/l3.json', 't12l3-s1', "I'll call you as soon as I will arrive.") },
  { name: 'will be build (T12)', expect: 'passiva pede o particípio', mutate: setS('t12/l2.json', 't12l2-s1', 'A new park will be build near the river.') },
  { name: 'My luggages (T13)', expect: 'incontável não tem plural', mutate: setS('t13/l2.json', 't13l2-s6', 'My luggages are lost.') },
  { name: 'relativa explicativa (T13)', expect: 'oração relativa explicativa (B2)', mutate: setS('t13/l5.json', 't13l5-s4', 'Chapala, which is near Guadalajara, is famous for its lake.') },
  { name: 'ordem da trilha no T11 (80 × 81)', expect: 'ordem da trilha: o item 80 é "log in", não "sign up"', mutate: (r) => r(L('t11/l1.json'), (j) => { voc(j, 'v3-log-in').term = 'sign up'; }) },
  { name: 'ordem da trilha no T13 (84 × 85)', expect: 'ordem da trilha: o item 84 é "set off", não "see off"', mutate: (r) => r(L('t13/l1.json'), (j) => { voc(j, 'v3-set-off').term = 'see off'; }) },
  { name: 'Carmen fora do T13 (T12)', expect: 'personagem fora do elenco fixo neste Tópico: carmen', mutate: swapSpeaker('t12/l1.json', 'emma', ['carmen', 'Carmen', 'female']) },
  { name: 'Kate no T13', expect: 'personagem fora do elenco fixo neste Tópico: kate', mutate: swapSpeaker('t13/l1.json', 'rafa', ['kate', 'Kate', 'female']) },
  { name: 'idade incoerente (Emma com 32 no T12)', expect: 'idade incoerente: emma tem 30 ou 31 anos no T12', mutate: setS('t12/l1.json', 't12l1-s16', 'Emma is thirty-two.') },
  { name: 'idade incoerente (Rafa com 30 no T13)', expect: 'idade incoerente: rafa tem 29 anos no T13', mutate: setS('t13/l1.json', 't13l1-s16', 'Rafa is thirty.') },
  { name: 'dia da semana errado (T13)', expect: 'dia da semana errado: November 1, 2028 é wednesday', mutate: (r) => r(L('t13/l3.json'), (j) => {
    const s = sent(j, 't13l3-s1'); s.target = 'The Day of the Dead starts on Thursday, November 1.'; s.audio = { ttsText: 'The Day of the Dead starts on Thursday, November first.' };
  }) },
  { name: 'vocábulo do A2 no Lote 4 (luggage)', expect: 'vocábulo já ensinado (A2', mutate: (r) => r(L('t13/l2.json'), (j) => { voc(j, 'v3-carousel').term = 'luggage'; }) },
  { name: 'vocábulo repetido no Nível (T11 × T13)', expect: 'vocábulo repetido no Nível', mutate: (r) => r(L('t13/l1.json'), (j) => { voc(j, 'v3-airline').term = 'notification'; }) },
  // ── Lote 5 (T14 a T16, Exame e Simulados): gates, erros do Tópico, trilha, elenco (Kate), 2028, T16, Exame e Simulados
  { name: 'although no T14-l1', expect: 'although / even though / however (T14-l2) antes da hora', mutate: setS('t14/l1.json', 't14l1-s16', 'Although it was late, we stayed.') },
  { name: 'So do I no T14-l3', expect: 'So do I / Neither do I (T14-l4) antes da hora', mutate: setS('t14/l3.json', 't14l3-s16', 'I love jazz. So do I.') },
  { name: 'Although…, but (T14)', expect: 'although não leva but na outra oração', mutate: setS('t14/l2.json', 't14l2-s2', "Although it's very small, but I love my studio.") },
  { name: 'In my opinion, I think (T14)', expect: 'escolha um: In my opinion… ou I think…', mutate: setS('t14/l1.json', 't14l1-s1', 'In my opinion, I think working from home is better.') },
  { name: "I'm agree (T14)", expect: 'agree é verbo: I agree', mutate: setS('t14/l1.json', 't14l1-s3', "I'm agree with you.") },
  { name: 'Me too depois de negativa (T14)', expect: 'resposta a uma negativa pede Me neither', mutate: (r) => r(L('t14/l4.json'), (j) => {
    j.situations[0].lines.find((x: J) => x.id === 't14l4-d1-4').target = 'Me too. And I can\'t stand pizza with pineapple!';
  }) },
  { name: 'despite no B1 (T14)', expect: 'despite / in spite of (B2', mutate: setS('t14/l2.json', 't14l2-s15', 'Despite the rain, Sam opened the truck.') },
  { name: '3º condicional no T15', expect: 'modal perfeito / 3º condicional (B2)', mutate: setS('t15/l2.json', 't15l2-s5', 'If I had known, I would have studied more.') },
  { name: 'ordem da trilha no T14 (87 × 88)', expect: 'ordem da trilha: o item 87 é "sort out", não "point out"', mutate: (r) => r(L('t14/l1.json'), (j) => { voc(j, 'v3-sort-out').term = 'point out'; }) },
  { name: 'Kate fora do T14-l6 (T14-l5)', expect: 'personagem fora do elenco fixo neste Tópico: kate', mutate: swapSpeaker('t14/l5.json', 'linda', ['kate', 'Kate', 'female']) },
  { name: 'Carmen no T15', expect: 'personagem fora do elenco fixo neste Tópico: carmen', mutate: swapSpeaker('t15/l1.json', 'emma', ['carmen', 'Carmen', 'female']) },
  { name: 'idade incoerente (Rafa com 31 no T15)', expect: 'idade incoerente: rafa tem 29 ou 30 anos no T15', mutate: setS('t15/l6.json', 't15l6-s5', 'Rafa is thirty-one.') },
  { name: 'dia da semana errado (12/12/2028)', expect: 'dia da semana errado: December 12, 2028 é tuesday', mutate: (r) => r(L('t15/l6.json'), (j) => {
    const s = sent(j, 't15l6-s6'); s.target = "Rafa's party is on Monday, December 12."; s.audio = { ttsText: "Rafa's party is on Monday, December twelfth." };
  }) },
  { name: 'Ação de Graças fora da quinta (T14)', expect: 'dia da semana errado: November 23, 2028 é thursday', mutate: (r) => r(L('t14/l6.json'), (j) => {
    const s = sent(j, 't14l6-s7'); s.target = 'Thanksgiving is on Friday, November 23.'; s.audio = { ttsText: 'Thanksgiving is on Friday, November twenty-third.' };
  }) },
  { name: 'T16: marco desatualizado', expect: 'marco desatualizado', mutate: (r) => r(L('t16/l1.json'), (j) => {
    const b = j.grammar[0].blocks[0]; b.md = b.md.replace(/\d+ lições de estudo/, '89 lições de estudo');
  }) },
  { name: 'T16: sem Speaking, Parte 4', expect: 'falta o roteiro de autoavaliação', mutate: (r) => r(L('t16/l1.json'), (j) => {
    j.grammar.forEach((g: J) => g.blocks.forEach((b: J) => { if (b.md) b.md = b.md.split('Speaking, Parte 4').join('Speaking, final'); }));
  }) },
  { name: 'T16: sem a ponte do item 91', expect: 'ponte para o B2: a trilha continua do item 91', mutate: (r) => r(L('t16/l1.json'), (j) => {
    j.grammar.forEach((g: J) => g.blocks.forEach((b: J) => { if (b.md) b.md = b.md.split('item 91').join('próximo item'); }));
  }) },
  { name: 'Exame: XP diferente de 100', expect: 'o Exame vale 100 XP', mutate: (r) => r(SERIES, (j) => { j.exam.xp = 90; }) },
  { name: 'Exame: sorteio fora do formato', expect: 'formato aprovado: 20 questões, 15 min', mutate: (r) => r(EXAM, (j) => { j.sections[0].draw = 25; }) },
  { name: 'Exame: conteúdo próprio incompleto', expect: 'conteúdo próprio: 8 textos × 3 questões + 10 diálogos × 2 questões = 44 (tem 43)', mutate: (r) => r(EXAM, (j) => {
    j.exercises = j.exercises.filter((e: J) => e.id !== 'ex-r1-q3'); j.sections[1].exerciseIds = j.sections[1].exerciseIds.filter((x: string) => x !== 'ex-r1-q3');
  }) },
  { name: 'Exame: Kate no diálogo próprio', expect: 'personagem fora do elenco fixo: Kate', mutate: (r) => r(EXAM, (j) => {
    const s = j.sentences.find((x: J) => x.id === 'ex-l8'); s.target = s.target.replace('Tom: ', 'Kate: ');
  }) },
  { name: 'Exame: ttsText com algarismos', expect: 'ttsText com algarismos', mutate: (r) => r(EXAM, (j) => {
    const s = j.sentences.find((x: J) => x.id === 'ex-l1'); s.audio.ttsText = s.audio.ttsText.replace('before six', 'before 6');
  }) },
  { name: 'Exame: questão copiada alterada', expect: 'questão copiada difere da lição de origem', mutate: (r) => r(EXAM, (j) => {
    const e = j.exercises.find((x: J) => x.id === 't14l1-e1'); e.explanation = 'Outra explicação.';
  }) },
  { name: 'Exame: escuta com 3 reproduções', expect: 'escuta do Exame com maxPlays: 2', mutate: (r) => r(EXAM, (j) => { j.exercises.find((x: J) => x.id === 'ex-l1-q1').maxPlays = 3; }) },
  { name: 'Simulado: sem o aviso de não oficial', expect: 'falta o aviso obrigatório', mutate: (r) => r(MOCK(1), (j) => { j.instructions = j.instructions.split('Não oficial').join('Oficial'); }) },
  { name: 'Simulado: Writing e Speaking sem "fora da nota"', expect: 'as instruções precisam dizer que Writing e Speaking ficam fora da nota', mutate: (r) => r(MOCK(2), (j) => {
    j.instructions = j.instructions.split('Fora da nota').join('Também').split('fora da nota').join('também');
  }) },
  { name: 'Simulado: nota de aprovação 60', expect: 'total aprovado: 75 min, 70/100', mutate: (r) => r(MOCK(1), (j) => { j.passPercent = 60; }) },
  { name: 'Simulado: parte com questão a menos (rp1)', expect: 'rp1: 5 questões (tem 4)', mutate: (r) => r(MOCK(1), (j) => {
    j.exercises = j.exercises.filter((e: J) => e.id !== 'rp1-q5'); j.sections[0].exerciseIds = j.sections[0].exerciseIds.filter((x: string) => x !== 'rp1-q5');
  }) },
  { name: 'Simulado: figura fora da Listening Parte 1', expect: 'figura só na Listening Parte 1', mutate: (r) => r(MOCK(1), (j) => {
    j.exercises.find((e: J) => e.id === 'lp2-q1').figure = { src: 'exams/mock/figures/b1-preliminary-1-lp1-q1-a.svg', alt: 'Relógio marcando 8h30.' };
  }) },
  { name: 'Simulado: Parte 6 com palavra de conteúdo', expect: 'Parte 6: só palavra gramatical (não "house")', mutate: (r) => r(MOCK(2), (j) => { j.exercises.find((e: J) => e.id === 'rp6-q1').blanks[0].accept = ['house']; }) },
  { name: 'Simulado: Parte 2 com resposta repetida', expect: 'rp2: cada opção é resposta de uma questão só', mutate: (r) => r(MOCK(1), (j) => {
    j.exercises.find((e: J) => e.id === 'rp2-q2').correct = [...j.exercises.find((e: J) => e.id === 'rp2-q1').correct];
  }) },
  { name: 'Simulado: texto repetido entre os Simulados', expect: 'texto repetido do Simulado b1-preliminary-1', mutate: (r, root) => {
    const m1 = JSON.parse(fs.readFileSync(path.join(root, MOCK(1)), 'utf8'));
    const p = m1.exercises.find((e: J) => e.id === 'rp1-q1').passage;
    r(MOCK(2), (j) => { j.exercises.find((e: J) => e.id === 'rp1-q1').passage = p; });
  } },
  { name: 'Simulado: texto já usado nas lições', expect: 'texto já usado nas lições do B1', mutate: (r) => r(MOCK(2), (j) => { j.exercises.find((e: J) => e.id === 'rp1-q2').passage = 'We need to sort out this problem today.'; }) },
  { name: 'Simulado: Kate no áudio', expect: 'personagem fora do elenco fixo: Kate', mutate: (r) => r(MOCK(2), (j) => {
    const s = j.sentences.find((x: J) => x.id === 'b1-preliminary-2-lp2-3'); s.target = s.target.replace('Tom: ', 'Kate: ');
  }) },
  { name: 'Simulado: escuta com 3 reproduções', expect: 'escuta com maxPlays: 2', mutate: (r) => r(MOCK(1), (j) => { j.exercises.find((e: J) => e.id === 'lp4-q1').maxPlays = 3; }) },
  { name: 'Simulado: SVG com fundo branco', expect: 'fundo/cor branca fixa', mutate: (_r, root) => {
    const f = path.join(root, 'content/en/exams/mock/figures/b1-preliminary-2-lp1-q1-a.svg');
    fs.writeFileSync(f, fs.readFileSync(f, 'utf8').replace('<g ', '<rect x="0" y="0" width="10" height="10" fill="#fff"/><g '));
  } },
  { name: 'Simulado: figura sem uso', expect: 'figura sem uso: b1-preliminary-1-extra.svg', mutate: (_r, root) => {
    fs.copyFileSync(path.join(root, 'content/en/exams/mock/figures/b1-preliminary-1-lp1-q1-a.svg'), path.join(root, 'content/en/exams/mock/figures/b1-preliminary-1-extra.svg'));
  } },
  { name: 'Simulado: alternativa certa da Listening sempre na mesma posição', expect: 'a alternativa C nunca é a certa', mutate: (r) => r(MOCK(1), (j) => {
    j.exercises.filter((e: J) => e.type === 'listening' && e.mode === 'choose_text').forEach((e: J) => { if (e.correct[0] === 2) { const [a, , c] = e.options; e.options[0] = c; e.options[2] = a; e.correct = [0]; if (e.optionFigures) { const f = e.optionFigures; [f[0], f[2]] = [f[2], f[0]]; } } });
  }) },
  { name: 'Simulados ausentes', expect: 'o B1 tem 2 Simulados (b1-preliminary-1 e b1-preliminary-2)', mutate: (r) => r('content/en/_producao/mock-exams-en-b1.json', (j) => { j.pop(); }) },
  { name: 'A2 ausente (--a2 errado)', expect: 'registro do A2 não encontrado', mutate: () => {}, args: (tmp) => ['--a2', path.join(tmp, 'nada')] },
];

/** Cópia recursiva simples (fs.cpSync derruba o Node 24 no Windows com acento no caminho, ex.: "Área de Trabalho"). */
function copyDir(src: string, dst: string) {
  fs.mkdirSync(dst, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const a = path.join(src, e.name), b = path.join(dst, e.name);
    if (e.isDirectory()) copyDir(a, b); else fs.writeFileSync(b, fs.readFileSync(a));
  }
}

let failed = 0;
const only = process.env.ONLY;
const run = only ? cases.filter((c) => new RegExp(only).test(c.name)) : cases;
const validate = (root: string, extra: string[] = []) =>
  spawnSync(process.execPath, [TSX, path.join(ROOT, 'tools/validate.ts'), '--strict', '--root', root, '--a1', A1, '--a2', A2, ...extra], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });

// controle: o pacote sem mutação precisa passar
const base = validate(ROOT);
if (base.status !== 0) {
  console.log(`✗ o pacote original não passa no --strict; corrija antes de testar\n${(base.stdout + base.stderr).split('\n').slice(-8).join('\n')}`);
  process.exit(1);
}

for (const c of run) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'alpha-en-b1-'));
  copyDir(path.join(ROOT, 'content'), path.join(tmp, 'content'));
  const rewrite: Rewrite = (rel, fn) => {
    const f = path.join(tmp, rel);
    const j = JSON.parse(fs.readFileSync(f, 'utf8'));
    fn(j);
    fs.writeFileSync(f, JSON.stringify(j, null, 2));
  };
  c.mutate(rewrite, tmp);
  const res = validate(tmp, c.args?.(tmp) ?? []);
  const out = res.stdout + res.stderr;
  const ok = res.status === 1 && out.includes(c.expect);
  if (!ok) failed++;
  console.log(`${ok ? '✓' : '✗ FALHOU'}  ${c.name}${ok ? '' : `\n    esperado: "${c.expect}"\n${out.split('\n').filter((x) => /^[✗⚠]/.test(x)).slice(0, 6).join('\n')}`}`);
  fs.rmSync(tmp, { recursive: true, force: true });
}
console.log(`\n${run.length - failed}/${run.length} erros injetados foram acusados`);
process.exit(failed ? 1 : 0);
