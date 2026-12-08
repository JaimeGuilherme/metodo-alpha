# Arquitetura Base (Core) — Plataforma Gamificada de Idiomas (PWA)

Status (04/12/2026): **motor do app concluído (Chat 1)**; **Série Básico (N5) integrada ao repositório (Chat 2)**; **Chat 3 (inglês): Nível A1 concluído em 02/12, ainda fora do monorepo (`GRADE-A1.md`); Nível A2 concluído em 08/12 (55 lições, 458 vocábulos, Exame de Progressão e 2 Simulados A2 Key), também fora do monorepo (`GRADE-EN-A2.md`)**; **chat do espanhol: Nível A1 concluído em 04/12, ainda fora do monorepo (`GRADE-ES-A1.md`)**; próximo no japonês: N4.
- Fases 1, 2A, 2B, 3 e 4 entregues, com os ajustes finais: Trilha com página por Série, regra dos 2 subbaralhos, "Resetar tudo" e builds de deploy.
- **Schema v3**: Série → Tópico → Lição. A Fase 4 só acrescentou campos opcionais (`pedagogy`, `newItems`, `note` no vocabulário, `passage`/`question` nas questões), compatíveis com o conteúdo existente.
- **Chat 2 (japonês):** grade do N5 aprovada — **9 Tópicos e 72 lições** (o T4 passou de 8 para 10) (detalhes em `GRADE-N5.md`). **T1 a T9 prontos e validados (72/72 lições, 104/104 kanji, 792 vocábulos), mais os guias de orientação T00 e T10 e o **Exame de Progressão `basico`**; **patch do motor** (orientação + figura SVG + grupos de pontuação) entregue e testado e **2 Simulados JLPT N5 em tamanho oficial**. **Série Básico (N5) completa e integrada ao monorepo em 29/11** (ver "Integração no repositório" abaixo); próximo: N4.**
- **Chat 3 (inglês):** grade do A1 aprovada em 29/11 — **9 Tópicos de estudo, 47 lições + 2 guias, ≈ 500 vocábulos, trilha de 18 phrasal verbs** (detalhes em `GRADE-A1.md`, que é a **fonte do andamento do inglês**: Tópicos prontos, números e nome da entrega mais recente). **Nível A1 completo em 02/12** (49 lições, 505 vocábulos, 20 phrasal verbs, Exame de Progressão e 2 Simulados CEFR A1), validado no modo estrito (0 erros, 0 avisos). O conteúdo é produzido fora do monorepo e validado com `tools/validate.ts` (ver "Lista de ajustes para a integração do A1"). **A2 (Pré-Intermediário):** grade aprovada em 07/12 — **10 Tópicos de estudo, 53 lições + 2 guias (T00 e T11), ≈ 460–500 vocábulos novos, trilha de phrasal verbs do 21 ao 45 (+ 2 de reserva)**, Exame de Progressão e 2 Simulados no formato do A2 Key (detalhes e status em `GRADE-EN-A2.md`). Produção em `content/idiomas/ingles/a2/`, com validador próprio (`tools/validate.ts --strict`) que acrescenta lista branca léxica por lição, gates de estrutura e unicidade contra o A1.
- **Chat do espanhol:** grade do A1 aprovada em 03/12 — **9 Tópicos de estudo, 49 lições + 2 guias, ≈ 520 vocábulos, trilha `falsos-amigos` (24 falsos amigos + 6 expressões)**, variante `es-ES`, PCIC e Simulados no formato do DELE A1 (detalhes em `GRADE-ES-A1.md`, a **fonte do andamento do espanhol**). **Nível A1 completo em 04/12**: 51 lições (49 + 2 guias), 521 vocábulos, a trilha com os 30 itens do A1, o Exame de Progressão `basico-exame` (banco materializado de 948 questões) e os 2 Simulados no formato do DELE A1 (`dele-a1-1`, `dele-a1-2`: 50 itens fixos e 26 figuras SVG cada), validados no modo estrito (0 erros, 0 avisos; 265 erros injetados acusados; plural automático a partir do T2-l3, conjugação regular automática a partir do T4-l2/l3, irregulares do presente gerados pela marca do cartão no T5, preços e objeto direto no T6, gustar e objeto indireto no T7, ser × estar, doler e o tempo com hace no T8, ir a + infinitivo, apetecer e as mensagens no T9, marcos do guia final e Exame no T10, formato oficial, figuras SVG e ineditismo nos Simulados). Produzido fora do monorepo, com validador próprio (`tools/validate.ts`, com léxico por lição).
- **Próximos passos:** ver `PLANO-DE-LANCAMENTO.md`.
  - Chat 2: conteúdo completo de japonês N5 e N4.
  - Chat 3: inglês A1 e A2.
  - Chat do espanhol: integração do A1 no monorepo e grade do A2.
  - Chat 4: landing, Hotmart, trava de acesso e marketing.

## Regras globais do Método Alpha (todos os idiomas, decididas em 29/11/2026)

**1. Terminologia: "Nível" para o aluno, `series` só no código**
- Na interface e em **todo texto voltado para o aluno**, usar sempre **Nível**, nunca "Série". Exemplos: "Nível Básico — A1", "Equivalente ao JLPT N5", "O Exame de Progressão conclui o Nível", "Concluído pelo Exame de Progressão", "Próximo Nível".
- Vale para: Trilha, Início, página do Nível, Cronograma, Simulados, Teste de Proficiência, Perfil, medalhas, Anki (tutorial), conteúdo dos pacotes (`title`, `subtitle`, `description`, `summary`, `instructions`, `explanation`, guias de orientação), landing, Hotmart e marketing.
- **Continua `series` (não muda, para não quebrar o motor nem o progresso salvo):** schema (`SeriesIndex`, `series[]`, `seriesId`, `completedSeries`, `fromLessons: "series"`), ids, rotas (`/trilha/:serieId`), métricas (`series_completed`), nomes de arquivos e funções. Nos docs técnicos do Projeto, "Série" segue como termo interno.
- **Quando aplicar:** na integração do A1 no monorepo, a troca é feita **de uma vez** na UI global e nos textos do Japonês N5 (manifesto `ja-pt`, `instructions` do `basico-exame` e dos Simulados, guias T00/T10 e qualquer texto do aluno que diga "Série").
- **Verificação na integração:** `content:validate --strict` passa a acusar "Série"/"série" nos campos de texto do aluno (erro no modo estrito) e um teste da UI confere que nenhuma string visível usa o termo. Os validadores do Chat 3 e do espanhol (`tools/validate.ts`) já fazem essa checagem, junto com "curso" e "aula".

**2. Posicionamento: "método" (ou "guia autodidata"), nunca "curso"**
- O produto é um **método** de estudo autodidata: não há videoaulas nem tira-dúvidas; o aluno aprende do zero de forma independente, guiado pela trilha, pelo Cronograma, pelo Pomodoro, pelo Anki e pelas provas.
- Nos textos do aluno, da landing, da Hotmart e do marketing: "Método Alpha", "método", "guia autodidata". Evitar "curso", "aula"/"videoaula", "professor"/"tutor" (como papel do produto) e promessas de "tira-dúvidas". "Lição", "Tópico", "Nível" e "aluno" continuam valendo.
- Personagens professores dentro dos diálogos (ex.: Prof. Yamada, Sra. Sato) não são afetados: fazem parte da história, não descrevem o produto.
- Se a plataforma de venda exigir uma categoria de produto, ela não muda o nome nem os textos.
- Na mesma varredura da integração do A1, revisar os textos do N5 que chamem o produto de "curso".

**3. Níveis por idioma**
- Japonês: 5 Níveis (N5 → N1).
- Inglês: **6 Níveis independentes**, um por nível CEFR: A1, A2, B1, B2, C1 e C2. **C1 e C2 nunca são agrupados** (cada um tem grade, Exame de Progressão e Simulados próprios).
- Espanhol (decidido em 03/12): **6 Níveis independentes**, um por nível CEFR (A1, A2, B1, B2, C1 e C2), com currículo pelo **PCIC** (Plan Curricular del Instituto Cervantes) e Simulados no formato das provas **DELE** (não oficiais). Como no inglês, C1 e C2 nunca são agrupados. Selo: "Equivalente ao CEFR A1".

