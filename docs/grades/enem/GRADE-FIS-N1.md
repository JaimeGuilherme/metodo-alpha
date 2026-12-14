# Grade Curricular — Física · Nível 1 (`n1`) — Plano Base (100% Mecânica)

> **Status:** **v1.1 — 100% CONCLUÍDO E VALIDADO (`T00` a `tfim` — 34/34 lições + Exame de Progressão `fis-n1-exame` com banco de 30 questões, `--strict` 0 erros, 0 avisos em 13/12/2026).**
> **Decisão Curricular v1.1:** O Nível 1 (`n1`) foi consolidado para fechar **100% da Mecânica do ENEM** (incluindo **MCU, Transmissão de Movimento, Força Centrípeta, Trabalho/Energia/Impulso e Estática/Torque/Alavancas/Roldanas**). **Hidrostática** e **Termologia** foram movidas integralmente para **Física Nível 2 (`n2`)**, garantindo continuidade temática perfeita entre os três níveis.
> **Arquitetura de referência:** `docs/ARQUITETURA-ENEM.md` v1.0 · **Schema e Validador:** `docs/schemas/enem-pack.ts` + `tools/validate-enem.ts --strict --subject fisica`.
> **Hierarquia e Terminologia Canônica:** **Método Alpha (Plano Base) → Ciências da Natureza e suas Tecnologias → Física → Nível 1 (`n1`) → Tópico → Lição** (zero `"curso"`, `"aula"`, `"série"` fora da allowlist científica ou linguagem escolar).

---

## 1. Papel Estratégico de Física N1 na TRI (Domínio Completo da Mecânica)

1. **Fechamento integral da Mecânica no Nível 1:**
   - Mecânica é a espinha dorsal de toda a Física: sem dominar unidades SI, vetores, cinemática, gráficos, Leis de Newton, movimento circular, energia/impulso e estática/torque, o estudante trava depois em fluidos, termodinâmica e eletromagnetismo.
   - O **Nível 1 (`n1`)** constrói **100% dos 8 pilares da Mecânica**, blindando todos os itens `facil` e a base dos itens `medio` da TRI em Ciências da Natureza.
2. **Acoplamento direto com Matemática (`n1`–`n2`):**

| Tópico de Física N1 (Mecânica Completa) | Ferramenta de Matemática já consolidada |
| :--- | :--- |
| **T01** Grandezas, SI, Ordem de Grandeza e Vetores | Notação científica, prefixos SI, Teorema de Pitágoras e trigonometria ($\operatorname{sen}, \cos$) |
| **T02–T03** Cinemática Escalar (MU, MUV, Queda Livre e Gráficos) | Função afim (inclinação = $v$ ou $a$), função quadrática ($s \times t$) e áreas de retângulo/triângulo/trapézio |
| **T04–T05** Leis de Newton, Atrito, Plano Inclinado e Blocos | Decomposição trigonométrica, sistemas lineares simples ($2 \times 2$) e proporcionalidade |
| **T06** MCU, Transmissão (Polias/Engrenagens) e Força Centrípeta | Comprimento da circunferência ($2\pi R$), radianos, razão inversa ($f_A R_A = f_B R_B$) e proporção quadrática ($v^2/R$) |
| **T07** Trabalho, Energia Mecânica, Potência e Impulso/Colisões | Equações do 2º grau simples, porcentagens, áreas sob gráficos e conservação linear |
| **T08** Estática, Torque (Momento), Alavancas e Roldanas | Equações de equilíbrio ($\sum F = 0$, $\sum M = 0$), braço de alavanca e potências de $2$ ($P/2^n$) |

---

## 2. Números Planejados do Nível 1 (`n1`) de Física

