# Grade Curricular — Matemática · Nível 2 (`n2`) — Plano Base

> **Status:** **v1.0 — 100% Concluído e Validado (38/38 lições · `t00`–`tfim`, `--strict` 0 erros, 0 avisos em 13/12/2026)** (Nível 1 `n1` concluído com 38/38 lições no commit `31c6676`).
> **Arquitetura de referência:** `docs/ARQUITETURA-ENEM.md` v1.0 · **Schema e Validador:** `docs/schemas/enem-pack.ts` + `tools/validate-enem.ts --strict`.
> **Hierarquia e Terminologia Canônica:** **Método Alpha (Plano Base) → Matemática e suas Tecnologias → Matemática → Nível 2 (`n2`) → Tópico → Lição** (zero `"curso"`, `"aula"`, `"série"` fora da allowlist científica ou linguagem escolar).

---

## 1. Papel Estratégico do Nível 2 na TRI e na Onda 2 (Ciências da Natureza)

1. **Núcleo central de alta incidência estatística do ENEM:**
   - Cerca de **70% a 75% das questões recorrentes** da prova de Matemática apoiam-se diretamente nos 8 pilares deste Nível (proporcionalidade multivariada, capitalização composta, otimização quadrática, exponenciais/logaritmos, progressões, geometria espacial, trigonometria geral, combinatória, probabilidade composta e dispersão).
   - Dominar o `n2` sobre a fundação blindada do `n1` consolida os estratos `facil` e `medio` e destrava os primeiros itens `dificil` da TRI, elevando a faixa de nota do patamar ~700 para **800–860+ pontos**.
2. **Acoplamento direto com Física e Química (Níveis 2 e 3):**

| Tópico de Matemática N2 | O que destrava diretamente em Ciências da Natureza |
| :--- | :--- |
| **T01** Regra de Três Composta e Juros Compostos | Relações multivariadas em gases ideais ($PV = nRT$), hidrodinâmica, potência/energia e fatores multiplicativos exponenciais |
| **T02** Funções Afim e Quadrática Aprofundadas | Trajetórias parabólicas (lançamento oblíquo/horizontal), potência máxima transferida em circuitos e análise de sinal de grandezas físicas |
| **T03** Exponencial e Logaritmos Aplicados | Meia-vida radioativa, cinética de 1ª ordem, escala de $\text{pH} = -\log[\text{H}^+]$, nível sonoro em decibéis ($\beta = 10\log(I/I_0)$) e magnitude Richter |
| **T04** PA, PG e Padrões | Sequências de colisões/decaimentos, amplificação em cascata e soma de ciclos periódicos |
| **T05** Geometria Espacial Completa | Cálculo de volume/capacidade em calorimetria, empuxo (princípio de Arquimedes), dilatação volumétrica e geometria molecular/cristalina |
| **T06** Trigonometria Ampliada (Radianos, Senos e Cossenos) | Soma vetorial pela regra do paralelogramo ($R^2 = A^2 + B^2 + 2AB\cos\theta$), movimento circular uniforme ($\omega = \Delta\theta/\Delta t$) e triangulação óptica |
| **T07–T08** Combinatória, Probabilidade Composta e Dispersão | Genética (2ª Lei de Mendel, heredogramas, probabilidade condicional), controle de qualidade e leitura de desvios experimentais |

---

## 2. Números Planejados do Nível 2 (`n2`)

| Dimensão | Planejado (`n2`) | Regra de Engenharia / Validador (`--strict`) |
| :--- | :--- | :--- |
| **Tópicos** | **8 de estudo** (`t01`–`t08`) + **2 guias de orientação** (`t00` e `tfim`) = **10** | Guias sem Desafio e com 0 cartões Anki; Tópicos de estudo com Desafio obrigatório (10q, ≥ 70%) |
| **Lições** | **36 de estudo** + **2 de orientação** = **38 lições** | Estudo: 35–45 min (2 Pomodoros) · Orientação: 8 min (1 Pomodoro) · Total: **1.391 min** (~23,2 h) |
| **Blocos Teóricos** | **114 blocos** (3 blocos nucleares por lição) | Teto estrito de **máx. 4 blocos** por lição de estudo |
| **Exemplos Resolvidos** | **72 exemplos dissecados** (2 por lição de estudo) | Ex. 1: aplicação estruturante direta · Ex. 2: situação-problema contextualizada padrão ENEM |
| **Pegadinhas do ENEM** | **76 armadilhas mapeadas** (2 por lição) | Foco nos distratores reais do INEP |
| **Questões nas Lições** | **150 fixação** + **180 ENEM** = **330 questões** inéditas `A`–`E` | Banco `quiz` por tópico: **30** (4 lições), **35** (5 lições) e **40** (6 lições) = **260 `quiz`** com **52A/52B/52C/52D/52E (20,0% exatos)** |
| **Figuras SVG** | **18 SVGs vetoriais** com prefixo `n2-tXX-*.svg` | `≤ 5 KB` no `--strict`, `viewBox` + `alt ≥ 15` chars, Dark Mode (`currentColor` / `var(--fig-accent)`), zero PNG/JPG |
| **Cartões Anki** | **216 cartões atômicos** (`6` por lição de estudo) | Baralho único `ENEM::Matematica`; `front ≤ 160` chars, `back ≤ 280` chars, `≤ 3` linhas; **0 duplicatas** contra os 216 do `n1` |
| **Avaliações do Nível** | **8 Desafios de Tópico** + **Exame `mat-n2-exame`** (frente dedicada futura) | Exame futuro: 24q / 72 min sorteadas de banco dedicado (75q: 30 `facil`, 30 `medio`, 15 `dificil`; 15 por letra); corte 70% + 80% `facil` |

