from common import *

FORMS = "nos os levantarme luego"

vocabulary = [
    V("v-levantarse", "levantarse", "levantar-se", "verbo", "/lebanˈtaɾse/", ["s1"],
      note="Reflexivo e regular: me levanto, te levantas, se levanta…"),
    V("v-ducharse", "ducharse", "tomar banho (de chuveiro)", "verbo", "/duˈtʃaɾse/", ["s2"],
      note="Uma palavra só: me ducho = tomo banho."),
    V("v-lavarse", "lavarse", "lavar-se", "verbo", "/laˈbaɾse/", ["s5"]),
    V("v-desayunar", "desayunar", "tomar o café da manhã", "verbo", "/desaʝuˈnaɾ/", ["s6"],
      note="Uma palavra só: desayuno en casa = tomo café da manhã em casa."),
    V("v-cenar", "cenar", "jantar", "verbo", "/θeˈnaɾ/", ["s12"]),
    V("v-desayuno", "el desayuno", "o café da manhã", "subst. m.", "/el desaˈʝuno/", ["s11"]),
    V("v-comida", "la comida", "o almoço; a comida", "subst. f.", "/la koˈmida/", ["s9"],
      note="Na Espanha, la comida é a refeição do meio do dia (por volta das 14h). Na América, o almoço é el almuerzo."),
    V("v-cena", "la cena", "o jantar", "subst. f.", "/la ˈθena/", ["s8"],
      note="Falso amigo: **cena** = jantar ≠ **cena** do português (de filme ou teatro), que em espanhol é la escena.",
      tags=FALSO_AMIGO),
    V("v-temprano", "temprano", "cedo", "adv.", "/temˈpɾano/", ["s4"]),
    V("v-pronto", "pronto", "cedo; logo", "adv.", "/ˈpɾonto/", ["s10"],
      note="Falso amigo: **pronto** = cedo, logo ≠ **pronto** do português (preparado), que em espanhol é listo. "
           "Hasta pronto = até logo.", tags=FALSO_AMIGO),
    V("v-despues", "después", "depois", "adv.", "/desˈpwes/", ["s2"], note="Com ditongo ue e acento: des-PUÉS."),
]

grammar = [
    G("g1", "Os verbos reflexivos", [
        TXT("Os verbos reflexivos (com **-se** no infinitivo) levam um pronome que concorda com a pessoa, **antes** do "
            "verbo conjugado:"),
        TAB(["Pessoa", "levantarse"], [
            ["yo", "me levanto"],
            ["tú", "te levantas"],
            ["él, ella, usted", "se levanta"],
            ["nosotros, nosotras", "nos levantamos"],
            ["vosotros, vosotras", "os levantáis"],
            ["ellos, ellas, ustedes", "se levantan"],
        ]),
        TXT("Depois do infinitivo, o pronome vai **colado** no fim: **Tengo que levantarme a las seis.**"),
        EX("s1"), EX("s3"), EX("s4"), EX("s14"), EX("s15"),
        WARN("✗ Yo levanto a las siete. → ✓ Me levanto a las siete.\n\n"
             "✗ Me acordo a las siete. → ✓ Me levanto a las siete.\n\n"
             "Sem o pronome, levantar é levantar outra coisa. E acordar (do sono) é despertarse, do Tópico 5: "
             "em espanhol, acordarse é lembrar-se."),
    ], practice=["e1", "e2", "e3", "e4"], minutes=6),
    G("g2", "As refeições na Espanha", [
        TAB(["Refeição", "Verbo", "Horário típico"], [
            ["el desayuno", "desayunar", "7h a 9h"],
            ["la comida", "comer", "14h a 15h"],
            ["la cena", "cenar", "21h a 22h"],
        ]),
        EX("s6"), EX("s7"), EX("s8"), EX("s9"), EX("s12"),
        WARN("✗ La cena de la película es muy buena. → ✓ La escena de la película es muy buena.\n\n"
             "**Cena** é o jantar. A cena de um filme é **la escena**."),
        CULT("O dia espanhol é deslocado: café da manhã leve (café con leche y tostada), almoço forte por volta das 14h "
             "e jantar entre 21h e 22h. Entre o almoço e o jantar, muita gente faz um lanche, **la merienda**."),
    ], practice=["e5", "e6", "e7"], minutes=5),
    G("g3", "Primero, después, luego: a ordem do dia", [
        TXT("Para contar a rotina em ordem: **primero** (primeiro), **después** e **luego** (depois). Para dizer cedo: "
            "**temprano** ou **pronto** (na Espanha)."),
        EX("s2"), EX("s5"), EX("s10"), EX("s13"),
        WARN("✗ Estoy pronto. (= estou preparado) → ✓ Estoy listo.\n\n"
             "**Pronto** em espanhol é cedo ou logo: **Me levanto pronto.** / **¡Hasta pronto!**"),
        TIP("Pronúncia: **cena** e **cenar** têm o /θ/ na Espanha; **desayuno** tem o y /ʝ/; e **después** leva "
            "acento no é."),
    ], practice=["e8", "e12"], minutes=4),
]

