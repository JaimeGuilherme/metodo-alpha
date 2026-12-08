from common import *

FORMS = "conmigo contigo tampoco"

vocabulary = [
    V("v-concierto", "el concierto", "o show (de música)", "subst. m.", "/el konˈθjeɾto/", ["s7"],
      note="Um show de música é un concierto."),
    V("v-teatro", "el teatro", "o teatro", "subst. m.", "/el teˈatɾo/", ["s4"]),
    V("v-entrada", "la entrada", "o ingresso; a entrada", "subst. f.", "/la enˈtɾada/", ["s7"],
      note="Ingresso para show ou teatro é la entrada."),
    V("v-exposicion", "la exposición", "a exposição", "subst. f.", "/la eksposiˈθjon/", ["s13"],
      note="Evento: la exposición es en el museo (com ser, como la fiesta)."),
    V("v-plan", "el plan", "o plano; o programa", "subst. m.", "/el ˈplan/", ["s12"],
      note="¿Tienes planes para el sábado? = Você tem programa para sábado?"),
    V("v-quedar", "quedar", "marcar um encontro; encontrar-se", "verbo", "/keˈdaɾ/", ["s8"],
      note="Regular. Quedar con alguien = combinar de se encontrar. ¿Quedamos a las ocho?"),
    V("v-sorpresa", "la sorpresa", "a surpresa", "subst. f.", "/la soɾˈpɾesa/", ["s11"]),
    V("v-companero-piso", "el compañero de piso, la compañera de piso", "o colega de apartamento, a colega de apartamento",
      "subst.", "/el kompaˈɲeɾo de ˈpiso, la kompaˈɲeɾa de ˈpiso/", ["s10"]),
]

grammar = [
    G("g1", "Conmigo, contigo", [
        TXT("Depois de preposição, os pronomes são **mí** e **ti** (para mí, para ti, a ti) e as outras pessoas ficam "
            "iguais (para él, con ella, con nosotros). Com **con**, a primeira e a segunda pessoa viram uma palavra só: "
            "**conmigo** e **contigo**."),
        TAB(["Preposição", "yo", "tú", "él, ella, usted"], [
            ["para", "para mí", "para ti", "para él, para ella"],
            ["a", "a mí", "a ti", "a él, a ella"],
            ["con", "conmigo", "contigo", "con él, con ella"],
        ]),
        EX("s1"), EX("s2"), EX("s3"),
        WARN("✗ ¿Vienes con mí? → ✓ ¿Vienes conmigo?\n\n"
             "✗ Voy con ti. → ✓ Voy contigo.\n\n"
             "✗ Para tí. → ✓ Para ti (sem acento).\n\n"
             "✗ Comigo, como em português. → ✓ Conmigo, com n."),
        TIP("Entonação: na exclamação, a voz sobe e cai com força: **¡Contigo!** **¡Es una sorpresa!** O **¡** avisa "
            "desde o começo."),
    ], practice=["e1", "e2", "e3"], minutes=5),
    G("g2", "A mí también, a mí tampoco", [
        TXT("Para concordar ou discordar com gustar, use **a mí** + **también / tampoco / sí / no**:"),
        TAB(["A pessoa diz", "Você concorda", "Você discorda"], [
            ["Me gusta el teatro.", "A mí también.", "A mí no."],
            ["No me gusta el fútbol.", "A mí tampoco.", "A mí sí."],
        ]),
        TXT("Com os outros verbos, a resposta usa **yo**: Voy al concierto. — **Yo también.** No voy. — **Yo tampoco.**"),
        EX("s4"), EX("s5"), EX("s6"), EX("s14"),
        WARN("✗ A mí también no. → ✓ A mí tampoco.\n\n"
             "✗ Yo también (para me gusta). → ✓ A mí también."),
    ], practice=["e4", "e5", "e6"], minutes=5),
    G("g3", "Quedar e os planos", [
        TXT("**Quedar** é marcar de se encontrar: **¿Quedamos a las ocho?**, **Quedo con Lucía el viernes**. Para o "
            "programa: **el plan**, **el concierto**, **el teatro**, **la exposición** e **las entradas** (os ingressos)."),
        EX("s7"), EX("s8"), EX("s9"), EX("s12"), EX("s13"),
        CULT("Na Espanha, **quedar** é o verbo da vida social: se queda para um café, para uma caña ou para o cinema. E "
             "os planos começam tarde: um show às dez da noite é normal."),
    ], practice=["e7", "e8", "e13"], minutes=4),
]

sentences = [
    S("s1", "¿Vienes conmigo al concierto?", "Você vem comigo ao show?"),
    S("s2", "Sí, voy contigo.", "Vou, vou com você."),
    S("s3", "Este regalo es para ti.", "Este presente é para você."),
    S("s4", "A mí también me gusta el teatro.", "Eu também gosto de teatro."),
    S("s5", "A mí tampoco.", "Eu também não."),
    S("s6", "No me gusta la exposición.", "Não gosto da exposição."),
    S("s7", "Tengo dos entradas para el concierto.", "Tenho dois ingressos para o show."),
    S("s8", "¿Quedamos a las ocho en la plaza?", "Vamos nos encontrar às oito na praça?"),
    S("s9", "Quedo con Lucía el viernes.", "Vou me encontrar com a Lucía na sexta."),
    S("s10", "Lucía es mi compañera de piso.", "A Lucía é minha colega de apartamento."),
    S("s11", "¡Es una sorpresa!", "É uma surpresa!"),
    S("s12", "¿Tienes planes para el sábado?", "Você tem programa para sábado?"),
    S("s13", "La exposición es en el museo.", "A exposição é no museu."),
    S("s14", "A mí sí me gustan los conciertos.", "Eu, sim, gosto de shows."),
]

