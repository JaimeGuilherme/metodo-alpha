# Grade Curricular — Matemática · Nível 1 (`n1`) — Plano Base

> **Status:** **v1.2 Concluída (08/12/2026) — Todas as 38 lições do Nível 1 (`t00` a `tfim`) produzidas e validadas em `--strict` (0 erros, 0 avisos); 0 tópicos em `"Em breve"` no N1**.
> **Arquitetura de referência:** `docs/ARQUITETURA-ENEM.md` v1.0 · **Schema e Validador:** `docs/schemas/enem-pack.ts` + `tools/validate-enem.ts --strict`.
> **Hierarquia e Terminologia Canônica:** **Método Alpha (Plano Base) → Matemática e suas Tecnologias → Matemática → Nível 1 (`n1`) → Tópico → Lição** (zero `"curso"`, `"aula"`, `"série"` ou linguagem escolar).

---

## 1. Papel Estratégico deste Nível na TRI e na Onda 2 (Física e Química)

1. **Alavanca máxima de nota na TRI do ENEM:**
   - Na prova de Matemática (45 questões), cerca de **16 a 20 itens** cobram diretamente aritmética aplicada, leitura de gráficos/tabelas, conversão de unidades, razão/proporção, escala, porcentagem, modelagem linear e geometria plana elementar.
   - Dominar 100% deste Nível blinda a **coerência pedagógica da TRI** (evitando errar itens `facil`) e leva o candidato da faixa inicial (~450) para o patamar **680–740+ pontos** antes mesmo dos temas de fronteira dos Níveis 2 e 3.
2. **Nivelamento imediato para quem já possui fundamentos sólidos:**
   - O **Exame de Progressão `mat-n1-exame`** nasce liberado desde o primeiro acesso. O aluno que já domina os fundamentos pode prestá-lo imediatamente (24 questões em 72 min; aprovação com **≥ 70% global** e **≥ 80% no estrato `facil`**) e avançar direto ao **Nível 2 (`n2`)**.
3. **Ferramental prévio direto para Física e Química (Onda 2):**

