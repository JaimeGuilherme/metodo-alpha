from alpha import *

TOPIC = "intermediario-t13"
LEX = []

SENTENCES = [
    S("t13l3-s1", "The Day of the Dead is celebrated on November first and second.", "O Dia dos Mortos é celebrado em 1º e 2 de novembro.", highlight=["is celebrated"], tts="The Day of the Dead is celebrated on November first and second."),
    S("t13l3-s2", "The altar is decorated with flowers and candles.", "O altar é decorado com flores e velas.", highlight=["is decorated"]),
    S("t13l3-s3", "Photos of the family's dead relatives are put on the altar.", "Fotos dos parentes falecidos da família são colocadas no altar.", highlight=["are put"]),
    S("t13l3-s4", "This special bread is only made in October and November.", "Este pão especial só é feito em outubro e novembro.", highlight=["is only made"]),
    S("t13l3-s5", "Sugar skulls are given to children.", "Caveiras de açúcar são dadas às crianças.", highlight=["are given"]),
    S("t13l3-s6", "The graves are cleaned and decorated by the families.", "Os túmulos são limpos e decorados pelas famílias.", highlight=["are cleaned and decorated"]),
    S("t13l3-s7", "My grandfather died ten years ago.", "O meu avô morreu dez anos atrás."),
    S("t13l3-s8", "It's not a sad day for the dead. It's a party.", "Não é um dia triste para os mortos. É uma festa."),
    S("t13l3-s9", "We built an altar in the living room.", "Montamos um altar na sala."),
    S("t13l3-s10", "The children painted their faces like skulls.", "As crianças pintaram o rosto como caveiras."),
    S("t13l3-s11", "Marigolds are the flowers of the Day of the Dead.", "Os cravos-de-defunto são as flores do Dia dos Mortos."),
    S("t13l3-s12", "At night, families go to the cemetery.", "À noite, as famílias vão ao cemitério."),
    S("t13l3-s13", "We sat next to my grandfather's grave.", "Sentamos ao lado do túmulo do meu avô."),
    S("t13l3-s14", "It's a day to honor our ancestors.", "É um dia para honrar os nossos antepassados."),
    S("t13l3-s15", "It's a very old tradition.", "É uma tradição muito antiga."),
    S("t13l3-s16", "People believe the souls of the dead come back for one night.", "As pessoas acreditam que as almas dos mortos voltam por uma noite."),
]

