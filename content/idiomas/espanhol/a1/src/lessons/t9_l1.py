from common import *

FORMS = "ser estar"

vocabulary = [
    V("v-esta-tarde", "esta tarde", "hoje à tarde", "expressão", "/ˈesta ˈtaɾde/", ["s2"],
      note="Esta tarde, esta noche, esta semana: sem preposição."),
    V("v-esta-noche", "esta noche", "hoje à noite", "expressão", "/ˈesta ˈnotʃe/", ["s3"]),
    V("v-semana-que-viene", "la semana que viene", "a semana que vem", "expressão", "/la seˈmana ke ˈbjene/", ["s4"],
      note="Também se diz la próxima semana."),
    V("v-ano-que-viene", "el año que viene", "o ano que vem", "expressão", "/el ˈaɲo ke ˈbjene/", ["s5"]),
    V("v-proximo", "próximo, próxima", "próximo, próxima", "adj.", "/ˈpɾoksimo, ˈpɾoksima/", ["s6"],
      note="Antes do substantivo: el próximo sábado, la próxima semana."),
    V("v-vacaciones", "las vacaciones", "as férias", "subst. f.", "/las bakaˈθjones/", ["s7"],
      note="Sempre no plural: las vacaciones. Estar de vacaciones = estar de férias."),
    V("v-visitar", "visitar", "visitar", "verbo", "/bisiˈtaɾ/", ["s5"],
      note="Pessoa com a: visitar a mis padres. Lugar sem a: visitar Toledo."),
    V("v-reservar", "reservar", "reservar", "verbo", "/reseɾˈbaɾ/", ["s8"]),
    V("v-excursion", "la excursión", "o passeio, a excursão", "subst. f.", "/la ekskuɾˈsjon/", ["s9"],
      note="Hacer una excursión: fazer um passeio de um dia."),
    V("v-hotel", "el hotel", "o hotel", "subst. m.", "/el oˈtel/", ["s8"], note="H mudo: o-TEL."),
]

