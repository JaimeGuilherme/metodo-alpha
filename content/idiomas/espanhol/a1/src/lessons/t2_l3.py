from common import *

FORMS = ("tengo tienes tiene tenemos tenéis tienen cuántos dieciséis diecisiete dieciocho diecinueve "
         "veintiuno veintiún veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho "
         "veintinueve lápices")

vocabulary = [
    V("v-once", "once", "onze", "num.", "/ˈonθe/", ["s7"]),
    V("v-doce", "doce", "doze", "num.", "/ˈdoθe/", ["s7"], note="Não confunda com o doce do português: doce = 12."),
    V("v-trece", "trece", "treze", "num.", "/ˈtɾeθe/", ["s7"]),
    V("v-catorce", "catorce", "catorze", "num.", "/kaˈtoɾθe/", ["s7"]),
    V("v-quince", "quince", "quinze", "num.", "/ˈkinθe/", ["s7"]),
    V("v-veinte", "veinte", "vinte", "num.", "/ˈbejnte/", ["s8"]),
    V("v-ano", "el año", "o ano", "subst. m.", "/el ˈaɲo/", ["s2"],
      note="Com **ñ**: año. Sem o til, a palavra muda de sentido, e para algo bem constrangedor.",
      forms=["años"]),
    V("v-cuantos-anos", "¿Cuántos años tienes?", "Quantos anos você tem?", "expressão",
      "/ˈkwantos ˈaɲos ˈtjenes/", ["s1"],
      note="Expressão-armadilha: a idade se diz com **tener** ≠ ser (✗ Soy 26 años). "
           "Com usted: ¿Cuántos años tiene usted?", tags=EXPRESION),
    V("v-joven", "joven", "jovem", "adj.", "/ˈxoben/", ["s9"],
      note="Igual para homem e mulher. Plural com acento: jóvenes.", forms=["jóvenes"]),
    V("v-mayor", "mayor", "mais velho; idoso (com educação)", "adj.", "/maˈʝoɾ/", ["s10"],
      note="Una persona mayor é o jeito educado de dizer \"idosa\". Viejo pode soar grosseiro."),
    V("v-chico", "el chico, la chica", "o rapaz, a moça; o menino, a menina", "subst.",
      "/el ˈtʃiko, la ˈtʃika/", ["s11"],
      note="Na Espanha, chico e chica servem para crianças, jovens e até adultos jovens."),
    V("v-persona", "la persona", "a pessoa", "subst. f.", "/la peɾˈsona/", ["s10"],
      note="Sempre feminino, mesmo para homens: Javier es una persona muy simpática."),
]

