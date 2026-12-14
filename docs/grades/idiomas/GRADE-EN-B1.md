# Grade do Nível Intermediário (CEFR B1 / B1 Preliminary) — Inglês

**Grade aprovada em 08/12/2026** (decisões D1 a D8 aprovadas integralmente, seguindo as recomendações). Este arquivo é a **fonte do status de produção do inglês B1**, como o `GRADE-EN-A2.md` é do A2.

## Status de produção

| Entrega | Conteúdo | Lições | Status |
| --- | --- | --- | --- |
| Piloto | T00 + T1, esqueleto do pacote, `build.py`, validador e suíte negativa | 7 | **entregue em 08/12/2026**: 62 vocábulos, PVs 46–50, `--strict` 0/0, teste negativo 131/131 |
| Lote 1 | T2 a T4 | 18 | **entregue em 13/12/2026**: 191 vocábulos (253 acumulados), PVs 51–60, `--strict` 0/0, teste negativo 153/153 |
| Lote 2 | T5 a T7 | 18 | **entregue em 13/12/2026**: 177 vocábulos (430 acumulados), PVs 61–69, `--strict` 0/0, teste negativo 180/180 |
| Lote 3 | T8 a T10 | 18 | **entregue em 13/12/2026**: 186 vocábulos (616 acumulados), PVs 70–79, `--strict` 0/0, teste negativo 204/204 |
| Lote 4 | T11 a T13 | 18 | **entregue em 13/12/2026**: 178 vocábulos (794 acumulados), PVs 80–86, `--strict` 0/0, teste negativo 225/225 |
| Lote 5 | T14, T15 e fechamento (T16, Exame, 2 Simulados, auditoria) | 13 | **entregue em 14/12/2026**: 111 vocábulos (905 acumulados), PVs 87–90 (trilha B1 46–90 fechada), Exame com banco de 1.811 questões (44 próprias), 2 Simulados com 57 questões e 21 SVGs cada, `--strict` 0/0, teste negativo 268/268 |

**Nível Intermediário (B1) concluído em 14/12/2026:** 92 lições (T00 + T1 a T15 com 6 lições cada + T16), 905 vocábulos, 1.303 frases, 181 diálogos (1.538 falas), 1.080 exercícios, 45 phrasal verbs (46 a 90), Exame de Progressão `intermediario-exame` e Simulados `b1-preliminary-1` e `b1-preliminary-2`.

Notas do fechamento:
- Phrasal verbs 87–90 seguem a trilha aprovada (*sort out*, *point out*, *bring back*, *catch up (with)*). *Carry on* e *log out* ficam como reservas R1/R2 e abrem o B2 no item 91 (anunciado no T16). *Cheer up* já foi ensinado no T8, e *look after* é do A1.
- O 3º condicional continua B2 (D1): o T15-l2 consolida só o 1º e o 2º condicional e avisa que o 3º vem no B2. *In spite of* / *despite* seguem barrados e anunciados como B2 no T14-l2.
- Speaking segue a numeração oficial (Parte 1 entrevista, Parte 2 foto, Parte 3 tarefa colaborativa, Parte 4 discussão); a linha do T15-l4 abaixo foi corrigida de "Parte 3" para "Parte 2".

- A voz convidada "mãe do Sam" (D5) se chama **Carmen** (id `carmen`).
- Continuidade direta do `GRADE-A1.md` e do `GRADE-EN-A2.md`: mesmo elenco, mesmas regras de produção, trilha `phrasal-verbs` a partir do **46** (o T11 do A2 já anuncia ao aluno que *get together* e *go on* abrem o trecho B1).
- Terminologia (regra global): para o aluno, **Nível Intermediário** (no schema continua `series`); o produto é o **Método Alpha**, um guia autodidata, nunca "curso".
- Produção proposta em `content/idiomas/ingles/b1/` (fontes Python, gerador e validador próprios, partindo de cópias dos do A2; A1 e A2 só leitura).

## Números do Nível

| Item | A1 (real) | A2 (real) | B1 (proposta) |
| --- | --- | --- | --- |
| Tópicos | 9 + 2 guias | 10 + 2 guias | **15 de estudo + 2 guias** (T00 e T16) |
| Lições | 47 + 2 | 53 + 2 | **90 de estudo** (15 de integração) **+ 2 de orientação = 92** |
| Vocábulos novos | 505 | 458 | **≈ 900–980** (≈ 1.860–1.940 acumulados; ver D2) |
| Phrasal verbs | 20 (1–20) | 25 (21–45) | **45 (46–90) + 2 de reserva** |
| Pontos de gramática | 122 | 117 | ≈ 230 (máx. 3 por lição) |
| Avaliações | — | — | 15 Desafios + Exame de Progressão + 2 Simulados no formato do B1 Preliminary |

