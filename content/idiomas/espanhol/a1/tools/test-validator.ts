/**
 * Teste negativo do validador: injeta um erro por vez numa cópia do pacote e confere que
 * `validate.ts --strict` reprova com a mensagem esperada.
 *
 *   npx tsx tools/test-validator.ts
 */
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';

const ROOT = path.resolve(process.cwd());
const L = (rel: string) => `content/es/lessons/basico/${rel}`;
const EXAM = 'content/es/exams/progression/basico.json';
const MOCK1 = 'content/es/exams/mock/dele-a1-1.json';
const MOCK2 = 'content/es/exams/mock/dele-a1-2.json';
const FIG = (root: string, name: string) => path.join(root, 'content/es/exams/mock/figures', name);
const svgFix = (root: string, name: string, fn: (s: string) => string) => fs.writeFileSync(FIG(root, name), fn(fs.readFileSync(FIG(root, name), 'utf8')));
const mex = (j: J, id: string) => j.exercises.find((e: J) => e.id === id);
const msent = (j: J, id: string) => j.sentences.find((s: J) => s.id === id);
type J = any;
type Case = { name: string; expect: string; mutate: (r: (f: string, fn: (j: J) => void) => void, root: string) => void };

const line = (j: J, sit: string, id: string) => j.situations.find((s: J) => s.id === sit).lines.find((l: J) => l.id === id);
const sent = (j: J, id: string) => j.sentences.find((s: J) => s.id === id);
const voc = (j: J, id: string) => j.vocabulary.find((v: J) => v.id === id);
const ex = (j: J, id: string) => j.exercises.find((e: J) => e.id === id);