---

## 3. Corte Cirúrgico de Fronteira (`n1` vs. `n2` vs. `n3`)

- **Já consolidado no Nível 1 (`n1` — não repetir):** regra de três simples, escalas, porcentagem básica e juros simples, equações/sistemas/inequações do 1º grau, equação do 2º grau básica, leitura de gráficos, função afim introdutória, geometria plana clássica, Pitágoras/trigonometria no triângulo retângulo, média/moda/mediana e probabilidade equiprovável de 1 estágio.
- **Entra no Nível 2 (`n2`):** regra de três composta, juros compostos, taxas equivalentes/reais e valor presente (SAC vs. Price intuitivo); função afim aprofundada e função quadrática completa; exponencial e logaritmos aplicados (meia-vida, Richter, decibéis, pH); PA, PG e soma dos infinitos termos da PG ($|q|<1$, sem usar o termo proibido `"série geométrica"`); geometria espacial dos sólidos clássicos (projeções, Euler, prismas, cilindros, pirâmides, cones e esferas); radianos, ciclo na 1ª volta, Lei dos Senos e dos Cossenos; combinatória (PFC, permutações, arranjos, combinações, complementar); probabilidade da união, condicional, independência, combinatória/geométrica e medidas de dispersão (variância e desvio-padrão).
- **Reservado exclusivamente para o Nível 3 (`n3`):** funções compostas, inversas, por partes complexas e modulares (`t01`); funções trigonométricas periódicas $A + B\operatorname{sen}(\omega t + \varphi)$ (`t02`); Geometria Analítica completa (`t03`); troncos de pirâmide/cone, semelhança 3D, sólidos inscritos/circunscritos e caminhos mínimos sobre superfícies (`t04`); matrizes aplicadas e sistemas $3 \times 3$ (`t05`); inclusão-exclusão com 3 conjuntos, soluções inteiras, caminhos em malha com obstáculos, distribuição binomial e árvores multiestágio (`t06`).

---

## 4. Cronograma de Entregas e Status de Produção

**Entregas aprovadas (5 fases):** Piloto (`GRADE-MAT-N2.md` + `T00 + T01`) → Lote 1 (`T02 + T03`) → Lote 2 (`T04 + T05`) → Lote 3 (`T06 + T07`) → Fechamento (`T08 + tfim`).

| Tópico | ID | Lições | Status |
| :--- | :---: | :---: | :--- |
| **Comece por Aqui — Nível 2** *(orientação)* | `t00` | 1 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): guia de 8 min (`l01`), 3 blocos, 2 armadilhas gerais, 3 questões `practice`, 0 cartões Anki |
| **Regra de Três Composta e Juros Compostos** | `t01` | 4 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 1 figura SVG Dark Mode (`n2-t01-juros-simples-compostos.svg`) e 24 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Funções Afim e Quadrática Aprofundadas** | `t02` | 5 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 3 figuras SVG Dark Mode e 30 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Função Exponencial e Logaritmos Aplicados** | `t03` | 5 | ✅ **Pronto e validado** (08/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 2 figuras SVG Dark Mode e 30 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Progressões Aritméticas, Geométricas e Padrões** | `t04` | 4 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 1 figura SVG Dark Mode (`n2-t04-pg-infinita-area.svg`) e 24 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Geometria Espacial: Poliedros, Prismas, Cilindros, Pirâmides, Cones e Esferas** | `t05` | 6 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 6 lições (`l01`–`l06`), 18 blocos teóricos, 12 exemplos resolvidos, 12 pegadinhas ENEM, 54 questões `A`–`E` (24 de fixação + 30 formato ENEM; 40 no banco `quiz` com gabarito exato 8A/8B/8C/8D/8E), 6 figuras SVG Dark Mode (`n2-t05-*.svg`) e 36 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Trigonometria Ampliada: Radianos, Lei dos Senos e dos Cossenos** | `t06` | 4 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 3 figuras SVG Dark Mode (`n2-t06-*.svg`) e 24 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Análise Combinatória: Princípio Multiplicativo, Permutações, Arranjos e Combinações** | `t07` | 4 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 1 figura SVG Dark Mode (`n2-t07-arvore-decisao-combinatoria.svg`) e 24 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Probabilidade Composta e Medidas de Dispersão** | `t08` | 4 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 1 figura SVG Dark Mode (`n2-t08-dispersao-regularidade.svg`) e 24 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Reta Final do Nível 2** *(orientação)* | `tfim` | 1 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): guia de 8 min (`l01`), 3 blocos, 2 armadilhas gerais, 3 questões `practice`, 0 cartões Anki |
| **Exame de Progressão — Matemática Nível 2** | `mat-n2-exame` | — | ⏳ Frente dedicada pós-lições (`exams/progression/n2.json`, 24q / 72 min) |