sentences = [
    S("s1", "Me levanto a las siete.", "Eu me levanto às sete."),
    S("s2", "Me ducho y después desayuno.", "Tomo banho e depois tomo café da manhã."),
    S("s3", "¿A qué hora te levantas?", "A que horas você se levanta?"),
    S("s4", "Lucía se levanta muy temprano.", "A Lucía se levanta muito cedo."),
    S("s5", "Primero me lavo y luego desayuno.", "Primeiro eu me lavo e depois tomo café da manhã."),
    S("s6", "Desayuno en casa.", "Tomo café da manhã em casa."),
    S("s7", "Comemos a las dos.", "Almoçamos às duas."),
    S("s8", "La cena es a las nueve y media.", "O jantar é às nove e meia."),
    S("s9", "En España, la comida es a las dos.", "Na Espanha, o almoço é às duas."),
    S("s10", "Mañana me levanto pronto.", "Amanhã eu me levanto cedo."),
    S("s11", "El desayuno está en la mesa.", "O café da manhã está na mesa."),
    S("s12", "Ceno con Lucía los viernes.", "Janto com a Lucía às sextas."),
    S("s13", "Después cojo el metro.", "Depois pego o metrô."),
    S("s14", "¿Os levantáis temprano?", "Vocês se levantam cedo?"),
    S("s15", "Tengo que levantarme a las seis.", "Tenho que me levantar às seis."),
]

situations = [
    SIT("d1", "Texto: o dia da Júlia",
        "Júlia escreve sobre a rotina dela para o grupo de conversa do bairro.",
        ["julia"], [
            L("d1-1", "julia", "Me levanto a las siete y me ducho.", "Eu me levanto às sete e tomo banho."),
            L("d1-2", "julia", "Desayuno en casa con Lucía.", "Tomo café da manhã em casa com a Lucía."),
            L("d1-3", "julia", "A las ocho y media cojo el metro.", "Às oito e meia pego o metrô."),
            L("d1-4", "julia", "Trabajo en la oficina de nueve a seis.", "Trabalho no escritório das nove às seis."),
            L("d1-5", "julia", "Como a las dos con Javier.", "Almoço às duas com o Javier."),
            L("d1-6", "julia", "Ceno a las nueve y media y leo un libro.", "Janto às nove e meia e leio um livro."),
            L("d1-7", "julia", "¡A las once y media, a la cama!", "Às onze e meia, cama!"),
        ], minutes=2),
    SIT("d2", "Café da manhã no apartamento",
        "De manhã, Júlia e Lucía se encontram na cozinha. Lucía trabalha em turnos no hospital.",
        ["lucia", "julia"], [
            L("d2-1", "lucia", "¡Buenos días! ¿Hoy te levantas pronto?", "Bom dia! Hoje você se levanta cedo?"),
            L("d2-2", "julia", "Sí, me levanto a las siete. ¿Y tú?", "Sim, me levanto às sete. E você?"),
            L("d2-3", "lucia", "Hoy no. Hoy trabajo por la noche.", "Hoje não. Hoje trabalho à noite."),
            L("d2-4", "julia", "¿Y a qué hora cenas?", "E a que horas você janta?"),
            L("d2-5", "lucia", "Ceno temprano, a las ocho, y después cojo el autobús.", "Janto cedo, às oito, e depois pego o ônibus."),
            L("d2-6", "julia", "¡Hasta mañana, Lucía!", "Até amanhã, Lucía!"),
        ]),
]

exercises = [
    FB("e1", "grammar", "Complete com o pronome certo.", "[[a]] levanto a las siete.", {"a": ["Me"]}),
    FB("e2", "grammar", "Complete com o pronome certo.", "Lucía [[a]] ducha por la mañana.", {"a": ["se"]}),
    FB("e3", "grammar", "Complete com o pronome certo.", "¿A qué hora [[a]] levantáis?", {"a": ["os"]}),
    MC("e4", "grammar", "Escolha a frase certa: \"Eu me levanto às sete.\"", "Eu me levanto às sete.",
       ["Me levanto a las siete.", "Yo levanto a las siete.", "Me acordo a las siete."], 0,
       "Reflexivo: me levanto. Acordar (do sono) é despertarse."),
    MC("e5", "vocabulary", "Falso amigo: em espanhol, cena é…", "cena", ["o jantar", "uma cena de filme", "o almoço"], 0),
    MC("e6", "vocabulary", "Na Espanha, a que horas costuma ser la comida?", "la comida",
       ["Por volta das 14h", "Por volta das 12h", "Por volta das 20h"], 0),
    FB("e7", "vocabulary", "Complete: \"Tomo café da manhã em casa.\"", "[[a]] en casa.", {"a": ["Desayuno"]}),
    MC("e8", "vocabulary", "Falso amigo: \"Me levanto pronto\" quer dizer…", "Me levanto pronto.",
       ["Eu me levanto cedo.", "Eu me levanto pronto (preparado).", "Eu me levanto tarde."], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "s2", "choose_text",
        ["Me ducho y después desayuno.", "Me ducho y después ceno.", "Me levanto y después desayuno."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s8", "choose_translation",
        ["O jantar é às nove e meia.", "O almoço é às nove e meia.", "A cena é às nove e meia."], 0),
    ORD("e11", "Monte a frase.", "s15"),
    MC("e12", "grammar", "Qual palavra completa? \"Primero me ducho y ___ desayuno.\"", "Primero me ducho y ___ desayuno.",
       ["después", "antes", "pronto"], 0),
    LIS("e13", "Ouça e escreva a pergunta.", "s3", "dictation", accept=["¿A qué hora te levantas?"]),
]

LESSON = LESSON(
    "basico-t4-l4", "basico-t4", "Meu dia",
    "Conte a rotina com os verbos reflexivos, as refeições e os falsos amigos cena e pronto.",
    ["Conjugar os verbos reflexivos", "Falar das refeições e dos horários espanhóis",
     "Ordenar a rotina com primero, después e luego", "Não confundir cena e pronto"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
