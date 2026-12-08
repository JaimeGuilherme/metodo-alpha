from common import *

FORMS = ("mis tus su sus nuestro nuestra nuestros nuestras vuestro vuestra vuestros vuestras del quién son")

vocabulary = [
    V("v-bolso", "el bolso", "a bolsa (de mão)", "subst. m.", "/el ˈbolso/", ["s13"],
      note="Na Espanha, a bolsa feminina é el bolso. Na América: la cartera ou la bolsa."),
    V("v-cartera", "la cartera", "a carteira (de dinheiro)", "subst. f.", "/la kaɾˈteɾa/", ["s12"],
      note="Na América, a carteira de dinheiro é la billetera, e la cartera costuma ser a bolsa."),
    V("v-llave", "la llave", "a chave", "subst. f.", "/la ˈʝabe/", ["s9"],
      note="O **ll** soa /ʝ/ e o **v** soa /b/: lla-ve = /ˈʝabe/."),
    V("v-gafas", "las gafas", "os óculos", "subst. f.", "/las ˈɡafas/", ["s3"],
      note="Sempre no plural e feminino: las gafas. Na América: los lentes, los anteojos."),
    V("v-coche", "el coche", "o carro", "subst. m.", "/el ˈkotʃe/", ["s6"],
      note="Na América: el carro (México, Colômbia) ou el auto (Argentina)."),
    V("v-reloj", "el reloj", "o relógio", "subst. m.", "/el reˈlox/", ["s11"],
      note="O **r** inicial é forte (vibrante múltipla), e o **j** final é fraco. Plural: relojes."),
    V("v-paraguas", "el paraguas", "o guarda-chuva", "subst. m.", "/el paˈɾaɡwas/", ["s1"],
      note="A mesma forma no singular e no plural: el paraguas, los paraguas."),
    V("v-foto", "la foto", "a foto", "subst. f.", "/la ˈfoto/", ["s14"],
      note="Feminino, apesar do -o, porque é a forma curta de la fotografía."),
    V("v-maleta", "la maleta", "a mala (de viagem)", "subst. f.", "/la maˈleta/", ["s5"],
      note="Falso amigo: **maleta** = mala de viagem ≠ **mala** em espanhol, que quer dizer \"ruim\" "
           "(una película mala = um filme ruim).", tags=FALSO_AMIGO),
    V("v-regalo", "el regalo", "o presente (que se dá)", "subst. m.", "/el reˈɡalo/", ["s11"],
      note="Presente de aniversário = regalo. O presente do português (o tempo atual) é el presente."),
    V("v-bicicleta", "la bicicleta", "a bicicleta", "subst. f.", "/la biθiˈkleta/", ["s7"],
      note="No dia a dia, la bici."),
]

grammar = [
    G("g1", "Os possessivos", [
        TXT("Os possessivos concordam com a **coisa possuída**, como em português, e vêm **sem artigo**: "
            "**mi maleta**, não *la mi maleta*."),
        TAB(["Dono", "Uma coisa", "Várias coisas"], [
            ["yo", "mi", "mis"],
            ["tú", "tu", "tus"],
            ["él, ella, usted", "su", "sus"],
            ["nosotros, nosotras", "nuestro, nuestra", "nuestros, nuestras"],
            ["vosotros, vosotras", "vuestro, vuestra", "vuestros, vuestras"],
            ["ellos, ellas, ustedes", "su", "sus"],
        ]),
        EX("s5"), EX("s9"), EX("s10"), EX("s15"),
        WARN("✗ Esta es la mi maleta. → ✓ Esta es mi maleta.\n\n"
             "Em português dizemos \"a minha mala\", mas em espanhol o possessivo não leva artigo."),
    ], practice=["e1", "e2", "e4", "e5", "e6"], minutes=6),
    G("g2", "De + nome e del", [
        TXT("Para dizer de quem é, use **de** + nome: **el coche de Javier** (o carro do Javier). "
            "Com o artigo **el**, **de + el** vira **del**: **la bicicleta del chico**. Com **la**, não muda: "
            "**el bolso de la chica**."),
        EX("s6"), EX("s7"), EX("s16"),
        TXT("**Su** pode ser dele, dela, do senhor, da senhora ou deles. Quando houver dúvida, use **de** + nome: "
            "**su coche** → **el coche de Javier**."),
        WARN("✗ el coche de el chico → ✓ el coche del chico."),
    ], practice=["e3", "e13"], minutes=4),
    G("g3", "¿De quién es?", [
        TXT("Para perguntar quem é o dono: **¿De quién es?** (uma coisa) e **¿De quién son?** (várias). "
            "Para responder: **Es de…** / **Son de…**"),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"),
        TIP("Pronúncia: em **llave** o **ll** soa /ʝ/; em **coche**, o **ch** soa /tʃ/, como o tch de tchau; e em "
            "**reloj**, o **r** do começo é forte e o **j** do fim é bem leve."),
        CULT("América: o carro é **el carro** ou **el auto**, os óculos são **los lentes** e a carteira de dinheiro "
             "é **la billetera**."),
    ], practice=["e9", "e11", "e12"], minutes=4),
]