- O teto por lição não muda: 12 vocábulos, 3 pontos de gramática, 20 itens novos por dia. Com 75 lições normais a ~12 e 15 integrações a ~5, o máximo realista é ≈ 975 vocábulos. Chegar aos ≈ 2.000 acumulados da tabela da seção 11 do `ARQUITETURA-CORE.md` pediria ≈ 8–10 lições a mais (D2).
- **Base do vocabulário:** *English Vocabulary Profile* em B1 (e A2 que o A2 do Método não cobriu). Item sem nível A1/A2/B1 confirmado não entra. Sentido novo de forma já ensinada (*take off* do avião, *fit* "caber", *mean* "maldoso") vai na nota do cartão original, nunca como item novo.

## Linha do tempo e elenco (janeiro a dezembro de 2028)

O A2 termina em 12/12/2027 (29 anos do Rafa) com o Ano-Novo. **O B1 cobre 2028** (ano bissexto), um Tópico por mês ou menos, com a data da história declarada em cada Tópico. Datas conferidas: 05/05/2028 sex, 08/06 qui, 21/10 sáb, 01–02/11 qua–qui, 23/11 (Ação de Graças) qui, 12/12 ter.

| Personagem | Idade em 2028 | Arco proposto no B1 |
| --- | --- | --- |
| **Bia** (nasc. 05/05/2000) | 27 → **28** em 05/05 (T6) | Promovida a *senior designer* e líder do redesign de um app da empresa (T3, lançamento no T11). Pensa "e se eu voltasse para o Brasil?" (T6, 2º condicional) e decide ficar. Viaja ao México com o Sam e o Rafa (T13). Retrospectiva no T15. |
| **Rafa** (nasc. 12/12/1998) | 29 → **30** em 12/12 (T15) | Faz entrevista e **muda de emprego** (T3, fato novo); aprende a cozinhar de verdade; muda hábitos (*give up*, *cut down on*, T1). Continua errando como brasileiro, agora no B1 (*I use to*, *He said me*, *the man which*). Festa de 30 anos encerra o Nível. |
| **Emma** (nasc. 1997) | 30 → **31** em 21/10 (T12) | Depois da maratona, treina para o **triatlo de Chicago** (fim de agosto, T8); trabalha com a Bia no redesign; lidera o *Lakefront Running Club* e uma horta comunitária (T12). |
| **Tom** | — (aniversário 09/04, T5) | Gerente da Bia; promove a Bia no T3. Ben faz 10 e Lily 7. Recebe o grupo na Ação de Graças (T14). |
| **Linda** | — | **Aposenta-se da escola em junho** (T7, festa com discurso indireto) e começa a escrever memórias do Brooklyn dos anos 1980 (*used to*, *past perfect*, T1–T2). |
| **Sam** (nasc. 08/06/2004) | 23 → **24** em 08/06 (T7) | Recepcionista do hotel em tempo integral; com a família, monta um **food truck** do Rivera's (T4 plano, T9 lançamento). Leva a Bia e o Rafa ao México no Día de Muertos (T13). |

- Sem romance (mantém a D4.2 do A2).
- Os 6 falam; vozes convidadas só por lista branca por Tópico (D5).

## Grade

Cada lição: Gramática (até 3 pontos) · Vocabulário (≤ 12, lista final conferida no EVP na produção de cada lote) · Pronúncia/armadilha/cultura · ≥ 1 diálogo · 10 a 14 exercícios. A lição 6 de cada Tópico é de integração (diálogo longo de 10 a 16 falas + texto narrado ou de leitura, com modelos de escrita no formato B1 Preliminary).

### T00 — Comece por Aqui: do A2 ao B1 (orientação, 1)
O que o aluno já domina (checklist do A2, com o Exame do A2 como atalho) · o que muda no B1 (hábitos passados, *present perfect continuous*, *past perfect*, relativas, passiva, 2º condicional, discurso indireto) · meta de ≈ 950 vocábulos, 20 itens novos por dia · trilha do 46 · mesmos 2 subbaralhos (tags `CEFR::B1`) · Simulados no formato do B1 Preliminary (não oficiais) e o que o app não avalia · 5 exercícios só de Prática, 0 cartões.

### T1 — Hábitos de Ontem e de Hoje (6) — janeiro · *used to* e *present perfect continuous*
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Eu costumava… | *used to* (+ − ?), *didn't use to* · *used to* × *usually* | infância, brincadeiras, hábitos | ✗ *I use to go* (presente) · ✗ *didn't used to* · resoluções de Ano-Novo | 46 *get together* |
| 2 | Há quanto tempo você está…? | *have/has been* + -ing · *How long…?* · *for/since* com todos os verbos | estudo, trabalho, atividades longas | ✗ *I'm studying English for two years* · ✗ *since three years* | 47 *go on* |
| 3 | Já fiz × venho fazendo | *present perfect simple* (resultado, quantidade) × *continuous* (duração) · verbos de estado | tarefas, conquistas | ✗ *I've been knowing her* · *How many… have you…?* × *How long…?* | 48 *give up* |
| 4 | Não mais | *still*, *anymore*, *no longer*, *already* (revisão) | saúde e vícios (café, açúcar, telas) | ✗ *I don't smoke more* · *anymore* (americano) × *any more* | 49 *take up* |
| 5 | A vida mudou | *get* + adjetivo (*get tired, get bored*), *become* · *used to* × *past simple* | mudanças de vida, mudança de cidade | ✗ *I'm getting used to* (fica para o B2) · ✗ *It became to rain* | 50 *cut down (on)* |
| 6 | Integração: as memórias da Linda | revisão do Tópico | Brooklyn nos anos 1980, ofícios antigos | diário narrado da Linda + resoluções do grupo para 2028 | — |

