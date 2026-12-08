# Arquitetura ENEM — Método Alpha (10 Matérias Clássicas + Gancho `especiais/`)

> **Status:** **v1.0 Aprovada (07/12/2026)** — Arquitetura oficial fechada com os 6 Pontos de Decisão homologados (Fase 0: `docs/schemas/enem-pack.ts` + `tools/validate-enem.ts --strict`; Matéria-Piloto aprovada: **Matemática**).
> **Escopo e Isolamento:** Arquitetura própria em `content/enem/<materia>/`, `docs/schemas/enem-pack.ts`, `docs/grades/enem/` e `tools/validate-enem.ts`, **100% independente** da frente de idiomas (`content/idiomas/`), com gancho nativo para futura expansão de **ITA/IME e Olimpíadas** em `content/especiais/` e herdando integralmente o DNA do **Método Alpha** (`docs/ARQUITETURA-CORE.md`).

---

## 0. DNA Herdado do Método Alpha (Princípios Inegociáveis)

1. **100% Autodidata, 100% Texto Estruturado (Zero Vídeo):**
   - Não há vídeos, áudios gravados, tutores humanos nem promessa de tira-dúvidas. O aluno avança de forma autônoma, do nivelamento ao alto rendimento, guiado pela trilha, pelos exemplos dissecados, pelo mapa de armadilhas, pelo Pomodoro, pelo Anki e pelas provas.
   - Aplicação 100% PWA estática, offline-first, custo fixo de servidor R\$ 0, progresso local em IndexedDB (Dexie) + exportação/importação de backup `.json` e opção "Resetar tudo" com confirmação dupla (`APAGAR`).
2. **Terminologia Canônica e Palavras Proibidas:**
   - Hierarquia oficial visível ao aluno e nativa no código desta vertical:
     **Método → Área → Matéria → Nível → Tópico → Lição**.
   - **Proibição absoluta** em qualquer string visível ao aluno (títulos, teoria, exemplos, enunciados, resoluções, cartões do Anki, instruções de prova e interface):
     - Nunca usar **"curso"** / **"cursos"** → usar sempre **Método** (ou *guia autodidata*).
     - Nunca usar **"aula"** / **"aulas"** / **"videoaula"** / **"videoaulas"** → usar sempre **Lição** (ou *estudo*).
     - Nunca usar **"série"** / **"séries"** → usar sempre **Nível**.
     - **Allowlist científica fechada para `"série"` (Decisão 1 homologada):** o validador bloqueia fatalmente qualquer ocorrência de `série`/`séries`, **exceto** nas expressões científicas consagradas da allowlist fechada de `trackKind: "enem"`: `em série`, `série homóloga` (e plural `séries homólogas`), `série triboelétrica` e `série radioativa` (e plural `séries radioativas`), mantendo estrutura extensível por `trackKind` para adicionar `série geométrica` e `série numérica` quando `content/especiais/` for ativado.
     - **Zero linguagem escolar:** proibido usar `"Ensino Fundamental"`, `"Ensino Médio"`, `"1º/2º/3º ano"`, `"escola"` / `"escolar"` ou `"colégio"` nos textos voltados ao aluno.
3. **Ritmo Pomodoro 25/5 + Cronograma Adaptativo:**
   - Máquina de estados do Pomodoro baseada em timestamps absolutos (`endsAt`), padrão **25 min de foco / 5 min de pausa** (pausa longa de 15 min a cada 4 focos).
   - Cada **Lição** é dimensionada para **1 a 2 Pomodoros** (25 min em Linguagens/Humanas; 30–45 min em Exatas/Natureza, incluindo papel e caneta nos exercícios).
   - Fator de ritmo individual (`pace`: média geométrica real ÷ estimado com meia-vida de 8 lições) e redistribuição automática de déficit semanal limitada a +25%/dia.
4. **Revisão Espaçada no Anki (FSRS) + Teto de Carga Cognitiva:**
   - Exportação `.txt` (TSV com cabeçalhos nativos Anki 2.1.54+) e `.csv` (iOS), com GUID determinístico para atualização sem duplicatas.
   - Limite de conceitos/cartões novos por lição e teto diário no Cronograma (`maxNewCardsPerDay = 20` por frente ativa de estudo).
5. **Validação Estrita por Script (`tools/validate-enem.ts --strict`):**
   - Nenhuma lição ou prova entra no manifesto sem arquivo físico correspondente e sem passar com **0 erros e 0 avisos** pelo validador automatizado (schema Zod, sintaxe KaTeX, 5 alternativas A–E, gabarito único, resoluções completas, antídoto contra cartões longos e varredura lexical de termos proibidos).

---

## 1. Escopo Inicial: As 10 Matérias Clássicas e as 4 Áreas do ENEM

As 10 matérias agrupam-se nas **4 Áreas do Conhecimento da Matriz de Referência do ENEM** e dividem-se em **2 perfis pedagógicos de lição** (`lessonProfile`):

| Área Oficial do ENEM | ID (`subjectId`) | Matéria | Escopo Nuclear no ENEM | Perfil de Lição | Baralho Anki |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Matemática e suas Tecnologias** | `matematica` | Matemática | Aritmética, Razão/Proporção, Álgebra, Funções, Geometria Plana/Espacial/Analítica, Trigonometria, Contagem, Probabilidade e Estatística | `exatas_natureza` | `ENEM::Matematica` |
| **Ciências da Natureza** | `fisica` | Física | Mecânica, Termologia, Óptica, Ondulatória, Eletrodinâmica, Eletromagnetismo e Física Moderna | `exatas_natureza` | `ENEM::Fisica` |
| **Ciências da Natureza** | `quimica` | Química | Atomística, Tabela/Ligações, Inorgânica, Estequiometria, Soluções, Termoquímica, Cinética, Equilíbrio, Eletroquímica, Orgânica e Ambiental | `exatas_natureza` | `ENEM::Quimica` |
| **Ciências da Natureza** | `biologia` | Biologia | Ecologia, Citologia, Bioenergética, Genética, Biotecnologia, Evolução, Fisiologia Humana, Zoologia/Botânica Comparada e Saúde Pública | `exatas_natureza` | `ENEM::Biologia` |
| **Linguagens e Códigos** | `portugues` | Português | Gêneros Textuais, Estratégias Interpretativas, Funções da Linguagem, Variação Linguística, Gramática Aplicada ao Sentido e Literatura Brasileira | `linguagens_humanas` | `ENEM::Portugues` |
| **Linguagens e Códigos** | `artes` | Artes | História da Arte, Arte Moderna/Contemporânea, Artes Visuais, Música, Teatro, Dança, Cultura Popular e Patrimônio Cultural | `linguagens_humanas` | `ENEM::Artes` |
| **Ciências Humanas** | `historia` | História | História Antiga, Medieval, Moderna e Contemporânea; Brasil Colônia, Império e República; Patrimônio, Memória e Cidadania | `linguagens_humanas` | `ENEM::Historia` |
| **Ciências Humanas** | `geografia` | Geografia | Cartografia, Geologia/Relevo, Clima/Domínios Morfoclimáticos, Hidrografia, Demografia, Urbanização, Agropecuária, Indústria/Energia e Geopolítica | `linguagens_humanas` | `ENEM::Geografia` |
| **Ciências Humanas** | `filosofia` | Filosofia | Filosofia Antiga, Patrística/Escolástica, Moderna (Racionalismo, Empirismo, Contratualismo, Kant), Contemporânea, Ética, Política e Epistemologia | `linguagens_humanas` | `ENEM::Filosofia` |
| **Ciências Humanas** | `sociologia` | Sociologia | Clássicos (Durkheim, Weber, Marx), Cultura e Indústria Cultural, Trabalho, Estado/Democracia, Movimentos Sociais, Desigualdades e Cidadania | `linguagens_humanas` | `ENEM::Sociologia` |

