from common import *

FORMS = "lo medio"

vocabulary = [
    V("v-mercado", "el mercado", "o mercado (a feira coberta)", "subst. m.", "/el meɾˈkado/", ["s14"],
      note="O mercado de bairro: bancas de fruta, carne, peixe e queijo sob o mesmo teto."),
    V("v-kilo", "el kilo", "o quilo", "subst. m.", "/el ˈkilo/", ["s1"], note="Un kilo de…, medio kilo de…"),
    V("v-botella", "la botella", "a garrafa", "subst. f.", "/la boˈteʝa/", ["s3"],
      note="Garrafa é la botella; garrafa em espanhol é um garrafão grande."),
    V("v-lata", "la lata", "a lata", "subst. f.", "/la ˈlata/", ["s4"]),
    V("v-paquete", "el paquete", "o pacote", "subst. m.", "/el paˈkete/", ["s5"]),
    V("v-fruta", "la fruta", "a fruta", "subst. f.", "/la ˈfɾuta/", ["s6"],
      note="No singular, para falar de fruta em geral: Como mucha fruta."),
    V("v-verdura", "la verdura", "a verdura; os legumes", "subst. f.", "/la beɾˈduɾa/", ["s12"]),
    V("v-manzana", "la manzana", "a maçã", "subst. f.", "/la manˈθana/", ["s2"]),
    V("v-naranja", "la naranja", "a laranja", "subst. f.", "/la naˈɾanxa/", ["s8"]),
    V("v-tomate", "el tomate", "o tomate", "subst. m.", "/el toˈmate/", ["s1"]),
    V("v-patata", "la patata", "a batata", "subst. f.", "/la paˈtata/", ["s13"],
      note="Na Espanha, la patata; na América, la papa."),
    V("v-comprar", "comprar", "comprar", "verbo", "/komˈpɾaɾ/", ["s6"], note="Regular: compro, compras, compra…"),
]

