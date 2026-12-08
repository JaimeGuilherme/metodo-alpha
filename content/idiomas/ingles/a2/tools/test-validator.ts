/**
 * Teste negativo do validador do A2: injeta um erro por vez numa cópia do pacote e confere que
 * `validate.ts --strict` reprova com a mensagem esperada. O A1 é lido do lugar real (só leitura).
 *
 *   npx tsx tools/test-validator.ts            (todos os casos)
 *   ONLY="Helena|idade" npx tsx tools/test-validator.ts
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

const ROOT = path.resolve(import.meta.dirname, '..');
const A1 = path.resolve(ROOT, '..', 'a1', 'content', 'en');
const TSX = path.join(ROOT, 'node_modules', 'tsx', 'dist', 'cli.mjs');
const L = (rel: string) => `content/en/lessons/pre-intermediario/${rel}`;
const LEXICO = 'content/en/_producao/lexico-a2.json';
const SERIES = 'content/en/_producao/series-pre-intermediario.json';
const MOCKS = 'content/en/_producao/mock-exams-en-a2.json';
const MOCK1 = 'content/en/exams/mock/a2-key-1.json';
const MOCK2 = 'content/en/exams/mock/a2-key-2.json';
const EXAM = 'content/en/exams/progression/pre-intermediario.json';
type J = any;
type Rewrite = (f: string, fn: (j: J) => void) => void;
type Case = { name: string; expect: string; mutate: (r: Rewrite, root: string) => void };

const sent = (j: J, id: string) => j.sentences.find((s: J) => s.id === id);
const voc = (j: J, id: string) => j.vocabulary.find((v: J) => v.id === id);
const ex = (j: J, id: string) => j.exercises.find((e: J) => e.id === id);
const setS = (rel: string, id: string, target: string): Case['mutate'] => (r) => r(L(rel), (j) => { sent(j, id).target = target; });

const cases: Case[] = [
  // lista branca léxica
  { name: 'palavra nunca ensinada', expect: 'palavra fora da lista branca "volcano"', mutate: setS('t1/l1.json', 't1l1-s1', 'I was at the volcano yesterday.') },
  { name: '-ed antes do T1-l3', expect: 'palavra fora da lista branca "visited"', mutate: setS('t1/l1.json', 't1l1-s1', 'I visited Linda yesterday.') },
  { name: 'forma declarada fora da Gramática', expect: 'forma declarada "went" não aparece na Gramática', mutate: (r) => r(LEXICO, (j) => { j.lessons['pre-intermediario-t1-l1'].push('went'); }) },
  // concordância e erros típicos do aluno brasileiro
  { name: 'they was', expect: 'concordância do passado de be (you/we/they were)', mutate: setS('t1/l1.json', 't1l1-s2', 'They was in Chicago for the holidays.') },
  { name: 'I were', expect: 'concordância do passado de be (I/he/she/it was)', mutate: setS('t1/l1.json', 't1l1-s1', 'I were at home yesterday.') },
  { name: 'goed', expect: 'verbo irregular com -ed', mutate: setS('t1/l3.json', 't1l3-s1', 'We goed home on Christmas Day.') },
  { name: "didn't + passado", expect: "depois de did/didn't, o verbo fica na forma básica", mutate: setS('t1/l4.json', 't1l4-s4', "I didn't watched the news last night.") },
  { name: 'What did happen', expect: 'pergunta de sujeito sem did', mutate: setS('t1/l4.json', 't1l4-s7', 'What did happen on the weekend?') },
  { name: 'Yesterday I am', expect: 'tempo passado pede was/were', mutate: setS('t1/l1.json', 't1l1-s1', 'Yesterday I am at home.') },
  // estruturas do B1 e gates do A2
  { name: 'used to (B1)', expect: 'fora do A2: used to (B1)', mutate: setS('t1/l3.json', 't1l3-s7', 'Linda used to live in New York.') },
  { name: 'voz passiva (B1)', expect: 'fora do A2: voz passiva (be + invited)', mutate: setS('t1/l3.json', 't1l3-s4', 'Emma was invited to the party.') },
  { name: 'would condicional (B1)', expect: 'fora do A2: would (condicional, B1)', mutate: setS('t1/l3.json', 't1l3-s1', 'We would stay at home on Christmas Day.') },
  { name: 'past perfect (B1)', expect: 'fora do A2: past perfect (B1)', mutate: setS('t1/l3.json', 't1l3-s1', 'We had stayed at home on Christmas Day.') },
  { name: 'going to antes do T3', expect: 'going to (T3-l1) antes da hora', mutate: setS('t1/l3.json', 't1l3-s1', "We're going to stay at home on Christmas Day.") },
  { name: 'present perfect antes do T6', expect: 'present perfect (T6) antes da hora', mutate: setS('t1/l3.json', 't1l3-s1', 'We have stayed at home on Christmas Day.') },
  { name: 'past continuous antes do T2-l5', expect: 'past continuous (T2-l5) antes da hora', mutate: setS('t1/l3.json', 't1l3-s1', 'We were staying at home on Christmas Day.') },
  // unicidade contra o A1
  { name: 'vocábulo do A1', expect: 'vocábulo já ensinado no A1', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v2-alone').term = 'home'; }) },
  { name: 'cartão do A1', expect: 'já é cartão em A1', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 't1l1-s6').target = 'Welcome to the team!'; }) },
  { name: 'id do A1', expect: 'id de vocábulo já usado no A1', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v2-quiet').id = 'v-welcome'; }) },
  { name: 'vocábulo repetido no Nível', expect: 'vocábulo repetido no Nível', mutate: (r) => r(L('t1/l2.json'), (j) => { voc(j, 'v2-midnight').term = 'yesterday'; }) },
  // elenco e linha do tempo
  { name: 'Helena fora do T3-l6/T6', expect: 'personagem fora do elenco fixo neste Tópico: helena', mutate: (r) => r(L('t1/l1.json'), (j) => {
    const sit = j.situations[0];
    sit.speakers = sit.speakers.map((s: J) => (s.id === 'emma' ? { id: 'helena', name: 'Helena', voice: 'female' } : s));
    sit.lines.forEach((l: J) => { if (l.speaker === 'emma') l.speaker = 'helena'; });
  }) },
  { name: 'idade incoerente', expect: 'idade incoerente: bia tem 26', mutate: setS('t1/l1.json', 't1l1-s1', 'Bia is twenty-nine.') },
  // trilha phrasal-verbs
  { name: 'phrasal verb do A1', expect: 'phrasal verb do A1 (a trilha do A2 começa do 21)', mutate: (r) => r(L('t1/l4.json'), (j) => { voc(j, 'v2-wait-for').term = 'wake up'; }) },
  { name: 'ordem da trilha', expect: 'ordem da trilha: o item 22 é "get back"', mutate: (r) => r(L('t1/l5.json'), (j) => { voc(j, 'v2-get-back').term = 'give back'; }) },
  { name: 'contexto do phrasal verb fora do Anki', expect: 'a frase de contexto do phrasal verb precisa virar cartão', mutate: (r) => r(L('t1/l4.json'), (j) => {
    j.flashcards.auto.sentences = j.flashcards.auto.sentences.filter((x: string) => x !== 't1l4-s1');
  }) },
  // forma, Markdown e termos do aluno
  { name: '✗ em frase', expect: 'frase com marcador ✗/✓', mutate: setS('t1/l1.json', 't1l1-s1', '✗ I was at home yesterday.') },
  { name: '✗ em texto comum', expect: 'marcador ✗ só em callout', mutate: (r) => r(L('t1/l1.json'), (j) => { j.grammar[0].blocks[0].md += ' ✗ I were.'; }) },
  { name: 'Markdown em célula', expect: 'célula de tabela com Markdown', mutate: (r) => r(L('t1/l1.json'), (j) => { j.grammar[0].blocks[1].rows[0][1] = '**I was**'; }) },
  { name: '"curso" no texto do aluno', expect: 'não "curso"', mutate: (r) => r(L('t1/l1.json'), (j) => { ex(j, 'e1').prompt = 'Neste curso, complete a frase.'; }) },
  { name: 'IPA com g', expect: 'use ɡ, não g', mutate: (r) => r(L('t1/l5.json'), (j) => { voc(j, 'v2-gift').transliteration = '/gɪft/'; }) },
  { name: 'algarismos sem ttsText', expect: 'número em algarismos exige audio.ttsText', mutate: (r) => r(L('t1/l5.json'), (j) => { delete j.situations[1].lines[0].audio; }) },
  // Anki
  { name: 'frase de 3+ palavras fora do Anki', expect: 'frase com 3+ palavras fora da lista do Anki: t1l1-s1', mutate: (r) => r(L('t1/l1.json'), (j) => {
    j.flashcards.auto.sentences = j.flashcards.auto.sentences.filter((x: string) => x !== 't1l1-s1');
  }) },
  // exercícios
  { name: 'escuta diferente do áudio', expect: 'precisa ser idêntica ao áudio', mutate: (r) => r(L('t1/l3.json'), (j) => { ex(j, 'e9').options[0] = 'Bia tried the tacos.'; }) },
  { name: 'enunciado mostra a resposta', expect: 'o enunciado mostra a resposta', mutate: (r) => r(L('t1/l3.json'), (j) => { ex(j, 'e1').prompt = 'Complete com stayed.'; }) },
  { name: 'resposta aceita fora do escopo', expect: 'verbo irregular com -ed', mutate: (r) => r(L('t1/l3.json'), (j) => { ex(j, 'e1').blanks[0].accept.push('goed'); }) },
  // Lote 1 (T2 + T3): gates de estrutura e lista branca
  { name: 'T2 · irregular antes do T2-l1', expect: 'palavra fora da lista branca "went"', mutate: setS('t1/l1.json', 't1l1-s1', 'We went home yesterday.') },
  { name: 'T2 · past continuous no T2-l4', expect: 'past continuous (T2-l5) antes da hora', mutate: setS('t2/l4.json', 't2l4-s1', 'I was living in Belo Horizonte.') },
  { name: 'T2 · going to no T2-l6', expect: 'going to (T3-l1) antes da hora', mutate: setS('t2/l6.json', 't2l6-s1', 'Rafa is going to visit my best friend.') },
  { name: 'T3 · will antes do T3-l4', expect: 'palavra fora da lista branca "will"', mutate: setS('t3/l3.json', 't3l3-s3', 'Bia will have a dentist appointment on Monday.') },
  { name: 'T3 · might antes do T3-l5', expect: 'palavra fora da lista branca "might"', mutate: setS('t3/l4.json', 't3l4-s2', 'This box might be very heavy.') },
  { name: 'T3 · may modal no T3-l4', expect: 'may modal (T3-l5) antes da hora', mutate: setS('t3/l4.json', 't3l4-s2', 'This box may be very heavy.') },
  // Lote 1: voz convidada (Helena só no T3-l6 e no T6; o T3-l6 real passa no controle acima)
  { name: 'T3 · Helena no T3-l5', expect: 'personagem fora do elenco fixo neste Tópico: helena', mutate: (r) => r(L('t3/l5.json'), (j) => {
    const sit = j.situations[0];
    sit.speakers = sit.speakers.map((s: J) => (s.id === 'emma' ? { id: 'helena', name: 'Helena', voice: 'female' } : s));
    sit.lines.forEach((l: J) => { if (l.speaker === 'emma') l.speaker = 'helena'; });
  }) },
  { name: 'T3 · outro convidado no T3-l6', expect: 'personagem fora do elenco fixo neste Tópico: carlos', mutate: (r) => r(L('t3/l6.json'), (j) => {
    const sit = j.situations[0];
    sit.speakers = sit.speakers.map((s: J) => (s.id === 'helena' ? { id: 'carlos', name: 'Carlos', voice: 'male' } : s));
    sit.lines.forEach((l: J) => { if (l.speaker === 'helena') l.speaker = 'carlos'; });
  }) },
  { name: 'T3 · idade do Rafa', expect: 'idade incoerente: rafa tem 28', mutate: setS('t3/l5.json', 't3l5-s3', 'Rafa is twenty-nine.') },
  { name: 'T3 · ordem da trilha (27)', expect: 'ordem da trilha: o item 27 é "go away"', mutate: (r) => r(L('t3/l6.json'), (j) => { voc(j, 'v2-go-away').term = 'throw away'; }) },
  // Lote 1: erros típicos do passado (T2)
  { name: 'T2 · went to home', expect: 'home sem to', mutate: setS('t2/l1.json', 't2l1-s1', 'We went to home on Saturday night.') },
  { name: 'T2 · losed', expect: 'verbo irregular com -ed', mutate: setS('t2/l1.json', 't2l1-s2', 'We losed the tickets at the concert.') },
  { name: 'T2 · Who did call', expect: 'pergunta de sujeito sem did', mutate: setS('t2/l3.json', 't2l3-s2', 'Who did call you this morning?') },
  { name: 'T2 · in the end of', expect: 'no fim de algo é at the end of', mutate: setS('t2/l6.json', 't2l6-s3', 'The party was in the end of the week.') },
  { name: 'T2 · data à brasileira', expect: 'data em inglês', mutate: setS('t2/l4.json', 't2l4-s1', 'I was born in 2000, May.') },
  // Lote 1: erros típicos do futuro (T3)
  { name: 'T3 · I go to rent', expect: 'plano futuro pede going to', mutate: setS('t3/l3.json', 't3l3-s3', 'I go to rent an apartment.') },
  { name: 'T3 · falta o be', expect: "falta o be: I'm going to", mutate: setS('t3/l6.json', 't3l6-s8', "He going to cook dinner on Bia's birthday.") },
  { name: 'T3 · Is going to rain', expect: 'clima pede o sujeito it', mutate: setS('t3/l3.json', 't3l3-s2', 'Is going to rain tomorrow.') },
  { name: 'T3 · gonna', expect: 'gonna/wanna', mutate: setS('t3/l6.json', 't3l6-s1', "We're gonna go away for the weekend.") },
  { name: 'T3 · I meet Emma tomorrow', expect: 'compromisso marcado pede present continuous', mutate: setS('t3/l3.json', 't3l3-s2', 'I meet Emma for lunch tomorrow.') },
  { name: "T3 · I think it won't", expect: 'negue o think', mutate: setS('t3/l5.json', 't3l5-s2', "I think it won't rain tomorrow.") },
  { name: 'T3 · Probably he will', expect: 'probably vem depois de will', mutate: setS('t3/l5.json', 't3l5-s3', 'Probably he will come to the game.') },
  { name: 'T3 · Shall you', expect: 'shall só com I e we', mutate: setS('t3/l4.json', 't3l4-s3', 'Shall you carry it upstairs?') },
  // Lote 2 (T4 + T5 + T6): gates de estrutura e lista branca
  { name: 'T4 · comparativo -er antes do T4-l1', expect: 'palavra fora da lista branca "funnier"', mutate: setS('t3/l6.json', 't3l6-s3', 'Our guide was funnier.') },
  { name: 'T4 · more antes do T4-l2', expect: 'palavra fora da lista branca "more"', mutate: setS('t4/l1.json', 't4l1-s8', 'The kitchen is more modern.') },
  { name: 'T4 · superlativo -est antes do T4-l3', expect: 'palavra fora da lista branca "cheapest"', mutate: setS('t4/l2.json', 't4l2-s10', 'This map is the cheapest.') },
  { name: 'T5 · into antes do T5-l4', expect: 'palavra fora da lista branca "into"', mutate: setS('t5/l3.json', 't5l3-s14', 'Everything is into the box.') },
  { name: 'T6 · just antes do T6-l3', expect: 'just/already/yet com present perfect (T6-l3) antes da hora', mutate: setS('t6/l2.json', 't6l2-s14', "I've just taken a lot of photos.") },
  { name: 'T6 · since antes do T6-l4', expect: 'for/since com present perfect (T6-l4) antes da hora', mutate: setS('t6/l3.json', 't6l3-s10', 'Rafa has had a fish since Monday.') },
  { name: 'T6 · for/since fora do recorte do A2', expect: 'no A2, for/since só com be, live, know, work e have', mutate: setS('t6/l4.json', 't6l4-s4', "I've visited Emma since January.") },
  // Lote 2: voz convidada (Helena liberada em todo o T6; o T6 real passa no controle acima)
  { name: 'T6 · Helena no T5-l5', expect: 'personagem fora do elenco fixo neste Tópico: helena', mutate: (r) => r(L('t5/l5.json'), (j) => {
    const sit = j.situations[0];
    sit.speakers = sit.speakers.map((s: J) => (s.id === 'emma' ? { id: 'helena', name: 'Helena', voice: 'female' } : s));
    sit.lines.forEach((l: J) => { if (l.speaker === 'emma') l.speaker = 'helena'; });
  }) },
  { name: 'T6 · outro convidado no T6-l5', expect: 'personagem fora do elenco fixo neste Tópico: carlos', mutate: (r) => r(L('t6/l5.json'), (j) => {
    const sit = j.situations[0];
    sit.speakers = sit.speakers.map((s: J) => (s.id === 'helena' ? { id: 'carlos', name: 'Carlos', voice: 'male' } : s));
    sit.lines.forEach((l: J) => { if (l.speaker === 'helena') l.speaker = 'carlos'; });
  }) },
  { name: 'T6 · idade da Bia', expect: 'idade incoerente: bia tem 26 ou 27', mutate: setS('t6/l5.json', 't6l5-s1', 'Bia is twenty-eight.') },
  { name: 'T5 · ordem da trilha (29)', expect: 'ordem da trilha: o item 29 é "find out"', mutate: (r) => r(L('t5/l3.json'), (j) => { voc(j, 'v2-find-out').term = 'clean up'; }) },
  // Lote 2: comparações (T4)
  { name: 'T4 · more big', expect: 'adjetivo curto: bigger', mutate: setS('t4/l1.json', 't4l1-s4', 'This room is more big than my old room.') },
  { name: 'T4 · more better', expect: 'adjetivo curto: bigger', mutate: setS('t4/l2.json', 't4l2-s5', 'Is the train more better than the bus?') },
  { name: 'T4 · bigger that', expect: 'comparativo pede than', mutate: setS('t4/l1.json', 't4l1-s4', 'This room is bigger that my old room.') },
  { name: 'T4 · the most tall', expect: 'superlativo curto: the biggest', mutate: setS('t4/l3.json', 't4l3-s1', 'Willis Tower is the most tall tower in Chicago.') },
  { name: 'T4 · the tallest of Chicago', expect: 'superlativo + lugar pede in', mutate: setS('t4/l3.json', 't4l3-s1', 'Willis Tower is the tallest tower of Chicago.') },
  { name: 'T4 · too much expensive', expect: 'too + adjetivo (sem much)', mutate: setS('t4/l4.json', 't4l4-s3', 'Lincoln Park is too much expensive.') },
  { name: 'T4 · enough big', expect: 'adjetivo + enough: big enough', mutate: setS('t4/l4.json', 't4l4-s4', "The bedroom isn't enough big for my bed.") },
  { name: 'T4 · as bigger as', expect: 'igualdade: as big as', mutate: setS('t4/l4.json', 't4l4-s1', "This apartment is as bigger as Bia's apartment.") },
  { name: "T4 · I'm agree", expect: 'agree é verbo: I agree', mutate: setS('t4/l2.json', 't4l2-s8', "I'm agree with you.") },
  // Lote 2: quantidade, indefinidos e movimento (T5)
  { name: 'T5 · much people', expect: 'contável no plural pede many', mutate: setS('t5/l2.json', 't5l2-s11', 'There are much people on the train.') },
  { name: 'T5 · a few water', expect: 'incontável pede a little', mutate: setS('t5/l1.json', 't5l1-s4', 'Put a few water in the bowl.') },
  { name: 'T5 · enough of money', expect: 'enough + substantivo, sem of', mutate: setS('t5/l2.json', 't5l2-s5', 'Do you have enough of money for the rent?') },
  { name: "T5 · Nobody don't know", expect: 'nobody/nothing já é negativo', mutate: setS('t5/l3.json', 't5l3-s4', "Nobody don't know.") },
  { name: 'T5 · Everybody are', expect: 'everybody/someone pede verbo no singular', mutate: setS('t5/l3.json', 't5l3-s14', 'Everybody are in the kitchen.') },
  { name: "T5 · I don't know nothing", expect: 'dupla negativa', mutate: setS('t5/l3.json', 't5l3-s4', "I don't know nothing.") },
  { name: 'T5 · get in the bus', expect: 'ônibus, trem e avião: get on', mutate: setS('t5/l4.json', 't5l4-s1', 'Get in the bus, please.') },
  { name: 'T5 · need of', expect: 'need sem of', mutate: setS('t5/l5.json', 't5l5-s6', 'I needed of a truck for the move.') },
  // Lote 2: present perfect (T6)
  { name: 'T6 · Have you ever went', expect: 'present perfect pede o particípio', mutate: setS('t6/l2.json', 't6l2-s1', 'Have you ever went to New York?') },
  { name: 'T6 · since three years', expect: 'duração pede for', mutate: setS('t6/l4.json', 't6l4-s2', "I've worked there since three years.") },
  { name: 'T6 · I live here since', expect: "com since, use o present perfect", mutate: setS('t6/l4.json', 't6l4-s3', 'I live in Pilsen since I was a kid.') },
  { name: 'T6 · I have visited last year', expect: 'tempo definido pede past simple', mutate: setS('t6/l4.json', 't6l4-s6', 'I have visited New York last year.') },
  { name: 'T6 · I already have made', expect: 'just/already ficam entre have e o particípio', mutate: setS('t6/l3.json', 't6l3-s3', 'I already have made the bed.') },
  { name: "T6 · She's gone twice", expect: 'experiência (foi e voltou) pede been', mutate: setS('t6/l2.json', 't6l2-s2', 'Linda has gone to New York many times.') },
  // Lote 3 (T7 a T10): gates de estrutura e lista branca
  { name: 'T7 · should antes do T7-l4', expect: 'palavra fora da lista branca "should"', mutate: setS('t7/l3.json', 't7l3-s1', 'You should rest.') },
  { name: 'T7 · could antes do T7-l5', expect: 'palavra fora da lista branca "could"', mutate: setS('t7/l4.json', 't7l4-s4', 'I could swim very well.') },
  { name: 'T8 · -ly antes do T8-l2', expect: 'palavra fora da lista branca "quietly"', mutate: setS('t8/l1.json', 't8l1-s12', 'Emma spoke quietly.') },
  { name: 'T8 · mine antes do T8-l3', expect: 'palavra fora da lista branca "mine"', mutate: setS('t8/l2.json', 't8l2-s9', 'The cap is mine.') },
  { name: 'T10 · 1º condicional no T9-l5', expect: '1º condicional: if + presente, will (T10-l2) antes da hora', mutate: setS('t9/l5.json', 't9l5-s10', "If it rains, we'll take the ferry.") },
  { name: 'T10 · after + -ing no T10-l1', expect: 'before/after + -ing (T10-l2) antes da hora', mutate: setS('t10/l1.json', 't10l1-s5', 'After making tea, we talked for hours.') },
  { name: 'T9 · ordem da trilha (42)', expect: 'ordem da trilha: o item 42 é "check in"', mutate: (r) => r(L('t9/l3.json'), (j) => { voc(j, 'v2-check-in').term = 'check out'; }) },
  { name: 'T8 · idade da Emma', expect: 'idade incoerente: emma tem 29 ou 30', mutate: setS('t8/l6.json', 't8l6-s5', 'Emma is thirty-one.') },
  { name: 'T10 · idade do Rafa', expect: 'idade incoerente: rafa tem 28 ou 29', mutate: setS('t10/l4.json', 't10l4-s6', 'Rafa is thirty today.') },
  // Lote 3: modais e corpo (T7)
  { name: 'T7 · Tom have to', expect: 'he/she pede has to', mutate: setS('t7/l1.json', 't7l1-s1', 'Tom have to look after Ben and Lily.') },
  { name: 'T7 · must to', expect: 'depois de modal, o verbo vem sem to', mutate: setS('t7/l6.json', 't7l6-s5', 'You must to rest for three days.') },
  { name: "T7 · You don't must", expect: 'must não usa do', mutate: setS('t7/l6.json', 't7l6-s10', "You don't must go out this week.") },
  { name: 'T7 · should to', expect: 'depois de modal, o verbo vem sem to', mutate: setS('t7/l4.json', 't7l4-s2', 'You should to work out three times a week.') },
  { name: "T7 · I'm with headache", expect: '"estou com" dor/febre pede have', mutate: setS('t7/l4.json', 't7l4-s4', "I'm with headache.") },
  { name: 'T7 · Could you to', expect: 'Could you…? sem to', mutate: setS('t7/l5.json', 't7l5-s1', 'Could you to help me, please?') },
  { name: 'T7 · I could open it yesterday', expect: 'uma vez só que deu certo pede passado simples', mutate: setS('t7/l5.json', 't7l5-s3', 'I could open the file yesterday.') },
  { name: 'T7 · my foots', expect: 'plural irregular: feet, teeth', mutate: setS('t7/l3.json', 't7l3-s1', 'My foots hurt.') },
  { name: 'T7 · I broke the arm', expect: 'parte do corpo pede possessivo', mutate: setS('t7/l3.json', 't7l3-s1', 'Ben broke the arm.') },
  // Lote 3: sentimentos, advérbios, possessivos, verbo + to/-ing e too/either (T8)
  { name: "T8 · I'm boring", expect: 'como a pessoa se sente pede -ed', mutate: setS('t8/l1.json', 't8l1-s12', "I'm boring. I'm tired!") },
  { name: 'T8 · interesting in', expect: 'interested in (a pessoa)', mutate: setS('t8/l1.json', 't8l1-s2', 'Are you interesting in art?') },
  { name: 'T8 · runs very good', expect: 'advérbio: well', mutate: setS('t8/l2.json', 't8l2-s2', 'Emma runs very good.') },
  { name: 'T8 · speaks well English', expect: 'objeto antes do advérbio', mutate: setS('t8/l2.json', 't8l2-s3', 'Rafa speaks well English now.') },
  { name: "T8 · It's my.", expect: "pronome possessivo: It's mine", mutate: setS('t8/l3.json', 't8l3-s3', "It's my.") },
  { name: 'T8 · the mine', expect: 'pronome possessivo sem the', mutate: setS('t8/l3.json', 't8l3-s12', 'Is this your sweater or the mine?') },
  { name: 'T8 · enjoy to run', expect: 'enjoy/finish + -ing', mutate: setS('t8/l4.json', 't8l4-s1', 'I enjoy to run.') },
  { name: 'T8 · decided running', expect: 'decide/want/hope/plan/learn + to', mutate: setS('t8/l4.json', 't8l4-s2', 'Emma decided running a marathon.') },
  { name: "T8 · I don't too", expect: 'na negativa, either', mutate: setS('t8/l5.json', 't8l5-s3', "I don't like the cold. I don't like it too.") },
  { name: 'T8 · Me too depois de negativa', expect: 'resposta a uma negativa pede Me neither', mutate: (r) => r(L('t8/l5.json'), (j) => {
    j.situations[1].lines.find((x: J) => x.id === 't8l5-d2-6').target = 'Me too. But we both love baseball!';
  }) },
  { name: 'T8 · Congratulation!', expect: 'sempre no plural: Congratulations!', mutate: setS('t8/l6.json', 't8l6-s1', 'Congratulation! Well done!') },
  { name: 'T8 · proud for', expect: 'proud of', mutate: setS('t8/l6.json', 't8l6-s2', "We're very proud for you.") },
  // Lote 3: convites, desculpas, viagem e telefone (T9)
  { name: 'T9 · How about go', expect: 'How about + -ing', mutate: setS('t9/l1.json', 't9l1-s2', 'How about go bowling?') },
  { name: "T9 · Why we don't", expect: "pergunta: Why don't we", mutate: setS('t9/l1.json', 't9l1-s1', "Why we don't have lunch together?") },
  { name: 'T9 · Sorry for be late', expect: 'sorry for + -ing', mutate: setS('t9/l2.json', 't9l2-s12', 'Sorry for be late.') },
  { name: 'T9 · luggages', expect: 'incontável não tem plural', mutate: setS('t9/l3.json', 't9l3-s8', 'I only have two luggages.') },
  { name: 'T9 · do the check-in', expect: 'check in é verbo', mutate: setS('t9/l3.json', 't9l3-s1', "We'd like to do the check-in, please.") },
  { name: 'T9 · Who is speaking', expect: "ao telefone: Who's calling?", mutate: setS('t9/l4.json', 't9l4-s5', 'Who is speaking?') },
  { name: 'T9 · call you back', expect: 'pronome no meio do phrasal verb fica para o B1', mutate: setS('t9/l4.json', 't9l4-s1', "I'll call you back later.") },
  // Lote 3: condicional, tempo e retrospectiva (T10)
  { name: 'T10 · If it will snow', expect: 'depois de if, presente', mutate: setS('t10/l2.json', 't10l2-s1', "If it will snow, we'll make a snowman.") },
  { name: 'T10 · When I will arrive', expect: 'depois de when/before/after/until, presente', mutate: setS('t10/l2.json', 't10l2-s3', "When Rafa arrives, we'll turn off the lights. When I will arrive, I'll call.") },
  { name: 'T10 · before to leave', expect: 'before/after + -ing: before leaving', mutate: setS('t10/l2.json', 't10l2-s7', 'Before to go out, put on your boots.') },
  { name: "T10 · I'm learning English since", expect: 'com since, present perfect', mutate: setS('t10/l3.json', 't10l3-s9', "I'm learning English since January.") },
  { name: 'T10 · Happy birthday for you', expect: 'Happy birthday! / Happy birthday to you', mutate: setS('t10/l4.json', 't10l4-s5', "Happy birthday for you, Rafa! You're twenty-nine today!") },
  { name: 'T10 · You have luck', expect: 'ter sorte é be lucky', mutate: setS('t10/l1.json', 't10l1-s7', 'You have luck. Linda is a great neighbor.') },
  // Simulados A2 Key (D6 e D7.8)
  { name: 'Simulado sem aviso de não oficial', expect: 'falta o aviso obrigatório', mutate: (r) => r(MOCK1, (j) => { j.instructions = j.instructions.replace('Não oficial', 'Oficial'); }) },
  { name: 'Simulado sem Writing fora da nota', expect: 'Writing e Speaking ficam fora da nota', mutate: (r) => r(MOCK1, (j) => { j.instructions = j.instructions.replace('Fora da nota', 'Também na nota'); }) },
  { name: 'Simulado com parte incompleta', expect: 'rp1: 6 questões (tem 5)', mutate: (r) => r(MOCK1, (j) => {
    j.exercises = j.exercises.filter((q: J) => q.id !== 'rp1-q6'); j.sections[0].exerciseIds = j.sections[0].exerciseIds.filter((x: string) => x !== 'rp1-q6');
  }) },
  { name: 'figura fora da Listening Parte 1', expect: 'figura só na Listening Parte 1', mutate: (r) => r(MOCK1, (j) => { ex(j, 'lp3-q1').optionFigures = ex(j, 'lp1-q1').optionFigures; }) },
  { name: 'Listening Parte 5 sem 8 opções', expect: 'Parte 5: 8 opções (A–H)', mutate: (r) => r(MOCK1, (j) => { const q = ex(j, 'lp5-q2'); q.options = q.options.slice(0, 3); q.correct = [0]; }) },
  { name: 'Reading Parte 5 com palavra de conteúdo', expect: 'Parte 5: só palavra gramatical (não "photos")', mutate: (r) => r(MOCK1, (j) => { ex(j, 'rp5-q1').blanks[0].accept = ['photos']; }) },
  { name: 'Simulado com sorteio', expect: 'Simulado é prova fixa', mutate: (r) => r(MOCK1, (j) => { j.sections[0].draw = 10; }) },
  { name: 'Simulado com 3 escutas', expect: 'escuta com maxPlays: 2', mutate: (r) => r(MOCK1, (j) => { ex(j, 'lp1-q1').maxPlays = 3; }) },
  { name: 'Simulado repetindo fala de lição', expect: 'texto já usado nas lições do A2', mutate: (r) => r(MOCK1, (j) => { sent(j, 'a2-key-1-lp4-5').target = 'Linda: Have you ever been to New York?\nRafa: Yes, I have.'; }) },
  { name: 'Simulado repetindo o outro Simulado', expect: 'texto repetido do Simulado a2-key-1', mutate: (r, root) => {
    const p1 = JSON.parse(fs.readFileSync(path.join(root, MOCK1), 'utf8'));
    r(MOCK2, (j) => { j.exercises.filter((q: J) => q.id.startsWith('rp3')).forEach((q: J) => { q.passage = ex(p1, 'rp3-q1').passage; }); });
  } },
  { name: 'Simulado com voz fora do elenco', expect: 'personagem fora do elenco fixo: Kate', mutate: (r) => r(MOCK1, (j) => { sent(j, 'a2-key-1-lp4-3').target = 'Kate: Good morning, everyone! Please bring water.'; }) },
  { name: 'Simulado fora do A2', expect: 'fora do A2: used to (B1)', mutate: (r) => r(MOCK1, (j) => { j.exercises.filter((q: J) => q.id.startsWith('rp3')).forEach((q: J) => { q.passage += '\n\nRafa used to live with Bia.'; }); }) },
  { name: 'Simulado com palavra nunca ensinada', expect: 'palavra fora da lista branca "volcano"', mutate: (r) => r(MOCK1, (j) => { sent(j, 'a2-key-1-lp4-3').target = 'Emma: Good morning! We are going to the volcano today.'; }) },
  { name: 'Simulado com algarismo no áudio', expect: 'ttsText com algarismos', mutate: (r) => r(MOCK1, (j) => { sent(j, 'a2-key-1-lp2').audio.ttsText += ' Bus 22.'; }) },
  { name: 'figura SVG com bitmap', expect: 'bitmap, fonte, script, foreignObject ou recurso externo', mutate: (_r, root) =>
    fs.writeFileSync(path.join(root, 'content/en/exams/mock/figures/a2-key-1-lp1-q1-a.svg'), '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><image href="x.png" fill="currentColor"/></svg>') },
  { name: 'figura sem uso', expect: 'figura sem uso: a2-key-1-extra.svg', mutate: (_r, root) =>
    fs.writeFileSync(path.join(root, 'content/en/exams/mock/figures/a2-key-1-extra.svg'), '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><g stroke="currentColor"/></svg>') },
  { name: 'escuta com a certa sempre na A', expect: 'a alternativa B nunca é a certa', mutate: (r) => r(MOCK1, (j) => {
    j.exercises.filter((q: J) => /^lp[134]-/.test(q.id)).forEach((q: J) => { q.correct = [0]; });
  }) },
  { name: 'falta um Simulado', expect: 'o A2 tem 2 Simulados', mutate: (r) => r(MOCKS, (j) => { j.pop(); }) },
  { name: 'arquivo de prova fora das entradas', expect: 'arquivo de prova fora do manifesto', mutate: (_r, root) =>
    fs.writeFileSync(path.join(root, 'content/en/exams/mock/a2-key-3.json'), fs.readFileSync(path.join(root, MOCK1))) },
  // Exame de Progressão (D5)
  { name: 'Exame com formato errado', expect: 'formato aprovado: 20 questões, 15 min', mutate: (r) => r(EXAM, (j) => { j.sections[0].draw = 25; }) },
  { name: 'Exame com 3 escutas', expect: 'escuta do Exame com maxPlays: 2', mutate: (r) => r(EXAM, (j) => { j.exercises.find((q: J) => q.type === 'listening').maxPlays = 3; }) },
  { name: 'Exame com questão copiada alterada', expect: 'questão copiada difere da lição de origem', mutate: (r) => r(EXAM, (j) => { j.exercises.find((q: J) => !q.id.startsWith('ex-')).prompt = 'Outro enunciado.'; }) },
  { name: 'Exame sem um texto próprio', expect: 'conteúdo próprio: 6 textos', mutate: (r) => r(EXAM, (j) => {
    j.exercises = j.exercises.filter((q: J) => q.id !== 'ex-r1-q1'); j.sections[1].exerciseIds = j.sections[1].exerciseIds.filter((x: string) => x !== 'ex-r1-q1');
  }) },
  { name: 'Exame com fala fora do A2', expect: 'fora do A2: used to (B1)', mutate: (r) => r(EXAM, (j) => { sent(j, 'ex-l1').target += '\nBia: You used to love soup.'; }) },
  { name: 'Exame com XP errado', expect: 'o Exame vale 100 XP', mutate: (r) => r(SERIES, (j) => { j.exam.xp = 50; }) },
  // Reta Final A2 (T11)
  { name: 'T11 com marco desatualizado', expect: 'marco desatualizado', mutate: (r) => r(L('t11/l1.json'), (j) => {
    const b = j.grammar[0].blocks[0]; b.md = b.md.replace(/\*\*\d+ palavras e expressões novas\*\*/, '**500 palavras e expressões novas**');
  }) },
  { name: 'T11 sem roteiro de Writing', expect: 'falta o roteiro de autoavaliação', mutate: (r) => r(L('t11/l1.json'), (j) => {
    j.grammar = j.grammar.filter((g: J) => g.id !== 'g-escrita-fala');
  }) },
  // orientação e manifesto
  { name: 'orientação com frase', expect: 'orientação não tem frases', mutate: (r) => r(L('t00/l1.json'), (j) => { j.sentences = [{ id: 's1', target: 'Hello there, Bia.', translation: 'Olá, Bia.' }]; }) },
  { name: 'arquivo fora do manifesto', expect: 'arquivo de lição fora do manifesto', mutate: (_r, root) => fs.writeFileSync(path.join(root, L('t1/l9.json')), fs.readFileSync(path.join(root, L('t1/l1.json')))) },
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