sentences = [
    S("s1", "¿De quién es este paraguas?", "De quem é este guarda-chuva?"),
    S("s2", "Es de Carmen.", "É da Carmen."),
    S("s3", "¿De quién son estas gafas?", "De quem são estes óculos?"),
    S("s4", "Son las gafas de Javier.", "São os óculos do Javier."),
    S("s5", "Esta es mi maleta.", "Esta é a minha mala."),
    S("s6", "Es el coche de Javier.", "É o carro do Javier."),
    S("s7", "Es la bicicleta de Mateo.", "É a bicicleta do Mateo."),
    S("s9", "¿Son vuestras llaves?", "São as chaves de vocês?"),
    S("s10", "Sí, son nuestras llaves.", "Sim, são as nossas chaves."),
    S("s11", "Este reloj es un regalo.", "Este relógio é um presente."),
    S("s12", "Esta cartera es de Lucía.", "Esta carteira é da Lucía."),
    S("s13", "¿Es tu bolso, Lucía?", "É a sua bolsa, Lucía?"),
    S("s14", "¿De quién es esta foto?", "De quem é esta foto?"),
    S("s15", "Son mis llaves y tus gafas.", "São as minhas chaves e os seus óculos."),
    S("s16", "Es la bicicleta del chico.", "É a bicicleta do menino."),
]

situations = [
    SIT("d1", "Achados e perdidos no bar",
        "Fim de tarde no bar da esquina. Mateo junta as coisas esquecidas nas mesas e pergunta à Júlia de quem são.",
        ["mateo", "julia"], [
            L("d1-1", "mateo", "Júlia, ¿de quién es este paraguas?", "Júlia, de quem é este guarda-chuva?"),
            L("d1-2", "julia", "Es de Carmen.", "É da Carmen."),
            L("d1-3", "mateo", "¿Y estas gafas?", "E estes óculos?"),
            L("d1-4", "julia", "Son las gafas de Javier.", "São os óculos do Javier."),
            L("d1-5", "mateo", "¿Y esta maleta? ¿Es tu maleta?", "E esta mala? É a sua mala?"),
            L("d1-6", "julia", "No, no es mi maleta. Es de Lucía.", "Não, não é a minha mala. É da Lucía."),
            L("d1-7", "mateo", "¿De Lucía? ¿Y este móvil?", "Da Lucía? E este celular?"),
            L("d1-8", "julia", "¡Es mi móvil! ¡Gracias, Mateo!", "É o meu celular! Obrigada, Mateo!"),
        ]),
    SIT("d2", "Saindo de casa",
        "Júlia e Lucía vão sair juntas. Na porta, conferem as coisas de cada uma.",
        ["lucia", "julia"], [
            L("d2-1", "lucia", "Júlia, ¿son tus llaves?", "Júlia, são as suas chaves?"),
            L("d2-2", "julia", "No, son tus llaves. Mis llaves son estas.", "Não, são as suas chaves. As minhas são estas."),
            L("d2-3", "lucia", "¡Ah, sí! ¿Y mi cartera?", "Ah, é! E a minha carteira?"),
            L("d2-4", "julia", "Tu cartera es esa, con tu móvil.", "A sua carteira é essa, com o seu celular."),
            L("d2-5", "lucia", "¡Gracias! ¿Y nuestro paraguas?", "Obrigada! E o nosso guarda-chuva?"),
            L("d2-6", "julia", "Este es nuestro paraguas.", "Este é o nosso guarda-chuva."),
        ]),
]

exercises = [
    FB("e1", "grammar", "Complete: \"As minhas chaves são estas.\"", "[[a]] llaves son estas.", {"a": ["Mis"]},
       "Várias coisas: mis."),
    FB("e2", "grammar", "Complete com o possessivo de tú: \"É o seu carro, Javier?\"", "¿Es [[a]] coche, Javier?",
       {"a": ["tu"]}, "Possessivo de tú: tu, sem acento."),
    FB("e3", "grammar", "Complete com de + el.", "Es la bicicleta [[a]] chico.", {"a": ["del"]}, "De + el = del."),
    MC("e4", "grammar", "Escolha a frase certa.", "Esta é a minha mala.",
       ["Esta es mi maleta.", "Esta es la mi maleta.", "Esta es mi la maleta."], 0,
       "O possessivo não leva artigo em espanhol."),
    MC("e5", "grammar", "Nós temos um carro. Ele é…", "___ coche", ["nuestro", "nuestra", "nosotros"], 0,
       "Coche é masculino: nuestro coche."),
    MC("e6", "grammar", "Na Espanha, você fala com duas amigas sobre as chaves delas.", "___ llaves",
       ["vuestras", "vuestros", "nuestras"], 0, "Vosotras + llaves (feminino plural): vuestras llaves."),
    MC("e7", "vocabulary", "Falso amigo: em espanhol, maleta é…", "maleta",
       ["a mala de viagem", "uma coisa ruim", "uma bolsa pequena"], 0,
       "Maleta = mala de viagem. Mala, em espanhol, é ruim."),
    MC("e8", "vocabulary", "O que são las gafas?", "las gafas", ["os óculos", "as luvas", "as garrafas"], 0,
       "Las gafas = os óculos, sempre no plural."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s1", "choose_text",
        ["¿De quién es este paraguas?", "¿De quién es este reloj?", "¿De quién son estas gafas?"], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s4", "choose_translation",
        ["São os óculos do Javier.", "São as chaves do Javier.", "É o carro do Javier."], 0),
    ORD("e11", "Monte a pergunta.", "s3"),
    LIS("e12", "Ouça e escreva a frase.", "s2", "dictation", accept=["Es de Carmen."]),
    MC("e13", "grammar", "Em \"su coche\", de quem pode ser o carro?", "su coche",
       ["Dele, dela, do senhor ou deles", "Só dele", "Meu"], 0,
       "Su serve para él, ella, usted, ellos e ustedes. Na dúvida, use de + nome."),
]

LESSON = LESSON(
    "basico-t2-l4", "basico-t2", "Possessivos",
    "Diga de quem são as coisas com mi, tu, su, nuestro, vuestro, de + nome e ¿De quién es?",
    ["Usar os possessivos sem artigo", "Dizer o dono com de + nome e del", "Perguntar ¿De quién es?",
     "Não confundir maleta e mala"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
