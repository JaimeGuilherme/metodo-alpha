# Grade da Série Básico (JLPT N5) — Japonês

Aprovada em 28/11/2026 (Chat 2). Substitui os 6 Tópicos provisórios do demo. Estrutura técnica em `ARQUITETURA-CORE.md`.

## Números
| Item | Total |
| --- | --- |
| Tópicos | 9 de estudo + 2 guias de orientação (T00 e T10, sem Desafio e sem cartões) |
| Lições | 72 de estudo (8 de integração, com diálogos longos; o T4 passou de 8 para 10) + 2 de orientação |
| Kana | 157 (hiragana 75 + katakana 82, com sonoros, pequenos e katakana estendido) |
| Kanji | 104 (lista clássica do N5), todos ensinados até o T7 |
| Vocabulário | 792 palavras (registro global) |
| Avaliações | 9 Desafios + Exame de Progressão `basico` + Simulado JLPT N5 em tamanho oficial |

## Status de produção
| Tópico | Lições | Status |
| --- | --- | --- |
| T00 Comece por Aqui (orientação) | 1 | ✅ Pronto e validado: guia de 5 min (ritmo diário, Pomodoro, 2 subbaralhos, Desafios/Exame/Simulado), 5 exercícios de fixação, sem Desafio, 0 cartões |
| T1 Hiragana | 10 | ✅ Pronto e validado (0 erros, 0 avisos): 75 kana, 100 vocábulos, 126 questões no banco do Desafio |
| T2 Katakana | 10 | ✅ Pronto e validado (0 erros, 0 avisos): 82 kana, 96 vocábulos, 132 questões no banco do Desafio |
| T3 Apresentações | 6 | ✅ Pronto e validado (0 erros, 0 avisos): 22 kanji, 72 vocábulos, 10 diálogos, 84 questões no banco do Desafio |
| T4 Números, Horas e Compras | 10 | ✅ Pronto e validado (0 erros, 0 avisos): 31 kanji, 115 vocábulos, 11 diálogos, 130 questões no banco do Desafio |
| T5 Rotina: verbos -ます | 8 | ✅ Pronto e validado (0 erros, 0 avisos): 20 kanji, 90 vocábulos, 10 diálogos (inclui um diário narrado), 104 questões no banco do Desafio. A lição demo "Verbos -ます + を" foi reescrita como `basico-t5-l1` |
| T6 Descrevendo o Mundo | 8 | ✅ Pronto e validado (0 erros, 0 avisos): 27 kanji, 92 vocábulos, 9 diálogos, 104 questões no banco do Desafio |
| T7 Forma て e Pedidos | 8 | ✅ Pronto e validado (0 erros, 0 avisos): 4 kanji (足目口耳) — **104/104 kanji do N5 concluídos** —, 89 vocábulos, 9 diálogos, 104 questões no banco do Desafio |
| T8 Forma ない, forma た e Desejos | 6 | ✅ Pronto e validado (0 erros, 0 avisos): sem kanji novos (revisão dos 104), 66 vocábulos, 7 diálogos, 78 questões no banco do Desafio |
| T9 Razões, Opiniões e Conversa Casual | 6 | ✅ Pronto e validado (0 erros, 0 avisos): sem kanji novos, 72 vocábulos, 7 diálogos (inclui um aviso falado do professor), leitura estilo JLPT (bilhetes, avisos, e-mail), 78 questões no banco do Desafio — **Série Básico: 72/72 lições** |
| T10 Reta Final N5 (orientação) | 1 | ✅ Pronto e validado: guia de 3 min (marco do N5, estratégia de tempo e escuta para o Exame e o Simulado de 90 min, N4), 3 exercícios de fixação, sem Desafio, 0 cartões |
| Exame de Progressão | — | ✅ Pronto e validado (0 erros, 0 avisos): `exams/progression/basico.json`, 3 seções com mínimo, 55 questões por tentativa em 65 min, banco de 608 questões (580 da Série + 12 de leitura longa + 16 de escuta longa) |
| Simulados JLPT N5 #1 e #2 | — | ✅ Prontos e validados (0 erros, 0 avisos): tamanho oficial (67 questões, 20/40/30 min, pontuação 80/180 com mínimos 38 e 19), 28 figuras SVG |

