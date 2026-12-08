from common import *

FORMS = "le les ti"

vocabulary = [
    V("v-gustar", "gustar", "gostar (agradar)", "verbo", "/ɡusˈtaɾ/", ["s1"],
      note="Funciona ao contrário do português: a coisa agrada a alguém. Me gusta el cine (o cinema me agrada). "
           "Quase sempre gusta (uma coisa ou um infinitivo) ou gustan (várias coisas)."),
    V("v-encantar", "encantar", "adorar", "verbo", "/enkanˈtaɾ/", ["s5"],
      note="Igual a gustar, mas mais forte: me encanta = adoro. Não leva mucho."),
    V("v-pelicula", "la película", "o filme", "subst. f.", "/la peˈlikula/", ["s10"],
      note="O filme é la película (e o cinema, el cine)."),
    V("v-serie", "la serie", "o seriado (de TV)", "subst. f.", "/la ˈseɾje/", ["s2"]),
    V("v-bailar", "bailar", "dançar", "verbo", "/bajˈlaɾ/", ["s3"]),
    V("v-cantar", "cantar", "cantar", "verbo", "/kanˈtaɾ/", ["s7"]),
    V("v-cocinar", "cocinar", "cozinhar", "verbo", "/koθiˈnaɾ/", ["s4"]),
    V("v-viajar", "viajar", "viajar", "verbo", "/bjaˈxaɾ/", ["s5"]),
    V("v-pasear", "pasear", "passear", "verbo", "/paseˈaɾ/", ["s6"], note="Com um s só: pasear."),
    V("v-dibujar", "dibujar", "desenhar", "verbo", "/dibuˈxaɾ/", ["s14"]),
]

grammar = [
    G("g1", "Me gusta, me gustan", [
        TXT("Em espanhol, quem gosta não é o sujeito: a coisa é que agrada à pessoa. Por isso o verbo concorda com a "
            "coisa, e a pessoa vem num pronome de objeto indireto antes do verbo:"),
        TAB(["Pessoa", "Pronome", "Uma coisa ou infinitivo", "Várias coisas"], [
            ["(a mí)", "me", "me gusta el cine", "me gustan las series"],
            ["(a ti)", "te", "te gusta bailar", "te gustan las películas"],
            ["(a él, a ella, a usted)", "le", "le gusta cocinar", "le gustan las series"],
            ["(a nosotros, a nosotras)", "nos", "nos gusta pasear", "nos gustan las fiestas"],
            ["(a vosotros, a vosotras)", "os", "os gusta cantar", "os gustan los conciertos"],
            ["(a ellos, a ellas, a ustedes)", "les", "les gusta viajar", "les gustan las películas"],
        ]),
        TXT("Sem **de**: me gusta el cine, me gusta bailar. Com infinitivo, sempre **gusta**, mesmo com dois: me gusta "
            "bailar y cantar."),
        EX("s1"), EX("s2"), EX("s3"), EX("s9"),
        WARN("✗ Yo gusto de bailar. → ✓ Me gusta bailar.\n\n"
             "✗ Me gusta las series. → ✓ Me gustan las series.\n\n"
             "✗ Me gustan bailar. → ✓ Me gusta bailar."),
        TIP("Pronúncia e entonação: a pergunta **¿Te gusta?** tem as mesmas palavras da afirmação; só a melodia sobe no "
            "fim. Por isso o espanhol abre com **¿**: o leitor já sabe que vem uma pergunta."),
    ], practice=["e1", "e2", "e4"], minutes=6),
    G("g2", "A mí, a ti, a Lucía", [
        TXT("Para dar ênfase, comparar ou deixar claro de quem se fala, acrescente **a + pessoa** antes do pronome: "
            "**A mí me gusta**, **¿A ti te gusta?**, **A Lucía le gusta cocinar**, **A mis hijos les gusta jugar**. "
            "O pronome continua obrigatório. Para devolver a pergunta: **¿Y a ti?**"),
        EX("s4"), EX("s8"), EX("s11"), EX("s12"), EX("s13"),
        WARN("✗ A mí gusta el cine. → ✓ A mí me gusta el cine.\n\n"
             "✗ A Lucía la gusta cocinar. → ✓ A Lucía le gusta cocinar.\n\n"
             "✗ A mis hijos le gusta jugar. → ✓ A mis hijos les gusta jugar."),
    ], practice=["e3", "e5", "e6"], minutes=5),
    G("g3", "Encantar e mucho", [
        TXT("**Encantar** funciona como gustar e já quer dizer adorar: **me encanta viajar**, **me encantan las "
            "películas**. Para gostar muito, use **me gusta mucho**, com mucho depois do verbo."),
        EX("s5"), EX("s10"), EX("s14"),
        WARN("✗ Me encanta mucho viajar. → ✓ Me encanta viajar.\n\n"
             "✗ Me gusta muy. → ✓ Me gusta mucho."),
    ], practice=["e7", "e8"], minutes=3),
]

sentences = [
    S("s1", "Me gusta el cine.", "Eu gosto de cinema."),
    S("s2", "Me gustan las series.", "Eu gosto de seriados."),
    S("s3", "¿Te gusta bailar?", "Você gosta de dançar?"),
    S("s4", "A Lucía le gusta cocinar.", "A Lucía gosta de cozinhar."),
    S("s5", "A Thiago le encanta viajar.", "O Thiago adora viajar."),
    S("s6", "Nos gusta pasear por el barrio.", "A gente gosta de passear pelo bairro."),
    S("s7", "¿Os gusta cantar?", "Vocês gostam de cantar?"),
    S("s8", "A Diego y a Lucas les gusta dibujar.", "O Diego e o Lucas gostam de desenhar."),
    S("s9", "No me gusta cocinar.", "Eu não gosto de cozinhar."),
    S("s10", "Me encantan las películas.", "Eu adoro filmes."),
    S("s11", "A mí me gusta mucho el cine.", "Eu gosto muito de cinema."),
    S("s12", "¿A ti te gusta viajar?", "E você, gosta de viajar?"),
    S("s13", "A Javier le gusta la música.", "O Javier gosta de música."),
    S("s14", "Me encanta dibujar.", "Adoro desenhar."),
]

