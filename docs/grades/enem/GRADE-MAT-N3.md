# Grade Curricular — Matemática · Nível 3 (`n3`) — Plano Base

> **Status:** **v1.0 — 100% CONCLUÍDO E VALIDADO (`T00` a `TFIM` — 38/38 lições, `--strict` 0 erros, 0 avisos em 13/12/2026)** (Matemática 100% fechada no Plano Base: `n1` em `31c6676` · `n2` em `b21faf1` · `n3` concluído neste marco).
> **Arquitetura de referência:** `docs/ARQUITETURA-ENEM.md` v1.0 · **Schema e Validador:** `docs/schemas/enem-pack.ts` + `tools/validate-enem.ts --strict`.
> **Hierarquia e Terminologia Canônica:** **Método Alpha (Plano Base) → Matemática e suas Tecnologias → Matemática → Nível 3 (`n3`) → Tópico → Lição** (zero `"curso"`, `"aula"`, `"série"` fora da allowlist científica ou linguagem escolar).

---

## 1. Papel Estratégico do Nível 3 na TRI (Faixa 860 → 960+ Pontos)

1. **Tópicos de fronteira e maior densidade analítica do ENEM:**
   - Enquanto o `n1` blinda os itens `facil` (~700 pontos) e o `n2` consolida o núcleo de alta incidência `medio` (~800–860 pontos), o **`n3`** ataca exatamente os **15% a 25% de questões de maior discriminação da TRI** — funções periódicas, geometria analítica, troncos/semelhança 3D, matrizes/sistemas $3 \times 3$, combinatória com restrições e probabilidade multiestágio/binomial.
   - Mantém foco cirúrgico na Matriz de Referência do ENEM: temas avançados fora da prova regular (números complexos, polinômios de grau superior, cálculo/derivadas e olimpíadas/ITA-IME) permanecem reservados para a futura expansão paga em `content/especiais/`.
2. **Acoplamento direto com Ciências da Natureza (Nível 3):**

| Tópico de Matemática N3 | O que destrava diretamente em Física e Química (N3) |
| :--- | :--- |
| **T01** Funções Compostas, Inversas, por Partes e Modulares | Encadeamento de funções de estado, faixas de mudança de fase (curvas de aquecimento por partes) e distâncias/tolerâncias modulares |
| **T02** Funções Trigonométricas Periódicas | Movimento Harmônico Simples ($x(t) = A\cos(\omega t + \varphi)$), ondas senoidais, corrente alternada e interferência |
| **T03–T04** Geometria Analítica (Retas, Circunferência e Cônicas) | Leitura de coeficientes angulares em gráficos experimentais, órbitas elípticas (Leis de Kepler) e trajetórias balísticas/circulares |
| **T05** Semelhança 3D, Troncos, Sólidos Inscritos e Geodésicas | Empacotamento cristalino, relação superfície/volume em Biologia/Química e reservatórios cônicos/piramidais parciais |
| **T06** Matrizes e Sistemas $3 \times 3$ | Balanceamento estequiométrico algébrico, Leis de Kirchhoff em circuitos de múltiplas malhas e tabelas logísticas |
| **T07–T08** Combinatória com Restrições, Bayes, Binomial e Esperança | Genética quantitativa (distribuição binomial em cruzamentos), sensibilidade/especificidade de exames e estatística de risco |

---

## 2. Números Planejados do Nível 3 (`n3`) — Simetria 100% com `n1` e `n2`