### T2 — Histórias que Marcaram (6) — janeiro e fevereiro · *past perfect* e tempos narrativos
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Já tinha acontecido | *had* + particípio (+ − ?) · *by the time*, *already/never* no passado | atrasos, imprevistos | ✗ *When I arrived, the train left* (sentido de "já tinha saído") | 51 *break down* |
| 2 | Os três passados juntos | *past simple* + *continuous* + *perfect* · *as soon as*, *after*, *before* | acontecimentos, notícias do dia | sequência × anterioridade | 52 *run away* |
| 3 | Conectores de história | *while × during × for* · *meanwhile*, *eventually*, *at last* | tempo, duração | ✗ *during two hours* · **falso cognato:** *eventually* = no fim (≠ eventualmente) | — |
| 4 | O Grande Incêndio de 1871 | expressões de tempo (*in those days, at that time, a century ago*) · narrativa histórica **na voz ativa** (a passiva só chega no T5) | fogo, cidade, reconstrução | a lenda da vaca da Sra. O'Leary | 53 *put out*, 54 *burn down* |
| 5 | Contando uma anedota | reagir a histórias (*No way! What happened next?*) · *so/such* para ênfase (reconhecimento) | sentimentos fortes, surpresa | entonação de surpresa | — |
| 6 | Integração: como os Rivera chegaram a Chicago | revisão do Tópico · **modelo de história (~100 palavras, Writing Parte 2)** | migração, família | história narrada do Sam + conversa no café | — |

### T3 — Carreira e Desafios (6) — fevereiro e março
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Consegui! | *be able to* (todos os tempos), *manage to* · *could* × *was able to* (uma vez só) | metas, prazos | ✗ *I could finish it yesterday* (uma vez) → *I managed to* | 55 *set up* |
| 2 | Querem que eu… | verbo + objeto + *to* (*want/ask/tell/expect someone to*) · *make/let* + base | tarefas, responsabilidades | ✗ *I want that you come* · ✗ *She made me to wait* | 56 *hand in* |
| 3 | Perguntas indiretas | *Could you tell me where…? Do you know if…?* (ordem direta) | serviços, informações | ✗ *Can you tell me where is the station?* | — |
| 4 | E-mail formal | registro formal · *I am writing to…*, *I look forward to hearing…* · **modelo Writing Parte 1 (~100 palavras)** | candidatura, empresa | ✗ *look forward to hear* | 57 *look forward to* |
| 5 | A entrevista | revisão de perguntas · *good at* + -ing · adjetivos de personalidade | qualidades, defeitos | entrevista nos EUA (sem foto, sem idade) | — |
| 6 | Integração: a promoção da Bia e o novo emprego do Rafa | revisão do Tópico | cargos, contrato | anúncio de vaga para leitura + diálogo longo | — |

### T4 — Pessoas, Coisas e Lugares (6) — março · orações relativas
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | A pessoa que… | *who/that* (definidoras) | relações, profissões | ✗ *the man which* · ✗ *the man who he works* | 58 *get along (with)* |
| 2 | A coisa que… | *which/that* · pronome omitido como objeto (*the book I bought*) | objetos do dia a dia | ✗ *the book that I bought it* | 59 *look up* |
| 3 | Onde, de quem, quando | *where*, *whose*, *when* | lugares da cidade, bairros | *whose* × *who's* (revisão) | — |
| 4 | Descrevendo objetos | ordem dos adjetivos · substantivos compostos | materiais, formas, tamanhos | ✗ *a bag black leather* | 60 *make up* |
| 5 | É uma coisa que se usa para… | definir palavras sem saber o nome (*a person who…, a thing which you use to…*) | ferramentas, utensílios | estratégia de Speaking Parte 3 | — |
| 6 | Integração: St. Patrick's Day e o plano do food truck | revisão do Tópico | negócios de família | 17/03 (sex), rio verde + reunião dos Rivera narrada pelo Sam | — |

### T5 — Como Funciona? (6) — abril · voz passiva
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | É feito de… | passiva do presente (*is made, are sold*) · *by* | café, produção, materiais | ✗ *It is make* · *made of* × *made from* | 61 *fill up* |
| 2 | Foi construído em… | passiva do passado (*was built, were invented*) | arquitetura de Chicago | ✗ *It was happened* · ✗ *The house was build* | 62 *pull down* |
| 3 | Deve ser feito | passiva com modais (*must/can/should be* + particípio) | avisos, regras, placas | placas no formato da Reading Parte 1 | — |
| 4 | Passo a passo | processos e receitas na passiva · sequenciadores | cozinha, reciclagem | ✗ *First, the beans roast* | 63 *turn into* |
| 5 | Ativa ou passiva? | escolher a voz · notícia curta | invenções, descobertas | — | — |
| 6 | Integração: o passeio de arquitetura | revisão do Tópico | prédios, estilos | aniversário do Tom (09/04, dom) + texto do guia para leitura | — |

