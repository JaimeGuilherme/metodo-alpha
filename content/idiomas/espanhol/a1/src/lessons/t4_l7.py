from common import *

FORMS = "qué"

vocabulary = [
    V("v-aeropuerto", "el aeropuerto", "o aeroporto", "subst. m.", "/el aeɾoˈpweɾto/", ["d1-9"],
      note="Com ditongo **ue**: aero-PUER-to. O de Madrid é o aeroporto de Barajas."),
    V("v-avion", "el avión", "o avião", "subst. m.", "/el aˈbjon/", ["s1"], note="Plural sem acento: los aviones."),
    V("v-viaje", "el viaje", "a viagem", "subst. m.", "/el ˈbjaxe/", ["d1-3"],
      note="Masculino, como todas as palavras em -aje: el viaje, el equipaje, el mensaje."),
    V("v-billete", "el billete", "a passagem; o bilhete", "subst. m.", "/el biˈʝete/", ["s4"],
      note="El billete de avión, de tren, de metro. Na América: el boleto, el pasaje."),
    V("v-llegar", "llegar", "chegar", "verbo", "/ʝeˈɡaɾ/", ["s1"],
      note="Regular: llego, llegas, llega… Com lugar, use **a**: llegar a Madrid, llegar al aeropuerto."),
    V("v-equipaje", "el equipaje", "a bagagem", "subst. m.", "/el ekiˈpaxe/", ["d1-5"],
      note="Masculino: el equipaje (a bagagem)."),
]

grammar = [
    G("g1", "Llegar a + lugar", [
        TXT("Em português, \"chegar em\" é comum, mas em espanhol se chega **a** um lugar: **llegar a Madrid**, "
            "**llegar al aeropuerto**, **llegar a casa**. O **en** fica para o meio de transporte: **llegar en avión**, "
            "**llegar en metro**."),
        EX("s1"), EX("s2"), EX("s3"),
        WARN("✗ Llego en Madrid el sábado. → ✓ Llego a Madrid el sábado.\n\n"
             "✗ ¿A qué hora llegamos en casa? → ✓ ¿A qué hora llegamos a casa?"),
    ], practice=["e1", "e2", "e3"], minutes=4),
    G("g2", "As palavras em -aje e a viagem", [
        TXT("As palavras em **-agem** do português terminam em **-aje** em espanhol e são **masculinas**: **el viaje** "
            "(a viagem), **el equipaje** (a bagagem), **el mensaje** (a mensagem). Para perguntar como foi a viagem: "
            "**¿Qué tal el viaje?**"),
        EX("s5"), EX("s6"),
        WARN("✗ la viaje, ✗ la viagem → ✓ el viaje.\n\n"
             "✗ mi bagagem → ✓ mi equipaje."),
        TIP("Pronúncia: em **viaje** e **equipaje**, o **j** soa /x/; em **llegar**, o **ll** soa /ʝ/; e em **billete**, "
            "também: /biˈʝete/."),
        CULT("O aeroporto de Barajas fica a uns 15 km do centro de Madrid. Dá para chegar de metrô (linha 8) ou de trem. "
             "O voo entre São Paulo e Madrid dura umas 10 horas."),
    ], practice=["e4", "e5", "e13"], minutes=4),
]

sentences = [
    S("s1", "El avión llega a Madrid a las seis y media.", "O avião chega a Madrid às seis e meia."),
    S("s2", "Thiago llega en avión el sábado.", "O Thiago chega de avião no sábado."),
    S("s3", "¿A qué hora llegamos a casa?", "A que horas chegamos em casa?"),
    S("s4", "¿Dónde está tu billete?", "Onde está a sua passagem?"),
    S("s5", "¿Qué tal el viaje?", "Como foi a viagem?", literal="Que tal a viagem?"),
    S("s6", "¿Tu equipaje es esta maleta?", "A sua bagagem é esta mala?"),
]