situations = [
    SIT("d1", "Dois ingressos",
        "Quinta, 29 de outubro, à tarde. A Lucía tem dois ingressos para um show na praça e convida o Thiago.",
        ["lucia", "thiago"], [
            L("d1-1", "lucia", "Thiago, tengo dos entradas para un concierto. ¿Vienes conmigo?",
              "Thiago, tenho dois ingressos para um show. Você vem comigo?"),
            L("d1-2", "thiago", "¿Contigo? ¡Sí! ¿Cuándo es?", "Com você? Vou! Quando é?",
              note="O Thiago quase disse ✗ ¿Con tú? Com con, a segunda pessoa é contigo."),
            L("d1-3", "lucia", "El viernes a las diez de la noche, en la plaza.", "Na sexta às dez da noite, na praça."),
            L("d1-4", "thiago", "¡Qué bien! Me encanta la música.", "Que ótimo! Adoro música."),
            L("d1-5", "lucia", "A mí también. ¿Quedamos a las nueve y media?", "Eu também. A gente se encontra às nove e meia?"),
            L("d1-6", "thiago", "Muy bien. ¿Y Júlia? ¿Viene con nosotros?", "Muito bem. E a Júlia? Vem com a gente?"),
            L("d1-7", "lucia", "No, a Júlia no le gustan los conciertos.", "Não, a Júlia não gosta de shows."),
        ], minutes=3),
    SIT("d2", "Teatro e museu",
        "Sexta, 30 de outubro, no escritório. O Javier e a Júlia falam dos planos do fim de semana.",
        ["javier", "julia"], [
            L("d2-1", "javier", "Júlia, ¿te gusta el teatro?", "Júlia, você gosta de teatro?"),
            L("d2-2", "julia", "Sí, mucho. ¿Y a ti?", "Gosto, muito. E você?"),
            L("d2-3", "javier", "A mí también. El sábado voy al teatro con Ana.", "Eu também. No sábado vou ao teatro com a Ana."),
            L("d2-4", "julia", "¡Qué bien! Yo voy a una exposición el domingo.", "Que ótimo! Eu vou a uma exposição no domingo."),
            L("d2-5", "javier", "¿Con Thiago?", "Com o Thiago?"),
            L("d2-6", "julia", "No, con Lucía. A Lucía le encantan los museos.", "Não, com a Lucía. A Lucía adora museus."),
            L("d2-7", "javier", "A mí también me encantan.", "Eu também adoro."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa?", "¿Vienes ___ al concierto?", ["conmigo", "con mí", "con yo"], 0,
       "Con + yo = conmigo."),
    FB("e2", "grammar", "Complete: \"Vou, vou com você.\"", "Sí, voy [[a]].", {"a": ["contigo"]}),
    MC("e3", "grammar", "Qual forma completa?", "Este regalo es para ___.", ["ti", "tí", "te"], 0, "Para ti, sem acento."),
    MC("e4", "grammar", "Você também não gosta. Responda.", "No me gusta el fútbol. — A mí ___.",
       ["tampoco", "también", "también no"], 0, "Concordar com uma negativa: a mí tampoco."),
    MC("e5", "grammar", "Você também gosta. Responda.", "Me encanta el teatro. — A mí ___.", ["también", "tampoco", "sí"], 0),
    MC("e6", "grammar", "Você discorda: você gosta.", "No me gustan los museos. — A mí ___.", ["sí", "también", "tampoco"], 0,
       "Discordar de uma negativa: a mí sí."),
    FB("e7", "grammar", "Complete com o verbo quedar (nosotros).", "¿[[a]] a las ocho en la plaza?", {"a": ["Quedamos"]}),
    MC("e8", "vocabulary", "Na frase \"Tengo dos entradas para el concierto\", entradas são…",
       "Tengo dos entradas para el concierto.", ["ingressos", "pratos de entrada", "portas"], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "s1", "choose_text",
        ["¿Vienes conmigo al concierto?", "¿Vienes conmigo al teatro?", "¿Vas conmigo al concierto?"], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s10", "choose_translation",
        ["A Lucía é minha colega de apartamento.", "A Lucía é minha irmã.", "A Lucía é minha vizinha."], 0),
    ORD("e11", "Monte a pergunta.", "s8"),
    LIS("e12", "Ouça e escreva a resposta.", "s2", "dictation", accept=["Sí, voy contigo."]),
    MC("e13", "vocabulary", "O que quer dizer \"¡Es una sorpresa!\"?", "¡Es una sorpresa!",
       ["É uma surpresa!", "É uma festa!", "É um presente!"], 0),
]

LESSON = LESSON(
    "basico-t7-l3", "basico-t7", "Conmigo, contigo",
    "Pronomes depois de preposição (conmigo, contigo, para ti), a mí también / tampoco e quedar para os programas.",
    ["Usar conmigo, contigo e para ti", "Concordar e discordar com a mí también, tampoco, sí, no",
     "Marcar um encontro com quedar", "Falar de shows, teatro e exposições"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