---

## 5. Grade Detalhada Lição por Lição (`T00` a `TFIM`)

### `t00` — Comece por Aqui — Nível 2 *(Orientação · 1 lição · 0 cartões Anki)*

| ID | Lição (Tempo / Pomodoros) | Escopo do Guia e Exercícios de Prática |
| :--- | :--- | :--- |
| `mat-n2-t00-l01` | **Como dominar o núcleo central do ENEM no Nível 2** (8 min · 1 Pom.) | Transição estratégica do Nível 1 para os itens Médios/Difíceis da TRI · Mapa de incidência dos 8 pilares do `n2` · Disciplina de manutenção dos cartões do N1 somados às tags `enem::matematica::n2::*` no baralho `ENEM::Matematica` · Critérios futuros do `mat-n2-exame`. **3 questões `use: ["practice"]`**, **0 cartões Anki**. |

---

### `t01` — Regra de Três Composta e Juros Compostos *(4 lições · Piloto N2)*

*Competências ENEM predominantes:* **C1 (H3, H4)**, **C3 (H11, H12)**, **C4 (H15, H16, H17)** e **C5 (H21)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n2-t01-l01` | **Regra de três composta: análise causal com 3 ou mais grandezas** (35 min · 2 Pom.) | Isolamento da razão da incógnita e comparação par a par (direta vs. inversa) · Método do processo/produto ($\frac{\text{esforço}}{\text{produção}} = \text{constante}$) · Incorporação de eficiência relativa | **ENEM:** frotas, máquinas, jornadas de trabalho, equipes de obras e consumo de insumos · **Pegadinhas:** inverter todas as colunas em bloco sem testar uma a uma com a incógnita; confundir número de dias com horas por dia. |
| `mat-n2-t01-l02` | **Juros compostos: capitalização exponencial e contraste com juros simples** (40 min · 2 Pom.) | Lei de capitalização composta $M = C(1 + i)^t$ e juros acumulados $J = M - C$ · Contraste visual e numérico entre crescimento linear (simples) e exponencial (composto) | **ENEM:** investimentos, dívidas no cartão, crescimento acumulado em cascata e comparação de aplicações · **Pegadinhas:** somar a taxa $i \cdot t$ em vez de elevar $(1 + i)^t$; confundir montante $M$ com juros puros $J$ · **SVG:** `n2-t01-juros-simples-compostos.svg`. |
| `mat-n2-t01-l03` | **Taxas equivalentes, taxa nominal vs. efetiva e taxa real (inflação)** (40 min · 2 Pom.) | Equivalência composta $(1 + i_{\text{maior}}) = (1 + i_{\text{menor}})^k$ · Equação de Fisher para ganho real acima da inflação $(1 + r) = \frac{1 + i}{1 + \pi}$ · Taxa nominal capitalizada mensalmente | **ENEM:** rendimento líquido real acima do IPCA, conversão de taxa mensal para bimestral/anual em contratos · **Pegadinhas:** subtrair diretamente a inflação ($10\% - 6\% = 4\%$ em vez de $1{,}10/1{,}06 - 1$) ou multiplicar $2\% \times 12 = 24\%$ em capitalização composta. |
| `mat-n2-t01-l04` | **Valor presente, equivalência de capitais e comparação de financiamentos** (35 min · 2 Pom.) | Desconto composto e valor presente $VP = \frac{VF}{(1 + i)^t}$ · Comparação rigorosa entre pagamento à vista vs. parcelado na mesma data focal · Contraste intuitivo entre SAC (amortização constante, parcelas decrescentes) e Price (parcelas fixas) | **ENEM:** decidir entre desconto à vista ou aplicar o dinheiro no CDI pagando parcelas futuras; análise de tabelas de financiamento imobiliário · **Pegadinhas:** somar parcelas em datas diferentes sem trazê-las à data zero ($t = 0$). |

---

### `t02` — Funções Afim e Quadrática Aprofundadas *(5 lições · Lote 1)*

*Competências ENEM predominantes:* **C5 (H19, H20, H21, H22, H23)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n2-t02-l01` | **Função afim aprofundada: estudo do sinal, interseção múltipla e inequações** (35 min · 2 Pom.) | Comparação simultânea de 3 planos tarifários por faixas do domínio · Ponto de equilíbrio (lucro zero) · Sistemas de inequações do 1º grau e inequação-produto/quociente básica | **ENEM:** escolha do melhor plano conforme faixa de consumo e viabilidade operacional · **Pegadinhas:** esquecer restrição de denominador nulo em inequação-quociente. |
| `mat-n2-t02-l02` | **Função quadrática: concavidade, coeficientes $(a, b, c)$, forma fatorada e canônica** (40 min · 2 Pom.) | Papel geométrico de $a$ (concavidade), $b$ (inclinação em $x = 0$) e $c = f(0)$ · Reconstrução imediata da parábola pela forma fatorada $a(x - x_1)(x - x_2)$ e canônica $a(x - x_v)^2 + y_v$ | **ENEM:** pontes parabólicas, arcos arquitetônicos e obtenção da lei a partir de 3 pontos ou vértice + ponto · **Pegadinhas:** achar que $b > 0$ significa vértice à direita do eixo $y$ sem olhar o sinal de $a$ · **SVG:** `n2-t02-parabola-elementos.svg`. |
| `mat-n2-t02-l03` | **Vértice da parábola ($x_v, y_v$), imagem e problemas de máximo e mínimo** (40 min · 2 Pom.) | Coordenadas do vértice $x_v = -\frac{b}{2a} = \frac{x_1+x_2}{2}$ e $y_v = -\frac{\Delta}{4a} = f(x_v)$ · Conjunto imagem ($y \ge y_v$ ou $y \le y_v$) · Otimização de receita, lucro e área cercada | **ENEM:** um dos tópicos **top 5 do ENEM** (preço que maximiza receita, altura máxima, área máxima de cerca contra muro) · **Pegadinhas:** marcar $x_v$ quando o comando pede $y_v$ (ou vice-versa!) · **SVG:** `n2-t02-vertice-otimizacao.svg`. |
| `mat-n2-t02-l04` | **Estudo do sinal da parábola e inequações do 2º grau** (35 min · 2 Pom.) | Sinal de $f(x) = ax^2 + bx + c$ conforme $\Delta > 0, = 0, < 0$ e sinal de $a$ · Resolução gráfica rápida de $ax^2 + bx + c > 0$ ou $\le 0$ | **ENEM:** faixa de produção com lucro positivo, intervalo de tempo acima de certa altura · **Pegadinhas:** inverter os intervalos "entre raízes" e "fora das raízes" quando $a < 0$ · **SVG:** `n2-t02-sinal-parabola.svg`. |
| `mat-n2-t02-l05` | **Modelagem integrada: interseção reta–parábola e otimização discreta** (40 min · 2 Pom.) | Cruzamento de função receita quadrática com custo linear ($R(x) = C(x)$ e $L(x) = R(x) - C(x)$) · Otimização em domínio inteiro discreto (quando $x_v \notin \mathbb{Z}$, testar os inteiros adjacentes) | **ENEM:** problemas de preço inteiro, número inteiro de lotes ou encontro de trajetórias · **Pegadinhas:** confundir receita máxima com lucro máximo (descontar o custo linear desloca $x_v$!). |

