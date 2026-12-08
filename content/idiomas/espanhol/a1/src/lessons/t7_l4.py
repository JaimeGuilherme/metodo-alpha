from common import *

FORMS = "pero porque buen mal"

vocabulary = [
    V("v-divertido", "divertido, divertida", "divertido, divertida", "adj.", "/dibeɾˈtido, dibeɾˈtida/", ["s1"]),
    V("v-aburrido", "aburrido, aburrida", "chato, chata; entediante", "adj.", "/abuˈrido, abuˈrida/", ["s6"],
      note="Chato é aburrido (com ser: es aburrido). Com estar, é entediado: estoy aburrido."),
    V("v-interesante", "interesante", "interessante", "adj.", "/inteɾeˈsante/", ["s14"],
      note="Uma forma só para masculino e feminino; plural interesantes."),
    V("v-facil", "fácil", "fácil", "adj.", "/ˈfaθil/", ["d2-2"], note="Plural: fáciles."),
    V("v-dificil", "difícil", "difícil", "adj.", "/diˈfiθil/", ["s16"], note="Plural: difíciles."),
    V("v-bonito", "bonito, bonita", "bonito, bonita", "adj.", "/boˈnito, boˈnita/", ["s8"]),
    V("v-feo", "feo, fea", "feio, feia", "adj.", "/ˈfeo, ˈfea/", ["s14"]),
    V("v-genial", "genial", "genial; ótimo", "adj.", "/xeˈnjal/", ["s2"], note="Muito usado para elogiar: ¡Genial!"),
    V("v-bueno", "bueno, buena", "bom, boa", "adj.", "/ˈbweno, ˈbwena/", ["s15"],
      note="Antes de substantivo masculino singular, vira buen: un buen plan."),
    V("v-malo", "malo, mala", "ruim; mau, má", "adj.", "/ˈmalo, ˈmala/", ["s15"],
      note="Antes de substantivo masculino singular, vira mal: un mal día."),
    V("v-que-guay", "¡Qué guay!", "Que legal!", "expressão", "/ke ˈɡwaj/", ["s12"],
      note="Bem informal e da Espanha. Na América: ¡Qué chévere! (Colômbia), ¡Qué padre! (México)."),
    V("v-creer", "creer", "acreditar; achar (opinião)", "verbo", "/kɾeˈeɾ/", ["s7"],
      note="Regular: creo, crees, cree… Creo que sí / Creo que no."),
]

grammar = [
    G("g1", "Adjetivos: concordância, buen e mal", [
        TXT("O adjetivo concorda com o substantivo em gênero e número: **la película es divertida**, **los conciertos "
            "son divertidos**. Os terminados em -e ou consoante têm uma forma só para os dois gêneros: **interesante, "
            "fácil, difícil, genial** (no plural: interesantes, fáciles). **Bueno** e **malo** perdem o -o antes de "
            "substantivo masculino singular: **un buen plan**, **un mal día** (mas una buena idea, unos buenos amigos)."),
        EX("s1"), EX("s3"), EX("s8"), EX("s9"), EX("s10"), EX("s15"),
        WARN("✗ La película es divertido. → ✓ La película es divertida.\n\n"
             "✗ Es un bueno plan. → ✓ Es un buen plan.\n\n"
             "✗ ¡Qué legal! → ✓ ¡Qué guay! / ¡Genial! (legal em espanhol é só o da lei).\n\n"
             "✗ Es chato. → ✓ Es aburrido."),
        TIP("Entonação: em **¡Qué guay!** e **¡Qué bonito!**, a força cai no adjetivo, e a voz desce no fim. Diga com "
            "energia: a exclamação espanhola é bem marcada."),
    ], practice=["e1", "e2", "e13", "e14"], minutes=6),
    G("g2", "¿Por qué? Porque…, e pero", [
        TXT("Na pergunta, **¿por qué?** (separado e com acento). Na resposta, **porque** (junto e sem acento). Para "
            "contrastar, **pero**: Me gusta el cine, pero no me gusta el teatro."),
        TAB(["Uso", "Forma", "Exemplo"], [
            ["pergunta", "¿por qué?", "¿Por qué no te gusta el fútbol?"],
            ["causa, resposta", "porque", "Porque es aburrido."],
            ["contraste", "pero", "Es fea, pero es interesante."],
        ]),
        EX("s5"), EX("s6"), EX("s11"), EX("s14"),
        WARN("✗ ¿Porque no vienes? → ✓ ¿Por qué no vienes?\n\n"
             "✗ No voy por qué estoy en casa. → ✓ No voy porque estoy en casa."),
    ], practice=["e3", "e4", "e5"], minutes=5),
    G("g3", "Dar opinião", [
        TXT("Para opinar: **Creo que** + frase (Creo que el concierto es a las diez), **Creo que sí / Creo que no**, "
            "**Para mí, …** e as exclamações com qué: **¡Qué guay!**, **¡Qué bonito!**, **¡Qué aburrido!**"),
        EX("s7"), EX("s12"), EX("s13"), EX("s2"), EX("s16"),
        CULT("**Guay** é a palavra da Espanha para legal, sobretudo entre os jovens. O Mateo, colombiano, diria **¡Qué "
             "chévere!** Para um elogio neutro, que funciona em todo lugar: **¡Genial!**"),
    ], practice=["e6", "e7", "e8"], minutes=4),
]