### T6 — E Se…? (6) — abril e maio · 2º condicional
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Se eu ganhasse na loteria | *If* + passado, *would/could* + base | dinheiro, sonhos | ✗ *If I would have…* · ✗ *If I will win* | 64 *save up* |
| 2 | Se eu fosse você | *If I were you* · conselhos | problemas pessoais | *If I was* é coloquial (nota) | — |
| 3 | Real ou imaginário? | 1º × 2º condicional · *unless*, *as soon as* | decisões, escolhas | ✗ *unless you don't* | 65 *end up* |
| 4 | Você se importaria…? | *I'd rather*, *Would you mind + -ing?*, *Do you mind if…?* | pedidos, favores | ✗ *Would you mind to open* | 66 *go ahead* |
| 5 | Dilemas | *What would you do if…?* | valores, situações difíceis | — | — |
| 6 | Integração: os 28 anos da Bia | revisão do Tópico | saudade, imigração | 05/05 (sex) + conversa "e se eu voltasse para o Brasil?" | — |

### T7 — Ela Disse Que… (6) — maio e junho · discurso indireto
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | *Say* ou *tell*? | afirmações relatadas com recuo (*is → was, will → would, can → could*) | notícias, fofocas leves | ✗ *He said me* · ✗ *She told that* | 67 *hang up* |
| 2 | Recuo dos tempos | *present perfect/past → past perfect* · *tomorrow → the next day* | tempo e lugar | — | 68 *hold on* |
| 3 | Ela perguntou se… | perguntas relatadas (*asked if/whether*, *asked where she lived*) | entrevistas, pesquisas | ✗ *He asked me where was the bank* | — |
| 4 | Ordens e pedidos | *tell/ask someone (not) to* | instruções | ✗ *She said me to wait* | 69 *pass on* |
| 5 | Recados | anotar e passar recados · telefone no B1 | escritório, telefone | — | — |
| 6 | Integração: a aposentadoria da Linda | revisão do Tópico | escola, despedidas | festa (sex 09/06) em que todos relatam os discursos + 24 anos do Sam (08/06) | — |

### T8 — Corpo e Mente (6) — junho e julho · dedução, conselhos, reflexivos
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Deve estar cansado | *must/might/could/can't* (dedução no presente) | esporte, treino | ✗ *He mustn't be tired* (dedução) → *can't* | 70 *warm up* |
| 2 | Melhor você… | *ought to*, *had better*, *It's a good idea to* | bem-estar | ✗ *You had better to* | 71 *calm down* |
| 3 | Eu mesmo | pronomes reflexivos · *by myself* · *enjoy yourself* | acidentes leves | ✗ *I hurt me* | 72 *cheer up* |
| 4 | Sono e estresse | *each/every/all*, *both/neither/either* | saúde mental | ✗ *Neither of them don't* | 73 *get over* |
| 5 | No consultório | descrever sintomas no B1 | exames, receitas | sistema de saúde americano (*copay*, *insurance*) | — |
| 6 | Integração: o triatlo da Emma | revisão do Tópico | natação, ciclismo, corrida | treino + prova de fim de agosto (data ficcional da história) | — |

### T9 — Consumo e Serviços (6) — julho e agosto
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Quero reclamar | *so/such… that* · linguagem de reclamação | defeitos, atendimento | ✗ *so much expensive* · ✗ *such expensive shoes that* com *a* faltando | 74 *run out (of)* |
| 2 | Devolver e trocar | **phrasal verbs separáveis com pronome no meio** (*take it back, turn it off, call me back*), inclusive os do A1/A2 | lojas, recibo, garantia | ✗ *take back it* | 75 *take back* |
| 3 | Não é? | *question tags* (*isn't it? didn't you?*) | confirmações | entonação subindo × descendo | 76 *pay back* |
| 4 | Mandei consertar | *have/get something done* (recorte da D1) | consertos, cabelo, carro | ✗ *I cut my hair* (no salão) | — |
| 5 | Preços sobem | finanças pessoais | banco, orçamento | *bill × check* (revisão) | 77 *go up* |
| 6 | Integração: o lançamento do food truck | revisão do Tópico · **e-mail de reclamação (Writing Parte 1)** | licenças, cardápio | inauguração + resposta a um cliente | — |

