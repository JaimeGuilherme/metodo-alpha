from alpha import *

TOPIC = "pre-intermediario-t7"
# plurais irregulares das partes do corpo
LEX = ["feet", "teeth"]

SENTENCES = [
    S("t7l3-s1", "My back hurts.", "Estou com dor nas costas.", literal="As minhas costas doem.", highlight=["My back hurts"]),
    S("t7l3-s2", "Ben hurt his foot at the baseball game.", "O Ben machucou o pé no jogo de beisebol.", highlight=["hurt his foot"]),
    S("t7l3-s3", "Wash your hands, please.", "Lave as mãos, por favor.", highlight=["your hands"]),
    S("t7l3-s4", "Lily has two new teeth.", "A Lily tem dois dentes novos.", highlight=["teeth"]),
    S("t7l3-s5", "My feet hurt after the run.", "Os meus pés doem depois da corrida.", highlight=["My feet hurt"]),
    S("t7l3-s6", "The gym is good for your body.", "A academia faz bem para o corpo."),
    S("t7l3-s7", "I have a cold. My head and my nose hurt.", "Estou resfriado. A minha cabeça e o meu nariz doem."),
    S("t7l3-s8", "Rafa broke his arm when he was a kid.", "O Rafa quebrou o braço quando era criança.", highlight=["broke his arm"]),
    S("t7l3-s9", "Open your mouth, please.", "Abra a boca, por favor."),
    S("t7l3-s10", "She has a beautiful face.", "Ela tem um rosto lindo."),
    S("t7l3-s11", "My ear hurts. I can't hear well.", "O meu ouvido dói. Não consigo ouvir bem."),
    S("t7l3-s12", "Emma has very long legs.", "A Emma tem pernas muito compridas."),
    S("t7l3-s13", "One tooth, two teeth. One foot, two feet.", "Um dente, dois dentes. Um pé, dois pés.", highlight=["tooth", "teeth", "foot", "feet"]),
]

SITUATIONS = [
    SIT("t7l3-d1", "O jogo do Ben",
        "Segunda-feira, 28 de junho. O Tom chega ao escritório e conta o fim de semana para a Bia.",
        [
            L("t7l3-d1-1", "bia", "Good morning, Tom! How was the weekend?", "Bom dia, Tom! Como foi o fim de semana?"),
            L("t7l3-d1-2", "tom", "Not great. Ben hurt his foot at the baseball game.", "Não muito bom. O Ben machucou o pé no jogo de beisebol."),
            L("t7l3-d1-3", "bia", "Oh, no! Is it bad?", "Ah, não! É ruim?"),
            L("t7l3-d1-4", "tom", "No. Kate looked at his foot. He has to rest for a week.", "Não. A Kate olhou o pé dele. Ele tem que descansar uma semana."),
            L("t7l3-d1-5", "bia", "And Lily?", "E a Lily?"),
            L("t7l3-d1-6", "tom", "Lily is happy. She has two new teeth!", "A Lily está feliz. Ela tem dois dentes novos!",
              note="*Tooth* (um dente) → *teeth* (dentes). Sem *s*: ✗ *tooths*."),
        ], 2),
    SIT("t7l3-d2", "Na academia",
        "À noite, na academia, o Rafa reclama de tudo.",
        [
            L("t7l3-d2-1", "emma", "Rafa, are you OK?", "Rafa, você está bem?"),
            L("t7l3-d2-2", "rafa", "No. My back hurts, and my feet hurt.", "Não. Estou com dor nas costas e nos pés.",
              note="O Rafa quase disse *The back hurts* e *my foots* (✗). Com o corpo, o inglês usa o possessivo (*my back*), e o plural de *foot* é **feet**."),
            L("t7l3-d2-3", "emma", "Did you hurt your back?", "Você machucou as costas?"),
            L("t7l3-d2-4", "rafa", "I don't know. Maybe I'm old!", "Não sei. Talvez eu esteja velho!"),
            L("t7l3-d2-5", "emma", "You're 28, Rafa! The gym is good for your body.", "Você tem 28 anos, Rafa! A academia faz bem para o corpo.",
              tts="You're twenty-eight, Rafa! The gym is good for your body."),
            L("t7l3-d2-6", "rafa", "OK. But I broke my arm when I was a kid. I have to be careful!", "Tá. Mas eu quebrei o braço quando era criança. Tenho que tomar cuidado!",
              note="Com parte do corpo, sempre o possessivo: *I broke my arm*. ✗ *I broke the arm*."),
        ], 2),
]

VOCAB = [
    V("v2-body", "body", "corpo", "substantivo", "ˈbɑːdi", "t7l3-s6", note="Plural: *bodies*."),
    V("v2-head", "head", "cabeça", "substantivo", "hed", "t7l3-s7", note="Rima com *bed*."),
    V("v2-face", "face", "rosto", "substantivo", "feɪs", "t7l3-s10", note="Em inglês, *face* é o rosto. *Facebook* vem daí."),
    V("v2-ear", "ear", "orelha; ouvido", "substantivo", "ɪr", "t7l3-s11", note="O inglês usa a mesma palavra para orelha e ouvido."),
    V("v2-nose", "nose", "nariz", "substantivo", "noʊz", "t7l3-s7", note="Rima com *rose*: \"nôuz\"."),
    V("v2-mouth", "mouth", "boca", "substantivo", "maʊθ", "t7l3-s9", note="Termina em *th*: \"máuth\", com a língua entre os dentes."),
    V("v2-tooth", "tooth", "dente", "substantivo", "tuːθ", "t7l3-s13", note="Plural irregular: **teeth**. *Toothbrush* = escova de dente."),
    V("v2-hand", "hand", "mão", "substantivo", "hænd", "t7l3-s3", note="*Wash your hands* = lave as mãos."),
    V("v2-arm", "arm", "braço", "substantivo", "ɑːrm", "t7l3-s8", note="*I broke my arm* = quebrei o braço (com *my*)."),
    V("v2-leg", "leg", "perna", "substantivo", "leɡ", "t7l3-s12", note="*Long legs* = pernas compridas."),
    V("v2-foot", "foot", "pé", "substantivo", "fʊt", "t7l3-s2", note="Plural irregular: **feet**. *Foot* /fʊt/ tem vogal curta; *food* /fuːd/, longa."),
    V("v2-back", "back", "costas", "substantivo", "bæk", "t7l3-s1", note="Singular em inglês: *My back hurts* = estou com dor nas costas."),
]