const cases: Case[] = [
  { name: 'Soy del Brasil', expect: 'país sem artigo', mutate: (r) => r(L('t1/l4.json'), (j) => { sent(j, 's2').target = 'Soy del Brasil.'; }) },
  { name: '¿ faltando', expect: 'desbalanceados', mutate: (r) => r(L('t1/l4.json'), (j) => { sent(j, 's1').target = 'De dónde eres?'; }) },
  { name: 'palavra do português', expect: 'palavra do português', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's5').target = 'Hola, eu soy Júlia.'; }) },
  { name: 'pergunta sem acento', expect: 'palavra de pergunta sem acento', mutate: (r) => r(L('t1/l2.json'), (j) => { sent(j, 's1').target = '¿Como te llamas?'; }) },
  { name: 'Yo es', expect: 'concordância do verbo ser', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's5').target = 'Hola, yo es Júlia.'; }) },
  { name: 'ustedes sois', expect: 'concordância do verbo ser', mutate: (r) => r(L('t1/l4.json'), (j) => { sent(j, 's12').target = 'Ustedes sois de Portugal, ¿no?'; }) },
  { name: 'vosotros son', expect: 'concordância do verbo ser', mutate: (r) => r(L('t1/l4.json'), (j) => { sent(j, 's10').target = '¿Vosotros son de Madrid?'; }) },
  { name: 'de el', expect: 'contração obrigatória', mutate: (r) => r(L('t1/l5.json'), (j) => { sent(j, 's9').target = 'Thiago es amigo de el país.'; }) },
  { name: 'heterogenérico', expect: 'gênero errado (la leche)', mutate: (r) => r(L('t1/l5.json'), (j) => { sent(j, 's9').target = 'Thiago es el leche.'; }) },
  { name: 'gênero do registro', expect: 'gênero errado de "apellido"', mutate: (r) => r(L('t1/l5.json'), (j) => { sent(j, 's6').target = '¿Cuál es la apellido?'; }) },
  { name: 'nacionalidade maiúscula', expect: 'nacionalidade com maiúscula', mutate: (r) => r(L('t1/l4.json'), (j) => { sent(j, 's3').target = 'Soy Brasileña, de Salvador.'; }) },
  { name: '✗ em frase', expect: 'marcador ✗/✓', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's6').target = '✗ Me llamo Lucía.'; }) },
  { name: 'passado (fora do escopo A1)', expect: 'ainda não foi ensinado', mutate: (r) => r(L('t1/l4.json'), (j) => { sent(j, 's2').target = 'Fui de Brasil.'; }) },
  { name: 'acento faltando', expect: 'acento errado ou faltando', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's2').target = 'Buenos dias, Lucía.'; }) },
  { name: 'me llamo es', expect: 'me llamo es', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's6').target = 'Me llamo es Lucía.'; }) },
  { name: '¿Y tu?', expect: 'tu/el/mi sem acento', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's7').target = 'Bien, gracias. ¿Y tu?'; }) },
  { name: 'Si, (sem acento)', expect: '"Si," no começo', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's12').target = 'Si, soy Lucía.'; }) },
  { name: 'sem pontuação final', expect: 'deve terminar com', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's6').target = 'Me llamo Lucía'; }) },
  { name: 'algarismos sem ttsText', expect: 'exigem audio.ttsText', mutate: (r) => r(L('t1/l3.json'), (j) => { delete sent(j, 's11').audio; }) },
  { name: 'Markdown na tradução', expect: 'Markdown não é permitido', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's6').translation = '*Eu* me chamo Lucía.'; }) },
  { name: 'IPA sem tônica', expect: 'sílaba tônica', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v-hola').transliteration = '/ola/'; }) },
  { name: 'IPA com g', expect: 'use ɡ', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v-gracias').transliteration = '/ˈgɾaθjas/'; }) },
  { name: 'substantivo sem artigo', expect: 'artigo no termo', mutate: (r) => r(L('t1/l2.json'), (j) => { voc(j, 'v-letra').term = 'letra'; }) },
  { name: 'adjetivo com uma forma', expect: 'duas formas', mutate: (r) => r(L('t1/l2.json'), (j) => { voc(j, 'v-encantado').term = 'encantado'; voc(j, 'v-encantado').transliteration = '/enkanˈtado/'; }) },
  { name: 'exemplo sem o termo', expect: 'não contém o termo', mutate: (r) => r(L('t1/l1.json'), (j) => { voc(j, 'v-hola').exampleSentenceIds = ['s7']; }) },
  { name: 'vocábulo repetido no Nível', expect: 'vocábulo repetido no Nível', mutate: (r) => r(L('t1/l2.json'), (j) => { voc(j, 'v-perdon').term = 'hola'; }) },
  { name: 'nota da trilha sem ≠', expect: 'contraste', mutate: (r) => r(L('t1/l2.json'), (j) => { voc(j, 'v-apellido').note = 'Sobrenome.'; }) },
  { name: 'trilha incoerente', expect: 'trilha falsos-amigos incoerente', mutate: (r) => {
    const fix = (j: J) => { (Array.isArray(j) ? j : j.tracks)[0].lessonIds = ['basico-t1-l1']; };
    r('_producao/manifest-es-pt.json', fix); r('_producao/tracks-es.json', fix);
  } },
  { name: 'cartão repetido no Nível', expect: 'repete um cartão', mutate: (r) => r(L('t1/l2.json'), (j) => { sent(j, 's13').target = 'Bien, gracias. ¿Y tú?'; j.flashcards.auto.sentences.push('s13'); }) },
  { name: 'frase de 3+ palavras fora do Anki', expect: 'não virou cartão', mutate: (r) => r(L('t1/l1.json'), (j) => { j.flashcards.auto.sentences = j.flashcards.auto.sentences.filter((x: string) => x !== 's6'); }) },
  { name: 'frase curta no Anki', expect: 'precisa de 3+ palavras', mutate: (r) => r(L('t1/l1.json'), (j) => { j.flashcards.auto.sentences.push('d1-1'); }) },
  { name: '"curso" no texto do aluno', expect: 'termo proibido', mutate: (r) => r(L('t1/l1.json'), (j) => { ex(j, 'e1').prompt = 'Neste curso, qual cumprimento?'; }) },
  { name: 'tabela Markdown', expect: 'tabela Markdown', mutate: (r) => r(L('t1/l1.json'), (j) => { j.grammar[0].blocks[0].md = '| a | b |\n| --- | --- |\n| 1 | 2 |'; }) },
  { name: 'Markdown em célula', expect: 'células do bloco table', mutate: (r) => r(L('t1/l1.json'), (j) => { j.grammar[0].blocks[1].rows[0][1] = '**buenos días**'; }) },
  { name: '✗ em texto comum', expect: 'marcador ✗ só em callout', mutate: (r) => r(L('t1/l1.json'), (j) => { j.grammar[0].blocks[0].md += ' ✗ Bom dia.'; }) },
  { name: 'escuta diferente do áudio', expect: 'idêntica ao áudio', mutate: (r) => r(L('t1/l1.json'), (j) => { ex(j, 'e9').options[0] = 'Hasta luego, Javier.'; }) },
  { name: 'enunciado mostra a resposta', expect: 'enunciado mostra a resposta', mutate: (r) => r(L('t1/l1.json'), (j) => { ex(j, 'e5').prompt = 'Complete com llamo.'; }) },
  { name: 'resposta aceita errada na lacuna', expect: 'ainda não foi ensinado', mutate: (r) => r(L('t1/l1.json'), (j) => { ex(j, 'e6').blanks[0].accept.push('soi'); }) },
  { name: 'personagem fora do elenco', expect: 'fora do elenco fixo', mutate: (r) => r(L('t1/l1.json'), (j) => { j.situations[0].speakers[0] = { id: 'pedro', name: 'Pedro', voice: 'male' }; j.situations[0].lines.forEach((l: J) => { if (l.speaker === 'lucia') l.speaker = 'pedro'; }); }) },
  { name: 'forma declarada não ensinada', expect: 'forma declarada', mutate: (r) => r('_producao/lexico-a1.json', (j) => { j.lessons['basico-t1-l1'].push('fui'); }) },
  { name: 'poucos exercícios', expect: '10 a 14 exercícios', mutate: (r) => r(L('t1/l3.json'), (j) => { j.exercises = j.exercises.slice(0, 9); j.grammar.forEach((g: J) => { g.practice = (g.practice ?? []).filter((id: string) => j.exercises.some((e: J) => e.id === id)); }); }) },
  { name: 'orientação com frase', expect: 'orientação não tem frases', mutate: (r) => r(L('t00/l1.json'), (j) => { j.sentences = [{ id: 's1', target: 'Hola.', translation: 'Oi.' }]; }) },
  { name: 'arquivo fora do manifesto', expect: 'fora do manifesto', mutate: (_r, root) => fs.copyFileSync(path.join(root, L('t1/l1.json')), path.join(root, L('t1/l9.json'))) },
  { name: 'lo + substantivo', expect: 'lo/esto/eso/aquello', mutate: (r) => r(L('t2/l2.json'), (j) => { sent(j, 's2').target = 'Es lo libro.'; }) },
  { name: 'esto + substantivo', expect: 'lo/esto/eso/aquello', mutate: (r) => r(L('t2/l2.json'), (j) => { sent(j, 's12').target = 'Esto cuaderno es de papel.'; }) },
  { name: 'artigo + possessivo', expect: 'possessivo não leva artigo', mutate: (r) => r(L('t2/l4.json'), (j) => { sent(j, 's5').target = 'Esta es la mi maleta.'; }) },
  { name: 'idade com ser', expect: 'idade com tener', mutate: (r) => r(L('t2/l3.json'), (j) => { sent(j, 's2').target = 'Soy veintiséis años.'; }) },
  { name: '¿Cuántos años eres?', expect: 'idade com tener', mutate: (r) => r(L('t2/l3.json'), (j) => { sent(j, 's1').target = '¿Cuántos años eres?'; }) },
  { name: 'veinte y seis', expect: 'uma palavra só', mutate: (r) => r(L('t2/l3.json'), (j) => { sent(j, 's2').target = 'Tengo veinte y seis años.'; }) },
  { name: 'treintiuno', expect: 'dezena + y + unidade', mutate: (r) => r(L('t2/l6.json'), (j) => { sent(j, 's8').target = 'Tengo treintiuno años.'; }) },
  { name: '"e" do português', expect: '"e" do português', mutate: (r) => r(L('t2/l5.json'), (j) => { sent(j, 's2').target = 'Mi padre se llama Roberto e es médico.'; }) },
  { name: 'plural antes da regra (T2-l3)', expect: '"sillas" ainda não foi ensinado', mutate: (r) => r(L('t2/l2.json'), (j) => { sent(j, 's6').target = 'Y estas son tus sillas.'; }) },
  { name: 'gênero de substantivo plural', expect: 'gênero errado de "gafas"', mutate: (r) => r(L('t2/l4.json'), (j) => { sent(j, 's3').target = '¿De quién son estos gafas?'; }) },
  { name: 'gênero no plural regular', expect: 'gênero errado de "ordenador"', mutate: (r) => r(L('t2/l3.json'), (j) => { sent(j, 's14').target = 'Tenemos las ordenadores y tres móviles.'; }) },
  { name: 'hay + artigo definido', expect: 'hay não vai com artigo definido', mutate: (r) => r(L('t3/l1.json'), (j) => { sent(j, 's4').target = 'Hay el sofá en el salón.'; }) },
  { name: 'un + está (coisa nova)', expect: 'coisa nova com un/una', mutate: (r) => r(L('t3/l3.json'), (j) => { sent(j, 's6').target = 'Un hospital está lejos.'; }) },
  { name: 'Tiene una cama en…', expect: 'existência num lugar é com hay', mutate: (r) => r(L('t3/l1.json'), (j) => { sent(j, 's3').target = 'Tiene una cama en mi habitación.'; }) },
  { name: '¿Tiene un banco por aquí?', expect: 'existência num lugar é com hay', mutate: (r) => r(L('t3/l3.json'), (j) => { sent(j, 's2').target = '¿Tiene un supermercado por aquí?'; }) },
  { name: 'mucho + adjetivo', expect: 'mucho não vem antes de adjetivo', mutate: (r) => r(L('t3/l1.json'), (j) => { sent(j, 's5').target = 'El salón es mucho grande.'; }) },
  { name: 'muy + substantivo', expect: 'muy vem antes de adjetivo', mutate: (r) => r(L('t3/l1.json'), (j) => { sent(j, 's7').target = 'Hay muy ventanas.'; }) },
  { name: 'ser + localização', expect: 'localização de pessoas e coisas é com estar', mutate: (r) => r(L('t3/l2.json'), (j) => { sent(j, 's3').target = 'La lámpara es encima de la mesa.'; }) },
  { name: '¿Es lejos?', expect: 'localização de pessoas e coisas é com estar', mutate: (r) => r(L('t3/l5.json'), (j) => { line(j, 'd1', 'd1-5').target = '¿Y el metro? ¿Es lejos?'; }) },
  { name: '¿Dónde es el baño?', expect: '¿Dónde está…?', mutate: (r) => r(L('t3/l2.json'), (j) => { sent(j, 's5').target = '¿Dónde es la televisión?'; }) },
  { name: 'en la derecha', expect: 'a la derecha / a la izquierda', mutate: (r) => r(L('t3/l4.json'), (j) => { sent(j, 's2').target = 'Tienes que girar en la derecha.'; }) },
  { name: 'pegar el metro', expect: 'coger (Espanha) ou tomar', mutate: (r) => r(L('t3/l4.json'), (j) => { sent(j, 's1').target = 'Tienes que pegar el metro.'; }) },
  { name: 'ir de metro', expect: 'meio de transporte com en', mutate: (r) => r(L('t3/l4.json'), (j) => { sent(j, 's4').target = 'Tienes que ir de metro.'; }) },
  { name: 'debajo la mesa', expect: 'preposição composta leva de', mutate: (r) => r(L('t3/l2.json'), (j) => { line(j, 'd1', 'd1-6').target = 'Están debajo el sofá.'; }) },
  { name: 'a el (contração)', expect: 'contração obrigatória', mutate: (r) => r(L('t3/l2.json'), (j) => { sent(j, 's9').target = 'La nevera está al lado de el armario.'; }) },
  { name: 'vocábulo da lição seguinte', expect: '"esquina" ainda não foi ensinado', mutate: (r) => r(L('t3/l3.json'), (j) => { sent(j, 's3').target = 'Sí, hay uno en la esquina.'; }) },
  { name: 'en el lunes', expect: 'dias sem preposição', mutate: (r) => r(L('t4/l2.json'), (j) => { sent(j, 's1').target = 'Trabajo en el lunes.'; }) },
  { name: 'llegar en Madrid', expect: 'llegar a + lugar', mutate: (r) => r(L('t4/l7.json'), (j) => { sent(j, 's1').target = 'El avión llega en Madrid a las seis y media.'; }) },
  { name: 'concordância -ar', expect: 'concordância: "ellos … descansa"', mutate: (r) => r(L('t4/l2.json'), (j) => { sent(j, 's11').target = 'Ellos descansa el domingo.'; }) },
  { name: 'concordância -ir', expect: 'concordância: "nosotros … vivís"', mutate: (r) => r(L('t4/l3.json'), (j) => { sent(j, 's12').target = 'Nosotros no vivís en Madrid.'; }) },
  { name: 'forma verbal inventada', expect: '"trabaya" ainda não foi ensinado', mutate: (r) => r(L('t4/l2.json'), (j) => { sent(j, 's5').target = 'Lucía trabaya en el hospital.'; }) },
  { name: 'conjugação antes da lição', expect: '"estudio" ainda não foi ensinado', mutate: (r) => r(L('t4/l1.json'), (j) => { sent(j, 's9').target = 'Por la tarde estudio en la oficina.'; }) },
  { name: 'reflexivo sem pronome', expect: 'verbo reflexivo sem o pronome', mutate: (r) => r(L('t4/l4.json'), (j) => { sent(j, 's1').target = 'Yo levanto a las siete.'; }) },
  { name: 'pronome reflexivo errado', expect: 'pronome reflexivo e verbo em pessoas diferentes', mutate: (r) => r(L('t4/l4.json'), (j) => { sent(j, 's3').target = '¿A qué hora me levantas?'; }) },
  { name: 'Son la una', expect: 'horas: es la una', mutate: (r) => r(L('t4/l1.json'), (j) => { sent(j, 's2').target = 'Son la una.'; }) },
  { name: 'a la tarde', expect: 'parte do dia sem hora', mutate: (r) => r(L('t4/l1.json'), (j) => { sent(j, 's9').target = 'A la tarde estoy en la oficina.'; }) },
  { name: 'mês com maiúscula', expect: 'dias e meses com minúscula', mutate: (r) => r(L('t4/l5.json'), (j) => { sent(j, 's5').target = 'En Agosto no trabajo.'; }) },
  { name: 'en el + data', expect: 'data sem preposição', mutate: (r) => r(L('t4/l6.json'), (j) => { sent(j, 's3').target = 'Mi cumpleaños es en el catorce de marzo.'; }) },
  { name: 'nunca no', expect: 'nunca no', mutate: (r) => r(L('t4/l6.json'), (j) => { sent(j, 's10').target = 'Nunca no trabajo el domingo.'; }) },
  { name: 'la viaje', expect: 'gênero errado (el viaje)', mutate: (r) => r(L('t4/l7.json'), (j) => { sent(j, 's5').target = '¿Qué tal la viaje?'; }) },
  { name: 'una mensaje', expect: 'gênero errado (el (-aje é masculino))', mutate: (r) => r(L('t4/l3.json'), (j) => { sent(j, 's7').target = 'Escribo una mensaje a Thiago.'; }) },
  // T5: irregulares do presente
  { name: '✗ volvo (regularizado)', expect: 'forma regularizada de verbo irregular (✗ volvo', mutate: (r) => r(L('t5/l2.json'), (j) => { sent(j, 's3').target = 'Volvo a casa a las siete.'; }) },
  { name: '✗ haco (yo regularizado)', expect: 'forma regularizada de verbo irregular (✗ haco', mutate: (r) => r(L('t5/l4.json'), (j) => { sent(j, 's1').target = 'Haco los deberes por la noche.'; }) },
  { name: '✗ quero (português)', expect: 'palavra do português (portunhol): "quero"', mutate: (r) => r(L('t5/l1.json'), (j) => { sent(j, 's1').target = 'Quero descansar el domingo.'; }) },
  { name: 'irregular antes da lição', expect: '"puedo" ainda não foi ensinado', mutate: (r) => r(L('t5/l1.json'), (j) => { sent(j, 's1').target = 'Puedo descansar el domingo.'; }) },
  { name: '✗ voy en casa', expect: 'ir/venir/volver + a + lugar', mutate: (r) => r(L('t5/l5.json'), (j) => { sent(j, 's1').target = 'Voy en casa.'; }) },
  { name: '✗ vuelvo en el centro', expect: 'ir/venir/volver + a + lugar', mutate: (r) => r(L('t5/l5.json'), (j) => { sent(j, 's3').target = 'Vuelvo en el centro.'; }) },
  { name: '✗ voy a la casa', expect: 'a casa, sem artigo', mutate: (r) => r(L('t5/l5.json'), (j) => { sent(j, 's1').target = 'Voy a la casa.'; }) },
  { name: '✗ estoy en la casa', expect: 'en casa, sem artigo', mutate: (r) => r(L('t5/l6.json'), (j) => { sent(j, 's5').target = 'Estoy en la casa.'; }) },
  { name: 'a pessoal faltando (nome)', expect: 'a pessoal: verbo + a + pessoa', mutate: (r) => r(L('t5/l4.json'), (j) => { sent(j, 's6').target = '¿Conoces doña Carmen?'; }) },
  { name: 'a pessoal faltando (parente)', expect: 'a pessoal: verbo + a + pessoa', mutate: (r) => r(L('t5/l4.json'), (j) => { sent(j, 's17').target = 'Llamo mi madre los domingos.'; }) },
  { name: 'a pessoal com lugar', expect: 'lugar não leva a pessoal', mutate: (r) => r(L('t5/l4.json'), (j) => { sent(j, 's14').target = 'Conozco a Madrid y Toledo.'; }) },
  { name: 'saber + pessoa', expect: 'pessoa ou lugar é com conocer', mutate: (r) => r(L('t5/l4.json'), (j) => { sent(j, 's6').target = '¿Sabes a doña Carmen?'; }) },
  { name: 'conocer + infinitivo', expect: 'saber + infinitivo para habilidade', mutate: (r) => r(L('t5/l4.json'), (j) => { sent(j, 's8').target = 'Conozco hablar inglés.'; }) },
  { name: 'ir a + infinitivo antes do T9', expect: 'ir a + infinitivo é do T9', mutate: (r) => r(L('t5/l5.json'), (j) => { sent(j, 's3').target = 'Vamos a cenar en el centro.'; }) },
  { name: 'concordância com irregular', expect: 'concordância: "vosotros … entienden"', mutate: (r) => r(L('t5/l1.json'), (j) => { sent(j, 's16').target = '¿Vosotros entienden el español?'; }) },
  { name: 'reflexivo irregular trocado', expect: 'pronome reflexivo e verbo em pessoas diferentes', mutate: (r) => r(L('t5/l2.json'), (j) => { sent(j, 's7').target = 'Me acuestas a las once y media.'; }) },
  { name: 'forma irregular não declarada', expect: 'forma irregular "quieren" de querer não declarada', mutate: (r) => r('_producao/lexico-a1.json', (j) => { j.lessons['basico-t5-l1'] = j.lessons['basico-t5-l1'].filter((f: string) => f !== 'quieren'); }) },
  { name: 'marca de irregular inválida', expect: 'marca de irregularidade inválida', mutate: (r) => {
    const fix = (v: J) => { v.term = 'querer (e>a)'; };
    r(L('t5/l1.json'), (j) => fix(voc(j, 'v-querer')));
    r('_producao/registro-a1.json', (j) => fix(j.find((x: J) => x.id === 'v-querer')));
  } },
  // T6: comida, bar, preços, mercado e objeto direto
  { name: '✗ el leche', expect: 'gênero errado (la leche)', mutate: (r) => r(L('t6/l1.json'), (j) => { sent(j, 's15').target = 'El leche está en la nevera.'; }) },
  { name: '✗ la agua', expect: 'el agua: feminino', mutate: (r) => r(L('t6/l1.json'), (j) => { sent(j, 's2').target = 'Bebo la agua.'; }) },
  { name: '✗ mucho agua', expect: 'concorda com o substantivo (mucho pan', mutate: (r) => r(L('t6/l1.json'), (j) => { sent(j, 's2').target = 'Bebo mucho agua.'; }) },
  { name: '✗ cuántos pan', expect: 'concorda com o substantivo (mucho pan', mutate: (r) => r(L('t6/l1.json'), (j) => { sent(j, 's9').target = '¿Cuántos pan hay?'; }) },
  { name: '✗ comer pez', expect: 'para comer é pescado', mutate: (r) => r(L('t6/l1.json'), (j) => { sent(j, 's6').target = 'No como pez.'; }) },
  { name: '✗ la jamón (registro)', expect: 'gênero errado de "jamón"', mutate: (r) => r(L('t6/l1.json'), (j) => { sent(j, 's13').target = 'La jamón de Javier es de Toledo.'; }) },
  { name: '✗ para mi', expect: 'para mí (com acento', mutate: (r) => r(L('t6/l2.json'), (j) => { sent(j, 's3').target = 'Para mi, un vaso de agua.'; }) },
  { name: '✗ taza de vino', expect: 'vinho vai na copa', mutate: (r) => r(L('t6/l2.json'), (j) => { sent(j, 's5').target = 'Lucía toma una taza de vino.'; }) },
  { name: '✗ la conta (português)', expect: 'palavra do português (portunhol): "conta"', mutate: (r) => r(L('t6/l2.json'), (j) => { sent(j, 's6').target = 'La conta, por favor.'; }) },
  { name: '✗ un mil', expect: 'mil não leva un', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's9').target = 'Tengo un mil euros.'; }) },
  { name: '✗ ciento euros', expect: 'cien sozinho ou antes de substantivo', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's9').target = 'Tengo ciento euros.'; }) },
  { name: '✗ cien veinte', expect: 'ciento + número', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's9').target = 'Tengo cien veinte euros.'; }) },
  { name: '✗ cincocientas', expect: 'número: ✗ cincocientas', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's10').target = 'Hay cincocientas personas en la plaza.'; }) },
  { name: '✗ quinientos personas', expect: 'centena concorda com o substantivo', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's10').target = 'Hay quinientos personas en la plaza.'; }) },
  { name: '✗ mil y quinientos', expect: 'sem y depois de centena ou mil', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's9').target = 'Tengo mil y quinientos euros.'; }) },
  { name: '✗ dos miles', expect: 'mil é invariável', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's9').target = 'Tengo dos miles euros.'; }) },
  { name: '✗ mucho caro', expect: 'mucho não vem antes de adjetivo', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's6').target = 'Es mucho caro.'; }) },
  { name: '✗ ¿Cuánto cuesta los huevos?', expect: 'costar concorda com a coisa', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's3').target = '¿Cuánto cuesta los huevos?'; }) },
  { name: '✗ los huevos cuesta', expect: 'concordância: "los huevos cuesta"', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's4').target = 'Los huevos cuesta 2,20 €.'; }) },
  { name: '✗ ¿Cuántos cuesta?', expect: 'cuánto invariável', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's1').target = '¿Cuántos cuesta el café?'; }) },
  { name: '✗ costa (regularizado)', expect: 'forma regularizada de verbo irregular (✗ costa', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's1').target = '¿Cuánto costa el café?'; }) },
  { name: '✗ custa (português)', expect: 'palavra do português (portunhol): "custa"', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's1').target = '¿Cuánto custa el café?'; }) },
  { name: '✗ preço com ponto decimal', expect: 'preço com vírgula decimal', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's2').target = 'El café cuesta 1.50 €.'; }) },
  { name: '✗ € antes do número', expect: 'número, espaço e € depois', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's14').target = 'Una caña cuesta €2.'; }) },
  { name: '✗ ttsText com algarismo', expect: 'sem algarismos nem €', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's2').audio = { ttsText: 'El café cuesta 1,50 euros.' }; }) },
  { name: '✗ uno euro (ttsText)', expect: '(apócope)', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's2').audio = { ttsText: 'El café cuesta uno euro con cincuenta.' }; }) },
  { name: '✗ dos euro (ttsText)', expect: 'euro no singular só com un', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's14').audio = { ttsText: 'Una caña cuesta dos euro.' }; }) },
  { name: '✗ pronome antes do T6-l4', expect: 'só a partir do T6-l4', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's6').target = '¿El café? Lo quiero yo.'; }) },
  { name: '✗ comprarlo antes do T6-l4', expect: 'só a partir do T6-l4', mutate: (r) => r(L('t6/l3.json'), (j) => { sent(j, 's6').target = 'Quiero beberlo.'; }) },
  { name: '✗ un kilo tomates', expect: 'quantidade + de + produto', mutate: (r) => r(L('t6/l4.json'), (j) => { sent(j, 's1').target = 'Compro un kilo tomates.'; }) },
  { name: '✗ compro la', expect: 'objeto direto vem antes do verbo conjugado', mutate: (r) => r(L('t6/l4.json'), (j) => { sent(j, 's6').target = '¿Y la fruta? Compro la.'; }) },
  { name: '✗ compro ellas', expect: '✗ Compro ella → ✓ La compro', mutate: (r) => r(L('t6/l4.json'), (j) => { sent(j, 's8').target = '¿Tienes las naranjas? Sí, tengo ellas.'; }) },
  { name: '✗ comprar-lo', expect: 'pronome sem hífen', mutate: (r) => r(L('t6/l4.json'), (j) => { sent(j, 's10').target = '¿El pan? Puedo comprar-lo yo.'; }) },
  { name: '✗ pronome sem concordância', expect: 'objeto direto concorda com o substantivo (pescado → lo)', mutate: (r) => r(L('t6/l4.json'), (j) => { sent(j, 's9').target = 'El pescado no la como.'; }) },
  { name: '✗ el mercado abren', expect: 'concordância: "el mercado abren"', mutate: (r) => r(L('t6/l4.json'), (j) => { sent(j, 's14').target = 'El mercado abren a las nueve.'; }) },
  { name: '✗ ¿Qué hay de sobremesa?', expect: 'el postre', mutate: (r) => r(L('t6/l5.json'), (j) => { sent(j, 's3').target = '¿Qué hay de sobremesa?'; }) },
  { name: 'forma de costar não declarada', expect: 'forma irregular "cuestan" de costar não declarada', mutate: (r) => r('_producao/lexico-a1.json', (j) => { j.lessons['basico-t6-l3'] = j.lessons['basico-t6-l3'].filter((f: string) => f !== 'cuestan'); }) },
  // T7: gustar, objeto indireto, conmigo, por qué × porque, jugar × tocar, adjetivos
  { name: '✗ yo gusto de', expect: 'gustar sem de', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's1').target = 'Yo gusto de cine.'; }) },
  { name: '✗ yo gusto', expect: 'quem gosta vem com pronome', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's1').target = 'Yo gusto el cine.'; }) },
  { name: '✗ yo me gusta', expect: 'a mí me gusta (✗ yo me gusta)', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's9').target = 'Yo me gusta el cine.'; }) },
  { name: '✗ me gusta las series', expect: 'me gustan los… (✗ me gusta los…)', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's2').target = 'Me gusta las series.'; }) },
  { name: '✗ te gustan bailar', expect: 'me gusta bailar (✗ me gustan el…)', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's3').target = '¿Te gustan bailar?'; }) },
  { name: '✗ me gustan el cine', expect: 'me gusta el… / me gusta bailar', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's1').target = 'Me gustan el cine.'; }) },
  { name: '✗ a mí gusta', expect: 'falta o pronome', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's11').target = 'A mí gusta mucho el cine.'; }) },
  { name: '✗ a Lucía me gusta', expect: 'pronome de objeto indireto concorda com a pessoa', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's4').target = 'A Lucía me gusta cocinar.'; }) },
  { name: '✗ a mis hijos le', expect: 'pronome de objeto indireto concorda com a pessoa', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's13').target = 'A mis hijos le gusta la música.'; }) },
  { name: '✗ la gusta (laísmo)', expect: 'com gustar, o pronome é le/les', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's4').target = 'A Lucía la gusta cocinar.'; }) },
  { name: '✗ me encanta mucho', expect: 'encantar já é gostar muito', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's14').target = 'Me encanta mucho dibujar.'; }) },
  { name: '✗ me gusta muy', expect: 'me gusta mucho; ✗ me gusta muy', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's9').target = 'No me gusta muy.'; }) },
  { name: '✗ me gosta (português)', expect: 'palavra do português (portunhol): "gosta"', mutate: (r) => r(L('t7/l1.json'), (j) => { sent(j, 's1').target = 'Me gosta el cine.'; }) },
  { name: '✗ le antes do T7-l1', expect: '"le" ainda não foi ensinado', mutate: (r) => r(L('t6/l5.json'), (j) => { sent(j, 's5').target = 'Le invito yo.'; }) },
  { name: '✗ con mí', expect: 'conmigo / contigo', mutate: (r) => r(L('t7/l3.json'), (j) => { sent(j, 's1').target = '¿Vienes con mí al concierto?'; }) },
  { name: '✗ con ti', expect: 'conmigo / contigo', mutate: (r) => r(L('t7/l3.json'), (j) => { sent(j, 's2').target = 'Sí, voy con ti.'; }) },
  { name: '✗ para tí', expect: 'ti sem acento', mutate: (r) => r(L('t7/l3.json'), (j) => { sent(j, 's3').target = 'Este regalo es para tí.'; }) },
  { name: '✗ también no', expect: 'tampoco', mutate: (r) => r(L('t7/l3.json'), (j) => { sent(j, 's5').target = 'A mí también no.'; }) },
  { name: '✗ comigo (português)', expect: 'palavra do português (portunhol): "comigo"', mutate: (r) => r(L('t7/l3.json'), (j) => { sent(j, 's1').target = '¿Vienes comigo al concierto?'; }) },
  { name: '✗ juego fútbol', expect: 'jugar al fútbol', mutate: (r) => r(L('t7/l2.json'), (j) => { sent(j, 's1').target = 'Los domingos juego fútbol.'; }) },
  { name: '✗ juega la guitarra', expect: 'instrumento é com tocar', mutate: (r) => r(L('t7/l2.json'), (j) => { sent(j, 's8').target = 'Mateo juega la guitarra.'; }) },
  { name: '✗ toca a la guitarra', expect: 'tocar + artigo, sem a', mutate: (r) => r(L('t7/l2.json'), (j) => { sent(j, 's8').target = 'Mateo toca a la guitarra.'; }) },
  { name: '✗ ¿Porque…?', expect: 'na pergunta: ¿por qué…?', mutate: (r) => r(L('t7/l4.json'), (j) => { sent(j, 's5').target = '¿Porque no te gusta el fútbol?'; }) },
  { name: '✗ por qué na resposta', expect: 'fora de pergunta, a causa é porque', mutate: (r) => r(L('t7/l4.json'), (j) => { sent(j, 's6').target = 'Por qué es aburrido.'; }) },
  { name: '✗ por que sem acento', expect: 'por qué (pergunta, com acento)', mutate: (r) => r(L('t7/l4.json'), (j) => { sent(j, 's5').target = '¿Por que no te gusta el fútbol?'; }) },
  { name: '✗ un bueno plan', expect: 'buen / mal (un buen plan', mutate: (r) => r(L('t7/l4.json'), (j) => { sent(j, 's9').target = 'Es un bueno plan.'; }) },
  { name: '✗ una buen idea', expect: 'buen/mal só antes de masculino singular', mutate: (r) => r(L('t7/l5.json'), (j) => { sent(j, 's5').target = 'Es una buen idea.'; }) },
  { name: '✗ película divertido', expect: 'adjetivo concorda com o substantivo', mutate: (r) => r(L('t7/l4.json'), (j) => { sent(j, 's1').target = 'La película es muy divertido.'; }) },
  { name: '✗ conciertos divertidas', expect: 'adjetivo concorda com o substantivo', mutate: (r) => r(L('t7/l4.json'), (j) => { sent(j, 's2').target = 'Los conciertos son divertidas.'; }) },
  { name: '✗ ¡Que pena!', expect: 'exclamação com qué tem acento', mutate: (r) => r(L('t7/l5.json'), (j) => { sent(j, 's4').target = '¡Que pena!'; }) },
  { name: '✗ desculpa (português)', expect: 'palavra do português (portunhol): "desculpa"', mutate: (r) => r(L('t7/l5.json'), (j) => { sent(j, 's2').target = 'Desculpa, es que tengo que estudiar.'; }) },
  { name: '✗ ¡Qué legal!', expect: 'palavra do português (portunhol): "legal"', mutate: (r) => r(L('t7/l4.json'), (j) => { sent(j, 's12').target = '¡Qué legal!'; }) },
  // T8: ser × estar, tener hambre/sed/sueño/prisa, hace calor, doler, cores e roupas
  { name: '✗ estoy con hambre', expect: 'se têm: tengo hambre', mutate: (r) => r(L('t8/l2.json'), (j) => { sent(j, 's9').target = '¿Estás con hambre, Thiago?'; }) },
  { name: '✗ estoy con mucho sueño', expect: 'se têm: tengo hambre', mutate: (r) => r(L('t8/l2.json'), (j) => { sent(j, 's11').target = 'Estoy con mucho sueño.'; }) },
  { name: '✗ estoy con prisa', expect: 'se têm: tengo hambre', mutate: (r) => r(L('t8/l2.json'), (j) => { sent(j, 's12').target = 'Lo siento, estoy con prisa.'; }) },
  { name: '✗ mucho hambre', expect: 'mucha hambre', mutate: (r) => r(L('t8/l2.json'), (j) => { line(j, 'd2', 'd2-6').target = '¡Qué pena! Yo tengo mucho hambre.'; }) },
  { name: '✗ mucha sueño', expect: 'mucho sueño', mutate: (r) => r(L('t8/l2.json'), (j) => { sent(j, 's11').target = 'Tengo mucha sueño.'; }) },
  { name: '✗ soy cansada', expect: 'estado é com estar', mutate: (r) => r(L('t8/l2.json'), (j) => { sent(j, 's1').target = 'Lucía es simpática, pero hoy es cansada.'; }) },
  { name: '✗ está alto', expect: 'característica é com ser', mutate: (r) => r(L('t8/l1.json'), (j) => { sent(j, 's1').target = 'Mi hermano está alto y moreno.'; }) },
  { name: '✗ estoy enfermera', expect: 'profissão é com ser', mutate: (r) => r(L('t8/l2.json'), (j) => { sent(j, 's14').target = 'Estoy enfermera y estoy en el hospital.'; }) },
  { name: '✗ soy bien', expect: 'estar bien', mutate: (r) => r(L('t8/l2.json'), (j) => { sent(j, 's13').target = 'Soy bien, gracias.'; }) },
  { name: '✗ estoy de Brasil', expect: 'origem é com ser', mutate: (r) => r(L('t8/l2.json'), (j) => { sent(j, 's14').target = 'Estoy de Brasil y estoy en el hospital.'; }) },
  { name: '✗ hoy está calor', expect: 'o tempo é com hace', mutate: (r) => r(L('t8/l5.json'), (j) => { sent(j, 's2').target = 'Hoy está calor y viento.'; }) },
  { name: '✗ está frío (tempo)', expect: 'o tempo é com hace', mutate: (r) => r(L('t8/l5.json'), (j) => { sent(j, 's6').target = 'Hace sol, pero está frío.'; }) },
  { name: '✗ hace nublado', expect: 'está nublado / llueve', mutate: (r) => r(L('t8/l5.json'), (j) => { sent(j, 's5').target = 'Hoy hace nublado.'; }) },
  { name: '✗ llove (regularizado)', expect: 'forma regularizada', mutate: (r) => r(L('t8/l5.json'), (j) => { sent(j, 's4').target = 'En Madrid no llove mucho.'; }) },
  { name: '✗ hace mucha calor', expect: 'concorda com o substantivo', mutate: (r) => r(L('t8/l5.json'), (j) => { sent(j, 's3').target = 'En verano hace mucha calor en Madrid.'; }) },
  { name: '✗ la dolor', expect: 'gênero errado (el dolor)', mutate: (r) => r(L('t8/l3.json'), (j) => { sent(j, 's6').target = 'Tengo una dolor de cabeza.'; }) },
  { name: '✗ me duele los pies', expect: 'doler concorda com o que dói', mutate: (r) => r(L('t8/l3.json'), (j) => { sent(j, 's2').target = 'Me duele los pies.'; }) },
  { name: '✗ me duelen la cabeza', expect: 'doler concorda com o que dói', mutate: (r) => r(L('t8/l3.json'), (j) => { sent(j, 's1').target = 'Me duelen la cabeza.'; }) },
  { name: '✗ me duele mi cabeza', expect: 'o corpo vai com artigo', mutate: (r) => r(L('t8/l3.json'), (j) => { sent(j, 's1').target = 'Me duele mi cabeza.'; }) },
  { name: '✗ mi cabeza duele', expect: 'a parte do corpo vem depois', mutate: (r) => r(L('t8/l3.json'), (j) => { sent(j, 's1').target = 'Mi cabeza duele.'; }) },
  { name: '✗ a Thiago duele', expect: 'falta o pronome', mutate: (r) => r(L('t8/l3.json'), (j) => { sent(j, 's4').target = 'A Thiago duele mucho la garganta.'; }) },
  { name: '✗ el mano', expect: 'gênero errado de "mano"', mutate: (r) => r(L('t8/l3.json'), (j) => { sent(j, 's8').target = 'Me duele el mano derecha.'; }) },
  { name: '✗ camiseta rojo', expect: 'adjetivo concorda com o substantivo', mutate: (r) => r(L('t8/l4.json'), (j) => { sent(j, 's1').target = 'Llevo una camiseta rojo.'; }) },
  { name: '✗ los zapatos blanco', expect: 'adjetivo concorda com o substantivo', mutate: (r) => r(L('t8/l4.json'), (j) => { sent(j, 's4').target = 'Me gustan los zapatos blanco.'; }) },
  { name: '✗ los ojos azul', expect: 'concorda com o substantivo em número', mutate: (r) => r(L('t8/l4.json'), (j) => { sent(j, 's13').target = 'Tiene los ojos azul.'; }) },
  { name: '✗ camiseta roxa (português)', expect: 'palavra do português (portunhol): "roxa"', mutate: (r) => r(L('t8/l4.json'), (j) => { sent(j, 's1').target = 'Llevo una camiseta roxa.'; }) },
  { name: '✗ el pelo loiro (português)', expect: 'palavra do português (portunhol): "loiro"', mutate: (r) => r(L('t8/l1.json'), (j) => { sent(j, 's2').target = 'Tiene el pelo loiro.'; }) },
  { name: '✗ doler sem a marca 3ª pessoa', expect: 'forma irregular "duelo"', mutate: (r) => {
    const fix = (j: J) => { const v = (Array.isArray(j) ? j.find((x: J) => x.id === 'v-doler') : voc(j, 'v-doler')); v.term = 'doler (o>ue)'; };
    r(L('t8/l3.json'), fix); r('_producao/registro-a1.json', fix);
  } },
  // T9: ir a + infinitivo, necesitar, tener que, hay que, apetecer, mensagens e a trilha fechada
  { name: '✗ vas hacer', expect: 'o a é obrigatório', mutate: (r) => r(L('t9/l1.json'), (j) => { sent(j, 's2').target = '¿Qué vas hacer esta tarde?'; }) },
  { name: '✗ vamos cenar', expect: 'o a é obrigatório', mutate: (r) => r(L('t9/l1.json'), (j) => { sent(j, 's3').target = 'Esta noche vamos cenar en el bar.'; }) },
  { name: '✗ necesito de', expect: 'necesitar vai sem de', mutate: (r) => r(L('t9/l2.json'), (j) => { sent(j, 's3').target = 'Necesito de tu pasaporte.'; }) },
  { name: '✗ necesitamos de', expect: 'necesitar vai sem de', mutate: (r) => r(L('t9/l2.json'), (j) => { sent(j, 's13').target = 'Necesitamos de dos fotos para el formulario.'; }) },
  { name: '✗ tienes de rellenar', expect: 'tener que + infinitivo', mutate: (r) => r(L('t9/l2.json'), (j) => { sent(j, 's1').target = 'Tienes de rellenar el formulario.'; }) },
  { name: '✗ yo hay que', expect: 'hay que é impessoal', mutate: (r) => r(L('t9/l2.json'), (j) => { sent(j, 's2').target = 'Yo hay que firmar aquí.'; }) },
  { name: '✗ preciso (português)', expect: 'palavra do português (portunhol): "preciso"', mutate: (r) => r(L('t9/l2.json'), (j) => { sent(j, 's3').target = 'Preciso tu pasaporte.'; }) },
  { name: '✗ conduco (regularizado)', expect: 'forma regularizada', mutate: (r) => r(L('t9/l3.json'), (j) => { sent(j, 's11').target = '¿Conduces tú o conduco yo?'; }) },
  { name: '✗ le apetece unas tapas', expect: 'apetecer concorda com a coisa', mutate: (r) => r(L('t9/l4.json'), (j) => { sent(j, 's12').target = 'A Mateo le apetece unas tapas.'; }) },
  { name: '✗ te apetecen venir', expect: 'apetecer concorda com a coisa', mutate: (r) => r(L('t9/l4.json'), (j) => { sent(j, 's1').target = '¿Te apetecen venir a mi fiesta?'; }) },
  { name: '✗ a Mateo apetecen', expect: 'falta o pronome', mutate: (r) => r(L('t9/l4.json'), (j) => { sent(j, 's12').target = 'A Mateo apetecen unas tapas.'; }) },
  { name: '✗ ¡Parabéns!', expect: 'palavra do português (portunhol): "parabéns"', mutate: (r) => r(L('t9/l4.json'), (j) => { sent(j, 's7').target = '¡Parabéns! Hoy es tu cumpleaños.'; }) },
  { name: '✗ Querida Lucía, (vírgula)', expect: 'termina com dois-pontos', mutate: (r) => r(L('t9/l5.json'), (j) => { sent(j, 's1').target = 'Querida Lucía,'; }) },
  { name: '✗ vírgula na saudação do texto', expect: 'termina com dois-pontos', mutate: (r) => r(L('t9/l5.json'), (j) => { ex(j, 'e6').passage = ex(j, 'e6').passage.replace('Querida Lucía:', 'Querida Lucía,'); }) },
  { name: '✗ Querido Lucía', expect: 'concorda com a pessoa', mutate: (r) => r(L('t9/l5.json'), (j) => { sent(j, 's1').target = 'Querido Lucía:'; }) },
  { name: '✗ Querida Mateo', expect: 'concorda com a pessoa', mutate: (r) => r(L('t9/l5.json'), (j) => { sent(j, 's8').target = 'Querida Mateo: ¿Te apetece venir el lunes?'; }) },
  { name: '✗ trilha com 25 falsos amigos', expect: 'o máximo é 24', mutate: (r) => {
    const fix = (j: J) => { const v = Array.isArray(j) ? j.find((x: J) => x.id === 'v-tarta') : voc(j, 'v-tarta'); v.tags = ['falso-amigo']; };
    r(L('t9/l4.json'), fix); r('_producao/registro-a1.json', fix);
  } },
  { name: '✗ trilha fechada com 23 falsos amigos', expect: 'trecho A1 fechado', mutate: (r) => {
    const fix = (j: J) => { const v = Array.isArray(j) ? j.find((x: J) => x.id === 'v-pastel') : voc(j, 'v-pastel'); delete v.tags; };
    r(L('t9/l4.json'), fix); r('_producao/registro-a1.json', fix);
  } },
  // T10 e Exame de Progressão (basico-exame)
  { name: '✗ marco do A1 errado no T10', expect: 'marco do A1 diferente das lições', mutate: (r) => r(L('t10/l1.json'), (j) => { j.grammar[0].blocks[0].md = j.grammar[0].blocks[0].md.replace('521 vocábulos', '520 vocábulos'); }) },
  { name: '✗ T10 sem o dado oficial da Tarefa 2', expect: 'dado oficial do DELE A1', mutate: (r) => r(L('t10/l1.json'), (j) => { j.grammar[2].blocks[1].md = j.grammar[2].blocks[1].md.replace('30 a 40 palavras', '20 a 30 palavras'); }) },
  { name: '✗ exercício do T10 no banco do Desafio', expect: 'em orientação use só', mutate: (r) => r(L('t10/l1.json'), (j) => { ex(j, 'e1').use = ['practice', 'quiz']; }) },
  { name: '✗ T10 com 4 exercícios', expect: 'guia final: 3 exercícios', mutate: (r) => r(L('t10/l1.json'), (j) => { j.exercises.push({ ...ex(j, 'e1'), id: 'e4' }); }) },
  { name: '✗ cognato idêntico no Exame', expect: 'cognato idêntico', mutate: (r) => r(EXAM, (j) => {
    const base = j.exercises.find((e: J) => e.id.startsWith('vg-'));
    const pastel = { ...base, id: 'vg-pastel-x', question: 'el hotel', options: ['o hotel', 'a casa', 'o banco', 'a mesa'], correct: [0] };
    j.exercises.push(pastel); j.sections[0].exerciseIds.push('vg-pastel-x');
  }) },
  { name: '✗ mínimo da seção alterado', expect: 'seção difere do aprovado', mutate: (r) => r(EXAM, (j) => { j.sections[0].minScore = 10; }) },
  { name: '✗ tempo das seções ≠ tempo total', expect: 'tempo total', mutate: (r) => r(EXAM, (j) => { j.sections[2].timeLimitSec = 1500; }) },
  { name: '✗ escuta do Exame sem maxPlays 2', expect: 'maxPlays 2', mutate: (r) => r(EXAM, (j) => { j.exercises.find((e: J) => e.id === 'ex-a1-q1').maxPlays = 3; }) },
  { name: '✗ cópia de questão alterada', expect: 'cópia diferente da questão original', mutate: (r) => r(EXAM, (j) => {
    const e = j.exercises.find((x: J) => x.id.startsWith('t1l1-') && x.type === 'multiple_choice'); e.options[1] = e.options[1] + ' ';
  }) },
  { name: '✗ questão de lição fora do banco', expect: 'fica fora do banco do Exame', mutate: (r) => r(EXAM, (j) => {
    const id = j.exercises.find((x: J) => x.id.startsWith('t2l1-')).id;
    j.exercises = j.exercises.filter((x: J) => x.id !== id);
    for (const s of j.sections) s.exerciseIds = s.exerciseIds.filter((x: string) => x !== id);
  }) },
  { name: '✗ só 5 textos de leitura', expect: '6 textos curtos próprios', mutate: (r) => r(EXAM, (j) => {
    j.exercises = j.exercises.filter((x: J) => !x.id.startsWith('ex-r6-'));
    for (const s of j.sections) s.exerciseIds = s.exerciseIds.filter((x: string) => !x.startsWith('ex-r6-'));
  }) },
  { name: '✗ diálogo do Exame curto', expect: 'pelo menos 6 falas', mutate: (r) => r(EXAM, (j) => {
    const s = j.sentences.find((x: J) => x.id === 'ex-a1');
    s.target = 'Thiago: Mateo, ¿jugamos al fútbol el sábado? Mateo: El sábado no puedo, es que trabajo en el bar.';
    s.translation = 'Thiago: Mateo, vamos jogar futebol no sábado? Mateo: No sábado não posso, é que trabalho no bar.';
    s.audio.ttsText = 'Mateo, ¿jugamos al fútbol el sábado? El sábado no puedo, es que trabajo en el bar.';
  }) },
  { name: '✗ ttsText do diálogo com os nomes', expect: 'lê só as falas', mutate: (r) => r(EXAM, (j) => { const s = j.sentences.find((x: J) => x.id === 'ex-a2'); s.audio.ttsText = s.target; }) },
  { name: '✗ personagem fora do elenco no Exame', expect: 'fora do elenco fixo: "Pedro"', mutate: (r) => r(EXAM, (j) => {
    const s = j.sentences.find((x: J) => x.id === 'ex-a3'); s.target = s.target.replaceAll('Javier:', 'Pedro:'); s.translation = s.translation.replaceAll('Javier:', 'Pedro:');
  }) },
  { name: '✗ português no texto próprio', expect: 'palavra do português (portunhol): "beijos"', mutate: (r) => r(EXAM, (j) => {
    for (const e of j.exercises) if (e.id.startsWith('ex-r2-')) e.passage = e.passage.replace('Besos', 'Beijos');
  }) },
  { name: '✗ figura no Exame de Progressão', expect: 'figuras só em Simulados', mutate: (r) => r(EXAM, (j) => {
    j.exercises.find((x: J) => x.id === 'ex-r1-q1').figure = { src: 'exams/mock/figures/x.svg', alt: 'x' };
  }) },
  { name: '✗ Exame fora do manifesto', expect: 'series[basico].exam ausente', mutate: (r) => {
    r('_producao/manifest-es-pt.json', (j) => { delete j.series[0].exam; }); r('_producao/series-basico.json', (j) => { delete j.exam; });
  } },
  { name: '✗ alternativas repetidas na questão de significado', expect: 'alternativas', mutate: (r) => r(EXAM, (j) => {
    const e = j.exercises.find((x: J) => x.id.startsWith('vg-')); e.options[(e.correct[0] + 1) % 4] = e.options[(e.correct[0] + 2) % 4];
  }) },
  // Simulados no formato do DELE A1 (dele-a1-1, dele-a1-2)
  { name: '✗ Simulados fora do manifesto', expect: 'Simulados no formato do DELE A1 diferentes do aprovado', mutate: (r) => {
    r('_producao/manifest-es-pt.json', (j) => { delete j.mockExams; }); r('_producao/mock-entries-es.json', (j) => { j.length = 0; });
  } },
  { name: '✗ tempo da prova de leitura alterado', expect: 'prova difere do formato aprovado', mutate: (r) => r(MOCK1, (j) => { j.sections[0].timeLimitSec = 2400; j.timeLimitSec = 3900; }) },
  { name: '✗ mínimo da prova de audição alterado', expect: 'prova difere do formato aprovado', mutate: (r) => r(MOCK2, (j) => { j.sections[1].minScore = 12; }) },
  { name: '✗ Simulado embaralhado', expect: 'shuffle false', mutate: (r) => r(MOCK1, (j) => { j.sections[0].shuffle = true; }) },
  { name: '✗ item fora da ordem oficial', expect: 'fora da ordem oficial', mutate: (r) => r(MOCK1, (j) => { const ids = j.sections[1].exerciseIds; [ids[0], ids[5]] = [ids[5], ids[0]]; }) },
  { name: '✗ scoreGroups no Simulado', expect: 'sem scoreGroups', mutate: (r) => r(MOCK2, (j) => { j.scoreGroups = [{ id: 'g', title: 'G', sectionIds: ['comprension-lectura'], minScore: 15 }]; }) },
  { name: '✗ instruções sem o aviso de não oficial', expect: 'as instruções precisam dizer "não oficial"', mutate: (r) => r(MOCK1, (j) => { j.instructions = j.instructions.replace('não oficial', 'oficial'); }) },
  { name: '✗ Leitura T1 sem figuras na última pergunta', expect: '3 alternativas em figura', mutate: (r) => r(MOCK1, (j) => { delete mex(j, 'l1-5').optionFigures; }) },
  { name: '✗ Audição T1 com figura faltando', expect: 'uma figura por alternativa', mutate: (r) => r(MOCK2, (j) => { mex(j, 'a1-2').optionFigures.pop(); }) },
  { name: '✗ escuta do Simulado sem maxPlays 2', expect: 'maxPlays 2', mutate: (r) => r(MOCK1, (j) => { mex(j, 'a2-6').maxPlays = 3; }) },
  { name: '✗ figura com fundo branco', expect: 'fundo ou cor branca fixa', mutate: (_r, root) => svgFix(root, 'dele-a1-1-sol.svg', (x) => x.replace('stroke-linejoin="round">', 'stroke-linejoin="round"><rect width="120" height="120" fill="#ffffff"/>')) },
  { name: '✗ figura com cor fixa', expect: 'cor fixa', mutate: (_r, root) => svgFix(root, 'dele-a1-2-pesa.svg', (x) => x.replace('style="fill:var(--fig-accent)"', 'fill="#3366cc"')) },
  { name: '✗ figura sem viewBox', expect: 'sem viewBox', mutate: (_r, root) => svgFix(root, 'dele-a1-1-tren.svg', (x) => x.replace(' viewBox="0 0 120 120"', '')) },
  { name: '✗ figura com bitmap', expect: 'bitmap embutido', mutate: (_r, root) => svgFix(root, 'dele-a1-2-libro.svg', (x) => x.replace('</svg>', '<image href="data:image/png;base64,AAAA" width="10" height="10"/></svg>')) },
  { name: '✗ figura acima de 8 KB', expect: 'máximo 8 KB', mutate: (_r, root) => svgFix(root, 'dele-a1-1-museo.svg', (x) => x.replace('</svg>', `<!-- ${'x'.repeat(9000)} --></svg>`)) },
  { name: '✗ figura listada que não existe', expect: 'figura listada não existe', mutate: (_r, root) => fs.rmSync(FIG(root, 'dele-a1-2-cine.svg')) },
  { name: '✗ figura órfã', expect: 'figura órfã', mutate: (_r, root) => fs.copyFileSync(FIG(root, 'dele-a1-1-sol.svg'), FIG(root, 'dele-a1-1-luna.svg')) },
  { name: '✗ bitmap no pacote', expect: 'mídia proibida no pacote', mutate: (_r, root) => fs.writeFileSync(path.join(root, 'content/es/exams/foto.png'), 'x') },
  { name: '✗ descrição da figura curta', expect: 'descrição (alt) curta demais', mutate: (r) => r(MOCK1, (j) => { for (const e of j.exercises) for (const f of e.optionFigures ?? []) if (f.src.endsWith('-sol.svg')) f.alt = 'Sol'; }) },
  { name: '✗ frase do Simulado copiada de uma lição', expect: 'frase repetida de basico-t3-l3', mutate: (r) => r(MOCK1, (j) => {
    const s = msent(j, 's-a2-10'); s.target = 'Hola, Júlia, soy Lucía. El banco está en la plaza, delante del parque. ¿Vamos juntas esta tarde?';
  }) },
  { name: '✗ frase repetida entre os Simulados', expect: 'inéditos entre si', mutate: (r) => {
    let msg = '';
    r(MOCK1, (j) => { msg = msent(j, 's-a2-8').target; });
    r(MOCK2, (j) => { const s = msent(j, 's-a2-8'); s.target = msg; });
  } },
  { name: '✗ texto da Leitura T4 curto demais', expect: 'Leitura T4 (texto) com', mutate: (r) => r(MOCK2, (j) => {
    for (const e of j.exercises) if (e.id.startsWith('l4-')) e.passage = e.passage.split('\n').slice(0, 5).join('\n');
  }) },
  { name: '✗ mensagem da Audição T2 com nome de quem fala', expect: 'uma voz só', mutate: (r) => r(MOCK2, (j) => {
    const s = msent(j, 's-a2-9'); s.target = `Lucía: ${s.target}`; s.translation = `Lucía: ${s.translation}`;
  }) },
  { name: '✗ relacionar com a mesma letra em dois itens', expect: 'a mesma opção certa em dois itens', mutate: (r) => r(MOCK1, (j) => { mex(j, 'l2-7').correct = [...mex(j, 'l2-6').correct]; }) },
  { name: '✗ final da Audição T3 que não forma a frase', expect: 'precisam formar a frase do áudio', mutate: (r) => r(MOCK2, (j) => {
    const a = mex(j, 'a3-11'); const b = mex(j, 'a3-12'); [a.correct, b.correct] = [b.correct, a.correct];
  }) },
  { name: '✗ resposta da Audição T4 fora da conversa', expect: 'precisa estar na conversa', mutate: (r) => r(MOCK1, (j) => {
    for (const e of j.exercises) if (e.id.startsWith('a4-')) e.options = e.options.map((o: string) => (o === 'pequeña' ? 'grande' : o));
  }) },
  { name: '✗ palavra não ensinada no Simulado', expect: '"nieva" ainda não foi ensinado', mutate: (r) => r(MOCK2, (j) => {
    for (const e of j.exercises) if (e.id.startsWith('l1-')) e.passage = e.passage.replace('llueve mucho', 'nieva mucho');
  }) },
  { name: '✗ personagem fora do elenco no Simulado', expect: 'fora do elenco fixo: "Pedro"', mutate: (r) => r(MOCK1, (j) => {
    const s = msent(j, 's-a1-1'); s.target = s.target.replaceAll('Thiago:', 'Pedro:'); s.translation = s.translation.replaceAll('Thiago:', 'Pedro:');
  }) },
  { name: '✗ pessoa desconhecida na Leitura T3', expect: 'pessoa fora do elenco', mutate: (r) => r(MOCK1, (j) => { const e = mex(j, 'l3-12'); e.question = e.question.replace('Sergio:', 'Raúl:'); }) },
  { name: 'soletração antes do alfabeto', expect: 'soletração antes do alfabeto', mutate: (r) => r(L('t1/l1.json'), (j) => { sent(j, 's5').target = 'Hola, soy J-Ú-L-I-A.'; sent(j, 's5').audio = { ttsText: 'Hola, soy jota, u, ele, i, a.' }; }) },
];

