from alpha import *

TOPIC = "intermediario-t8"
LEX = ["swam"]

MESSAGE = [
    ("t8l6-d1-1", "Hi, everybody! The big day is coming: my first triathlon is on Sunday, August 27.",
     "Oi, gente! O grande dia está chegando: o meu primeiro triatlo é no domingo, 27 de agosto.", "Hi, everybody! The big day is coming: my first triathlon is on Sunday, August twenty-seventh."),
    ("t8l6-d1-2", "I'll swim one and a half kilometers in the lake, ride my bike for forty, and then run ten.",
     "Vou nadar um quilômetro e meio no lago, pedalar quarenta e depois correr dez.", "I'll swim one and a half kilometers in the lake, ride my bike for forty, and then run ten."),
    ("t8l6-d1-3", "Each week I train six days. Every morning I warm up for fifteen minutes and stretch after.",
     "Cada semana eu treino seis dias. Toda manhã eu aqueço por quinze minutos e alongo depois.", "Each week I train six days. Every morning I warm up for fifteen minutes and stretch after."),
    ("t8l6-d1-4", "My coach says I ought to sleep more, and she's right. I'd better go to bed before ten!",
     "A minha treinadora diz que eu deveria dormir mais, e ela tem razão. É melhor eu ir para a cama antes das dez!", None),
    ("t8l6-d1-5", "Swimming is the hardest part for me. The water in the lake can be very cold, so I bought a wetsuit.",
     "A natação é a parte mais difícil para mim. A água do lago pode ser bem fria, então comprei uma roupa de neoprene.", None),
    ("t8l6-d1-6", "In June I hurt my knee, but I got over it. Now I feel great.",
     "Em junho machuquei o joelho, mas me recuperei. Agora me sinto ótima.", None),
    ("t8l6-d1-7", "The race starts at seven in the morning. Please come and cheer for me!",
     "A prova começa às sete da manhã. Por favor, venham torcer por mim!", "The race starts at seven in the morning. Please come and cheer for me!"),
]
PASSAGE_MESSAGE = " ".join(t for _, t, _, _ in MESSAGE)

SENTENCES = [
    S("t8l6-s1", "The swimmers are coming out of the water.", "Os nadadores estão saindo da água."),
    S("t8l6-s7", "She swam the full distance in thirty minutes.", "Ela nadou a distância toda em trinta minutos."),
    S("t8l6-s2", "You need a wetsuit when the water is cold.", "Você precisa de uma roupa de neoprene quando a água está fria."),
    S("t8l6-s3", "We all went to the race to cheer for Emma.", "Todos nós fomos à prova torcer pela Emma."),
    S("t8l6-s4", "Two hundred people competed in the race.", "Duzentas pessoas competiram na prova.", tts="Two hundred people competed in the race."),
    S("t8l6-s5", "I'm so proud of you!", "Estou tão orgulhoso de você!"),
    S("t8l6-s6", "She must be exhausted after three hours.", "Ela deve estar exausta depois de três horas."),
]

SITUATIONS = [
    SIT("t8l6-d1", "A mensagem da Emma",
        "Segunda-feira, 21 de agosto. A Emma manda uma mensagem longa para o grupo dos amigos. Leia e ouça.",
        [L(i, "emma", t, tr, tts=tts) for i, t, tr, tts in MESSAGE], 4),
    SIT("t8l6-d2", "O dia da prova",
        "Domingo, 27 de agosto, perto do lago. A turma toda veio torcer pela Emma. O Tom já está bom do tornozelo.",
        [
            L("t8l6-d2-1", "sam", "Look, the swimmers are coming out of the water! Can you see Emma?", "Olha, os nadadores estão saindo da água! Vocês veem a Emma?"),
            L("t8l6-d2-2", "bia", "That must be her, in the black wetsuit!", "Deve ser ela, de roupa de neoprene preta!"),
            L("t8l6-d2-3", "tom", "It can't be her. Emma's cap is green.", "Não pode ser ela. A touca da Emma é verde."),
            L("t8l6-d2-4", "linda", "Both of you are wrong. She's over there, on the bike!", "Vocês dois estão errados. Ela está ali, na bicicleta!"),
            L("t8l6-d2-5", "rafa", "Wow, she swam the full distance in thirty minutes. Go, Emma!", "Nossa, ela nadou a distância toda em trinta minutos. Vai, Emma!"),
            L("t8l6-d2-6", "sam", "I'm so nervous. I'd better buy her some water for the end.", "Estou tão nervoso. É melhor eu comprar uma água para ela para o final."),
            L("t8l6-d2-7", "linda", "Calm down, Sam. She trained for months. Two hundred people are competing, and she's doing great.", "Calma, Sam. Ela treinou por meses. Duzentas pessoas estão competindo, e ela está indo muito bem.", tts="Calm down, Sam. She trained for months. Two hundred people are competing, and she's doing great."),
            L("t8l6-d2-8", "bia", "Here she comes! She's running to the finish line!", "Lá vem ela! Está correndo para a linha de chegada!"),
            L("t8l6-d2-9", "emma", "I did it! I can't believe it! My legs are so sore.", "Consegui! Não acredito! As minhas pernas estão tão doloridas."),
            L("t8l6-d2-10", "sam", "You must be exhausted. I'm so proud of you!", "Você deve estar exausta. Estou tão orgulhoso de você!"),
            L("t8l6-d2-11", "emma", "Thanks for coming to cheer for me, everybody. Each of you helped me this summer.", "Obrigada por virem torcer por mim, gente. Cada um de vocês me ajudou neste verão."),
            L("t8l6-d2-12", "tom", "Enjoy yourself today. Tacos are on me!", "Aproveite o dia. Os tacos são por minha conta!"),
        ], 4),
]