situations = [
    SIT("d1", "Chegada a Barajas",
        "Sábado, 10 de outubro, à tarde. A Júlia espera o Thiago no aeroporto de Barajas. Ele vai ficar uns dias no "
        "sofá do apartamento dela e da Lucía até encontrar um lugar.",
        ["julia", "thiago"], [
            L("d1-1", "julia", "¡Thiago! ¡Bienvenido a Madrid!", "Thiago! Bem-vindo a Madrid!"),
            L("d1-2", "thiago", "¡Hola, Júlia! ¡Estoy en Madrid!", "Oi, Júlia! Estou em Madrid!"),
            L("d1-3", "julia", "¿Qué tal el viaje?", "Como foi a viagem?"),
            L("d1-4", "thiago", "Bien. El viaje es de diez horas.", "Bem. A viagem é de dez horas.",
              note="O Thiago quase disse ✗ la viaje. Em espanhol, el viaje é masculino."),
            L("d1-5", "julia", "¿Y tu equipaje?", "E a sua bagagem?"),
            L("d1-6", "thiago", "Tengo dos maletas y una mochila.", "Tenho duas malas e uma mochila.",
              note="O Thiago quase disse ✗ mi bagagem. Bagagem é el equipaje."),
            L("d1-7", "julia", "¿Dos maletas? ¡Muy bien! Tenemos que coger el metro.", "Duas malas? Muito bem! Temos que pegar o metrô."),
            L("d1-8", "thiago", "¿El metro? ¿Dónde está la estación?", "O metrô? Onde fica a estação?"),
            L("d1-9", "julia", "Está aquí, en el aeropuerto. Primero, tu billete.", "Fica aqui, no aeroporto. Primeiro, a sua passagem."),
            L("d1-10", "thiago", "¿Y a qué hora llegamos a Lavapiés?", "E a que horas chegamos a Lavapiés?",
              note="O Thiago quase disse ✗ llegamos en Lavapiés. Com lugar: llegar a."),
            L("d1-11", "julia", "A las ocho y media.", "Às oito e meia."),
            L("d1-12", "thiago", "¿Y cenamos a las ocho y media?", "E jantamos às oito e meia?"),
            L("d1-13", "julia", "¡No! En España cenamos a las nueve y media.", "Não! Na Espanha jantamos às nove e meia."),
            L("d1-14", "thiago", "¡A las nueve y media! ¡Qué tarde!", "Às nove e meia! Que tarde!"),
        ], minutes=4),
    SIT("d2", "Texto: a semana da Júlia",
        "A Júlia escreve, para o grupo de conversa do bairro, como foi organizada a semana em que o Thiago chega.",
        ["julia"], [
            L("d2-1", "julia", "El lunes trabajo en la oficina de nueve a seis.", "Na segunda trabalho no escritório das nove às seis."),
            L("d2-2", "julia", "El martes y el jueves estudio inglés por la noche.", "Na terça e na quinta estudo inglês à noite."),
            L("d2-3", "julia", "El miércoles ceno con Lucía en el bar de Mateo.", "Na quarta janto com a Lucía no bar do Mateo."),
            L("d2-4", "julia", "El viernes descanso y leo un libro.", "Na sexta descanso e leio um livro."),
            L("d2-5", "julia", "El sábado, a las seis y media de la tarde, Thiago llega a Madrid.",
              "No sábado, às seis e meia da tarde, o Thiago chega a Madrid."),
            L("d2-6", "julia", "¡El domingo comemos en casa con Lucía!", "No domingo almoçamos em casa com a Lucía!"),
        ], minutes=2),
]

PASSAGE = ("El lunes trabajo en la oficina de nueve a seis. El martes y el jueves estudio inglés por la noche. El miércoles "
           "ceno con Lucía en el bar de Mateo. El viernes descanso y leo un libro. El sábado, a las seis y media de la "
           "tarde, Thiago llega a Madrid. ¡El domingo comemos en casa con Lucía!")

exercises = [
    MC("e1", "grammar", "Escolha a frase certa: \"Chego a Madrid no sábado.\"", "chegar a Madrid",
       ["Llego a Madrid el sábado.", "Llego en Madrid el sábado.", "Llego en Madrid en el sábado."], 0,
       "Llegar a + lugar; o dia sem preposição."),
    FB("e2", "grammar", "Complete: \"A que horas chegamos em casa?\"", "¿A qué hora llegamos [[a]] casa?", {"a": ["a"]},
       "Llegar a casa."),
    FB("e3", "grammar", "Complete: \"O Thiago chega de avião.\"", "Thiago llega [[a]] avión.", {"a": ["en"]},
       "Meio de transporte: en."),
    MC("e4", "vocabulary", "Como se diz \"a viagem\"?", "a viagem", ["el viaje", "la viaje", "la viagem"], 0,
       "-aje é masculino: el viaje."),
    MC("e5", "vocabulary", "Como se diz \"a bagagem\"?", "a bagagem", ["el equipaje", "la equipaje", "la bagaje"], 0),
    MC("e6", "reading", "Leia o texto da Júlia e responda.", "Quando a Júlia estuda inglês?",
       ["Na terça e na quinta, à noite", "Na segunda, à tarde", "No sábado, de manhã"], 0, passage=PASSAGE),
    MC("e7", "reading", "Leia o texto da Júlia e responda.", "A que horas o Thiago chega a Madrid?",
       ["Às 18h30", "Às 20h30", "Às 21h30"], 0, passage=PASSAGE),
    MC("e8", "reading", "Leia o texto da Júlia e responda.", "Onde a Júlia janta na quarta?",
       ["No bar do Mateo, com a Lucía", "Em casa, com o Thiago", "No escritório, com o Javier"], 0, passage=PASSAGE),
    LIS("e9", "Ouça e escolha o que foi dito.", "d1-13", "choose_text",
        ["¡No! En España cenamos a las nueve y media.", "¡No! En España cenamos a las ocho y media.",
         "¡No! En España comemos a las nueve y media."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s5", "choose_translation",
        ["Como foi a viagem?", "Onde está a bagagem?", "A que horas chega o avião?"], 0),
    ORD("e11", "Monte a frase.", "s1"),
    LIS("e12", "Ouça e escreva a pergunta.", "s3", "dictation", accept=["¿A qué hora llegamos a casa?"]),
    MC("e13", "vocabulary", "O que é el billete?", "el billete", ["a passagem", "a bilheteria", "a bagagem"], 0),
]

LESSON = LESSON(
    "basico-t4-l7", "basico-t4", "Integração: o Thiago chega a Barajas",
    "A chegada do Thiago a Madrid: llegar a + lugar, as palavras em -aje e o texto da semana da Júlia.",
    ["Usar llegar a + lugar", "Usar el viaje, el equipaje e el billete",
     "Entender um diálogo longo e um texto sobre a semana"],
    30, 60, vocabulary, grammar, sentences, situations, exercises)