---

## 2. Estrutura Pedagógica das Lições (100% Texto, Autodidata)

Toda lição de estudo abre com um cabeçalho padronizado (`estimatedMinutes`, `pomodoros`, `learningGoals[]` com 2 a 4 metas verificáveis, e `prerequisites[]`) e segue o contrato estrito do seu perfil.

### 2.1. Perfil `exatas_natureza` (Matemática, Física, Química e Biologia)

Projetado para substituir completamente a lousa: o texto não apresenta apenas "fórmulas prontas", mas **externaliza o pensamento** de resolução.

1. **Teoria Enxuta (`theory`):**
   - **Gancho de Realidade (`hook`):** 2–3 frases mostrando que tipo de problema concreto este conceito resolve na prova e no mundo real.
   - **Blocos Conceituais (`blocks[]`):** até **3 a 4 conceitos/equações nucleares** por lição (regra de carga cognitiva). Cada bloco pode ser:
     - `concept`: definição rigorosa precedida pela intuição física/química/biológica/matemática;
     - `equation`: equação em **LaTeX** (`$$...$$`), acompanhada obrigatoriamente de:
       - `variables[]`: símbolo, nome da grandeza e **unidade no SI** (e unidades usuais do ENEM);
       - `proportionality`: leitura qualitativa da equação (ex.: *"Para potência constante, dobrar a tensão reduz a corrente pela metade"* — habilidade central do ENEM);
       - `conditions`: quando a fórmula **vale** e quando **não vale** (ex.: resistor ôhmico vs. não ôhmico; gás ideal; solução diluída);
     - `mechanism` *(muito usado em Biologia e Química Orgânica/Ambiental)*: cadeia sequencial numerada de etapas de um processo (ex.: etapas da fotossíntese, ciclo do nitrogênio, eutrofização);
     - `decisionRule`: critério direto de escolha de ferramenta (*"Se o enunciado relaciona velocidade e distância sem citar o tempo → Torricelli ou Conservação de Energia"*).
   - **Padrão LaTeX Unificado:** equações matemáticas, físicas e químicas usam exclusivamente **KaTeX padrão** (`$...$` inline e `$$...$$` em bloco; em Química, `$\text{N}_2\text{(g)} + 3\,\text{H}_2\text{(g)} \rightleftharpoons 2\,\text{NH}_3\text{(g)}$`), garantindo renderização idêntica na PWA e no MathJax nativo do Anki sem plugins externos. Cifrão monetário no texto deve sempre ser escapado (`R\$ 150,00`).
2. **Exemplos Resolvidos Passo a Passo (`workedExamples[]` — mínimo de 2 por lição):**
   - Exemplo 1: aplicação estruturante direta · Exemplo 2: situação-problema contextualizada padrão ENEM.
   - Campos obrigatórios de cada exemplo:
     - `statement`: enunciado do problema (com `figure` SVG opcional quando geométrico/gráfico);
     - `extractedData`: tradução do texto em dados matemáticos/conceituais e conversões de unidade feitas **antes** das contas;
     - `strategy`: escolha fundamentada do caminho de resolução (1–3 frases);
     - `steps[]`: lista ordenada onde cada passo exige **`reasoning`** (*por que* fazer este passo) + **`expression`** (*a passagem algébrica em LaTeX ou inferência lógica*);
     - `sanityCheck`: conferência rápida de unidade, sinal ou ordem de grandeza do resultado;
     - `conclusion`: resposta final explícita.
3. **Pegadinhas Clássicas do ENEM (`enemTraps[]` — mínimo de 2 por lição):**
   - Antecipa os erros que fabricam os distratores oficiais do INEP:
     - `title`: nome curto da armadilha (ex.: *"Confundir diâmetro com raio no cálculo de área/volume"*);
     - `mistake`: o raciocínio equivocado comum;
     - `fix`: como detectar e corrigir em 10 segundos durante a prova.
4. **Exercícios de Fixação (`fixationExercises[]` — 3 a 5 questões, `stage: "fixation"`):**
   - Enunciados curtos e diretos (sem texto-base longo), focados em destravar a mecânica algébrica, leitura de gráfico, conversão de unidades ou aplicação imediata do mecanismo antes da questão contextualizada.
   - Mantêm o formato de **5 alternativas (`A`–`E`)** com resolução passo a passo (`resolution`), preparando o aluno sem sobrecarga textual prematura.
5. **Questões Contextualizadas no Formato ENEM (`enemQuestions[]` — 4 a 6 questões, `stage: "enem"`):**
   - Estrutura fiel ao INEP:
     - `context`: texto-base motivador (experimento, situação cotidiana, gráfico/esquema SVG leve, texto de divulgação científica com fonte);
     - `command`: comando preciso articulando o texto-base ao problema;
     - `options`: exatamente **5 alternativas (`A` a `E`)**, mutuamente exclusivas, onde os 4 distratores refletem erros reais de modelagem/conta (e não números aleatórios);
     - `answer`: `A | B | C | D | E`;
     - `difficulty`: `"facil" | "medio" | "dificil"` (calibração TRI);
     - `matrixRef`: referência opcional à Matriz do ENEM (ex.: `"MAT-C5-H21"`, `"CNT-C2-H6"`);
     - `resolution`: resolução comentada completa passo a passo (raciocínio + LaTeX + apontamento dos distratores mais tentadores).

---

### 2.2. Perfil `linguagens_humanas` (Português, Artes, História, Geografia, Filosofia e Sociologia)

