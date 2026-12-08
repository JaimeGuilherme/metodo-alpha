from common import *

FORMS = "estoy estás estamos estáis encima debajo lado delante detrás entre al dónde"

vocabulary = [
    V("v-lampara", "la lámpara", "o abajur; a luminária", "subst. f.", "/la ˈlampaɾa/", ["s3"],
      note="Lámpara é o aparelho. A lâmpada (o bulbo) é la bombilla."),
    V("v-television", "la televisión", "a televisão", "subst. f.", "/la telebiˈsjon/", ["s5"],
      note="No dia a dia, la tele. O aparelho também é el televisor."),
    V("v-nevera", "la nevera", "a geladeira", "subst. f.", "/la neˈbeɾa/", ["s9"],
      note="Também el frigorífico. América: el refrigerador, la heladera (Argentina)."),
    V("v-estanteria", "la estantería", "a estante", "subst. f.", "/la estanteˈɾia/", ["s7"]),
    V("v-cuadro", "el cuadro", "o quadro", "subst. m.", "/el ˈkwadɾo/", ["s4"]),
    V("v-planta", "la planta", "a planta", "subst. f.", "/la ˈplanta/", ["s8"],
      note="Também quer dizer andar de um prédio: la planta baja (o térreo)."),
    V("v-suelo", "el suelo", "o chão", "subst. m.", "/el ˈswelo/", ["s6"],
      note="O chão é el suelo, não el piso (piso = apartamento)."),
    V("v-pared", "la pared", "a parede", "subst. f.", "/la paˈɾed/", ["s4"],
      note="O **d** final é bem fraco. Plural: las paredes."),
    V("v-puerta", "la puerta", "a porta", "subst. f.", "/la ˈpweɾta/", ["s4"]),
    V("v-armario", "el armario", "o armário; o guarda-roupa", "subst. m.", "/el aɾˈmaɾjo/", ["s8"]),
    V("v-cajon", "el cajón", "a gaveta", "subst. m.", "/el kaˈxon/", ["s10"],
      note="Cajón é a gaveta, não o caixão do português (el ataúd). Plural: cajones."),
    V("v-luz", "la luz", "a luz", "subst. f.", "/la ˈluθ/", ["s11"], note="Plural: las luces."),
]

