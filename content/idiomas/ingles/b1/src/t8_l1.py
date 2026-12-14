from alpha import *

TOPIC = "intermediario-t8"
LEX = []

SENTENCES = [
    S("t8l1-s1", "You must be tired after that run.", "Você deve estar cansado depois dessa corrida.", highlight=["must be"]),
    S("t8l1-s2", "He can't be thirsty. He just drank a big bottle of water.", "Ele não pode estar com sede. Acabou de beber uma garrafa grande de água.", highlight=["can't be"]),
    S("t8l1-s3", "That man might be her coach.", "Aquele homem pode ser o treinador dela.", highlight=["might be"]),
    S("t8l1-s4", "She could be at the pool. She swims on Tuesdays.", "Ela pode estar na piscina. Ela nada às terças.", highlight=["could be"]),
    S("t8l1-s5", "Always warm up before you run.", "Sempre aqueça antes de correr.", highlight=["warm up"]),
    S("t8l1-s6", "We warmed up for ten minutes.", "A gente aqueceu por dez minutos."),
    S("t8l1-s7", "Emma is a true athlete.", "A Emma é uma atleta de verdade."),
    S("t8l1-s8", "Her training starts at six in the morning.", "O treino dela começa às seis da manhã."),
    S("t8l1-s9", "My legs are sore after the gym.", "As minhas pernas estão doloridas depois da academia."),
    S("t8l1-s10", "Stretch your muscles after you run.", "Alongue os músculos depois de correr."),
    S("t8l1-s11", "I don't have any energy today.", "Estou sem energia hoje."),
    S("t8l1-s12", "His shirt is wet with sweat.", "A camiseta dele está molhada de suor."),
    S("t8l1-s13", "Cycling is the hardest part for her.", "O ciclismo é a parte mais difícil para ela."),
    S("t8l1-s14", "I hurt my knee last year.", "Machuquei o joelho no ano passado."),
    S("t8l1-s15", "You must be hungry. Let's eat something.", "Você deve estar com fome. Vamos comer alguma coisa."),
    S("t8l1-s16", "That can't be Tom. He's at work.", "Aquele não pode ser o Tom. Ele está no trabalho."),
]

SITUATIONS = [
    SIT("t8l1-d1", "Depois do treino",
        "Terça-feira, 13 de junho, à noite. A Emma termina o treino no clube de corrida do lago, e o Sam vai encontrá-la.",
        [
            L("t8l1-d1-1", "sam", "Wow, your shirt is wet with sweat. You must be tired.", "Nossa, a sua camiseta está molhada de suor. Deve estar cansada."),
            L("t8l1-d1-2", "emma", "A little. We ran ten kilometers today.", "Um pouco. Corremos dez quilômetros hoje.", tts="A little. We ran ten kilometers today."),
            L("t8l1-d1-3", "sam", "Ten? You must be thirsty too. Here's some water.", "Dez? Deve estar com sede também. Toma uma água."),
            L("t8l1-d1-4", "emma", "Thanks! Look, who's that man with the red cap?", "Valeu! Olha, quem é aquele homem de boné vermelho?"),
            L("t8l1-d1-5", "sam", "He might be a new coach. He's talking to all the runners.", "Pode ser um treinador novo. Ele está falando com todos os corredores."),
            L("t8l1-d1-6", "emma", "He can't be a coach. He didn't warm up or stretch!", "Ele não pode ser treinador. Ele não aqueceu nem alongou!"),
            L("t8l1-d1-7", "sam", "Maybe he's just very friendly.", "Talvez ele seja só muito simpático."),
            L("t8l1-d1-8", "emma", "Or he could be selling running shoes.", "Ou ele pode estar vendendo tênis de corrida."),
            L("t8l1-d1-9", "sam", "You must be hungry after all that. Tacos?", "Você deve estar com fome depois disso tudo. Tacos?"),
            L("t8l1-d1-10", "emma", "Always. But my legs are so sore. Walk slowly!", "Sempre. Mas as minhas pernas estão tão doloridas. Anda devagar!"),
        ], 3),
    SIT("t8l1-d2", "Quem é aquela?",
        "Sábado, 17 de junho, de manhã. A Bia e o Rafa andam de bicicleta perto do lago e veem um grupo de ciclistas.",
        [
            L("t8l1-d2-1", "bia", "Look at that woman on the blue bike. That must be Emma!", "Olha aquela mulher de bicicleta azul. Deve ser a Emma!"),
            L("t8l1-d2-2", "rafa", "It can't be Emma. She's at the pool on Saturday mornings.", "Não pode ser a Emma. Ela fica na piscina nas manhãs de sábado."),
            L("t8l1-d2-3", "bia", "She might be cycling today. Her race is in August.", "Pode ser que hoje ela esteja pedalando. A prova dela é em agosto."),
            L("t8l1-d2-4", "rafa", "Well, you could be right. It's her helmet!", "Bom, você pode ter razão. É o capacete dela!"),
            L("t8l1-d2-5", "bia", "Emma! Over here!", "Emma! Aqui!"),
            L("t8l1-d2-6", "emma", "Hi! I can't stop. This is my training for today.", "Oi! Não posso parar. Este é o meu treino de hoje."),
            L("t8l1-d2-7", "rafa", "She has so much energy. I'm tired just watching her.", "Ela tem tanta energia. Eu fico cansado só de olhar."),
            L("t8l1-d2-8", "bia", "Cycling is the hardest part for her, she says.", "Ela diz que o ciclismo é a parte mais difícil para ela."),
        ], 3),
]