---

### `t03` — Função Exponencial e Logaritmos Aplicados *(5 lições · Lote 1)*

*Competências ENEM predominantes:* **C1 (H3)**, **C4 (H16, H17)** e **C5 (H19, H20, H21, H22)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n2-t03-l01` | **Função exponencial: gráfico, assíntota e equações exponenciais por mesma base** (40 min · 2 Pom.) | $f(x) = k \cdot a^x$ ($a > 0, a \neq 1$): crescente ($a > 1$) vs. decrescente ($0 < a < 1$), corte $(0, k)$ e assíntota $y = 0$ · Equações por redução à mesma base e por substituição $u = a^x$ | **ENEM:** leitura de curvas exponenciais e resolução de equações com potências · **Pegadinhas:** aceitar solução negativa $u < 0$ ao desfazer $a^x = u$ · **SVG:** `n2-t03-curva-exponencial.svg`. |
| `mat-n2-t03-l02` | **Modelos exponenciais no ENEM: meia-vida, crescimento populacional e resfriamento** (40 min · 2 Pom.) | Leis parametrizadas por período característico: $N(t) = N_0 \cdot 2^{t/T}$ e $M(t) = M_0 \cdot (1/2)^{t/t_{1/2}}$ · Modelos com assíntota deslocada $T(t) = T_{\text{amb}} + \Delta T \cdot a^{-kt}$ | **ENEM:** carbono-14, fármacos na corrente sanguínea, proliferação bacteriana e lei de resfriamento de Newton · **Pegadinhas:** usar multiplicação linear pelo número de meias-vidas em vez de potência $(1/2)^n$. |
| `mat-n2-t03-l03` | **Definição de logaritmo, condições de existência e função logarítmica** (35 min · 2 Pom.) | $\log_b a = c \iff b^c = a$ ($a > 0, b > 0, b \neq 1$) · Consequências imediatas ($\log_b 1 = 0$, $\log_b b = 1$, $b^{\log_b a} = a$) · Gráfico de $\log_b x$ simétrico a $b^x$ | **ENEM:** interpretação de curvas logarítmicas (crescimento desacelerado) e domínio de existência · **Pegadinhas:** aceitar logaritmando zero ou negativo em equações logarítmicas · **SVG:** `n2-t03-exponencial-log-simetria.svg`. |
| `mat-n2-t03-l04` | **Propriedades operatórias dos logaritmos e mudança de base** (40 min · 2 Pom.) | $\log_b(xy) = \log_b x + \log_b y$, $\log_b(x/y) = \log_b x - \log_b y$, $\log_b(x^k) = k\log_b x$ e $\log_b a = \frac{\log a}{\log b}$ · Atalho obrigatório $\log 5 = 1 - \log 2$ | **ENEM:** manipulações com dados de apoio ($\log 2 \approx 0{,}30$, $\log 3 \approx 0{,}48$) · **Pegadinhas:** distribuir $\log$ na soma ($\log(x + y) \neq \log x + \log y$) ou fazer $\frac{\log x}{\log y} = \log(x - y)$. |
| `mat-n2-t03-l05` | **Escalas logarítmicas (Richter, decibéis e pH) e equações exponenciais com log** (40 min · 2 Pom.) | Comparação de níveis em escalas logarítmicas ($\Delta M = \log(E_2/E_1)$, $\Delta\beta = 10\log(I_2/I_1)$, $\text{pH} = -\log[\text{H}^+]$) · Isolamento do tempo $t$ em $(1 + i)^t = k$ aplicando $\log$ | **ENEM:** presença quase certa — terremotos, poluição sonora, acidez química e tempo de dobra de capital · **Pegadinhas:** achar que magnitude $7$ libera $7/5$ da energia da magnitude $5$ (na verdade é fator exponencial de potência de $10$!). |

---

### `t04` — Progressões Aritméticas, Geométricas e Padrões *(4 lições · Lote 2)*

*Competências ENEM predominantes:* **C1 (H2, H3)** e **C5 (H19, H21)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n2-t04-l01` | **Sequências, padrões figurados e Progressão Aritmética (PA): termo geral** (35 min · 2 Pom.) | Termo geral $a_n = a_1 + (n - 1)r$ e forma relativa $a_n = a_k + (n - k)r$ · Termo médio $a_k = \frac{a_{k-1} + a_{k+1}}{2}$ · Padrões figurados (palitos, azulejos, assentos) | **ENEM:** leitura de leis de recorrência e contagem de figuras em etapas · **Pegadinhas:** multiplicar por $n$ em vez de $(n - 1)$ ao pular de $a_1$ até $a_n$. |
| `mat-n2-t04-l02` | **Soma dos $n$ primeiros termos da PA e acumulação linear** (35 min · 2 Pom.) | Soma de Gauss $S_n = \frac{(a_1 + a_n)\cdot n}{2}$ · Determinação de $n$ dado $S_n$ | **ENEM:** empilhamento de tubos/latas, metas crescentes de treino/vendas e soma de parcelas no SAC · **Pegadinhas:** usar $a_n$ como se fosse o total acumulado $S_n$ (ou vice-versa). |
| `mat-n2-t04-l03` | **Progressão Geométrica (PG): termo geral, classificação e aplicações** (40 min · 2 Pom.) | Termo geral $a_n = a_1 \cdot q^{n-1}$ e forma relativa $a_n = a_k \cdot q^{n-k}$ · Termo médio $a_k^2 = a_{k-1}\cdot a_{k+1}$ · Classificação (crescente, decrescente, alternada, constante) | **ENEM:** reajustes percentuais sucessivos periódicos, árvores binárias e amplificação discreta · **Pegadinhas:** errar o expoente $(n - 1)$ usando $q^n$ para o $n$-ésimo termo. |
| `mat-n2-t04-l04` | **Soma finita e soma dos infinitos termos de uma PG ($|q| < 1$)** (40 min · 2 Pom.) | Soma finita $S_n = a_1 \frac{q^n - 1}{q - 1}$ ($q \neq 1$) · Soma dos infinitos termos para $|q| < 1$: $S_\infty = \frac{a_1}{1 - q}$ *(sem usar o termo proibido `"série geométrica"`)* | **ENEM:** fractais geométricos (quadrados/triângulos inscritos), distância total de bola quicando e dosagens periódicas em regime estacionário · **Pegadinhas:** aplicar $S_\infty$ quando $|q| \ge 1$ ou esquecer de contar ida e volta nos rebotes · **SVG:** `n2-t04-pg-infinita-area.svg`. |