| Tópico de Matemática N1 | O que destrava diretamente na Onda 2 (Ciências da Natureza) |
| :--- | :--- |
| **T01** Inteiros, Divisibilidade e Frações | Soma de frações em resistores em paralelo e equação de Gauss ($\frac{1}{f} = \frac{1}{p} + \frac{1}{p'}$); balanceamento estequiométrico por menores inteiros |
| **T02** Potências, Notação Científica e Unidades SI | Ordem de grandeza, Lei de Coulomb/Gravitação ($10^{-19}$, $10^{-11}$), prefixos ($\mu, \text{n}, \text{M}, \text{G}$), $\text{km/h} \leftrightarrow \text{m/s}$ e $\text{m}^3 \leftrightarrow \text{L} \leftrightarrow \text{mL}$ |
| **T03** Razão, Proporção e Escalas | Velocidade média, densidade, vazão, pressão, rendimento térmico e proporções estequiométricas em massa/mol/volume |
| **T04** Porcentagem e Fatores Multiplicativos | Pureza de reagentes, rendimento percentual de reações, eficiência energética e variações percentuais de grandezas físicas |
| **T05** Álgebra, Equações e Sistemas $2 \times 2$ | Isolamento literal de variáveis antes de substituir números; equilíbrio estático, calorimetria ($\sum Q = 0$) e misturas de soluções |
| **T06** Equação do 2º Grau e Função Afim Inicial | Equação horária do MRUV ($s = s_0 + v_0 t + \frac{1}{2}at^2$), gráficos $s \times t$ e $v \times t$, curvas de aquecimento e concentração |
| **T07** Geometria Plana e Triângulo Retângulo | Decomposição vetorial de forças e velocidades ($F_x = F\cos\theta$, $F_y = F\operatorname{sen}\theta$), óptica geométrica (semelhança de triângulos) e trabalho como área sob gráfico |
| **T08** Tabelas, Gráficos, Médias e Probabilidade Base | Leitura de espectros, curvas de solubilidade, gráficos epidemiológicos (Biologia) e genética mendeliana básica (1ª Lei) |

---

## 2. Números Planejados do Nível 1 (`n1`)

| Dimensão | Planejado | Regra de Engenharia / Validador (`--strict`) |
| :--- | :--- | :--- |
| **Tópicos** | **8 de estudo** (`t01`–`t08`) + **2 guias de orientação** (`t00` e `tfim`) = **10** | Guias sem Desafio e com 0 cartões Anki; Tópicos de estudo com Desafio obrigatório |
| **Lições** | **36 de estudo** + **2 de orientação** = **38 lições** | Estudo: 30–40 min (1–2 Pomodoros) · Orientação: ~8 min (1 Pomodoro) · Total: ~22,5 h líquidas |
| **Blocos Teóricos** | **108 a 135 blocos** (`concept`, `equation`, `mechanism`, `decisionRule`) | Teto estrito de **máx. 4 blocos** por lição de estudo (controle de carga cognitiva) |
| **Exemplos Resolvidos** | **72 exemplos dissecados** (2 por lição de estudo) | Ex. 1: aplicação estruturante direta · Ex. 2: situação-problema contextualizada padrão ENEM |
| **Pegadinhas do ENEM** | **72+ armadilhas mapeadas** (mín. 2 por lição de estudo) | Focadas nos erros reais que geram os 4 distratores das questões oficiais do INEP |
| **Questões nas Lições** | **~135 de fixação** (`3–4`/lição) + **~160 formato ENEM** (`4–5`/lição) = **~295 questões** | Todas `A`–`E` inéditas e resolvidas passo a passo; pool `quiz` de **24 a 35 questões por Tópico** (≥ 2,4× o Desafio) |
| **Figuras SVG** | **~30 a 36 SVGs vetoriais** em `matematica/figures/` | `≤ 5 KB` no modo `--strict`, `viewBox` + `alt` ≥ 15 chars, `currentColor` / `var(--fig-*)` (Dark Mode), zero PNG/JPG |
| **Cartões Anki** | **~210 cartões atômicos** (`5–6` por lição de estudo) | Baralho único `ENEM::Matematica`; `front ≤ 160` chars, `back ≤ 280` chars e `≤ 3` linhas; ~11 dias no teto de 20/dia |
| **Avaliações do Nível** | **8 Desafios de Tópico** (10q, ≥ 70%) + **1 Exame de Progressão** (`mat-n1-exame`) | Exame: 24q sorteadas em 72 min de banco dedicado (≥ 72q: 40% `facil`, 40% `medio`, 20% `dificil`); corte 70% + 80% em `facil` |

---

## 3. Corte Cirúrgico de Escopo entre os 3 Níveis de Matemática

Para impedir inchaço nas lições do Nível 1 e garantir progressão limpa até os itens `dificil` da TRI:

- **Entra no Nível 1 (`n1` — alicerces estruturantes e domínio de 100% dos itens Fáceis + Médios iniciais da TRI):**
  - Sistema decimal, operações com inteiros e racionais, divisibilidade, primos, MMC/MDC, frações e dízimas simples;
  - Potenciação de expoente inteiro/racional, radiciação essencial, notação científica, ordem de grandeza e conversão de unidades no SI (lineares, área, volume/capacidade e tempo);
  - Razões especiais (velocidade, densidade, vazão, escala linear/superficial/volumétrica), proporção direta e inversa, regra de três **simples**;
  - Porcentagem, fatores multiplicativos $(1 \pm i)$, aumentos/descontos sucessivos, variação relativa, pontos percentuais e **juros simples**;
  - Expressões algébricas, produtos notáveis básicos, fatoração essencial, equação e inequação do 1º grau, sistemas lineares $2 \times 2$ e equação do 2º grau (Bhaskara + soma e produto);
  - Plano cartesiano, leitura qualitativa de gráficos, conceito de função ($f(x)$, domínio/imagem) e introdução à função afim ($f(x) = ax + b$: taxa de variação e valor inicial);
  - Geometria plana fundamental: ângulos, retas paralelas, triângulos, Tales, semelhança, áreas das figuras planas clássicas, Pitágoras e trigonometria **apenas no triângulo retângulo** ($30^\circ, 45^\circ, 60^\circ$);
  - Estatística descritiva e leitura de dados: tabelas, gráficos (barras, linhas, setores), média simples e ponderada, moda, mediana e probabilidade intuitiva em espaço equiprovável simples (1 evento / tabelas de dupla entrada).

- **Fica para o Nível 2 (`n2` — o núcleo central de alta incidência média/alta do ENEM):**
  - Regra de três **composta**; **juros compostos**, amortização/financiamento básico e equivalência de capitais;
  - Estudo completo da **função afim** (interseção de retas, sistemas de inequações) e da **função quadrática** (parábola, vértice $x_v, y_v$, problemas de máximo/mínimo, estudo do sinal);
  - **Função exponencial** e **logaritmos** aplicados (meia-vida, crescimento populacional, pH, decibéis, Richter);
  - **Sequências:** Progressão Aritmética (PA), Progressão Geométrica (PG) e padrões figurados recorrentes;
  - **Geometria Espacial completa:** vistas e projeções ortogonais, poliedros, prismas, cilindros, pirâmides, cones e esferas;
  - **Trigonometria ampliada:** arcos/radianos, Lei dos Senos e Lei dos Cossenos;
  - **Análise Combinatória** (PFC, permutações, arranjos, combinações) e **Probabilidade** (união, condicional, eventos independentes e complementar); **Medidas de dispersão** (amplitude, variância e desvio-padrão).

- **Fica para o Nível 3 (`n3` — tópicos de fronteira e itens Difíceis da TRI + ponte para `content/especiais/`):**
  - Funções compostas, inversas, definidas por partes e função modular;
  - **Funções trigonométricas periódicas** ($f(t) = A + B\operatorname{sen}(\omega t + \varphi)$ — marés, pressão arterial, sazonalidade);
  - Modelagem logarítmica/exponencial avançada e sistemas não lineares;
  - **Geometria Analítica:** equação da reta, paralelismo/perpendicularidade, distância ponto-reta, circunferência e regiões no plano;
  - **Geometria Espacial avançada:** troncos de pirâmide e de cone, semelhança de sólidos ($k, k^2, k^3$), inscrição e circunscrição de sólidos e caminhos mínimos em superfícies planificadas;
  - Matrizes aplicadas a tabelas/transformações e sistemas lineares $3 \times 3$;
  - Combinatória com restrições severas (princípio da inclusão-exclusão, soluções inteiras, caminhos em grade) e probabilidade binomial/árvores multiestágio.

---

## 4. Status de Produção

| Tópico | ID | Lições | Status |
| :--- | :---: | :---: | :--- |
| **Comece por Aqui** *(orientação)* | `t00` | 1 | ✅ **Pronto e validado** (07/12, `--strict` 0 erros, 0 avisos): guia de 8 min, 3 blocos, 2 armadilhas gerais, 3 questões `practice`, 0 cartões Anki |
| **Sistema Decimal, Inteiros, Divisibilidade e Frações** | `t01` | 5 | ✅ **Pronto e validado** (07/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 2 figuras SVG Dark Mode e 30 cartões em `ENEM::Matematica` |
| **Potenciação, Radiciação, Notação Científica e Unidades SI** | `t02` | 5 | ✅ **Pronto e validado** (07/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 1 figura SVG Dark Mode (`t02-cubo-litro.svg`) e 30 cartões em `ENEM::Matematica` |
| **Razão, Proporção, Regra de Três Simples e Escalas** | `t03` | 4 | ✅ **Pronto e validado** (07/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 1 figura SVG Dark Mode (`t03-escala-area-volume.svg`) e 24 cartões em `ENEM::Matematica` |
| **Porcentagem e Matemática Financeira Básica** | `t04` | 4 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 1 figura SVG Dark Mode (`t04-fatores-sucessivos.svg`) e 24 cartões em `ENEM::Matematica` |
| **Álgebra Elementar, Equações e Sistemas do 1º Grau** | `t05` | 5 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 1 figura SVG Dark Mode (`t05-quadrado-soma-area.svg`) e 30 cartões em `ENEM::Matematica` |
| **Equação do 2º Grau, Plano Cartesiano e Introdução às Funções** | `t06` | 4 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 3 figuras SVG Dark Mode e 24 cartões em `ENEM::Matematica` |
| **Geometria Plana Básica e Triângulo Retângulo** | `t07` | 5 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 6 figuras SVG Dark Mode e 30 cartões em `ENEM::Matematica` |
| **Leitura de Dados, Tabelas, Gráficos, Médias e Probabilidade Base** | `t08` | 4 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 3 figuras SVG Dark Mode e 24 cartões em `ENEM::Matematica` |
| **Reta Final do Nível 1** *(orientação)* | `tfim` | 1 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): guia de fechamento de 8 min (`l01`), 3 blocos, 2 armadilhas de execução, 3 questões `practice`, 0 cartões Anki |
| **Exame de Progressão — Matemática Nível 1** | `mat-n1-exame` | — | ⏳ Planejado (`exams/progression/n1.json`, 24q / 72 min) |

---

## 5. Grade Detalhada Lição por Lição (`T00` a `TFIM`)

### `t00` — Comece por Aqui *(Orientação · 1 lição · 0 cartões Anki)*

| ID | Lição (Tempo / Pomodoros) | Escopo do Guia e Exercícios de Prática |
| :--- | :--- | :--- |
| `mat-n1-t00-l01` | **Como estudar Matemática no Método Alpha** (~8 min · 1 Pomodoro) | Por que o estudo ativo em texto + papel e caneta supera o consumo passivo · Como funciona a TRI na prova de Matemática (por que errar questão fácil custa caro) · Fluxo das 5 etapas de cada lição (Teoria → 2 Exemplos Resolvidos refeitos à mão → Pegadinhas → Fixação → Questões ENEM) · Ritmo Pomodoro 25/5 e exportação para o baralho `ENEM::Matematica` (teto de 20 cartões novos/dia) · Quando usar o Exame de Progressão `n1` para pular direto ao Nível 2 (`n2`). **3 questões `use: ["practice"]`**, **0 cartões Anki**. |

---

### `t01` — Sistema Decimal, Inteiros, Divisibilidade e Frações *(5 lições · Piloto)*

*Competências ENEM predominantes:* **C1 (H1, H2, H3, H4, H5)** — Construir significados para os números naturais, inteiros e racionais.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n1-t01-l01` | **Sistema decimal, ordens, arredondamento e estimativa rápida** (30 min · 1–2 Pom.) | Valor posicional e decomposição polinomial em potências de $10$ · Leitura numérica de milhares, milhões e bilhões em textos/gráficos ($1{,}45\text{ bilhão} = 1\,450\,000\,000$) · Arredondamento e estimativa por truncamento controlado para eliminar alternativas absurdas | **ENEM:** manchetes econômicas, orçamentos públicos e contagem de algarismos/códigos · **Pegadinhas:** confundir $1{,}4\text{ milhão}$ com $1\,000\,004$ ou errar zeros ao converter `"2,35 milhões"` · **SVG:** `t01-reta-ordens.svg` (escala posicional e localização na reta numérica). |
| `mat-n1-t01-l02` | **Inteiros, hierarquia de operações e divisão euclidiana** (30 min · 1–2 Pom.) | Reta inteira, módulo ($|x|$) e variação líquida ($\Delta = x_{\text{final}} - x_{\text{inicial}}$) · Hierarquia estrita de operações e sinais · Algoritmo da divisão euclidiana ($D = d \cdot q + r$, com $0 \le r < d$) para problemas de ciclos periódicos | **ENEM:** saldos bancários, fusos horários, variações térmicas e posição em ciclos repetitivos (dias da semana, turnos, esteiras de produção) · **Pegadinhas:** confundir $-3^2 = -9$ com $(-3)^2 = +9$; usar o quociente $q$ quando a pergunta pede o resto $r$ do ciclo. |
| `mat-n1-t01-l03` | **Divisibilidade, números primos, MMC e MDC aplicados** (35 min · 2 Pom.) | Critérios rápidos de divisibilidade ($2, 3, 4, 5, 6, 9, 10$) · Decomposição em fatores primos e quantidade de divisores · Regra de decisão **MMC vs. MDC** na modelagem textual do ENEM | **ENEM:** sincronização de eventos periódicos (semáforos, medicamentos, manutenção de frota → MMC) vs. divisão em partes iguais de maior tamanho possível sem sobra (lotes, tábuas, kits → MDC) · **Pegadinhas:** trocar MMC por MDC; esquecer de somar $+1$ ao contar marcos incluindo o instante $t = 0$. |
| `mat-n1-t01-l04` | **Frações I: equivalência, comparação, soma e subtração** (35 min · 2 Pom.) | Fração como parte-todo e ponto na reta racional · Simplificação irredutível e comparação rápida (denominador comum ou produto cruzado) · Soma e subtração com denominadores distintos via MMC | **ENEM:** partilha de orçamentos, ocupação de reservatórios e mistura de frações de tempo/terreno · **Pegadinhas:** somar numeradores e denominadores diretamente ($\frac{a}{b} + \frac{c}{d} \neq \frac{a+c}{b+d}$); comparar frações olhando apenas para o maior denominador · **SVG:** `t01-fracoes-barras.svg` (comparação visual de barras fracionárias). |
| `mat-n1-t01-l05` | **Frações II: produto, divisão, dízimas e "fração do restante"** (40 min · 2 Pom.) | Multiplicação ("de" = produto: $\frac{2}{5}$ de $X$) e divisão pela fração inversa · Frações sucessivas sobre o **restante** · Conversão decimal exato $\leftrightarrow$ fração e fração geratriz de dízimas periódicas simples | **ENEM:** problemas sequenciais (*"gastou $1/3$ do salário e, do restante, investiu $2/5$"*) e razão entre grandezas fracionárias · **Pegadinhas:** calcular a segunda fração sobre o total inicial em vez do restante $(1 - 1/3)$; inverter a fração errada na divisão de frações empilhadas. |

---

### `t02` — Potenciação, Radiciação, Notação Científica e Unidades SI *(5 lições)*

*Competências ENEM predominantes:* **C1 (H1, H3)** e **C3 (H10, H11, H14)** — Grandezas, medidas e escalas numéricas.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n1-t02-l01` | **Potenciação de expoente inteiro e potências de base $10$** (35 min · 2 Pom.) | Produto e quociente de mesma base ($a^m \cdot a^n = a^{m+n}$, $a^m / a^n = a^{m-n}$), potência de potência e potência de produto · Expoente zero ($a^0 = 1$) e expoente inteiro negativo ($a^{-n} = 1/a^n$) · Fatoração em potências para simplificação sem contas gigantes | **ENEM:** armazenamento digital, crescimento por dobras sucessivas e simplificação de expressões numéricas · **Pegadinhas:** achar que $(a + b)^2 = a^2 + b^2$; confundir $2^{-3} = 1/8$ com $-6$ ou $-8$; errar $3^2 \cdot 3^4$ multiplicando expoentes ($3^8$ em vez de $3^6$). |
| `mat-n1-t02-l02` | **Notação científica e ordem de grandeza** (30 min · 1–2 Pom.) | Forma normalizada $a \times 10^n$ com $1 \le |a| < 10$ e $n \in \mathbb{Z}$ · Operações em notação científica (multiplicação, divisão e ajuste de expoente na soma/subtração) · Ordem de grandeza (critério geométrico da mantissa $\sqrt{10} \approx 3{,}16$) | **ENEM:** distâncias astronômicas, carga elementar, diâmetro de vírus/nanopartículas e PIB/consumo energético nacional · **Pegadinhas:** deixar $25 \times 10^6$ sem normalizar para $2{,}5 \times 10^7$ (deslocando o sinal do expoente ao contrário); somar $3 \times 10^5 + 4 \times 10^4$ sem igualar as potências de $10$. |
| `mat-n1-t02-l03` | **Radiciação, expoente fracionário e racionalização essencial** (35 min · 2 Pom.) | Raiz enésima ($\sqrt[n]{a^m} = a^{m/n}$), produto/quociente de radicais de mesmo índice · Extração de fatores ($\sqrt{72} = 6\sqrt{2}$) e aproximações úteis na prova ($\sqrt{2} \approx 1{,}41$, $\sqrt{3} \approx 1{,}73$) · Racionalização de denominadores ($\frac{k}{\sqrt{a}}$ e $\frac{k}{\sqrt{a} \pm \sqrt{b}}$) | **ENEM:** diagonais geométricas, Pitágoras e trigonometria cujas alternativas do INEP vêm sempre racionalizadas e simplificadas · **Pegadinhas:** separar soma dentro da raiz ($\sqrt{a^2 + b^2} \neq a + b$); marcar alternativa errada por não racionalizar $\frac{6}{\sqrt{3}} = 2\sqrt{3}$. |
| `mat-n1-t02-l04` | **Sistema Internacional (SI), prefixos e conversões lineares e de tempo** (35 min · 2 Pom.) | Unidades-base usuais ($\text{m}, \text{kg}, \text{s}$) e tabela de prefixos ($\text{G}=10^9, \text{M}=10^6, \text{k}=10^3, \text{c}=10^{-2}, \text{m}=10^{-3}, \mu=10^{-6}, \text{n}=10^{-9}$) · Conversão de tempo ($\text{h} \leftrightarrow \text{min} \leftrightarrow \text{s}$) e velocidade ($\div 3{,}6$ e $\times 3{,}6$) | **ENEM:** dosagem de fármacos ($\text{mg} \leftrightarrow \mu\text{g}$), geração solar ($\text{MW} \leftrightarrow \text{kW}$) e tempo de viagem · **Pegadinhas:** converter $2{,}4\text{ h}$ como `"2 h e 40 min"` em vez de $2\text{ h } 24\text{ min}$ ($0{,}4 \times 60 = 24$); dividir em vez de multiplicar por $3{,}6$ em $\text{m/s} \to \text{km/h}$. |
| `mat-n1-t02-l05` | **Conversão de área, volume e capacidade ($\text{m}^3 \leftrightarrow \text{L}$)** (35 min · 2 Pom.) | Escada quadrática de área ($1\text{ m}^2 = 10^4\text{ cm}^2$, $1\text{ ha} = 10\,000\text{ m}^2$, $1\text{ km}^2 = 100\text{ ha}$) · Escada cúbica de volume ($1\text{ m}^3 = 10^6\text{ cm}^3$) · Pontes de capacidade ($1\text{ m}^3 = 1\,000\text{ L}$, $1\text{ dm}^3 = 1\text{ L}$, $1\text{ cm}^3 = 1\text{ mL}$) | **ENEM:** caixas-d'água, piscinas, pluviometria ($1\text{ mm de chuva} = 1\text{ L/m}^2$) e irrigação em hectares — presença garantida em quase toda edição · **Pegadinhas:** converter $1\text{ m}^2$ em $100\text{ cm}^2$ ou $1\text{ m}^3$ em $100\text{ L}$ · **SVG:** `t02-cubo-litro.svg` (relação visual $1\text{ m}^3 = 1\,000\text{ dm}^3$). |

---

### `t03` — Razão, Proporção, Regra de Três Simples e Escalas *(4 lições)*

*Competências ENEM predominantes:* **C3 (H10, H11, H12)** e **C4 (H15, H16, H17)** — Variação e interdependência entre grandezas.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n1-t03-l01` | **Razões especiais no ENEM: densidade, velocidade, vazão e rendimento** (35 min · 2 Pom.) | Razão como taxa unitária com análise dimensional das unidades · Densidade ($\rho = m/V$), velocidade média ($v_m = \Delta s/\Delta t$), vazão ($Q = V/\Delta t$), densidade demográfica e custo-benefício ($\text{R\$}/\text{kg}$ ou $\text{km/L}$) | **ENEM:** escolha da embalagem mais econômica no supermercado, tempo de esvaziamento de reservatórios e velocidade média em trechos sucessivos · **Pegadinhas:** calcular velocidade média de ida e volta fazendo média aritmética simples das velocidades em vez de $\Delta s_{\text{total}}/\Delta t_{\text{total}}$. |
| `mat-n1-t03-l02` | **Proporção direta, constante $k$ e divisão diretamente proporcional** (35 min · 2 Pom.) | Propriedade fundamental ($\frac{a}{b} = \frac{c}{d} \iff a \cdot d = b \cdot c$) · Lei linear sem termo fixo ($y = k \cdot x$) e método da constante $k$ para dividir um total em partes diretamente proporcionais ($a_i = k \cdot p_i$) | **ENEM:** rateio societário proporcional ao capital investido, receitas industriais, misturas e dosagens proporcionais à massa corporal · **Pegadinhas:** aplicar proporcionalidade direta quando existe parcela fixa inicial ($b \neq 0$). |
| `mat-n1-t03-l03` | **Grandezas inversamente proporcionais e regra de três simples** (35 min · 2 Pom.) | Produto constante ($y \cdot x = k \iff y = k/x$) · Teste físico de setas antes de montar a equação (direta vs. inversa) · Divisão em partes inversamente proporcionais | **ENEM:** número de máquinas/torneiras vs. tempo de enchimento, velocidade vs. tempo em percurso fixo, engrenagens acopladas ($N_1 \cdot f_1 = N_2 \cdot f_2$) · **Pegadinhas:** multiplicar cruzado automaticamente num problema de grandezas inversas (ex.: *"dobrar operários dobra o tempo"*). |
| `mat-n1-t03-l04` | **Escalas cartográficas e de maquetes: comprimento ($E$), área ($E^2$) e volume ($E^3$)** (40 min · 2 Pom.) | Escala linear $E = \frac{d}{D} = \frac{1}{N}$ · Fator quadrático para áreas ($\frac{A_{\text{mapa}}}{A_{\text{real}}} = \frac{1}{N^2}$) · Fator cúbico para volumes/capacidades de maquetes ($\frac{V_{\text{maquete}}}{V_{\text{real}}} = \frac{1}{N^3}$) | **ENEM:** um dos tópicos **top 3 mais cobrados** da história do ENEM (maquetes de reservatórios e plantas baixas) · **Pegadinhas:** dividir o volume real por $N$ em vez de $N^3$ na maquete · **SVG:** `t03-escala-area-volume.svg` (comparação visual $1\times$, $k^2$ e $k^3$). |

---

### `t04` — Porcentagem e Matemática Financeira Básica *(4 lições)*

*Competências ENEM predominantes:* **C1 (H3, H4)** e **C5 (H21)** — Resolução de situações socioeconômicas.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n1-t04-l01` | **Porcentagem rápida, decomposição mental e participação relativa** (30 min · 1–2 Pom.) | Equivalência fração centesimal $\leftrightarrow$ decimal $\leftrightarrow$ taxa ($25\% = 1/4 = 0{,}25$) · Decomposição mental rápida a partir de $10\%, 5\%, 1\%$ · Taxa de participação relativa ($\frac{\text{parte}}{\text{todo}} \times 100\%$) | **ENEM:** leitura de relatórios econômicos, tributos na nota fiscal e cálculo rápido sem gastar 5 minutos em contas longas · **Pegadinhas:** inverter numerador e denominador ao responder *"A representa quantos % de B?"*. |
| `mat-n1-t04-l02` | **Fatores multiplicativos $(1 \pm i)$ e aumentos/descontos sucessivos** (35 min · 2 Pom.) | Fator de acréscimo $(1 + i)$ e fator de desconto $(1 - i)$ · Produto de fatores acumulados ($V_f = V_0 \cdot f_1 \cdot f_2 \cdots f_n$) · Porcentagem de porcentagem | **ENEM:** promoções acumuladas (*"20% de desconto + 10% no PIX"*), reajustes tarifários anuais e perdas em cadeia logística · **Pegadinhas:** achar que $+20\%$ seguido de $-20\%$ zera a variação ($1{,}20 \times 0{,}80 = 0{,}96 \implies -4\%$); somar descontos sucessivos ($20\% + 10\% \neq 30\%$). |
| `mat-n1-t04-l03` | **Variação percentual relativa, pontos percentuais e reversão de taxa** (35 min · 2 Pom.) | Variação relativa $\Delta\% = \frac{V_{\text{final}} - V_{\text{inicial}}}{V_{\text{inicial}}}$ · Diferença estrita entre **porcentagem ($\%$)** e **pontos percentuais (p.p.)** · Reversão de aumento/desconto (*"após desconto de $20\%$, custou R\$ 160: qual era o preço original?"*) | **ENEM:** pesquisas eleitorais/IBGE (subir de $20\%$ para $25\%$ é alta de $5\text{ p.p.}$, mas aumento relativo de $25\%$) e recuperação de preço após queda · **Pegadinhas:** calcular $20\%$ sobre o valor final já descontado em vez de dividir por $0{,}80$. |
| `mat-n1-t04-l04` | **Juros simples e tomada de decisão financeira no cotidiano** (35 min · 2 Pom.) | Regime de capitalização simples ($J = C \cdot i \cdot t$ e $M = C(1 + i \cdot t)$) · Compatibilização obrigatória entre unidade da taxa $i$ e do tempo $t$ · Comparação objetiva entre desconto à vista vs. pagamento a prazo simples / multas de boleto | **ENEM:** boletos com multa fixa + mora diária linear, desconto à vista vs. aplicação financeira de curto prazo · **Pegadinhas:** aplicar taxa mensal $i$ com tempo $t$ em dias ou anos sem converter; confundir juros $J$ com montante total $M$. |

---

### `t05` — Álgebra Elementar, Equações e Sistemas do 1º Grau *(5 lições)*

*Competências ENEM predominantes:* **C5 (H19, H20, H21, H22)** — Modelagem algébrica de fenômenos e tomada de decisão.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n1-t05-l01` | **Dicionário Português → Álgebra e isolamento literal de fórmulas** (35 min · 2 Pom.) | Tradução de expressões verbais em linguagem algébrica (*dobro da soma* vs. *soma do dobro*, *excede em*, *razão entre*) · Valor numérico de expressões · Técnica universal de isolamento de incógnitas em fórmulas científicas | **ENEM:** questões que exigem expressar uma variável em função de outras sem valores numéricos (muito comum também em Física) · **Pegadinhas:** traduzir *"o dobro de $x$ somado a $5$"* como $2(x+5)$ em vez de $2x + 5$ (ou vice-versa conforme pontuação); passar termo somando como divisor. |
| `mat-n1-t05-l02` | **Produtos notáveis e fatoração como atalho de cálculo** (35 min · 2 Pom.) | Quadrado da soma/diferença $(a \pm b)^2 = a^2 \pm 2ab + b^2$ e produto da soma pela diferença $(a+b)(a-b) = a^2 - b^2$ · Fator comum em evidência, agrupamento e simplificação de frações algébricas (com condição de existência) | **ENEM:** atalho aritmético ($1\,002^2 - 998^2 = 2\,000 \times 4 = 8\,000$), áreas de bordas/calçadas e simplificação de leis algébricas · **Pegadinhas:** cancelar parcelas somadas em fração ($\frac{x + 4}{x} \neq 4$); esquecer o termo central $\pm 2ab$. |
| `mat-n1-t05-l03` | **Equação do 1º grau e modelagem de problemas contextualizados** (35 min · 2 Pom.) | Resolução de $ax + b = 0$ ($a \neq 0$) e equações com denominadores fracionários · Modelagem em 4 passos: definir claramente a incógnita → montar o balanço → resolver → reler o comando da questão | **ENEM:** planos de telefonia/energia com franquia, divisão de contas com desistentes e balanço de massas/preços · **Pegadinhas:** encontrar o valor correto de $x$ e marcar a letra que traz $x$, quando o comando pedia $x + 15$ ou o total $2x$! |
| `mat-n1-t05-l04` | **Sistemas lineares $2 \times 2$: substituição, adição e interpretação** (40 min · 2 Pom.) | Modelagem com duas incógnitas explícitas · Método da adição (eliminação limpa) e método da substituição · Classificação intuitiva (solução única, infinitas soluções ou impossível) | **ENEM:** bilheteria (inteira vs. meia-entrada), embalagens de duas capacidades, ligas metálicas e pontuação com acertos/erros · **Pegadinhas:** esquecer de multiplicar **todos** os termos da equação (inclusive o segundo membro) ao preparar o método da adição. |
| `mat-n1-t05-l05` | **Inequações do 1º grau e problemas de limiar ("a partir de quantos...")** (35 min · 2 Pom.) | Propriedades da desigualdade e inversão do sinal ao multiplicar/dividir por número negativo · Arredondamento inteiro direcionado pelo contexto ($\lceil x \rceil$ vs. $\lfloor x \rfloor$: *"no mínimo quantas unidades para ter lucro?"*) | **ENEM:** comparação entre dois planos tarifários, meta mínima de vendas e capacidade máxima de carga em elevadores/pontes · **Pegadinhas:** não inverter $>$ para $<$ ao dividir por $-a$; arredondar $14{,}2$ unidades para $14$ quando $14$ ainda dá prejuízo (exige $15$). |

---

### `t06` — Equação do 2º Grau, Plano Cartesiano e Introdução às Funções *(4 lições)*

*Competências ENEM predominantes:* **C5 (H19, H20, H21, H22, H23)** — Leitura algébrica e gráfica de relações funcionais.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n1-t06-l01` | **Equação do 2º grau: incompletas, Bhaskara e Soma/Produto** (40 min · 2 Pom.) | Resolução imediata das incompletas ($ax^2 + bx = 0$ por fatoração; $ax^2 + c = 0$) · Fórmula resolutiva e significado do discriminante $\Delta = b^2 - 4ac$ · Relações de Girard ($S = -b/a$ e $P = c/a$) e descarte de raízes fisicamente inválidas | **ENEM:** áreas retangulares com borda/recuo constante ($A = (c - 2x)(L - 2x)$), quedas livres e precificação $(p_0 + kx)(q_0 - mx)$ · **Pegadinhas:** dividir ambos os lados de $x^2 = 5x$ por $x$ perdendo a raiz $x = 0$; aceitar raiz negativa para comprimento ou tempo. |
| `mat-n1-t06-l02` | **Plano cartesiano e leitura qualitativa de gráficos** (30 min · 1–2 Pom.) | Eixos ortogonais, quadrantes e coordenadas $(x, y)$ · Interpretação física de trechos crescentes, decrescentes, constantes (patamares) e inclinação mais íngreme = variação mais rápida | **ENEM:** questões puramente gráficas (nível de água em vasos de formatos diferentes, velocidade de veículo no trânsito, bateria de celular ao longo do dia) · **Pegadinhas:** confundir gráfico da altura pelo tempo com o desenho físico do recipiente · **SVG:** `t06-leitura-grafico-trechos.svg` (curva por trechos com patamar e inclinações diferentes). |
| `mat-n1-t06-l03` | **Conceito de função, notação $f(x)$ e leis a partir de tabelas** (35 min · 2 Pom.) | Definição de relação funcional, domínio, contradomínio e imagem · Cálculo de $f(a)$ e resolução inversa $f(x) = k$ · Reconhecimento da lei algébrica a partir de tabelas de dados experimentais | **ENEM:** tabelas de tarifas progressivas, conversão entre escalas termométricas/lineares e identificação da expressão algébrica que modela os dados · **Pegadinhas:** trocar imagem ($y$) por elemento do domínio ($x$) na leitura do gráfico · **SVG:** `t06-dominio-imagem-grafico.svg`. |
| `mat-n1-t06-l04` | **Introdução à função afim ($f(x) = ax + b$): taxa $a$ e valor inicial $b$** (40 min · 2 Pom.) | Significado concreto de $b = f(0)$ (custo fixo / valor inicial) e de $a = \frac{\Delta y}{\Delta x}$ (taxa de variação constante por unidade) · Obtenção rápida da equação da reta por dois pontos do gráfico · Raiz da função ($f(x) = 0$) | **ENEM:** depreciação linear de equipamentos, consumo de combustível no tanque, planos com assinatura + variável e interpolação linear entre 2 anos de um gráfico do IBGE · **Pegadinhas:** calcular $a = y/x$ num ponto isolado esquecendo de descontar $b$ ($\frac{y_2 - y_1}{x_2 - x_1}$) · **SVG:** `t06-funcao-afim-taxa.svg`. |

---

### `t07` — Geometria Plana Básica e Triângulo Retângulo *(5 lições)*

*Competências ENEM predominantes:* **C2 (H7, H8, H9)** e **C3 (H14)** — Formas geométricas, comprimentos, áreas e relações métricas.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n1-t07-l01` | **Ângulos, retas paralelas e polígonos regulares básicos** (35 min · 2 Pom.) | Ângulos complementares ($90^\circ$), suplementares ($180^\circ$) e opostos pelo vértice · Retas paralelas cortadas por transversal (correspondentes, alternos internos e colaterais) · Soma dos ângulos internos de um polígono $S_i = (n-2)\cdot 180^\circ$ e ângulo externo $360^\circ/n$ | **ENEM:** ladrilhamento/mosaicos urbanos, rotas com giros angulares em mapas e marcenaria · **Pegadinhas:** confundir o ângulo de giro externo de um trajeto com o ângulo interno do polígono · **SVG:** `t07-paralelas-transversal.svg` + `t07-giro-externo.svg`. |
| `mat-n1-t07-l02` | **Triângulos: existência, ângulos, pontos notáveis essenciais e área** (35 min · 2 Pom.) | Desigualdade triangular ($|b - c| < a < b + c$) e soma interna $180^\circ$ (teorema do ângulo externo) · Classificação por lados e ângulos; propriedades vitais do triângulo isósceles e do equilátero · Área fundamental $A = \frac{b \cdot h}{2}$ | **ENEM:** posicionamento equidistante de antenas/hospitais, estruturas treliçadas e fechamento de terrenos triangulares · **Pegadinhas:** usar um lado inclinado como se fosse a altura $h$ num triângulo não retângulo · **SVG:** `t07-triangulo-altura.svg`. |
| `mat-n1-t07-l03` | **Teorema de Tales e semelhança de triângulos** (35 min · 2 Pom.) | Feixe de paralelas (Tales) · Casos de semelhança (AA, LAL, LLL) e montagem segura da proporção olhando os lados opostos aos mesmos ângulos · Razão entre perímetros ($k$) vs. razão entre áreas ($k^2$) | **ENEM:** cálculo da altura de prédios/postes por sombras, rampas intermediárias e secções paralelas à base · **Pegadinhas:** comparar o segmento inferior de um lado com o lado inteiro do triângulo grande ($x / (x+a)$ vs. $x / a$) · **SVG:** `t07-semelhanca-sombra.svg`. |
| `mat-n1-t07-l04` | **Perímetros e áreas de quadriláteros, círculo e figuras compostas** (40 min · 2 Pom.) | Retângulo, quadrado, paralelogramo, trapézio ($\frac{(B+b)h}{2}$) e losango ($\frac{D \cdot d}{2}$) · Comprimento da circunferência ($C = 2\pi R$), área do círculo ($A = \pi R^2$), coroa e setor circular ($\frac{\alpha}{360^\circ}\pi R^2$) · Estratégia de soma e subtração de áreas | **ENEM:** orçamento de pisos/gramados, irrigação por pivô central circular, pizzas/rodas e praças com canteiros recortados · **Pegadinhas:** usar o **diâmetro** no lugar do **raio** em $\pi R^2$ (erro campeão que gera alternativa $4\times$ maior!) · **SVG:** `t07-areas-compostas-setor.svg`. |
| `mat-n1-t07-l05` | **Teorema de Pitágoras e trigonometria no triângulo retângulo** (40 min · 2 Pom.) | Pitágoras ($a^2 = b^2 + c^2$), ternos clássicos ($3\text{-}4\text{-}5$, $5\text{-}12\text{-}13$, $8\text{-}15\text{-}17$), diagonal do quadrado ($L\sqrt{2}$) e altura/área do equilátero ($\frac{L\sqrt{3}}{2}$, $\frac{L^2\sqrt{3}}{4}$) · Razões $\operatorname{sen}, \cos, \operatorname{tg}$ e tabela notável ($30^\circ, 45^\circ, 60^\circ$) | **ENEM:** rampas de acessibilidade NBR 9050, escadas apoiadas em muros, cabos de sustentação e topografia básica · **Pegadinhas:** aplicar Pitágoras tratando o maior lado dado como cateto sem checar quem está oposto a $90^\circ$; trocar $\operatorname{sen}$ por $\operatorname{tg}$ em rampas · **SVG:** `t07-triangulo-retangulo-rampa.svg`. |

---

### `t08` — Leitura de Dados, Tabelas, Gráficos, Médias e Probabilidade Base *(4 lições)*

*Competências ENEM predominantes:* **C6 (H24, H25, H26)** e **C7 (H27, H28, H29, H30)** — Estatística descritiva e tomada de decisão sob incerteza.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n1-t08-l01` | **Leitura analítica de tabelas e gráficos (barras, linhas e setores)** (30 min · 1–2 Pom.) | Anatomia de gráficos do INEP: título, unidade do eixo (ex.: *"em milhões de toneladas"*), legenda e curvas duplas · Conversão ângulo $\leftrightarrow$ porcentagem no gráfico de setores ($\frac{\alpha}{360^\circ} = p\%$) · Variação absoluta vs. variação relativa entre períodos | **ENEM:** 4 a 6 questões garantidas em toda prova exigindo extração cirúrgica de dados e cruzamento de duas colunas/curvas · **Pegadinhas:** eixo vertical truncado (que começa em $80$ e faz $84$ parecer o dobro de $82$); ignorar o multiplicador `"(\times 1\,000)"` no cabeçalho · **SVG:** `t08-grafico-linhas-duplo.svg` + `t08-setores-angulo.svg`. |
| `mat-n1-t08-l02` | **Média aritmética simples e média aritmética ponderada** (35 min · 2 Pom.) | Média simples $\bar{x} = \frac{\sum x_i}{n}$ e soma total $\sum x_i = n \cdot \bar{x}$ · Média ponderada por pesos ou frequências $\bar{x}_p = \frac{\sum p_i x_i}{\sum p_i}$ · Problemas inversos (*"qual nota mínima preciso tirar na última avaliação?"*) | **ENEM:** aprovação em processos seletivos com pesos por área, preço médio por lote comprado e impacto da entrada/saída de um indivíduo na média do grupo · **Pegadinhas:** dividir a soma ponderada pela quantidade de linhas da tabela em vez da **soma dos pesos/frequências** ($\sum p_i$). |
| `mat-n1-t08-l03` | **Moda e mediana em listas e tabelas de frequência** (35 min · 2 Pom.) | Moda (valor de maior frequência; amodal/bimodal) · Mediana: **ordenação obrigatória** do rol + posição central para $n$ ímpar ($x_{(n+1)/2}$) e média dos dois centrais para $n$ par · Como localizar a mediana direto na coluna de frequência acumulada sem escrever centenas de números | **ENEM:** um dos itens de **maior retorno TRI** da prova inteira (quase todo ano cai 1 ou 2 questões de mediana!) · **Pegadinhas:** pegar o termo do meio **sem ordenar a lista primeiro** (armadilha nº 1 do INEP!); tomar a média das frequências em vez dos valores da variável · **SVG:** `t08-histograma-frequencia.svg`. |
| `mat-n1-t08-l04` | **Probabilidade intuitiva e tabelas de dupla entrada** (35 min · 2 Pom.) | Espaço amostral equiprovável $\Omega$, evento $E$ e razão de Laplace $P(E) = \frac{n(E)}{n(\Omega)}$ (em fração irredutível, decimal e $\%$) ·Evento complementar $P(\bar{E}) = 1 - P(E)$ · Recorte direto de espaço amostral em tabelas de contingência $2 \times 2$ (*"escolhido entre os que praticam esporte..."*) | **ENEM:** sorteios em urnas, pesquisas socioeconômicas cruzadas em tabela e testes diagnósticos simples · **Pegadinhas:** usar o total geral da tabela no denominador quando o enunciado já restringiu o grupo (*"sabendo que foi sorteada uma mulher..."*) — ponte intuitiva para probabilidade condicional do N2. |

---

### `tfim` — Reta Final do Nível 1 *(Orientação · 1 lição · 0 cartões Anki)*

| ID | Lição (Tempo / Pomodoros) | Escopo do Guia e Exercícios de Prática |
| :--- | :--- | :--- |
| `mat-n1-tfim-l01` | **Checklist do Nível 1 e Estratégia para o Exame de Progressão** (~8 min · 1 Pomodoro) | Mapa consolidado das 8 ferramentas dominadas no Nível 1 · Como gerir os **72 minutos** das **24 questões** do Exame de Progressão `mat-n1-exame` (técnica das 2 passadas: garantir 100% das fáceis nos primeiros 30 min para blindar a trava de 80% no estrato `facil`, depois atacar médias e difíceis) · Revisão pré-prova pelo filtro de tags `enem::matematica::n1::*` no Anki · O que aguarda no **Nível 2 (`n2`)** e como este alicerce já habilita iniciar Física N1 e Química N1. **3 questões `use: ["practice"]`**, **0 cartões Anki**. |

---

## 6. Regras Estritas de Produção para o Piloto (`T00 + T01`)

Escopo do **Marco Piloto (`T00 + T01`)** do Nível 1 (`n1`):

1. **Arquivos do Piloto:**
   - `content/enem/manifest.json` (atualizando `matematica` para `status: "published"` com `subjectPath: "matematica/subject.json"`);
   - `content/enem/matematica/subject.json` (com os 3 Níveis simétricos `n1`, `n2`, `n3`, todos os Tópicos do N1 cadastrados com título/resumo, e `lessons` preenchido apenas para `t00` e `t01` — regra `"Em breve" real`);
   - `content/enem/matematica/levels/n1/t00/l01.json` (1 guia de orientação);
   - `content/enem/matematica/levels/n1/t01/l01.json` a `l05.json` (5 lições de estudo completas);
   - `content/enem/matematica/figures/t01-reta-ordens.svg` e `t01-fracoes-barras.svg` (SVGs vetoriais `≤ 5 KB`, compatíveis com Dark Mode).
2. **Critério de Aceite Técnico do Piloto:**
   - `npm run validate:enem` (`tsx tools/validate-enem.ts --strict --subject matematica`) passando com **0 erros e 0 avisos** nas 8 camadas bloqueantes;
   - No `t01`: mínimo de **35 questões inéditas** somando `fixationExercises` + `enemQuestions` (das quais ≥ 25 com `use: ["practice", "quiz"]`, garantindo banco ≥ 2,5× para o Desafio de 10 questões e balanceamento equilibrado entre `A`, `B`, `C`, `D` e `E`), **10 exemplos resolvidos passo a passo**, **10+ pegadinhas reais do INEP** e **25 a 35 cartões atômicos** para `ENEM::Matematica`.
