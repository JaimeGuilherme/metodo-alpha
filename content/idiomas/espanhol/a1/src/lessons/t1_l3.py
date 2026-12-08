from common import *

FORMS = "él ella cuál"

vocabulary = [
    V("v-cero", "cero", "zero", "num.", "/ˈθeɾo/", ["s1"],
      note="Na Espanha, o **c** antes de **e** e **i** soa /θ/ (como o th de *think*); na América, soa /s/."),
    V("v-uno", "uno", "um", "num.", "/ˈuno/", ["s1"]),
    V("v-dos", "dos", "dois", "num.", "/ˈdos/", ["s1"]),
    V("v-tres", "tres", "três", "num.", "/ˈtɾes/", ["s1"]),
    V("v-cuatro", "cuatro", "quatro", "num.", "/ˈkwatɾo/", ["s1"],
      note="O **o** final é **o** mesmo, não \"u\"."),
    V("v-cinco", "cinco", "cinco", "num.", "/ˈθinko/", ["s1"]),
    V("v-seis", "seis", "seis", "num.", "/ˈsejs/", ["s2"]),
    V("v-siete", "siete", "sete", "num.", "/ˈsjete/", ["s2"],
      note="Com ditongo **ie**: siete, não \"sete\"."),
    V("v-ocho", "ocho", "oito", "num.", "/ˈotʃo/", ["s2"],
      note="**ch** soa /tʃ/, como o \"tch\" de tchau."),
    V("v-nueve", "nueve", "nove", "num.", "/ˈnwebe/", ["s2"],
      note="Com ditongo **ue**: nueve, não \"nove\"."),
    V("v-diez", "diez", "dez", "num.", "/ˈdjeθ/", ["s2"]),
    V("v-numero-telefono", "el número de teléfono", "o número de telefone", "subst. m.",
      "/el ˈnumeɾo de teˈlefono/", ["s3"],
      note="Atenção à sílaba forte: te**LÉ**fo**no** (em português, tele**FO**ne). Também se diz só **el número**."),
]

grammar = [
    G("g1", "Números de 0 a 10", [
        TAB(["Número", "Em espanhol"], [
            ["0", "cero"], ["1", "uno"], ["2", "dos"], ["3", "tres"], ["4", "cuatro"], ["5", "cinco"],
            ["6", "seis"], ["7", "siete"], ["8", "ocho"], ["9", "nueve"], ["10", "diez"],
        ]),
        EX("s1"), EX("s2"),
        TIP("Pronúncia: **cero**, **cinco** e **diez** têm o som /θ/ na Espanha (língua entre os dentes, como o "
            "th de *think*). Na América, esse som é /s/. As duas pronúncias estão certas; escolha uma e use "
            "sempre a mesma. E lembre-se das vogais puras: **cuatro** e **ocho** terminam em **o**, não em \"u\"."),
        WARN("✗ sete, nove → ✓ siete, nueve.\n\n"
             "O espanhol tem ditongos onde o português não tem: s**ie**te, nu**e**ve."),
    ], practice=["e1", "e2", "e3", "e4"], minutes=5),
    G("g2", "Dar e pedir o telefone", [
        TXT("Para pedir o telefone: **¿Cuál es tu número de teléfono?** A resposta pode ser só o número, "
            "dígito por dígito."),
        EX("s3"), EX("s4"), EX("s11"),
        CULT("Na Espanha, os telefones têm **9 dígitos**. Os celulares começam com 6 ou 7, e os fixos de Madrid, "
             "com 91. Os números das lições são fictícios."),
    ], practice=["e5", "e11"], minutes=4),
    G("g3", "Él, ella e usted: es", [
        TAB(["Pessoa", "ser"], [
            ["yo (eu)", "soy"],
            ["tú (você)", "eres"],
            ["él (ele)", "es"],
            ["ella (ela)", "es"],
            ["usted (o senhor, a senhora)", "es"],
        ]),
        EX("s5"), EX("s6"), EX("s7"),
        TXT("Como o verbo já mostra a pessoa, o pronome costuma ficar de fora quando está claro de quem se fala: "
            "**Es Javier.** = \"É o Javier.\" O pronome aparece para apresentar ou contrastar: "
            "**Él es Javier y ella es Lucía.**"),
        EX("s8"), EX("s9"),
        WARN("✗ Ele es Mateo. → ✓ Él es Mateo.\n\n"
             "✗ Ela es Lucía. → ✓ Ella es Lucía.\n\n"
             "✗ El es Mateo. → ✓ Él es Mateo.\n\n"
             "**Él**, com acento, é o pronome \"ele\"; **el**, sem acento, é o artigo \"o\"."),
        TIP("O **ll** de **ella** soa /ʝ/, parecido com o \"i\" de \"iate\", e não como o lh do português."),
    ], practice=["e6", "e7", "e8", "e9"], minutes=5),
]

sentences = [
    S("s1", "Cero, uno, dos, tres, cuatro, cinco.", "Zero, um, dois, três, quatro, cinco."),
    S("s2", "Seis, siete, ocho, nueve, diez.", "Seis, sete, oito, nove, dez."),
    S("s3", "¿Cuál es tu número de teléfono?", "Qual é o seu número de telefone?"),
    S("s4", "Mi número de teléfono es 600 100 201.", "Meu número de telefone é 600 100 201.",
      tts="Mi número de teléfono es seis, cero, cero, uno, cero, cero, dos, cero, uno."),
    S("s5", "Él es Mateo.", "Ele é o Mateo."),
    S("s6", "Ella es Lucía.", "Ela é a Lucía."),
    S("s7", "Usted es Carmen Ruiz, ¿no?", "A senhora é a Carmen Ruiz, não é?", register="polite"),
    S("s8", "Es Javier.", "É o Javier."),
    S("s9", "Él es Javier y ella es Lucía.", "Ele é o Javier e ela é a Lucía."),
    S("s10", "Diez, nueve, ocho, siete, seis.", "Dez, nove, oito, sete, seis."),
    S("s11", "Mi número es 600 100 202.", "Meu número é 600 100 202.",
      tts="Mi número es seis, cero, cero, uno, cero, cero, dos, cero, dos."),
]

