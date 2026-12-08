from common import *

FORMS = ""

vocabulary = [
    V("v-que-hora-es", "¿Qué hora es?", "Que horas são?", "expressão", "/ˈke ˈoɾa ˈes/", ["s1"],
      note="No singular, diferente do português. Na América também se ouve ¿Qué horas son?"),
    V("v-hora", "la hora", "a hora", "subst. f.", "/la ˈoɾa/", ["s7"], note="O **h** é mudo: /ˈoɾa/."),
    V("v-en-punto", "en punto", "em ponto", "expressão", "/en ˈpunto/", ["s3"]),
    V("v-y-cuarto", "y cuarto", "e quinze", "expressão", "/i ˈkwaɾto/", ["s4"]),
    V("v-y-media", "y media", "e meia", "expressão", "/i ˈmedja/", ["s5"]),
    V("v-menos-cuarto", "menos cuarto", "quinze para (a hora)", "expressão", "/ˈmenos ˈkwaɾto/", ["s6"],
      note="Las cinco menos cuarto = 4h45 (literalmente, cinco menos um quarto)."),
    V("v-manana", "la mañana", "a manhã", "subst. f.", "/la maˈɲana/", ["s8"],
      note="Sem artigo, **mañana** é \"amanhã\": Hasta mañana. E mañana por la mañana = amanhã de manhã."),
    V("v-mediodia", "el mediodía", "o meio-dia", "subst. m.", "/el medjoˈdia/", ["s12"]),
    V("v-tarde", "la tarde", "a tarde", "subst. f.", "/la ˈtaɾde/", ["s9"],
      note="Sem artigo, **tarde** também é o advérbio \"tarde\": Es tarde."),
    V("v-noche", "la noche", "a noite", "subst. f.", "/la ˈnotʃe/", ["s14"]),
    V("v-medianoche", "la medianoche", "a meia-noite", "subst. f.", "/la medjaˈnotʃe/", ["s13"]),
    V("v-minuto", "el minuto", "o minuto", "subst. m.", "/el miˈnuto/", ["s15"]),
]

