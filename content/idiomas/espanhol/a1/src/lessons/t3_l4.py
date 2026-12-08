from common import *

FORMS = "que ir tomar primer tercer tercero tercera cuarto quinto sexto séptimo octavo noveno décimo"

vocabulary = [
    V("v-metro", "el metro", "o metrô", "subst. m.", "/el ˈmetɾo/", ["s1"],
      note="Sem acento: el metro (a sílaba forte é me-)."),
    V("v-autobus", "el autobús", "o ônibus", "subst. m.", "/el awtoˈbus/", ["s6"],
      note="Plural: los autobuses. Na América: el bus, el camión (México), el colectivo (Argentina)."),
    V("v-parada", "la parada", "o ponto (de ônibus); a parada", "subst. f.", "/la paˈɾada/", ["s5"]),
    V("v-coger", "coger", "pegar (um transporte)", "verbo", "/koˈxeɾ/", ["s1"],
      note="Na 1ª pessoa: yo cojo. Atenção: em vários países da América, coger tem sentido vulgar; lá se diz "
           "tomar el metro, tomar el bus."),
    V("v-bajar", "bajar", "descer", "verbo", "/baˈxaɾ/", ["s5"]),
    V("v-girar", "girar", "virar (dobrar)", "verbo", "/xiˈɾaɾ/", ["s2"],
      note="O **g** antes de **i** e **e** soa /x/, como o j: /xiˈɾaɾ/."),
    V("v-cruzar", "cruzar", "atravessar", "verbo", "/kɾuˈθaɾ/", ["s3"]),
    V("v-recto", "recto", "reto (em frente)", "adv.", "/ˈrekto/", ["s4"],
      note="O **r** do começo é vibrante múltiplo. Também se diz todo recto."),
    V("v-derecha", "la derecha", "a direita", "subst. f.", "/la deˈɾetʃa/", ["s2"],
      note="A la derecha = à direita. O **r** entre vogais é fraco: de-re-cha."),
    V("v-izquierda", "la izquierda", "a esquerda", "subst. f.", "/la iθˈkjeɾda/", ["s7"]),
    V("v-primero", "primero, primera", "primeiro, primeira", "adj.", "/pɾiˈmeɾo, pɾiˈmeɾa/", ["s7"],
      note="Antes de substantivo masculino singular: primer (el primer piso)."),
    V("v-segundo", "segundo, segunda", "segundo, segunda", "adj.", "/seˈɡundo, seˈɡunda/", ["s5"]),
]

grammar = [
    G("g1", "Tienes que + infinitivo para indicar o caminho", [
        TXT("Para explicar um caminho, use **tener que** + infinitivo, como o nosso \"tem que\": **Tienes que coger "
            "el metro.** Com usted: **Tiene que girar a la derecha.** (A forma de ordem, o imperativo, fica para o A2.)"),
        PAT("Indicar o caminho", ("Tienes que", None), ("verbo no infinitivo", "ação"), ("…", "complemento")),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s5"),
        TXT("Para perguntar: **¿Qué tengo que coger?** / **¿Dónde tengo que bajar?**"),
        EX("s9"),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Meios de transporte: en metro, a pie", [
        TXT("Com transporte, use **en**: **ir en metro**, **ir en autobús**. Para pegar um transporte, na Espanha "
            "se diz **coger**: **coger el metro**. Com **derecha** e **izquierda**, use **a la**: **a la derecha**."),
        EX("s6"), EX("s7"),
        WARN("✗ pegar el metro → ✓ coger el metro.\n\n"
             "✗ ir de metro → ✓ ir en metro.\n\n"
             "✗ girar en la derecha → ✓ girar a la derecha."),
        CULT("América: **coger** tem sentido vulgar em vários países (como México e Argentina). Lá se diz **tomar**: "
             "tomar el metro, tomar el bus. O metrô de Madrid tem 12 linhas, e cada estação tem o nome do bairro ou "
             "da praça."),
    ], practice=["e4", "e5", "e6"], minutes=5),
    G("g3", "Os ordinais", [
        TAB(["Número", "Masculino", "Feminino"], [
            ["1º / 1ª", "primero (primer)", "primera"],
            ["2º / 2ª", "segundo", "segunda"],
            ["3º / 3ª", "tercero (tercer)", "tercera"],
            ["4º / 4ª", "cuarto", "cuarta"],
            ["5º / 5ª", "quinto", "quinta"],
            ["6º / 6ª", "sexto", "sexta"],
            ["7º / 7ª", "séptimo", "séptima"],
            ["8º / 8ª", "octavo", "octava"],
            ["9º / 9ª", "noveno", "novena"],
            ["10º / 10ª", "décimo", "décima"],
        ]),
        TXT("Os ordinais concordam com o substantivo: **la segunda parada**, **la tercera calle**. Antes de "
            "substantivo masculino singular, **primero** e **tercero** perdem o -o: **el primer piso**, "
            "**el tercer piso**."),
        EX("s8"),
        TIP("Pronúncia: o **r** de **recto** é forte (início de palavra), e o de **tercero** e **derecha** é fraco "
            "(entre vogais). O **c** de **cruzar** e o **z** soam /θ/ na Espanha."),
    ], practice=["e7", "e8"], minutes=4),
]