## Regras de produção (todas as lições)
- **Itens novos ≤ 20 por lição** (vocabulário + caracteres): lição com 10 kana leva até 10 vocábulos; lição com até 6 kanji leva até 12. Máx. 3 pontos de gramática.
- **Progressão de escrita:** cada lição só usa kana já ensinados (até a própria lição). **Kanji só depois de ensinados** (na própria lição ou antes) e sempre com `{base|leitura}`; antes disso, a palavra vai em kana (ex.: がくせい no T3-l1, {学生|がくせい} a partir do T3-l2). Kanji sem furigana só nas questões de leitura de kanji. Palavra com algum kanji fora da lista N5 fica inteira em kana (えいご, いしゃ, わたし), com exceção das formas escolares 子ども, 友だち e 月よう日 (曜 fora do N5). Telefones e horários de funcionamento podem vir em algarismos, com `audio.ttsText` para a leitura certa.
- **Lição com kanji:** `introduces.phoneticUnits` = kanji da lição (alimenta o furigana progressivo); cada kanji com significado, leituras on/kun, traços e exemplos.
- **Vocábulo novo entra uma única vez** em toda a Série (registro global `_producao/registro-n5.json`; a checagem compara escrita e leitura). Se o kanji dele for ensinado depois, a palavra aparece nos exemplos do cartão do kanji e passa a ser escrita em kanji + furigana nas frases.
- **Exercícios:** 10 a 14 por lição, ≥ 8 no banco do Desafio (`quiz`). Escuta com a alternativa certa idêntica ao áudio.
- **Anki:** frases e falas → `Japones::Frases`; vocabulário e caracteres → `Japones::Kanji_e_Kana`. Nas lições de kana, as "frases" de cada palavra servem só de áudio e não viram cartão de frase. A partir do T3, toda frase do banco é uma frase completa (termina em 。？！) e todas vão para Frases (`sentences: "all"`), junto com as falas dos diálogos.
- **Situações:** em todas as lições a partir do T3 (verificado pelo validador) e nas lições de integração. Elenco fixo do N5: Ana e Pedro (brasileiros), Prof. Yamada, a Sra. Yamada (esposa dele, família anfitriã da Ana) e a filha Yui, Yamakawa (veterano), Sr. Suzuki (médico) e Sra. Sato (professora de japonês).
- **Verbos:** entram como vocábulo na forma -ます (食べます), com a forma de dicionário na nota; a forma de dicionário é ensinada no T7.
- **Desafios:** T1 e T2 com 20 questões, 80%, 15 min; T3 a T9 com 25 questões, 70%, 20 min. Banco ≥ 3 × questões.
- **Acesso:** todas as lições com `access: "free"` até o Chat 4 definir a amostra grátis.
- **Validação:** `tools/validate.ts` (schema Zod v3 + carga cognitiva + progressão de escrita + unicidade do vocabulário + bancos).

## Grade

### T00 — Comece por Aqui (orientação, 1)
| # | Lição | Conteúdo |
| --- | --- | --- |
| 1 | Como estudar pelo Método Alpha (~5 min) | Ritmo diário (Anki → lição → Prática → cartões), Cronograma, furigana progressivo · Pomodoro e os 2 subbaralhos · Prática, Desafios, Exame de Progressão e Simulado |

### T1 — Hiragana (10)
| # | Lição | Caracteres | Gramática / foco |
| --- | --- | --- | --- |
| 1 | Vogais | あいうえお (5) | Três sistemas de escrita; vogais e vogal longa |
| 2 | Fileiras K e S | か〜そ (10) | Fileiras; し |
| 3 | Fileiras T e N | た〜の (10) | ち/つ; sinais parecidos |
| 4 | Fileiras H e M | は〜も (10) | ふ; ぬ×め, は×ほ |
| 5 | Fileiras Y e R | や〜ろ (8) | "r" japonês; る×ろ, れ×ね |
| 6 | わ, を, ん e っ | わをんっ (4) | ん; consoante dupla; vogais longas |
| 7 | Sonoros G e Z | が行・ざ行 (10) | Dakuten; pares surdo × sonoro |
| 8 | Sonoros D e B | だ行・ば行 (10) | ぢ/づ e rendaku |
| 9 | P e combinações | ぱ行 + ゃゅょ (8) | Handakuten; きゃ, しゅ… |
| 10 | Integração: saudações | — | は/へ/を como partículas; educado × casual |