| Dimensão | Planejado (`n3`) | Total Consolidado de Matemática (`n1 + n2 + n3`) |
| :--- | :--- | :--- |
| **Tópicos** | **8 de estudo** (`t01`–`t08`) + **2 guias de orientação** (`t00` e `tfim`) = **10** | **30 tópicos** (24 de estudo + 6 de orientação) |
| **Lições** | **36 de estudo** + **2 de orientação** = **38 lições** (**1.426 min** / ~23,8 h) | **114 lições** (108 de estudo + 6 de orientação) |
| **Blocos Teóricos** | **114 blocos** (3 blocos nucleares por lição; máx. 4) | **342 blocos** |
| **Exemplos Resolvidos** | **72 exemplos dissecados** (2 por lição de estudo) | **216 exemplos** |
| **Pegadinhas do ENEM** | **76 armadilhas mapeadas** (2 por lição) | **228 pegadinhas** |
| **Questões nas Lições** | **150 fixação** + **180 ENEM** = **330 questões** inéditas `A`–`E` | **990 questões** (450 fixação + 540 ENEM) |
| **Banco `quiz` (Desafio)** | **260 `quiz`** (**30** em tópicos de 4 lições; **35** em 5 lições) → **52/letra (20,0%)** | **780 `quiz`** (**156A/156B/156C/156D/156E = 20,0%**) |
| **Figuras SVG** | **18 SVGs vetoriais** (`n3-tXX-*.svg`, Dark Mode, `≤ 5 KB`, 0 órfãs) | **54 SVGs Dark Mode** |
| **Cartões Anki** | **216 cartões atômicos** (`6`/lição em `ENEM::Matematica`, **0 duplicatas** contra `n1 + n2`) | **648 cartões** (0 duplicatas globais) |
| **Avaliações do Nível** | **8 Desafios de Tópico** + **Exame `mat-n3-exame`** (frente dedicada pós-lições) | **24 Desafios + 3 Exames de Progressão + Simulados 45q** |

---

## 3. Corte Cirúrgico de Fronteira (`n2` vs. `n3` vs. `especiais/`)

- **Já consolidado em `n1 + n2` (não repetir):** aritmética, escalas, regra de três simples/composta, juros simples/compostos/valor presente, funções afim/quadrática/exponencial/logarítmica, PA/PG e soma infinita, sólidos clássicos (prismas, cilindros, pirâmides, cones e esferas inteiras), radianos, Lei dos Senos/Cossenos, combinatória clássica (PFC, permutações, arranjos, combinações, complementar), probabilidade da união/condicional simples/geométrica e desvio-padrão.
- **Entra no Nível 3 (`n3`):** funções compostas, inversas, por partes, piso/teto e modulares; transformações gráficas; funções trigonométricas periódicas $A + B\operatorname{sen}(\omega t + \varphi)$ e soma de arcos; Geometria Analítica completa (ponto, reta, distâncias, regiões viáveis, circunferência e reconhecimento de cônicas); semelhança 3D ($k, k^2, k^3$), troncos, sólidos inscritos/circunscritos, geodésicas planificadas e sólidos de revolução; matrizes aplicadas, determinantes e sistemas $3 \times 3$; inclusão-exclusão com 3 conjuntos, soluções inteiras (estrelas e barras), partições, malhas com obstáculos e Triângulo de Pascal; árvores multiestágio, Bayes intuitivo, distribuição binomial, valor esperado e síntese estatística (quartis/boxplot).
- **Reservado exclusivamente para `content/especiais/` (fora do Plano Base ENEM):** números complexos, polinômios de grau $\ge 3$ com relações de Girard, cálculo diferencial/integral, geometria espacial sintética olímpica e teoria dos números avançada.

---

## 4. Cronograma de Entregas e Status de Produção

**Entregas planejadas (5 fases):** Piloto (`GRADE-MAT-N3.md` + `T00 + T01`) → Lote 1 (`T02 + T03`) → Lote 2 (`T04 + T05`) → Lote 3 (`T06 + T07`) → Fechamento (`T08 + tfim`).

