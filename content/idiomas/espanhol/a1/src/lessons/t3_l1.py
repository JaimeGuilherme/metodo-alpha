from common import *

FORMS = "hay está están en muy mucho mucha muchos muchas"

vocabulary = [
    V("v-piso", "el piso", "o apartamento; o andar", "subst. m.", "/el ˈpiso/", ["s1"],
      note="Falso amigo: **piso** = apartamento (e também andar: el tercer piso) ≠ **piso** do português, "
           "que em espanhol é el suelo.", tags=FALSO_AMIGO),
    V("v-casa", "la casa", "a casa", "subst. f.", "/la ˈkasa/", ["s11"],
      note="O **s** entre vogais é surdo: /ˈkasa/, com o s de \"sapo\"."),
    V("v-habitacion", "la habitación", "o quarto; o cômodo", "subst. f.", "/la abitaˈθjon/", ["s2"],
      note="Plural sem acento: las habitaciones. Também se diz el dormitorio."),
    V("v-salon", "el salón", "a sala (de estar)", "subst. m.", "/el saˈlon/", ["s5"]),
    V("v-cocina", "la cocina", "a cozinha", "subst. f.", "/la koˈθina/", ["d1-3"]),
    V("v-bano", "el baño", "o banheiro", "subst. m.", "/el ˈbaɲo/", ["s2"],
      note="Em lugares públicos também se lê **los aseos** ou **los servicios**."),
    V("v-cama", "la cama", "a cama", "subst. f.", "/la ˈkama/", ["s3"],
      note="Vogal sem nasalizar: /ˈkama/, não \"câma\"."),
    V("v-sofa", "el sofá", "o sofá", "subst. m.", "/el soˈfa/", ["s4"]),
    V("v-ventana", "la ventana", "a janela", "subst. f.", "/la benˈtana/", ["s7"],
      note="O **v** soa /b/. A vidraça da loja é el escaparate."),
    V("v-terraza", "la terraza", "a varanda; o terraço", "subst. f.", "/la teˈraθa/", ["s8"],
      note="O **rr** é vibrante múltipla, com a ponta da língua."),
    V("v-grande", "grande", "grande", "adj.", "/ˈɡɾande/", ["s5"], note="Igual para os dois gêneros."),
    V("v-pequeno", "pequeño, pequeña", "pequeno, pequena", "adj.", "/peˈkeɲo, peˈkeɲa/", ["s8"]),
]

grammar = [
    G("g1", "Hay × está/están", [
        TXT("**Hay** (\"há\", \"tem\") diz que uma coisa **existe** num lugar. **Está/están** dizem **onde está** uma "
            "coisa que já é conhecida."),
        TAB(["Hay + …", "Está/están + …"], [
            ["un, una, unos, unas", "el, la, los, las"],
            ["números (dos, tres…)", "mi, tu, su…"],
            ["mucho, mucha, muchos, muchas", "nomes próprios"],
            ["substantivo no plural sem artigo", "este, ese, aquel…"],
        ]),
        EX("s2"), EX("s3"), EX("s9"), EX("s10"),
        TXT("**Hay** não muda: hay una cama, hay dos camas. E também serve para perguntar: **¿Hay un baño?**"),
        WARN("✗ Tiene una cama en mi habitación. → ✓ Hay una cama en mi habitación.\n\n"
             "✗ Hay la cocina al lado del salón. → ✓ La cocina está al lado del salón.\n\n"
             "O \"tem\" do português (existir) é **hay**. **Tener** fica para quem possui: **Mi piso tiene "
             "dos habitaciones.**"),
    ], practice=["e1", "e2", "e3", "e4"], minutes=6),
    G("g2", "Muy × mucho", [
        TXT("**Muy** vem antes de adjetivo ou advérbio e não muda: **muy grande**, **muy bien**. "
            "**Mucho** vem antes de substantivo e concorda com ele: **mucho**, **mucha**, **muchos**, **muchas**."),
        TAB(["Muy + adjetivo", "Mucho + substantivo"], [
            ["muy grande", "muchos libros"],
            ["muy pequeña", "muchas ventanas"],
            ["muy bien", "muchas habitaciones"],
        ]),
        EX("s5"), EX("s7"),
        WARN("✗ El salón es mucho grande. → ✓ El salón es muy grande.\n\n"
             "✗ Hay muy ventanas. → ✓ Hay muchas ventanas."),
        TIP("Pronúncia: o **rr** de **terraza** e o **r** do começo da palavra são vibrantes, com a ponta da "
            "língua batendo várias vezes, e não o \"r\" de garganta do português. Entre vogais, um **r** só é "
            "fraco: ca**r**a, pe**r**o."),
    ], practice=["e5", "e6"], minutes=5),
    G("g3", "Em casa: en e o vocabulário da casa", [
        TXT("Para dizer onde, use **en**: **en la cocina**, **en el salón**, **en mi piso**."),
        EX("s4"), EX("s6"), EX("s11"),
        CULT("Em Madrid, muita gente jovem vive num **piso compartido**: cada um tem a sua habitación e todos "
             "dividem a cozinha, a sala e o banheiro. É o caso da Júlia e da Lucía."),
    ], practice=["e7", "e9"], minutes=4),
]