### T2 — Katakana (10)
| # | Lição | Caracteres | Foco |
| --- | --- | --- | --- |
| 1 | ア〜コ | 10 | Quando se usa katakana |
| 2 | サ〜ト | 10 | シ×ツ, ソ×ン |
| 3 | ナ〜ホ | 10 | — |
| 4 | マ〜ヨ + ー | 9 | Alongamento ー |
| 5 | ラ〜ン + ッ | 9 | ン e ッ em estrangeirismos |
| 6 | Sonoros 1 | ガ行・ザ行 (10) | — |
| 7 | Sonoros 2 | ダ行・バ行 (10) | — |
| 8 | パ e combinações | パ行 + ャュョ (8) | — |
| 9 | Katakana estendido | ァィゥェォ + ヴ (6) | ファ, ティ, シェ, ジェ… |
| 10 | Integração: seu nome, o Brasil e o cardápio | — | Transcrever nomes em português |

### T3 — Apresentações e Primeiros Contatos (6)
| # | Lição | Kanji | Gramática |
| --- | --- | --- | --- |
| 1 | Eu sou… | 人 日 本 | NはNです · じゃありません · 〜か |
| 2 | Estudantes, professores e sobrenomes | 学 生 先 山 川 田 | の · も · さん e sufixos |
| 3 | Isto e aquilo | 何 名 前 | これ/それ/あれ/どれ · この/その/あの/どの · だれ/なん |
| 4 | Países, línguas e empresas | 国 語 社 会 | ここ/そこ/あそこ/どこ · 〜語/〜人 · origem com の |
| 5 | Família e amigos | 父 母 子 友 男 女 | Família própria × dos outros · と · や〜など |
| 6 | Integração: autoapresentação | — | ね/よ · はじめまして/よろしく |

### T4 — Números, Horas e Compras (10) — ampliado de 8 para 10 no Chat 2
Os números de 6 a 10 foram para a l2 (para não ensinar 六〜十 antes do kanji) e as palavras de tempo e os contadores ganharam lições próprias, para caber no limite de 12 vocábulos.

| # | Lição | Kanji | Gramática |
| --- | --- | --- | --- |
| 1 | Números de 0 a 5, 〜ばん e contas | 一 二 三 四 五 | 0–5 (よん/し) · 〜ばん/何ばん · たす/ひく |
| 2 | Números de 6 a 100 e telefone | 六 七 八 九 十 百 | 6–10 · dezenas e さんびゃく/ろっぴゃく · telefone |
| 3 | Milhares, preços e compras | 千 万 円 店 | 千/万 (blocos de 4 zeros) · いくらですか · 〜をください |
| 4 | Que horas são? | 時 分 半 今 午 後 | 〜時〜分 (よじ, しちじ, くじ) · 午前/午後 · 〜から〜まで |
| 5 | Dias da semana e でした | 月 火 水 木 金 土 | 〜よう日 · 今日/あした/きのう · でした/じゃありませんでした |
| 6 | Datas: meses, dias do mês e ano | 年 | 〜月 (しがつ, くがつ) · ついたち…はつか · 〜年, 何月何日 |
| 7 | Esta semana, este ano | 週 毎 | 先〜/今〜/らい〜 · 毎〜 · いつ |
| 8 | Contadores 1: 〜つ | — | ひとつ…とお · posição do número · いくつ |
| 9 | Contadores 2 e duração | 間 | 〜人 (ひとり, ふたり, よにん) · まい/本/さつ · 〜時間/〜週間/〜か月 |
| 10 | Integração: restaurante e loja de conveniência | — | 〜に します · おねがいします, ぜんぶで, 〜で (pagar) |