| Tópico | ID | Lições | Status |
| :--- | :---: | :---: | :--- |
| **Comece por Aqui — Nível 3** *(orientação)* | `t00` | 1 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): guia de 8 min (`l01`), 3 blocos, 2 armadilhas gerais, 3 questões `practice`, 0 cartões Anki |
| **Funções Compostas, Inversas, por Partes e Modulares** | `t01` | 4 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 figuras SVG Dark Mode (`n3-t01-*.svg`) e 24 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Funções Trigonométricas Periódicas e Identidades Aplicadas** | `t02` | 4 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 figuras SVG Dark Mode (`n3-t02-*.svg`) e 24 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Geometria Analítica I: Ponto, Reta, Posições Relativas e Distâncias** | `t03` | 5 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 3 figuras SVG Dark Mode (`n3-t03-*.svg`) e 30 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Geometria Analítica II: Circunferência, Posições Relativas e Noções de Cônicas** | `t04` | 4 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 2 figuras SVG Dark Mode (`n3-t04-*.svg`) e 24 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Geometria Espacial de Fronteira: Semelhança 3D, Troncos, Sólidos Inscritos e Geodésicas** | `t05` | 5 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 4 figuras SVG Dark Mode (`n3-t05-*.svg`) e 30 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Matrizes Aplicadas, Determinantes e Sistemas Lineares 3×3** | `t06` | 4 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 4 lições (`l01`–`l04`), 12 blocos teóricos, 8 exemplos resolvidos, 8 pegadinhas ENEM, 36 questões `A`–`E` (16 de fixação + 20 formato ENEM; 30 no banco `quiz` com gabarito exato 6A/6B/6C/6D/6E), 1 figura SVG Dark Mode (`n3-t06-multiplicacao-matrizes.svg`) e 24 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Combinatória com Restrições: Inclusão-Exclusão, Soluções Inteiras e Malhas** | `t07` | 5 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 2 figuras SVG Dark Mode (`n3-t07-*.svg`) e 30 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Probabilidade Multiestágio: Árvores, Bayes Intuitivo, Binomial e Valor Esperado** | `t08` | 5 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): 5 lições (`l01`–`l05`), 15 blocos teóricos, 10 exemplos resolvidos, 10 pegadinhas ENEM, 45 questões `A`–`E` (20 de fixação + 25 formato ENEM; 35 no banco `quiz` com gabarito exato 7A/7B/7C/7D/7E), 2 figuras SVG Dark Mode (`n3-t08-*.svg`) e 30 cartões em `ENEM::Matematica` (0 duplicatas globais) |
| **Reta Final do Nível 3** *(orientação)* | `tfim` | 1 | ✅ **Pronto e validado** (13/12, `--strict` 0 erros, 0 avisos): guia de fechamento de 8 min (`l01`), 3 blocos, 2 armadilhas gerais, 3 questões `practice`, 0 cartões Anki |
| **Exame de Progressão — Matemática Nível 3** | `mat-n3-exame` | — | ⏳ Frente dedicada pós-lições (`exams/progression/n3.json`, 24q / 72 min) |

---

## 5. Grade Detalhada Lição por Lição (`T00` a `TFIM`)

### `t00` — Comece por Aqui — Nível 3 *(Orientação · 1 lição · 0 cartões Anki)*

| ID | Lição (Tempo / Pomodoros) | Escopo do Guia e Exercícios de Prática |
| :--- | :--- | :--- |
| `mat-n3-t00-l01` | **Como dominar os tópicos de fronteira e chegar à faixa 900+ na TRI** (8 min · 1 Pom.) | Transição estratégica do Nível 2 para os itens de alta discriminação da TRI · Mapa dos 8 pilares do `n3` · Gestão do baralho unificado `ENEM::Matematica` (N1 + N2 + N3) · Equilíbrio entre profundidade analítica e tempo de prova. **3 questões `use: ["practice"]`**, **0 cartões Anki**. |

---

### `t01` — Funções Compostas, Inversas, por Partes e Modulares *(4 lições · Piloto N3)*