Projetado para desenvolver **leitura analítica, repertório conceitual sólido e imunidade a distratores interpretativos**, sem textos prolixos.

1. **Conceito-Chave e Contexto Direto ao Ponto (`coreConcepts`):**
   - `contextFrame`: recorte histórico, geográfico, estético ou linguístico claro (onde, quando, em resposta a qual problema surgiu);
   - `concepts[]` (até **3 a 4 eixos/conceitos nucleares** por lição): tese central direta ao ponto + `keyTerms[]` (vocabulário técnico definido com precisão: ex.: *mais-valia*, *anomia*, *biopoder*, *discurso indireto livre*, *cinturão agrícola*, *maneirismo*);
   - `enemAngle`: 2–3 frases cravando **como a banca do ENEM aborda este tema** (ex.: foco em impactos socioambientais, voz dos grupos subalternizados, função social da arte, variação linguística sem preconceito normativo).
2. **Mapa de Relações (`relationMap`):**
   - Representação estruturada em JSON (nunca tabela Markdown frágil), renderizada como componente visual limpo na UI, em um de dois formatos:
     - **`cause_consequence`** *(típico de História e Geografia)*: `antecedents[]` → `centralProcess` → `consequences[]` → `continuitiesToday` (permanências e tensões contemporâneas);
     - **`comparison`** *(típico de Filosofia, Sociologia, Literatura, Gramática e Artes)*: matriz comparando 2 a 4 correntes/vertentes/conceitos sob critérios explícitos (`criteria[]`, ex.: *Concepção de Estado*, *Fundamento da Moral*, *Projeto Estético*, *Efeito de Sentido*).
3. **Análise de Texto / Fonte (`sourceAnalyses[]` — 1 a 2 por lição):**
   - Treinamento explícito de leitura de fonte primária, fragmento literário, documento histórico, letra de canção, descrição de obra artística ou indicador geográfico:
     - `sourceText` + `citation` (autor, obra, data — respeitando domínio público ou direito de citação didática curta);
     - `contextClues[]`: destaque dos operadores argumentativos, escolhas lexicais, ironias ou marcas de época presentes no texto;
     - `guidedReading`: síntese em 3 passos (**1. Quem fala e de onde fala → 2. Qual é a tese/tensão central do excerto → 3. Conexão exata com o conceito da lição, sem extrapolar**).
4. **Exercícios no Formato ENEM (`enemQuestions[]` — 6 a 8 questões `A`–`E`, mesclando consolidação conceitual e interpretação densa):**
   - Mesmos metadados estruturais (`context`, `command`, `options` A–E, `answer`, `difficulty` TRI, `matrixRef`);
   - **`resolutionSummary`:** síntese objetiva da linha mestra que resolve a questão;
   - **`distractorAnalysis` (Obrigatório nas 5 letras `A`–`E` em Linguagens/Humanas):**
     - Na alternativa correta (`isCorrect: true`): justificativa ancorada no texto-base e no conceito;
     - Em **cada um dos 4 distratores** (`isCorrect: false`): classificação obrigatória do tipo de armadilha (`"extrapolacao"` | `"reducionismo"` | `"contradicao"` | `"anacronismo"` | `"senso_comum"` | `"fuga_ao_comando"` | `"erro_conceitual"`) + explicação enxuta (1–2 frases) de **por que a alternativa é falsa ou inadequada**.

---

### 2.3. Tópicos de Orientação (`kind: "orientation"`) e Diretriz de Figuras SVG

- **Guias de Orientação (herdados do Core):**
  - Cada Nível abre com `t00` (*Comece por Aqui*: como estudar aquela matéria no papel + tela, pesos na TRI e armadilhas gerais) e fecha com `tfim` (*Reta Final do Nível*: checklist antes do Exame de Progressão).
  - Limites estritos: até 10 min (`pomodoros: 1`), **2 a 4 questões** apenas de `use: ["practice"]` (fora do banco de Desafios/Exames), **0 cartões no Anki** (`ankiCards: []`), e nos Tópicos de orientação não há Desafio do Tópico (`challenge` ausente no `subject.json`). Em `LessonExatasNatureza` com `kind: "orientation"`, `workedExamples` e `enemQuestions` podem ficar vazios (`[]`) enquanto o guia usa `theory.blocks`, `enemTraps` (opcional) e `fixationExercises` (2 a 4 itens `practice`).
- **Diretriz de Mídia (Zero Vídeo / Zero Imagem Raster / SVG Vetorial Leve em Lições e Provas — Decisão 5 homologada):**
  - Proibidos em todo o repositório `content/enem/`: `.mp4`, `.webm`, `.mp3`, `.wav`, `.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`, `.bmp`.
  - Diferentemente da vertical de idiomas (onde SVGs restringem-se aos Simulados), no ENEM o uso de **SVG vetorial leve** está homologado **nas Lições (Teoria, Exemplos Resolvidos e Questões), nos Exames de Progressão e nos Simulados** sempre que a visualização espacial/gráfica for indispensável à competência cobrada (geometria, gráficos de funções, diagramas de forças/circuitos/óptica, cadeias carbônicas/diagramas de fases, esquemas biológicos, climogramas/pirâmides etárias).
  - Regras técnicas de todo SVG: tamanho **`≤ 5 KB`** no modo estrito (aviso `> 5 KB` que reprova `--strict`; erro fatal `> 8 KB`), atributo `viewBox` obrigatório, `alt` descritivo obrigatório (`≥ 15` caracteres), zero `<image>`, `<script>` ou `<foreignObject>`, e cores semânticas compatíveis com **Dark Mode** (`currentColor`, `var(--fig-accent)`, `var(--fig-muted)`, sem fundo branco hardcoded `#fff`/`#ffffff`/`white` nem traço preto puro `#000`/`#000000`/`black` sem variável de tema).

---

## 3. Anki Adaptado para ENEM (`core/anki-enem`)

### 3.1. Convenção de Baralhos e Tags

- **1 Baralho por Matéria** sob a raiz `ENEM::` (nomes ASCII limpos na coluna `Baralho` para compatibilidade universal entre Anki Desktop, AnkiDroid e AnkiMobile):
  - `ENEM::Matematica` · `ENEM::Fisica` · `ENEM::Quimica` · `ENEM::Biologia`
  - `ENEM::Portugues` · `ENEM::Artes` · `ENEM::Historia` · `ENEM::Geografia` · `ENEM::Filosofia` · `ENEM::Sociologia`
