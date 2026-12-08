# Atualização do `docs/ARQUITETURA-CORE.md` para o inglês A2 (para o Jaime aplicar)

Pela regra de concorrência, o Chat 3 não edita o `ARQUITETURA-CORE.md`. Os trechos abaixo estão prontos para colar. Cada um diz **onde** entra e **o que** muda. Versão final de 08/12/2026, com o A2 fechado: 55 lições, Exame de Progressão e 2 Simulados no formato do A2 Key.

---

## 1. Linha de status (topo do arquivo, linha "Status (…)")

No trecho do Chat 3, trocar:

> **Chat 3 (inglês): Nível A1 concluído em 02/12, ainda fora do monorepo (`GRADE-A1.md`)**

por:

> **Chat 3 (inglês): Nível A1 concluído em 02/12, ainda fora do monorepo (`GRADE-A1.md`); Nível A2 concluído em 08/12 (55 lições, 458 vocábulos, Exame de Progressão e 2 Simulados A2 Key), também fora do monorepo (`GRADE-EN-A2.md`)**

## 2. Bullet "Chat 3 (inglês)" (logo abaixo do status)

Acrescentar ao fim do bullet:

> **A2 (Pré-Intermediário):** grade aprovada em 07/12 — **10 Tópicos de estudo, 53 lições + 2 guias (T00 e T11), ≈ 460–500 vocábulos novos, trilha de phrasal verbs do 21 ao 45 (+ 2 de reserva)**, Exame de Progressão e 2 Simulados no formato do A2 Key (detalhes e status em `GRADE-EN-A2.md`). Produção em `content/idiomas/ingles/a2/`, com validador próprio (`tools/validate.ts --strict`) que acrescenta lista branca léxica por lição, gates de estrutura e unicidade contra o A1.

## 3. "Decisões vigentes", depois do bullet "Ids do inglês A1 (Chat 3)"

Novo bullet:

> - **Ids do inglês A2 (Chat 3, aprovados em 07/12):** Série `pre-intermediario` (para o aluno, "Nível Pré-Intermediário"); Tópicos `pre-intermediario-t00`, `pre-intermediario-t1` … `pre-intermediario-t10`, `pre-intermediario-t11`; lições `pre-intermediario-tN-lM` em `lessons/pre-intermediario/tN/lM.json`; Exame `pre-intermediario-exame`; Simulados `a2-key-1` e `a2-key-2`. É o mesmo padrão do A1 (e do futuro A2 do espanhol).

## 4. "Rigor curricular do conteúdo", tabela do inglês

Substituir as linhas **A2** e **B1** por:

```
| Pré-Intermediário | A2 | **Grade aprovada em 07/12 (`GRADE-EN-A2.md`): 10 Tópicos / 53 lições + 2 guias** — 1. Como Foram as Férias? (was/were, there was/were, past simple regular, did/didn't) · 2. Histórias do Passado (irregulares, past continuous, when/while) · 3. Planos e Previsões (going to, will, present continuous para compromissos, might/may) · 4. Comparando Opções (comparativos, superlativos, as…as, too/enough) · 5. Quantidades, Lugares e a Mudança (a lot of, a few/a little, too much/many, some-/any-/no-/every-, preposições de movimento) · 6. Experiências (present perfect com ever/never, just/already/yet, for/since) · 7. Regras, Saúde e Conselhos (have to, must/mustn't, should, could) · 8. Pessoas e Sentimentos (-ed × -ing, advérbios, possessivos, verbo + to/-ing, too/either) · 9. Convites, Viagens e Comunicação (Why don't we…?, so × because, viagem e telefone) · 10. Um Ano em Chicago (narrativa, **zero e 1º condicional**, revisão) |
| Intermediário | B1 | Present perfect continuous, used to, **2º condicional**, passiva, orações relativas, discurso indireto, past perfect |
```

E acrescentar, logo depois da tabela do inglês:

> No inglês, o **zero e o 1º condicional** (*If it snows, we'll…*) e o **for/since com present perfect** ficam no A2 (decisão de 07/12), como no A2 Key. O 2º condicional e as orações relativas ficam no B1.

## 5. Seção 8 (Exportador Anki), depois do bullet "Inglês A1 (Chat 3)"

Novo bullet:

> - **Inglês A2 (Chat 3):** mesmas regras do A1 (`Ingles::Frases` por lista explícita de frases e falas com 3+ palavras; phrasal verbs em `Ingles::Vocabulario` com a frase de contexto em Frases) e mais uma: **nenhum cartão do A2 repete texto de cartão do A1**, nem vocábulo, id de vocábulo ou phrasal verb do A1 (o validador confere). Tags `CEFR::A2`.

## 6. Seção 9 (Simulados Gerais), depois do bullet do DELE A1

Novo bullet:

> - **A2 Key (inglês, Chat 3, produzidos em 08/12):** `a2-key-1` e `a2-key-2` (`exams/mock/`, entradas em `_producao/mock-exams-en-a2.json` do pacote A2). Reading (5 partes, 30 itens, 40 min, 0–60, mín. 24) e Listening (5 partes, 25 itens, 30 min, 0–40, mín. 16), aprovação **60/100**, prova fixa (`shuffle: false`, sem `draw`, sem `scoreGroups`), `maxPlays: 2`, 15 SVGs por prova só na Listening Parte 1. Writing e Speaking ficam fora da nota, num roteiro de autoavaliação no T11. Aviso obrigatório: "Simulado no formato do A2 Key (KET). Não oficial e sem vínculo com a Cambridge University Press & Assessment."

## 7. Seção 11 (carga cognitiva), bullet "Na produção (Chat 3, inglês, e espanhol)"

Acrescentar ao fim do bullet:

> No **inglês A2**, vale o mesmo controle do espanhol: o validador só aceita, em frases, falas, textos e alternativas, palavras do A1, nomes próprios, vocábulos do A2 já ensinados e formas declaradas no léxico da lição (que precisam aparecer na Gramática dela). Derivações (*-ed*, *-er*, *-est*, *-ly*, *'ve*, *'ll*) só valem a partir da lição que as ensina, e as estruturas do A2 têm lição de entrada (past continuous T2-l5, *going to* T3-l1, present perfect T6, *have to* T7-l1…).

## 8. "Plano de fases", linha do Chat 3

Trocar a coluna de status por:

> **A1 completo (02/12)** ✅, aguardando a integração; **A2 completo (08/12)** ✅ (55 lições, Exame e 2 Simulados A2 Key), aguardando a integração; status em `GRADE-A1.md` e `GRADE-EN-A2.md`