VOCAB = [
    V("v3-warm-up", "warm up", "aquecer (antes do exercício)", "phrasal verb", "ˌwɔːrm ˈʌp", "t8l1-s5",
      note="Também é substantivo: *a warm-up* = um aquecimento.", tags=["phrasal-verb"]),
    V("v3-athlete", "athlete", "atleta", "substantivo", "ˈæθliːt", "t8l1-s7", note="Duas sílabas: \"ÉTH-lit\". ✗ \"a-the-lete\"."),
    V("v3-training", "training", "treino, treinamento", "substantivo", "ˈtreɪnɪŋ", "t8l1-s8", note="Incontável: *my training*, não ✗ *a training*."),
    V("v3-coach", "coach", "treinador, técnico", "substantivo", "koʊtʃ", "t8l1-s3"),
    V("v3-sore", "sore", "dolorido", "adjetivo", "sɔːr", "t8l1-s9", note="*A sore throat* = dor de garganta."),
    V("v3-stretch", "stretch", "alongar(-se), esticar", "verbo", "stretʃ", "t8l1-s10"),
    V("v3-muscle", "muscle", "músculo", "substantivo", "ˈmʌsəl", "t8l1-s10", note="O *c* é mudo: \"MÂ-sol\"."),
    V("v3-energy", "energy", "energia", "substantivo", "ˈenɚdʒi", "t8l1-s11"),
    V("v3-sweat", "sweat", "suor; suar", "substantivo", "swet", "t8l1-s12", note="Pronúncia: \"SUÉT\", rima com *wet*."),
    V("v3-cycling", "cycling", "ciclismo", "substantivo", "ˈsaɪklɪŋ", "t8l1-s13"),
    V("v3-thirsty", "thirsty", "com sede", "adjetivo", "ˈθɝːsti", "t8l1-s2"),
    V("v3-knee", "knee", "joelho", "substantivo", "niː", "t8l1-s14", note="O *k* é mudo: \"NÍ\"."),
]