---

### `t05` — Geometria Espacial: Poliedros, Prismas, Cilindros, Pirâmides, Cones e Esferas *(6 lições · Lote 2)*

*Competências ENEM predominantes:* **C2 (H7, H8, H9)** e **C3 (H11, H14)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n2-t05-l01` | **Vistas, projeções ortogonais e planificações de sólidos** (35 min · 2 Pom.) | Projeção ortogonal em planos frontal, lateral e horizontal (planta baixa) · Regras de conservação/deformação de arestas e trajetórias 3D projetadas · Planificações válidas de cubos, prismas, pirâmides, cilindros e cones | **ENEM:** tema mais frequente de visualização espacial na história recente do ENEM · **Pegadinhas:** confundir perspectiva em 3D com projeção ortogonal perpendicular ao plano · **SVG:** `n2-t05-projecao-ortogonal.svg`. |
| `mat-n2-t05-l02` | **Poliedros convexos e Relação de Euler ($V - A + F = 2$)** (35 min · 2 Pom.) | Relação de Euler $V - A + F = 2$ · Contagem de arestas $2A = \sum n_i F_i$ · Soma dos ângulos internos de todas as faces $S = (V - 2)\cdot 360^\circ$ · Poliedros de Platão | **ENEM:** bola de futebol (pentágonos + hexágonos), embalagens facetadas, cúpulas geodésicas e moléculas · **Pegadinhas:** esquecer de dividir por $2$ ao somar lados das faces (cada aresta une $2$ faces!) · **SVG:** `n2-t05-poliedro-euler.svg`. |
| `mat-n2-t05-l03` | **Prismas retos: cubo, paralelepípedo e prismas poligonais** (40 min · 2 Pom.) | $V = A_b \cdot h$, $A_T = 2A_b + A_L$ · Diagonais do paralelepípedo ($d = \sqrt{a^2+b^2+c^2}$) e do cubo ($d = a\sqrt{3}$) · Prisma triangular e hexagonal regular | **ENEM:** caixas, piscinas, contêineres, embalagens e integração direta com $1\text{ m}^3 = 1\,000\text{ L}$ · **Pegadinhas:** usar a diagonal da face ($a\sqrt{2}$) no lugar da diagonal espacial do cubo ($a\sqrt{3}$) · **SVG:** `n2-t05-prisma-diagonal.svg`. |
| `mat-n2-t05-l04` | **Cilindros retos: planificação, áreas, volume e tubos ocos** (40 min · 2 Pom.) | $A_L = 2\pi R h$, $A_T = 2\pi R(R + h)$, $V = \pi R^2 h$ · Cilindro equilátero ($h = 2R$) · Cilindro oco $V = \pi(R^2 - r^2)h$ · Sensibilidade quadrática a $R$ vs. linear a $h$ | **ENEM:** latas, rótulos (retângulo de base $2\pi R$), silos, poços e comparação de embalagens cilíndricas · **Pegadinhas:** dobrar o raio e achar que o volume apenas dobra (quadruplica!); usar diâmetro no lugar do raio · **SVG:** `n2-t05-cilindro-planificado.svg`. |
| `mat-n2-t05-l05` | **Pirâmides e cones retos: apótema, geratriz, áreas e volume ($1/3$)** (45 min · 2 Pom.) | Volume com fator $1/3$: $V = \frac{1}{3}A_b h$ · Relações pitagóricas internas ($a_p^2 = h^2 + a_b^2$ e $g^2 = h^2 + R^2$) · Planificação do cone ($A_L = \pi R g$ e setor de arco $2\pi R$) *(troncos ficam no `n3`)* | **ENEM:** casquinhas, taças cônicas, tendas, telhados piramidais e silos cônicos · **Pegadinhas:** esquecer o fator $1/3$ no volume; confundir geratriz $g$ com altura $h$ ou apótema da pirâmide com altura · **SVG:** `n2-t05-piramide-cone.svg`. |
| `mat-n2-t05-l06` | **Esferas, hemisférios, secções planas e conservação de volume** (40 min · 2 Pom.) | $A = 4\pi R^2$ e $V = \frac{4}{3}\pi R^3$ · Secção plana $R^2 = d^2 + r^2$ · Fuso e cunha esféricos ($\alpha/360^\circ$) · Deslocamento de líquido (imersão) e reenvase entre sólidos | **ENEM:** subida do nível de água ao mergulhar esferas em cilindros, fundição de esferas menores em uma maior, cúpulas hemisféricas · **Pegadinhas:** usar $R^2$ em vez de $R^3$ no volume ou esquecer o fator $4/3$ · **SVG:** `n2-t05-esfera-secao.svg`. |

---

### `t06` — Trigonometria Ampliada: Radianos, Lei dos Senos e dos Cossenos *(4 lições · Lote 3)*

*Competências ENEM predominantes:* **C2 (H7, H8)** e **C3 (H11, H14)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n2-t06-l01` | **Radianos, comprimento de arco e ciclo trigonométrico (1ª volta)** (35 min · 2 Pom.) | Equivalência $180^\circ = \pi\text{ rad}$, comprimento de arco $\ell = \theta \cdot R$ · Eixos de cosseno ($x$) e seno ($y$), sinais nos 4 quadrantes e redução ao 1º quadrante | **ENEM:** engrenagens, roldanas, percursos curvos em pistas e relógios · **Pegadinhas:** aplicar $\ell = \theta \cdot R$ com $\theta$ em graus sem converter para radianos · **SVG:** `n2-t06-ciclo-radianos.svg`. |
| `mat-n2-t06-l02` | **Relação fundamental e trigonometria de ângulos obtusos** (35 min · 2 Pom.) | $\operatorname{sen}^2\theta + \cos^2\theta = 1$ e $\operatorname{tg}\theta = \frac{\operatorname{sen}\theta}{\cos\theta}$ · Suplementares no 2º quadrante: $\operatorname{sen}(180^\circ - \theta) = \operatorname{sen}\theta$ e $\cos(180^\circ - \theta) = -\cos\theta$ | **ENEM:** valores exatos de $120^\circ, 135^\circ, 150^\circ$ e obtenção de $\cos$ dado $\operatorname{sen}$ com sinal do quadrante · **Pegadinhas:** usar $\cos 120^\circ = +1/2$ em vez de $-1/2$! |
| `mat-n2-t06-l03` | **Lei dos Senos e área trigonométrica do triângulo** (40 min · 2 Pom.) | $\frac{a}{\operatorname{sen}\hat{A}} = \frac{b}{\operatorname{sen}\hat{B}} = \frac{c}{\operatorname{sen}\hat{C}} = 2R$ · Área geral $A = \frac{1}{2} a b \operatorname{sen}\hat{C}$ | **ENEM:** triangulação marítima/topográfica, terrenos triangulares sem altura explícita e raio circunscrito · **Pegadinhas:** esquecer o fator $1/2$ na área ou usar um ângulo que não é o compreendido entre $a$ e $b$ · **SVG:** `n2-t06-lei-senos.svg`. |
| `mat-n2-t06-l04` | **Lei dos Cossenos e regra de decisão em triângulos quaisquer** (40 min · 2 Pom.) | $a^2 = b^2 + c^2 - 2bc\cos\hat{A}$ · Regra de decisão rápida: LAL/LLL $\to$ Cossenos; ALA/LAAo ou raio $R$ $\to$ Senos *(funções periódicas ficam no `n3`)* | **ENEM:** distância entre dois pontos separados por lago/obstáculo e resultante vetorial · **Pegadinhas:** errar o sinal duplo $-2bc(-\cos\theta) = +2bc\cos\theta$ quando $\hat{A}$ é obtuso · **SVG:** `n2-t06-lei-cossenos.svg`. |

