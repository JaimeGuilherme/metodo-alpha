# Alpha Inglês — Nível Básico (A1) completo

Entrega final do Chat 3 (29/11 a 02/12/2026): todas as lições, o Exame de Progressão e os 2 Simulados CEFR A1. Validado com `npx tsx tools/validate.ts --strict`: **0 erros, 0 avisos**.

## Conteúdo
- `content/en/lessons/basico/t00/l1.json`: guia "Como estudar pelo Método Alpha" (orientação, 5 min, 5 exercícios só de Prática, 0 cartões).
- `content/en/lessons/basico/t1` … `t9`: as 47 lições de estudo (505 vocábulos, 20 phrasal verbs, 122 pontos de gramática, 93 diálogos e textos narrados, 1.218 frases com áudio).
  - T1 Primeiros Contatos (5) · T2 Pessoas e Objetos (6) · T3 Casa e Cidade (5) · T4 Tempo e Rotina (7) · T5 Outras Pessoas (5) · T6 Comida e Compras (5) · T7 Tempo Livre e Gostos (5) · T8 Habilidades e Pedidos (4) · T9 Agora Mesmo (5).
- `content/en/lessons/basico/t10/l1.json`: guia "Parabéns e estratégia de prova" (orientação, 3 min, marcos calculados das lições, 3 exercícios só de Prática, 0 cartões).
- `content/en/exams/progression/basico.json`: Exame de Progressão `basico-exame` (55 questões, 60 min, 60/100, mínimos 12/16/12; banco de 1.002 questões: Vocabulary 624, Grammar & Reading 313, Listening 65).
- `content/en/exams/mock/cefr-a1-1.json` e `cefr-a1-2.json`: Simulados CEFR A1 (55 questões cada: Reading & Use of English 30 / 35 min / 0–60, mín. 24; Listening 25 / 25 min / 0–40, mín. 16; 60/100).
- `content/en/exams/mock/figures/cefr-a1-*.svg`: 32 figuras dos Simulados (16 por prova, 0,3 a 3 KB, em `currentColor`).
- `content/en/_producao/mock-exams-en.json`: entradas dos 2 Simulados para `mockExams[]` do manifesto (substituem o Simulado demo).
- `content/en/_producao/series-basico.json`: entrada `series[basico]` do manifesto `en-pt`, com os 11 Tópicos e `exam` (`newItems` calculado).
- `content/en/_producao/tracks-en.json`: trilha `phrasal-verbs` para `tracks[]` do manifesto (8 lições; trecho A1 fechado com 20 phrasal verbs).
- `content/en/_producao/manifest-en-config.json`: trechos de `script`, `assessment`, `anki` e `pedagogy` exigidos pelo A1 (conferir com o manifesto atual).
- `content/en/_producao/registro-a1.json`: registro global do vocabulário (id, termo, IPA, lição, base do nível, phrasal verb).

## Ferramentas
- `src/*.py`: fontes das lições (helpers em `src/alpha.py`); `python3 src/build.py` gera os JSON, a entrada do manifesto, a trilha, o registro, o Exame (`src/exam.py`) e os Simulados com as figuras (`src/mocks.py` e `src/figures.py`), tira cartões de frase repetidos no Nível e recusa fonte com resto de rascunho (`if False`).
- `schema/index.ts`: schema v3 recriado do espelho `language-pack.ts`, agora com `Exam` (só para validar fora do monorepo).
- `tools/validate.ts`: schema + orientação + carga cognitiva + regras do A1:
  - escopo gramatical por Tópico e, quando preciso, por lição (3ª pessoa no T5; fórmulas de pedido e *can* = lata no T6; pronomes objeto, *but/because/Why* e *Let's* no T7-l3/l4/l5; *can* no T8; present continuous no T9);
  - erros proibidos em frases e falas: concordância (*she don't*, *Does she works?*), contável × incontável (*How many money*, *a bread*), pronomes (*I love she*), *can* (*can to swim*, *Can she cooks?*, *I know swim*), present continuous (*Is raining*, *I'm liking it*, *I working*, *makeing*);
  - IPA, frases completas, Anki com lista explícita de 3+ palavras e sem repetição, phrasal verbs (pos, tag, nota, frase de contexto no Anki, trilha coerente e trecho A1 fechado), elenco fixo, terminologia "Nível"/"método", sem Markdown em tabelas, frases e traduções, escuta idêntica ao áudio, vocabulário único, banco do Desafio;
  - Simulados: formato aprovado e contagem por parte, figuras só na Listening Partes 1 e 4 (15 a 20 por prova, com `alt`), SVGs no padrão do projeto (≤ 5 KB, `viewBox`, `currentColor`, sem bitmap/fonte/script/externo/fundo branco), `maxPlays: 2`, elenco fixo, escopo A1 e conteúdo inédito em relação às lições e ao Exame;
  - Exame de Progressão: schema `Exam`, formato aprovado (20/20/15 questões, 15/25/20 min, mínimos 12/16/12, 55 questões, 60 min, 60/100), banco ≥ 3× o sorteio, cada questão numa seção só, escuta só `choose_text`, sem figuras, entrada do manifesto igual ao arquivo, escopo A1 no conteúdo próprio.

## Integração no monorepo
1. Copiar `content/en/lessons/basico/t00` a `t10` para `content/en/lessons/basico/`, `content/en/exams/progression/basico.json` para `content/en/exams/progression/` e `content/en/exams/mock/` (os 2 Simulados + `figures/`) para `content/en/exams/mock/`.
2. Substituir `series[basico]` do manifesto `en-pt` por `_producao/series-basico.json` (as 2 lições demo do inglês saem; os ids novos são `basico-t1-l1`…; a entrada `exam` já vem junto).
3. Pôr a trilha de `_producao/tracks-en.json` em `tracks[]` do manifesto e trocar `mockExams[]` pelas entradas de `_producao/mock-exams-en.json` (o Simulado demo CEFR A1 #1 sai, junto com o arquivo dele).
4. Conferir `script`, `assessment`, `anki` e `pedagogy` com `_producao/manifest-en-config.json`.
5. Rodar `pnpm content:validate --strict` e `pnpm build`.
6. Na mesma integração: trocar "Série" → "Nível" na UI e nos textos do N5, revisar "curso" → "método" e renomear a T6-l7 do N5 para "Contadores 3".