grammar = [
    G("g1", "Números de 11 a 29", [
        TAB(["Número", "Em espanhol", "Número", "Em espanhol"], [
            ["11", "once", "21", "veintiuno"],
            ["12", "doce", "22", "veintidós"],
            ["13", "trece", "23", "veintitrés"],
            ["14", "catorce", "24", "veinticuatro"],
            ["15", "quince", "25", "veinticinco"],
            ["16", "dieciséis", "26", "veintiséis"],
            ["17", "diecisiete", "27", "veintisiete"],
            ["18", "dieciocho", "28", "veintiocho"],
            ["19", "diecinueve", "29", "veintinueve"],
        ]),
        TXT("E o 20 é **veinte**. De 16 a 19: **dieci** + unidade. De 21 a 29: **veinti** + unidade. Tudo numa palavra só. Levam acento: "
            "**dieciséis**, **veintidós**, **veintitrés** e **veintiséis**. Antes de substantivo masculino, "
            "**veintiuno** vira **veintiún**: **veintiún años**."),
        EX("s7"), EX("s8"),
        WARN("✗ veinte y seis → ✓ veintiséis.\n\n"
             "✗ diez y seis → ✓ dieciséis.\n\n"
             "Até 29, o número se escreve numa palavra só."),
        TIP("Pronúncia: **once**, **doce**, **trece**, **catorce** e **quince** têm o som /θ/ na Espanha (/s/ na "
            "América). E **doce** é 12, não o doce do português."),
    ], practice=["e1", "e2"], minutes=5),
    G("g2", "Tener e a idade", [
        TAB(["Pessoa", "tener"], [
            ["yo", "tengo"],
            ["tú", "tienes"],
            ["él, ella, usted", "tiene"],
            ["nosotros, nosotras", "tenemos"],
            ["vosotros, vosotras", "tenéis"],
            ["ellos, ellas, ustedes", "tienen"],
        ]),
        TXT("A idade se diz com **tener**, como em português: **Tengo veintiséis años.** Para perguntar: "
            "**¿Cuántos años tienes?** (tú), **¿Cuántos años tiene usted?** (usted), **¿Cuántos años tenéis?** "
            "(vosotros)."),
        EX("s1"), EX("s2"), EX("s3"), EX("s17"),
        WARN("✗ Soy veintiséis años. → ✓ Tengo veintiséis años.\n\n"
             "✗ Tengo veintiséis anos. → ✓ Tengo veintiséis años.\n\n"
             "Idade com **tener** e **años** sempre com ñ."),
        CULT("Perguntar a idade de um adulto que você acabou de conhecer pode soar indiscreto, como no Brasil. "
             "Para falar de idosos com educação, diga **una persona mayor**."),
    ], practice=["e3", "e4", "e5", "e6"], minutes=6),
    G("g3", "O plural", [
        TXT("O plural segue regras parecidas com as do português:"),
        TAB(["Termina em", "Regra", "Exemplo"], [
            ["vogal", "+ s", "el libro → los libros"],
            ["consoante", "+ es", "el papel → los papeles"],
            ["consoante", "+ es", "el ordenador → los ordenadores"],
            ["-z", "z → ces", "el lápiz → los lápices"],
        ]),
        EX("s13"), EX("s14"),
        TIP("No plural **lápices**, o **c** antes de **e** mantém o som /θ/ do z."),
    ], practice=["e7", "e8"], minutes=4),
]

sentences = [
    S("s1", "¿Cuántos años tienes?", "Quantos anos você tem?"),
    S("s2", "Tengo veintiséis años.", "Tenho vinte e seis anos."),
    S("s3", "Mateo tiene veintitrés años.", "Mateo tem vinte e três anos."),
    S("s4", "Lucía tiene veintinueve años.", "Lucía tem vinte e nove anos."),
    S("s5", "Thiago tiene veintiocho años.", "Thiago tem vinte e oito anos."),
    S("s7", "Once, doce, trece, catorce, quince.", "Onze, doze, treze, catorze, quinze."),
    S("s8", "Dieciséis, diecisiete, dieciocho, diecinueve, veinte.", "Dezesseis, dezessete, dezoito, dezenove, vinte."),
    S("s9", "¡Eres muy joven!", "Você é muito jovem!"),
    S("s10", "Carmen es una persona mayor.", "Carmen é uma pessoa idosa."),
    S("s11", "Es un chico de quince años.", "É um menino de quinze anos."),
    S("s13", "Tengo quince lápices.", "Tenho quinze lápis."),
    S("s14", "Tenemos dos ordenadores y tres móviles.", "Temos dois computadores e três celulares."),
    S("s15", "¿Cuántos libros tienes?", "Quantos livros você tem?"),
    S("s17", "¿Cuántos años tenéis?", "Quantos anos vocês têm?"),
    S("s18", "Las chicas tienen catorce años.", "As meninas têm catorze anos."),
]