grammar = [
    G("g1", "¿Qué hora es?", [
        TXT("Para dizer as horas, use **es la una** (1 hora, singular) e **son las** + número (de 2 em diante)."),
        TAB(["Hora", "Em espanhol"], [
            ["1:00", "Es la una."],
            ["2:00", "Son las dos en punto."],
            ["3:15", "Son las tres y cuarto."],
            ["4:30", "Son las cuatro y media."],
            ["4:45", "Son las cinco menos cuarto."],
            ["6:10", "Son las seis y diez."],
            ["7:40", "Son las ocho menos veinte."],
        ]),
        TXT("Até a meia hora, **y** + minutos; depois dela, a hora seguinte **menos** os minutos que faltam."),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s5"), EX("s6"),
        WARN("✗ Son la una. → ✓ Es la una.\n\n"
             "✗ Es las dos. → ✓ Son las dos.\n\n"
             "✗ Son las dos e media. → ✓ Son las dos y media."),
        CULT("América: além de **¿Qué horas son?**, no México se diz **un cuarto para las cinco** (4h45), e em vários "
             "países os minutos depois da meia hora são ditos direto: **las cuatro y cuarenta y cinco**."),
    ], practice=["e1", "e2", "e3", "e4"], minutes=6),
    G("g2", "¿A qué hora…? e as partes do dia", [
        TXT("Para perguntar e dizer a hora de algo: **¿A qué hora…?** **A las ocho.** (Com 1 hora: **a la una**.)"),
        TXT("Com hora marcada, use **de**: **a las ocho de la mañana**, **a las cinco de la tarde**, **a las diez de la "
            "noche**. Sem hora, use **por**: **por la mañana**, **por la tarde**, **por la noche**."),
        EX("s7"), EX("s8"), EX("s9"), EX("s14"),
        WARN("✗ Estoy en la oficina a la tarde. → ✓ Estoy en la oficina por la tarde.\n\n"
             "✗ a las una → ✓ a la una."),
        TIP("Pronúncia: o **ñ** de **mañana** é o nh do português, e o **ch** de **noche** é o tch de tchau. "
            "E **hora** não tem o h: /ˈoɾa/."),
    ], practice=["e5", "e6", "e12"], minutes=5),
    G("g3", "As 24 horas e os horários da Espanha", [
        TXT("Por escrito (horários de lojas, trens, convites), a Espanha usa as 24 horas: **15:45**, **21:00**. "
            "Na conversa, as pessoas dizem a hora de 1 a 12 com **de la tarde** ou **de la noche**: 15:45 = **las cuatro "
            "menos cuarto de la tarde**."),
        EX("s10"), EX("s12"), EX("s13"),
        CULT("Os horários espanhóis são mais tarde que os brasileiros: o almoço é por volta das 14h e o jantar, entre "
             "21h e 22h. Por isso, **buenas tardes** vale até umas 20h. E **mañana** é manhã e amanhã: "
             "**mañana por la mañana** = amanhã de manhã."),
    ], practice=["e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "¿Qué hora es?", "Que horas são?"),
    S("s2", "Es la una.", "É uma hora."),
    S("s3", "Son las dos en punto.", "São duas em ponto."),
    S("s4", "Son las tres y cuarto.", "São três e quinze."),
    S("s5", "Son las cuatro y media.", "São quatro e meia."),
    S("s6", "Son las cinco menos cuarto.", "São quinze para as cinco."),
    S("s7", "¿A qué hora tienes que coger el metro?", "A que horas você tem que pegar o metrô?"),
    S("s8", "A las ocho de la mañana.", "Às oito da manhã."),
    S("s9", "Por la tarde estoy en la oficina.", "À tarde estou no escritório."),
    S("s10", "Son las 15:45: las cuatro menos cuarto.", "São 15h45: quinze para as quatro.",
      tts="Son las quince cuarenta y cinco: las cuatro menos cuarto."),
    S("s11", "¡Hasta mañana, Lucía!", "Até amanhã, Lucía!"),
    S("s12", "Son las doce del mediodía.", "É meio-dia."),
    S("s13", "A medianoche estoy en casa.", "À meia-noite estou em casa."),
    S("s14", "Son las diez y veinte de la noche.", "São dez e vinte da noite."),
    S("s15", "Tengo cinco minutos.", "Tenho cinco minutos."),
]

situations = [
    SIT("d1", "Atrasada para o metrô",
        "De manhã, no apartamento. A Júlia não sabe que horas são.",
        ["julia", "lucia"], [
            L("d1-1", "julia", "Lucía, ¿qué hora es?", "Lucía, que horas são?"),
            L("d1-2", "lucia", "Son las ocho y cuarto.", "São oito e quinze."),
            L("d1-3", "julia", "¡Las ocho y cuarto! Tengo que coger el metro a las ocho y media.",
              "Oito e quinze! Tenho que pegar o metrô às oito e meia."),
            L("d1-4", "lucia", "Tienes quince minutos.", "Você tem quinze minutos."),
            L("d1-5", "julia", "¡Hasta luego!", "Até mais!"),
            L("d1-6", "lucia", "¡Hasta la noche!", "Até a noite!"),
        ]),
    SIT("d2", "Diferença de fuso",
        "À noite, o Thiago, que ainda está no Brasil, liga por vídeo para a Júlia.",
        ["thiago", "julia"], [
            L("d2-1", "thiago", "Júlia, ¿qué hora es en Madrid?", "Júlia, que horas são em Madrid?"),
            L("d2-2", "julia", "Son las diez de la noche. ¿Y en Brasil?", "São dez da noite. E no Brasil?"),
            L("d2-3", "thiago", "Aquí son las cinco de la tarde.", "Aqui são cinco da tarde.",
              note="A diferença entre Madrid e Brasília é de 4 ou 5 horas, conforme a época do ano."),
            L("d2-4", "julia", "¡Cinco horas menos!", "Cinco horas a menos!"),
            L("d2-5", "thiago", "¿Y mañana? ¿A qué hora tienes que coger el metro?", "E amanhã? A que horas você tem que pegar o metrô?"),
            L("d2-6", "julia", "A las ocho y media de la mañana. ¡Buenas noches, Thiago!", "Às oito e meia da manhã. Boa noite, Thiago!"),
            L("d2-7", "thiago", "¡Hasta mañana, Júlia!", "Até amanhã, Júlia!"),
        ]),
]

exercises = [
    MC("e1", "vocabulary", "Que horas são?", "3:15", ["Son las tres y cuarto.", "Son las tres menos cuarto.", "Es las tres y cuarto."], 0),
    MC("e2", "vocabulary", "Que horas são?", "4:45", ["Son las cinco menos cuarto.", "Son las cuatro menos cuarto.", "Son las cuatro y cuarto."], 0,
       "Depois da meia hora: a hora seguinte menos os minutos que faltam."),
    MC("e3", "grammar", "Que horas são?", "1:00", ["Es la una.", "Son la una.", "Es las una."], 0, "Uma hora: singular."),
    FB("e4", "vocabulary", "Complete: 2:30", "Son las dos y [[a]].", {"a": ["media"]}),
    FB("e5", "grammar", "Complete: \"À tarde estou no escritório.\" (sem hora marcada)", "[[a]] la tarde estoy en la oficina.",
       {"a": ["Por"]}, "Sem hora: por la tarde."),
    FB("e6", "grammar", "Complete: \"Às oito da manhã.\" (com hora marcada)", "A las ocho [[a]] la mañana.", {"a": ["de"]},
       "Com hora: de la mañana."),
    MC("e7", "vocabulary", "O que quer dizer \"mañana por la mañana\"?", "mañana por la mañana",
       ["amanhã de manhã", "de manhã cedo", "toda manhã"], 0),
    LIS("e8", "Ouça e escolha o que foi dito.", "s14", "choose_text",
        ["Son las diez y veinte de la noche.", "Son las doce y veinte de la noche.", "Son las diez menos veinte de la noche."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s6", "choose_translation",
        ["São quinze para as cinco.", "São cinco e quinze.", "São quinze para as quatro."], 0),
    ORD("e10", "Monte a pergunta.", "s7"),
    LIS("e11", "Ouça e escreva a pergunta.", "s1", "dictation", accept=["¿Qué hora es?"]),
    MC("e12", "grammar", "Escolha a frase certa: \"Estudo à noite.\"", "à noite",
       ["por la noche", "a la noche", "en la noche"], 0, "Sem hora marcada: por la noche."),
    MC("e13", "reading", "Um horário de loja diz 14:00. Na conversa, como se diz?", "14:00",
       ["las dos de la tarde", "las catorce de la noche", "las dos de la mañana"], 0),
]

LESSON = LESSON(
    "basico-t4-l1", "basico-t4", "Que horas são?",
    "Diga e pergunte as horas, marque horários e entenda o horário espanhol.",
    ["Dizer as horas com es la una e son las…", "Perguntar ¿A qué hora…?",
     "Usar de la mañana e por la mañana", "Ler as 24 horas"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