let failed = 0;
const only = process.env.ONLY;
const run = only ? cases.filter((c) => new RegExp(only).test(c.name)) : cases;
for (const c of run) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'alpha-es-'));
  for (const d of ['content', '_producao']) fs.cpSync(path.join(ROOT, d), path.join(tmp, d), { recursive: true });
  const rewrite = (rel: string, fn: (j: J) => void) => {
    const f = path.join(tmp, rel);
    const j = JSON.parse(fs.readFileSync(f, 'utf8'));
    fn(j);
    fs.writeFileSync(f, JSON.stringify(j, null, 2));
  };
  c.mutate(rewrite, tmp);
  const res = spawnSync('npx', ['tsx', path.join(ROOT, 'tools/validate.ts'), '--strict', '--root', tmp], { encoding: 'utf8' });
  const out = res.stdout + res.stderr;
  const ok = res.status === 1 && out.includes(c.expect);
  if (!ok) failed++;
  console.log(`${ok ? '✓' : '✗ FALHOU'}  ${c.name}${ok ? '' : `\n    esperado: "${c.expect}"\n${out.split('\n').slice(-6).join('\n')}`}`);
  fs.rmSync(tmp, { recursive: true, force: true });
}
console.log(`\n${run.length - failed}/${run.length} erros injetados foram acusados`);
process.exit(failed ? 1 : 0);