*Competências ENEM predominantes:* **C5 (H19, H20, H21, H22, H23)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n3-t01-l01` | **Composição de funções ($f(g(x))$) e transformações gráficas** (40 min · 2 Pom.) | Encadeamento $(f \circ g)(x) = f(g(x))$ (não comutativo) · Deslocamentos $f(x - h) + k$, reflexões $-f(x)$ e $f(-x)$ e escala vertical $a \cdot f(x)$ | **ENEM:** conversão encadeada de grandezas/moedas, translação de curvas experimentais e leitura de gráficos deslocados · **Pegadinhas:** deslocar $f(x - 2)$ para a esquerda em vez de para a direita · **SVG:** `n3-t01-transformacoes-graficas.svg`. |
| `mat-n3-t01-l02` | **Injetividade, sobrejetividade, bijetividade e função inversa ($f^{-1}$)** (40 min · 2 Pom.) | Teste da reta horizontal (injetora) · Bijetividade como condição de existência de $f^{-1}$ · Algoritmo de inversão (troca $x \leftrightarrow y$) e simetria em $y = x$ | **ENEM:** inversão de escalas termométricas, conversão reversa de fórmulas de produção e leitura direta de $f^{-1}(k)$ em gráficos/tabelas · **Pegadinhas:** confundir função inversa $f^{-1}(x)$ com inverso multiplicativo $1/f(x)$. |
| `mat-n3-t01-l03` | **Funções definidas por partes, tarifas progressivas e piso/teto** (35 min · 2 Pom.) | Definição por faixas de domínio · Cálculo de imposto progressivo e conta de água/energia por faixas (sem salto indevido nas faixas anteriores) · Função piso $\lfloor x \rfloor$ e teto $\lceil x \rceil$ | **ENEM:** campeão de incidência em tributação (IRPF), estacionamento por fração de hora e fretes escalonados · **Pegadinhas:** aplicar a alíquota da faixa mais alta sobre todo o valor em vez de apenas sobre o excedente! |
| `mat-n3-t01-l04` | **Função modular ($|f(x)|$), distância na reta real, equações e inequações** (40 min · 2 Pom.) | $|x - a| = d$ como distância na reta real · Reflexão da parte negativa no gráfico de $|f(x)|$ · Equação $|u| = k$ ($u = \pm k$) e inequações $|u| \le k$ vs. $|u| \ge k$ | **ENEM:** tolerância dimensional na indústria ($|L - L_0| \le \varepsilon$), margem de erro e reflexão gráfica · **Pegadinhas:** aceitar $k < 0$ em $|u| = k$ ou inverter o intervalo em $|u| \ge k$ · **SVG:** `n3-t01-funcao-modular.svg`. |

---

### `t02` — Funções Trigonométricas Periódicas e Identidades Aplicadas *(4 lições · Lote 1)*

*Competências ENEM predominantes:* **C2 (H7, H8)** e **C5 (H19, H20, H21, H22)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n3-t02-l01` | **Arcos côngruos, voltas completas e funções seno e cosseno** (40 min · 2 Pom.) | Redução de arcos $> 360^\circ$ ($2\pi$) e negativos · Domínio $\mathbb{R}$, imagem $[-1, 1]$ e período fundamental $2\pi$ de $\operatorname{sen} x$ e $\cos x$ | **ENEM:** posição angular após $k$ voltas e identificação visual entre senoide e cossenoide · **SVG:** `n3-t02-senoide-parametros.svg`. |
| `mat-n3-t02-l02` | **Parâmetros de $f(t) = A + B\operatorname{sen}(\omega t + \varphi)$: média, amplitude e período** (40 min · 2 Pom.) | Valor médio $A$, amplitude $|B|$, extremos $A \pm |B|$ e período $T = \frac{2\pi}{|\omega|}$ · Deslocamento de fase | **ENEM:** um dos tópicos mais característicos de questões difíceis do ENEM — reconstruir a lei a partir de máximo, mínimo e período · **Pegadinhas:** trocar $T = 2\pi/\omega$ por $T = 2\pi \cdot \omega$ ou confundir amplitude $|B|$ com altura total $2|B|$. |
| `mat-n3-t02-l03` | **Modelagem de fenômenos cíclicos: roda-gigante, marés e temperatura** (40 min · 2 Pom.) | Tradução de contexto físico em $(A, B, \omega, \varphi)$ · Determinação de instantes de máximo, mínimo e passagem pelo nível médio | **ENEM:** altura da cabine na roda-gigante, altura da maré em portos e ciclo anual de insolação · **SVG:** `n3-t02-roda-gigante-ciclo.svg`. |
| `mat-n3-t02-l04` | **Equações trigonométricas no ciclo, soma de arcos e arco duplo** (35 min · 2 Pom.) | Soluções em $[0, 2\pi]$ de $\operatorname{sen} x = k$ e $\cos x = k$ · $\operatorname{sen}(a \pm b)$, $\cos(a \pm b)$, $\operatorname{sen}(2a) = 2\operatorname{sen}a\cos a$ e $\cos(2a) = \cos^2 a - \operatorname{sen}^2 a$ | **ENEM:** ângulos de $15^\circ$ e $75^\circ$ e contagem de quantas vezes um fenômeno atinge certo patamar em um intervalo. |