- **Por que não subdividir o baralho em dezenas de subbaralhos por Tópico?** O algoritmo **FSRS** do Anki performa muito melhor com 1 baralho consolidado por matéria, enquanto o filtro fino (por Nível, Tópico ou tipo de cartão) fica nas **Tags hierárquicas automáticas**:
  - `enem::<materia>::<nivel>::<topico>` (ex.: `enem::fisica::n2::t04_eletrodinamica`)
  - `licao::<lessonId>` (ex.: `licao::fis-n2-t04-l02`)
  - `tipo::formula` | `tipo::definicao` | `tipo::marco` | `tipo::relacao` | `tipo::pegadinha`

### 3.2. Os 5 Tipos de Cartões Objetivos (Proibição de Cartões Longos)

Todo cartão segue o **Princípio da Informação Mínima**: perguntas fechadas, sem ambiguidade, respondíveis mentalmente em **5 a 12 segundos**.

| `kind` | Frente (Pergunta atômica) | Verso (Resposta enxuta) | Exemplo Prático |
| :--- | :--- | :--- | :--- |
| `formula` | Qual relação/equação calcula [grandeza] em [condição]? | Equação em MathJax + unidades SI + restrição de uso | **F:** Energia cinética de um corpo de massa $m$ e velocidade $v$?<br>**V:** \(E_c = \frac{m \cdot v^2}{2}\) (em $\text{J}$, com $m$ em $\text{kg}$ e $v$ em $\text{m/s}$) |
| `definicao` | O que define [termo técnico] em [contexto]? | Definição nuclear em 1 frase + 1 exemplo curto | **F:** O que é *eutrofização* antrópica em corpos d'água?<br>**V:** Excesso de nutrientes ($\text{N}$ e $\text{P}$) → proliferação de algas → queda do $\text{O}_2$ dissolvido por decomposição aeróbia. |
| `marco` | Qual o marco/significado central de [evento/lei/vertente]? | Século/período + causa/efeito estrutural (sem decoreba cega de dia/mês irrelevante) | **F:** Qual a mudança estrutural trazida pela Lei de Terras de 1850 no Brasil?<br>**V:** Tornou a compra o único meio legal de acesso à terra, dificultando a posse por ex-escravizados e imigrantes pobres. |
| `relacao` | Qual a diferença central entre [A] e [B] quanto a [critério]? | Contraste direto em 2 linhas espelhadas | **F:** Estado de natureza: Hobbes vs. Locke?<br>**V:** **Hobbes:** guerra de todos contra todos (pede soberano absoluto). **Locke:** direitos naturais prévios à vida, liberdade e propriedade (governo limitado). |
| `pegadinha` | Cuidado ENEM: [situação clássica de erro] — qual a regra certa? | Antídoto direto em 1 frase | **F:** Aumentar 20% e depois descontar 20% volta ao valor inicial?<br>**V:** **Não:** $1{,}20 \times 0{,}80 = 0{,}96$ (queda líquida de $4\%$). |

### 3.3. Limites Técnicos de Exportação e Validação

- **Limites anti-cartão longo (auditados por `tools/validate-enem.ts`):**
  - `front`: máximo de **160 caracteres** de texto limpo (descontando comandos LaTeX);
  - `back`: máximo de **280 caracteres** de texto limpo; máximo de **3 linhas/itens curtos**; proibidos blocos longos de prosa ou tabelas.
- **Volume por lição:** entre **4 e 10 cartões** por lição de estudo (aviso > 10, erro > 14; 0 em lições `orientation`).
- **Formato de arquivo (Anki 2.1.54+):**
  ```text
  #separator:tab
  #html:true
  #guid column:1
  #deck column:2
  #tags column:5
  #columns:GUID	Baralho	Frente	Verso	Tags
  ```
  - **GUID estável:** `alpha-enem:<subjectId>:<lessonId>:<cardId>`.
  - **Conversão automática LaTeX → MathJax Anki:** o exportador converte `$...$` → `\(...\)` e `$$...$$` → `\[...\]` ao gerar o `.txt`/`.csv`, preservando HTML escapado seguro.

---

## 4. Plano Base (`n1`, `n2`, `n3`), Progressão e Gancho para `content/especiais/`

### 4.1. Divisão em 3 Níveis Sequenciais por Matéria (`content/enem/<materia>/`)

O conjunto completo das 10 matérias clássicas constitui o **Plano Base** do Método Alpha (enquanto o aprofundamento competitivo externo para **ITA/IME, Olimpíadas e SAT** vive como expansão futura desacoplada em `content/especiais/`). Por isso, cada matéria adota **IDs e rótulos neutros e sequenciais (`n1`, `n2`, `n3`)**, sem jargão escolar:

1. **Nível 1 (`n1`):**
   - **Objetivo:** Construir os alicerces indispensáveis da matéria (operações estruturantes, vocabulário técnico inicial, leitura analítica de dados/gráficos e domínio de 100% dos itens **Fáceis** da TRI).
   - **Pulo por Nivelamento:** O **Exame de Progressão `n1`** fica liberado desde o primeiro acesso. O aluno que já possui base sólida pode prestá-lo imediatamente; se aprovado, conclui o Nível 1 por nivelamento e inicia direto no **Nível 2 (`n2`)**.
2. **Nível 2 (`n2`):**
   - **Objetivo:** Cobrir o **núcleo de alta incidência estatística do ENEM** (~70–75% dos temas recorrentes nas últimas edições), consolidando itens **Fáceis** e **Médios** e a interdisciplinaridade clássica da prova.
3. **Nível 3 (`n3`):**
   - **Objetivo:** Dominar os tópicos de fronteira e maior complexidade analítica/algébrica da Matriz do ENEM (itens **Difíceis** da TRI que diferenciam candidatos de altíssima concorrência e síntese multi-tópico, preparando a ponte para `content/especiais/`).

> **Simetria total com escala realista por peso curricular (Decisão 3 homologada):** Todas as 10 matérias mantêm obrigatoriamente os **3 Níveis (`n1`, `n2`, `n3`)** para simetria total da interface, do nivelamento e das regras de desbloqueio, ajustando apenas o **número de Tópicos de estudo por Nível** conforme a densidade curricular real (Matemática, Física, Química, Biologia, Português, História e Geografia com ~6–9 Tópicos de estudo por Nível; Artes, Filosofia e Sociologia com 3–4 Tópicos enxutos por Nível).

### 4.2. Regras de Desbloqueio da Trilha

- **Lição concluída:** leitura + conclusão da bateria de exercícios da lição.
- **Desafio do Tópico:** abre ao concluir todas as lições de estudo do Tópico; aprovado (≥ 70%) → Tópico concluído → próximo Tópico desbloqueado.
- **Exame de Progressão do Nível:** conclui o Nível (ou permite pulá-lo por nivelamento) → próximo Nível desbloqueado.
- **Revisão livre:** qualquer Tópico ou Nível já concluído permanece 100% aberto para consulta e repetição de exercícios.

