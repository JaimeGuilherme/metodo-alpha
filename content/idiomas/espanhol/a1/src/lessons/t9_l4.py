from common import *

FORMS = ""

vocabulary = [
    V("v-apetecer", "apetecer (3ª pessoa)", "ter vontade de; estar a fim de", "verbo", "/apeteˈθeɾ/", ["s1"],
      note="Funciona como gustar: ¿te apetece un café? ¿te apetecen unas tapas? Só se usa apetece e apetecen."),
    V("v-celebrar", "celebrar", "comemorar; celebrar", "verbo", "/θeleˈbɾaɾ/", ["s5"]),
    V("v-invitacion", "la invitación", "o convite", "subst. f.", "/la imbitaˈθjon/", ["s6"], note="De invitar (T6)."),
    V("v-felicidades", "¡Felicidades!", "Parabéns! (aniversário, datas)", "expressão", "/feliθiˈdades/", ["s7"],
      note="Para aniversários e festas: ¡Felicidades! ou ¡Feliz cumpleaños!"),
    V("v-enhorabuena", "¡Enhorabuena!", "Parabéns! (por uma conquista)", "expressão", "/enoɾaˈbwena/", ["s8"],
      note="Para uma conquista: trabalho novo, prova, casamento. Em uma palavra só."),
    V("v-otro-dia", "otro día", "outro dia", "expressão", "/ˈotɾo ˈdia/", ["s4"],
      note="Sem artigo: otro día, otra vez (✗ un otro día)."),
    V("v-pastel", "el pastel", "o doce (de confeitaria); o bolinho", "subst. m.", "/el pasˈtel/", ["s10"], tags=FALSO_AMIGO,
      note="≠ português: el pastel é um doce de confeitaria. O pastel brasileiro, frito, seria una empanadilla."),
    V("v-tarta", "la tarta", "o bolo (de festa)", "subst. f.", "/la ˈtaɾta/", ["s9"],
      note="O bolo de aniversário é la tarta de cumpleaños."),
]