---

### `t03` — Geometria Analítica I: Ponto, Reta, Posições Relativas e Distâncias *(5 lições · Lote 1)*

*Competências ENEM predominantes:* **C2 (H7, H8, H9)** e **C5 (H20, H21)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n3-t03-l01` | **Distância entre pontos, ponto médio, baricentro e alinhamento** (35 min · 2 Pom.) | $d_{AB} = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$, $M = \left(\frac{x_A+x_B}{2}, \frac{y_A+y_B}{2}\right)$ e $G = \left(\frac{\sum x}{3}, \frac{\sum y}{3}\right)$ · Colinearidade por declividade | **ENEM:** mapas em malha cartesiana, rotas de entrega e pontos equidistantes. |
| `mat-n3-t03-l02` | **Coeficiente angular, equações da reta e interseção** (40 min · 2 Pom.) | $m = \frac{\Delta y}{\Delta x} = \operatorname{tg}\theta$ · Equação ponto-declividade $y - y_0 = m(x - x_0)$, reduzida $y = mx + n$ e geral $ax + by + c = 0$ | **ENEM:** trajetórias lineares em radar, rampas e cruzamento de rotas · **SVG:** `n3-t03-reta-inclinacao.svg`. |
| `mat-n3-t03-l03` | **Paralelismo, perpendicularidade e simetria de ponto em relação a reta** (40 min · 2 Pom.) | Retas paralelas ($m_1 = m_2$), perpendiculares ($m_1 \cdot m_2 = -1$) e mediatriz de segmento | **ENEM:** malhas viárias ortogonais, reflexão óptica em espelhos planos e caminhos mínimos com reflexão. |
| `mat-n3-t03-l04` | **Distância de ponto a reta e área de triângulo por coordenadas** (40 min · 2 Pom.) | $d(P, r) = \frac{|ax_0 + by_0 + c|}{\sqrt{a^2 + b^2}}$ · Distância entre paralelas · Área de triângulo via determinante $A = \frac{1}{2}|D|$ | **ENEM:** distância mínima de uma cidade a uma rodovia/duto e área de lotes georreferenciados · **SVG:** `n3-t03-distancia-ponto-reta.svg`. |
| `mat-n3-t03-l05` | **Inequações lineares no plano e otimização em regiões viáveis** (40 min · 2 Pom.) | Semiplanos $ax + by + c \ge 0$ · Polígono viável e avaliação de função objetivo linear nos vértices (programação linear gráfica) | **ENEM:** maximização de lucro/produção sob restrições de orçamento e insumos · **SVG:** `n3-t03-regiao-viavel.svg`. |

---

### `t04` — Geometria Analítica II: Circunferência, Posições Relativas e Noções de Cônicas *(4 lições · Lote 2)*

*Competências ENEM predominantes:* **C2 (H7, H8, H9)** e **C5 (H21)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n3-t04-l01` | **Equação reduzida e geral da circunferência** (40 min · 2 Pom.) | $(x - x_0)^2 + (y - y_0)^2 = R^2$ · Completamento de quadrados para extrair centro $(x_0, y_0)$ e raio $R$ da forma geral | **ENEM:** zonas circulares de cobertura de sinal/Wi-Fi e rotatórias em mapas cartesianos · **SVG:** `n3-t04-circunferencia-analitica.svg`. |
| `mat-n3-t04-l02` | **Posições relativas: ponto–circunferência e reta–circunferência** (40 min · 2 Pom.) | Interior ($d < R$), fronteira ($d = R$) e exterior ($d > R$) · Comparação $d(C, r)$ vs. $R$ (secante, tangente, externa) | **ENEM:** verificar se um ponto está dentro do raio de alcance e trajetória tangente a uma zona restrita. |
| `mat-n3-t04-l03` | **Posições relativas entre duas circunferências e alcance de antenas** (35 min · 2 Pom.) | Comparação de $d(C_1, C_2)$ com $R_1 + R_2$ e $|R_1 - R_2|$ (exteriores, tangentes, secantes, interiores) | **ENEM:** engrenagens tangentes, sobreposição de cobertura de torres de celular e radares. |
| `mat-n3-t04-l04` | **Reconhecimento de cônicas no ENEM: elipse, parábola e hipérbole** (40 min · 2 Pom.) | Secções planas de um cone duplo · Definição focal da elipse ($PF_1 + PF_2 = 2a$, $a^2 = b^2 + c^2$) e propriedade refletora da parábola | **ENEM:** antenas parabólicas, órbitas planetárias elípticas e corte oblíquo em cilindros/cones · **SVG:** `n3-t04-conicas-secoes.svg`. |