### 4.3. Gancho Arquitetural para `content/especiais/` (ITA/IME e Olimpíadas)

A arquitetura já nasce preparada para a Fase 2 de expansão vertical sem qualquer refatoração de `content/enem/`:

```text
content/
├── enem/                         # Plano Base: 10 matérias (3 Níveis: n1, n2, n3) + Simulados das 4 Áreas
└── especiais/                    # Expansão paga futura desacoplada
    ├── ita-ime/                  # Matemática, Física e Química de alta complexidade
    ├── olimpiadas/               # OBMEP/OBM, OBF, OBQ, OBB, ONHB
    └── sat/                      # Preparação internacional padronizada
```

**Como o acoplamento limpo funciona:**
1. **Grafo de Pré-Requisitos Cruzados (`unlockRequires`):**
   - Um Nível Especial em `content/especiais/ita-ime/fisica/n1/` declara `unlockRequires: ["enem:fisica:n3", "enem:matematica:n3"]` (ou `n2` para trilhas introdutórias de olimpíadas).
   - O aluno não reestuda cinemática básica no módulo ITA/IME: ele herda a base do ENEM e entra direto em cálculo diferencial/integral intuitivo, vetores avançados, vínculos geométricos, demonstrações e problemas de alto nível.
2. **Extensão Polimórfica do Schema (`trackKind: "enem" | "ita_ime" | "olimpiada"`):**
   - No modo `"enem"`, o validador exige apenas questões objetivas `multiple_choice` de 5 alternativas (`A`–`E`).
   - Nos modos `"ita_ime"` e `"olimpiada"`, o schema habilita blocos adicionais opcionais sem tocar nos tipos do ENEM:
     - `theoremProof` (enunciado formal + demonstração matemática rigorosa);
     - `discursiveQuestion` (questões abertas de 2ª fase ITA/IME e olimpíadas, com `gradingRubric[]` — espelho de correção por etapas de pontuação parcial);
     - formatos específicos de olimpíadas (ex.: múltipla escolha ponderada da ONHB ou resposta numérica inteira de 00 a 99 da OBM).
3. **Anki Separado por Raiz:** Baralhos futuros seguem `ESPECIAIS::ITA_IME::Fisica`, `ESPECIAIS::OBM`, etc., sem poluir os baralhos `ENEM::<Materia>` de quem presta apenas o ENEM.

---

## 5. Estrutura de Diretórios, Schema TypeScript/Zod e Validador Estrito

### 5.1. Árvore de Arquivos em `content/enem/`

```text
content/enem/
├── manifest.json                                 # Manifesto mestre: Plano Base (4 Áreas, 10 Matérias, Simulados)
├── <materia>/                                    # ex.: matematica, fisica, historia...
│   ├── subject.json                              # Árvore de Níveis (n1, n2, n3) → Tópicos → Lições e Exames
│   ├── figures/                                  # SVGs leves (≤ 5 KB) usados nas lições/exames da matéria
│   ├── levels/
│   │   ├── n1/
│   │   │   ├── t00/l01.json                      # Guia: Comece por Aqui (kind: "orientation")
│   │   │   ├── t01/l01.json ... lNN.json         # Lições de estudo
│   │   │   └── tfim/l01.json                     # Guia: Reta Final do Nível 1 (kind: "orientation")
│   │   ├── n2/
│   │   │   └── ...
│   │   └── n3/
│   │       └── ...
│   └── exams/
│       └── progression/
│           ├── n1.json
│           ├── n2.json
│           └── n3.json
└── simulados/
    ├── linguagens/                               # ex.: enem-ling-01.json (45 questões inéditas)
    ├── humanas/                                  # ex.: enem-hum-01.json  (45 questões inéditas)
    ├── natureza/                                 # ex.: enem-nat-01.json  (45 questões inéditas)
    ├── matematica/                               # ex.: enem-mat-01.json  (45 questões inéditas)
    └── figures/                                  # SVGs exclusivos dos Simulados
```

> **Regra herdada do Core:** "Em breve" real — `subject.json` e `manifest.json` listam todos os 3 Níveis e os Tópicos planejados (com `title` e `summary`), mas **só referenciam arquivos de lições, Exames ou Simulados que já existam em disco**.

### 5.2. Contrato do Schema de Dados (TypeScript / Zod)

Fonte canônica implementada em `docs/schemas/enem-pack.ts` e consumida diretamente por `tools/validate-enem.ts` (tipos centrais espelhados abaixo):