sentences = [
    S("s1", "La película es muy divertida.", "O filme é muito divertido."),
    S("s2", "El concierto es genial.", "O show é ótimo."),
    S("s3", "Para mí, los museos son aburridos.", "Para mim, os museus são chatos."),
    S("s5", "¿Por qué no te gusta el fútbol?", "Por que você não gosta de futebol?"),
    S("s6", "Porque es aburrido.", "Porque é chato."),
    S("s7", "Creo que el concierto es a las diez.", "Acho que o show é às dez."),
    S("s8", "Madrid es una ciudad muy bonita.", "Madrid é uma cidade muito bonita."),
    S("s9", "Es un buen plan.", "É um bom programa."),
    S("s10", "Hoy es un mal día.", "Hoje é um dia ruim."),
    S("s11", "Me gusta el cine, pero no me gusta el teatro.", "Gosto de cinema, mas não gosto de teatro."),
    S("s12", "¡Qué guay!", "Que legal!"),
    S("s13", "Creo que sí.", "Acho que sim."),
    S("s14", "La calle es fea, pero el barrio es interesante.", "A rua é feia, mas o bairro é interessante."),
    S("s15", "Esta película es mala, pero la música es buena.", "Este filme é ruim, mas a música é boa."),
    S("s16", "¿Es difícil tocar la guitarra?", "É difícil tocar violão?"),
]