---

### `t05` — Geometria Espacial de Fronteira: Semelhança 3D, Troncos, Sólidos Inscritos e Geodésicas *(5 lições · Lote 2)*

*Competências ENEM predominantes:* **C2 (H7, H8, H9)** e **C3 (H11, H14)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n3-t05-l01` | **Secções transversais e semelhança 3D ($k$, $k^2$, $k^3$)** (40 min · 2 Pom.) | Razão linear $k = h/H$, razão de áreas $k^2$ e razão de volumes $k^3$ · Nível de líquido em taças cônicas e pirâmides parciais | **ENEM:** campeão entre os itens difíceis — encher uma taça cônica até metade da altura corresponde a apenas $1/8$ do volume! · **SVG:** `n3-t05-semelhanca-3d.svg`. |
| `mat-n3-t05-l02` | **Tronco de pirâmide e tronco de cone: áreas e volumes** (45 min · 2 Pom.) | $V_{\text{tronco}} = \frac{h}{3}(A_B + \sqrt{A_B A_b} + A_b)$ e $V_{\text{cone}} = \frac{\pi h}{3}(R^2 + Rr + r^2)$ · $A_L = \pi(R + r)g$ e método da diferença de volumes | **ENEM:** baldes, copos descartáveis, abajures, vasos e caixas-d'água tronco-cônicas · **SVG:** `n3-t05-tronco-cone.svg`. |
| `mat-n3-t05-l03` | **Sólidos inscritos e circunscritos** (40 min · 2 Pom.) | Esfera inscrita no cubo ($2R = a$), esfera circunscrita ao cubo ($2R = a\sqrt{3}$), cilindro na esfera ($4R^2 = 4r^2 + h^2$) e taxa de aproveitamento volumétrico | **ENEM:** embalagens de bolas de tênis, corte de peças cilíndricas a partir de blocos cúbicos/esféricos · **SVG:** `n3-t05-solidos-inscritos.svg`. |
| `mat-n3-t05-l04` | **Caminhos mínimos (geodésicas) sobre superfícies planificadas** (40 min · 2 Pom.) | Planificação da superfície lateral de cubos, prismas, cilindros e cones + reta de Pitágoras/Lei dos Cossenos | **ENEM:** inseto ou cabo percorrendo o menor trajeto externo entre dois pontos de uma caixa ou tubo · **SVG:** `n3-t05-caminho-minimo-planificado.svg`. |
| `mat-n3-t05-l05` | **Sólidos de revolução e Princípio de Cavalieri** (40 min · 2 Pom.) | Rotação de retângulo (cilindro), triângulo retângulo (cone) e trapézio (tronco) em torno de eixo · Equivalência volumétrica por secções de mesma área | **ENEM:** peças torneadas em torno mecânico, sólidos compostos por rotação e pilhas inclinadas de moedas/folhas. |

---

### `t06` — Matrizes Aplicadas, Determinantes e Sistemas Lineares 3×3 *(4 lições · Lote 3)*

*Competências ENEM predominantes:* **C1 (H3)**, **C5 (H21)** e **C6 (H24, H25)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n3-t06-l01` | **Matrizes como tabelas de dados: leitura $a_{ij}$, transposta e operações lineares** (35 min · 2 Pom.) | Organização $m \times n$, matriz transposta $A^T$, matriz identidade $I_n$, soma e multiplicação por escalar | **ENEM:** leitura de tabelas de distâncias, matrizes de vendas mensais e simetria $a_{ij} = a_{ji}$. |
| `mat-n3-t06-l02` | **Multiplicação de matrizes aplicada a custos, estoque e conectividade** (40 min · 2 Pom.) | Condição de compatibilidade $(m \times p) \cdot (p \times n) = (m \times n)$ · Produto linha $\times$ coluna e não comutatividade ($AB \neq BA$) | **ENEM:** cálculo matricial de custo total de receitas/insumos e contagem de rotas em 2 etapas ($A^2$) · **SVG:** `n3-t06-multiplicacao-matrizes.svg`. |
| `mat-n3-t06-l03` | **Determinantes $2 \times 2$ e $3 \times 3$ (Regra de Sarrus)** (40 min · 2 Pom.) | $\det(2\times 2) = ad - bc$ · Regra de Sarrus para $3 \times 3$ · Propriedades úteis (troca de linhas, linha multiplicada por $k$, $\det(kA) = k^n\det A$) | **ENEM:** critério de inversibilidade ($\det A \neq 0$) e verificação rápida de solução única em sistemas. |
| `mat-n3-t06-l04` | **Sistemas lineares $3 \times 3$: escalonamento, classificação e modelagem** (40 min · 2 Pom.) | Escalonamento de Gauss para 3 variáveis · Classificação (SPD, SPI, SI) · Estratégia de soma/subtração rápida sem resolver tudo quando o comando pede $x + y + z$ | **ENEM:** misturas de 3 ingredientes, combos de produtos e circuitos/fluxos com 3 incógnitas. |