```ts
export type EnemAreaId = "linguagens" | "humanas" | "natureza" | "matematica";

export type EnemSubjectId =
  | "matematica" | "fisica" | "quimica" | "biologia"
  | "portugues" | "artes" | "historia" | "geografia" | "filosofia" | "sociologia";

export type LessonProfile = "exatas_natureza" | "linguagens_humanas";
export type LevelSlug = "n1" | "n2" | "n3";
export type OptionLetter = "A" | "B" | "C" | "D" | "E";
export type TriDifficulty = "facil" | "medio" | "dificil";

export interface SvgFigure {
  src: string; // caminho relativo terminado em .svg
  alt: string; // descrição acessível obrigatória (mín. 15 chars)
}

export interface EnemOptions {
  A: string;
  B: string;
  C: string;
  D: string;
  E: string;
}

export type DistractorTrapKind =
  | "extrapolacao"
  | "reducionismo"
  | "contradicao"
  | "anacronismo"
  | "senso_comum"
  | "fuga_ao_comando"
  | "erro_conceitual";

export interface DistractorItem {
  isCorrect: boolean;
  trapKind?: DistractorTrapKind; // obrigatório quando isCorrect === false
  explanation: string;           // mín. 25 chars
}

export interface QuestionExatas {
  id: string;
  stage: "fixation" | "enem";
  use: ("practice" | "quiz")[];
  difficulty: TriDifficulty;
  matrixRef?: string;
  context?: string;              // obrigatório quando stage === "enem"
  figure?: SvgFigure;
  command: string;
  options: EnemOptions;
  answer: OptionLetter;
  resolution: string;            // passo a passo com raciocínio + LaTeX (mín. 60 chars)
}

export interface QuestionHumanas {
  id: string;
  stage: "fixation" | "enem";
  use: ("practice" | "quiz")[];
  difficulty: TriDifficulty;
  matrixRef?: string;
  context: string;               // texto-base / citação / situação
  sourceCitation?: string;
  figure?: SvgFigure;
  command: string;
  options: EnemOptions;
  answer: OptionLetter;
  resolutionSummary: string;     // síntese da resposta correta (mín. 40 chars)
  distractorAnalysis: Record<OptionLetter, DistractorItem>; // obrigatório para A, B, C, D e E
}

export interface AnkiCardEnem {
  id: string;
  kind: "formula" | "definicao" | "marco" | "relacao" | "pegadinha";
  front: string;                 // <= 160 chars limpos
  back: string;                  // <= 280 chars limpos
  tags?: string[];
}

export interface BaseLessonMeta {
  id: string;                    // ex.: "mat-n1-t01-l01"
  subjectId: EnemSubjectId;
  levelId: LevelSlug;
  topicId: string;
  kind: "study" | "orientation";
  title: string;
  subtitle: string;
  estimatedMinutes: number;      // 10 a 45
  pomodoros: 1 | 2;
  learningGoals: string[];       // 2 a 4 metas
  prerequisites?: string[];
  ankiCards: AnkiCardEnem[];     // 0 em "orientation"; 4 a 10 em "study"
}

export interface LessonExatasNatureza extends BaseLessonMeta {
  profile: "exatas_natureza";
  theory: {
    hook: string;
    blocks: (
      | {
          type: "concept";
          title: string;
          intuition: string;
          formalDefinition: string;
          figure?: SvgFigure;
        }
      | {
          type: "equation";
          title: string;
          latex: string; // expressão pura sem $$, renderizada em bloco
          variables: { symbol: string; meaning: string; unitSI: string }[];
          proportionality: string;
          conditions: string;
        }
      | {
          type: "mechanism";
          title: string;
          steps: string[];
          summary: string;
          figure?: SvgFigure;
        }
      | {
          type: "decisionRule";
          scenario: string;
          rule: string;
        }
    )[];
  };
  workedExamples: {
    id: string;
    title: string;
    statement: string;
    figure?: SvgFigure;
    extractedData: string[];
    strategy: string;
    steps: { reasoning: string; expression: string }[];
    sanityCheck: string;
    conclusion: string;
  }[];
  enemTraps: {
    id: string;
    title: string;
    mistake: string;
    fix: string;
  }[];
  fixationExercises: QuestionExatas[]; // 3 a 5 (stage: "fixation")
  enemQuestions: QuestionExatas[];     // 4 a 6 (stage: "enem")
}

export interface LessonLinguagensHumanas extends BaseLessonMeta {
  profile: "linguagens_humanas";
  coreConcepts: {
    contextFrame: string;
    concepts: {
      title: string;
      explanation: string;
      keyTerms: { term: string; definition: string }[];
    }[];
    enemAngle: string;
  };
  relationMap:
    | {
        mode: "cause_consequence";
        title: string;
        antecedents: string[];
        centralProcess: string;
        consequences: string[];
        continuitiesToday: string;
      }
    | {
        mode: "comparison";
        title: string;
        items: string[]; // ex.: ["Racionalismo", "Empirismo", "Criticismo Kantiano"]
        rows: { criterion: string; values: string[] }[]; // values.length === items.length
      };
  sourceAnalyses: {
    id: string;
    title: string;
    sourceText: string;
    citation: string;
    figure?: SvgFigure;
    contextClues: string[];
    guidedReading: {
      voiceAndContext: string;
      centralThesis: string;
      conceptLink: string;
    };
  }[];
  enemQuestions: QuestionHumanas[]; // 6 a 8 questões A–E com distractorAnalysis completo
}
```

### 5.3. O Validador Estrito (`tools/validate-enem.ts`)

Executado via CLI (`npm run validate:enem` ou `npx tsx tools/validate-enem.ts --strict [--subject matematica] [--self-test]`), aplica **8 camadas de verificação bloqueante** (meta obrigatória: **0 erros e 0 avisos**):

1. **Integridade de Manifesto e Arquivos:**
   - Todo arquivo JSON referenciado existe em disco; nenhum arquivo JSON órfão em `levels/`, `exams/` ou `simulados/` fica fora do `subject.json` ou do `manifest.json`; IDs de lição seguem o padrão `<sub3>-<nivelId>-(t<NN>|tfim)-l<MM>` (`nivelId`: `n1` | `n2` | `n3`; ex.: `mat-n1-t01-l01`, `fis-n2-t04-l02`, `mat-n1-tfim-l01`) e todos os IDs são globalmente únicos.
2. **Conformidade de Perfil (Zod 4):**
   - Matérias `exatas_natureza` só aceitam `LessonExatasNatureza`; matérias `linguagens_humanas` só aceitam `LessonLinguagensHumanas`. Todo `subject.json` declara os 3 Níveis (`n1`, `n2`, `n3`). Lições `orientation` (`t00` e `tfim`, ≤ 10 min, 1 Pomodoro) têm `ankiCards: []`, ausência de `challenge` no Tópico e 2 a 4 exercícios apenas `use: ["practice"]`.
3. **Validador Real de LaTeX (`katex.renderToString`):**
   - Varre recursivamente todas as strings do JSON:
     - Garante pareamento exato de `$` e `$$` (detecta erro clássico de cifrão `R$` não escapado como `R\$`);
     - Compila cada fragmento `$...$`, `$$...$$` e campos `latex` com `katex.renderToString(expr, { throwOnError: true, strict: "error" })`. Qualquer erro de sintaxe LaTeX reprova o build com arquivo e campo exatos.
4. **Regras Estritas de Questões ENEM:**
   - Exatamente **5 alternativas** (`A`, `B`, `C`, `D`, `E`), textos não vazios, normalizados e **distintos entre si**;
   - Exatamente **1 gabarito válido** (`answer ∈ {"A","B","C","D","E"}`);
   - Resolução obrigatória respeitando tamanho mínimo real, sem tabelas Markdown e sem placeholders (`TODO`, `FIXME`, `em breve`, `ver texto`);
   - Em `linguagens_humanas`: verifica que `distractorAnalysis[answer].isCorrect === true` (sem `trapKind`), que as outras 4 letras têm `isCorrect === false`, `trapKind` preenchido e justificativas individuais distintas;
   - Auditoria de balanceamento de gabaritos: emite bloqueio no modo estrito se um Exame/Simulado concentrar `> 35%` (ou um banco de Tópico com ≥ 10 questões concentrar `> 40%`) das respostas na mesma letra.