situations = [
    SIT("d1", "Cinema ou seriado?",
        "Terça, 27 de outubro, à noite. A Lucía e o Thiago escolhem o que ver na televisão.",
        ["lucia", "thiago"], [
            L("d1-1", "lucia", "Thiago, ¿te gusta el cine?", "Thiago, você gosta de cinema?"),
            L("d1-2", "thiago", "Sí, me gusta mucho. Me encantan las películas.", "Gosto, gosto muito. Adoro filmes.",
              note="O Thiago quase disse ✗ Yo gusto de las películas. Em espanhol, a coisa é que agrada: me gustan."),
            L("d1-3", "lucia", "¿Y las series?", "E os seriados?"),
            L("d1-4", "thiago", "No me gustan mucho. ¿Y a ti?", "Não gosto muito. E você?"),
            L("d1-5", "lucia", "A mí me encantan las series.", "Eu adoro seriados."),
            L("d1-6", "thiago", "¿Te gusta cocinar?", "Você gosta de cozinhar?"),
            L("d1-7", "lucia", "Sí, y me gusta bailar.", "Gosto, e gosto de dançar."),
            L("d1-8", "thiago", "A mí no me gusta cocinar. Me gusta comer.", "Eu não gosto de cozinhar. Gosto de comer."),
            L("d1-9", "lucia", "Muy bien: yo cocino y tú pones la mesa.", "Muito bem: eu cozinho e você põe a mesa."),
        ], minutes=3),
    SIT("d2", "O fim de semana do Javier",
        "Quarta, 28 de outubro, no almoço. O Javier e a Júlia falam do que gostam de fazer no fim de semana.",
        ["javier", "julia"], [
            L("d2-1", "javier", "Júlia, ¿qué te gusta hacer el fin de semana?", "Júlia, o que você gosta de fazer no fim de semana?"),
            L("d2-2", "julia", "Me gusta pasear y dibujar. Soy arquitecta.", "Gosto de passear e desenhar. Sou arquiteta."),
            L("d2-3", "javier", "A Ana le encanta viajar.", "A Ana adora viajar."),
            L("d2-4", "javier", "Y a mis hijos les gusta jugar en el parque.", "E os meus filhos gostam de brincar no parque."),
            L("d2-5", "julia", "¿Y a ti?", "E você?"),
            L("d2-6", "javier", "A mí me gusta cocinar. Los domingos cocino para la familia.",
              "Eu gosto de cozinhar. Aos domingos cozinho para a família."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa?", "Me ___ las series.", ["gustan", "gusta", "gusto"], 0,
       "Las series é plural: gustan."),
    MC("e2", "grammar", "Qual forma completa?", "Me ___ bailar.", ["gusta", "gustan", "gusto"], 0,
       "Com infinitivo, sempre gusta."),
    FB("e3", "grammar", "Complete com o pronome de objeto indireto (a Lucía).", "A Lucía [[a]] gusta cocinar.", {"a": ["le"]}),
    MC("e4", "grammar", "Escolha a frase certa: \"Eu gosto de dançar.\"", "Eu gosto de dançar.",
       ["Me gusta bailar.", "Yo gusto de bailar.", "Me gusto bailar."], 0, "A coisa é que agrada: me gusta, sem de."),
    MC("e5", "grammar", "Qual pronome completa? (vosotros)", "¿___ gusta viajar?", ["Os", "Les", "Nos"], 0,
       "Vosotros: os."),
    FB("e6", "grammar", "Complete com o pronome de objeto indireto (a mí).", "A mí [[a]] encanta el cine.", {"a": ["me"]}),
    MC("e7", "grammar", "Escolha a frase certa: \"Adoro seriados.\"", "Adoro seriados.",
       ["Me encantan las series.", "Me encanta mucho las series.", "Me encantan mucho las series."], 0,
       "Encantar já é adorar: sem mucho, e no plural com las series."),
    MC("e8", "vocabulary", "Na frase \"Nos gusta pasear por el barrio\", pasear é…", "Nos gusta pasear por el barrio.",
       ["passear a pé", "andar de carro", "viajar de avião"], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "s4", "choose_text",
        ["A Lucía le gusta cocinar.", "A Lucía le gusta cantar.", "A Lucía no le gusta cocinar."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s3", "choose_translation",
        ["Você gosta de dançar?", "Você gosta de cantar?", "Você sabe dançar?"], 0),
    ORD("e11", "Monte a frase.", "s11"),
    LIS("e12", "Ouça e escreva a frase.", "s9", "dictation", accept=["No me gusta cocinar."]),
    MC("e13", "vocabulary", "Em espanhol, la película é…", "la película", ["o filme", "a película de plástico", "o seriado"], 0),
]

LESSON = LESSON(
    "basico-t7-l1", "basico-t7", "Me gusta",
    "Gustar e encantar com os pronomes de objeto indireto, a mí, a ti, a Lucía e os primeiros passatempos.",
    ["Dizer do que você gosta com me gusta / me gustan", "Usar me, te, le, nos, os, les",
     "Dar ênfase com a mí, a ti, a + nome", "Usar encantar sem mucho"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
