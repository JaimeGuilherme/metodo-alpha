from common import *

FORMS = "poco cuánto cuánta cuántas tomo tomas toma tomamos tomáis toman pez peces"

vocabulary = [
    V("v-pan", "el pan", "o pão", "subst. m.", "/el ˈpan/", ["s1"],
      note="Pan rima com a vogal pura: /pan/, sem nasal como em pão."),
    V("v-agua", "el agua", "a água", "subst. f.", "/el ˈaɡwa/", ["s2"],
      note="Feminina, mas com el no singular (porque começa com a tônica): el agua, mucha agua, las aguas."),
    V("v-leche", "la leche", "o leite", "subst. f.", "/la ˈletʃe/", ["s8"],
      note="Feminina em espanhol: la leche (heterogenérico). Café con leche = café com leite."),
    V("v-cafe", "el café", "o café", "subst. m.", "/el kaˈfe/", ["s3"]),
    V("v-te", "el té", "o chá", "subst. m.", "/el ˈte/", ["s4"],
      note="Com acento: té (bebida) × te (pronome: te llamas)."),
    V("v-zumo", "el zumo", "o suco", "subst. m.", "/el ˈθumo/", ["s11"],
      note="Na Espanha, el zumo; na América, el jugo."),
    V("v-carne", "la carne", "a carne", "subst. f.", "/la ˈkaɾne/", ["s6"]),
    V("v-pollo", "el pollo", "o frango", "subst. m.", "/el ˈpoʝo/", ["s5"],
      note="Pollo é frango (o animal e a carne). O ll soa /ʝ/: po-llo."),
    V("v-pescado", "el pescado", "o peixe (para comer)", "subst. m.", "/el pesˈkado/", ["s10"],
      note="O peixe no prato é el pescado; o peixe vivo, na água, é el pez (plural: los peces)."),
    V("v-huevo", "el huevo", "o ovo", "subst. m.", "/el ˈwebo/", ["s7"],
      note="O h é mudo, e hue soa /we/: /ˈwebo/."),
    V("v-queso", "el queso", "o queijo", "subst. m.", "/el ˈkeso/", ["s12"]),
    V("v-jamon", "el jamón", "o presunto", "subst. m.", "/el xaˈmon/", ["s13"],
      note="O presunto é el jamón ≠ presunto em espanhol, que quer dizer suposto (el presunto ladrón). "
           "El jamón serrano é o curado, o mais famoso da Espanha.",
      tags=FALSO_AMIGO),
]

