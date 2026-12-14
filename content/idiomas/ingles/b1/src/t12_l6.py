from alpha import *

TOPIC = "intermediario-t12"
LEX = []

POSTER = [
    ("t12l6-d1-1", "Pilsen Community Garden: join us this Saturday, October twenty-first!",
     "Horta Comunitária de Pilsen: venha com a gente neste sábado, 21 de outubro!", "Pilsen Community Garden: join us this Saturday, October twenty first!"),
    ("t12l6-d1-2", "We will start at nine in the morning, and the work will be finished by one.",
     "Vamos começar às nove da manhã, e o trabalho vai terminar até a uma.", None),
    ("t12l6-d1-3", "Seeds, soil and tools will be given to you, but bring your own gloves in case you have them.",
     "Sementes, terra e ferramentas vão ser entregues a você, mas traga as suas luvas, caso tenha.", None),
    ("t12l6-d1-4", "Trees will be planted near the fence, so there will be shade for everyone next summer.",
     "Árvores vão ser plantadas perto da cerca, então vai ter sombra para todos no próximo verão.", None),
    ("t12l6-d1-5", "Food waste from the neighborhood will be turned into compost for the garden.",
     "Os restos de comida do bairro vão virar adubo para a horta.", None),
    ("t12l6-d1-6", "After we finish, free tacos will be served by Rivera's food truck.",
     "Depois que a gente terminar, o food truck do Rivera's vai servir tacos de graça.", None),
    ("t12l6-d1-7", "Kids are welcome. Don't forget the sunscreen!",
     "Crianças são bem-vindas. Não esqueça o protetor solar!", None),
]
PASSAGE_POSTER = " ".join(t for _, t, _, _ in POSTER)

SENTENCES = [
    S("t12l6-s1", "Join us this Saturday!", "Venha com a gente neste sábado!"),
    S("t12l6-s2", "This is our community garden.", "Esta é a nossa horta comunitária."),
    S("t12l6-s3", "Gardening is good for your mind.", "Jardinagem faz bem para a cabeça."),
    S("t12l6-s4", "I saw the poster on the wall of the library.", "Vi o cartaz na parede da biblioteca."),
    S("t12l6-s5", "The trees will give us shade next summer.", "As árvores vão nos dar sombra no próximo verão."),
    S("t12l6-s6", "Let's sit on the bench near the fence.", "Vamos sentar no banco perto da cerca."),
    S("t12l6-s7", "We'll have our first harvest next summer.", "Vamos ter a nossa primeira colheita no próximo verão."),
]

SITUATIONS = [
    SIT("t12l6-d1", "O cartaz da horta",
        "A Emma colocou este cartaz na biblioteca, no café e no food truck do Sam. Ouça e leia.",
        [L(i, "emma", t, tr, tts=tts) for i, t, tr, tts in POSTER], 4),
    SIT("t12l6-d2", "Os 31 da Emma",
        "Sábado, 21 de outubro, 13h. O trabalho na horta acabou, e a turma se senta no banco perto da cerca. Hoje a Emma faz 31 anos.",
        [
            L("t12l6-d2-1", "emma", "Thank you, everybody! Forty trees were planted this morning. I can't believe it!", "Obrigada, pessoal! Quarenta árvores foram plantadas hoje de manhã. Não acredito!", tts="Thank you, everybody! Forty trees were planted this morning. I can't believe it!"),
            L("t12l6-d2-2", "linda", "And so many neighbors joined us. I saw the poster at the library, and I told all my friends.", "E tantos vizinhos vieram. Vi o cartaz na biblioteca e contei para todas as minhas amigas."),
            L("t12l6-d2-3", "tom", "Ben and Lily loved it. Gardening is better than video games, I think!", "O Ben e a Lily adoraram. Jardinagem é melhor que videogame, acho!"),
            L("t12l6-d2-4", "sam", "And the food waste from the truck will be turned into compost. Everybody wins.", "E os restos de comida do truck vão virar adubo. Todo mundo ganha."),
            L("t12l6-d2-5", "rafa", "OK, everybody, now it's time for the surprise. Bia, bring it out!", "Bom, pessoal, agora é a hora da surpresa. Bia, traz!"),
            L("t12l6-d2-6", "bia", "Happy birthday, Emma! Thirty-one years old today! Make a wish!", "Feliz aniversário, Emma! Trinta e um anos hoje! Faz um pedido!", tts="Happy birthday, Emma! Thirty one years old today! Make a wish!"),
            L("t12l6-d2-7", "emma", "Oh, you didn't forget! My wish is easy: our first harvest next summer, all together.", "Ah, vocês não esqueceram! O meu pedido é fácil: a nossa primeira colheita no próximo verão, todos juntos."),
            L("t12l6-d2-8", "linda", "It will definitely happen, dear. Now cut the cake before the kids eat it all!", "Com certeza vai acontecer, querida. Agora corta o bolo antes que as crianças comam tudo!"),
        ], 4),
]