### T10 — Arte, Cinema e Música (6) — agosto e setembro
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Resenhas | adjetivos extremos (*awful, fantastic, exhausted*) + *absolutely/really* | filmes, séries | ✗ *very fantastic* | 78 *sell out* |
| 2 | Prefiro… | *prefer… to*, *would rather*, *be keen on*, *be fond of* | gêneros, estilos | ✗ *I prefer more* | — |
| 3 | Cansado demais para… | *too/enough* + infinitivo · *so × such* (produção) | shows, ingressos | ✗ *too tired for go* | 79 *dress up* |
| 4 | Escrevendo um artigo | *quite, pretty, rather, extremely* · **modelo Writing Parte 2 (artigo, ~100 palavras)** | revistas, blogs | — | — |
| 5 | No museu | revisão de relativas e passiva | pintura, escultura | Art Institute of Chicago | — |
| 6 | Integração: show no Grant Park | revisão do Tópico | festivais, bandas | resenha da Emma para leitura + diálogo | — |

### T11 — Tecnologia e Vida Digital (6) — setembro e outubro
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Lembrar de / lembrar que | *remember/forget/stop/try* + *to* × -ing | rotina digital | ✗ *I stopped to smoke* (sentido de parar de) | 80 *log in* |
| 2 | Sem dizer nada | preposição + -ing (*without, instead of, before, by*) · adjetivo + preposição | apps, dispositivos | ✗ *without say* | 81 *sign up* |
| 3 | Formação de palavras | *-ness, -ful, -less, -ment, -tion, un-, dis-, re-* | derivados (marcadores novos no validador) | ✗ *unpossible* | 82 *back up* |
| 4 | Segurança on-line | *in order to*, *so that*, *make sure* | senhas, golpes | ✗ *for to protect* | — |
| 5 | Mensagens formais e informais | registro | e-mail, chat, abreviações | — | — |
| 6 | Integração: o lançamento do app da Bia | revisão do Tópico | produto, usuários | apresentação narrada + reunião | — |

### T12 — Meio Ambiente e Futuro (6) — outubro
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | O que vai acontecer? | *will / going to / might* (revisão) · *be likely to* | clima, previsões | — | 83 *use up* |
| 2 | Será construído | passiva com *will be* + particípio | obras, cidade | ✗ *will be build* | — |
| 3 | Assim que… | orações de tempo (revisão) · *in case* | planejamento | ✗ *as soon as I will* | — |
| 4 | Desastres naturais | vocabulário B1 | enchentes, ondas de calor | tornados no Meio-Oeste | — |
| 5 | Soluções | *should be* + particípio · *need to* | reciclagem, energia | — | — |
| 6 | Integração: a horta comunitária e os 31 da Emma | revisão do Tópico | jardinagem, vizinhança | 21/10 (sáb) + cartaz para leitura | — |

### T13 — Viagem ao México (6) — outubro e novembro
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Planejando a viagem | perguntas indiretas (revisão) · comparar opções | reservas, roteiros | — | 84 *set off* |
| 2 | Deu tudo errado | tempos narrativos (revisão) | bagagem, atrasos | ✗ *My luggages* (revisão) | 85 *see off* |
| 3 | Tradições | passiva do presente (revisão) | Día de Muertos (01–02/11) | cultura mexicana pelo Sam | — |
| 4 | Andando pela cidade | direções e transporte | metrô, mercados | — | 86 *drop off* |
| 5 | Diário de viagem | narrativa + relativas | blog, fotos | — | — |
| 6 | Integração: de volta a Chicago | revisão do Tópico · **história (~100 palavras)** | lembranças | postagem narrada da Bia + conversa no aeroporto | — |

### T14 — Opiniões e Debates (6) — novembro
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Na minha opinião | dar opinião, concordar e discordar com educação | debates | ✗ *I'm agree* (revisão) · ✗ *In my opinion, I think* | 87 *sort out* |
| 2 | Apesar disso | *although, even though, however* | prós e contras | ✗ *Although…, but…* | — |
| 3 | Além disso | *also/as well/too*, *besides*, *as a result* | argumentos | — | 88 *point out* |
| 4 | Eu também | *So do I / Neither do I* · *both… and, either… or, neither… nor* | gostos comparados | ✗ *Me too* depois de negativa (revisão) | — |
| 5 | Discussão à mesa | revisão de opiniões e conectores | política leve, cidade | regras de etiqueta em jantar | — |
| 6 | Integração: Ação de Graças na casa do Tom | revisão do Tópico | comida, gratidão | 23/11 (qui) + texto de opinião para leitura | — |

### T15 — Um Ano Decisivo (6) — dezembro · revisão
| # | Lição | Gramática | Vocabulário (tema) | Armadilha / cultura | PV |
| --- | --- | --- | --- | --- | --- |
| 1 | Retrospectiva | os passados do B1 juntos | balanço do ano | — | 89 *bring back* |
| 2 | Planos para 2029 | futuros + 2º condicional | metas | — | — |
| 3 | Modelos de Writing | e-mail (~100) e artigo/história (~100) | conectores | checklist de escrita | 90 *catch up (with)* |
| 4 | Estratégias de Speaking | descrever foto (Parte 2), discutir (Parte 4) | preenchedores (*Well, Let me think*) | — | — |
| 5 | Armadilhas do B1 | revisão dos erros de brasileiro do Nível | — | — | — |
| 6 | Integração final: os 30 anos do Rafa | tudo do Nível | festa, despedida do ano | 12/12 (ter) + retrospectiva narrada da Bia | — |

