# Grade Curricular — Português com Redação · Nível 1 (`n1`) — Plano Base

**Aprovada em 8 de dezembro de 2026.** Método Alpha → Linguagens, Códigos e suas Tecnologias → Português → Nível 1 → Tópico → Lição. Referências de implementação em `docs/ARQUITETURA-ENEM.md`, `docs/schemas/enem-pack.ts` e `tools/validate-enem.ts`.

## 1. Papel do Nível 1

O aluno aprende a justificar interpretações com trechos do texto e aplica a mesma disciplina à escrita. Ao concluir o nível, localiza e compara evidências, explica efeitos de gênero e de escolhas linguísticas, organiza uma tese e escreve uma dissertação argumentativa com intervenção articulada ao problema. A prática aberta ocorre em papel e é revista com exemplos comentados e checklists. O Simulado de Linguagens mantém 45 questões objetivas.

**Competências de Redação na trilha.** I, escrita formal (`t03–t04`). II, compreensão do tema, estrutura dissertativo-argumentativa e repertório (`t01–t02`, `t05–t06`). III, projeto de texto e organização da defesa da tese (`t01`, `t05–t07`). IV, recursos linguísticos da argumentação (`t04`, `t06–t07`). V, intervenção articulada à discussão e respeitosa dos direitos humanos (`t07`). As cinco voltam juntas em `t08`. As referências `matrixRef`, quando pertinentes, seguem `LCT-C<N>-H<M>` para habilidades da prova objetiva. As competências I–V são referências pedagógicas para a escrita. [Cartilha de Redação 2026 do Inep](https://www.gov.br/inep/pt-br/centrais-de-conteudo/acervo-linha-editorial/publicacoes-institucionais/avaliacoes-e-exames-da-educacao-basica/a-redacao-do-enem-2026-cartilha-do-a-participante) · [Matrizes de Referência do Inep](https://www.gov.br/inep/pt-br/centrais-de-conteudo/acervo-linha-editorial/publicacoes-institucionais/avaliacoes-e-exames-da-educacao-basica/matrizes-de-referencia-enem)

## 2. Números planejados do Nível 1

| Dimensão | Planejamento |
| --- | --- |
| Tópicos | 8 de estudo (`t01` a `t08`) e 2 de orientação (`t00` e `tfim`) |
| Lições e tempo | 40 de estudo a 25 min e 2 guias a 8 min, 1 Pomodoro por lição. Total líquido de 16 h 56 min. Sessão adicional de escrita de 50 min no `t08`. Pausas, Desafios e Exame são tempos à parte. |
| Teoria e análise | 2–4 eixos em `coreConcepts`, 1 `relationMap` e 1–2 análises de fonte por lição de estudo |
| Questões nas lições | 286 inéditas no total, com 7 por lição de estudo e 3 por guia. Cinco itens por lição de estudo com `practice` e `quiz`, somando 200 elegíveis aos Desafios. |
| Desafios | 8 Desafios de 10 questões, com aprovação a partir de 7 acertos. Cada banco tem 25 itens e 5 gabaritos em cada letra. |
| Anki | 160–200 cartões em `ENEM::Portugues`, com 4–5 por lição de estudo e 0 nos guias. Frente de até 160 caracteres limpos, verso de até 280 e 3 linhas, e limite de 20 novos por dia no Cronograma. |
| Exame de Progressão | `por-n1-exame`, 24 questões em 60 min. Aprovação com 70% global e 80% de acerto nas fáceis. Banco próprio planejado de 75 itens (30 fáceis, 30 médios, 15 difíceis), cobrindo os oito tópicos. |

## 3. Escopo entre os três níveis

- **Nível 1** desenvolve leitura com evidências, gêneros e funções, adequação de registro, gramática do sentido e primeiros percursos de leitura literária. A escrita avança de recorte e tese a projeto, parágrafo, intervenção e redação completa revisada.
- **Nível 2** amplia a comparação de fontes densas, a leitura literária em contexto, o repertório para diferentes recortes e a revisão de sucessivas versões de argumentos e intervenções.
- **Nível 3** trabalha síntese intertextual exigente, textos e projetos argumentativos mais complexos e prática de prova cronometrada com revisão por competência.

## 4. Status de produção

| Escopo | Lições | Situação |
| --- | ---: | --- |
| `t00` e `t01` | 6 | Piloto validado em `staging/enem-portugues-n1/` com 0 erros e 0 avisos em modo estrito. |
| `t02–t03` | 10 | Lote 1 validado em `staging/enem-portugues-n1/` com 0 erros e 0 avisos. |
| `t04–t05` | 10 | Lote 2 validado em `staging/enem-portugues-n1/` com 0 erros e 0 avisos. |
| `t06–t07` | 10 | Lote 3 validado em `staging/enem-portugues-n1/` com 0 erros e 0 avisos. |
| `t08` e `tfim` | 6 | Lote 4 validado em `staging/enem-portugues-n1/` com 0 erros e 0 avisos. |
| **Nível 1 — lições** | **42** | Fechamento aprovado em 13/12/2026. Lições promovidas para `content/enem/portugues/` e validadas com o filtro de Português em modo estrito. |
| `por-n1-exame` | — | Planejado. O banco próprio do Exame de Progressão permanece pendente. |

## 5. Grade detalhada de `t00` a `tfim`

### `t00` — Comece por Aqui

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-t00-l01` | Como estudar Português e Redação no Método Alpha | 8 min · 1 | Ritmo 25/5, leitura com marcação de pistas, diagnóstico A–E e primeiros passos do caderno de escrita. |

### `t01` — Interpretação com evidências

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-t01-l01` | Ler o comando e localizar evidências | 25 min · 1 | Distinguir a operação pedida do assunto do texto. Escolher e citar o trecho que sustenta a resposta. |
| `por-n1-t01-l02` | Tema, ideia central e recorte | 25 min · 1 | Distinguir assunto amplo, recorte e mensagem central. Delimitar uma frase temática em papel (II). |
| `por-n1-t01-l03` | Informação explícita, inferência e pressuposto | 25 min · 1 | Usar marcas como ‘voltou a’ e ‘ainda’ para separar o que está expresso, o que se pressupõe e o que se infere. Parafrasear uma fonte sem aumentar o alcance da afirmação (II–III). |
| `por-n1-t01-l04` | Ponto de vista, fato e opinião | 25 min · 1 | Localizar vozes, atribuição e marcas avaliativas. Separar evidência, opinião citada e posição defendida (III). |
| `por-n1-t01-l05` | Comparar fontes e delimitar uma proposta | 25 min · 1 | Identificar acordo e tensão entre fontes com recortes diferentes. Formular em papel uma tese inicial de uma frase e conferi-la com um checklist (II–III). |

### `t02` — Gêneros e funções da linguagem

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-t02-l01` | Gênero, finalidade, interlocutor e suporte | 25 min · 1 | Mapear a situação de circulação e reconhecer o que o texto procura fazer. |
| `por-n1-t02-l02` | Notícia, reportagem e divulgação científica | 25 min · 1 | Distinguir relato, contextualização de dados e explicação de um fenômeno. |
| `por-n1-t02-l03` | Artigo de opinião, editorial e carta aberta | 25 min · 1 | Analisar autoria, destinatário e estratégias de persuasão. |
| `por-n1-t02-l04` | Campanha, anúncio e funções da linguagem | 25 min · 1 | Explicar como escolhas verbais e visuais orientam o leitor. |
| `por-n1-t02-l05` | Tirinha, charge e textos digitais multimodais | 25 min · 1 | Relacionar texto verbal, elementos visuais e contexto. Contrastar exposição, narração e argumentação. Em papel, defender uma posição a partir da tirinha e conferir recorte, finalidade e evidência (II). |

### `t03` — Variação e escrita formal

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-t03-l01` | Variedades linguísticas e contexto de uso | 25 min · 1 | Reconhecer marcas regionais, sociais, históricas e situacionais em contextos concretos. |
| `por-n1-t03-l02` | Oralidade, escrita e marcas de registro | 25 min · 1 | Analisar efeitos de registro e reescrever preservando o sentido (I). |
| `por-n1-t03-l03` | Norma-padrão, adequação e preconceito linguístico | 25 min · 1 | Justificar escolhas para diferentes situações e reconhecer estigmas. |
| `por-n1-t03-l04` | Concordância e clareza da frase | 25 min · 1 | Localizar o núcleo que rege a concordância e revisar construções com termos intercalados (I). |
| `por-n1-t03-l05` | Regência, crase e escolhas lexicais em contexto | 25 min · 1 | Revisar em papel regência, crase e vocabulário. Usar o checklist de escrita formal e conferir se o sentido foi preservado (I). |

### `t04` — Gramática do texto e progressão

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-t04-l01` | Pontuação e segmentação de períodos | 25 min · 1 | Explicar efeitos de pontuação e revisar períodos truncados ou excessivamente longos (I). |
| `por-n1-t04-l02` | Pronomes, retomadas lexicais e ambiguidade | 25 min · 1 | Rastrear antecedentes e substituir retomadas ambíguas (IV). |
| `por-n1-t04-l03` | Conectores e relações de sentido | 25 min · 1 | Testar relações de causa, oposição, concessão e conclusão antes da escolha do conector (IV). |
| `por-n1-t04-l04` | Coerência, progressão temática e parágrafo | 25 min · 1 | Identificar como o texto retoma uma ideia e acrescenta informação relevante (IV). |
| `por-n1-t04-l05` | Revisão de períodos e transições | 25 min · 1 | Revisar um parágrafo em dois passes, verificando estrutura e encadeamento (I e IV). |

### `t05` — Literatura, intertextualidade e repertório

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-t05-l01` | Narrador, ponto de vista e personagem | 25 min · 1 | Identificar quem narra e o que a perspectiva permite observar. |
| `por-n1-t05-l02` | Voz poética, imagem e figura de linguagem | 25 min · 1 | Sustentar a leitura de imagens poéticas com marcas do texto. |
| `por-n1-t05-l03` | Crônica, ironia e crítica social | 25 min · 1 | Relacionar situações cotidianas, escolhas do narrador e alvo da crítica. |
| `por-n1-t05-l04` | Literatura brasileira em contexto e diálogo entre textos | 25 min · 1 | Ler relações entre obras e seus contextos, com atenção às diferenças de perspectiva. |
| `por-n1-t05-l05` | Da obra, do dado e do fato ao repertório produtivo | 25 min · 1 | Selecionar uma referência verificável e explicar como ela sustenta a tese. Conferir legitimidade, pertinência e produtividade (II–III). |

### `t06` — Dissertação argumentativa e projeto de texto

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-t06-l01` | Ler a proposta e diagnosticar fuga ou tangenciamento | 25 min · 1 | Conferir o recorte temático e os limites dos textos motivadores (II). |
| `por-n1-t06-l02` | Mapear introdução, desenvolvimento e conclusão | 25 min · 1 | Descrever a função de cada parte em um modelo comentado (II). |
| `por-n1-t06-l03` | Escrever introdução com recorte e tese | 25 min · 1 | Apresentar o problema e formular uma posição discutível (II–III). |
| `por-n1-t06-l04` | Planejar argumentos, evidências e ordem dos parágrafos | 25 min · 1 | Definir o papel de cada argumento e escolher a sequência que favorece a defesa da tese (III). |
| `por-n1-t06-l05` | Redigir um parágrafo com argumento, evidência e análise | 25 min · 1 | Transformar o plano em um parágrafo e testar a ligação entre as ideias (III–IV). |

### `t07` — Argumentação e proposta de intervenção

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-t07-l01` | Desenvolver argumentos com causas, consequências e evidências | 25 min · 1 | Construir um parágrafo que sustente uma afirmação e examine seu alcance (III). |
| `por-n1-t07-l02` | Explicar como o repertório sustenta a tese | 25 min · 1 | Ligar a referência à linha de raciocínio e revisar usos ornamentais (II–III). |
| `por-n1-t07-l03` | Encadear os parágrafos e testar a coerência global | 25 min · 1 | Rever transições e conferir como cada parte contribui para defender a tese (III–IV). |
| `por-n1-t07-l04` | Elaborar intervenção com ação, agente, meio ou modo, efeito e detalhamento | 25 min · 1 | Propor uma resposta executável ao problema apresentado (V). |
| `por-n1-t07-l05` | Revisar intervenção, viabilidade e respeito aos direitos humanos | 25 min · 1 | Verificar a atribuição do agente, a relação com a argumentação e a adequação da proposta (III e V). |

### `t08` — Produção e revisão integral

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-t08-l01` | Analisar um texto-modelo pelas cinco competências | 25 min · 1 | Localizar evidências de escrita formal, atendimento ao tema, projeto, coesão e intervenção. |
| `por-n1-t08-l02` | Planejar a partir de proposta inédita e textos motivadores | 25 min · 1 | Delimitar recorte e tese, selecionar repertório e esboçar uma intervenção. |
| `por-n1-t08-l03` | Revisar fragmentos por competência | 25 min · 1 | Priorizar problemas de conteúdo e testar reescritas locais. |
| `por-n1-t08-l04` | Preparar a escrita cronometrada e a conferência final | 25 min · 1 | Definir os tempos de planejamento, produção e releitura para a sessão adicional de 50 min em papel. |
| `por-n1-t08-l05` | Autoavaliar a produção e reescrever o trecho prioritário | 25 min · 1 | Retomar o próprio texto, marcar evidências com um checklist por competência e comparar a revisão com um exemplo comentado. |

### `tfim` — Reta Final do Nível 1

| ID | Lição | Tempo / Pomodoro | Escopo e aplicação |
| --- | --- | --- | --- |
| `por-n1-tfim-l01` | Checklist de leitura, escrita e Exame de Progressão | 8 min · 1 | Selecionar alvos de revisão e retomar estratégias para o exame de 24 questões em 60 min e para a passagem a n2. |

## 6. Regras de produção e aceite do piloto

- A árvore de preparação contém o manifesto candidato e `portugues/subject.json`, com os três níveis. Somente `t00` e `t01` têm lições físicas no piloto. Os tópicos planejados aparecem no índice com listas vazias. O manifesto candidato é usado com o filtro `--subject portugues`.
- Em Português, usar `linguagens_humanas` e `ENEM::Portugues`. As lições de estudo usam exemplos comentados em `sourceAnalyses` e cinco justificativas em cada questão, com classificação dos quatro distratores. Os três exercícios do guia são apenas de prática.
- A escrita integra a trilha por meio de leitura e revisão em A–E e de tarefas explícitas em papel. Em `t01`, o aluno delimita o tema e escreve uma tese de uma frase. O checklist verifica recorte, posição, apoio nas fontes e formulação própria. A produção é formativa e fica fora das pontuações objetivas.
- O aceite requer `npm run validate:enem -- --subject portugues --root staging/enem-portugues-n1` com zero erros e zero avisos. A conferência editorial cobre 38 questões inéditas, 25 itens no banco com 5 gabaritos de cada letra, 20–25 cartões sem duplicatas e coerência entre comando, alternativas e justificativas. O validador atual emite aviso acima de 40% de concentração de uma letra no banco. Os 20% exatos são conferidos à parte.