VOCAB = [
    V("v3-distance", "distance", "distância", "substantivo", "ˈdɪstəns", "t8l6-s7"),
    V("v3-swimmer", "swimmer", "nadador(a)", "substantivo", "ˈswɪmɚ", "t8l6-s1", note="O passado de *swim* é *swam*: *She swam the full distance.*"),
    V("v3-wetsuit", "wetsuit", "roupa de neoprene", "substantivo", "ˈwetsuːt", "t8l6-s2", note="De *wet* (molhado) + *suit* (traje)."),
    V("v3-cheer-for", "cheer for", "torcer por", "verbo", "tʃɪr fɔːr", "t8l6-s3", note="Também *cheer on*. Não confunda com *cheer up* (animar)."),
    V("v3-compete", "compete", "competir", "verbo", "kəmˈpiːt", "t8l6-s4", note="Substantivo: *competition*."),
]

GRAMMAR = [
    G("g-revisao-t8", "Revisão: corpo, mente e conselhos", 7, [
        T("O passado de *swim* é *swam*. O Tópico juntou **dedução**, **conselhos**, **reflexivos** e **each/both/neither**. No dia da prova da Emma, tudo aparece:"),
        TB(["Forma", "Uso", "Exemplo do Tópico"],
           [["must / can't be", "dedução no presente", "That must be her! / It can't be her."],
            ["ought to / 'd better", "conselho e aviso", "I'd better go to bed before ten!"],
            ["reflexivos", "mesma pessoa", "Enjoy yourself today."],
            ["each / every / both / neither", "grupos e pares", "Both of you are wrong. / Each of you helped me."],
            ["warm up, calm down, cheer up, get over", "phrasal verbs do Tópico", "I hurt my knee, but I got over it."]]),
        EX("t8l6-s6"), EX("t8l6-s7"), EX("t8l6-s3"),
        WARN("✗ *She mustn't be tired.* (dedução) → ✓ *She can't be tired.*\n\n✗ *You had better to rest.* → ✓ *You had better rest.*\n\n✗ *Neither of them don't run.* → ✓ *Neither of them runs.*"),
        CULT("Em Chicago, o triatlo da cidade é no fim de agosto, com natação no lago Michigan. Amigos e família ficam na beira da pista com cartazes para torcer (*cheer for*) por quem está competindo."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia a mensagem da Emma e responda.", "When is Emma's triathlon?",
       ["On Sunday, August 27.", "On Saturday, August 26.", "On Monday, August 21."], 0, passage=PASSAGE_MESSAGE, expl="*My first triathlon is on Sunday, August 27.*"),
    MC("e2", "reading", "Leia a mensagem da Emma e responda.", "Why did Emma buy a wetsuit?",
       ["Because the water in the lake can be very cold.", "Because her coach told her to.", "Because she hurt her knee."], 0, passage=PASSAGE_MESSAGE,
       expl="*The water in the lake can be very cold, so I bought a wetsuit.*"),
    MC("e3", "reading", "Leia a mensagem da Emma e responda.", "What does Emma's coach say?",
       ["That she ought to sleep more.", "That she ought to swim more.", "That she shouldn't run."], 0, passage=PASSAGE_MESSAGE, expl="*My coach says I ought to sleep more.*"),
    MC("e4", "grammar", "Ela correu três horas. Complete.", "She ___ be exhausted.", ["must", "can't", "mustn't"], 0, "Quase certeza: *must*."),
    MC("e5", "grammar", "Complete a frase.", "___ of you are wrong. She's over there!", ["Both", "Neither", "Every"], 0, "Os dois: *both* + plural."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Enjoy yourself today.", "Enjoy you today.", "Enjoy yourselves you today."], 0, "*Enjoy yourself*."),
    MC("e7", "vocabulary", "O que significa *cheer for*?", "We all went to the race to cheer for Emma.", ["torcer por", "animar", "esperar por"], 0, "*Cheer for* = torcer por."),
    FB("e8", "vocabulary", "Complete: \"Estou tão orgulhoso de você!\"", "I'm so [[1]] of you!", [["proud"]], "*Proud of* = orgulhoso de."),
    ORD("e9", "Monte a frase: \"Ela deve estar exausta depois de três horas.\"", sentence="t8l6-s6", distractors=["can't"]),
    LS("e10", "Qual frase você ouviu?", "t8l6-s7", "choose_text",
       ["She swam the full distance in thirty minutes.", "She ran the full distance in thirty minutes.", "She swam half the distance in thirty minutes."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t8l6-s4", "choose_translation",
       ["Duzentas pessoas competiram na prova.", "Duas mil pessoas assistiram à prova.", "Vinte pessoas competiram na prova."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l6-s2", "dictation", accept=["You need a wetsuit when the water is cold."], use=P),
]

LESSON = lesson(
    "intermediario-t8-l6", TOPIC, "Integração: o triatlo da Emma",
    "Revisão do Tópico com a mensagem da Emma sobre o treino e o dia da prova, em que a turma deduz, aconselha e torce por ela.",
    ["Entender uma mensagem longa sobre um plano de treino", "Revisar dedução, conselhos, reflexivos e each/both/neither",
     "Acompanhar uma conversa longa com os seis personagens", "Falar de esporte e competição"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