SITUATIONS = [
    SIT("t13l3-d1", "O altar",
        "Quarta-feira, 1º de novembro, em Guadalajara. Na casa da avó do Sam, a Carmen mostra o altar para a Bia e o Rafa.",
        [
            L("t13l3-d1-1", "carmen", "This is our altar. It's decorated with marigolds, candles and sugar skulls.", "Este é o nosso altar. É decorado com cravos-de-defunto, velas e caveiras de açúcar."),
            L("t13l3-d1-2", "bia", "It's beautiful! And the photos? Who are they?", "É lindo! E as fotos? Quem são?"),
            L("t13l3-d1-3", "carmen", "Photos of our dead relatives are put on the altar. That's my father. He died ten years ago.", "Fotos dos nossos parentes falecidos são colocadas no altar. Esse é o meu pai. Ele morreu dez anos atrás."),
            L("t13l3-d1-4", "rafa", "I'm sorry. Why is there food on the altar?", "Sinto muito. Por que tem comida no altar?"),
            L("t13l3-d1-5", "carmen", "People believe the souls of the dead come back for one night. So we put their favorite food here. My father loved spicy food.", "As pessoas acreditam que as almas dos mortos voltam por uma noite. Então a gente põe a comida preferida deles aqui. O meu pai adorava comida apimentada."),
            L("t13l3-d1-6", "bia", "And what's that bread?", "E que pão é esse?"),
            L("t13l3-d1-7", "carmen", "It's the bread of the dead. It's only made in October and November. Try it!", "É o pão dos mortos, o pan de muerto. Só é feito em outubro e novembro. Experimenta!"),
            L("t13l3-d1-8", "bia", "It's delicious. In Brazil, it's a sad day. Here it's like a party!", "Que delícia. No Brasil, é um dia triste. Aqui parece uma festa!"),
        ], 3),
    SIT("t13l3-d2", "No cemitério",
        "Na mesma noite. A família vai ao cemitério, cheio de velas e música. O Sam explica a tradição ao Rafa.",
        [
            L("t13l3-d2-1", "rafa", "Wow, the cemetery is full of people and music!", "Nossa, o cemitério está cheio de gente e de música!"),
            L("t13l3-d2-2", "sam", "Yes. At night, families go to the cemetery. The graves are cleaned and decorated by the families.", "É. À noite, as famílias vão ao cemitério. Os túmulos são limpos e decorados pelas famílias."),
            L("t13l3-d2-3", "rafa", "And the yellow flowers everywhere?", "E as flores amarelas por todo lado?"),
            L("t13l3-d2-4", "sam", "Marigolds. People say their smell helps the souls find the way home.", "Cravos-de-defunto. Dizem que o cheiro delas ajuda as almas a achar o caminho de casa."),
            L("t13l3-d2-5", "carmen", "Come, everybody. Let's sit next to my father's grave. We'll tell stories about him.", "Venham, todos. Vamos sentar ao lado do túmulo do meu pai. Vamos contar histórias sobre ele."),
            L("t13l3-d2-6", "rafa", "It's a beautiful way to honor your ancestors.", "É um jeito lindo de honrar os antepassados."),
            L("t13l3-d2-7", "sam", "It's a very old tradition. For us, the dead are never really gone.", "É uma tradição muito antiga. Para nós, os mortos nunca vão embora de verdade."),
        ], 3),
]

VOCAB = [
    V("v3-die", "die", "morrer", "verbo", "daɪ", "t13l3-s7", note="Passado: *died*. Adjetivo: *dead* (morto)."),
    V("v3-dead", "dead", "morto; os mortos", "adjetivo", "ded", "t13l3-s8", note="*The dead* = os mortos."),
    V("v3-altar", "altar", "altar", "substantivo", "ˈɔːltɚ", "t13l3-s9"),
    V("v3-skull", "skull", "caveira, crânio", "substantivo", "skʌl", "t13l3-s10", note="*Sugar skull* = caveira de açúcar."),
    V("v3-marigold", "marigold", "cravo-de-defunto (flor laranja ou amarela)", "substantivo", "ˈmerɪɡoʊld", "t13l3-s11"),
    V("v3-cemetery", "cemetery", "cemitério", "substantivo", "ˈseməteri", "t13l3-s12"),
    V("v3-grave", "grave", "túmulo, sepultura", "substantivo", "ɡreɪv", "t13l3-s13"),
    V("v3-honor", "honor", "honrar, homenagear", "verbo", "ˈɑːnɚ", "t13l3-s14", note="O *h* é mudo: \"ÓNER\"."),
    V("v3-ancestor", "ancestor", "antepassado", "substantivo", "ˈænsestɚ", "t13l3-s14"),
    V("v3-tradition", "tradition", "tradição", "substantivo", "trəˈdɪʃən", "t13l3-s15"),
    V("v3-soul", "soul", "alma", "substantivo", "soʊl", "t13l3-s16"),
    V("v3-smell", "smell", "cheiro; cheirar", "substantivo", "smel", "t13l3-d2-4"),
]