GRAMMAR = [
    G("g-corpo-possessivo", "O corpo com possessivo: my arm, his foot", 6, [
        T("Com partes do corpo, o inglês usa o **possessivo** (*my, your, his, her…*), e não *the*:\n\n"
          "- *I broke **my** arm.* (português: quebrei **o** braço)\n"
          "- *Ben hurt **his** foot.*\n"
          "- *Wash **your** hands.*\n\n"
          "Para dor, duas estruturas:\n\n"
          "- **My … hurts / hurt**: *My back hurts.* / *My feet hurt.*\n"
          "- **I hurt my …** (machuquei): *Did you hurt your back?*"),
        TB(["Português", "Inglês"],
           [["Quebrei o braço.", "I broke my arm."], ["Estou com dor nas costas.", "My back hurts."], ["Ele machucou o pé.", "He hurt his foot."]]),
        EX("t7l3-s1"), EX("t7l3-s2"), EX("t7l3-s8"), EX("t7l3-s3"),
        WARN("✗ *I broke the arm.* → ✓ *I broke my arm.*\n\n✗ *The back hurts.* → ✓ *My back hurts.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-plurais-corpo", "Plurais irregulares: feet, teeth", 4, [
        T("Dois plurais do corpo não levam *-s*: a vogal muda.\n\n"
          "- **foot → feet** (pé, pés)\n"
          "- **tooth → teeth** (dente, dentes)\n\n"
          "Como você já viu no A1: *man → men*, *woman → women*, *child → children*."),
        TB(["Singular", "Plural"], [["foot", "feet"], ["tooth", "teeth"], ["hand", "hands"], ["ear", "ears"]]),
        EX("t7l3-s13"), EX("t7l3-s4"), EX("t7l3-s5"),
        WARN("✗ *my foots*, ✗ *two tooths* → ✓ *my feet*, *two teeth*"),
        TIP("*Foot* /fʊt/ (pé) e *food* /fuːd/ (comida): a vogal de *foot* é curta e a de *food* é longa."),
        CULT("Nos EUA, a altura das pessoas é dada em pés e polegadas: *five foot six* (5'6\") é cerca de 1,68 m. Um pé tem cerca de 30 cm."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Como se diz \"Quebrei o braço\"?", "Escolha a frase certa.", ["I broke my arm.", "I broke the arm.", "I broke arm."], 0, "Corpo: com possessivo."),
    MC("e2", "grammar", "Complete: \"Estou com dor nas costas.\"", "My back ___.", ["hurts", "hurt", "is hurt"], 0, "*My back* (singular) + *hurts*."),
    FB("e3", "grammar", "Complete com o possessivo.", "Ben hurt [[1]] foot at the baseball game.", [["his"]], "Do Ben: **his**."),
    MC("e4", "grammar", "Complete.", "Wash ___ hands, please.", ["your", "the", "a"], 0, "Possessivo: *your hands*."),
    FB("e5", "grammar", "Escreva o plural de *tooth*.", "Lily has two new [[1]].", [["teeth"]], "*Tooth → teeth*."),
    MC("e6", "grammar", "Complete.", "My ___ hurt after the run.", ["feet", "foots", "foot"], 0, "*Foot → feet* (e o verbo *hurt* no plural)."),
    MC("e7", "vocabulary", "O que é *back*?", "My back hurts.", ["costas", "barriga", "cabeça"], 0, "*Back* = costas."),
    MC("e8", "vocabulary", "Complete: \"Abra a boca.\"", "Open your ___, please.", ["mouth", "nose", "ear"], 0, "*Mouth* = boca."),
    MC("e9", "phonetic", "Qual palavra soa /fʊt/ (vogal curta)?", "Ben hurt his foot.", ["foot", "food", "feet"], 0, "*Foot* tem vogal curta."),
    ORD("e10", "Monte a frase: \"O Rafa quebrou o braço quando era criança.\"", sentence="t7l3-s8", distractors=["the"]),
    LS("e11", "Qual frase você ouviu?", "t7l3-s7", "choose_text",
       ["I have a cold. My head and my nose hurt.", "I have a cold. My head and my ear hurt.", "I had a cold. My hand and my nose hurt."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l3-s1", "dictation", accept=["My back hurts."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t7-l3", TOPIC, "O corpo",
    "Partes do corpo com possessivo (my arm, his foot), My … hurts e I hurt my…, e os plurais irregulares feet e teeth.",
    ["Nomear as partes do corpo", "Usar o possessivo com o corpo", "Dizer onde dói", "Usar feet e teeth"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