### T16 — Reta Final B1 (orientação, 1)
Marcos **calculados das lições** · o que o aluno consegue fazer, por Tópico · estratégia do Exame e dos Simulados (6 partes de Reading, 4 de Listening) · **roteiro de autoavaliação de Writing (Partes 1 e 2, ~100 palavras) e Speaking (Partes 1 a 4)** com modelos e checklist · ponte para o B2 (trilha do 91 ou do 93). 3 a 5 exercícios só de Prática, 0 cartões.

## Trilha `phrasal-verbs`: itens 46 a 90 (+ R1, R2)

Mesmo formato do A1/A2. **Conferido no registro: 0 repetições** contra os 20 do A1 e os 25 do A2. A partir do T9-l2 os separáveis aceitam pronome no meio (inclusive os do A1/A2: *turn it off*, *pick her up*); antes disso, nenhuma frase do B1 usa essa ordem.

| # | PV | Lição | # | PV | Lição | # | PV | Lição |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 46 | get together | T1-l1 | 61 | fill up | T5-l1 | 76 | pay back | T9-l3 |
| 47 | go on | T1-l2 | 62 | pull down | T5-l2 | 77 | go up | T9-l5 |
| 48 | give up | T1-l3 | 63 | turn into | T5-l4 | 78 | sell out | T10-l1 |
| 49 | take up | T1-l4 | 64 | save up | T6-l1 | 79 | dress up | T10-l3 |
| 50 | cut down (on) | T1-l5 | 65 | end up | T6-l3 | 80 | log in | T11-l1 |
| 51 | break down | T2-l1 | 66 | go ahead | T6-l4 | 81 | sign up | T11-l2 |
| 52 | run away | T2-l2 | 67 | hang up | T7-l1 | 82 | back up | T11-l3 |
| 53 | put out | T2-l4 | 68 | hold on | T7-l2 | 83 | use up | T12-l1 |
| 54 | burn down | T2-l4 | 69 | pass on | T7-l4 | 84 | set off | T13-l1 |
| 55 | set up | T3-l1 | 70 | warm up | T8-l1 | 85 | see off | T13-l2 |
| 56 | hand in | T3-l2 | 71 | calm down | T8-l2 | 86 | drop off | T13-l4 |
| 57 | look forward to | T3-l4 | 72 | cheer up | T8-l3 | 87 | sort out | T14-l1 |
| 58 | get along (with) | T4-l1 | 73 | get over | T8-l4 | 88 | point out | T14-l3 |
| 59 | look up | T4-l2 | 74 | run out (of) | T9-l1 | 89 | bring back | T15-l1 |
| 60 | make up | T4-l4 | 75 | take back | T9-l2 | 90 | catch up (with) | T15-l3 |

Reservas: R1 *carry on*, R2 *log out*. As frases de contexto (cartão em `Ingles::Frases`) são escritas na produção de cada lote.

## Avaliações do Nível

- **Desafios:** 20 questões, 70%, 15 min em T1–T15, banco ≥ 60, questões geradas `meaning`, `reverse` e `listening` (igual ao A1/A2).
- **Exame de Progressão `intermediario-exame`:** mesmo formato do A1/A2 (Vocabulary 20/15 min, Grammar & Reading 20/25 min, Listening 15/20 min; 60/100 + mínimos 12/16/12; 100 XP), banco materializado (`quiz` de T1–T15 + significado + **8 textos curtos e 10 diálogos longos próprios**, banco ≥ 3× o sorteio), sem figuras, escuta `choose_text` com `maxPlays: 2`.
- **Simulados `b1-preliminary-1` e `b1-preliminary-2`** (formato vigente do B1 Preliminary, revisão de 2020; conferido no site da Cambridge em 08/12/2026):

| Seção | Partes (ordem e contagem oficiais) | Questões | Tempo |
| --- | --- | --- | --- |
| Reading | 1 Cinco textos curtos (avisos, mensagens), 3 opções (5) · 2 Relacionar 5 pessoas a 8 textos A–H (5) · 3 Texto longo, 4 opções (5) · 4 Texto com 5 frases retiradas, 8 opções A–H (5) · 5 Lacunas de múltipla escolha, 4 opções (6) · 6 Lacunas abertas, uma palavra digitada (6) | 32 | 45 min |
| Listening | 1 Sete diálogos curtos, 3 figuras (7) · 2 Seis diálogos, 3 opções (6) · 3 Monólogo, completar anotações com palavra ou número digitado (6) · 4 Entrevista, 3 opções (6) | 25 | 30 min |

  - 57 questões, 75 min, prova fixa (`shuffle: false`, sem `draw`, sem `scoreGroups`), `maxPlays: 2`, pergunta escrita em toda escuta.
  - **21 SVGs por Simulado**, só na Listening Parte 1 (3 por questão), no padrão do projeto.
  - **Writing (e-mail ~100 palavras; artigo ou história ~100) e Speaking (4 partes): fora da nota**, com roteiro de autoavaliação no T16.
  - Aviso obrigatório: "Simulado no formato do B1 Preliminary (PET). Não oficial e sem vínculo com a Cambridge University Press & Assessment."
  - Pontuação: ver D6.