// controle: o pacote sem mutação precisa passar
const base = spawnSync(process.execPath, [TSX, path.join(ROOT, 'tools/validate.ts'), '--strict', '--root', ROOT, '--a1', A1], { encoding: 'utf8' });
if (base.status !== 0) {
  console.log(`✗ o pacote original não passa no --strict; corrija antes de testar\n${(base.stdout + base.stderr).split('\n').slice(-8).join('\n')}`);
  process.exit(1);
}

for (const c of run) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'alpha-en-a2-'));
  copyDir(path.join(ROOT, 'content'), path.join(tmp, 'content'));
  const rewrite: Rewrite = (rel, fn) => {
    const f = path.join(tmp, rel);
    const j = JSON.parse(fs.readFileSync(f, 'utf8'));
    fn(j);
    fs.writeFileSync(f, JSON.stringify(j, null, 2));
  };
  c.mutate(rewrite, tmp);
  const res = spawnSync(process.execPath, [TSX, path.join(ROOT, 'tools/validate.ts'), '--strict', '--root', tmp, '--a1', A1], { encoding: 'utf8' });
  const out = res.stdout + res.stderr;
  const ok = res.status === 1 && out.includes(c.expect);
  if (!ok) failed++;
  console.log(`${ok ? '✓' : '✗ FALHOU'}  ${c.name}${ok ? '' : `\n    esperado: "${c.expect}"\n${out.split('\n').slice(-6).join('\n')}`}`);
  fs.rmSync(tmp, { recursive: true, force: true });
}
console.log(`\n${run.length - failed}/${run.length} erros injetados foram acusados`);
process.exit(failed ? 1 : 0);
