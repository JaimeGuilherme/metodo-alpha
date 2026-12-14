from alpha import *

LESSON = orientation(
    "intermediario-t00-l1", "intermediario-t00",
    "Do A2 ao B1: como estudar este Nível",
    "Guia de 5 minutos: o que você já domina, o que muda no B1, o ritmo diário, o Anki e as provas do Nível.",
    [
        "Conferir se o Nível Pré-Intermediário (A2) está firme antes de começar",
        "Saber o que muda no B1: hábitos do passado, histórias, relativas, passiva, hipóteses e discurso indireto",
        "Manter o ritmo diário com Anki, Pomodoro e Cronograma",
        "Entender o Exame de Progressão e os Simulados no formato do B1 Preliminary",
    ],
    5, 20,
    [
        G("g-ponto-de-partida", "Seu ponto de partida", 2, [
            T("O Nível Intermediário (B1) começa exatamente onde o Pré-Intermediário (A2) terminou. Antes da primeira lição, confira se você já consegue:\n\n"
              "- contar o que aconteceu com o **past simple** e o **past continuous** (*I was cooking when Rafa called*);\n"
              "- falar de planos e previsões com *going to*, *will* e o *present continuous*;\n"
              "- comparar coisas (*cheaper*, *the best*, *as good as*);\n"
              "- falar de experiências com o **present perfect** (*Have you ever…?*, *for* e *since*);\n"
              "- dar conselhos e falar de regras com *should*, *have to* e *must*;\n"
              "- entender diálogos com a Bia, o Rafa, a Emma, o Tom, a Linda e o Sam."),
            TIP("**Atalho:** se você estudou inglês fora do Método Alpha, faça o **Teste de Proficiência** ou o **Exame de Progressão do Nível Pré-Intermediário**. Se for aprovado, o B1 fica liberado sem refazer o A2."),
            WARN("**Não pule o A2 por pressa.** O B1 usa todo o vocabulário do A1 e do A2 sem explicar de novo. Se muitas palavras parecerem novas, volte ao Tópico do A2 em que travou e refaça o Desafio."),
        ]),
        G("g-o-que-muda", "O que muda no B1", 2, [
            T("No A2 você aprendeu a contar fatos. No B1 você aprende a **contar histórias inteiras, explicar e opinar**:\n\n"
              "1. **Hábitos do passado e duração:** *I used to…*, *I've been studying for two years*.\n"
              "2. **Histórias:** o que já tinha acontecido antes (*past perfect*) e os conectores de narrativa.\n"
              "3. **Pessoas, coisas e lugares:** orações com *who*, *which*, *that*, *where* e *whose*.\n"
              "4. **Como as coisas funcionam:** a voz passiva (*It was built in 1890*).\n"
              "5. **Hipóteses:** *If I had more time, I would…*\n"
              "6. **O que os outros disseram:** *She said that…*, *He asked me if…*\n"
              "7. **Opiniões e debates:** *although*, *however*, *So do I*.\n\n"
              "A história avança para 2028, em Chicago: a Bia ganha uma promoção, o Rafa muda de emprego, a Linda se aposenta e escreve as memórias do Brooklyn, a Emma treina para o triatlo e o Sam monta um food truck com a família. No fim do ano, a turma viaja ao México."),
            T("**Números do Nível:** cerca de 950 palavras e expressões novas (você termina o B1 com perto de 1.900), sempre no máximo **12 por lição** e **20 itens novos por dia**. A trilha **Phrasal Verbs** continua do item **46**: os 45 do A1 e do A2 já são seus."),
        ]),
        G("g-ritmo-provas", "Ritmo, Anki e provas", 1, [
            T("**O ritmo não muda:** Anki primeiro, depois a lição nova com o **Pomodoro 25/5**, a Prática até o fim e, por último, os cartões da lição. O **Cronograma** continua medindo o seu ritmo real.\n\n"
              "**Anki:** os mesmos 2 subbaralhos, **Ingles::Frases** e **Ingles::Vocabulario**. Os cartões do B1 levam a etiqueta CEFR::B1 e nunca repetem um cartão do A1 ou do A2."),
            T("**Provas do Nível:**\n\n"
              "- **Desafio do Tópico:** 20 questões, 70% para aprovar; libera o Tópico seguinte.\n"
              "- **Exame de Progressão:** conclui o Nível Intermediário.\n"
              "- **2 Simulados no formato do B1 Preliminary:** Reading e Listening em tempo de prova (75 minutos). São **não oficiais** e não têm vínculo com a Cambridge.\n\n"
              "O app corrige leitura e escuta. Writing e Speaking ficam fora da nota, num roteiro de autoavaliação com modelos, no guia da Reta Final."),
        ]),
    ],
    [
        MC("e1", "vocabulary", "Qual é a grande novidade do B1 em relação ao A2?",
           "Escolha a opção certa.",
           ["Contar histórias inteiras, levantar hipóteses e relatar o que os outros disseram",
            "Aprender o alfabeto e os números", "Usar só o present simple"], 0,
           "O A2 trouxe os fatos no passado e no futuro. O B1 traz **histórias**, **hipóteses**, a **voz passiva** e o **discurso indireto**.", use=P),
        MC("e2", "vocabulary", "Muitas palavras do A2 parecem novas para você. O que fazer?",
           "Escolha a opção recomendada.",
           ["Voltar ao Tópico do A2 em que travou e refazer o Desafio",
            "Seguir no B1 e torcer para entender depois", "Pular direto para os Simulados"], 0,
           "O B1 usa todo o vocabulário do A1 e do A2 sem explicar de novo. Uma revisão curta agora poupa muito tempo depois.", use=P),
        MC("e3", "vocabulary", "De onde continua a numeração da trilha Phrasal Verbs no B1?",
           "Escolha a opção certa.",
           ["Do item 46", "Do item 1", "Do item 21"], 0,
           "Os 45 *phrasal verbs* do A1 e do A2 já são seus. O B1 continua do **46**.", use=P),
        MC("e4", "vocabulary", "O que são os Simulados no formato do B1 Preliminary?",
           "Escolha a opção certa.",
           ["Provas de treino não oficiais, sem vínculo com a Cambridge",
            "O exame oficial da Cambridge feito dentro do app", "Uma revisão sem tempo de prova"], 0,
           "Os Simulados reproduzem o **formato** da Reading e da Listening para você treinar tempo e estratégia. Não são oficiais.", use=P),
        MC("e5", "vocabulary", "O que o app não corrige nos Simulados?",
           "Escolha a opção certa.",
           ["Writing e Speaking, que ficam num roteiro de autoavaliação", "A Reading", "A Listening"], 0,
           "O app corrige **Reading** e **Listening**. Para Writing e Speaking, o guia da Reta Final traz modelos e um checklist.", use=P),
    ],
)