## Decisões vigentes
- **100% PWA estático, custo fixo R$ 0.** Cloudflare Pages (recomendado) ou GitHub Pages.
- Progresso só local (Dexie/IndexedDB) + **backup .json**. Sem backend; o acesso é o link do app na área de membros da Hotmart.
- Monorepo pnpm + Turborepo: `apps/learn` (Vite, **um flavor por idioma**), `apps/landing` estática, e os pacotes `schema`, `core`, `ui` e `content-cli`.
- Bibliotecas: React 19, TypeScript 7, Tailwind 4, Lucide, Dexie, Zustand, React Router 7, Zod 4 e vite-plugin-pwa.
- **O conteúdo é validado com Zod no build** (no dev, os erros aparecem no overlay). O app não carrega o Zod.
- Fonte única do schema: `packages/schema/src`. O doc `claude/language-pack.ts` do Projeto é um espelho dela.
- Ruby inline `{base|leitura}`. Lacunas de exercício: `[[id]]`.
- **Nomenclatura da interface:**
  - **Desafio do Tópico** valida o Tópico e libera o próximo.
  - **Exame de Progressão** conclui o Nível (internamente, a Série) ou permite pulá-lo.
  - Os termos "Testezinho" e "Testezão" foram aposentados.
  - Para o aluno, sempre "Nível" (nunca "Série") e "método" (nunca "curso"): ver "Regras globais do Método Alpha".
- Limitações aceitas: a URL é pública, e o progresso não sincroniza sozinho (só via backup).
- **Ids do japonês N5 renumerados no Chat 2** (antes de haver alunos): Tópicos `basico-t1` a `basico-t9`; a lição demo "Verbos -ます + を" passa a ser `basico-t5-l1`. A partir do lançamento, ids não mudam mais.
- **Ids do inglês A1 (Chat 3):** Tópicos `basico-t00`, `basico-t1` … `basico-t9`, `basico-t10`; lições `basico-tN-lM`. As 2 lições demo do inglês saem do manifesto na integração (o conteúdo delas foi reescrito no T1 e no T2).
- **Ids do inglês A2 (Chat 3, aprovados em 07/12):** Série `pre-intermediario` (para o aluno, "Nível Pré-Intermediário"); Tópicos `pre-intermediario-t00`, `pre-intermediario-t1` … `pre-intermediario-t10`, `pre-intermediario-t11`; lições `pre-intermediario-tN-lM` em `lessons/pre-intermediario/tN/lM.json`; Exame `pre-intermediario-exame`; Simulados `a2-key-1` e `a2-key-2`. É o mesmo padrão do A1 (e do futuro A2 do espanhol).
- **Espanhol (03/12):** pacote `es-pt` (`targetLanguage: es-ES`, `instructionLanguage: pt-BR`), um flavor próprio em `apps/learn`. Ids como no inglês: Tópicos `basico-t00` … `basico-t10`, lições `basico-tN-lM`, Exame `basico-exame`, Simulados `dele-a1-1` e `dele-a1-2`. **Uma voz de síntese por pacote:** a variante do áudio (`es-ES`) vale para todo o conteúdo; as diferenças da América ficam em notas. Respostas digitadas com acento e ñ obrigatórios (`script.answer`: sem diferenciar maiúsculas, ignorando pontuação).


