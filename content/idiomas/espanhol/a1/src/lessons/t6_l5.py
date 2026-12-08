from common import *

FORMS = ""

vocabulary = [
    V("v-menu-del-dia", "el menú del día", "o prato feito do dia (menu executivo)", "subst. m.", "/el meˈnu del ˈdia/",
      ["s1"], note="Primeiro prato, segundo prato, sobremesa ou café, pão e bebida, por um preço fixo. Só no almoço, "
                  "de segunda a sexta."),
    V("v-plato", "el plato", "o prato", "subst. m.", "/el ˈplato/", ["s4"],
      note="De primero (primer plato), de segundo (segundo plato)."),
    V("v-postre", "el postre", "a sobremesa (o doce)", "subst. m.", "/el ˈpostɾe/", ["s3"]),
    V("v-sobremesa", "la sobremesa", "a conversa à mesa depois de comer", "subst. f.", "/la sobɾeˈmesa/", ["s7"],
      note="La sobremesa é ficar conversando à mesa depois de comer ≠ sobremesa (o doce), que em espanhol é el postre.",
      tags=FALSO_AMIGO),
    V("v-propina", "la propina", "a gorjeta", "subst. f.", "/la pɾoˈpina/", ["s11"],
      note="La propina é a gorjeta ≠ propina (suborno), que em espanhol é el soborno.", tags=FALSO_AMIGO),
    V("v-invitar", "invitar", "convidar; pagar para alguém", "verbo", "/inbiˈtaɾ/", ["s5"],
      note="Regular. Hoy invito yo = hoje é por minha conta. Te invito a un café = eu te pago um café."),
    V("v-dejar", "dejar", "deixar", "verbo", "/deˈxaɾ/", ["s8"], note="Regular: dejo, dejas, deja…"),
    V("v-pagar", "pagar", "pagar", "verbo", "/paˈɡaɾ/", ["s9"], note="Regular: pago, pagas, paga…"),
]

grammar = [
    G("g1", "Pedir o menú del día", [
        TXT("O menú del día se pede em etapas: **de primero**, **de segundo** e **de postre**. Para saber as opções: "
            "**¿Qué hay de primero?**, **¿Qué hay de postre?** Para pedir: **Para mí, …** ou **Yo prefiero…**. E para "
            "pagar por todos: **Hoy invito yo** ou **Te invito**."),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s5"), EX("s6"),
        WARN("✗ ¿Qué hay de sobremesa? → ✓ ¿Qué hay de postre?\n\n"
             "La sobremesa não se come: é a conversa depois de comer.\n\n"
             "✗ Dejo una propina grande para el policía. A propina é só gorjeta; suborno é el soborno."),
        TIP("Pronúncia: **menú** com a força no ú e sem nasal: /meˈnu/. Em **postre**, o s fica surdo e o r é simples."),
    ], practice=["e1", "e4", "e5", "e7"], minutes=5),
    G("g2", "Pagar, deixar gorjeta e a sobremesa", [
        TXT("Junte tudo o que você viu no Tópico: preços (**El menú cuesta 12 €**), pronomes (**¿La cuenta? La pago "
            "yo.**) e os falsos amigos da mesa: **la sobremesa** (a conversa) e **la propina** (a gorjeta)."),
        EX("s7"), EX("s8"), EX("s9"), EX("s10"), EX("s11"),
        CULT("Na Espanha, o menú del día é uma instituição: um almoço completo por um preço fixo, de segunda a sexta. A "
             "gorjeta não é obrigatória nem vem na conta; deixar uns trocados (un euro, dos euros) já é gentileza. E a "
             "**sobremesa** pode durar mais que o almoço."),
    ], practice=["e2", "e3", "e6"], minutes=4),
]

sentences = [
    S("s1", "El menú del día cuesta 12 €.", "O menu do dia custa 12 €.", tts="El menú del día cuesta doce euros."),
    S("s2", "De primero, verdura; de segundo, pollo.", "De primeiro prato, verdura; de segundo, frango."),
    S("s3", "¿Qué hay de postre?", "O que tem de sobremesa?"),
    S("s4", "El segundo plato es pescado.", "O segundo prato é peixe."),
    S("s5", "Hoy invito yo.", "Hoje é por minha conta."),
    S("s6", "Te invito a un café.", "Eu te pago um café."),
    S("s7", "En la sobremesa hablamos mucho.", "Na conversa depois do almoço, a gente fala muito."),
    S("s8", "¿Dejamos propina?", "Deixamos gorjeta?"),
    S("s9", "Hoy pago yo.", "Hoje eu pago."),
    S("s10", "¿La cuenta? La pago yo.", "A conta? Eu pago."),
    S("s11", "Dejo un euro de propina.", "Deixo um euro de gorjeta."),
]