5. **Proibição Absoluta de Palavras Banidas + Allowlist Científica Fechada:**
   - Regex Unicode case-insensitive sobre todos os campos textuais voltados ao aluno (incluindo `alt` e `<text>` de SVGs):
     - Bloqueia fatalmente `curso`/`cursos` e `aula`/`aulas`/`videoaula`/`videoaulas` (0 ocorrências);
     - Bloqueia fatalmente `série`/`séries`, **exceto** as expressões exatas da allowlist científica fechada de `trackKind: "enem"` (`em série`, `série homóloga`/`séries homólogas`, `série triboelétrica`, `série radioativa`/`séries radioativas`), mantendo mapa extensível para `série geométrica`/`série numérica` em `especiais/`;
     - Bloqueia expressões de ensino passivo/vídeo/tutoria: `assista`, `no vídeo`, `professor tira-dúvidas`, `tira-dúvidas`, `fale com o tutor`;
     - Bloqueia fatalmente **linguagem escolar**: `Ensino Fundamental`, `Ensino Médio`, `1º/2º/3º ano`, `escola`/`escolar` e `colégio`.
6. **Qualidade do Anki:**
   - Limite de caracteres limpos descontando comandos LaTeX (`front <= 160`, `back <= 280`, máx. 3 linhas no verso, sem tabelas), proibição de cartões duplicados na mesma matéria, contagem entre 4 e 10 cartões em lições de estudo (0 em `orientation`), ausência de tabulações brutas e compilação prévia da conversão MathJax `\(...\)` / `\[...\]`.
7. **Auditoria de Mídia e SVG (Lições, Exames e Simulados):**
   - Erro imediato se existir qualquer imagem raster (`.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`, `.bmp`) ou vídeo/áudio (`.mp4`, `.webm`, `.mp3`, `.wav`) em `content/enem/`;
   - Todo SVG referenciado deve existir (e nenhum SVG órfão fica solto em `figures/`), pesar **`≤ 5 KB`** no modo estrito (aviso `> 5 KB` bloqueante em `--strict`, erro fatal `> 8 KB`), conter `viewBox`, possuir `alt` descritivo (`≥ 15` chars) e respeitar **Dark Mode** (sem `<image>`, `<script>`, `<foreignObject>`, fundo branco hardcoded `#fff`/`#ffffff`/`white` ou traço preto puro `#000`/`#000000`/`black`).
8. **Ineditismo entre Lições/Exames e Simulados:**
   - Garante interseção **vazia** de IDs e fingerprints normalizados de enunciados/textos-base entre o banco das Lições/Exames de Progressão e o banco dos Simulados de Área (bem como entre Simulados distintos).

---

## 6. Sistema de Provas (Desafios, Exames de Progressão e Simulados ENEM)

### 6.1. Desafio do Tópico (`TopicChallenge`)

- **Gatilho:** Concluir todas as lições de estudo do Tópico.
- **Formato:** **10 questões** sorteadas dinamicamente do pool `use: ["quiz"]` das lições do Tópico (com semente `mulberry32`, sem repetir a mesma questão na tentativa, equilibrando `facil`/`medio`/`dificil`).
- **Dinâmica:** Correção imediata a cada questão (exibindo resolução completa / análise dos distratores).
- **Aprovação:** **≥ 70% de acerto** (7/10) → libera o próximo Tópico.

### 6.2. Exame de Progressão por Matéria (`ProgressionExam` — 1 por Nível)

- **Arquivos:** `content/enem/<materia>/exams/progression/<n1|n2|n3>.json`.
- **Papel Duplo:** (1) Concluir formalmente o Nível estudado; ou (2) **Saltar o Nível por nivelamento** a qualquer momento num Nível desbloqueado.
- **Formato e Tempo:**
  - **Exatas e Natureza:** **24 questões** cronometradas em **72 minutos** (3 min/questão, ritmo real do ENEM).
  - **Linguagens e Humanas:** **24 questões** cronometradas em **60 minutos** (2,5 min/questão).
  - Sorteio estratificado cobrindo todos os Tópicos de estudo do Nível (`40% facil`, `40% medio`, `20% dificil`), sem correção durante a prova; revisão comentada completa ao entregar.
- **Critério de Aprovação com Trava de Coerência (inspirada na TRI):**
  1. Nota global **≥ 70%** (mín. 17/24 acertos); **E**
  2. Mínimo de **80% de acerto no estrato `facil`** — impede aprovação acidental por chute quando há lacunas graves na base.

### 6.3. Simulados por Área do ENEM (`AreaMockExam` — Formato Oficial INEP)

Quatro cadernos independentes em `content/enem/simulados/`, reproduzindo fielmente a estrutura objetiva do exame oficial (questões 100% inéditas, prova fixa `shuffle: false`, pausa/retomada persistida em `examRuns` no IndexedDB):

| Simulado de Área | Questões | Composição Curricular de Referência | Tempo Recomendado |
| :--- | :---: | :--- | :---: |
| **Linguagens, Códigos e suas Tecnologias** | **45** | Português (Interpretação, Gêneros, Gramática Aplicada e Literatura: ~36–38q) + Artes e Linguagens Culturais/Corporais/Digitais (~7–9q) — 100% autocontido | **135 min** (2h15) |
| **Ciências Humanas e suas Tecnologias** | **45** | História (~13–15q), Geografia (~13–15q), Filosofia (~7–8q) e Sociologia (~7–8q), incluindo questões interdisciplinares | **120 min** (2h00) |
| **Ciências da Natureza e suas Tecnologias** | **45** | Física (~15q), Química (~15q) e Biologia (~15q), com equilíbrio entre cálculo, fenômenos cotidianos e processos ambientais/fisiológicos | **150 min** (2h30) |
| **Matemática e suas Tecnologias** | **45** | Matemática básica/proporcionalidade (~15q), Funções/Álgebra/Sequências (~10q), Geometria/Trigonometria (~12q), Estatística/Contagem/Probabilidade (~8q) | **165 min** (2h45) |

> **Escopo do Simulado de Linguagens e Redação (Decisão 4 homologada):** Os Simulados de Linguagens seguem a **Opção A** — **45 questões 100% autocontidas de Português, Literatura e Artes**, sem depender de seletor de Língua Estrangeira (Inglês e Espanhol já possuem trilhas independentes no Método Alpha). **Redação ENEM** fica formalmente fora deste escopo inicial das 10 matérias objetivas, reservada para um módulo próprio futuro.

- **Modo "Dia de Prova ENEM" (agrupador opcional na UI):**
  - **1º Dia Objetivo:** Linguagens (45q) + Ciências Humanas (45q) = **90 questões** (cronômetro contínuo configurável: 4h30 sem redação).
  - **2º Dia Objetivo:** Ciências da Natureza (45q) + Matemática (45q) = **90 questões** (cronômetro oficial: 5h00).