| Dimensão | Planejado (`n1`) | Observações Técnicas |
| :--- | :--- | :--- |
| **Tópicos** | **8 de estudo** (`t01`–`t08`) + **2 guias de orientação** (`t00` e `tfim`) = **10** | Simetria total de 4 lições por tópico de estudo |
| **Lições** | **32 de estudo** + **2 de orientação** = **34 lições** (**1.246 min** / ~20,8 h) | 35–40 min por lição de estudo; 8 min em `t00` e `tfim` |
| **Blocos Teóricos** | **102 blocos** (3 blocos nucleares por lição; máx. 4) | Equações com variáveis/SI + conceitos + regras de decisão |
| **Exemplos Resolvidos** | **64 exemplos dissecados** (2 por lição de estudo) | Passo a passo com `extractedData`, `strategy`, `steps` e `sanityCheck` |
| **Pegadinhas do ENEM** | **68 armadilhas mapeadas** (2 por lição) | Distratores reais e recorrentes do INEP |
| **Questões nas Lições** | **134 fixação** + **160 ENEM** = **294 questões** inéditas `A`–`E` | `t00` e `tfim`: 3 `practice` cada; estudo: 4 fixação + 5 ENEM |
| **Banco `quiz` (Desafio)** | **240 `quiz`** (**30** em cada tópico de 4 lições) → **48/letra (20,0%)** | Balanceamento exato `6A/6B/6C/6D/6E` por tópico (20,0%) |
| **Figuras SVG** | **15 SVGs vetoriais** (`n1-tXX-*.svg`, Dark Mode, `≤ 5 KB`, 0 órfãs) | Vetores, gráficos cinemáticos, forças, MCU/polias, energia e torque |
| **Cartões Anki** | **192 cartões atômicos** (`6`/lição em `ENEM::Fisica`, **0 duplicatas**) | Tags automáticas `enem::fisica::n1::tXX`, front ≤ 160 chars |
| **Avaliações do Nível** | **8 Desafios de Tópico** + **Exame `fis-n1-exame`** (`exams/progression/n1.json`, banco de **30q**) | Sorteio de 24q / 72 min (banco 12f/12m/6d, 6 por letra A–E), ≥ 70% global e ≥ 80% no estrato fácil |

---

## 3. Fronteira Curricular de Física (`n1` vs. `n2` vs. `n3` vs. `especiais/`)

- **Nível 1 (`n1` — 100% Mecânica):** SI, prefixos, ordem de grandeza, vetores e análise dimensional; Cinemática Escalar (MU, MUV, Queda Livre, Lançamento Vertical e Gráficos); Dinâmica (3 Leis de Newton, forças básicas, atrito, plano inclinado, blocos e elevadores); **MCU, transmissão por polias/engrenagens e Força Centrípeta**; Trabalho, Energia Mecânica, Potência, Rendimento e Impulso/Quantidade de Movimento; **Estática de ponto material e corpo extenso (Torque, Alavancas, Gangorras e Roldanas)**.
- **Nível 2 (`n2` — Fluidos, Calor, Ondas, Luz e Eletricidade do ENEM):** **Hidrostática** *(movida do N1: densidade, pressão, Stevin, Pascal e Arquimedes)*; **Termologia** *(movida do N1: escalas termométricas, dilatação, calorimetria e propagação de calor)*; Gases Ideais e Termodinâmica; Óptica Geométrica (espelhos, refração, lentes e olho humano); Ondulatória e Acústica; Eletrodinâmica I e II (Lei de Ohm, potência elétrica, circuitos em série/paralelo e consumo residencial).
- **Nível 3 (`n3` — Tópicos de Fronteira 860–960+):** Composição de movimentos, Lançamento Oblíquo, Gravitação Universal (Leis de Kepler) e MHS; Máquinas Térmicas e Ciclo de Carnot; Interferência, Difração, Polarização e Efeito Doppler; Eletrostática (Coulomb, campo, potencial e capacitores); Eletromagnetismo (campo magnético, força de Lorentz, Lei de Faraday-Lenz e transformadores); Noções de Física Moderna (fótons, efeito fotoelétrico e física nuclear).
- **Reservado para `content/especiais/` (ITA/IME e Olimpíadas):** Mecânica analítica/vínculos geométricos, referenciais não inerciais avançados, cálculo diferencial/integral na Física, circuitos RC/RL transientes e relatividade especial algébrica.