### T5 — Rotina: Verbos em -ます (8)
| # | Lição | Kanji | Gramática |
| --- | --- | --- | --- |
| 1 | Verbos -ます + を | 食 飲 見 | ます/ません · を · なにを |
| 2 | Ir, vir e voltar | 行 来 車 電 駅 | へ/に · で (meio) · と (companhia) |
| 3 | Onde e quando | 校 休 | で (local da ação) · に (tempo) · 〜ごろ |
| 4 | Passado | 読 書 聞 | ました/ませんでした · tempo passado |
| 5 | Convites | 話 言 | ませんか · ましょう · ましょうか |
| 6 | Frequência | 出 入 立 | よく/ときどき/あまり/ぜんぜん · が (mas) |
| 7 | Ir fazer algo | 買 魚 | Radical + に行きます · に会う/に乗る |
| 8 | Integração: um dia na vida | — | そして/それから |

### T6 — Descrevendo o Mundo (8)
| # | Lição | Kanji | Gramática |
| --- | --- | --- | --- |
| 1 | Adjetivos い | 大 小 高 安 新 古 | くないです · adj. + subst. · とても |
| 2 | Adjetivos な, clima e natureza | 天 気 雨 空 花 | な + subst. · negativo · あまり〜ない |
| 3 | Passado dos adjetivos | 多 少 白 長 | かった/くなかった · でした · どうでしたか |
| 4 | Gostos e habilidades | 上 下 手 | が好き/上手 · どんな · 〜は〜が |
| 5 | Existe, há | 中 外 右 左 | あります/います · に〜があります · posições |
| 6 | No mapa | 東 西 南 北 道 | 〜は〜にあります × 〜に〜があります · ちかく |
| 7 | Contadores 3 | — | 匹/台/杯/回/歳/階 · ぐらい · 〜が〜つあります |
| 8 | Integração: minha casa e meu bairro | — | — |

O título da T6-l7 passou de "Contadores 2" para **"Contadores 3"** em 29/11/2026 (Chat 3), porque a T4-l9 já se chama "Contadores 2". O arquivo da lição no pacote será atualizado na integração do A1 (ver `ARQUITETURA-CORE.md`).

### T7 — Forma て e Pedidos (8)
| # | Lição | Kanji | Gramática |
| --- | --- | --- | --- |
| 1 | Grupos de verbos | — | Grupos 1/2/3 · forma de dicionário |
| 2 | Construindo a forma て | — | って/んで/いて/いで/して · 行って |
| 3 | Pedidos | 足 目 口 耳 | てください · をください × てください |
| 4 | Andamento e estado | — | ています · estado e hábito |
| 5 | Permissão e proibição | — | てもいいですか · てはいけません |
| 6 | Sequência de ações | — | 〜て、〜て · てから |
| 7 | Adjetivos na forma て e mudanças | — | くて/で · くなる/になる |
| 8 | Integração: na estação e no médico | — | — |

### T8 — Forma ない, forma た e Desejos (6)
| # | Lição | Gramática |
| --- | --- | --- |
| 1 | Forma ない | Conjugação · ないでください |
| 2 | Desejos | たい/たくない · がほしい |
| 3 | Comparações | より · どちらが/ほうが · 〜の中で〜がいちばん |
| 4 | Forma た | Conjugação · たり〜たりする |
| 5 | Antes, depois e quando | 前に · た後で · とき |
| 6 | Integração: planejando uma viagem | — |

### T9 — Razões, Opiniões e Conversa Casual (6)
| # | Lição | Gramática |
| --- | --- | --- |
| 1 | Razões e contraste | から · どうして · が/けど |
| 2 | Forma comum (casual) | Verbos · adjetivos e だ · perguntas casuais |
| 3 | Já, ainda e indefinidos | もう/まだ〜ていません · なにか/だれか · なにも/だれも〜ない |
| 4 | Suposição e conselho | でしょう · たほうがいい · ながら |
| 5 | Limites e quantidades | だけ · しか〜ない · 〜中/〜じゅう |
| 6 | Integração: leitura estilo JLPT + conversa casual | Bilhetes, avisos e e-mails |