## Integração no repositório (29/11/2026)
Repositório `metodo-alpha` (Método Alpha) (motor final + patch + N5), commits `patch do motor…` e `conteúdo JLPT N5…`.
- **Conteúdo:** `content/ja/lessons/basico/t00…t10` (74 lições), `exams/progression/basico.json`, `exams/mock/jlpt-n5-1.json` e `jlpt-n5-2.json` + 28 figuras. Removidos a lição demo e o Simulado demo `jlpt-n5-01`. Manifesto `ja-pt` **v0.4.0**; trilha `kanji` recalculada (27 lições com kanji). Traços KanjiVG baixados (261 arquivos).
- **Entradas sem arquivo viram "Em breve" de verdade:** lições, Exames e Simulados listados sem arquivo (Pré-Intermediário em diante no japonês; inglês além das 2 lições demo; JLPT N4 #1; CEFR B1 #1) saíram do manifesto. Os Tópicos continuam com título e resumo, com `lessons: []` (o schema já previa isso). Assim `pnpm content:validate --strict` passa **sem erros e sem avisos**. **Regra daqui em diante:** só listar no manifesto lição/prova cujo arquivo exista.
- **Numeração dos Tópicos:** Guias não contam. Helper `studyTopicNumber` (core) + `topicLabel` (app): T1 é "Tópico 1" na lição, no Desafio e no Início, como na página da Série; a lição do guia mostra "Guia: Comece por Aqui".
- **Anki:** o furigana nativo não gera mais espaço duplo quando o texto já tem espaço antes do kanji (`パンを 食[た]べます。`).
- **Markdown das instruções:** o renderizador do app não tem tabelas. As instruções dos Simulados perderam a tabela de partes (a lista "Seções" já mostra questões, tempo e escala); `gen_simulado.py` corrigido. **Regra:** nada de tabela Markdown em `instructions`/`explanation`.
- **Verificação:** `pnpm -r test` 150 testes (schema 44, core 80, app 26); `content:validate --strict` sem erros; `pnpm build` ok (ja e en). No navegador: cards de Guia (T00 aberto, T10 bloqueado), T1 aberto, cronômetro por parte trocando de seção aos 20 e 40 min, figuras SVG no Dark Mode, layout móvel, sem erros no console.
- **Pendência conhecida (anterior ao N5):** o pacote principal do app tem ~564 KB (aviso do Vite acima de 550 KB); dá para separar React/Zustand/Dexie num chunk de vendor.

### Lista de ajustes para a integração do A1 no monorepo (fazer tudo na mesma tacada)
1. **Conteúdo do inglês:** copiar `content/en/lessons/basico/*` da **entrega mais recente do Chat 3** (o nome do zip e os Tópicos incluídos ficam na seção "Status de produção" da `GRADE-A1.md`); substituir `series[basico]` do manifesto `en-pt` por `_producao/series-basico.json` (as 2 lições demo saem); pôr a trilha de `_producao/tracks-en.json` (`phrasal-verbs`) em `tracks[]`; conferir `script`, `assessment`, `anki` e `pedagogy` com `_producao/manifest-en-config.json`; substituir o Simulado demo CEFR A1 #1 quando os Simulados novos existirem.
2. **Validador:** levar para o `content-cli` as regras do A1 de `tools/validate.ts` (escopo gramatical por Tópico, inclusive a 3ª pessoa do present simple só a partir do T5, IPA, Anki com lista explícita de 3+ palavras e sem repetição no Nível, phrasal verbs com pos/tag/nota/frase de contexto no Anki e trilha coerente, elenco fixo nos diálogos, terminologia, escuta idêntica ao áudio).
3. **"Série" → "Nível"** na UI global e em todos os textos do aluno do Japonês N5 (regra global 1).
4. **"curso" → "método"/"guia autodidata"** nos textos do N5 que se refiram ao produto (regra global 2).
5. **Japonês N5, T6-l7:** atualizar o título da lição de "Contadores 2" para **"Contadores 3"** no arquivo da lição e no manifesto `ja-pt` (a T4-l9 já se chama "Contadores 2"). O `GRADE-N5.md` já foi corrigido em 29/11. O id da lição não muda.
6. Rodar `pnpm content:validate --strict`, `pnpm -r test` e `pnpm build` (ja e en) e conferir no navegador (inclusive a trilha Phrasal Verbs).

### Integração do espanhol (o A1 está completo desde 04/12; entrega final `Alpha-Espanhol-A1-Completo.zip`)
1. Copiar `content/es/` da entrega final (lições, `exams/progression/basico.json`, `exams/mock/dele-a1-1.json`, `dele-a1-2.json` e as 52 figuras de `exams/mock/figures/`) e criar o flavor `es` em `apps/learn` (build e deploy próprios).
2. Usar `_producao/manifest-es-pt.json` como manifesto `es-pt` (já com os 6 Níveis, só o Básico com conteúdo, e com `mockExams` de `_producao/mock-entries-es.json`) e a trilha `falsos-amigos` de `_producao/tracks-es.json`.
3. Levar para o `content-cli` as regras do espanhol de `tools/validate.ts`: **léxico por lição** (todo token em espanhol ensinado até a lição; `_producao/lexico-a1.json` + registro), portunhol e ortografia (¿? ¡!, acentos, *ser*, *al/del*, países sem artigo, heterogenéricos e gênero do registro), artigo no termo do substantivo e duas formas do adjetivo, IPA amplo peninsular, Anki e trilha, o Exame materializado e os Simulados (formato oficial do DELE A1, extensão dos textos, ineditismo; as figuras já passam pelo `checkSvgFigure` do schema).
4. Rodar `pnpm content:validate --strict`, `pnpm -r test` e `pnpm build` (ja, en e es) e conferir no navegador, inclusive os Simulados com figuras no Dark Mode e no tema claro.

---

## 1. Hierarquia de 3 níveis: Série → Tópico → Lição

(Para o aluno, a Série se chama **Nível**; ver "Regras globais do Método Alpha".)

```
PackManifest
├─ proficiency: { name: "JLPT", levels: ["N5","N4","N3","N2","N1"] }
├─ series[] ─ Série (nome amigável + selo "Equivalente ao JLPT N5")
│   ├─ topics[] ─ Tópico (ex.: "Hiragana")
│   │   ├─ lessons[] ─ Lição → lessons/<serie>/tN/lM.json
│   │   └─ challenge ─ Desafio do Tópico { questionCount, passPercent, timeLimitSec?, xp?, autoVocabulary?, balanceBySkill? }
│   └─ exam ─ Exame de Progressão → exams/progression/<serie>.json
└─ mockExams[] ─ Simulados Gerais → exams/mock/*.json
```

- **Lição** = Caracteres (traços) → Vocabulário → Gramática (com prática inline) → Situações (diálogos) → **Prática da lição**. Seções vazias são omitidas.
- Concluir a Prática conclui a lição. O XP é proporcional ao aproveitamento (mínimo de 50% do XP; refazer rende 25%).
- Os exercícios têm `use: ["practice","quiz"]`: `practice` entra na Prática da lição; `quiz` entra no banco do Desafio e do Exame.
- Tópico sem lições (`lessons: []`) e Série sem Tópicos aparecem como "Em breve". Desde 29/11 o manifesto só lista lição ou prova cujo arquivo exista.

### Tópicos de orientação (`kind: "orientation"`, decidido no Chat 2)
Guias curtos como **T00 — Comece por Aqui** (antes do T1) e **T10 — Reta Final N5** (depois do T9).
- **Schema** (`TopicIndex`): `kind?: "study" | "orientation"` (padrão `study`). `challenge` passa a ser opcional no tipo, mas o `superRefine` **exige** Desafio em Tópico de estudo e **proíbe** em Tópico de orientação. Orientação: até 2 lições, até 10 min cada, `newItems` 0. Os Tópicos T1–T9 não mudam.
- **Lição de orientação** (`checkOrientationLesson`, aplicado pelo `content:validate` conforme o kind do Tópico): sem caracteres, vocabulário, frases ou diálogos; 2 a 5 exercícios com `use: ["practice"]` (nunca entram no banco do Desafio, do Exame ou do Teste de Proficiência); `flashcards.auto` com `vocabulary`, `characters` e `situations` em `false` e `sentences: []`, sem `custom` → **0 cartões no Anki**. O conteúdo vai em `grammar[]` (seções de texto, tabela e aviso).
- **Patch do motor aplicado no repositório (Chat 2, 29/11):** `Patch-motor-orientacao-figuras-pontuacao.zip` (schema + `core/progress/orientation.ts` + figuras + grupos de pontuação + cronômetro por parte). `media.ts` (checagem de SVG e mídia proibida) passou do content-cli para `packages/schema`. O espelho `claude/language-pack.ts` reflete o schema novo. O que foi ligado:
  - `packages/schema`: substituir `manifest.ts`, `lesson.ts` e `exam.ts` pelos do patch (`TopicKind`, `ORIENTATION_LIMITS`, `checkOrientationLesson`). O validador do Chat 2 já usa esse mesmo schema.
  - `core/progress/path.ts`: Tópico de orientação fica **concluído quando as lições são concluídas**; **não bloqueia** o Tópico seguinte (o desbloqueio padrão olha o Tópico de **estudo** anterior; o T00 já nasce aberto e o T1 também). Série concluída e medalha `topics_completed` contam só Tópicos de estudo.
  - Interface: o Tópico de orientação aparece como card "Guia" na página da Série, sem linha de Desafio; na lição, a seção `grammar` tem o título "Guia" (e não "Gramática"); a Prática de fixação conclui a lição normalmente.
  - Desafio, Exame (`fromLessons: "series"`) e Teste de Proficiência ignoram Tópicos de orientação (já não há questões `quiz` neles).

### Regras da trilha (`core/progress/path.ts`, testadas)
- **Lições:** seguem em sequência dentro do Tópico.
- **Desafio do Tópico:** abre quando todas as lições estão concluídas. Aprovado → **Tópico concluído** → o próximo Tópico é liberado.
- **Série concluída** = Exame de Progressão aprovado (sem Exame: todos os Desafios aprovados).
- **Nivelamento:** o Exame fica disponível a qualquer momento numa Série desbloqueada. Aprovado → Série concluída ("Concluída pelo Exame de Progressão") → próxima liberada.
- **Revisão livre:** numa Série ou Tópico concluídos, todas as lições e Desafios ficam abertos.
- **Próximo passo** (Início): a próxima lição, ou o Desafio do Tópico atual, ou o Exame de Progressão.

### Navegação da Trilha (escala para centenas de lições)
- **`/trilha`:** só os **cards das Séries**. Cada card tem número, nome, status, selo (ex.: "Equivalente ao JLPT N5"), descrição curta, barra de progresso por Tópicos e, na Série atual, "Continuar: <próximo passo>".
- **`/trilha/:serieId`:** página da Série.
  - Cabeçalho com selo e progresso.
  - **Tópicos um embaixo do outro.** Cada um mostra suas **Lições** e o **Desafio do Tópico**; o Tópico atual vem aberto.
  - **Exame de Progressão** no final.
  - Navegação para a Série anterior e a próxima.
  - Série bloqueada também abre: mostra o aviso e o que vem pela frente. Série "em breve" mostra só o aviso.
- **Voltar sempre para a Série certa:** o caminho no topo da lição, o "Voltar" da Prática, do Desafio e do Exame levam para `/trilha/:serieId`. Aprovar o Exame leva à página da próxima Série.

## 2. Desafio do Tópico: aleatório e adaptativo (`core/assessment`)
- **Banco do sorteio:** as questões `quiz` de **todas as lições do Tópico**, mais as **questões geradas do vocabulário**:
  - significado (termo → sentido);
  - inverso (sentido → termo);
  - **leitura** (kanji → kana, só com ruby e anotação fonética, **com o furigana oculto**);
  - escuta (áudio → sentido).
- **Sorteio novo a cada tentativa** (mulberry32 com semente aleatória):
  - nunca repete o mesmo assunto (o mesmo vocábulo cobrado de dois jeitos) na tentativa;
  - equilibra as habilidades pelos pesos de `assessment.skillMix`.
- **Particularidades do idioma:**
  - `assessment.furigana: "learner"`: o furigana do Desafio só aparece nos kanji que o aluno ainda não internalizou (modo progressivo imposto).
  - O pacote escolhe os tipos de questão de vocabulário (o japonês cobra leitura; o inglês e o espanhol, não).
  - A correção de respostas digitadas segue `script.answer`: NFKC, maiúsculas e minúsculas, pontuação e **kana-insensível** (katakana = hiragana). No espanhol, acentos e ñ contam; ¿¡ e o resto da pontuação são ignorados.
- **Correção imediata:** certo ou errado, resposta certa e explicação. No fim: nota, aprovação, desempenho por habilidade e revisão dos erros.

## 3. Exame de Progressão
- O schema `Exam` com `kind: "progression"` tem seções com `fromLessons: "series"` + `draw: N` (sorteia de todas as lições publicadas da Série) e/ou um banco próprio (`exerciseIds`).
- É **cronometrado** e não corrige a cada questão: o resultado e a revisão aparecem no final. Com o tempo esgotado, a prova é entregue com as questões em branco valendo erro.
- **Sair no meio** pede confirmação (a tentativa é perdida).
- **Pontuação:**
  - média ponderada por seção;
  - `minScore` por seção (como no JLPT) pode reprovar mesmo com o total acima do corte;
  - `scoring.scaleMax/passScore` dá a nota na escala oficial.
- Tentativas ficam no histórico (`attempts`: tipo, nota, acertos, datas).
- **Grupos de pontuação** (`Exam.scoreGroups`, patch do Chat 2): somam seções com cronômetro próprio e aplicam um mínimo ao conjunto (JLPT N5/N4/N3). A nota oficial sai de `examVerdict` (`core/assessment/scoreGroups.ts`).
- **Japonês Básico (Chat 2):** `exams/progression/basico.json` (`basico-exame`): 文字・語彙 20 questões/15 min, 文法・読解 20/30 min, 聴解 15/20 min; 108/180 (60%) e mínimo de 24/60 por seção; banco de 608 questões. Entrada do manifesto em `_producao/exam-entry-basico.json` (`series[basico].exam`).
  - **Decisão:** as seções usam só `exerciseIds` + `draw`. O "sorteio de toda a Série" é **materializado** pelo gerador (copia as questões `quiz` de T3–T9 já classificadas por seção), porque `fromLessons: "series"` sorteia do banco inteiro sem separar 文字・語彙 de 文法・読解. O motor não precisa mudar.
  - Diálogos longos da escuta usam uma voz só na síntese (o texto mostra quem fala). Quando houver `.mp3`, basta preencher `audio.src`.
- **Espanhol Básico (pronto em 03/12):** `exams/progression/basico.json` (`basico-exame`), mesmo formato do inglês A1: Vocabulario 20/15 min, Gramática y Lectura 20/25 min, Comprensión Auditiva 15/20 min; 55 questões, 60 min, 60/100 com mínimos 12/16/12 por seção (sem `scoreGroups`). Banco materializado de 948 questões pelo `build.py`: as questões `quiz` de T1–T9 copiadas por seção, 375 questões de significado (sem os 146 cognatos idênticos), 6 textos curtos e 8 diálogos longos próprios; escuta só `choose_text`, `maxPlays: 2`; sem figuras. Entrada do manifesto em `_producao/exam-entry-basico.json`. O schema `Exam` passou a ter espelho em `tools/schema.ts` do espanhol.

## 4. Simulados Gerais
- A aba **Simulados** lista as provas por nível oficial. O schema é o mesmo `Exam` (`kind: "mock"`). Detalhes na seção 9.

## 5. Japonês: ordem dos traços + 2 subbaralhos no Anki
- **Traços:** KanjiVG (kana e kanji) em `content/ja/strokes/` via `pnpm content:strokes`.
  - Modos: animação, passo a passo e números nas posições oficiais.
  - Licença CC BY-SA 3.0, com crédito exibido no visualizador e no Perfil.
  - Os SVGs entram no cache sob demanda.
- **Anki:** `Japones::Frases` (frases com furigana) e `Japones::Kanji_e_Kana` (kana, kanji, compostos e palavras mistas), via `anki.routing` por tipo de cartão. Exportação na seção 8.

## 6. Backup local
- Perfil → Exportar/Importar progresso (.json).
- Provas em andamento (`examRuns`) não vão no backup: são temporárias.
- Formato `lingua-backup` **v3**: gamificação + `lessonProgress` + `attempts` + `sessions` + `pomodoros` + preferências (inclusive disponibilidade semanal e ajustes do Pomodoro).
- Backups **v2** continuam aceitos (entram sem sessões).
- A importação recusa: outro curso, versão futura, versão anterior incompatível e registros corrompidos.
- **Perfil → Zona de perigo → Resetar tudo:** apaga o banco IndexedDB do app e as chaves locais dele (preferências, cronograma, Pomodoro) e recarrega como na primeira vez. Tem confirmação dupla: (1) lista do que será apagado, com atalho para exportar o backup; (2) digitar APAGAR. O cache offline dos arquivos do app e os outros idiomas não são afetados.
- IndexedDB **v5**: tabelas `lessonProgress`, `attempts` (Desafio, Exame, Simulado e Teste de Proficiência), `sessions`, `pomodoros` e `examRuns`, com migração automática que preserva XP, ofensiva e medalhas.

## 7. Cronograma semanal adaptativo + Pomodoro (Fase 3)
Regras puras e testadas em `core/schedule`. A interface fica em `apps/learn/src/features/schedule`.

**Medição do tempo real** (`activityTracker`)
- Cada visita a uma lição, Desafio ou Exame vira uma **sessão** com o tempo **ativo**.
- Conta só com a aba visível e com o aluno ativo: interação nos últimos 3 min, ou um áudio tocando. Durante um foco do Pomodoro a tolerância sobe para 10 min.
- Gravação a cada 15 s e ao sair da tela. Uma sessão nunca atravessa a meia-noite.
- Ao concluir a lição, ficam registrados `timeSpentMs` (todas as visitas) e `firstCompletionMs` (até a 1ª conclusão).

**Fator de ritmo** (`pace.ts`)
- Média geométrica de real ÷ estimado, com mais peso para as lições recentes (meia-vida de 8 lições).
- Um "prior" de 2 lições em 1,0 evita que uma lição isolada mude o plano bruscamente.
- Limites: de 0,5× a 3×. Medições abaixo de 1 min são ignoradas.
- Confiança: baixa (< 3 lições), média (3 a 7) ou alta (8 ou mais).
- Duração prevista de cada lição = estimativa × ritmo. Provas cronometradas mantêm a duração fixa.

**Plano da semana** (`plan.ts`, semana de segunda a domingo)
- A meta de cada dia é a disponibilidade definida pelo aluno, editável a qualquer momento (com presets Leve, Regular e Intenso).
- O **déficit** é o que faltou nos dias passados, em termos líquidos: estudar a mais num dia compensa outro.
- O estudo a mais feito hoje é descontado do déficit.
- O restante é **redistribuído automaticamente** nos dias seguintes, proporcional à disponibilidade de cada um e limitado a +25% por dia.
- O que não cabe de forma realista vira `carryOver`: aparece no aviso e já entra na previsão de término.
- A fila da trilha (lições → Desafio → Exame) é encaixada dia a dia com as durações ajustadas ao ritmo. Hoje desconta o que já foi estudado.
- **Previsão de término** da Série atual, mantendo a disponibilidade semanal.

**Relatório Planejado × Realizado** (`report.ts`)
- Janelas de 7 ou 28 dias.
- Mostra planejado, realizado, % de cumprimento, ritmo, dias com meta cumprida e Pomodoros.
- Gráfico de barras por dia (meta em contorno, estudo em barra preenchida).
- Tabela "Tempo por lição": estimado × real.

**Pomodoro** (`pomodoro.ts`)
- Máquina de estados baseada em **horários absolutos** (`endsAt`), sem depender de `setInterval`.
- Em segundo plano ou com o app fechado, ao voltar, `tick(now)` aplica cada fase que terminou, com o horário exato.
- Padrão 25/5, com pausa longa de 15 min a cada 4 focos. Tudo configurável, inclusive o auto-início.
- No fim de cada fase: som (Web Audio), vibração e notificação do sistema (via Service Worker quando o app está em segundo plano).
- O tempo restante aparece no título da aba e num mini-timer no topo (celular) ou no menu lateral (desktop).
- Cada foco concluído é gravado. Medalhas novas: "Primeira hora", "Dez horas", "Primeiro Pomodoro" e "Foco de aço".
- Limitação do navegador: com o app em segundo plano, a notificação pode atrasar até cerca de 1 min (o navegador limita os timers). O registro do foco sempre usa o horário exato.

## 8. Exportador Anki (Fase 4)
Regras puras e testadas em `core/anki`. Interface na aba **Revisão** e na seção **Flashcards** de cada lição.

**Escopos de exportação**
- Uma lição, um Tópico, uma Série ou "tudo o que já concluí".
- Lição, Tópico e Série incluem o que já está liberado, para o aluno poder adiantar os cartões.
- Arquivo `.txt` (tabulação, recomendado) ou `.csv` (vírgula, necessário no iPhone).

**Regra dos 2 subbaralhos (todos os idiomas, validada pelo schema)**
- Todo pacote define **exatamente 2** subbaralhos em `anki.decks`:
  1. **Frases/Sentenças** (`routing.sentence`): gramática e compreensão de estrutura.
  2. **Vocabulário** (`routing.word`): palavras e caracteres. `routing.character`, quando existe, **tem de ser o mesmo** do vocabulário.
- O validador recusa: 1 ou 3+ subbaralhos, frases e vocabulário no mesmo subbaralho, e caracteres fora do subbaralho de vocabulário.
- Nomes atuais:
  - japonês: `Japones::Frases` e `Japones::Kanji_e_Kana` (o subbaralho de vocabulário: kana, kanji, palavras e verbos);
  - inglês: `Ingles::Frases` e `Ingles::Vocabulario`;
  - espanhol: `Espanhol::Frases` e `Espanhol::Vocabulario`.
  - Para renomear, basta mudar `anki.decks[].name` no manifesto.
- **Diagramas de ordem dos traços (KanjiVG) só no subbaralho de Vocabulário** (palavras e caracteres). Cartões de frase **nunca** recebem diagrama, nem frases escritas à mão (`custom`). Há teste unitário que garante isso.
- **Inglês A1 (Chat 3):** `Ingles::Frases` recebe as frases do banco e as falas de diálogo com 3 palavras ou mais, por **lista explícita** (`situations: false`, `sentences: [ids]`), sem repetir texto no Nível; frases erradas (✗) nunca são `Sentence`, então nunca viram cartão. Phrasal verbs ficam em `Ingles::Vocabulario` (`pos: "phrasal verb"`, tag `phrasal-verb`), e a frase de contexto de cada um vira cartão em Frases. Detalhes em `GRADE-A1.md`.
- **Inglês A2 (Chat 3):** mesmas regras do A1 (`Ingles::Frases` por lista explícita de frases e falas com 3+ palavras; phrasal verbs em `Ingles::Vocabulario` com a frase de contexto em Frases) e mais uma: **nenhum cartão do A2 repete texto de cartão do A1**, nem vocábulo, id de vocábulo ou phrasal verb do A1 (o validador confere). Tags `CEFR::A2`.
- **Espanhol A1:** mesma regra do inglês em `Espanhol::Frases` (lista explícita, 3+ palavras, sem repetição no Nível). Em `Espanhol::Vocabulario`, substantivos com artigo no termo (*la leche*), adjetivos nas duas formas (*rubio, rubia*), verbos com a marca de irregularidade e IPA amplo peninsular; os itens da trilha Falsos Amigos levam a tag `falso-amigo` ou `expresion`, nota "≠ português" e frase de contexto que vira cartão em Frases. Detalhes em `GRADE-ES-A1.md`.

**Formato do arquivo** (cabeçalhos do Anki 2.1.54+, também lidos pelo AnkiDroid e pelo AnkiMobile)
```
#separator:tab · #html:true · #guid column:1 · #deck column:2 · #tags column:5
#columns:GUID  Baralho  Frente  Verso  Tags
```
- A coluna **Baralho** cria os subbaralhos sozinha: `Japones::Frases`, `Japones::Kanji_e_Kana`, `Ingles::Frases`, `Ingles::Vocabulario`, `Espanhol::Frases`, `Espanhol::Vocabulario`.
- O **GUID estável** (`lingua:<pacote>:<lição>:<tipo>:<id>`) faz uma reimportação atualizar os cartões existentes em vez de duplicar.
- **Tags automáticas:**
  - `Japones::Basico::T1_Hiragana`
  - `JLPT::N5` / `CEFR::A1`
  - `licao::<id>`
  - `tipo::frase|palavra|caractere`
  - `escrita::kanji`
  - `pos::verbo_irregular`
  - as tags do conteúdo
- Tipo de nota **Básico** (2 campos). Os campos são HTML.

**Japonês**
- **Frases:** com furigana no **formato nativo do Anki**, `寿司[すし]を 食[た]べます。`, com espaço antes de cada grupo, como o Anki exige.
  - O furigana aparece no cartão quando o modelo usa `{{furigana:Frente}}`. O tutorial cria esse tipo de nota uma vez, com código pronto para copiar.
  - Alternativas: `<ruby>` em HTML (funciona no Básico) ou sem leitura.
- **Kanji_e_Kana:** kana, kanji, palavras e verbos.
  - A Frente mostra a palavra **sem** leitura, para treinar a leitura.
  - O Verso traz leitura em kana, romaji, significado, classe gramatical, nota de uso e frase de exemplo.
  - Inclui o **diagrama de ordem dos traços** (SVG do KanjiVG embutido no próprio cartão, sem arquivo de mídia, em quadro branco legível no modo noturno), com o crédito CC BY-SA.
  - Caracteres trazem leituras on/kun, número de traços, exemplos e mnemônico.

**Inglês**
- Frases com tradução, literal e nota.
- Vocabulário com significado, classe, transcrição (**IPA americano** no campo `transliteration`, decisão do Chat 3) e **nota de uso** (campo novo `note`: phrasal verbs, irregulares como *be – was/were – been*, falsos amigos).

**Espanhol**
- Frases com tradução, literal e nota.
- Vocabulário com significado, classe, transcrição (**IPA amplo da norma peninsular** no campo `transliteration`, com a tônica marcada) e nota de uso (falsos amigos, variantes da América, irregularidades).

**Opções**
- Cartão invertido (tradução → idioma).
- Diagramas de traços ligados ou desligados.

**Cópia individual**
- Cada cartão tem os botões **Frente** e **Verso**.
- Copiam em HTML + texto simples, para colar na tela "Adicionar" do Anki.

**Tutorial "Anki do zero"** (`/revisao/anki`)
1. **Baixar:** computador (grátis), AnkiDroid (grátis), AnkiMobile (pago) e conta AnkiWeb (grátis, para sincronizar).
2. **Tipo de nota com furigana:** só aparece em idioma com ruby e furigana nativo.
3. **Importar em menos de 2 minutos:** com uma reprodução da tela de importação mostrando o que conferir (tipo de nota, HTML ligado, notas existentes = Atualizar, mapeamento das colunas 3, 4 e 5).
4. **Rotina diária:**
   - novos cartões por dia = teto do pacote (`maxNewItemsPerDay`);
   - revisões = 10× esse valor;
   - FSRS com retenção de 90%;
   - revisar antes da lição e sincronizar.

## 9. Simulados Gerais (Fase 4)
- **Conteúdo:** schema `Exam` com `kind: "mock"`. Banco próprio (`exerciseIds`) por seção, sorteando `draw` questões equilibradas por habilidade (`assessment.skillMix`). Cada tentativa é diferente.
- **Leitura:** a múltipla escolha ganhou `passage` (texto-base: bilhete, aviso, e-mail).
- **Audição:** a escuta ganhou `question` (pergunta no idioma, como nas provas oficiais), com o áudio tocando no máximo 2 vezes.
- **JLPT N5 #1 (demo do Chat 1):**
  - seções 言語知識（文字・語彙・文法）・読解 (0–120, mínimo 38) e 聴解 (0–60, mínimo 19);
  - escala de 180 pontos, aprovação com 80;
  - 90 min;
  - banco de 30 questões, das quais 20 são sorteadas.
  - **Substituído no Chat 2** por dois Simulados em **tamanho oficial** (`exams/mock/jlpt-n5-1.json` e `jlpt-n5-2.json`, gerados por `tools/gen_simulado.py`; entradas do manifesto em `_producao/mock-entries-n5.json`). O demo do Chat 1 foi removido na integração (29/11).
    - Cada um é uma **prova fixa** na ordem oficial (seções sem `draw`, `shuffle: false`): 言語知識（文字・語彙） 21 questões/20 min (もんだい1–4: 7/5/6/3) · 言語知識（文法）・読解 22/40 min (もんだい1–6: 9/4/4/2/2/1) · 聴解 24/30 min (もんだい1–4: 7/6/5/6). Os dois juntos = banco de 2× a prova.
    - Pontuação oficial com `scoreGroups`: 文字・語彙 + 文法・読解 = 0–120 (mínimo 38), 聴解 0–60 (mínimo 19), aprovação 80/180.
    - Escuta com `maxPlays: 1`. 発話表現 e 即時応答 com as 3 alternativas faladas no áudio (respostas 1, 2, 3; prefixo `resp-`).
    - 28 figuras SVG (14 por Simulado; maior arquivo: 1,4 KB): alternativas em figura (compras, bolsas, relógios, pessoas), uma planta de quarto, um mapa de ruas e as 10 cenas do 発話表現.
- **CEFR A1 #1 (demo do Chat 1):**
  - seções Reading & Use of English (0–60, mínimo 24) e Listening (0–40, mínimo 16);
  - escala de 100 pontos, aprovação com 60;
  - 60 min;
  - banco de 26 questões, das quais 18 são sorteadas.
  - **Será substituído** pelos Simulados CEFR A1 #1 e #2 do Chat 3 (formato aprovado em `GRADE-A1.md`: 55 questões fixas, 35 + 25 min, mesma escala, `maxPlays: 2`, ~18 SVGs na escuta).
- **DELE A1 (espanhol, prontos em 04/12):** `dele-a1-1` e `dele-a1-2` (`exams/mock/`, gerados pelo `build.py`; entradas em `_producao/mock-entries-es.json`), provas de Leitura (45 min, 25 itens, tarefas 5/6/6/8) e Audição (25 min, 25 itens, tarefas 5/5/8/7) no formato do Modelo 0 v2020, prova fixa (`shuffle: false`, sem `draw`), cada uma de 0 a 25 com mínimo de 15, aprovação com 30/50, `maxPlays: 2`, sem `scoreGroups`. Relacionar (Leitura T2/T3) usa as letras A–I com os 9 textos no `passage`; a Audição T4 completa 7 frases com uma caixa de 8 opções. 26 SVGs por Simulado (3 na Leitura T1, 15 na Audição T1, 8 na Audição T2), desenhados por código, o maior com 1,6 KB. Não oficiais e sem vínculo com o Instituto Cervantes. Escrita e fala ficam no roteiro de autoavaliação do T10 (detalhes em `GRADE-ES-A1.md`).
- **A2 Key (inglês, Chat 3, produzidos em 08/12):** `a2-key-1` e `a2-key-2` (`exams/mock/`, entradas em `_producao/mock-exams-en-a2.json` do pacote A2). Reading (5 partes, 30 itens, 40 min, 0–60, mín. 24) e Listening (5 partes, 25 itens, 30 min, 0–40, mín. 16), aprovação **60/100**, prova fixa (`shuffle: false`, sem `draw`, sem `scoreGroups`), `maxPlays: 2`, 15 SVGs por prova só na Listening Parte 1. Writing e Speaking ficam fora da nota, num roteiro de autoavaliação no T11. Aviso obrigatório: "Simulado no formato do A2 Key (KET). Não oficial e sem vínculo com a Cambridge University Press & Assessment."
- **JLPT N4 e CEFR B1:** saem do manifesto até o arquivo existir (regra de 29/11: só se lista prova com arquivo).
- **Cronômetro oficial com pausa:** conta tempo usado, não horário de término.
  - Pausar congela o tempo e **oculta a questão**.
  - Com a aba em segundo plano o tempo continua (até ~1 min por tick).
  - Computador suspenso não consome a prova.
- **Pausa/retomada no IndexedDB:** tabela `examRuns` (v5).
  - Questões sorteadas, respostas e tempo usado são gravados a cada resposta, a cada 5 s e ao ocultar ou fechar a página.
  - Ao voltar: "Continuar de onde parei" ou "Descartar".
  - Sair pelo app pede confirmação e deixa a prova pausada.
- **Resultado:**
  - nota na escala oficial e aprovação, inclusive **reprovação por mínimo de seção**, com aviso explicando, como no exame real;
  - nota por seção e por habilidade;
  - **revisão comentada** de cada erro: texto-base, transcrição e tradução do áudio, resposta dada, resposta certa e explicação.
- Tentativas ficam no histórico com as notas por seção. A lista mostra a melhor nota e "Em andamento".

## 10. Teste de Proficiência (Fase 4)
Regras em `core/assessment/placement.ts`. Página `/proficiencia`.

- **Só recepção (Audição e Leitura):**
  - entram questões de escuta com alternativas e de múltipla escolha de leitura, vocabulário (termo → sentido), leitura de kanji e gramática;
  - ficam fora ditado, lacunas digitadas, ordenação e tradução inversa (produção).
- **Adaptativo por nível:**
  - um estágio por Série, com até 3 questões de **cada Tópico** publicado, alternando Audição e Leitura;
  - com 70% ou mais, sobe para a próxima Série que tenha conteúdo;
  - abaixo disso, para ali.
- **Por Tópico:** 60% ou mais conta como dominado. Isso localiza exatamente onde retomar.
- **Recomendação** (nunca apaga progresso):
  - **advance:** o aluno novo que já sabe algo marca Séries e Tópicos à frente como concluídos por nivelamento, depois de clicar em "Aplicar recomendação". A Série aparece como "Concluída pelo Teste de Proficiência" e a seguinte é liberada.
  - **review:** o aluno que voltou enferrujado recebe os Tópicos já concluídos em que foi mal como **revisão recomendada**:
    - card no Início, com link para refazer o Desafio;
    - **entram na frente da fila do Cronograma**;
    - saem da lista quando o Desafio é refeito com aprovação.
  - **keep:** está no ponto certo.
- **Onde aparece:**
  - card no Início para aluno novo (sem lições concluídas) ou quando o aluno fica **14 dias ou mais sem estudar**;
  - card no Perfil, com o último resultado;
  - atalho na aba Simulados.
- **Dados:**
  - tentativa `kind: "placement"` com estágios, recomendação e `applied`;
  - o progresso em andamento também fica em `examRuns`, para retomar.

## 11. Regra de carga cognitiva (oficial do projeto)
- **Limite de itens novos por lição**, configurado por pacote em `manifest.pedagogy`:

  | Pacote | Vocábulos | Caracteres (kana/kanji) | Pontos de gramática | Itens novos por dia |
  | --- | --- | --- | --- | --- |
  | Japonês | 12 | 10 (para kanji, prefira 5–6) | 3 | 20 |
  | Inglês | 12 | — | 3 | 20 |
  | Espanhol | 12 | — | 3 | 20 |

- **Validador:** `pnpm content:validate` (e o build) **avisa** quando uma lição passa de um limite, sugerindo em quantas lições dividir. Também avisa quando uma única lição passa do teto diário. É aviso, não erro: não reprova o build.
- **Na produção (Chat 2):** cada lição fica com **no máximo 20 itens novos** (vocabulário + caracteres), para não gerar o aviso de teto diário. Na prática: 10 kana → até 10 vocábulos; até 6 kanji → até 12 vocábulos.
- **Na produção (Chat 3, inglês, e espanhol):** palavras gramaticais (pronomes, artigos, possessivos, demonstrativos, preposições, palavras de pergunta, conjunções e formas verbais) são ensinadas na Gramática e não contam como vocábulo; números contam. No espanhol, essas formas são declaradas no léxico da lição e o validador só aceita, nas frases, palavras já ensinadas. No **inglês A2**, vale o mesmo controle do espanhol: o validador só aceita, em frases, falas, textos e alternativas, palavras do A1, nomes próprios, vocábulos do A2 já ensinados e formas declaradas no léxico da lição (que precisam aparecer na Gramática dela). Derivações (*-ed*, *-er*, *-est*, *-ly*, *'ve*, *'ll*) só valem a partir da lição que as ensina, e as estruturas do A2 têm lição de entrada (past continuous T2-l5, *going to* T3-l1, present perfect T6, *have to* T7-l1…).
- **Cronograma:** o build calcula `newItems` (vocabulário + caracteres) de cada lição e publica no manifesto. O plano semanal **não agenda num mesmo dia lições que somem mais itens novos que `maxNewItemsPerDay`**. Uma lição sozinha sempre cabe; o resto vai para os dias seguintes.
- **Anki:** o tutorial recomenda o mesmo teto em "Novos cartões/dia".
- **Consequência curricular, explícita: Séries avançadas têm MUITO mais Tópicos e lições.** Respeitando ~12 itens novos por lição, a conta fica assim (estimativas usuais de vocabulário acumulado; a Japan Foundation não publica lista oficial desde 2010, e o CEFR não fixa vocabulário):

  | Japonês | Kanji (acum.) | Vocábulos (acum.) | Lições novas (≈ vocábulos ÷ 12) |
  | --- | --- | --- | --- |
  | N5 | ~100 | ~800 | ~70 (grade aprovada: 72) |
  | N4 | ~300 | ~1.500 | ~60 |
  | N3 | ~650 | ~3.750 | ~190 |
  | N2 | ~1.000 | ~6.000 | ~190 |
  | N1 | ~2.000 | ~10.000 | ~330 |

  | Inglês | Vocábulos (acum.) | Lições novas |
  | --- | --- | --- |
  | A1 | ~500 | ~40 (grade aprovada: 47, por causa das lições de integração) |
  | A2 | ~1.000 | ~40 |
  | B1 | ~2.000 | ~85 |
  | B2 | ~4.000 | ~165 |
  | C1 | ~6.000 | ~165 |
  | C2 | ~8.000+ | ~165+ |

  O espanhol segue a mesma conta do inglês (A1 ≈ 520 vocábulos; grade aprovada: 49 lições, por causa das lições de integração e do Tópico de verbos irregulares).

  O N2 exige muito mais lições que o N3, e o N1 mais que todo o resto. É o ritmo humano, não um defeito da trilha. O Cronograma e a previsão de término já consideram isso. No inglês e no espanhol, C1 e C2 são Níveis independentes (regra global 3).

## 12. Diretriz de mídia: texto e áudio; SVG leve só nos Simulados (oficial do projeto, revisada no Chat 2)
Para o app continuar **100% offline, leve e com custo R$ 0**:
- **Vídeo: nunca.** Pesa demais e quebra a proposta leve e offline.
- **Lições, Desafios, Exames de Progressão e Teste de Proficiência:** só **texto + áudio** (e os diagramas de traços do KanjiVG).
- **Simulados (exceção):** nas questões que **no exame oficial realmente dependem de apoio visual**, usamos **ilustração leve em SVG**, no lugar de reescrever tudo em texto. Exemplos: mapa simples, relógio/horário, gráfico, posição de objetos, cena simples na escuta (課題理解/ポイント理解 do JLPT, Listening Part 1 do Cambridge, Tarefas 1 e 2 da Audição do DELE A1).

**Padrão dos SVGs dos Simulados**
- Poucos KB cada (meta ≤ 5 KB; sem bitmap embutido, sem fontes embutidas).
- Estilo minimalista: traço simples, poucas cores, legível no **Dark Mode** (cores via `currentColor`/variáveis do tema, sem fundo branco fixo).
- Texto dentro do SVG só quando faz parte da questão (ex.: números de um relógio, nomes num mapa), no idioma da prova.
- Ficam no pacote (ex.: `exams/mock/figures/*.svg`) e entram no cache offline.
- Cada figura tem **descrição textual** (`alt`) para acessibilidade e para a revisão comentada.

**Quando NÃO usar figura, mesmo no Simulado:** quando a habilidade cobrada é o texto ou o áudio e a figura seria só decoração. Nesses casos vale a adaptação textual:

| Na prova oficial | Como adaptar sem figura |
| --- | --- |
| Ilustração de contexto em diálogos | Contexto em 1 frase no `prompt` (no idioma de instrução) |
| Cartaz, aviso, cardápio, quadro de horários | **Texto estruturado** no `passage` |
| Tabela simples | **Tabela em texto** (bloco `passage` com linhas "item: valor") |

Regras:
- Use os campos que já existem: `passage` (texto-base), `question` (pergunta no idioma), `prompt` (instrução) e `sentenceId` com áudio (voz sintética hoje; `.mp3` leve no futuro, via `audio.src`).
- A adaptação precisa cobrar **a mesma habilidade** da questão original, sem facilitar: as alternativas (em texto ou figura) devem ser plausíveis entre si.
- **Campo de figura (patch do motor do Chat 2, aplicado no repositório em 29/11):**
  - Schema: `Figure = { src: AssetPath terminado em .svg, alt: string }`; `figure?` e `optionFigures?` (uma por alternativa; as alternativas de texto viram os rótulos 1–4) em `multiple_choice` e `listening`; `exerciseHasFigure()`. `Lesson` recusa figura; `Exam` só aceita figura com `kind: "mock"`.
  - content:validate: `checkSvgFigure` (erro acima de 8 KB, aviso acima de 5 KB; recusa bitmap, fonte embutida, script, recurso externo, `foreignObject`, fundo branco fixo e SVG sem `viewBox`; avisa cor fixa); `forbiddenMediaFiles` recusa `.png`/`.jpg`/`.gif`/`.webp`/`.mp4`… em todo o pacote.
  - App: `QuestionFigure` e `OptionFigureGrid` embutem o SVG **inline e sanitizado** (`sanitizeSvg`), para herdar `currentColor`, `--fig-accent` e `--fig-muted` do tema (um `<img>` não herda); se o arquivo falhar, mostram a descrição em texto; `prefetchFigures` baixa as figuras ao iniciar ou retomar o Simulado (offline); na revisão, a figura vem com a descrição.
  - Convenção de cor nos SVGs: traço e texto em `currentColor`; destaque em `style="fill: var(--fig-accent)"`/`stroke: var(--fig-accent)`; secundário em `var(--fig-muted)`.

---

## Rigor curricular do conteúdo

**Japonês (JLPT)**

| Série | Nível | Tópicos |
| --- | --- | --- |
| Básico | N5 | **9 Tópicos / 72 lições + 2 guias de orientação (T00 Comece por Aqui, T10 Reta Final N5)** (grade completa em `GRADE-N5.md`): 1. Hiragana · 2. Katakana · 3. Apresentações e Primeiros Contatos (です, は/も/の, こそあど, família) · 4. Números, Horas e Compras (números, preços, horas, datas, contadores) · 5. Rotina: Verbos em -ます (を, へ/に/で, passado, ませんか/ましょう, に行く) · 6. Descrevendo o Mundo (adjetivos い/な, gostos, あります/います, posição) · 7. Forma て e Pedidos (てください, ています, てもいい/てはいけない, てから, くなる) · 8. Forma ない, forma た e Desejos (ないでください, たい/ほしい, より/いちばん, たり, 前に/後で/とき) · 9. Razões, Opiniões e Conversa Casual (から/が, forma comum, もう/まだ, でしょう, ほうがいい, だけ/しか) |
| Pré-Intermediário | N4 | 1. Habilidade e possibilidade (forma potencial, ことができる, 見える/聞こえる) · 2. Condições e hipóteses (たら, ば, と, なら) · 3. Dar e receber (あげる/くれる/もらう, てあげる…) · 4. Passiva e causativa (られる, させる, させられる) · 5. Obrigação, decisão e expectativa (なければならない, なくてもいい, ことにする/なる, はず) · 6. Keigo básico (お〜になる, お〜する, verbos especiais) |
| Intermediário | N3 | ようになる/ようにする, はず/わけ/らしい, conectivos, notícias simples |
| Avançado | N2 | 〜に関して, 〜にもかかわらず, 〜に伴って, textos argumentativos |
| Domínio | N1 | 〜をもって, 〜ならでは, 〜といえども, keigo completo |

A forma て (てください, ています) fica no N5, como na grade oficial. Ela saiu do N4.

**Inglês (CEFR) — 6 Níveis independentes**

| Série | Nível | Tópicos |
| --- | --- | --- |
| Básico | A1 | **Grade aprovada em 29/11 (`GRADE-A1.md`): 9 Tópicos / 47 lições + 2 guias** — 1. Primeiros Contatos · 2. Pessoas e Objetos · 3. Casa e Cidade · 4. Tempo e Rotina · 5. Outras Pessoas · 6. Comida e Compras · 7. Tempo Livre e Gostos · 8. Habilidades e Pedidos · 9. Agora Mesmo. Só presente: to be, present simple, there is/are, can, present continuous |
| Pré-Intermediário | A2 | **Grade aprovada em 07/12 (`GRADE-EN-A2.md`): 10 Tópicos / 53 lições + 2 guias** — 1. Como Foram as Férias? (was/were, there was/were, past simple regular, did/didn't) · 2. Histórias do Passado (irregulares, past continuous, when/while) · 3. Planos e Previsões (going to, will, present continuous para compromissos, might/may) · 4. Comparando Opções (comparativos, superlativos, as…as, too/enough) · 5. Quantidades, Lugares e a Mudança (a lot of, a few/a little, too much/many, some-/any-/no-/every-, preposições de movimento) · 6. Experiências (present perfect com ever/never, just/already/yet, for/since) · 7. Regras, Saúde e Conselhos (have to, must/mustn't, should, could) · 8. Pessoas e Sentimentos (-ed × -ing, advérbios, possessivos, verbo + to/-ing, too/either) · 9. Convites, Viagens e Comunicação (Why don't we…?, so × because, viagem e telefone) · 10. Um Ano em Chicago (narrativa, **zero e 1º condicional**, revisão) |
| Intermediário | B1 | Present perfect continuous, used to, **2º condicional**, passiva, orações relativas, discurso indireto, past perfect |
| Pós-Intermediário | B2 | 3º condicional e mistas, discurso indireto, modais de dedução no passado, wish/if only |
| Avançado | C1 | Inversão, cleft sentences, nominalização, hedging acadêmico |
| Domínio | C2 | Nuances idiomáticas, registro e modalidade sutil |

No inglês, o **zero e o 1º condicional** (*If it snows, we'll…*) e o **for/since com present perfect** ficam no A2 (decisão de 07/12), como no A2 Key. O 2º condicional e as orações relativas ficam no B1.

**Espanhol (CEFR, pelo PCIC e DELE) — 6 Níveis independentes**

| Série | Nível | Tópicos |
| --- | --- | --- |
| Básico | A1 | **Grade aprovada em 03/12 (`GRADE-ES-A1.md`): 9 Tópicos / 49 lições + 2 guias** — 1. Primeros Contactos · 2. Personas y Objetos · 3. La Casa y la Ciudad · 4. Rutina y Tiempo · 5. Verbos Irregulares en Acción · 6. Comida y Compras · 7. Gustos y Tiempo Libre · 8. Describir y Sentir · 9. Planes y Proyectos. Só presente do indicativo (regular, irregular e reflexivos), ser/estar/hay, gustar, pronomes átonos e as perífrases como fórmulas (tener que, ir a + infinitivo) |
| Pré-Intermediário | A2 | Pretérito perfecto, indefinido e imperfecto · estar + gerundio · imperativo · comparativos · possessivos tônicos e dois pronomes (se lo) |
| Intermediário | B1 | Presente do subjuntivo (desejos, conselhos, finalidade) · futuro e condicional · contraste dos passados · orações relativas |
| Pós-Intermediário | B2 | Subjuntivo nos passados · condicionais irreais · discurso indireto · passiva e impessoais |
| Avançado | C1 | Matizes do subjuntivo · marcadores do discurso · registro formal e acadêmico |
| Domínio | C2 | Nuances idiomáticas, variação geográfica e registro sutil |

**Conteúdo escrito:**
- Japonês: **Série Básico (N5) completa — T1 a T9, 72 lições, validadas no Chat 2**. A lição demo "Verbos -ます + を" foi reescrita como `basico-t5-l1`.
- Inglês: **Nível Básico (A1) completo em 02/12 (Chat 3)**, ainda fora do monorepo (números e entrega final: ver `GRADE-A1.md`). As 2 lições demo (to be; perguntas + possessivos) saem do manifesto na integração.
- Espanhol: **Nível Básico (A1) completo em 04/12**, ainda fora do monorepo (números e entrega final: ver `GRADE-ES-A1.md`).
- As demais Séries aparecem como "Em breve" (Tópicos com título e resumo, sem lições). `pnpm content:validate --strict` passa sem erros.

---

## Plano de fases

| Fase | Escopo | Status |
| --- | --- | --- |
| 1 | Shell PWA, dark mode, navegação, gamificação base | ✅ |
| 2A | Player de conteúdo (caracteres + traços, vocabulário, gramática, situações), furigana progressivo, áudio, backup | ✅ |
| 2B | Série → Tópico → Lição; motor de exercícios (múltipla escolha, lacunas digitadas/banco, ordenação, escuta/ditado); prática inline e Prática da lição; **Desafio do Tópico** aleatório e adaptativo; **Exame de Progressão** cronometrado com nivelamento; desbloqueio real | ✅ |
| 3 | **Cronograma semanal adaptativo** (disponibilidade por dia, fator de ritmo, replanejamento automático, previsão, Planejado × Realizado) + **Pomodoro** preciso em segundo plano + medição do tempo ativo por lição | ✅ |
| 4 | **Exportador Anki** (lição, Tópico, Série ou tudo; 2 subbaralhos no japonês; furigana nativo; traços no cartão; tags; GUID) + **tutorial** + **Simulados Gerais** (formato e escala oficiais, pausa salva) + **Teste de Proficiência** adaptativo + **regra de carga cognitiva** | ✅ |
| Chat 2 | Conteúdo japonês N5 + N4 (+ campo de figura SVG nos Simulados) | **N5 completo e integrado (29/11):** T1–T9 ✅ + guias T00/T10 ✅ + Exame de Progressão ✅ + 2 Simulados JLPT N5 ✅ + patch do motor aplicado ✅; próximo: N4 |
| Chat 3 | Conteúdo inglês A1 + A2 (+ ajustes da lista de integração do A1: "Série" → "Nível", "curso" → "método", título da T6-l7 do N5) | **A1 completo (02/12)** ✅, aguardando a integração; **A2 completo (08/12)** ✅ (55 lições, Exame e 2 Simulados A2 Key), aguardando a integração; status em `GRADE-A1.md` e `GRADE-EN-A2.md` |
| Espanhol | Conteúdo espanhol A1 (PCIC + Simulados no formato do DELE) e, depois, A2 | **A1 completo (04/12)** ✅: T00 a T10, Exame de Progressão e 2 Simulados no formato do DELE A1, aguardando a integração; status em `GRADE-ES-A1.md` |
| Próxima | Landing estática + checkout Hotmart | — |

## Qualidade (fim do Chat 1)
- **Testes unitários (108):**
  - schema: 23 — inclui a regra de carga cognitiva e a regra dos 2 subbaralhos;
  - core: 66 — inclui "traços só no Vocabulário, nunca em Frases" e, além das fases anteriores:
    - Anki: furigana nativo, `<ruby>` e escape; tags; aspas e separador; SVG do KanjiVG embutível; cartões do japonês (Frases e Kanji_e_Kana com leitura e traços) e do inglês (nota de irregular, invertido); cabeçalhos; GUIDs estáveis;
    - Teste de Proficiência: só recepção, até 3 por Tópico, avançar, retomar no Tópico certo, revisão para quem voltou enferrujado;
    - teto diário no plano;
  - dados: 19 — prova em andamento (salvar, retomar, apagar), "Resetar tudo" e migração v1→v5.
- **Ponta a ponta dos ajustes finais:**
  - **Trilha:** 5 cards (japonês) e 6 (inglês), sem Tópicos na página.
  - **`/trilha/basico`:** Tópicos e Exame no fim; o caminho da lição volta para a Série; Série bloqueada abre com aviso; Série inexistente mostra "não encontrada".
  - **Resetar tudo:** a confirmação dupla bloqueia a palavra errada; o banco e as preferências são apagados; o app recomeça do zero; cancelar mantém tudo.
- **Ponta a ponta da Fase 4** (no navegador real):
  - **Anki:**
    - arquivo da lição e de "tudo o que já concluí" com os cabeçalhos, 5 colunas em todas as linhas, subbaralhos certos e tags;
    - traços embutidos nas palavras e nos caracteres;
    - `.csv` com cartões invertidos no inglês;
    - cópia individual chegando à área de transferência;
    - tutorial com 4 partes no japonês e sem a etapa de furigana no inglês.
  - **Simulado JLPT N5:**
    - 5 respostas, pausa (questão oculta e cronômetro congelado), **aba fechada**, reaberto: "5 de 20 respondidas", retomado na questão 6;
    - resultado 154/180 com nota por seção e explicações nos erros;
    - melhor nota na lista.
  - **Simulado CEFR A1:** 18 questões, 100/100.
  - **Teste de Proficiência:**
    - aluno novo acerta tudo, é posicionado em N5 e aplica: Básico "Concluída pelo Teste de Proficiência" e Pré-Intermediário liberado;
    - aluno de inglês enferrujado recebe a revisão recomendada no Início e como 1º item do Cronograma.
- Os testes das Fases 2B e 3 continuam passando. Sem erros no console.
- As respostas certas só são marcadas no HTML no modo de teste (`?dev`). O app normal não as expõe.