grammar = [
    G("g1", "Quantidades", [
        TXT("A quantidade vem com **de** antes do produto: **un kilo de tomates**, **medio kilo de manzanas**, **una "
            "botella de agua**, **una lata de tomate**, **un paquete de café**. Medio não leva un: medio kilo."),
        PAT("quantidade + de + produto", ("un kilo", "quantidade"), ("de", None), ("tomates", "produto")),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s5"),
        WARN("✗ Un kilo tomates. → ✓ Un kilo de tomates.\n\n"
             "✗ Un medio kilo. → ✓ Medio kilo.\n\n"
             "✗ Una garrafa de agua. → ✓ Una botella de agua."),
        TIP("Pronúncia: **manzana** e **naranja** sem nasal: man-za-na /manˈθana/, na-ran-ja /naˈɾanxa/, com o j forte."),
    ], practice=["e1", "e2", "e8"], minutes=5),
    G("g2", "Lo, la, los, las: o objeto direto", [
        TXT("Para não repetir a coisa, use o pronome de objeto direto. Ele concorda com o substantivo:"),
        TAB(["Substantivo", "Pronome", "Exemplo"], [
            ["el queso (masc.)", "lo", "Lo compro yo."],
            ["la fruta (fem.)", "la", "La compro yo."],
            ["los tomates (masc. pl.)", "los", "Los compro en el mercado."],
            ["las naranjas (fem. pl.)", "las", "Las tengo en casa."],
        ]),
        TXT("O pronome vem **antes do verbo conjugado** (lo compro, no lo como) ou **colado ao infinitivo**, sem hífen "
            "(puedo comprarlo). Com pessoas, o espanhol usa os mesmos pronomes: la llamo (a Lucía)."),
        EX("s6"), EX("s7"), EX("s9"), EX("s10"), EX("d2-4"),
        WARN("✗ Sí, compro ellas. → ✓ Sí, las compro.\n\n"
             "✗ Compro lo. → ✓ Lo compro.\n\n"
             "✗ Puedo comprar-lo. → ✓ Puedo comprarlo.\n\n"
             "✗ ¿El queso? La compro. → ✓ ¿El queso? Lo compro (queso é masculino)."),
    ], practice=["e3", "e4", "e5", "e6"], minutes=6),
    G("g3", "Muy caro, cuesta mucho", [
        TXT("Antes de adjetivo, **muy**: muy caro, muy baratas. **Mucho** fica depois do verbo (cuesta mucho) ou antes "
            "de substantivo, concordando (mucha fruta)."),
        EX("s11"), EX("s12"), EX("s15"),
        WARN("✗ Las naranjas son mucho baratas. → ✓ Las naranjas son muy baratas.\n\n"
             "✗ Es mucho caro. → ✓ Es muy caro."),
        CULT("Lavapiés tem um mercado coberto de bairro, com bancas de fruta, verdura, peixe e queijo. Nas bancas, a "
             "fruta se compra por kilo e se pede a vez: **¿Quién es el último?** (quem é o último da fila?)."),
    ], practice=["e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "Compro un kilo de tomates.", "Compro um quilo de tomates."),
    S("s2", "Quería medio kilo de manzanas.", "Queria meio quilo de maçãs."),
    S("s3", "Una botella de agua, por favor.", "Uma garrafa de água, por favor."),
    S("s4", "Hay una lata de tomate en la nevera.", "Tem uma lata de tomate na geladeira."),
    S("s5", "Un paquete de café cuesta 3 €.", "Um pacote de café custa 3 €.", tts="Un paquete de café cuesta tres euros."),
    S("s6", "¿Y la fruta? La compro yo.", "E a fruta? Eu compro."),
    S("s7", "¿Los tomates? Los compro en el mercado.", "Os tomates? Compro no mercado."),
    S("s8", "¿Tienes las naranjas? Sí, las tengo.", "Você está com as laranjas? Sim, estou com elas."),
    S("s9", "El pescado no lo como.", "Peixe eu não como."),
    S("s10", "¿El pan? Puedo comprarlo yo.", "O pão? Eu posso comprar."),
    S("s11", "Las naranjas son muy baratas.", "As laranjas são muito baratas."),
    S("s12", "La verdura cuesta mucho.", "A verdura custa caro."),
    S("s13", "Las patatas están en la cocina.", "As batatas estão na cozinha."),
    S("s14", "El mercado abre a las nueve.", "O mercado abre às nove."),
    S("s15", "Como mucha fruta.", "Como muita fruta."),
]

situations = [
    SIT("d1", "Sábado no mercado",
        "Sábado, 24 de outubro, dez da manhã. A Júlia e o Thiago fazem as compras da semana no mercado do bairro.",
        ["julia", "thiago"], [
            L("d1-1", "julia", "¿Qué compramos hoy?", "O que a gente compra hoje?"),
            L("d1-2", "thiago", "Fruta, verdura y un paquete de café.", "Fruta, verdura e um pacote de café."),
            L("d1-3", "julia", "¿Y las manzanas? ¿Las compras tú?", "E as maçãs? Você compra?"),
            L("d1-4", "thiago", "Sí, las compro yo. ¿Cuánto cuestan?", "Sim, eu compro. Quanto custam?",
              note="O Thiago quase disse ✗ Sí, compro ellas. O objeto direto é las, antes do verbo."),
            L("d1-5", "julia", "Cuestan 2 € el kilo.", "Custam 2 € o quilo.", tts="Cuestan dos euros el kilo."),
            L("d1-6", "thiago", "Un kilo de manzanas, por favor.", "Um quilo de maçãs, por favor."),
            L("d1-7", "julia", "Y yo compro las naranjas. Son muy baratas.", "E eu compro as laranjas. São muito baratas."),
            L("d1-8", "thiago", "¿Y el agua?", "E a água?"),
            L("d1-9", "julia", "El agua la compramos en el supermercado.", "A água a gente compra no supermercado.",
              note="El agua é feminina: la compramos."),
            L("d1-10", "thiago", "¿Y las patatas?", "E as batatas?"),
            L("d1-11", "julia", "Las tenemos en casa.", "A gente tem em casa."),
        ], minutes=3),
    SIT("d2", "Guardando as compras",
        "Meio-dia, em casa. A Lucía ajuda o Thiago a guardar as compras.",
        ["lucia", "thiago"], [
            L("d2-1", "lucia", "Thiago, ¿dónde está el queso?", "Thiago, onde está o queijo?"),
            L("d2-2", "thiago", "Lo tengo yo. Está en la mochila.", "Está comigo. Está na mochila."),
            L("d2-3", "lucia", "¿Y los tomates?", "E os tomates?"),
            L("d2-4", "thiago", "Los pongo en la nevera.", "Ponho na geladeira."),
            L("d2-5", "lucia", "¿Cuánto es?", "Quanto deu?"),
            L("d2-6", "thiago", "Son 18 €.", "Deu 18 €.", tts="Son dieciocho euros."),
            L("d2-7", "lucia", "¡Es muy barato!", "É muito barato!"),
        ], minutes=2),
]

exercises = [
    FB("e1", "grammar", "Complete com a preposição da quantidade.", "Compro un kilo [[a]] tomates.", {"a": ["de"]}),
    MC("e2", "vocabulary", "Como se diz meio quilo de maçãs?", "meio quilo de maçãs",
       ["medio kilo de manzanas", "medio kilo manzanas", "un medio kilo de manzanas"], 0),
    MC("e3", "grammar", "Qual pronome completa?", "¿Y la fruta? ___ compro yo.", ["La", "Lo", "Ella"], 0,
       "Fruta é feminino singular: la."),
    MC("e4", "grammar", "Qual pronome completa?", "¿Los tomates? ___ compro en el mercado.", ["Los", "Las", "Lo"], 0,
       "Tomates é masculino plural: los."),
    MC("e5", "grammar", "Escolha a frase certa: \"As laranjas? Estou com elas.\"", "As laranjas? Estou com elas.",
       ["¿Las naranjas? Las tengo.", "¿Las naranjas? Tengo ellas.", "¿Las naranjas? Tengo las."], 0,
       "O pronome de objeto direto vem antes do verbo conjugado."),
    FB("e6", "grammar", "Complete com o infinitivo de comprar e o pronome colado (o pão).",
       "¿El pan? Puedo [[a]] yo.", {"a": ["comprarlo"]}, "Com infinitivo, o pronome vem colado e sem hífen."),
    MC("e7", "grammar", "Escolha a frase certa: \"As laranjas são muito baratas.\"", "As laranjas são muito baratas.",
       ["Las naranjas son muy baratas.", "Las naranjas son mucho baratas.", "Las naranjas son muchas baratas."], 0,
       "Antes de adjetivo, muy."),
    MC("e8", "vocabulary", "Como se diz uma garrafa de água?", "uma garrafa de água",
       ["una botella de agua", "una garrafa de agua", "una lata de agua"], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "s2", "choose_text",
        ["Quería medio kilo de manzanas.", "Quería un kilo de manzanas.", "Quería medio kilo de naranjas."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s6", "choose_translation",
        ["E a fruta? Eu compro.", "E a fruta? Você compra.", "E a verdura? Eu compro."], 0),
    ORD("e11", "Monte a frase.", "s9"),
    LIS("e12", "Ouça e escreva o pedido.", "s3", "dictation", accept=["Una botella de agua, por favor."]),
    FB("e13", "vocabulary", "Complete: \"As batatas estão na cozinha.\"", "Las [[a]] están en la cocina.",
       {"a": ["patatas"]}),
]

LESSON = LESSON(
    "basico-t6-l4", "basico-t6", "No mercado",
    "Quantidades com de, os pronomes de objeto direto lo, la, los, las e muy caro × cuesta mucho.",
    ["Pedir quantidades: un kilo de, una botella de, medio kilo de",
     "Usar lo, la, los, las antes do verbo e colado ao infinitivo", "Concordar o pronome com o substantivo",
     "Usar muy antes de adjetivo"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
