from alpha import *

TOPIC = "intermediario-t6"
LEX = ["won", "wouldn't"]

SENTENCES = [
    S("t6l1-s1", "If I won the lottery, I would buy a house.", "Se eu ganhasse na loteria, eu compraria uma casa.", highlight=["If I won", "would buy"]),
    S("t6l1-s2", "If I had more money, I'd travel around the world.", "Se eu tivesse mais dinheiro, eu viajaria pelo mundo.", highlight=["If I had", "I'd travel"]),
    S("t6l1-s3", "What would you do if you were a millionaire?", "O que você faria se fosse milionário?", highlight=["would you do"]),
    S("t6l1-s4", "I wouldn't leave my job.", "Eu não largaria o meu emprego.", highlight=["wouldn't leave"]),
    S("t6l1-s5", "If she didn't live so far away, she could visit us more.", "Se ela não morasse tão longe, poderia nos visitar mais.", highlight=["could visit"]),
    S("t6l1-s6", "I'm saving up for a trip to Brazil.", "Estou juntando dinheiro para uma viagem ao Brasil.", highlight=["saving up"]),
    S("t6l1-s7", "We can't afford a new car right now.", "Não temos condições de comprar um carro novo agora."),
    S("t6l1-s8", "I'd give half of the money to charity.", "Eu daria metade do dinheiro para a caridade."),
    S("t6l1-s9", "My grandmother donated her old clothes.", "A minha avó doou as roupas antigas dela."),
    S("t6l1-s10", "He invested all his savings in the restaurant.", "Ele investiu todas as economias dele no restaurante."),
    S("t6l1-s11", "They want to pay off their debt first.", "Eles querem quitar a dívida primeiro.", literal="Eles querem pagar a dívida primeiro."),
    S("t6l1-s12", "A luxury hotel costs too much for me.", "Um hotel de luxo custa caro demais para mim."),
    S("t6l1-s13", "Nobody in my family is poor, but nobody is rich either.", "Ninguém na minha família é pobre, mas ninguém é rico também."),
    S("t6l1-s14", "If I won, I would buy my parents a house.", "Se eu ganhasse, eu compraria uma casa para os meus pais."),
    S("t6l1-s15", "Would you quit your job?", "Você largaria o seu emprego?"),
    S("t6l1-s16", "Rafa has saved up enough for a new bike.", "O Rafa juntou dinheiro suficiente para uma bicicleta nova."),
]

SITUATIONS = [
    SIT("t6l1-d1", "E se a gente ganhasse?",
        "Quinta-feira, 13 de abril. O prêmio da loteria está enorme, e o Rafa e o Sam sonham acordados no Rivera's.",
        [
            L("t6l1-d1-1", "rafa", "Did you see the news? Nobody won the lottery again.", "Você viu a notícia? Ninguém ganhou na loteria de novo."),
            L("t6l1-d1-2", "sam", "I know. What would you do if you won?", "Eu sei. O que você faria se ganhasse?"),
            L("t6l1-d1-3", "rafa", "If I won, I would buy my parents a house in Brazil.", "Se eu ganhasse, eu compraria uma casa para os meus pais no Brasil."),
            L("t6l1-d1-4", "sam", "That's nice. Would you quit your job?", "Que legal. Você largaria o seu emprego?"),
            L("t6l1-d1-5", "rafa", "No, I wouldn't leave my job. I just started! What about you?", "Não, eu não largaria o emprego. Acabei de começar! E você?"),
            L("t6l1-d1-6", "sam", "I'd pay off the restaurant's debt and buy two more food trucks.", "Eu quitaria a dívida do restaurante e compraria mais dois food trucks."),
            L("t6l1-d1-7", "rafa", "Only work? You wouldn't travel?", "Só trabalho? Você não viajaria?"),
            L("t6l1-d1-8", "sam", "OK, I'd take my family to a luxury hotel in Mexico. And I'd give some money to charity.", "Tá bom, eu levaria a minha família para um hotel de luxo no México. E daria um pouco de dinheiro para a caridade."),
            L("t6l1-d1-9", "rafa", "But first, we need to buy a ticket.", "Mas antes a gente precisa comprar um bilhete."),
        ], 3),
    SIT("t6l1-d2", "Juntando dinheiro",
        "Sábado, 15 de abril. A Bia e a Emma tomam café, e a Bia conta o plano dela.",
        [
            L("t6l1-d2-1", "emma", "You aren't eating out much these days. Is everything OK?", "Você não está comendo fora quase nunca. Está tudo bem?"),
            L("t6l1-d2-2", "bia", "Everything's fine. I'm saving up for a trip to Brazil.", "Está tudo ótimo. Estou juntando dinheiro para uma viagem ao Brasil."),
            L("t6l1-d2-3", "emma", "Great! When are you going?", "Que ótimo! Quando você vai?"),
            L("t6l1-d2-4", "bia", "In December, I hope. Tickets are very expensive, and I can't afford them now.", "Em dezembro, espero. As passagens estão muito caras, e eu não tenho como pagar agora."),
            L("t6l1-d2-5", "emma", "If I had more vacation, I'd go with you!", "Se eu tivesse mais férias, eu ia com você!"),
            L("t6l1-d2-6", "bia", "If you came, my mother would cook for you every day.", "Se você viesse, a minha mãe cozinharia para você todo dia."),
            L("t6l1-d2-7", "emma", "Don't say that. Now I really want to go!", "Não fala isso. Agora eu quero muito ir!"),
            L("t6l1-d2-8", "bia", "Then start saving up too!", "Então começa a juntar dinheiro também!"),
        ], 3),
]