- **Diagnóstico Pós-Simulado:**
  - Acertos brutos (`X/45`) e por matéria/tópico;
  - **Índice de Coerência TRI** (`Alta` / `Média` / `Alerta de Incoerência` quando o aluno erra questões `facil` e acerta `dificil`), estimativa de faixa de pontuação por área e **fila automática de Tópicos Recomendados para Revisão** no Cronograma.

---

## 7. Ordem Aprovada de Produção das 10 Matérias

Estratégia central: **validar cada perfil pedagógico num piloto enxuto e fechar Áreas completas do ENEM o mais cedo possível** para destravar os Simulados de 45 questões onda a onda.

### Fase 0 — Fundação Técnica (Antes da 1ª Lição)
- Implementar o schema Zod/TypeScript (`docs/schemas/enem-pack.ts`) e o validador `tools/validate-enem.ts --strict` com suíte automatizada de injeção de erros cobrindo as 8 camadas bloqueantes (`--self-test`).

### Onda 1 — Piloto Aprovado `exatas_natureza` + 1ª Área Completa (Matemática)
1. **Matemática** *(Matéria-Piloto homologada — Decisão 6)*:
   - **Por que começar por Matemática:**
     1. Matemática sozinha constitui **uma Área inteira de 45 questões do ENEM** (destrava o 1º Simulado Oficial completo imediatamente ao fim da matéria);
     2. Estressa ao máximo o validador de LaTeX, os Exemplos Resolvidos passo a passo, as figuras SVG geométricas/gráficas e os cartões de fórmulas;
     3. Seu **Nível 1 (`n1`)** (aritmética, frações, potências, notação científica, unidades SI, razão/proporção, porcentagem, equações, funções iniciais, geometria plana inicial e estatística descritiva — ver `docs/grades/enem/GRADE-MAT-N1.md`) é **ferramenta prévia direta** para Física e Química.
   - *Marco de validação do piloto:* Aprovar `docs/grades/enem/GRADE-MAT-N1.md` e produzir/validar `Matemática → Nível 1 (n1) → T00 + T01` antes de escalar o restante da matéria.

### Onda 2 — Fechamento da Área de Ciências da Natureza
2. **Física:** Valida unidades SI, análise dimensional, diagramas vetoriais/circuitos em SVG e o uso direto do ferramental matemático da Onda 1.
3. **Química:** Valida estequiometria, equações químicas em KaTeX padrão, estruturas orgânicas em SVG e equilíbrio/eletroquímica.
4. **Biologia:** Valida a vertente mais processual/mecanística (`mechanism`) do perfil `exatas_natureza` e fecha **100% da Área de Ciências da Natureza** (destravando os Simulados de Natureza 45q).

### Onda 3 — Piloto `linguagens_humanas` + Fechamento da Área de Linguagens
5. **Português** *(Piloto do perfil `linguagens_humanas`)*:
   - *Marco de validação do 2º piloto:* Produzir `Português → Nível 1 (n1) → T00 + T01` para calibrar `sourceAnalyses`, `relationMap` e o rigor do `distractorAnalysis` (`A`–`E`). Cobre Interpretação, Gramática Aplicada e Literatura.
6. **Artes:** Escopo mais compacto; consolida leitura de movimentos estéticos e patrimônio cultural, fechando **100% da Área de Linguagens** (destravando os Simulados de Linguagens 45q).

### Onda 4 — Fechamento da Área de Ciências Humanas
7. **História:** Escala o Mapa de Relações `cause_consequence` e leitura crítica de documentos históricos (Geral + Brasil).
8. **Geografia:** Conecta processos físicos, cartografia/climogramas em SVG, demografia e geopolítica contemporânea.
9. **Filosofia:** Escala o Mapa de Relações `comparison` entre matrizes de pensamento (Antiga → Contemporânea).
10. **Sociologia:** Dialoga diretamente com História e Filosofia, fechando **as 10 matérias e a 4ª Área do ENEM** (destravando os Simulados de Humanas 45q).

---

## 8. Registro de Decisões Arquiteturais Homologadas (v1.0 — 07/12/2026)

As 6 decisões estruturais da vertical ENEM foram formalmente fechadas na aprovação da **v1.0**:

1. **Allowlist científica fechada para `"série"`:** Proibição fatal (0 ocorrências) de `"curso"`, `"aula"` e `"série"` em geral em todos os textos do aluno, com **allowlist técnica fechada** no `tools/validate-enem.ts` restrita às expressões científicas exatas `em série`, `série homóloga` (e `séries homólogas`), `série triboelétrica` e `série radioativa` (e `séries radioativas`), mantendo mapa extensível por `trackKind` para adicionar `série geométrica` e `série numérica` quando `content/especiais/` for ativado.
2. **Repositório e isolamento 100% independente:** Todo o conteúdo, schema, grades e validação vivem em `content/enem/<materia>/`, `docs/schemas/enem-pack.ts`, `docs/grades/enem/` e `tools/validate-enem.ts`, sem qualquer acoplamento com `content/idiomas/`.
3. **Plano Base com 3 Níveis neutros e sequenciais (`n1`, `n2`, `n3`) e zero linguagem escolar:** O conjunto das 10 matérias constitui o **Plano Base** do Método Alpha (com expansão futura paga em `content/especiais/` para ITA/IME, Olimpíadas e SAT). Todas as 10 matérias adotam obrigatoriamente os **3 Níveis (`n1` — Nível 1, `n2` — Nível 2, `n3` — Nível 3)**, modulando apenas a quantidade de Tópicos de estudo por Nível (3–4 Tópicos nas matérias mais enxutas; ~6–9 Tópicos nas mais densas), com proibição total de termos escolares (`Ensino Fundamental`, `Ensino Médio`, `1º/2º/3º ano`, `escola`).
4. **Simulado de Linguagens (45q) e Redação:** Aprovada a **Opção A** — cadernos de 45 questões de Português, Literatura e Artes, 100% autocontidos na vertical ENEM. **Redação** confirmada fora deste escopo inicial (módulo próprio futuro).
5. **SVGs vetoriais leves nas Lições, Exames e Simulados:** Liberado o uso de figuras SVG vetoriais leves (`≤ 5 KB` no modo estrito, `viewBox` e `alt` obrigatórios, compatíveis com Dark Mode, zero PNG/JPG/WebP/GIF/vídeo/áudio) tanto nas **Lições** (Teoria, Exemplos Resolvidos e Questões) quanto nos **Exames de Progressão** e **Simulados**.
6. **Matéria-Piloto:** Aprovado iniciar a Onda 1 por **Matemática** (`docs/grades/enem/GRADE-MAT-N1.md` → piloto `T00 + T01`).
