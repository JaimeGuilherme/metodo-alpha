from common import *

FORMS = "yo soy tú eres me llamo te llamas y usted muy"

vocabulary = [
    V("v-hola", "hola", "oi; olá", "interj.", "/ˈola/", ["s1"],
      note="O **h** é sempre mudo em espanhol: diga /ˈola/."),
    V("v-buenos-dias", "buenos días", "bom dia", "expressão", "/ˈbwenos ˈdias/", ["s2"],
      note="Sempre no plural. Na Espanha, vale da manhã até a hora do almoço (por volta das 14h)."),
    V("v-buenas-tardes", "buenas tardes", "boa tarde", "expressão", "/ˈbwenas ˈtaɾdes/", ["s3"],
      note="Do almoço até escurecer (na Espanha, até umas 20h ou 21h)."),
    V("v-buenas-noches", "buenas noches", "boa noite", "expressão", "/ˈbwenas ˈnotʃes/", ["s4"],
      note="Serve para chegar e para ir embora à noite."),
    V("v-adios", "adiós", "tchau; até mais", "interj.", "/aˈdjos/", ["s9"],
      note="É o \"tchau\" do dia a dia, sem o peso de \"adeus\"."),
    V("v-hasta-luego", "hasta luego", "até logo; até mais", "expressão", "/ˈasta ˈlweɡo/", ["s10"],
      note="Falso amigo: **luego** = depois ≠ **logo** do português (\"imediatamente\"). "
           "Hasta luego é a despedida mais comum, mesmo sem previsão de se ver de novo.",
      tags=FALSO_AMIGO),
    V("v-gracias", "gracias", "obrigado; obrigada", "interj.", "/ˈɡɾaθjas/", ["s7"],
      note="Igual para homem e mulher. Na Espanha, o **c** antes de **i** soa /θ/, como o th de *think*; "
           "na América, soa /s/."),
    V("v-de-nada", "de nada", "de nada", "expressão", "/de ˈnada/", ["s11"]),
    V("v-si", "sí", "sim", "adv.", "/ˈsi/", ["s12"],
      note="Com acento: **sí** = sim. Sem acento, **si** = se (condição)."),
    V("v-no", "no", "não", "adv.", "/ˈno/", ["s13"],
      note="Uma palavra só, sem til: no."),
    V("v-bien", "bien", "bem", "adv.", "/ˈbjen/", ["s7"]),
    V("v-que-tal", "¿Qué tal?", "Tudo bem?; Como vai?", "expressão", "/ˈke ˈtal/", ["s1"],
      note="Cumprimento muito comum. Resposta típica: Bien, gracias. ¿Y tú?"),
]