situations = [
    SIT("d1", "Trocando telefones",
        "Na cozinha do apartamento, Lucía e Júlia trocam os números de celular.",
        ["lucia", "julia"], [
            L("d1-1", "lucia", "Júlia, ¿cuál es tu número de teléfono?", "Júlia, qual é o seu número de telefone?"),
            L("d1-2", "julia", "Es 600 100 201.", "É 600 100 201.",
              tts="Es seis, cero, cero, uno, cero, cero, dos, cero, uno."),
            L("d1-3", "lucia", "¿600 100 201?", "600 100 201?",
              tts="¿Seis, cero, cero, uno, cero, cero, dos, cero, uno?"),
            L("d1-4", "julia", "Sí. ¿Y tu número?", "Isso. E o seu número?"),
            L("d1-5", "lucia", "Mi número es 600 100 202.", "Meu número é 600 100 202.",
              tts="Mi número es seis, cero, cero, uno, cero, cero, dos, cero, dos."),
            L("d1-6", "julia", "Gracias, Lucía.", "Obrigada, Lucía."),
        ]),
    SIT("d2", "Apresentações no bar",
        "No bar da esquina, Júlia apresenta Lucía a Mateo. Depois, doña Carmen entra no bar.",
        ["julia", "mateo", "lucia", "carmen"], [
            L("d2-1", "julia", "Mateo, ella es Lucía.", "Mateo, esta é a Lucía.", literal="Mateo, ela é a Lucía."),
            L("d2-2", "mateo", "¡Hola, Lucía! Encantado.", "Oi, Lucía! Prazer."),
            L("d2-3", "lucia", "Mucho gusto, Mateo.", "Muito prazer, Mateo."),
            L("d2-4", "mateo", "Buenas tardes. Usted es Carmen Ruiz, ¿no?", "Boa tarde. A senhora é a Carmen Ruiz, não é?"),
            L("d2-5", "carmen", "Sí, soy Carmen. ¿Y usted?", "Sim, sou a Carmen. E você?"),
            L("d2-6", "mateo", "Me llamo Mateo. Encantado.", "Eu me chamo Mateo. Prazer."),
        ]),
]

exercises = [
    MC("e1", "vocabulary", "Qual é o número 7?", "7", ["siete", "seis", "diez"], 0,
       "Siete = 7, com ditongo ie."),
    MC("e2", "vocabulary", "Como se diz 9?", "9", ["nueve", "nove", "diez"], 0, "Nueve = 9, com ditongo ue."),
    MC("e3", "vocabulary", "Como se diz 0?", "0", ["cero", "zero", "uno"], 0,
       "Cero, com c: na Espanha soa /θ/; na América, /s/."),
    FB("e4", "vocabulary", "Complete a sequência.", "Cinco, seis, [[a]], ocho.", {"a": ["siete"]}),
    LIS("e5", "Ouça e escreva o número de telefone, só com algarismos.", "s4", "dictation",
        accept=["600 100 201", "600100201"]),
    LIS("e6", "Ouça e escolha o que foi dito.", "s6", "choose_text",
        ["Ella es Lucía.", "Él es Mateo.", "Usted es Lucía."], 0),
    MC("e7", "grammar", "Escolha a frase certa: \"Ele é o Mateo.\"", "Ele é o Mateo.",
       ["Él es Mateo.", "Ele es Mateo.", "El es Mateo."], 0,
       "Ele = él, com acento. Sem acento, el é o artigo \"o\"."),
    FB("e8", "grammar", "Complete com o pronome: \"Ela é a Lucía.\"", "[[a]] es Lucía.", {"a": ["Ella"]},
       "Ela = ella, com ll."),
    FB("e9", "grammar", "Complete com o pronome: \"Ele é o Javier.\"", "[[a]] es Javier.", {"a": ["Él"]},
       "Ele = él, com acento."),
    MC("e10", "phonetic", "Qual é a sílaba forte de teléfono?", "teléfono",
       ["te-LÉ-fo-no", "te-le-FO-no", "TE-le-fo-no"], 0,
       "O acento gráfico mostra: te-LÉ-fo-no. Em português, a sílaba forte é outra (tele-FO-ne)."),
    ORD("e11", "Monte a pergunta.", "s3"),
    LIS("e12", "Ouça e escolha o que foi dito.", "s10", "choose_text",
        ["Diez, nueve, ocho, siete, seis.", "Diez, nueve, ocho, cinco, seis.", "Dos, nueve, ocho, siete, seis."], 0),
    LIS("e13", "Ouça e escolha a tradução.", "s9", "choose_translation",
        ["Ele é o Javier e ela é a Lucía.", "Ela é a Lucía e ele é o Mateo.", "Eu sou o Javier e você é a Lucía."], 0),
]

LESSON = LESSON(
    "basico-t1-l3", "basico-t1", "Números 0–10, telefone e él/ella",
    "Conte de 0 a 10, dê e peça o telefone e fale de outras pessoas com él, ella e usted.",
    ["Contar de 0 a 10", "Dar e pedir o número de telefone", "Usar él, ella e usted com es"],
    25, 50, vocabulary, grammar, sentences, situations, exercises)