grammar = [
    G("g1", "Contável × incontável", [
        TXT("Coisas que se contam vão com número e plural: **un huevo, dos huevos, muchos huevos**. Coisas que não se "
            "contam (líquidos, massas) ficam no singular e sem número: **pan, leche, agua, carne**. Para a quantidade, "
            "use **mucho, mucha, muchos, muchas** (concordando com o substantivo) ou **un poco de**."),
        TAB(["Substantivo", "Quantidade", "Pergunta"], [
            ["el pan (masc.)", "mucho pan, un poco de pan", "¿Cuánto pan?"],
            ["la leche (fem.)", "mucha leche", "¿Cuánta leche?"],
            ["el agua (fem.)", "mucha agua", "¿Cuánta agua?"],
            ["los huevos (masc. pl.)", "muchos huevos", "¿Cuántos huevos?"],
            ["las fotos (fem. pl.)", "muchas fotos", "¿Cuántas fotos?"],
        ]),
        EX("s2"), EX("s7"), EX("s8"), EX("s9"), EX("s14"),
        WARN("✗ Bebo mucho agua. → ✓ Bebo mucha agua.\n\n"
             "✗ ¿Cuántos pan hay? → ✓ ¿Cuánto pan hay?\n\n"
             "✗ Un poco pan. → ✓ Un poco de pan."),
        TIP("Pronúncia: em espanhol as vogais nunca ficam nasais. **Pan** é /pan/, sem o \"ão\" de pão; **jamón** termina "
            "num n limpo, sem nasalizar o o."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Heterogenéricos e el agua", [
        TXT("Algumas palavras mudam de gênero do português para o espanhol. Na comida, a mais importante é **la leche** "
            "(o leite). Outras do mesmo tipo: la sal (o sal), la miel (o mel), el color (a cor). E **el agua** é feminina, "
            "mas leva **el** no singular porque começa com a tônica: el agua, mas mucha agua e las aguas."),
        EX("s8"), EX("s15"),
        WARN("✗ El leche está en la nevera. → ✓ La leche está en la nevera.\n\n"
             "✗ La agua. → ✓ El agua (e mucha agua)."),
        TXT("No bar e em casa, beber e comer também se dizem com **tomar**, regular: tomo, tomas, toma, tomamos, tomáis, "
            "toman. **¿Tomas café con leche?**"),
        EX("s3"), EX("s4"),
    ], practice=["e4", "e5", "e8"], minutes=4),
    G("g3", "Pescado × pez e o jamón", [
        TXT("O peixe que se come é **el pescado**; o peixe vivo, que nada, é **el pez** (los peces). E o presunto da "
            "Espanha é **el jamón**: presunto em espanhol quer dizer suposto."),
        EX("s10"), EX("s16"), EX("s13"),
        WARN("✗ Como pez los viernes. → ✓ Como pescado los viernes.\n\n"
             "✗ Un bocadillo de presunto. → ✓ Un bocadillo de jamón."),
        CULT("O café da manhã espanhol é pequeno: **café con leche** e uma torrada (con tomate, com azeite, ou com "
             "jamón). A comida forte é o almoço, por volta das duas. Na América, o suco é **jugo**."),
    ], practice=["e6", "e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "Desayuno pan con jamón.", "Tomo café da manhã com pão e presunto."),
    S("s2", "Bebo mucha agua.", "Bebo muita água."),
    S("s3", "¿Tomas café con leche?", "Você toma café com leite?"),
    S("s4", "Lucía toma té por la tarde.", "A Lucía toma chá à tarde."),
    S("s5", "Los domingos comemos pollo en casa.", "Aos domingos comemos frango em casa."),
    S("s6", "No como carne.", "Não como carne."),
    S("s7", "¿Cuántos huevos hay en la nevera?", "Quantos ovos tem na geladeira?"),
    S("s8", "Hay mucha leche en la nevera.", "Tem muito leite na geladeira."),
    S("s9", "¿Cuánto pan hay?", "Quanto pão tem?"),
    S("s10", "Prefiero el pescado.", "Prefiro o peixe."),
    S("s11", "Thiago bebe zumo por la mañana.", "O Thiago bebe suco de manhã."),
    S("s12", "Comemos pan con queso.", "Comemos pão com queijo."),
    S("s13", "El jamón de Javier es de Toledo.", "O presunto do Javier é de Toledo."),
    S("s14", "¿Quieres un poco de agua?", "Quer um pouco de água?"),
    S("s15", "La leche está en la nevera.", "O leite está na geladeira."),
    S("s16", "Diego y Lucas tienen un pez.", "O Diego e o Lucas têm um peixe."),
]

situations = [
    SIT("d1", "Café da manhã espanhol",
        "Domingo, 18 de outubro, de manhã. O Thiago e a Lucía tomam o café da manhã na cozinha.",
        ["lucia", "thiago"], [
            L("d1-1", "lucia", "Thiago, ¿qué desayunas?", "Thiago, o que você toma no café da manhã?"),
            L("d1-2", "thiago", "Café con leche y pan con queso. ¿Y tú?", "Café com leite e pão com queijo. E você?"),
            L("d1-3", "lucia", "Yo tomo té y pan con jamón.", "Eu tomo chá e pão com presunto."),
            L("d1-4", "thiago", "¿Jamón? ¿Por la mañana?", "Presunto? De manhã?",
              note="O Thiago quase disse ✗ ¿Presunto? Em espanhol, presunto quer dizer suposto; o presunto é el jamón."),
            L("d1-5", "lucia", "Sí, en España desayunamos jamón. ¿Quieres un poco?", "É, na Espanha a gente come presunto no café da manhã. Quer um pouco?"),
            L("d1-6", "thiago", "Sí, gracias. ¿Hay leche?", "Quero, obrigado. Tem leite?"),
            L("d1-7", "lucia", "Sí, hay mucha leche en la nevera.", "Tem, tem muito leite na geladeira.",
              note="La leche é feminina: mucha leche."),
            L("d1-8", "thiago", "¿Y huevos?", "E ovos?"),
            L("d1-9", "lucia", "No, no hay huevos.", "Não, não tem ovos."),
        ], minutes=3),
    SIT("d2", "Carne ou peixe?",
        "Segunda, 19 de outubro, duas da tarde. A Júlia e o Javier vão almoçar perto do escritório.",
        ["javier", "julia"], [
            L("d2-1", "javier", "Júlia, ¿comes carne?", "Júlia, você come carne?"),
            L("d2-2", "julia", "Sí, como carne y pescado.", "Como, como carne e peixe."),
            L("d2-3", "javier", "Hoy en el restaurante hay pescado.", "Hoje no restaurante tem peixe."),
            L("d2-4", "julia", "¡Muy bien! Prefiero el pescado.", "Ótimo! Prefiro o peixe."),
            L("d2-5", "javier", "Yo no como pescado. Prefiero el pollo.", "Eu não como peixe. Prefiro o frango."),
            L("d2-6", "julia", "¿Y qué bebes?", "E o que você bebe?"),
            L("d2-7", "javier", "Agua. Siempre bebo mucha agua.", "Água. Sempre bebo muita água."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa?", "Bebo ___ agua.", ["mucha", "mucho", "muchas"], 0,
       "El agua é feminina: mucha agua."),
    MC("e2", "grammar", "Qual forma completa?", "¿___ huevos hay en la nevera?", ["Cuántos", "Cuánto", "Cuántas"], 0,
       "Huevos é masculino plural: cuántos."),
    FB("e3", "grammar", "Complete com mucho na forma certa: \"Tem muito leite na geladeira.\"",
       "Hay [[a]] leche en la nevera.", {"a": ["mucha"]}),
    MC("e4", "grammar", "Escolha a frase certa: \"O leite está na geladeira.\"", "O leite está na geladeira.",
       ["La leche está en la nevera.", "El leche está en la nevera.", "El leite está en la nevera."], 0,
       "Leche é feminina em espanhol: la leche."),
    MC("e5", "grammar", "Escolha a frase certa: \"Bebo muita água.\"", "Bebo muita água.",
       ["Bebo mucha agua.", "Bebo mucho agua.", "Bebo mucha água."], 0,
       "El agua é feminina (com el só no singular): mucha agua."),
    MC("e6", "vocabulary", "Falso amigo: como se diz presunto (o frio) em espanhol?", "presunto (o frio)",
       ["el jamón", "el presunto", "el queso"], 0, "Presunto em espanhol é suposto. O presunto é el jamón."),
    MC("e7", "vocabulary", "No restaurante, o peixe do prato é…", "Prefiero el ___.", ["pescado", "pez", "peces"], 0,
       "Pez é o peixe vivo; para comer, pescado."),
    FB("e8", "vocabulary", "Complete: \"Você toma café com leite?\"", "¿Tomas café con [[a]]?", {"a": ["leche"]}),
    LIS("e9", "Ouça e escolha o que foi dito.", "s3", "choose_text",
        ["¿Tomas café con leche?", "¿Tomas té con leche?", "¿Tomas café con queso?"], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s8", "choose_translation",
        ["Tem muito leite na geladeira.", "Não tem leite na geladeira.", "Tem muita água na geladeira."], 0),
    ORD("e11", "Monte a pergunta.", "s7"),
    LIS("e12", "Ouça e escreva a frase.", "s6", "dictation", accept=["No como carne."]),
    MC("e13", "vocabulary", "Como se diz suco na Espanha?", "suco", ["el zumo", "el jugo", "el suco"], 0,
       "Na Espanha, el zumo; el jugo é da América."),
]

LESSON = LESSON(
    "basico-t6-l1", "basico-t6", "Comida e bebida",
    "Comida e bebida do dia a dia, contável × incontável, heterogenéricos como la leche e o falso amigo jamón.",
    ["Nomear comida e bebida do dia a dia", "Usar mucho/mucha e cuánto/cuántos com o substantivo certo",
     "Evitar os heterogenéricos (la leche, el agua)", "Diferenciar pescado e pez"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
