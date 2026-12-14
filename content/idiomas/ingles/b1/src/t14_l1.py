from alpha import *

TOPIC = "intermediario-t14"
LEX = []

SENTENCES = [
    S("t14l1-s1", "In my opinion, working from home is better.", "Na minha opinião, trabalhar de casa é melhor.", highlight=["In my opinion"]),
    S("t14l1-s2", "I think we should meet in person once a week.", "Eu acho que a gente deveria se encontrar pessoalmente uma vez por semana.", highlight=["I think"]),
    S("t14l1-s3", "I agree with you.", "Concordo com você.", highlight=["I agree"]),
    S("t14l1-s4", "I'm not sure about that.", "Não tenho certeza disso.", highlight=["I'm not sure"]),
    S("t14l1-s5", "I see your point, but I don't agree.", "Entendo o seu ponto, mas não concordo.", highlight=["I see your point"]),
    S("t14l1-s6", "That's a good point.", "Esse é um bom argumento.", highlight=["That's a good point"]),
    S("t14l1-s7", "We need to sort out this problem today.", "Precisamos resolver este problema hoje.", highlight=["sort out"]),
    S("t14l1-s8", "We had a long debate about the new rules.", "Tivemos um longo debate sobre as regras novas."),
    S("t14l1-s9", "From my point of view, it's a good idea.", "Do meu ponto de vista, é uma boa ideia."),
    S("t14l1-s10", "Honestly, I don't like the plan.", "Sinceramente, eu não gosto do plano."),
    S("t14l1-s11", "I totally agree with Emma.", "Concordo totalmente com a Emma."),
    S("t14l1-s12", "I completely disagree.", "Discordo completamente."),
    S("t14l1-s13", "I doubt it will work.", "Duvido que vá funcionar."),
    S("t14l1-s14", "She tried to persuade her boss.", "Ela tentou persuadir o chefe."),
    S("t14l1-s15", "You've convinced me!", "Você me convenceu!"),
    S("t14l1-s16", "Should the city ban cars downtown?", "A cidade deveria proibir carros no centro?"),
]

SITUATIONS = [
    SIT("t14l1-d1", "Trabalhar de casa?",
        "Segunda-feira, 6 de novembro. A empresa da Bia quer que todo mundo volte ao escritório cinco dias por semana. No almoço, a equipe debate.",
        [
            L("t14l1-d1-1", "tom", "So, five days a week in the office. What do you think?", "Então, cinco dias por semana no escritório. O que vocês acham?"),
            L("t14l1-d1-2", "emma", "Honestly, I don't like the plan. In my opinion, working from home is better. I work faster at home.", "Sinceramente, eu não gosto do plano. Na minha opinião, trabalhar de casa é melhor. Eu trabalho mais rápido em casa."),
            L("t14l1-d1-3", "bia", "I see your point, but I don't agree. I think we should meet in person. Ideas come faster when we talk.", "Entendo o seu ponto, mas não concordo. Eu acho que a gente deveria se encontrar pessoalmente. As ideias vêm mais rápido quando a gente conversa."),
            L("t14l1-d1-4", "emma", "That's a good point. But five days? I doubt it will work.", "Esse é um bom argumento. Mas cinco dias? Duvido que vá funcionar."),
            L("t14l1-d1-5", "tom", "From my point of view, three days in the office and two at home is fair.", "Do meu ponto de vista, três dias no escritório e dois em casa é justo."),
            L("t14l1-d1-6", "bia", "I totally agree with Tom. Can you persuade the boss?", "Concordo totalmente com o Tom. Você consegue persuadir o chefe?"),
            L("t14l1-d1-7", "tom", "I'll try. We need to sort out this problem this week.", "Vou tentar. Precisamos resolver este problema esta semana."),
        ], 3),
    SIT("t14l1-d2", "Carros no centro",
        "Terça-feira, 7 de novembro. O Rafa e o Sam leem uma notícia: a cidade quer proibir carros em algumas ruas do centro.",
        [
            L("t14l1-d2-1", "rafa", "Look at this. Should the city ban cars downtown? There's a big debate about it.", "Olha isso. A cidade deveria proibir carros no centro? Tem um grande debate sobre isso."),
            L("t14l1-d2-2", "sam", "I completely disagree with the plan. How will people get to work?", "Discordo completamente do plano. Como as pessoas vão chegar ao trabalho?"),
            L("t14l1-d2-3", "rafa", "By train and by bike. In my opinion, the city will be quieter and cleaner.", "De trem e de bicicleta. Na minha opinião, a cidade vai ficar mais tranquila e mais limpa."),
            L("t14l1-d2-4", "sam", "Maybe. But what about the food truck? I need to drive it downtown.", "Talvez. Mas e o food truck? Eu preciso levar ele para o centro."),
            L("t14l1-d2-5", "rafa", "I'm not sure about that. The article says delivery trucks can still go in the morning.", "Não tenho certeza disso. A matéria diz que caminhões de entrega ainda podem entrar de manhã."),
            L("t14l1-d2-6", "sam", "Really? OK, you've convinced me. Half convinced!", "É mesmo? Tá, você me convenceu. Meio convencido!"),
        ], 3),
]