grammar = [
    G("g1", "Ir a + infinitivo", [
        TXT("Para planos e intenções, use **ir** no presente + **a** + infinitivo: **voy a estudiar**, **vamos a "
            "cenar en el bar**, **¿qué vas a hacer?** O **a** é obrigatório, mesmo quando, em português, ele some "
            "(vou fazer). Vale para todos os verbos, inclusive ser e estar: **voy a estar en casa**, **va a ser un buen "
            "plan**."),
        TAB(["Pessoa", "ir + a", "Infinitivo"], [
            ["yo", "voy a", "estudiar"],
            ["tú", "vas a", "hacer"],
            ["él, ella, usted", "va a", "visitar"],
            ["nosotros, nosotras", "vamos a", "cenar"],
            ["vosotros, vosotras", "vais a", "reservar"],
            ["ellos, ellas, ustedes", "van a", "viajar"],
        ]),
        PAT("Plano", ("voy a", None), ("hacer", "infinitivo"), ("una excursión", "complemento")),
        EX("s1"), EX("s2"), EX("s10"), EX("s11"),
        WARN("✗ Voy hacer una excursión. → ✓ Voy a hacer una excursión.\n\n"
             "✗ ¿Qué vas hacer? → ✓ ¿Qué vas a hacer?\n\n"
             "✗ Vou estudiar. → ✓ Voy a estudiar."),
        TIP("Pronúncia, o foco do Tópico: o **x** soa /ks/: **próximo** (PRÓK-si-mo), **excursión** (eks-kur-SIÓN), "
            "**taxi**. A exceção é **México**, com /x/ (o j espanhol)."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Quando: esta tarde, la semana que viene", [
        TXT("As expressões de futuro vão sem preposição: **esta tarde**, **esta noche**, **mañana**, **el próximo "
            "sábado**, **la semana que viene**, **el año que viene**. **Próximo** concorda e vem antes do "
            "substantivo: el próximo lunes, la próxima semana."),
        EX("s3"), EX("s4"), EX("s5"), EX("s6"),
        WARN("✗ En esta tarde voy al centro. → ✓ Esta tarde voy al centro.\n\n"
             "✗ La semana que vem. → ✓ La semana que viene."),
    ], practice=["e4", "e5"], minutes=4),
    G("g3", "Vacaciones, excursiones e reservas", [
        TXT("**Las vacaciones** é sempre plural. **Hacer una excursión** é um passeio de um dia (a Toledo, à "
            "serra). Para reservar: **reservar un hotel**, **reservar una mesa**. E **visitar** leva a antes de "
            "pessoa: visitar a mis padres, mas visitar Toledo."),
        EX("s7"), EX("s8"), EX("s9"),
        CULT("Toledo fica a meia hora de trem de Madrid e é a excursão clássica de um dia. Na Espanha, muita gente "
             "tira **las vacaciones** em agosto, e as cidades grandes ficam mais vazias."),
    ], practice=["e6", "e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "Voy a estudiar inglés esta noche.", "Vou estudar inglês hoje à noite."),
    S("s2", "¿Qué vas a hacer esta tarde?", "O que você vai fazer hoje à tarde?"),
    S("s3", "Esta noche vamos a cenar en el bar.", "Hoje à noite vamos jantar no bar."),
    S("s4", "La semana que viene voy a Toledo.", "Na semana que vem vou a Toledo."),
    S("s5", "El año que viene voy a visitar a mi familia.", "No ano que vem vou visitar a minha família."),
    S("s6", "El próximo sábado hay una fiesta.", "No próximo sábado tem uma festa."),
    S("s7", "En diciembre estoy de vacaciones.", "Em dezembro estou de férias."),
    S("s8", "Tenemos que reservar el hotel.", "Temos que reservar o hotel."),
    S("s9", "Lucía va a hacer una excursión a Toledo.", "A Lucía vai fazer um passeio a Toledo."),
    S("s10", "No vamos a trabajar el sábado.", "Não vamos trabalhar no sábado."),
    S("s11", "¿Vais a venir a la fiesta?", "Vocês vão vir à festa?"),
]

situations = [
    SIT("d1", "Planos da semana",
        "Segunda, 9 de novembro, à noite, em casa. A Júlia, a Lucía e o Thiago falam dos planos.",
        ["julia", "lucia", "thiago"], [
            L("d1-1", "julia", "Lucía, ¿qué vas a hacer el fin de semana que viene?", "Lucía, o que você vai fazer no fim de semana que vem?"),
            L("d1-2", "lucia", "Voy a hacer una excursión a Toledo con mi hermano.", "Vou fazer um passeio a Toledo com o meu irmão."),
            L("d1-3", "thiago", "¿Vais a reservar un hotel?", "Vocês vão reservar um hotel?"),
            L("d1-4", "lucia", "Sí, vamos el sábado y volvemos el domingo.", "Vamos, a gente vai no sábado e volta no domingo."),
            L("d1-5", "julia", "Y tú, Thiago, ¿qué vas a hacer esta semana?", "E você, Thiago, o que vai fazer esta semana?"),
            L("d1-6", "thiago", "Mañana voy a ir al gimnasio de la calle del Olivo.", "Amanhã vou à academia da calle del Olivo.",
              note="O Thiago quase disse ✗ voy ir al gimnasio. O a é obrigatório: voy a ir."),
            L("d1-7", "lucia", "¡Qué bien! ¿Y en diciembre? ¿Vais a ir a Brasil?", "Que bom! E em dezembro? Vocês vão ao Brasil?"),
            L("d1-8", "julia", "Yo no. Voy a estar de vacaciones una semana, pero en Madrid.",
              "Eu não. Vou estar de férias uma semana, mas em Madrid."),
        ], minutes=3),
    SIT("d2", "Os planos do Javier",
        "Terça, 10 de novembro, no escritório. O Javier conta seus planos para a Júlia.",
        ["javier", "julia"], [
            L("d2-1", "julia", "Javier, ¿vas a estar en la oficina esta tarde?", "Javier, você vai estar no escritório hoje à tarde?"),
            L("d2-2", "javier", "No, esta tarde voy a visitar a mi madre en Toledo.", "Não, hoje à tarde vou visitar a minha mãe em Toledo."),
            L("d2-3", "javier", "Y el año que viene vamos a viajar a Brasil con los chicos.",
              "E no ano que vem vamos viajar para o Brasil com as crianças."),
            L("d2-4", "julia", "¡Qué guay! ¿Vais a visitar Salvador?", "Que legal! Vocês vão visitar Salvador?"),
            L("d2-5", "javier", "Sí. Pero tengo que reservar el hotel.", "Vamos. Mas tenho que reservar o hotel."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa?", "Voy ___ estudiar esta noche.", ["a", "de", "en"], 0,
       "Ir + a + infinitivo: voy a estudiar."),
    MC("e2", "grammar", "Escolha a frase certa: \"Vou fazer um passeio.\"", "Vou fazer um passeio.",
       ["Voy a hacer una excursión.", "Voy hacer una excursión.", "Vou a hacer una excursión."], 0),
    FB("e3", "grammar", "Complete com ir (tú).", "¿Qué [[a]] a hacer esta tarde?", {"a": ["vas"]}),
    MC("e4", "vocabulary", "Como se diz \"a semana que vem\"?", "a semana que vem",
       ["la semana que viene", "la semana que vem", "en la semana que viene"], 0),
    MC("e5", "grammar", "Qual forma completa?", "El ___ sábado hay una fiesta.", ["próximo", "próxima", "próximos"], 0),
    FB("e6", "vocabulary", "Complete: \"Em dezembro estou de férias.\"", "En diciembre estoy de [[a]].", {"a": ["vacaciones"]}),
    FB("e7", "grammar", "Complete com a preposição (visitar uma pessoa).", "Voy a visitar [[a]] mi familia.", {"a": ["a"]},
       "Pessoa com a pessoal: visitar a mi familia."),
    LIS("e8", "Ouça e escolha o que foi dito.", "s4", "choose_text",
        ["La semana que viene voy a Toledo.", "La semana que viene voy a Madrid.", "El año que viene voy a Toledo."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s3", "choose_translation",
        ["Hoje à noite vamos jantar no bar.", "Hoje à tarde vamos jantar no bar.", "Amanhã vamos jantar no bar."], 0),
    ORD("e10", "Monte a frase.", "s5"),
    LIS("e11", "Ouça e escreva a frase.", "s2", "dictation", accept=["¿Qué vas a hacer esta tarde?"]),
    MC("e12", "grammar", "Escolha a frase certa: \"Não vamos trabalhar no sábado.\"", "Não vamos trabalhar no sábado.",
       ["No vamos a trabajar el sábado.", "No vamos trabajar el sábado.", "No vamos a trabajar en el sábado."], 0),
    MC("e13", "vocabulary", "Em espanhol, hacer una excursión é…", "hacer una excursión",
       ["fazer um passeio de um dia", "fazer uma prova", "fazer uma reserva"], 0),
]

LESSON = LESSON(
    "basico-t9-l1", "basico-t9", "Ir a + infinitivo",
    "Planos e intenções com ir a + infinitivo, as expressões de futuro (esta tarde, la semana que viene) e as viagens.",
    ["Falar de planos com ir a + infinitivo", "Usar esta tarde, esta noche, la semana que viene",
     "Falar de férias, passeios e reservas", "Não esquecer o a de ir a (voy a hacer)"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