---

## 4. Cronograma de Entregas e Status de Produção

**Entregas planejadas (5 lotes):** Piloto / Lote 0 (`T00 + T01`) → Lote 1 (`T02 + T03`) → Lote 2 (`T04 + T05`) → Lote 3 (`T06 + T07`) → Fechamento N1 (`T08 + tfim`).

| Tópico | ID | Lições | SVGs | Status |
| :--- | :---: | :---: | :---: | :--- |
| **Comece por Aqui — Física Nível 1** *(orientação)* | `t00` | 1 | 0 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): guia de 8 min (`l01`), 3 blocos, 2 armadilhas gerais, 3 questões `practice`, 0 cartões Anki |
| **Grandezas Físicas, Sistema Internacional (SI), Ordem de Grandeza e Vetores** | `t01` | 4 | 2 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 fixação + 20 ENEM; 30 `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 SVGs Dark Mode (`n1-t01-*.svg`) e 24 cartões em `ENEM::Fisica` (0 duplicatas) |
| **Cinemática Escalar I: Referencial, Velocidade Média, MU, Encontros e Ultrapassagens** | `t02` | 4 | 1 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 fixação + 20 ENEM; 30 `quiz` com gabarito exato 6A/6B/6C/6D/6E), 1 SVG Dark Mode (`n1-t02-graficos-mu.svg`) e 24 cartões em `ENEM::Fisica` (0 duplicatas) |
| **Cinemática Escalar II: Aceleração, MUV, Queda Livre, Lançamento Vertical e Gráficos** | `t03` | 4 | 2 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 fixação + 20 ENEM; 30 `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 SVGs Dark Mode (`n1-t03-*.svg`) e 24 cartões em `ENEM::Fisica` (0 duplicatas) |
| **Dinâmica Fundamental: As Três Leis de Newton e Forças Básicas** | `t04` | 4 | 2 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 fixação + 20 ENEM; 30 `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 SVGs Dark Mode (`n1-t04-*.svg`) e 24 cartões em `ENEM::Fisica` (0 duplicatas) |
| **Dinâmica Aplicada: Atrito, Plano Inclinado, Sistemas de Blocos e Elevadores** | `t05` | 4 | 2 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 fixação + 20 ENEM; 30 `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 SVGs Dark Mode (`n1-t05-*.svg`) e 24 cartões em `ENEM::Fisica` (0 duplicatas) |
| **Movimento Circular Uniforme (MCU), Transmissão de Movimento e Força Centrípeta** | `t06` | 4 | 2 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 fixação + 20 ENEM; 30 `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 SVGs Dark Mode (`n1-t06-*.svg`) e 24 cartões em `ENEM::Fisica` (0 duplicatas) |
| **Trabalho, Potência, Rendimento, Energia Mecânica e Impulso/Colisões** | `t07` | 4 | 2 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 fixação + 20 ENEM; 30 `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 SVGs Dark Mode (`n1-t07-*.svg`) e 24 cartões em `ENEM::Fisica` (0 duplicatas) |
| **Estática e Torque: Equilíbrio de Ponto Material, Corpo Extenso, Alavancas e Roldanas** | `t08` | 4 | 2 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 fixação + 20 ENEM; 30 `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 SVGs Dark Mode (`n1-t08-*.svg`) e 24 cartões em `ENEM::Fisica` (0 duplicatas) |
| **Reta Final de Física — Nível 1** *(orientação)* | `tfim` | 1 | 0 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): guia de fechamento de 8 min (`l01`), 3 blocos de revisão integrada + diagnóstico, 2 pegadinhas gerais, 3 questões `practice`, 0 cartões Anki |
| **Exame de Progressão — Física Nível 1** | `fis-n1-exame` | — | — | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): `exams/progression/n1.json`, banco interdisciplinar de **30 questões ENEM** (`12 facil` + `12 medio` + `6 dificil`, gabarito exato `6A/6B/6C/6D/6E`, sorteio `24q` / `72 min`) |

---

## 5. Grade Detalhada Lição por Lição (`T00` a `TFIM`)

### `t00` — Comece por Aqui — Física Nível 1 *(Orientação · 1 lição · ✅ Piloto)*

| ID | Lição (Tempo / Pomodoros) | Escopo do Guia e Exercícios de Prática |
| :--- | :--- | :--- |
| `fis-n1-t00-l01` | **Como estudar Física para o ENEM sem decorar fórmulas cegamente** (8 min · 1 Pom.) | Protocolo de 4 passos (leitura física → dados e SI → modelo/gráfico → teste de sanidade) · Mapa dos 8 pilares de Mecânica do `n1` · Baralho `ENEM::Fisica`. **3 questões `use: ["practice"]`**, **0 cartões Anki**. |

---

### `t01` — Grandezas Físicas, Sistema Internacional (SI), Ordem de Grandeza e Vetores *(4 lições · ✅ Piloto)*

*Competências ENEM predominantes:* **C5 (H17, H18)** e **C6 (H20, H21)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (3 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `fis-n1-t01-l01` | **Sistema Internacional (SI), prefixos métricos e conversões críticas** (35 min · 2 Pom.) | 7 grandezas de base · Prefixos ($n$ a $G$) · $\text{km/h} \leftrightarrow \text{m/s}$, $1\text{ m}^3 = 1\,000\text{ L}$, $1\text{ kWh} = 3{,}6\text{ MJ}$, $1\text{ g/cm}^3 = 1\,000\text{ kg/m}^3$ | **ENEM:** conta de luz, vazão e velocidades · **Pegadinhas:** multiplicar por $3{,}6$ em vez de dividir ou usar $1\text{ m}^2 = 100\text{ cm}^2$. |
| `fis-n1-t01-l02` | **Notação científica, algarismos significativos e Ordem de Grandeza** (35 min · 2 Pom.) | $N = a \times 10^n$ · Critério $\sqrt{10} \approx 3{,}16$ · Algarismos significativos e estimativas de Fermi | **ENEM:** escalas astronômicas/microscópicas e desperdício de água/energia · **Pegadinhas:** usar corte $5$ em vez de $3{,}16$. |
| `fis-n1-t01-l03` | **Grandezas escalares vs. vetoriais e soma de vetores** (40 min · 2 Pom.) | Módulo/direção/sentido · Paralelogramo ($R = \sqrt{A^2 + B^2 + 2AB\cos\theta}$), Pitágoras e $|A - B| \le R \le A + B$ | **ENEM:** barcos com correnteza, deslocamento vs. distância e forças em cabos · **SVG:** `n1-t01-vetores-soma.svg`. |
| `fis-n1-t01-l04` | **Decomposição ortogonal de vetores e análise dimensional intuitiva** (40 min · 2 Pom.) | Regra Colado ($\cos$) / Separado ($\operatorname{sen}$) · Soma por componentes · Unidades SI de $\text{N, J, W, Pa}$ e constantes | **ENEM:** cabos inclinados, pêndulo por dimensões e eliminação de fórmulas · **SVG:** `n1-t01-vetores-decomposicao.svg`. |

---

### `t02` — Cinemática Escalar I: Referencial, Velocidade Média, MU, Encontros e Ultrapassagens *(4 lições · Lote 1)*

*Competências ENEM predominantes:* **C5 (H17, H18)** e **C6 (H20)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (3 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `fis-n1-t02-l01` | **Referencial, trajetória, distância percorrida e deslocamento escalar** (35 min · 2 Pom.) | Repouso e movimento relativos ao referencial · Posição $s$, deslocamento $\Delta s = s_f - s_i$ vs. distância percorrida $d$ | **ENEM:** objeto solto de avião (trajetória depende do referencial!) e idas e voltas com $\Delta s = 0$. |
| `fis-n1-t02-l02` | **Velocidade escalar média, velocidade relativa e ultrapassagens** (40 min · 2 Pom.) | $v_m = \Delta s / \Delta t$ · Trechos de mesma distância ($v_m = \frac{2v_1 v_2}{v_1 + v_2}$) · Velocidade relativa ($v_A \pm v_B$) e ultrapassagem de corpos extensos ($L_1 + L_2$) | **ENEM:** radar de velocidade média, travessia de trem em ponte/túnel e ultrapassagem de caminhões. |
| `fis-n1-t02-l03` | **Movimento Uniforme (MU): função horária, encontros e tempo de reação** (40 min · 2 Pom.) | $s(t) = s_0 + vt$ · Progressivo ($v > 0$) vs. retrógrado ($v < 0$) · Encontro ($s_A = s_B$) · Distância no tempo de reação | **ENEM:** tempo de reação antes de frear, radares e encontro de veículos em rodovias. |
| `fis-n1-t02-l04` | **Gráficos do MU ($s \times t$ e $v \times t$): inclinação, encontros e área** (35 min · 2 Pom.) | Inclinação de $s \times t$ = velocidade $v$; cruzamento de retas = encontro · Área de $v \times t$ = deslocamento $\Delta s$ | **ENEM:** leitura de ultrapassagens em gráficos $s \times t$ e cálculo de distância por área em $v \times t$ · **SVG:** `n1-t02-graficos-mu.svg`. |

---

### `t03` — Cinemática Escalar II: Aceleração, MUV, Queda Livre, Lançamento Vertical e Gráficos *(4 lições · Lote 1)*

*Competências ENEM predominantes:* **C5 (H17, H18)** e **C6 (H20)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (3 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `fis-n1-t03-l01` | **Aceleração escalar média, acelerado vs. retardado e $v(t) = v_0 + at$** (40 min · 2 Pom.) | $a_m = \Delta v / \Delta t$ · Mesmo sinal ($v, a$) = acelerado; sinais opostos = retardado · Função horária da velocidade | **ENEM:** retomada de velocidade de veículos, frenagens e mito "aceleração negativa = sempre freando". |
| `fis-n1-t03-l02` | **Função horária da posição no MUV e velocidade média no MUV** (40 min · 2 Pom.) | $s = s_0 + v_0 t + \frac{1}{2}at^2$ · Atalho de ouro no MUV: $v_m = \frac{v_0 + v}{2} \implies \Delta s = \frac{v_0 + v}{2}\cdot t$ | **ENEM:** pistas de decolagem, distância de frenagem sem Bhaskara e leitura de coeficientes ($a/2$!). |
| `fis-n1-t03-l03` | **Equação de Torricelli, Queda Livre e Lançamento Vertical** (40 min · 2 Pom.) | $v^2 = v_0^2 + 2a\Delta s$ · Queda livre ($H = \frac{1}{2}gt^2$, $v = \sqrt{2gH}$, independe da massa!) · Lançamento vertical ($t_{\text{sub}} = v_0/g$, $H_{\text{máx}} = v_0^2/(2g)$) | **ENEM:** distância de frenagem $\propto v_0^2$ (dobrar $v_0$ quadruplica a frenagem!) e simetria subida/descida · **SVG:** `n1-t03-queda-livre.svg`. |
| `fis-n1-t03-l04` | **Análise gráfica completa do MUV ($s \times t$, $v \times t$ e $a \times t$)** (40 min · 2 Pom.) | Área de $v \times t$ = $\Delta s$ (com sinal); inclinação de $v \times t$ = $a$; área de $a \times t$ = $\Delta v$ · Concavidade e vértice ($v = 0$) da parábola $s \times t$ | **ENEM:** distância total de parada (retângulo da reação + triângulo da frenagem) e leitura de inversão de sentido · **SVG:** `n1-t03-graficos-muv.svg`. |

---

### `t04` — Dinâmica Fundamental: As Três Leis de Newton e Forças Básicas *(4 lições · Lote 2)*

*Competências ENEM predominantes:* **C6 (H20, H21)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (3 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `fis-n1-t04-l01` | **1ª Lei de Newton (Inércia) e equilíbrio de ponto material** (35 min · 2 Pom.) | Repouso ou MRU com $\vec{F}_R = \vec{0}$ · Massa como medida de inércia | **ENEM:** cinto de segurança, encosto de cabeça, freada de ônibus e mito de que "movimento exige força". |
| `fis-n1-t04-l02` | **2ª Lei de Newton ($\vec{F}_R = m\vec{a}$), massa e força Peso** (40 min · 2 Pom.) | $\vec{F}_R = m\vec{a}$ · $P = mg$ · Massa invariante vs. Peso dependente da gravidade local | **ENEM:** aceleração de veículos/foguetes, peso na Lua e diferença entre kg e N. |
| `fis-n1-t04-l03` | **3ª Lei de Newton (Ação e Reação)** (35 min · 2 Pom.) | Mesmo módulo, mesma direção, sentidos opostos e **corpos diferentes** · Nunca se anulam | **ENEM:** foguetes no vácuo, recuo e armadilha "Normal e Peso são ação e reação" (FALSO!) · **SVG:** `n1-t04-acao-reacao.svg`. |
| `fis-n1-t04-l04` | **Força Normal, Tração, Lei de Hooke ($F_{el} = kx$) e Diagrama de Corpo Livre** (40 min · 2 Pom.) | Normal perpendicular à superfície · Tração em fios ideais · $F_{el} = kx$ e DCL | **ENEM:** dinamômetros, molas em série/paralelo e casos em que $N \neq P$ · **SVG:** `n1-t04-forcas-basicas.svg`. |

---

### `t05` — Dinâmica Aplicada: Atrito, Plano Inclinado, Sistemas de Blocos e Elevadores *(4 lições · Lote 2)*

*Competências ENEM predominantes:* **C6 (H20, H21)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (3 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `fis-n1-t05-l01` | **Atrito estático vs. cinético e frenagem segura (ABS)** (40 min · 2 Pom.) | $f_e \le \mu_e N$ vs. $f_c = \mu_c N$ ($\mu_c < \mu_e$) · Atrito como força motriz ao caminhar/acelerar | **ENEM:** freio ABS (evita travamento mantendo atrito estático!) e sentido do atrito nas rodas · **SVG:** `n1-t05-atrito-grafico.svg`. |
| `fis-n1-t05-l02` | **Plano inclinado sem e com atrito** (40 min · 2 Pom.) | $P_x = P\operatorname{sen}\theta$, $P_y = P\cos\theta = N$ · $a = g\operatorname{sen}\theta$ e $a = g(\operatorname{sen}\theta - \mu\cos\theta)$ | **ENEM:** rampas de acessibilidade, caminhões em serras e independência de $a$ em relação à massa · **SVG:** `n1-t05-plano-inclinado.svg`. |
| `fis-n1-t05-l03` | **Sistemas de blocos ligados por fios e polias fixas** (40 min · 2 Pom.) | Visão sistêmica ($a = F_{\text{ext}}/m_{\text{total}}$) + isolamento para tração $T$ ou contato $F_{AB}$ · Atwood | **ENEM:** vagões/reboques e cálculo rápido de tração em guindastes e elevadores de carga. |
| `fis-n1-t05-l04` | **Elevadores (peso aparente) e resistência do ar (velocidade terminal)** (35 min · 2 Pom.) | $N = m(g \pm a)$ · Queda livre ($N = 0$) · Equilíbrio com arrasto ($F_{\text{ar}} = P \implies v_{\text{terminal}}$) | **ENEM:** balança no elevador e abertura de paraquedas. |

---

### `t06` — Movimento Circular Uniforme (MCU), Transmissão de Movimento e Força Centrípeta *(4 lições · Lote 3)*

*Competências ENEM predominantes:* **C5 (H17)** e **C6 (H20, H21)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (3 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `fis-n1-t06-l01` | **Período ($T$), frequência ($f$), velocidade angular ($\omega$) e linear ($v = \omega R$)** (40 min · 2 Pom.) | $f = 1/T$ ($\text{Hz}$ e $\text{rpm} \div 60$) · $\omega = 2\pi f = 2\pi/T$ · $v = \omega R = 2\pi R f$ | **ENEM:** ponteiros de relógio, rotação da Terra, rodas de bicicleta e turbinas eólicas. |
| `fis-n1-t06-l02` | **Transmissão de MCU: acoplamento coaxial vs. correia/engrenagens** (40 min · 2 Pom.) | **Coaxial (mesmo eixo):** $\omega_A = \omega_B$, $f_A = f_B$ · **Correia/contato (mesma periferia):** $v_A = v_B \implies f_A R_A = f_B R_B$ (e $f_A N_A = f_B N_B$) | **ENEM:** campeão absoluto — marchas de bicicleta (coroa, catraca e roda traseira!) e caixas de engrenagens · **SVG:** `n1-t06-transmissao-mcu.svg`. |
| `fis-n1-t06-l03` | **Aceleração centrípeta e Força Centrípeta ($F_{cp} = mv^2/R$)** (40 min · 2 Pom.) | $a_{cp} = v^2/R = \omega^2 R$ (aponta sempre para o centro!) · $F_{cp} = mv^2/R$ como resultante (NÃO é força extra!) · Curva plana ($v_{\text{máx}} = \sqrt{\mu g R}$) | **ENEM:** velocidade máxima em curvas rodoviárias (pista seca vs. molhada) e centrifugação · **SVG:** `n1-t06-forca-centripeta.svg`. |
| `fis-n1-t06-l04` | **Dinâmica curvilínea aplicada: lombadas, globo da morte e órbitas circulares** (40 min · 2 Pom.) | Topo de lombada ($P - N = mv^2/R$) · Fundo de vale ($N - P = mv^2/R$) · Topo do looping ($v_{\text{mín}} = \sqrt{gR}$) · Satélites ($v_{\text{orb}} = \sqrt{gR}$) | **ENEM:** sensação de leveza em lombadas, looping de montanha-russa e satélites geoestacionários. |

---

### `t07` — Trabalho, Potência, Rendimento, Energia Mecânica e Impulso/Colisões *(4 lições · Lote 3)*

*Competências ENEM predominantes:* **C3 (H10)** e **C6 (H20, H21, H23)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (3 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `fis-n1-t07-l01` | **Trabalho mecânico ($\tau = Fd\cos\theta$), trabalho do peso e gráfico $F \times d$** (40 min · 2 Pom.) | Motor/resistente/nulo ($\theta = 90^\circ$) · $\tau_P = \pm mgh$ · Área no gráfico $F \times d$ | **ENEM:** trabalho nulo da força centrípeta/normal e trabalho de força variável (molas) · **SVG:** `n1-t07-trabalho-energia.svg`. |
| `fis-n1-t07-l02` | **Energias Cinética e Potenciais, Conservação da Energia Mecânica e Dissipação** (40 min · 2 Pom.) | $E_c = \frac{1}{2}mv^2$, $E_{pg} = mgh$, $E_{pe} = \frac{1}{2}kx^2$ · $E_{m,A} = E_{m,B}$ · TEC ($\tau_R = \Delta E_c$) e atrito | **ENEM:** montanha-russa, pêndulos, colisões ($E_c \propto v^2$) e perda percentual em quiques. |
| `fis-n1-t07-l03` | **Potência média/instantânea ($P = E/\Delta t = Fv$), kWh e rendimento ($\eta$)** (40 min · 2 Pom.) | $P = E/\Delta t = Fv$ · $\eta = P_u/P_t$ ($0 < \eta < 1$) · Usinas hidrelétricas ($P_t = \frac{mgh}{\Delta t}$) | **ENEM:** bombas d'água, eficiência de usinas hidrelétricas e motores elétricos/térmicos. |
| `fis-n1-t07-l04` | **Impulso, Quantidade de Movimento, Teorema do Impulso e Colisões** (40 min · 2 Pom.) | $\vec{I} = \vec{F}\Delta t = \Delta\vec{Q}$ ($\vec{Q} = m\vec{v}$) · Área de $F \times t$ · Conservação ($\vec{Q}_{\text{antes}} = \vec{Q}_{\text{depois}}$) em colisões e recuos | **ENEM:** airbags, para-choques e capacetes (aumentam $\Delta t$ para reduzir $F_{\text{média}}$!) e colisões inelásticas · **SVG:** `n1-t07-impulso-colisoes.svg`. |

---

### `t08` — Estática e Torque: Equilíbrio de Ponto Material, Corpo Extenso, Alavancas e Roldanas *(4 lições · Fechamento N1)*

*Competências ENEM predominantes:* **C6 (H20, H21)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (3 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `fis-n1-t08-l01` | **Equilíbrio de ponto material ($\sum \vec{F} = \vec{0}$) e suspensão por cabos** (35 min · 2 Pom.) | $\sum F_x = 0$ e $\sum F_y = 0$ · Polígono fechado de forças · Tensão em cabos simétricos ($2T\operatorname{sen}\theta = P$) | **ENEM:** varais, semáforos suspensos e por que um cabo nunca fica 100% horizontal sob peso. |
| `fis-n1-t08-l02` | **Momento de uma força (Torque: $M = \pm F\cdot d_\perp$) e equilíbrio rotacional** (40 min · 2 Pom.) | $M = F\cdot d_\perp$ ($\text{N}\cdot\text{m}$) · Braço de alavanca perpendicular · Equilíbrio de corpo extenso: $\sum\vec{F} = \vec{0}$ e $\sum M = 0$ | **ENEM:** chaves de roda/grifo, maçanetas longe das dobradiças, guindastes e pontes apoiadas · **SVG:** `n1-t08-torque-alavanca.svg`. |
| `fis-n1-t08-l03` | **Alavancas (interfixa, inter-resistente, interpotente), gangorras e biomecânica** (40 min · 2 Pom.) | $F_p \cdot d_p = F_r \cdot d_r$ · Classificação pelo elemento central (Apoio, Resistência ou Potência) · Braço humano (bíceps) e ferramentas | **ENEM:** alicates, carrinhos de mão, quebra-nozes, pinças, gangorras e alavancas no corpo humano. |
| `fis-n1-t08-l04` | **Sistemas de roldanas (polias fixas e móveis) e centro de massa** (40 min · 2 Pom.) | Polia fixa muda direção ($F = P$); $n$ polias móveis (talha exponencial): $F = P/2^n$ (mas puxa $2^n$ vezes mais corda!) · Centro de massa e tombamento | **ENEM:** obras civis, içamento de cargas, conservação de trabalho em polias e estabilidade de veículos · **SVG:** `n1-t08-roldanas.svg`. |

---

### `tfim` — Reta Final de Física — Nível 1 *(Orientação · 1 lição · Fechamento N1 · 0 cartões Anki)*

| ID | Lição (Tempo / Pomodoros) | Escopo do Guia e Exercícios de Prática |
| :--- | :--- | :--- |
| `fis-n1-tfim-l01` | **Checklist Completo de Mecânica (Física N1) e Estratégia para o Exame de Progressão (`fis-n1-exame`)** (8 min · 1 Pom.) | Auditoria integrada dos 8 pilares de Mecânica · Gestão das 2 passadas em 72 min (24 questões) · Consolidação dos 192 cartões em `ENEM::Fisica` · Transição para Física N2 (Hidrostática, Termologia, Termodinâmica, Óptica, Ondulatória e Eletrodinâmica). **3 questões `use: ["practice"]`**, **0 cartões Anki**. |