## Regras novas do validador (`content/idiomas/ingles/b1/tools/validate.ts`)

Cópia do validador do A2 (o do A2 não é tocado), `--strict` com meta 0/0 e teste negativo a cada lote.
1. **Lista branca léxica por lição** contra o A1 + A2 (registros, frases, falas e textos, só leitura) + vocábulos do B1 já ensinados + `LEX` da lição. Marcadores novos de derivação: `+ness`, `+ful`, `+less`, `+ment`, `+tion`, `un+`, `dis+`, `re+`, liberados a partir do T11-l3.
2. **Gates por lição do B1:** *used to* (T1-l1), *present perfect continuous* (T1-l2), *still/anymore* (T1-l4), *past perfect* (T2-l1), *be able to/manage to* (T3-l1), objeto + *to* e *make/let* (T3-l2), perguntas indiretas (T3-l3), relativas (T4-l1 a l3; *whose/where/when* no l3), passiva (T5-l1 presente, l2 passado, l3 modais; T12-l2 futuro), 2º condicional e *would* hipotético (T6-l1), *unless* (T6-l3), *would rather/mind* (T6-l4), discurso indireto (T7, lição a lição), dedução (T8-l1), *ought to/had better* (T8-l2), reflexivos (T8-l3), *neither/either* + *of* (T8-l4), separáveis com pronome no meio (T9-l2), *question tags* (T9-l3), *have something done* (T9-l4), *remember/stop/try* + -ing/to (T11-l1), *although/even though/however* (T14-l2), *So do I/Neither do I* e *neither… nor* (T14-l4).
3. **B2 barrado no Nível inteiro:** 3º condicional e mistos (*if* + *had* + particípio, *would have*), *wish/if only* + passado, modais perfeitos (*must/should/could/might have* + particípio), *future continuous* e *future perfect*, *past perfect continuous*, *would* de hábito passado (heurística), *be/get used to*, relativas explicativas (vírgula + *which/who*), passiva do *present perfect* e contínua, inversão, *It is said that*, verbos de relato além de *say/tell/ask* (*suggest, warn, admit…*), *despite/in spite of*.
4. **Erros de brasileiro do B1** em frases e falas: *I use to* (presente), *didn't used to*, *I'm studying here for…*, *since three years*, *When I arrived, the train left* (onde cabe *had left*), *during two hours*, *I want that you*, *made me to*, *Can you tell me where is*, *look forward to see*, *the man which*, *the man who he*, *the book that I bought it*, *It was happened*, *was build*, *If I would*, *If I will*, *unless you don't*, *would you mind to*, *He said me*, *She told that*, *He asked me where was*, *mustn't* de dedução, *had better to*, *I hurt me*, *take back it*, *very fantastic*, *too tired for go*, *without say*, *for to*, *as soon as I will*, *Although…, but*, *In my opinion, I think*, *explain me*, *discuss about*, *depend of*, *married with*.
5. **Unicidade entre Níveis:** vocábulo, id de vocábulo, cartão de frase e phrasal verb do A1 e do A2 não voltam.
6. **Trilha:** numeração a partir do 46 na ordem aprovada, frase de contexto virando cartão, trecho B1 fechado a partir do T15.
7. **Elenco e linha do tempo de 2028:** idades e aniversários conferidos contra a data de cada Tópico (Bia 28 a partir de 05/05, Sam 24 a partir de 08/06, Emma 31 a partir de 21/10, Rafa 30 a partir de 12/12), dias da semana das datas citadas, vozes por Tópico (D5).
8. **Simulados B1 Preliminary:** contagem por parte (5/5/5/5/6/6 e 7/6/6/6), Reading Parte 2 e 4 com 8 opções A–H e respostas distintas, Reading Parte 6 só com palavra gramatical digitada, Listening Parte 3 com palavra ou número digitado, 21 figuras só na Listening Parte 1, aviso de não oficial, Writing/Speaking fora da nota, ineditismo contra as lições de A1/A2/B1, os 3 Exames e o outro Simulado, SVGs no padrão.
9. **T16:** marcos do texto iguais aos números calculados; roteiro de Writing/Speaking e ponte para o B2 obrigatórios.
10. **Mantidas do A2:** IPA americano, escuta idêntica ao áudio, Anki por lista explícita (3+ palavras, sem repetição), "Nível"/"método", sem tabela Markdown, `ttsText` para números, `build.py` que recusa rascunho.

## Plano de produção (lotes, como no A2)
| Entrega | Conteúdo | Lições |
| --- | --- | --- |
| Piloto | T00 + T1 + esqueleto do pacote, validador e teste negativo | 7 |
| Lote 1 | T2 a T4 | 18 |
| Lote 2 | T5 a T7 | 18 |
| Lote 3 | T8 a T10 | 18 |
| Lote 4 | T11 a T13 | 18 |
| Lote 5 | T14, T15 e fechamento (T16, Exame, 2 Simulados, auditoria) | 13 |