grammar = [
    G("g1", "¿Te apetece…?", [
        TXT("Para convidar de um jeito simpático, use **apetecer**, que funciona como gustar: **¿Te apetece venir a "
            "mi fiesta?** (está a fim de vir?), **¿Te apetece un café?**, **¿Os apetece ir al cine?** Com várias "
            "coisas, **apetecen**: me apetecen unas tapas. Com usted: **¿Le apetece…?**"),
        TAB(["Convite", "Aceitar", "Recusar"], [
            ["¿Te apetece venir a cenar?", "¡Claro! / ¡Vale! / ¡Qué guay!", "Lo siento, es que trabajo."],
            ["¿Le apetece un café?", "Sí, gracias.", "Gracias, otro día."],
        ]),
        EX("s1"), EX("s2"), EX("s11"), EX("s12"),
        WARN("✗ ¿Te apetece de venir? → ✓ ¿Te apetece venir?\n\n"
             "✗ Me apetece unas tapas. → ✓ Me apetecen unas tapas.\n\n"
             "✗ Un otro día. → ✓ Otro día."),
        TIP("O **x** = /ks/ de **excursión** e **próximo** contrasta com o **j** = /x/ de **México**, que é exceção. Em "
            "**enhorabuena**, o **h** é mudo: e-no-ra-BUE-na."),
    ], practice=["e1", "e2", "e3"], minutes=5),
    G("g2", "Recusar com educação", [
        TXT("Para recusar um convite sem ofender: **Lo siento, es que…** + a razão, e proponha **otro día**: Lo "
            "siento, es que trabajo esa noche. ¿Otro día? E para agradecer: **Gracias por la invitación.**"),
        EX("s3"), EX("s4"), EX("s6"),
        CULT("Na Espanha, quem faz aniversário é quem convida e, muitas vezes, quem paga a rodada. E recusar com "
             "**es que…** é o normal: dar uma razão curta é mais educado que um não seco."),
    ], practice=["e4", "e5"], minutes=4),
    G("g3", "¡Felicidades! × ¡Enhorabuena! e la tarta × el pastel", [
        TXT("**¡Felicidades!** é para aniversários e datas (¡Felicidades, Thiago!). **¡Enhorabuena!** é para uma "
            "conquista: um trabalho novo, uma prova aprovada. Na festa, o bolo de aniversário é **la tarta**; **el "
            "pastel** é um doce de confeitaria, um bolinho."),
        EX("s5"), EX("s7"), EX("s8"), EX("s9"), EX("s10"),
        WARN("✗ ¡Parabéns! → ✓ ¡Felicidades! (aniversário) / ¡Enhorabuena! (conquista).\n\n"
             "✗ Un pastel de carne frito (o pastel brasileiro). → ✓ Una empanadilla."),
    ], practice=["e6", "e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "¿Te apetece venir a mi fiesta?", "Você está a fim de vir à minha festa?"),
    S("s2", "Me apetece un café.", "Estou com vontade de um café."),
    S("s3", "Lo siento, es que trabajo esa noche.", "Sinto muito, é que eu trabalho nessa noite."),
    S("s4", "¡Vale! Otro día.", "Tá bom! Outro dia."),
    S("s5", "Voy a celebrar mi cumpleaños en casa.", "Vou comemorar meu aniversário em casa."),
    S("s6", "Gracias por la invitación.", "Obrigado pelo convite."),
    S("s7", "¡Felicidades! Hoy es tu cumpleaños.", "Parabéns! Hoje é o seu aniversário."),
    S("s8", "¡Enhorabuena por el trabajo nuevo!", "Parabéns pelo trabalho novo!"),
    S("s9", "Doña Carmen va a hacer una tarta.", "A dona Carmen vai fazer um bolo."),
    S("s10", "¿Te apetece un pastel con el café?", "Está a fim de um doce com o café?"),
    S("s11", "¿Os apetece ir al cine?", "Vocês estão a fim de ir ao cinema?"),
    S("s12", "A Mateo le apetecen unas tapas.", "O Mateo está com vontade de umas tapas."),
]

situations = [
    SIT("d1", "Trabalho novo e um convite",
        "Terça, 17 de novembro, à noite, no bar. O Thiago conta uma novidade ao Mateo.",
        ["thiago", "mateo"], [
            L("d1-1", "thiago", "Mateo, ¡tengo un trabajo nuevo en una empresa de informática!",
              "Mateo, tenho um trabalho novo numa empresa de informática!"),
            L("d1-2", "mateo", "¡Enhorabuena, Thiago! ¿Cuándo empiezas?", "Parabéns, Thiago! Quando você começa?"),
            L("d1-3", "thiago", "El primero de diciembre. Y el lunes treinta es mi cumpleaños.",
              "No dia primeiro de dezembro. E na segunda, dia trinta, é o meu aniversário."),
            L("d1-4", "thiago", "¿Te apetece venir a cenar a casa?", "Está a fim de vir jantar lá em casa?"),
            L("d1-5", "mateo", "¡Claro! Los lunes no trabajo. ¿A qué hora?", "Claro! Às segundas eu não trabalho. A que horas?"),
            L("d1-6", "thiago", "A las nueve. Vamos a celebrarlo con Júlia y Lucía.", "Às nove. Vamos comemorar com a Júlia e a Lucía."),
            L("d1-7", "mateo", "Gracias por la invitación. ¿Llevo unos pasteles?", "Obrigado pelo convite. Levo uns doces?"),
            L("d1-8", "thiago", "¡Sí! Me encantan los pasteles de queso.", "Levo! Adoro pastel de queijo.",
              note="O Thiago pensa no pastel brasileiro, frito e salgado. Na Espanha, el pastel é doce: pastel de queso é "
                   "uma torta doce de queijo."),
            L("d1-9", "mateo", "¡Vale! Hasta el lunes.", "Combinado! Até segunda."),
        ], minutes=3),
    SIT("d2", "O convite para doña Carmen",
        "Quinta, 19 de novembro, no portal. O Thiago convida doña Carmen, que o trata por usted.",
        ["thiago", "carmen"], [
            L("d2-1", "thiago", "Buenas tardes, doña Carmen. El lunes treinta celebro mi cumpleaños.",
              "Boa tarde, dona Carmen. Na segunda, dia trinta, comemoro meu aniversário."),
            L("d2-2", "thiago", "¿Le apetece venir a casa a las nueve?", "A senhora está a fim de vir lá em casa às nove?"),
            L("d2-3", "carmen", "Muchas gracias, hijo. Pero lo siento, es que por la noche no salgo.",
              "Muito obrigada, meu filho. Mas sinto muito, é que à noite eu não saio."),
            L("d2-4", "thiago", "¡Qué pena! Otro día, ¿vale?", "Que pena! Outro dia, combinado?"),
            L("d2-5", "carmen", "Claro. Y voy a hacer una tarta para usted.", "Claro. E vou fazer um bolo para o senhor."),
            L("d2-6", "thiago", "¡Una tarta! Muchas gracias.", "Um bolo! Muito obrigado."),
            L("d2-7", "carmen", "Y el lunes, ¡muchas felicidades!", "E na segunda, parabéns!"),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa?", "¿Te ___ venir a mi fiesta?", ["apetece", "apetecen", "apetezco"], 0,
       "Com infinitivo: apetece."),
    MC("e2", "grammar", "Qual forma completa?", "A Mateo le ___ unas tapas.", ["apetecen", "apetece", "apetecemos"], 0,
       "Unas tapas é plural: apetecen."),
    FB("e3", "grammar", "Complete com o pronome (usted).", "¿[[a]] apetece venir a casa?", {"a": ["Le"]}),
    MC("e4", "vocabulary", "Recuse com educação.", "¿Te apetece venir a cenar?",
       ["Lo siento, es que trabajo esa noche.", "No.", "¡Enhorabuena!"], 0),
    FB("e5", "vocabulary", "Complete: \"Obrigado pelo convite.\"", "Gracias por la [[a]].", {"a": ["invitación"]}),
    MC("e6", "vocabulary", "Seu amigo conseguiu um trabalho novo. O que você diz?", "Tengo un trabajo nuevo.",
       ["¡Enhorabuena!", "¡Felicidades por tu cumpleaños!", "¡Qué pena!"], 0),
    MC("e7", "vocabulary", "Na Espanha, o bolo de aniversário é…", "o bolo de aniversário",
       ["la tarta", "el pastel frito", "la empanadilla"], 0),
    LIS("e8", "Ouça e escolha o que foi dito.", "s3", "choose_text",
        ["Lo siento, es que trabajo esa noche.", "Lo siento, es que estudio esa noche.", "Lo siento, es que trabajo esa tarde."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s6", "choose_translation",
        ["Obrigado pelo convite.", "Obrigado pela festa.", "Obrigado pelo bolo."], 0),
    ORD("e10", "Monte a frase.", "s5"),
    LIS("e11", "Ouça e escreva a frase.", "s1", "dictation", accept=["¿Te apetece venir a mi fiesta?"]),
    MC("e12", "vocabulary", "Em espanhol, el pastel é…", "el pastel",
       ["um doce de confeitaria", "um salgado frito", "um prato de carne"], 0, "O pastel brasileiro seria una empanadilla."),
    MC("e13", "vocabulary", "É o aniversário da Lucía. O que você diz?", "Hoy es mi cumpleaños.",
       ["¡Felicidades!", "¡Enhorabuena por el examen!", "¡Lo siento!"], 0),
]

LESSON = LESSON(
    "basico-t9-l4", "basico-t9", "Convites",
    "Convidar com ¿Te apetece…?, aceitar e recusar com es que, ¡Felicidades! × ¡Enhorabuena! e o falso amigo pastel.",
    ["Convidar com ¿Te apetece…?", "Aceitar e recusar com educação (es que…, otro día)",
     "Diferenciar ¡Felicidades! de ¡Enhorabuena!", "Não cair em pastel (doce) × tarta"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
