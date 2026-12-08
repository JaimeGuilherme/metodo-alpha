from alpha import *

LESSON = orientation(
    "pre-intermediario-t00-l1", "pre-intermediario-t00",
    "Do A1 ao A2: como estudar este Nível",
    "Guia de 5 minutos: o que você já domina, o que muda no A2, o ritmo diário, o Anki e as provas do Nível.",
    [
        "Conferir se o Nível Básico (A1) está firme antes de começar",
        "Saber o que muda no A2: passado, futuro, comparações, experiências e conselhos",
        "Manter o ritmo diário com Anki, Pomodoro e Cronograma",
        "Entender o Exame de Progressão e os Simulados no formato do A2 Key",
    ],
    5, 20,
    [
        G("g-ponto-de-partida", "Seu ponto de partida", 2, [
            T("O Nível Pré-Intermediário (A2) começa exatamente onde o Básico (A1) terminou. Antes da primeira lição, confira se você já consegue:\n\n"
              "- apresentar-se e falar de pessoas, casa, cidade, rotina, comida e gostos;\n"
              "- usar o **present simple** (*I work*, *she works*, *Do you…?*) e o **present continuous** (*I'm working now*);\n"
              "- usar *there is/are*, *can/can't*, *I'd like…* e os pronomes (*me, him, her, us, them*);\n"
              "- entender diálogos curtos com a Bia, o Rafa, a Emma, o Tom, a Linda e o Sam."),
            TIP("**Atalho:** se você estudou inglês fora do Método Alpha, faça o **Teste de Proficiência** ou o **Exame de Progressão do Nível Básico**. Se for aprovado, o A2 fica liberado sem refazer o A1."),
            WARN("**Não pule o A1 por pressa.** O A2 usa todo o vocabulário do A1 sem explicar de novo. Se muitas palavras parecerem novas, volte ao Tópico do A1 em que travou e refaça o Desafio."),
        ]),
        G("g-o-que-muda", "O que muda no A2", 2, [
            T("No A1 tudo acontecia no **presente**. No A2 a história dos personagens ganha o tempo inteiro:\n\n"
              "1. **Passado:** como foram as férias, o que aconteceu, a história da vida de cada um.\n"
              "2. **Futuro:** planos, compromissos marcados, previsões e promessas.\n"
              "3. **Comparações:** mais barato, o maior, tão bom quanto.\n"
              "4. **Experiências:** você já…? (o *present perfect*).\n"
              "5. **Regras e conselhos:** tenho que, não pode, deveria.\n\n"
              "A história avança um ano em Chicago, de janeiro a dezembro: o Sam volta do México, o Rafa procura um apartamento só dele, a mãe da Bia vem visitar e a Emma treina para a maratona."),
            T("**Números do Nível:** cerca de 500 palavras e expressões novas (você termina o A2 com perto de 1.000), sempre no máximo **12 por lição** e **20 itens novos por dia**. A trilha **Phrasal Verbs** continua do item 21: os 20 do A1 já são seus."),
        ]),
        G("g-ritmo-provas", "Ritmo, Anki e provas", 1, [
            T("**O ritmo não muda:** Anki primeiro, depois a lição nova com o **Pomodoro 25/5**, a Prática até o fim e, por último, os cartões da lição. O **Cronograma** continua medindo o seu ritmo real.\n\n"
              "**Anki:** os mesmos 2 subbaralhos, **Ingles::Frases** e **Ingles::Vocabulario**. Os cartões do A2 levam a etiqueta CEFR::A2 e nunca repetem um cartão do A1."),
            T("**Provas do Nível:**\n\n"
              "- **Desafio do Tópico:** 20 questões, 70% para aprovar; libera o Tópico seguinte.\n"
              "- **Exame de Progressão:** conclui o Nível Pré-Intermediário.\n"
              "- **2 Simulados no formato do A2 Key:** leitura e escuta em tempo de prova. São **não oficiais** e não têm vínculo com a Cambridge.\n\n"
              "O app corrige leitura e escuta. Escrita livre e conversa ficam num roteiro de autoavaliação, no guia da Reta Final."),
        ]),
    ],
    [
        MC("e1", "vocabulary", "Qual é a grande novidade do A2 em relação ao A1?",
           "Escolha a opção certa.",
           ["Falar do passado, do futuro e de experiências", "Aprender o alfabeto e os números",
            "Usar só o present simple"], 0,
           "O A1 ficou no presente. O A2 traz o **passado**, o **futuro**, as **comparações**, as **experiências** e os **conselhos**.", use=P),
        MC("e2", "vocabulary", "Muitas palavras do A1 parecem novas para você. O que fazer?",
           "Escolha a opção recomendada.",
           ["Voltar ao Tópico do A1 em que travou e refazer o Desafio",
            "Seguir no A2 e torcer para entender depois", "Pular direto para os Simulados"], 0,
           "O A2 usa todo o vocabulário do A1 sem explicar de novo. Uma revisão curta agora poupa muito tempo depois.", use=P),
        MC("e3", "vocabulary", "De onde continua a numeração da trilha Phrasal Verbs no A2?",
           "Escolha a opção certa.",
           ["Do item 21", "Do item 1", "Do item 50"], 0,
           "Os 20 *phrasal verbs* do A1 já são seus. O A2 continua do **21**.", use=P),
        MC("e4", "vocabulary", "O que são os Simulados no formato do A2 Key?",
           "Escolha a opção certa.",
           ["Provas de treino não oficiais, sem vínculo com a Cambridge",
            "O exame oficial da Cambridge feito dentro do app", "Uma revisão sem tempo de prova"], 0,
           "Os Simulados reproduzem o **formato** da prova para você treinar tempo, leitura e escuta. Não são oficiais.", use=P),
        MC("e5", "vocabulary", "Qual é o teto de itens novos por dia no A2?",
           "Escolha a opção certa.",
           ["20 itens, como no A1", "40 itens, porque o A2 é maior", "Não há limite no A2"], 0,
           "O teto continua **20 itens novos por dia**. O A2 tem mais lições justamente para respeitar esse limite.", use=P),
    ],
)