### T10 — Reta Final N5 (orientação, 1)
| # | Lição | Conteúdo |
| --- | --- | --- |
| 1 | Parabéns e estratégia de prova (~3 min) | Números do N5 (calculados do conteúdo) · tempo por seção (20/40/30 min), nota mínima, nada em branco, escuta · próximo passo: N4 |

**Tópicos de orientação** (`kind: "orientation"`): sem Desafio, sem itens novos, 0 cartões no Anki, 2 a 5 exercícios só de Prática (fora do banco do Desafio e do Exame), até 10 min por lição. Ficam concluídos ao terminar a lição e não bloqueiam o Tópico seguinte.

## Avaliações da Série
- **Exame de Progressão** (`exams/progression/basico.json`, id `basico-exame`, gerado por `tools/gen_exam.py`):
  | Seção | Questões por tentativa | Tempo | Banco | Mínimo |
  | --- | --- | --- | --- | --- |
  | 文字・語彙 (vocabulário e escrita) | 20 | 15 min | 160: leitura de kanji, kanji certo e significado | 24/60 |
  | 文法・読解 (gramática e leitura) | 20 | 30 min | 339: gramática, ordenação, leituras das lições + 6 textos longos (12 questões) | 24/60 |
  | 聴解 (escuta) | 15 | 20 min | 109: escutas com pergunta das lições + 8 diálogos longos, 6 respostas rápidas (即時応答) e 2 "o que dizer" (発話表現) | 24/60 |
  - Aprovação: 108/180 (60%) **e** o mínimo em cada seção. Total: 55 questões em 65 min; XP 100.
  - **Sorteio de toda a Série materializado:** o gerador copia as questões `quiz` de T3–T9 para o banco de cada seção (ids `t5l3-e7`), já classificadas por seção. Ditado, "qual frase você ouviu" e tradução ficam só nos Desafios. Rode `gen_exam.py` de novo sempre que uma lição mudar.
  - Banco próprio: leitura longa `dk-*` (bilhete, aviso de lixo, diário, e-mail, quadro de horários, texto de opinião) e escuta longa `ck-*` (pergunta antes e depois do diálogo, como no JLPT). Prefixo `resp-` = escuta em que a resposta **não** está no áudio (即時応答/発話表現); é a única exceção à regra "a resposta certa aparece no áudio".
  - O validador (`--exam`) confere: escrita (só os 104 kanji, sempre com furigana), banco ≥ 3 × draw por seção, cada questão em uma só seção, mínimo ≤ máximo, soma dos tempos ≤ tempo total, escala e corte coerentes, escuta com `maxPlays`.
- **Simulados JLPT N5 #1 e #2** (`exams/mock/jlpt-n5-1.json`, `jlpt-n5-2.json`, gerados por `tools/gen_simulado.py`; figuras por `tools/gen_figures.py`):
  | Parte | もんだい | Questões | Tempo |
  | --- | --- | --- | --- |
  | 言語知識（文字・語彙） | 漢字読み 7 · 表記 5 · 文脈規定 6 · 言い換え類義 3 | 21 | 20 min |
  | 言語知識（文法）・読解 | 文法 9 · 文の組み立て 4 · 文章の文法 4 · 短文 2 · 中文 2 · 情報検索 1 | 22 | 40 min |
  | 聴解 | 課題理解 7 · ポイント理解 6 · 発話表現 5 · 即時応答 6 | 24 | 30 min |
  - Pontuação oficial: 文字・語彙 + 文法・読解 = 0–120 (mín. 38), 聴解 0–60 (mín. 19), aprovação 80/180 (`scoreGroups`).
  - Provas fixas, na ordem oficial; escuta uma vez só; 発話表現/即時応答 com as alternativas faladas (1, 2, 3).
  - Figuras SVG só onde a prova real usa imagem: 4 questões com alternativas em figura, 2 com figura numerada (quarto, mapa) e as 10 cenas do 発話表現. Todas com descrição (`alt`) e no padrão validado.
  - Conteúdo inédito (não repete questões das lições nem do Exame), com o elenco do curso.