sentences = [
    S("s1", "Tienes que coger el metro.", "Você tem que pegar o metrô."),
    S("s2", "Tienes que girar a la derecha.", "Você tem que virar à direita."),
    S("s3", "Tienes que cruzar la calle.", "Você tem que atravessar a rua."),
    S("s4", "Tienes que ir recto.", "Você tem que seguir em frente."),
    S("s5", "Tienes que bajar en la segunda parada.", "Você tem que descer no segundo ponto."),
    S("s6", "¿En metro o en autobús?", "De metrô ou de ônibus?"),
    S("s7", "La primera calle a la izquierda.", "A primeira rua à esquerda."),
    S("s8", "La oficina está en el primer piso.", "O escritório fica no primeiro andar."),
    S("s9", "¿Dónde tengo que bajar?", "Onde eu tenho que descer?"),
    S("s10", "Tiene que girar a la izquierda.", "O senhor tem que virar à esquerda.", register="polite"),
]

situations = [
    SIT("d1", "Como chegar ao escritório",
        "Júlia vai trabalhar sozinha pela primeira vez e pede à Lucía o caminho até o escritório.",
        ["julia", "lucia"], [
            L("d1-1", "julia", "Lucía, la oficina está lejos, ¿no?", "Lucía, o escritório fica longe, não é?"),
            L("d1-2", "lucia", "Sí, está lejos. Tienes que coger el metro.", "É, fica longe. Você tem que pegar o metrô."),
            L("d1-3", "julia", "¿El metro? ¿Dónde está la estación?", "O metrô? Onde fica a estação?"),
            L("d1-4", "lucia", "Está cerca, en la plaza. Tienes que ir recto y girar a la derecha.",
              "Fica perto, na praça. Você tem que seguir em frente e virar à direita."),
            L("d1-5", "julia", "¿Y dónde tengo que bajar?", "E onde eu tenho que descer?"),
            L("d1-6", "lucia", "Tienes que bajar en la tercera parada.", "Você tem que descer na terceira parada."),
            L("d1-7", "julia", "¿En la tercera? ¡Gracias, Lucía!", "Na terceira? Obrigada, Lucía!"),
        ]),
    SIT("d2", "O ônibus para o hospital",
        "Júlia quer levar o almoço que a Lucía esqueceu em casa. Ela pergunta ao Mateo qual ônibus vai ao hospital.",
        ["julia", "mateo"], [
            L("d2-1", "julia", "Oye, Mateo, ¿dónde está la parada del autobús?", "Ei, Mateo, onde fica o ponto de ônibus?"),
            L("d2-2", "mateo", "Tienes que cruzar la calle. La parada está a la izquierda, delante del banco.",
              "Você tem que atravessar a rua. O ponto fica à esquerda, na frente do banco."),
            L("d2-3", "julia", "¿Y qué autobús tengo que coger?", "E qual ônibus eu tenho que pegar?",
              note="Júlia quase disse ✗ pegar el autobús. Na Espanha: coger el autobús."),
            L("d2-4", "mateo", "El veintisiete.", "O vinte e sete."),
            L("d2-5", "julia", "¿Y dónde tengo que bajar?", "E onde eu tenho que descer?"),
            L("d2-6", "mateo", "En la segunda parada, delante del hospital.", "No segundo ponto, na frente do hospital."),
            L("d2-7", "julia", "¡Gracias, Mateo!", "Obrigada, Mateo!"),
        ]),
]

exercises = [
    FB("e1", "grammar", "Complete a expressão de obrigação.", "Tienes [[a]] coger el metro.", {"a": ["que"]},
       "Tener que + infinitivo."),
    FB("e2", "vocabulary", "Complete: \"Você tem que atravessar a rua.\"", "Tienes que [[a]] la calle.", {"a": ["cruzar"]}),
    FB("e3", "vocabulary", "Complete: \"Você tem que descer no segundo ponto.\"", "Tienes que [[a]] en la segunda parada.",
       {"a": ["bajar"]}),
    MC("e4", "grammar", "Escolha a frase certa: \"Pego o metrô.\"", "pegar o metrô",
       ["coger el metro", "pegar el metro", "coger de metro"], 0, "Na Espanha: coger el metro. Na América: tomar."),
    MC("e5", "grammar", "Escolha a forma certa: \"de ônibus\".", "de ônibus",
       ["en autobús", "de autobús", "a autobús"], 0, "Meio de transporte: en."),
    MC("e6", "grammar", "Escolha a forma certa: \"à direita\".", "à direita",
       ["a la derecha", "en la derecha", "a derecha"], 0, "À direita: a la derecha."),
    MC("e7", "grammar", "O apartamento fica no 3º andar. Como se diz?", "3º andar",
       ["el tercer piso", "el tercero piso", "el tres piso"], 0, "Antes de substantivo masculino: tercer."),
    MC("e8", "grammar", "Qual é o ordinal feminino de 2?", "la ___ calle", ["segunda", "segundo", "dos"], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "s5", "choose_text",
        ["Tienes que bajar en la segunda parada.", "Tienes que bajar en la tercera parada.",
         "Tienes que coger la segunda calle."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s2", "choose_translation",
        ["Você tem que virar à direita.", "Você tem que virar à esquerda.", "Você tem que seguir em frente."], 0),
    ORD("e11", "Monte a frase.", "s7"),
    LIS("e12", "Ouça e escreva a frase.", "s4", "dictation", accept=["Tienes que ir recto."]),
    MC("e13", "vocabulary", "No México, o que se diz no lugar de coger el metro?", "coger el metro",
       ["tomar el metro", "pegar el metro", "agarrar el metro"], 0,
       "Na América, coger tem sentido vulgar em vários países: use tomar."),
]

LESSON = LESSON(
    "basico-t3-l4", "basico-t3", "Como chegar",
    "Explique e pergunte um caminho com tienes que + infinitivo, os meios de transporte e os ordinais.",
    ["Indicar um caminho com tienes que + infinitivo", "Falar de transporte: en metro, coger el autobús",
     "Usar a la derecha e a la izquierda", "Usar os ordinais"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