situations = [
    SIT("d1", "O menú del día com o Javier",
        "Segunda, 26 de outubro, duas da tarde. O Javier conhece o Thiago hoje e convida os dois amigos para o menú del día "
        "num restaurante perto do escritório.",
        ["javier", "julia", "thiago"], [
            L("d1-1", "javier", "Hoy invito yo. El menú del día cuesta 12 €.", "Hoje é por minha conta. O menu do dia custa 12 €.",
              tts="Hoy invito yo. El menú del día cuesta doce euros."),
            L("d1-2", "julia", "¡Gracias, Javier! ¿Qué hay de primero?", "Obrigada, Javier! O que tem de primeiro prato?"),
            L("d1-3", "javier", "Hay verdura o huevos con patatas.", "Tem verdura ou ovos com batatas."),
            L("d1-4", "thiago", "Para mí, verdura. ¿Y de segundo?", "Para mim, verdura. E de segundo?"),
            L("d1-5", "javier", "De segundo, pollo o pescado.", "De segundo, frango ou peixe."),
            L("d1-6", "julia", "Yo prefiero el pescado.", "Eu prefiro o peixe."),
            L("d1-7", "thiago", "Y yo, el pollo. ¿Qué hay de postre?", "E eu, o frango. O que tem de sobremesa?",
              note="O Thiago quase disse ✗ ¿Qué hay de sobremesa? O doce é el postre; la sobremesa é a conversa depois de comer."),
            L("d1-8", "javier", "De postre, fruta o café.", "De sobremesa, fruta ou café."),
            L("d1-9", "julia", "Para mí, café.", "Para mim, café."),
            L("d1-10", "thiago", "Y fruta para mí.", "E fruta para mim."),
            L("d1-11", "javier", "¿Y para beber? ¿Vino o agua?", "E para beber? Vinho ou água?"),
            L("d1-12", "julia", "Agua, por favor. Esta tarde trabajamos.", "Água, por favor. À tarde a gente trabalha."),
            L("d1-13", "javier", "Muy bien. Una botella de agua para todos.", "Muito bem. Uma garrafa de água para todos."),
        ], minutes=4),
    SIT("d2", "Texto: o almoço de segunda",
        "À noite, a Júlia escreve no diário dela sobre o almoço de segunda com o Javier e o Thiago.",
        ["julia"], [
            L("d2-1", "julia", "Normalmente como el menú del día con Javier.", "Normalmente eu almoço o menu do dia com o Javier."),
            L("d2-2", "julia", "Hoy Thiago come con nosotros.", "Hoje o Thiago almoça com a gente."),
            L("d2-3", "julia", "Después de comer, hablamos mucho: es la sobremesa.",
              "Depois de comer, a gente conversa muito: é a sobremesa espanhola."),
            L("d2-4", "julia", "Javier paga la cuenta y deja un euro de propina.",
              "O Javier paga a conta e deixa um euro de gorjeta."),
            L("d2-5", "julia", "En España la propina es pequeña.", "Na Espanha a gorjeta é pequena."),
            L("d2-6", "julia", "¡Gracias por la comida, Javier!", "Obrigada pelo almoço, Javier!"),
        ], minutes=2),
]

PASSAGE = ("Normalmente como el menú del día con Javier. Hoy Thiago come con nosotros. Después de comer, hablamos "
           "mucho: es la sobremesa. Javier paga la cuenta y deja un euro de propina.")

exercises = [
    MC("e1", "vocabulary", "Você quer saber qual é o doce do menu. O que pergunta?", "O que tem de sobremesa?",
       ["¿Qué hay de postre?", "¿Qué hay de sobremesa?", "¿Qué hay de propina?"], 0,
       "O doce é el postre. La sobremesa é a conversa depois de comer."),
    MC("e2", "vocabulary", "Falso amigo: na Espanha, la sobremesa é…", "la sobremesa",
       ["a conversa à mesa depois de comer", "o doce depois da refeição", "a toalha de mesa"], 0),
    MC("e3", "vocabulary", "Falso amigo: la propina é…", "la propina", ["a gorjeta", "o suborno", "a conta"], 0,
       "Suborno é el soborno."),
    FB("e4", "vocabulary", "Complete: \"Hoje é por minha conta.\"", "Hoy [[a]] yo.", {"a": ["invito"]}),
    FB("e5", "vocabulary", "Complete com o doce do fim da refeição.", "De [[a]], fruta o café.", {"a": ["postre"]}),
    MC("e6", "grammar", "Qual pronome completa?", "¿Y la cuenta? ___ pago yo.", ["La", "Lo", "Le"], 0,
       "Cuenta é feminino singular: la."),
    MC("e7", "vocabulary", "Como se lê 12 €?", "12 €", ["doce euros", "doce euro", "dos euros"], 0),
    MC("e8", "reading", "Leia o texto da Júlia. Quem paga a conta?", "Quem paga a conta?",
       ["O Javier", "A Júlia", "O Thiago"], 0, passage=PASSAGE),
    MC("e9", "reading", "Leia de novo. O que é la sobremesa no texto?", "O que é la sobremesa?",
       ["Conversar depois de comer", "Comer fruta", "Pagar a conta"], 0, passage=PASSAGE),
    LIS("e10", "Ouça e escolha o que foi dito.", "s3", "choose_text",
        ["¿Qué hay de postre?", "¿Qué hay de primero?", "¿Qué hay de segundo?"], 0),
    LIS("e11", "Ouça e escolha a tradução.", "s5", "choose_translation",
        ["Hoje é por minha conta.", "Hoje você paga.", "Hoje eu almoço em casa."], 0),
    ORD("e12", "Monte a frase.", "s11"),
    LIS("e13", "Ouça e escreva a frase.", "s9", "dictation", accept=["Hoy pago yo."]),
]

LESSON = LESSON(
    "basico-t6-l5", "basico-t6", "Integração: o menú del día",
    "O menú del día com o Javier: pedir em etapas, convidar, pagar, a sobremesa e a propina.",
    ["Pedir o menú del día em etapas (de primero, de segundo, de postre)", "Convidar e pagar a conta",
     "Usar os falsos amigos sobremesa e propina", "Ler um texto curto sobre um almoço"],
    30, 60, vocabulary, grammar, sentences, situations, exercises)