situations = [
    SIT("d1", "No bar: quantos anos?",
        "No bar da esquina, a conversa chega à idade de cada um.",
        ["mateo", "julia", "lucia"], [
            L("d1-1", "mateo", "Júlia, ¿cuántos años tienes?", "Júlia, quantos anos você tem?"),
            L("d1-2", "julia", "Tengo veintiséis años. ¿Y tú?", "Tenho vinte e seis anos. E você?"),
            L("d1-3", "mateo", "Yo tengo veintitrés.", "Eu tenho vinte e três."),
            L("d1-4", "lucia", "¡Eres muy joven, Mateo!", "Você é muito jovem, Mateo!"),
            L("d1-5", "mateo", "¿Y tú, Lucía? ¿Cuántos años tienes?", "E você, Lucía? Quantos anos você tem?"),
            L("d1-6", "lucia", "Tengo veintinueve.", "Tenho vinte e nove."),
        ]),
    SIT("d2", "Os lápis da Júlia",
        "Em casa, Lucía se espanta com o material de desenho da Júlia.",
        ["lucia", "julia"], [
            L("d2-1", "lucia", "Júlia, ¿cuántos lápices tienes?", "Júlia, quantos lápis você tem?"),
            L("d2-2", "julia", "Tengo quince lápices. ¡Soy arquitecta!", "Tenho quinze lápis. Sou arquiteta!"),
            L("d2-3", "lucia", "¿Quince? ¿Y cuántos cuadernos tienes?", "Quinze? E quantos cadernos você tem?"),
            L("d2-4", "julia", "Tengo doce cuadernos y tres carpetas.", "Tenho doze cadernos e três pastas."),
            L("d2-5", "lucia", "¡Doce cuadernos!", "Doze cadernos!"),
            L("d2-6", "julia", "Sí, y dos ordenadores.", "Sim, e dois computadores."),
        ]),
]

exercises = [
    MC("e1", "vocabulary", "Qual é o número 14?", "14", ["catorce", "cuatorce", "catorze"], 0,
       "14 = catorce (sem u depois do c)."),
    MC("e2", "vocabulary", "Como se escreve 26?", "26", ["veintiséis", "veinte y seis", "veintiseis"], 0,
       "Uma palavra só e com acento: veintiséis."),
    FB("e3", "grammar", "Complete: \"Tenho vinte e seis anos.\"", "[[a]] veintiséis años.", {"a": ["Tengo"]}),
    FB("e4", "grammar", "Complete com o verbo tener.", "¿Cuántos años [[a]] tú?", {"a": ["tienes"]}),
    FB("e5", "grammar", "Complete com o verbo tener.", "Nosotros [[a]] dos ordenadores.", {"a": ["tenemos"]}),
    MC("e6", "grammar", "Escolha a frase certa: \"Tenho vinte e seis anos.\"", "Tenho vinte e seis anos.",
       ["Tengo veintiséis años.", "Soy veintiséis años.", "Tengo veintiséis anos."], 0,
       "Idade com tener, e años sempre com ñ."),
    MC("e7", "grammar", "Qual é o plural de lápiz?", "lápiz", ["lápices", "lápizes", "lápiz"], 0,
       "Termina em z: z vira ces."),
    MC("e8", "grammar", "Qual é o plural de papel?", "papel", ["papeles", "papels", "papéis"], 0,
       "Termina em consoante: + es."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s3", "choose_text",
        ["Mateo tiene veintitrés años.", "Mateo tiene veintiséis años.", "Mateo tiene trece años."], 0),
    LIS("e10", "Ouça e escreva a frase.", "s2", "dictation", accept=["Tengo veintiséis años."],
        explanation="Veintiséis com acento e años com ñ."),
    ORD("e11", "Monte a frase.", "s18"),
    MC("e12", "vocabulary", "Como falar com educação de uma senhora idosa?", "uma senhora idosa",
       ["una persona mayor", "una persona vieja"], 0, "Mayor é o jeito educado; vieja pode soar grosseiro."),
    LIS("e13", "Ouça e escolha a tradução.", "s17", "choose_translation",
        ["Quantos anos vocês têm?", "Quantos anos você tem?", "Quantos anos eles têm?"], 0),
]

LESSON = LESSON(
    "basico-t2-l3", "basico-t2", "Números 11–29, tener e a idade",
    "Conte até 29, diga a idade com tener e forme o plural dos substantivos.",
    ["Contar de 11 a 29", "Conjugar tener", "Perguntar e dizer a idade", "Formar o plural"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