GRAMMAR = [
    G("g-deducao-presente", "Dedução no presente: must, might, could, can't", 8, [
        T("Para **deduzir** algo sobre o presente a partir do que você vê ou sabe, use um modal + **be** (ou outro verbo):\n\n"
          "- **must** = tenho quase certeza de que **é** → *You must be tired.*\n"
          "- **might / could** = talvez seja → *That man might be her coach.*\n"
          "- **can't** = tenho quase certeza de que **não é** → *He can't be thirsty.*"),
        PAT("Estrutura", "<sujeito>", "must / might / could / can't", "be / <verbo>"),
        TB(["Certeza", "Modal", "Exemplo"],
           [["~100% sim", "must", "You must be hungry."],
            ["talvez", "might / could", "She could be at the pool."],
            ["~100% não", "can't", "That can't be Tom. He's at work."]]),
        EX("t8l1-s1"), EX("t8l1-s2"), EX("t8l1-s3"), EX("t8l1-s16"),
        WARN("✗ *He mustn't be tired. He slept ten hours.* → ✓ *He can't be tired.* (o contrário de *must* na dedução é *can't*)\n\n"
             "✗ *She must to be at the pool.* → ✓ *She must be at the pool.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-warm-up", "Warm up e o vocabulário do treino", 4, [
        T("*Warm up* é aquecer antes do exercício; depois, você alonga (*stretch*). No treino, fale do corpo com *sore*, *muscle*, *knee* e *sweat*."),
        EX("t8l1-s5"), EX("t8l1-s6"), EX("t8l1-s10"), EX("t8l1-s9"),
        CULT("O lago Michigan tem uma ciclovia de quase 30 quilômetros, a Lakefront Trail, cheia de corredores e ciclistas no verão. Muitos clubes de corrida treinam lá à noite."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Você vê alguém suado depois de correr. O que diz?", "You ___ be tired.", ["must", "can't", "mustn't"], 0, "Quase certeza de que sim: *must*."),
    MC("e2", "grammar", "Ele acabou de beber um litro de água. Complete.", "He ___ be thirsty.", ["can't", "must", "mustn't"], 0, "Quase certeza de que não: *can't*."),
    MC("e3", "grammar", "Você não tem certeza. Complete.", "That man ___ be her coach.", ["might", "must", "can't"], 0, "Talvez: *might* ou *could*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["He can't be tired. He slept ten hours.", "He mustn't be tired. He slept ten hours.", "He must to be tired."], 0, "Dedução negativa: *can't*."),
    FB("e5", "grammar", "Complete: \"Ela pode estar na piscina.\"", "She [[1]] be at the pool.", [["could", "might"]], "Possibilidade: *could* ou *might*."),
    MC("e6", "vocabulary", "O que significa *warm up*?", "Always warm up before you run.", ["aquecer", "esfriar", "alongar"], 0, "*Warm up* = aquecer."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "My legs are ___ after the gym.", ["sore", "thirsty", "fit"], 0, "*Sore* = dolorido."),
    MC("e8", "vocabulary", "Qual letra é muda em *knee*?", "I hurt my knee last year.", ["k", "n", "e"], 0, "O *k* não se pronuncia."),
    ORD("e9", "Monte a frase: \"Você deve estar com fome.\"", sentence="t8l1-s15", distractors=["mustn't"]),
    LS("e10", "Qual frase você ouviu?", "t8l1-s13", "choose_text",
       ["Cycling is the hardest part for her.", "Cycling is the easiest part for her.", "Swimming is the hardest part for her."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t8l1-s11", "choose_translation",
       ["Estou sem energia hoje.", "Tenho muita energia hoje.", "Gastei muita energia hoje."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l1-s7", "dictation", accept=["Emma is a true athlete."], use=P),
]

LESSON = lesson(
    "intermediario-t8-l1", TOPIC, "Deve estar cansado",
    "Dedução no presente com must, might, could e can't, o vocabulário de esporte e treino e o phrasal verb warm up.",
    ["Deduzir com must (quase certeza) e can't (quase certeza de que não)", "Falar de possibilidade com might e could",
     "Usar o vocabulário do treino e do corpo", "Usar warm up"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