VOCAB = [
    V("v3-save-up", "save up", "juntar dinheiro, economizar (para algo)", "phrasal verb", "ˌseɪv ˈʌp", "t6l1-s6",
      note="*Save up for something*: *I'm saving up for a trip.* *Save* (A2) sozinho também serve, mas *save up* dá a ideia de juntar aos poucos.", tags=["phrasal-verb"]),
    V("v3-lottery", "lottery", "loteria", "substantivo", "ˈlɑːtɚi", "t6l1-s1", note="*Win the lottery* = ganhar na loteria (sem *in*)."),
    V("v3-millionaire", "millionaire", "milionário", "substantivo", "ˌmɪljəˈner", "t6l1-s3"),
    V("v3-poor", "poor", "pobre", "adjetivo", "pʊr", "t6l1-s13", note="O contrário de *rich* (A2)."),
    V("v3-charity", "charity", "caridade; instituição beneficente", "substantivo", "ˈtʃerəti", "t6l1-s8"),
    V("v3-donate", "donate", "doar", "verbo", "ˈdoʊneɪt", "t6l1-s9"),
    V("v3-afford", "afford", "ter condições de pagar", "verbo", "əˈfɔːrd", "t6l1-s7", note="Quase sempre com *can/can't*: *I can't afford it* = não tenho dinheiro para isso."),
    V("v3-luxury", "luxury", "luxo; de luxo", "substantivo", "ˈlʌkʃɚi", "t6l1-s12", note="Antes de substantivo: *a luxury hotel*."),
    V("v3-invest", "invest", "investir", "verbo", "ɪnˈvest", "t6l1-s10"),
    V("v3-savings", "savings", "economias, poupança", "substantivo", "ˈseɪvɪŋz", "t6l1-s10", note="Sempre no plural nesse sentido."),
    V("v3-debt", "debt", "dívida", "substantivo", "det", "t6l1-s11", note="O *b* é mudo: \"DÉT\". *Pay off a debt* = quitar."),
]