GRAMMAR = [
    G("g-passiva-presente-rev", "Passiva do presente (revisão) para descrever tradições", 10, [
        T("Para descrever **como uma tradição é feita**, a passiva do presente é perfeita: o foco é no costume, não em quem faz. **am/is/are** + **particípio**."),
        TB(["Ativa", "Passiva"],
           [["People celebrate the Day of the Dead on November first.", "The Day of the Dead is celebrated on November first."],
            ["Families decorate the altar with flowers.", "The altar is decorated with flowers."],
            ["People give sugar skulls to children.", "Sugar skulls are given to children."],
            ["Families clean the graves.", "The graves are cleaned by the families."]]),
        EX("t13l3-s1"), EX("t13l3-s2"), EX("t13l3-s3"), EX("t13l3-s4"), EX("t13l3-s5"), EX("t13l3-s6"),
        WARN("✗ *The altar is decorate with flowers.* → ✓ *The altar is decorated with flowers.*\n\n✗ *Sugar skulls is given to children.* → ✓ *Sugar skulls are given…* (plural: *are*)\n\n"
             "*Die* (morrer, verbo) × *dead* (morto, adjetivo): *He died ten years ago.* / *He is dead.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-dia-muertos", "O Día de Muertos", 4, [
        T("No México, o Día de Muertos (1º e 2 de novembro) não é um dia de luto: é uma festa para receber as almas dos parentes. Palavras-chave: *altar*, *marigolds*, *sugar skulls*, *cemetery*, *graves*, *ancestors*."),
        EX("t13l3-s11"), EX("t13l3-s12"), EX("t13l3-s14"), EX("t13l3-s16"),
        CULT("O Día de Muertos é Patrimônio Cultural da Humanidade pela UNESCO. As famílias montam uma *ofrenda* (altar) com fotos, velas, comida, *pan de muerto* e cravos-de-defunto, e passam a noite no cemitério com música e histórias. Em Guadalajara e no estado de Jalisco, a festa toma as ruas."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "The altar is ___ with flowers and candles.", ["decorated", "decorate", "decorating"], 0, "Passiva: *is* + particípio."),
    MC("e2", "grammar", "Complete a frase.", "Sugar skulls ___ given to children.", ["are", "is", "were be"], 0, "Plural: *are* + particípio."),
    MC("e3", "grammar", "Qual frase está na passiva?", "Escolha a opção certa.",
       ["The graves are cleaned by the families.", "The families clean the graves.", "The families are cleaning the graves."], 0, "*are cleaned by*."),
    FB("e4", "grammar", "Complete: \"Este pão só é feito em outubro e novembro.\"", "This bread is only [[1]] in October and November.", [["made"]], "Particípio de *make*: *made*."),
    MC("e5", "grammar", "Complete a frase.", "My grandfather ___ ten years ago.", ["died", "dead", "is dead"], 0, "Verbo no passado: *died*."),
    MC("e6", "vocabulary", "O que é *a grave*?", "We sat next to my grandfather's grave.", ["um túmulo", "um altar", "uma vela"], 0, "*Grave* = túmulo."),
    MC("e7", "vocabulary", "O que significa *honor*?", "It's a day to honor our ancestors.", ["honrar", "esquecer", "chorar"], 0, "*Honor* = honrar."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "It's a very old ___.", ["tradition", "skull", "soul"], 0, "*Tradition* = tradição."),
    ORD("e9", "Monte a frase: \"O altar é decorado com flores e velas.\"", sentence="t13l3-s2", distractors=["decorate"]),
    LS("e10", "Qual frase você ouviu?", "t13l3-s16", "choose_text",
       ["People believe the souls of the dead come back for one night.", "People believe the dead never come back.", "People say the souls stay for one week."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t13l3-s12", "choose_translation",
       ["À noite, as famílias vão ao cemitério.", "À noite, as famílias ficam em casa.", "De manhã, as famílias vão à igreja."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t13l3-s15", "dictation", accept=["It's a very old tradition.", "It is a very old tradition."], use=P),
]

LESSON = lesson(
    "intermediario-t13-l3", TOPIC, "Tradições",
    "A passiva do presente (revisão) para descrever as tradições do Día de Muertos em Guadalajara, com a Carmen, e o vocabulário de altares, cemitérios e homenagens.",
    ["Descrever uma tradição com a passiva do presente", "Diferenciar die e dead",
     "Entender as tradições do Día de Muertos", "Falar de família e antepassados"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