Cada entrega termina com `python src/build.py`, `npx tsx tools/validate.ts --strict` (0/0), teste negativo com os casos novos, resumo em `C:\Users\jaime\_bot_inbox\claude.md` e espera da sua liberação.

---

# Decisões aprovadas (08/12/2026)

Todas aprovadas pelo Jaime com a opção recomendada em cada item. O texto abaixo fica como registro da decisão.

### D1. Fronteira gramatical B1/B2
Referências: descritores CEFR B1, *Core Inventory* (British Council/EAQUALS) e a lista do B1 Preliminary. Regra de desempate do A2 mantida: **o que o B1 Preliminary cobra entra no B1**.
- **Entra no B1 (proposta):** *used to*; *present perfect continuous*; *past perfect* e tempos narrativos; *be able to/manage to*; verbo + objeto + *to*, *make/let*; perguntas indiretas; relativas **definidoras** (*who/which/that/where/whose/when* e omissão do pronome); passiva do presente, do passado, com modais e com *will*; 2º condicional, *If I were you*, *unless*, *as soon as*, *in case*; *would rather*, *Would you mind…?*; discurso indireto (afirmações, perguntas e ordens com *say/tell/ask*); dedução no presente; *ought to*, *had better*; reflexivos; *each/every/both/either/neither*; *question tags*; separáveis com pronome no meio; *so/such… that*; *too/enough* + infinitivo; *remember/stop/try* + *to*/-ing; preposição + -ing; formação de palavras; *although/even though/however*; *So do I/Neither do I*; *both… and/either… or/neither… nor*.
- **Fica para o B2 (barrado):** 3º condicional e mistos, *wish/if only*, modais perfeitos, *future continuous/perfect*, *past perfect continuous*, *would* de hábito, *be/get used to*, relativas explicativas, passiva perfeita e contínua, verbos de relato além de *say/tell/ask*, *despite/in spite of*, inversão.
- **Três itens de fronteira, com a minha recomendação:**
  1. *have/get something done* → **B1, só com consertos e serviços** (T9-l4).
  2. Relativas explicativas (*My sister, who lives in…*) → **B2**; o B1 fica nas definidoras.
  3. *despite/in spite of* → **B2**; o B1 usa *although/even though/however*.

### D2. Tamanho do Nível
Recomendo **15 Tópicos, 90 lições de estudo + 2 guias, ≈ 900–980 vocábulos** (≈ 1.860–1.940 acumulados). Alternativa: +1 Tópico (≈ 96 lições) para chegar aos ≈ 2.000 acumulados da tabela do `ARQUITETURA-CORE.md`.

### D3. Ids e caminhos
Recomendo: Série `intermediario` (para o aluno, "Nível Intermediário"); Tópicos `intermediario-t00`, `intermediario-t1` … `intermediario-t15`, `intermediario-t16`; lições `intermediario-tN-lM` em `lessons/intermediario/tN/lM.json`; Exame `intermediario-exame`; Simulados `b1-preliminary-1` e `b1-preliminary-2`; tags `Ingles::Intermediario::T1_…` e `CEFR::B1`; pasta `content/idiomas/ingles/b1/`. Depois de aprovados, não mudam mais (GUIDs do Anki).

### D4. Arco narrativo de 2028
Fatos novos que entram na história e não podem ser desfeitos depois: promoção da Bia (T3), **troca de emprego do Rafa** (T3), food truck dos Rivera (T4/T9), **aposentadoria da Linda em junho** (T7), triatlo da Emma (T8), viagem ao México no Día de Muertos (T13), Ação de Graças na casa do Tom (T14), 30 anos do Rafa em 12/12 (T15). Sem romance.

### D5. Vozes convidadas
Recomendo a mesma solução do A2 (lista branca por Tópico): **Kate** (médica, esposa do Tom) no T8-l5 e no T14-l6, e a **mãe do Sam** no T13. Alternativa: só os 6 falando.

### D6. Pontuação dos Simulados B1 Preliminary
Na conversão oficial de prática da Cambridge, 23 de 32 na Reading equivalem a 140, o piso do B1 (≈ 72%).
- **Recomendo:** Reading 0–50 e Listening 0–50 (pesos iguais, como na Cambridge), **aprovação 70/100** com mínimo de 30/50 por seção, para o Simulado prever melhor a prova real.
- Alternativa: manter 60/100 como no A1/A2 (mais consistente, porém mais fácil que a prova real).

### D7. Exame de Progressão
Recomendo manter o formato do A1/A2 (20/20/15, 60/100 + mínimos), só com banco maior (8 textos e 10 diálogos próprios).

### D8. Gates e regras novas do validador
Aprovar a lista da seção "Regras novas do validador", em especial: lista branca contra A1 + A2, B2 barrado, marcadores de derivação a partir do T11-l3 e separáveis com pronome só a partir do T9-l2.