VOCAB = [
    V("v3-sort-out", "sort out", "resolver, organizar", "phrasal verb", "ˌsɔːrt ˈaʊt", "t14l1-s7",
      note="Separável: *sort out the problem* / *sort it out*.", tags=["phrasal-verb"]),
    V("v3-debate", "debate", "debate; debater", "substantivo", "dɪˈbeɪt", "t14l1-s8"),
    V("v3-point-of-view", "point of view", "ponto de vista", "expressão", "ˌpɔɪnt əv ˈvjuː", "t14l1-s9"),
    V("v3-honestly", "honestly", "sinceramente", "advérbio", "ˈɑːnɪstli", "t14l1-s10", note="O *h* é mudo. Adjetivo: *honest* (T3)."),
    V("v3-totally", "totally", "totalmente", "advérbio", "ˈtoʊtəli", "t14l1-s11"),
    V("v3-completely", "completely", "completamente", "advérbio", "kəmˈpliːtli", "t14l1-s12"),
    V("v3-doubt", "doubt", "duvidar; dúvida", "verbo", "daʊt", "t14l1-s13", note="O *b* é mudo: \"DÁUT\"."),
    V("v3-persuade", "persuade", "persuadir, convencer", "verbo", "pɚˈsweɪd", "t14l1-s14"),
    V("v3-convince", "convince", "convencer", "verbo", "kənˈvɪns", "t14l1-s15"),
    V("v3-ban", "ban", "proibir; proibição", "verbo", "bæn", "t14l1-s16"),
]

GRAMMAR = [
    G("g-opiniao", "Dar opinião, concordar e discordar", 10, [
        T("Para **dar opinião**: *In my opinion,… / I think… / From my point of view,… / Honestly,…*\n\n"
          "Para **concordar**: *I agree (with you). / I totally agree. / That's a good point. / You've convinced me.*\n\n"
          "Para **discordar com educação**: *I see your point, but… / I'm not sure about that. / I doubt it. / I completely disagree.* (forte)"),
        EX("t14l1-s1"), EX("t14l1-s2"), EX("t14l1-s3"), EX("t14l1-s4"), EX("t14l1-s5"), EX("t14l1-s6"),
        WARN("✗ *I'm agree with you.* → ✓ *I agree with you.* (*agree* é verbo)\n\n✗ *In my opinion, I think it's better.* → ✓ *In my opinion, it's better.* ou *I think it's better.* (escolha um)\n\n"
             "✗ *I'm not agree.* → ✓ *I don't agree.* / *I disagree.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-debate", "Debates e sort out", 4, [
        T("*Sort out* = resolver um problema ou organizar algo: *We need to sort out this problem.* Em debates: *debate*, *point of view*, *persuade*, *convince*."),
        EX("t14l1-s7"), EX("t14l1-s9"), EX("t14l1-s14"), EX("t14l1-s16"),
        CULT("Nos EUA, discordar de forma direta demais pode soar grosseiro no trabalho. Frases como *I see your point, but…* e *I'm not sure about that* suavizam a discordância."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["I agree with you.", "I'm agree with you.", "I am agree with you."], 0, "*Agree* é verbo: sem *am*."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["In my opinion, working from home is better.", "In my opinion, I think working from home is better.", "In my opinion, I am think working from home is better."], 0, "Escolha um: *In my opinion* ou *I think*."),
    MC("e3", "grammar", "Como discordar com educação?", "Escolha a opção mais educada.", ["I see your point, but I don't agree.", "You're wrong.", "That's stupid."], 0, "*I see your point, but…*"),
    FB("e4", "grammar", "Complete: \"Do meu ponto de vista, é uma boa ideia.\"", "From my point of [[1]], it's a good idea.", [["view"]], "*Point of view*."),
    MC("e5", "grammar", "Você concorda totalmente.", "I ___ agree with Emma.", ["totally", "complete", "very"], 0, "*I totally agree*."),
    MC("e6", "vocabulary", "O que significa *sort out*?", "We need to sort out this problem today.", ["resolver", "esquecer", "começar"], 0, "*Sort out* = resolver."),
    MC("e7", "vocabulary", "O que significa *ban*?", "Should the city ban cars downtown?", ["proibir", "vender", "estacionar"], 0, "*Ban* = proibir."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "I ___ it will work.", ["doubt", "convince", "persuade"], 0, "*Doubt* = duvidar."),
    ORD("e9", "Monte a frase: \"Precisamos resolver este problema hoje.\"", sentence="t14l1-s7", distractors=["up"]),
    LS("e10", "Qual frase você ouviu?", "t14l1-s5", "choose_text",
       ["I see your point, but I don't agree.", "I see your point, and I agree.", "I don't see your point."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t14l1-s15", "choose_translation",
       ["Você me convenceu!", "Você me confundiu!", "Você não me convenceu."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t14l1-s4", "dictation", accept=["I'm not sure about that.", "I am not sure about that."], use=P),
]

LESSON = lesson(
    "intermediario-t14-l1", TOPIC, "Na minha opinião",
    "Dar opinião, concordar e discordar com educação, o vocabulário de debates e o phrasal verb sort out.",
    ["Dar opinião com In my opinion, I think e From my point of view", "Concordar e discordar com educação",
     "Evitar I'm agree e In my opinion, I think", "Usar sort out"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