GRAMMAR = [
    G("g-segundo-condicional", "O 2º condicional: situações imaginárias", 8, [
        T("Para falar de uma situação **imaginária ou improvável** no presente ou no futuro, use o **2º condicional**:\n\n"
          "- na parte do *if*: o **passado** (*won, had, didn't live*)\n- na outra parte: ***would* + verbo** (ou *could* + verbo)\n\n"
          "O passado aqui **não** fala do passado: ele mostra que a situação é imaginária. *If I won the lottery* = se eu ganhasse (mas é pouco provável)."),
        PAT("Estrutura", "If", "<sujeito>", "<passado>", ",", "<sujeito>", "would / could", "<verbo>"),
        TB(["Parte do if", "Resultado"],
           [["If I won the lottery,", "I would buy a house."],
            ["If I had more money,", "I'd travel around the world."],
            ["If she didn't live so far away,", "she could visit us more."]]),
        T("Contração: *I would* → *I'd*; negativa: *wouldn't*. A ordem pode inverter, e aí não vai vírgula: *I'd travel around the world if I had more money.*\n\n"
          "Passado irregular novo: *win → won*."),
        EX("t6l1-s1"), EX("t6l1-s2"), EX("t6l1-s4"), EX("t6l1-s5"),
        WARN("✗ *If I would win the lottery, I would buy a house.* → ✓ *If I won the lottery, I would buy a house.* (nunca *would* na parte do *if*)\n\n"
             "✗ *If I will win, I will buy a house.* → para algo imaginário, ✓ *If I won, I would buy a house.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-perguntas-condicional", "Perguntas e o phrasal verb save up", 5, [
        T("Para perguntar sobre situações imaginárias: ***What would you do if…?*** e ***Would you…?***\n\n"
          "- *What would you do if you were a millionaire?*\n- *Would you quit your job?* — *No, I wouldn't.*\n\n"
          "E para os planos reais com dinheiro, *save up (for)*: *I'm saving up for a trip to Brazil.*"),
        EX("t6l1-s3"), EX("t6l1-s15"), EX("t6l1-s6"), EX("t6l1-s16"),
        CULT("Nos EUA, os prêmios das loterias Powerball e Mega Millions às vezes passam de um bilhão de dólares, e as filas para comprar bilhetes crescem. A chance de ganhar é de mais ou menos uma em 300 milhões."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "If I ___ the lottery, I would buy a house.", ["won", "would win", "will win"], 0, "Na parte do *if*: passado."),
    MC("e2", "grammar", "Complete a frase.", "If I had more money, I ___ around the world.", ["would travel", "will travel", "traveled"], 0, "No resultado: *would* + verbo."),
    FB("e3", "grammar", "Complete: \"Eu não largaria o meu emprego.\"", "I [[1]] leave my job.", [["wouldn't", "would not"]], "Negativa: *wouldn't*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["If she didn't live so far away, she could visit us more.", "If she wouldn't live so far away, she could visit us more.", "If she doesn't live so far away, she could visit us more."], 0,
       "Parte do *if* no passado, sem *would*."),
    MC("e5", "grammar", "Complete a pergunta.", "What ___ you do if you were a millionaire?", ["would", "will", "did"], 0, "*What would you do if…?*"),
    MC("e6", "vocabulary", "Complete com a palavra certa.", "We can't ___ a new car right now.", ["afford", "donate", "invest"], 0, "*Can't afford* = não ter condições de pagar."),
    MC("e7", "vocabulary", "O que significa *debt*?", "They want to pay off their debt first.", ["dívida", "poupança", "caridade"], 0, "*Debt* = dívida."),
    MC("e8", "vocabulary", "Complete a frase.", "I'm ___ for a trip to Brazil.", ["saving up", "spending", "affording"], 0, "Juntar dinheiro para algo: *save up for*."),
    ORD("e9", "Monte a frase: \"Se eu tivesse mais dinheiro, eu viajaria pelo mundo.\"", sentence="t6l1-s2", distractors=["will"]),
    LS("e10", "Qual frase você ouviu?", "t6l1-s8", "choose_text",
       ["I'd give half of the money to charity.", "I gave half of the money to charity.", "I'll give half of the money to charity."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l1-s10", "choose_translation",
       ["Ele investiu todas as economias dele no restaurante.", "Ele perdeu todas as economias dele no restaurante.", "Ele vai investir no restaurante."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l1-s15", "dictation", accept=["Would you quit your job?"], use=P),
]

LESSON = lesson(
    "intermediario-t6-l1", TOPIC, "Se eu ganhasse na loteria",
    "O 2º condicional (If + passado, would/could + verbo) para situações imaginárias, What would you do if…?, o vocabulário de dinheiro e sonhos, e o phrasal verb save up.",
    ["Falar de situações imaginárias com o 2º condicional", "Perguntar What would you do if…?",
     "Usar o vocabulário de dinheiro: afford, savings, debt, charity", "Usar save up para juntar dinheiro"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