sentences = [
    S("s1", "Este es mi piso.", "Este é o meu apartamento."),
    S("s2", "Hay dos habitaciones y un baño.", "Há dois quartos e um banheiro."),
    S("s3", "Hay una cama en mi habitación.", "Tem uma cama no meu quarto."),
    S("s4", "El sofá está en el salón.", "O sofá está na sala."),
    S("s5", "El salón es muy grande.", "A sala é muito grande."),
    S("s6", "Mi cama está en mi habitación.", "A minha cama está no meu quarto."),
    S("s7", "Hay muchas ventanas.", "Há muitas janelas."),
    S("s8", "La terraza es pequeña.", "A varanda é pequena."),
    S("s9", "¿Hay un baño en tu habitación?", "Tem um banheiro no seu quarto?"),
    S("s10", "Mi piso tiene dos habitaciones.", "Meu apartamento tem dois quartos."),
    S("s11", "La casa de Carmen es muy grande.", "A casa da Carmen é muito grande."),
    S("s12", "No hay terraza en mi piso.", "Não tem varanda no meu apartamento."),
    S("s13", "En el salón hay muchos libros.", "Na sala há muitos livros."),
]

situations = [
    SIT("d1", "Conhecendo o apartamento",
        "No primeiro dia, Lucía mostra o apartamento à Júlia.",
        ["lucia", "julia"], [
            L("d1-1", "lucia", "Este es el piso. Es pequeño.", "Este é o apartamento. É pequeno."),
            L("d1-2", "julia", "¡Y tiene muchas ventanas!", "E tem muitas janelas!"),
            L("d1-3", "lucia", "Hay dos habitaciones, un salón, una cocina y un baño.",
              "Há dois quartos, uma sala, uma cozinha e um banheiro."),
            L("d1-4", "julia", "¿Y la terraza?", "E a varanda?"),
            L("d1-5", "lucia", "Está en el salón. Es pequeña.", "Fica na sala. É pequena."),
            L("d1-6", "julia", "¿Y mi habitación?", "E o meu quarto?"),
            L("d1-7", "lucia", "Esta es tu habitación. Hay una cama, una mesa y una silla.",
              "Este é o seu quarto. Tem uma cama, uma mesa e uma cadeira."),
            L("d1-8", "julia", "¡Y hay dos ventanas!", "E tem duas janelas!"),
        ]),
    SIT("d2", "Doña Carmen pergunta pelo apartamento",
        "Na escada, doña Carmen quer saber se a Júlia está gostando do apartamento.",
        ["carmen", "julia"], [
            L("d2-1", "carmen", "Júlia, ¿qué tal el piso?", "Júlia, como está o apartamento?"),
            L("d2-2", "julia", "Muy bien, doña Carmen. El salón es muy grande.", "Muito bem, dona Carmen. A sala é muito grande."),
            L("d2-3", "carmen", "Sí, y tiene muchas ventanas.", "Sim, e tem muitas janelas."),
            L("d2-4", "julia", "Sí. Y en mi habitación hay una cama muy grande.", "Sim. E no meu quarto tem uma cama muito grande.",
              note="A Júlia quase disse ✗ tiene una cama en mi habitación. Para existir num lugar, o espanhol usa hay."),
            L("d2-5", "carmen", "¿Y la terraza? ¿Es grande?", "E a varanda? É grande?"),
            L("d2-6", "julia", "No, la terraza es muy pequeña.", "Não, a varanda é muito pequena."),
        ]),
]

exercises = [
    MC("e1", "grammar", "Escolha a frase certa: \"Tem uma cama no meu quarto.\"", "Tem uma cama no meu quarto.",
       ["Hay una cama en mi habitación.", "Tiene una cama en mi habitación.", "Está una cama en mi habitación."], 0,
       "Para dizer que algo existe num lugar: hay."),
    MC("e2", "grammar", "Escolha a frase certa: \"O sofá fica na sala.\"", "O sofá fica na sala.",
       ["El sofá está en el salón.", "Hay el sofá en el salón.", "El sofá hay en el salón."], 0,
       "Com el/la (coisa conhecida): está. Hay vai com un/una, números e plural sem artigo."),
    FB("e3", "grammar", "Complete: existe um sofá na sala.", "En el salón [[a]] un sofá.", {"a": ["hay"]},
       "Un sofá: coisa nova, com artigo indefinido. Hay."),
    FB("e4", "grammar", "Complete: o sofá (que já conhecemos) fica na sala.", "El sofá [[a]] en el salón.", {"a": ["está"]},
       "El sofá: coisa conhecida. Está."),
    FB("e5", "grammar", "Complete: \"O apartamento é muito pequeno.\"", "El piso es [[a]] pequeño.", {"a": ["muy"]},
       "Antes de adjetivo: muy."),
    FB("e6", "grammar", "Complete: \"Há muitas janelas.\"", "Hay [[a]] ventanas.", {"a": ["muchas"]},
       "Antes de substantivo feminino plural: muchas."),
    MC("e7", "vocabulary", "Falso amigo: em espanhol, piso é…", "piso", ["o apartamento", "o chão", "a sala"], 0,
       "Piso = apartamento (ou andar). O chão é el suelo."),
    MC("e8", "vocabulary", "O que é la habitación?", "la habitación", ["o quarto", "a habitação toda", "a sala"], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "d1-3", "choose_text",
        ["Hay dos habitaciones, un salón, una cocina y un baño.", "Hay tres habitaciones, un salón, una cocina y un baño.",
         "Hay dos habitaciones, una terraza, una cocina y un baño."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s10", "choose_translation",
        ["Meu apartamento tem dois quartos.", "No meu apartamento há dois banheiros.", "Meu quarto tem duas camas."], 0),
    ORD("e11", "Monte a frase.", "s13"),
    LIS("e12", "Ouça e escreva a frase.", "s7", "dictation", accept=["Hay muchas ventanas."]),
]

LESSON = LESSON(
    "basico-t3-l1", "basico-t3", "Meu apartamento",
    "Descreva a casa com hay e está, use muy e mucho e não confunda piso com o português.",
    ["Usar hay para dizer o que existe", "Usar está/están para coisas conhecidas", "Diferenciar muy e mucho",
     "Nomear os cômodos da casa"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