grammar = [
    G("g1", "O verbo estar", [
        TAB(["Pessoa", "estar"], [
            ["yo", "estoy"],
            ["tú", "estás"],
            ["él, ella, usted", "está"],
            ["nosotros, nosotras", "estamos"],
            ["vosotros, vosotras", "estáis"],
            ["ellos, ellas, ustedes", "están"],
        ]),
        TXT("**Estar** diz onde alguém ou alguma coisa está: **¿Dónde estás?** **Estoy en la cocina.** Para "
            "perguntar a localização de uma coisa: **¿Dónde está…?** / **¿Dónde están…?**"),
        EX("s1"), EX("s2"), EX("s12"),
        WARN("✗ ¿Dónde es el baño? → ✓ ¿Dónde está el baño?\n\n"
             "✗ La lámpara es encima de la mesa. → ✓ La lámpara está encima de la mesa.\n\n"
             "Localização de pessoas e coisas é sempre com **estar**."),
    ], practice=["e1", "e2", "e3"], minutes=5),
    G("g2", "Preposições de lugar", [
        TAB(["Preposição", "Sentido"], [
            ["en", "em, dentro de, sobre"],
            ["encima de", "em cima de"],
            ["debajo de", "debaixo de, embaixo de"],
            ["al lado de", "ao lado de"],
            ["delante de", "na frente de"],
            ["detrás de", "atrás de"],
            ["entre … y …", "entre … e …"],
        ]),
        EX("s3"), EX("s4"), EX("s6"), EX("s7"), EX("s8"),
        WARN("✗ debajo la mesa → ✓ debajo de la mesa.\n\n"
             "✗ en frente del sofá → ✓ delante del sofá.\n\n"
             "As preposições compostas levam **de**."),
    ], practice=["e4", "e5", "e6"], minutes=5),
    G("g3", "Al e del", [
        TXT("Como **de + el = del**, também **a + el = al**: **al lado del sofá**. Com **la**, **los** e **las**, nada "
            "muda: **al lado de la puerta**."),
        EX("s9"), EX("s10"),
        WARN("✗ al lado de el armario → ✓ al lado del armario.\n\n"
             "✗ a el salón → ✓ al salón."),
        TIP("Pronúncia: o **t** e o **d** nunca viram \"tch\" e \"dj\" antes de **i** e **e**: **detrás** e "
            "**delante** têm o t e o d de \"tatu\" e \"dado\"."),
    ], practice=["e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "¿Dónde estás?", "Onde você está?"),
    S("s2", "Estoy en la cocina.", "Estou na cozinha."),
    S("s3", "La lámpara está encima de la mesa.", "O abajur está em cima da mesa."),
    S("s4", "El cuadro está en la pared, detrás de la puerta.", "O quadro está na parede, atrás da porta."),
    S("s5", "¿Dónde está la televisión?", "Onde está a televisão?"),
    S("s6", "Mis llaves están en el suelo.", "As minhas chaves estão no chão."),
    S("s7", "Los libros están en la estantería.", "Os livros estão na estante."),
    S("s8", "La planta está entre la ventana y el armario.", "A planta está entre a janela e o armário."),
    S("s9", "La nevera está al lado de la puerta.", "A geladeira está ao lado da porta."),
    S("s10", "Las llaves están en el cajón del armario.", "As chaves estão na gaveta do armário."),
    S("s11", "Hay una luz debajo del cuadro.", "Tem uma luz embaixo do quadro."),
    S("s12", "Estamos en el salón.", "Estamos na sala."),
    S("s13", "¿Vosotros estáis en casa?", "Vocês estão em casa?"),
    S("s14", "El sofá está delante de la televisión.", "O sofá está na frente da televisão."),
]

situations = [
    SIT("d1", "Onde estão as coisas?",
        "Júlia arruma o quarto e não encontra nada. Lucía está na sala.",
        ["julia", "lucia"], [
            L("d1-1", "julia", "Lucía, ¿dónde estás?", "Lucía, onde você está?"),
            L("d1-2", "lucia", "Estoy en el salón.", "Estou na sala."),
            L("d1-3", "julia", "¿Dónde está la lámpara de mi habitación?", "Onde está o abajur do meu quarto?"),
            L("d1-4", "lucia", "Está aquí, encima de la mesa.", "Está aqui, em cima da mesa."),
            L("d1-5", "julia", "¿Y mis llaves?", "E as minhas chaves?"),
            L("d1-6", "lucia", "Están debajo del sofá.", "Estão debaixo do sofá."),
            L("d1-7", "julia", "¿Y el cuadro?", "E o quadro?"),
            L("d1-8", "lucia", "Está en el suelo, detrás de la puerta.", "Está no chão, atrás da porta."),
        ]),
    SIT("d2", "Na sala de doña Carmen",
        "Doña Carmen comprou uma planta e pede ajuda à Júlia para decidir onde colocá-la.",
        ["carmen", "julia"], [
            L("d2-1", "carmen", "Júlia, ¿y la planta? ¿Dónde?", "Júlia, e a planta? Onde?"),
            L("d2-2", "julia", "Entre la ventana y el armario.", "Entre a janela e o armário."),
            L("d2-3", "carmen", "¿Y la lámpara?", "E o abajur?"),
            L("d2-4", "julia", "Al lado del sofá, delante de la estantería.", "Ao lado do sofá, na frente da estante."),
            L("d2-5", "carmen", "¡Muy bien! Gracias, Júlia.", "Muito bem! Obrigada, Júlia."),
        ]),
]

exercises = [
    FB("e1", "grammar", "Complete com o verbo estar.", "Yo [[a]] en la cocina.", {"a": ["estoy"]}),
    FB("e2", "grammar", "Complete com o verbo estar.", "¿Dónde [[a]] mis llaves?", {"a": ["están"]},
       "Mis llaves: plural, están."),
    MC("e3", "grammar", "Escolha a pergunta certa: \"Onde fica o banheiro?\"", "Onde fica o banheiro?",
       ["¿Dónde está el baño?", "¿Dónde es el baño?", "¿Dónde hay el baño?"], 0,
       "Localização: estar. Hay não vai com el/la."),
    MC("e4", "grammar", "O gato está debaixo da mesa. Qual preposição?", "___ la mesa",
       ["debajo de", "debajo", "encima de"], 0, "Debajo de, com de."),
    MC("e5", "grammar", "Qual é o oposto de delante de?", "delante de", ["detrás de", "al lado de", "entre"], 0),
    FB("e6", "grammar", "Complete: \"A lâmpada está em cima da mesa.\"", "La lámpara está [[a]] de la mesa.",
       {"a": ["encima"]}),
    FB("e7", "grammar", "Complete com a contração certa.", "La planta está al lado [[a]] sofá.", {"a": ["del"]},
       "De + el = del."),
    MC("e8", "vocabulary", "O que é el cajón?", "el cajón", ["a gaveta", "o caixão", "a caixa"], 0,
       "Cajón = gaveta. Caixão é el ataúd."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s8", "choose_text",
        ["La planta está entre la ventana y el armario.", "La planta está entre la puerta y el armario.",
         "La planta está debajo de la ventana."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s4", "choose_translation",
        ["O quadro está na parede, atrás da porta.", "O quadro está no chão, atrás da porta.",
         "O quadro está na parede, na frente da porta."], 0),
    ORD("e11", "Monte a frase.", "s14"),
    LIS("e12", "Ouça e escreva a frase.", "s2", "dictation", accept=["Estoy en la cocina."]),
    MC("e13", "grammar", "Escolha a forma certa.", "ao lado do armário",
       ["al lado del armario", "al lado de el armario", "a el lado del armario"], 0, "A + el = al; de + el = del."),
]

LESSON = LESSON(
    "basico-t3-l2", "basico-t3", "¿Dónde está?",
    "Diga onde estão as pessoas e as coisas com estar, as preposições de lugar e al/del.",
    ["Conjugar estar", "Perguntar ¿Dónde está?", "Usar as preposições de lugar", "Usar al e del"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