---

### `t07` — Análise Combinatória *(4 lições · Lote 3)*

*Competências ENEM predominantes:* **C1 (H2, H3, H4)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n2-t07-l01` | **Princípio Fundamental da Contagem (PFC), fatorial e restrições** (35 min · 2 Pom.) | Regra aditiva ("OU" disjunto) vs. multiplicativa ("E" sequencial) · Notação $n!$ · Estratégia de preencher primeiro a posição mais restrita | **ENEM:** senhas, placas Mercosul, cadeados, combinações de cardápio e dígitos distintos · **Pegadinhas:** esquecer que o primeiro algarismo não pode ser $0$ ou confundir "com repetição" com "distintos". |
| `mat-n2-t07-l02` | **Permutações simples, com elementos repetidos e circular** (40 min · 2 Pom.) | $P_n = n!$, anagramas com repetição $P_n^{a,b} = \frac{n!}{a!b!}$, elementos juntos (técnica do bloco) e permutação circular $P_c(n) = (n - 1)!$ | **ENEM:** ordenação de filas, anagramas, caminhos mínimos retangulares simples (direções D/C repetidas) e mesas redondas · **Pegadinhas:** esquecer de multiplicar pelas permutações internas do bloco quando elementos ficam juntos. |
| `mat-n2-t07-l03` | **Arranjos vs. Combinações: o teste definitivo da ordem** (40 min · 2 Pom.) | Teste da troca ("se inverter A e B muda o agrupamento?") · Arranjo via PFC vs. Combinação $C_{n,p} = \frac{n!}{p!(n-p)!}$ · Propriedade complementar $C_{n,p} = C_{n,n-p}$ | **ENEM:** pódios/cargos distintos (ordem importa) vs. comissões/equipes/jogos de turno único (ordem não importa) · **Pegadinhas:** usar Arranjo quando a ordem não altera a equipe (contando $p!$ vezes cada grupo!) · **SVG:** `n2-t07-arvore-decisao-combinatoria.svg`. |
| `mat-n2-t07-l04` | **Contagem estratégica no ENEM: método do complementar e partição em casos** (40 min · 2 Pom.) | Método do complementar ("pelo menos um..." = Total − Proibidos) · Partição em casos disjuntos ("exatamente 2 ou 3...") · Contagem geométrica básica (retas, diagonais e triângulos por vértices) *(inclusão-exclusão 3 conj. e soluções inteiras ficam no `n3`)* | **ENEM:** comitês mistos com cota mínima, senhas com ao menos um número e ligas esportivas · **Pegadinhas:** fixar um membro obrigatório e depois multiplicar pelas escolhas restantes gerando supercontagem! |

---

### `t08` — Probabilidade Composta e Medidas de Dispersão *(4 lições · Fechamento N2)*

*Competências ENEM predominantes:* **C7 (H27, H28, H29, H30)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n2-t08-l01` | **Probabilidade da união ($A \cup B$) e eventos mutuamente exclusivos** (35 min · 2 Pom.) | $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ · Eventos mutuamente exclusivos ($A \cap B = \emptyset \implies P(A \cup B) = P(A) + P(B)$) · Leitura de diagramas de Venn | **ENEM:** pesquisas com sobreposição de preferências, sorteios com dupla condição ("OU") · **Pegadinhas:** somar $P(A) + P(B)$ esquecendo de subtrair a interseção $P(A \cap B)$. |
| `mat-n2-t08-l02` | **Probabilidade condicional formal e eventos independentes vs. dependentes** (40 min · 2 Pom.) | $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ · Regra do produto $P(A \cap B) = P(A)\cdot P(B \mid A)$ · Independência ($P(A \cap B) = P(A)\cdot P(B)$) vs. dependência (sem reposição) | **ENEM:** sorteios sucessivos sem reposição, falhas em sistemas redundantes (em paralelo vs. em série — expressão da allowlist!) e testes diagnósticos · **Pegadinhas:** multiplicar probabilidades sem reduzir o denominador em sorteios sem reposição. |
| `mat-n2-t08-l03` | **Probabilidade com combinatória e probabilidade geométrica** (35 min · 2 Pom.) | Razão $P(E) = \frac{n(E)}{n(\Omega)}$ calculada via $C_{n,p}$ ou PFC · Probabilidade geométrica $P = \frac{\text{área favorável}}{\text{área total}}$ ou razão de intervalos *(binomial e árvores multiestágio ficam no `n3`)* | **ENEM:** loterias, formação aleatória de duplas/equipes e alvos geométricos · **Pegadinhas:** misturar numerador ordenado (Arranjo) com denominador não ordenado (Combinação). |
| `mat-n2-t08-l04` | **Medidas de dispersão: amplitude, variância e desvio-padrão** (40 min · 2 Pom.) | Amplitude ($x_{\max} - x_{\min}$), variância $\sigma^2 = \frac{\sum (x_i - \bar{x})^2}{n}$ e desvio-padrão $\sigma = \sqrt{\sigma^2}$ · Interpretação de regularidade/consistência para médias empatadas | **ENEM:** escolha do atleta/máquina/investimento mais regular entre opções de mesma média · **Pegadinhas:** achar que menor amplitude garante sempre menor desvio-padrão ou esquecer de extrair a raiz quadrada ao passar de variância para desvio-padrão · **SVG:** `n2-t08-dispersao-regularidade.svg`. |

---

### `tfim` — Reta Final do Nível 2 *(Orientação · 1 lição · 0 cartões Anki)*

| ID | Lição (Tempo / Pomodoros) | Escopo do Guia e Exercícios de Prática |
| :--- | :--- | :--- |
| `mat-n2-tfim-l01` | **Checklist do Nível 2 e Estratégia para o Exame de Progressão** (8 min · 1 Pom.) | Auditoria integrada dos 8 pilares centrais · Gestão das 2 passadas em 72 min / 24q de `mat-n2-exame` sob maior densidade algébrica e espacial · Revisão consolidada no Anki (`enem::matematica::n2::*`) · Transição para o Nível 3 (`n3`) e preparação para Simulados completos de 45 questões. **3 questões `use: ["practice"]`**, **0 cartões Anki**. |