grammar = [
    G("g1", "Cumprimentar e despedir-se", [
        TXT("Os cumprimentos mudam com a hora do dia. Na Espanha, a \"manhã\" vai até o almoço, que costuma ser "
            "por volta das 14h, e a \"tarde\" vai até escurecer."),
        TAB(["Quando", "Cumprimento"], [
            ["De manhã, até o almoço (por volta das 14h)", "buenos días"],
            ["Do almoço até escurecer", "buenas tardes"],
            ["À noite, ao chegar ou ao sair", "buenas noches"],
            ["A qualquer hora, informal", "hola"],
        ]),
        EX("s2"), EX("s3"), EX("s4"),
        TXT("Para se despedir: **adiós** ou **hasta luego**. Os dois servem para qualquer situação."),
        EX("s9"),
        TIP("Pronúncia: o espanhol tem só **5 vogais**, sempre claras e fechadas. O **e** e o **o** do final "
            "não mudam: **noches** termina em /es/ (não em \"is\") e **buenos**, em /os/ (não em \"us\"). "
            "E o **h** é mudo: **hola** soa /ˈola/."),
        CULT("Na Espanha, entre amigos e conhecidos, o cumprimento costuma vir com **dos besos**: dois beijos "
             "no rosto, primeiro do lado direito. Entre dois homens, é mais comum o aperto de mão."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Soy… e me llamo…", [
        TXT("Para dizer quem você é, use **soy** + nome (\"sou\") ou **me llamo** + nome (\"me chamo\"). "
            "Para falar com a outra pessoa (você), use **eres** e **te llamas**."),
        TAB(["Pessoa", "ser", "llamarse"], [
            ["yo (eu)", "soy", "me llamo"],
            ["tú (você)", "eres", "te llamas"],
        ]),
        PAT("Apresentar-se", ("Soy", None), ("nome", "seu nome")),
        PAT("Apresentar-se", ("Me llamo", None), ("nome", "seu nome")),
        EX("s5"), EX("s6"), EX("s14"),
        TXT("O pronome **yo** quase sempre fica de fora, porque **soy** já mostra que é \"eu\". "
            "Ele aparece só para dar ênfase ou contraste: Yo soy Lucía. (\"Eu é que sou a Lucía.\")"),
        EX("s15"),
        WARN("✗ Yo es Júlia. → ✓ Soy Júlia.\n\n"
             "✗ Me llamo es Júlia. → ✓ Me llamo Júlia.\n\n"
             "Com **yo**, o verbo ser é sempre **soy**; e **me llamo** já é o verbo: não leva **es**."),
    ], practice=["e4", "e5", "e6"], minutes=6),
    G("g3", "Tú × usted e a resposta ao ¿Qué tal?", [
        TXT("Em espanhol há duas formas de dizer \"você\":\n\n"
            "- **tú**: informal, com amigos, colegas e pessoas da sua idade. Na Espanha, o tú é muito usado.\n"
            "- **usted**: de respeito, com pessoas mais velhas ou desconhecidas em situação formal. "
            "Equivale a \"o senhor\" e \"a senhora\"."),
        TAB(["Situação", "Pergunta", "Resposta"], [
            ["Informal", "¿Qué tal?", "Bien, gracias. ¿Y tú?"],
            ["Com usted", "¿Qué tal?", "Muy bien, gracias. ¿Y usted?"],
        ]),
        EX("s7"), EX("s8"),
        WARN("✗ ¿Y tu? → ✓ ¿Y tú?\n\n"
             "Com acento, **tú** = você. Sem acento, **tu** = teu, tua."),
        CULT("América: em vários países, o **usted** é mais frequente do que na Espanha. Na Colômbia, terra do "
             "Mateo, muita gente usa usted até com amigos e família."),
    ], practice=["e7", "e8"], minutes=5),
]

sentences = [
    S("s1", "¡Hola! ¿Qué tal?", "Oi! Tudo bem?"),
    S("s2", "Buenos días, Lucía.", "Bom dia, Lucía."),
    S("s3", "Buenas tardes, Javier.", "Boa tarde, Javier."),
    S("s4", "Buenas noches, Mateo.", "Boa noite, Mateo."),
    S("s5", "Hola, soy Júlia.", "Oi, sou a Júlia."),
    S("s6", "Me llamo Lucía.", "Eu me chamo Lucía.", literal="Me chamo Lucía."),
    S("s7", "Bien, gracias. ¿Y tú?", "Bem, obrigada. E você?"),
    S("s8", "Muy bien, gracias. ¿Y usted?", "Muito bem, obrigada. E a senhora?", register="polite"),
    S("s9", "¡Adiós! ¡Hasta luego!", "Tchau! Até mais!"),
    S("s10", "Hasta luego, Mateo.", "Até mais, Mateo."),
    S("s11", "De nada, Júlia.", "De nada, Júlia."),
    S("s12", "Sí, soy Lucía.", "Sim, sou a Lucía."),
    S("s13", "No, soy Júlia.", "Não, sou a Júlia."),
    S("s14", "Hola, ¿eres Lucía?", "Oi, você é a Lucía?"),
    S("s15", "Yo soy Lucía. ¿Y tú?", "Eu sou a Lucía. E você?"),
]

situations = [
    SIT("d1", "Na porta do apartamento",
        "Júlia acaba de chegar a Madrid. À tarde, ela toca a campainha do apartamento que vai dividir com Lucía.",
        ["lucia", "julia"], [
            L("d1-1", "lucia", "¡Hola!", "Oi!"),
            L("d1-2", "julia", "Hola, buenas tardes. Soy Júlia.", "Oi, boa tarde. Sou a Júlia."),
            L("d1-3", "lucia", "¡Hola, Júlia! Me llamo Lucía. ¿Qué tal?", "Oi, Júlia! Eu me chamo Lucía. Tudo bem?"),
            L("d1-4", "julia", "Bien, gracias. ¿Y tú?", "Bem, obrigada. E você?"),
            L("d1-5", "lucia", "Muy bien.", "Muito bem."),
        ]),
    SIT("d2", "Na escada do prédio",
        "De manhã, Júlia encontra uma senhora na escada. Como não a conhece e ela é mais velha, Júlia usa usted.",
        ["carmen", "julia"], [
            L("d2-1", "carmen", "Buenos días.", "Bom dia."),
            L("d2-2", "julia", "Buenos días. ¿Qué tal?", "Bom dia. Tudo bem?"),
            L("d2-3", "carmen", "Muy bien, gracias. ¿Y usted?", "Muito bem, obrigada. E você?",
              note="A senhora também trata a Júlia por usted, porque ainda não se conhecem."),
            L("d2-4", "julia", "Bien, gracias. ¡Hasta luego!", "Bem, obrigada. Até mais!"),
            L("d2-5", "carmen", "¡Adiós!", "Tchau!"),
        ]),
    SIT("d3", "No bar da esquina",
        "À noite, Júlia entra no bar da esquina. Quem atende é Mateo, que lhe serve um chá.",
        ["mateo", "julia"], [
            L("d3-1", "mateo", "¡Buenas noches!", "Boa noite!"),
            L("d3-2", "julia", "Buenas noches. Soy Júlia.", "Boa noite. Sou a Júlia."),
            L("d3-3", "mateo", "Hola, Júlia. Yo soy Mateo.", "Oi, Júlia. Eu sou o Mateo."),
            L("d3-4", "julia", "Gracias, Mateo.", "Obrigada, Mateo.",
              note="Para agradecer o chá. Gracias é igual para homem e mulher."),
            L("d3-5", "mateo", "De nada. ¡Hasta luego!", "De nada. Até mais!"),
        ]),
]

exercises = [
    MC("e1", "vocabulary", "Em Madrid, são 10h da manhã. Como você cumprimenta?", "10:00",
       ["Buenos días.", "Buenas tardes.", "Buenas noches."], 0,
       "Buenos días vale da manhã até a hora do almoço."),
    MC("e2", "vocabulary", "São 16h em Madrid. Qual cumprimento é o certo?", "16:00",
       ["Buenas tardes.", "Buenos días.", "Buenas noches."], 0,
       "Depois do almoço e até escurecer: buenas tardes."),
    MC("e3", "vocabulary", "São 22h e você vai embora do bar. O que você diz?", "22:00",
       ["¡Buenas noches!", "¡Buenos días!", "¡Buenas tardes!"], 0,
       "Buenas noches serve para chegar e para ir embora à noite."),
    MC("e4", "grammar", "Escolha a frase certa para se apresentar.", "Eu sou a Júlia.",
       ["Soy Júlia.", "Yo es Júlia.", "Me llamo es Júlia."], 0,
       "✗ Yo es → ✓ soy. ✗ Me llamo es → ✓ me llamo (sem es)."),
    FB("e5", "grammar", "Complete: \"Eu me chamo Lucía.\"", "Me [[a]] Lucía.", {"a": ["llamo"]},
       "Me llamo = eu me chamo."),
    FB("e6", "grammar", "Complete com o verbo ser: \"Oi, sou o Mateo.\"", "Hola, [[a]] Mateo.", {"a": ["soy"]},
       "Com yo (eu), o verbo ser é soy."),
    MC("e7", "grammar", "Lucía pergunta isto. Qual resposta combina?", "¿Qué tal?",
       ["Bien, gracias. ¿Y tú?", "Me llamo Lucía.", "De nada."], 0,
       "¿Qué tal? pede uma resposta como Bien, gracias, e é educado devolver a pergunta: ¿Y tú?"),
    MC("e8", "grammar", "Você fala com uma senhora que não conhece. Qual pergunta é a mais respeitosa?",
       "Muy bien, gracias…", ["¿Y usted?", "¿Y tú?"], 0,
       "Com pessoas mais velhas ou desconhecidas, use usted."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s10", "choose_text",
        ["Hasta luego, Mateo.", "Buenas noches, Mateo.", "Buenos días, Mateo."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s7", "choose_translation",
        ["Bem, obrigada. E você?", "Muito bem. E a senhora?", "De nada. Até mais."], 0),
    ORD("e11", "Monte a frase.", "s8"),
    MC("e12", "vocabulary", "Falso amigo: em espanhol, luego significa…", "luego",
       ["depois", "imediatamente", "cedo"], 0,
       "Luego = depois. Por isso hasta luego é \"até mais\", sem pressa nenhuma."),
    LIS("e13", "Ouça e escreva a frase.", "s6", "dictation", accept=["Me llamo Lucía."],
        explanation="Lucía tem acento no í."),
]

LESSON = LESSON(
    "basico-t1-l1", "basico-t1", "¡Hola! Eu sou…",
    "Cumprimente conforme a hora do dia, apresente-se com soy e me llamo e despeça-se.",
    ["Cumprimentar conforme a hora do dia", "Apresentar-se com soy e me llamo",
     "Perguntar ¿Qué tal? e responder com tú ou usted", "Despedir-se"],
    25, 50, vocabulary, grammar, sentences, situations, exercises)