VOCAB = [
    V("v3-join", "join", "juntar-se a, participar", "verbo", "dʒɔɪn", "t12l6-s1", note="*Join us!* = Venha com a gente!"),
    V("v3-community", "community", "comunidade", "substantivo", "kəˈmjuːnəti", "t12l6-s2", note="*Community garden* = horta comunitária."),
    V("v3-gardening", "gardening", "jardinagem", "substantivo", "ˈɡɑːrdənɪŋ", "t12l6-s3"),
    V("v3-poster", "poster", "cartaz, pôster", "substantivo", "ˈpoʊstɚ", "t12l6-s4"),
    V("v3-shade", "shade", "sombra (lugar sem sol)", "substantivo", "ʃeɪd", "t12l6-s5"),
    V("v3-bench", "bench", "banco (de sentar)", "substantivo", "bentʃ", "t12l6-s6"),
    V("v3-fence", "fence", "cerca", "substantivo", "fens", "t12l6-s6"),
    V("v3-harvest", "harvest", "colheita", "substantivo", "ˈhɑːrvɪst", "t12l6-s7"),
]

GRAMMAR = [
    G("g-revisao-t12", "Revisão: o futuro e a passiva", 8, [
        T("O Tópico juntou **previsões** (*will definitely, likely, might*), a **passiva com will be**, as **orações de tempo** e **in case**, **causa e consequência** e **should be + particípio**. O cartaz da Emma usa quase tudo:"),
        TB(["Forma", "Exemplo do cartaz e da festa"],
           [["will be + particípio", "Trees will be planted near the fence."], ["orações de tempo (presente)", "After we finish, free tacos will be served."],
            ["in case", "bring your own gloves in case you have them"], ["will definitely", "It will definitely happen."],
            ["passiva no passado", "Forty trees were planted this morning."]]),
        EX("t12l6-s1"), EX("t12l6-s5"), EX("t12l6-s7"),
        WARN("✗ *Trees will be plant.* → ✓ *Trees will be planted.*\n\n✗ *After we will finish* → ✓ *After we finish*\n\n✗ *because the rain* → ✓ *because of the rain*"),
        CULT("Cartazes em bibliotecas, cafés e mercados ainda são um jeito comum de chamar os vizinhos para eventos de bairro nos EUA, junto com grupos de mensagens e redes sociais."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o cartaz e responda.", "When will the work be finished?",
       ["By one in the afternoon.", "At nine in the morning.", "Next summer."], 0, passage=PASSAGE_POSTER, expl="*the work will be finished by one.*"),
    MC("e2", "reading", "Leia o cartaz e responda.", "What should people bring?",
       ["Their own gloves, if they have them.", "Seeds and soil.", "Food for everybody."], 0, passage=PASSAGE_POSTER,
       expl="*Seeds, soil and tools will be given to you, but bring your own gloves in case you have them.*"),
    MC("e3", "reading", "Leia o cartaz e responda.", "Why will trees be planted near the fence?",
       ["So there will be shade next summer.", "Because the fence is old.", "Because the kids want them."], 0, passage=PASSAGE_POSTER,
       expl="*so there will be shade for everyone next summer.*"),
    MC("e4", "grammar", "Complete a frase.", "Trees will be ___ near the fence.", ["planted", "plant", "planting"], 0, "*Will be* + particípio."),
    MC("e5", "grammar", "Complete a frase.", "After we ___, free tacos will be served.", ["finish", "will finish", "finished"], 0, "Oração de tempo: presente."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Bring your gloves in case you have them.", "Bring your gloves in case you will have them.", "Bring your gloves in case of you have them."], 0, "*In case* + presente."),
    MC("e7", "vocabulary", "O que é *a harvest*?", "We'll have our first harvest next summer.", ["uma colheita", "uma festa", "uma semente"], 0, "*Harvest* = colheita."),
    FB("e8", "vocabulary", "Complete: \"Vamos sentar no banco perto da cerca.\"", "Let's sit on the [[1]] near the fence.", [["bench"]], "*Bench* = banco de sentar."),
    ORD("e9", "Monte a frase: \"As árvores vão nos dar sombra no próximo verão.\"", sentence="t12l6-s5", distractors=["shadow"]),
    LS("e10", "Qual frase você ouviu?", "t12l6-s4", "choose_text",
       ["I saw the poster on the wall of the library.", "I put the poster on the wall of the library.", "I saw the poster on the food truck."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t12l6-s3", "choose_translation",
       ["Jardinagem faz bem para a cabeça.", "Jardinagem dá muito trabalho.", "A horta fica perto da minha casa."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t12l6-s2", "dictation", accept=["This is our community garden."], use=P),
]

LESSON = lesson(
    "intermediario-t12-l6", TOPIC, "Integração: a horta comunitária e os 31 da Emma",
    "Revisão do Tópico com o cartaz da horta comunitária de Pilsen e a festa surpresa dos 31 anos da Emma, com a passiva com will be, orações de tempo, in case e previsões.",
    ["Ler um cartaz de evento de bairro", "Revisar a passiva com will be e as orações de tempo",
     "Acompanhar uma conversa longa com os seis personagens", "Falar de jardinagem e vizinhança"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