situations = [
    SIT("d1", "Depois do show",
        "Sexta, 30 de outubro, quase meia-noite. A Lucía e o Thiago voltam a pé do show na praça.",
        ["lucia", "thiago"], [
            L("d1-1", "lucia", "¿Qué tal el concierto?", "E aí, o que achou do show?"),
            L("d1-2", "thiago", "¡Genial! La música es muy buena.", "Ótimo! A música é muito boa."),
            L("d1-3", "lucia", "Sí, y la plaza es muy bonita por la noche.", "É, e a praça é muito bonita à noite."),
            L("d1-4", "thiago", "¿Por qué no viene Júlia a los conciertos?", "Por que a Júlia não vem aos shows?"),
            L("d1-5", "lucia", "Porque no le gusta el ruido. Para ella, son aburridos.",
              "Porque ela não gosta de barulho. Para ela, são chatos."),
            L("d1-6", "thiago", "Yo creo que son muy divertidos.", "Eu acho que são muito divertidos."),
            L("d1-7", "lucia", "Yo también. ¿Mañana vamos al Retiro?", "Eu também. Amanhã a gente vai ao Retiro?"),
            L("d1-8", "thiago", "¡Qué guay!", "Que legal!",
              note="O Thiago quase disse ✗ ¡Qué legal! Em espanhol, legal é só o que está de acordo com a lei."),
        ], minutes=3),
    SIT("d2", "Aprender violão",
        "Sexta, 30 de outubro, fim da tarde, no bar. A Júlia pergunta ao Mateo se é difícil tocar violão.",
        ["julia", "mateo"], [
            L("d2-1", "julia", "Mateo, ¿es difícil tocar la guitarra?", "Mateo, é difícil tocar violão?"),
            L("d2-2", "mateo", "No, es fácil. Pero tienes que tocar todos los días.", "Não, é fácil. Mas você tem que tocar todo dia."),
            L("d2-3", "julia", "Yo creo que es muy difícil.", "Eu acho que é muito difícil."),
            L("d2-4", "mateo", "¿Por qué?", "Por quê?"),
            L("d2-5", "julia", "Porque no tengo tiempo libre.", "Porque não tenho tempo livre.",
              note="Pergunta: ¿por qué?, separado e com acento. Resposta: porque, junto e sem acento."),
            L("d2-6", "mateo", "Creo que tienes tiempo los domingos.", "Acho que você tem tempo aos domingos."),
            L("d2-7", "julia", "Sí, es un buen plan.", "É, é um bom plano."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa?", "La película es muy ___.", ["divertida", "divertido", "divertidas"], 0,
       "Película é feminino singular."),
    MC("e2", "grammar", "Qual forma completa?", "Es un ___ plan.", ["buen", "bueno", "buena"], 0,
       "Antes de substantivo masculino singular: buen."),
    FB("e3", "grammar", "Complete com a pergunta de causa.", "¿[[a]] no te gusta el fútbol?", {"a": ["Por qué"]},
       "Na pergunta: por qué, separado e com acento."),
    FB("e4", "grammar", "Complete a resposta de causa.", "[[a]] es aburrido.", {"a": ["Porque"]},
       "Na resposta: porque, junto e sem acento."),
    MC("e5", "grammar", "Escolha a pergunta certa: \"Por que você não vem?\"", "Por que você não vem?",
       ["¿Por qué no vienes?", "¿Porque no vienes?", "¿Por que no vienes?"], 0),
    MC("e6", "vocabulary", "Como se diz \"Que legal!\" na Espanha?", "Que legal!", ["¡Qué guay!", "¡Qué legal!", "¡Qué malo!"], 0,
       "Legal em espanhol é só o da lei."),
    MC("e7", "vocabulary", "Na frase \"El concierto es aburrido\", aburrido é…", "El concierto es aburrido.",
       ["chato", "bonito", "barulhento"], 0),
    FB("e8", "vocabulary", "Complete com o verbo creer (yo).", "[[a]] que el concierto es a las diez.", {"a": ["Creo"]}),
    LIS("e9", "Ouça e escolha o que foi dito.", "s8", "choose_text",
        ["Madrid es una ciudad muy bonita.", "Madrid es una ciudad muy fea.", "Madrid es una ciudad muy grande."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s11", "choose_translation",
        ["Gosto de cinema, mas não gosto de teatro.", "Gosto de cinema e de teatro.", "Não gosto de cinema, mas gosto de teatro."], 0),
    ORD("e11", "Monte a frase.", "s14"),
    LIS("e12", "Ouça e escreva a resposta.", "s6", "dictation", accept=["Porque es aburrido."]),
    MC("e13", "grammar", "Qual forma completa?", "Los conciertos son ___.", ["divertidos", "divertidas", "divertido"], 0),
    MC("e14", "grammar", "Escolha a frase certa: \"Hoje é um dia ruim.\"", "Hoje é um dia ruim.",
       ["Hoy es un mal día.", "Hoy es un malo día.", "Hoy es una mala día."], 0),
]

LESSON = LESSON(
    "basico-t7-l4", "basico-t7", "Opiniões",
    "Adjetivos de opinião com concordância, buen e mal, ¿por qué? × porque, pero, creo que e ¡Qué guay!",
    ["Concordar o adjetivo com o substantivo", "Usar buen e mal antes de substantivo",
     "Perguntar e responder com por qué e porque", "Opinar com creo que, pero e as exclamações"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