---

### `t07` — Combinatória com Restrições: Inclusão-Exclusão, Soluções Inteiras e Malhas *(5 lições · Lote 3)*

*Competências ENEM predominantes:* **C1 (H2, H3, H4)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n3-t07-l01` | **Princípio da Inclusão-Exclusão com 3 conjuntos ($|A \cup B \cup C|$)** (40 min · 2 Pom.) | $|A \cup B \cup C| = \sum |A| - \sum |A \cap B| + |A \cap B \cap C|$ · Preenchimento do diagrama de 3 círculos do miolo para fora | **ENEM:** pesquisas de mercado com 3 produtos e contagem de divisibilidade múltipla · **SVG:** `n3-t07-venn-3-conjuntos.svg`. |
| `mat-n3-t07-l02` | **Combinação completa (estrelas e barras) e soluções inteiras** (40 min · 2 Pom.) | Soluções inteiras não negativas de $x_1 + \dots + x_k = n$: $CR_{k,n} = C_{n + k - 1,\, k - 1}$ · Ajuste por substituição para $x_i \ge 1$ | **ENEM:** compra de $n$ doces/frutas entre $k$ tipos com repetição e distribuição de itens idênticos em caixas distintas. |
| `mat-n3-t07-l03` | **Partição em grupos indistinguíveis e restrições cruzadas** (40 min · 2 Pom.) | Divisão de $2n$ pessoas em $k$ grupos iguais sem rótulo (dividir por $k!$ para evitar supercontagem de rótulos) · Duplas proibidas e restrições cruzadas | **ENEM:** formação de chaves/partidas simultâneas e divisão de turmas/times de mesmo tamanho sem hierarquia. |
| `mat-n3-t07-l04` | **Caminhos mínimos em malhas com passagem obrigatória e obstáculos** (40 min · 2 Pom.) | Multiplicação de trechos ($A \to P \to B$) para passagem obrigatória · Complementar ($A \to B$ menos $A \to X \to B$) para evitar $1$ ou $2$ pontos bloqueados | **ENEM:** mapas urbanos com obras/interdições e rotas em tabuleiros · **SVG:** `n3-t07-malha-obstaculos.svg`. |
| `mat-n3-t07-l05` | **Triângulo de Pascal e identidades binomiais na contagem** (35 min · 2 Pom.) | Relação de Stifel $\binom{n}{p} + \binom{n}{p+1} = \binom{n+1}{p+1}$, soma da linha $\sum \binom{n}{p} = 2^n$ e caminho em grades triangulares | **ENEM:** leitura estrutural de coeficientes binomiais e contagem aditiva passo a passo em malhas irregulares. |

---

### `t08` — Probabilidade Multiestágio: Árvores, Bayes Intuitivo, Binomial e Valor Esperado *(5 lições · Fechamento N3)*

*Competências ENEM predominantes:* **C7 (H27, H28, H29, H30)**.

| ID | Lição (Tempo / Pomodoros) | Teoria e Equações Nucleares (máx. 4 blocos) | Aplicações ENEM, Pegadinhas (`enemTraps`) e SVGs |
| :--- | :--- | :--- | :--- |
| `mat-n3-t08-l01` | **Árvores de probabilidade multiestágio e Probabilidade Total** (40 min · 2 Pom.) | Multiplicação ao longo dos ramos e soma dos caminhos favoráveis: $P(E) = \sum P(B_i)P(E \mid B_i)$ | **ENEM:** urnas em 2 estágios, produção dividida entre 3 fábricas com taxas distintas de defeito · **SVG:** `n3-t08-arvore-probabilidade.svg`. |
| `mat-n3-t08-l02` | **Teorema de Bayes intuitivo (inversão de condicional)** (40 min · 2 Pom.) | $P(B_k \mid E) = \frac{P(B_k)P(E \mid B_k)}{\sum P(B_i)P(E \mid B_i)}$ via árvore ou tabela de 1 000 casos simulados | **ENEM:** 'sabendo que a peça veio defeituosa, qual a chance de ter saído da máquina A?' e falsos positivos em exames médicos. |
| `mat-n3-t08-l03` | **Distribuição Binomial no ENEM ($C_{n,k}\, p^k (1 - p)^{n-k}$)** (40 min · 2 Pom.) | $n$ ensaios independentes de Bernoulli (sucesso $p$, fracasso $1 - p$) · Contagem das ordens via $C_{n,k}$ e cálculo de 'pelo menos $k$ sucessos' | **ENEM:** questões difíceis clássicas — acertar exatamente $k$ chutes, defeitos em amostra independente e genética · **SVG:** `n3-t08-distribuicao-binomial.svg`. |
| `mat-n3-t08-l04` | **Valor esperado (esperança matemática) e decisão sob incerteza** (40 min · 2 Pom.) | $E(X) = \sum x_i \cdot p_i$ · Comparação de retorno esperado líquido em jogos, seguros, planos de garantia e investimentos | **ENEM:** decidir qual proposta/seguro/aposta oferece melhor ganho médio esperado a longo prazo. |
| `mat-n3-t08-l05` | **Síntese de alta complexidade: quartis, boxplot e estatística integrada** (35 min · 2 Pom.) | Leitura de quartis ($Q_1, Q_2, Q_3$), intervalo interquartil ($IQR = Q_3 - Q_1$), boxplot e integração com probabilidade e desvio-padrão | **ENEM:** interpretação de distribuições assimétricas, outliers e comparação multi-indicador de cenários reais. |

---

### `tfim` — Reta Final do Nível 3 *(Orientação · 1 lição · 0 cartões Anki)*

| ID | Lição (Tempo / Pomodoros) | Escopo do Guia e Exercícios de Prática |
| :--- | :--- | :--- |
| `mat-n3-tfim-l01` | **Checklist Final de Matemática (N1+N2+N3) e Estratégia para Simulados de 45 Questões** (8 min · 1 Pom.) | Auditoria global das 114 lições de Matemática · Gestão do bloco completo de 45 questões em ~2h15–2h30 no 2º dia do ENEM · Manutenção dos 648 cartões no Anki (`ENEM::Matematica`) · Critérios futuros do `mat-n3-exame` e transição opcional para `especiais/`. **3 questões `use: ["practice"]`**, **0 cartões Anki**. |
