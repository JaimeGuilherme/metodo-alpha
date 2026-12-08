from common import *

FORMS = "color"

vocabulary = [
    V("v-rojo", "rojo, roja", "vermelho, vermelha", "adj.", "/ˈroxo, ˈroxa/", ["s5"], tags=FALSO_AMIGO,
      note="≠ português: rojo é vermelho. Roxo em espanhol é morado."),
    V("v-amarillo", "amarillo, amarilla", "amarelo, amarela", "adj.", "/amaˈɾiʝo, amaˈɾiʝa/", ["s10"],
      note="Com ll: amarillo."),
    V("v-azul", "azul", "azul", "adj.", "/aˈθul/", ["s3"], note="Uma forma só; plural azules."),
    V("v-verde", "verde", "verde", "adj.", "/ˈbeɾde/", ["s6"], note="Uma forma só; plural verdes."),
    V("v-negro", "negro, negra", "preto, preta", "adj.", "/ˈneɡɾo, ˈneɡɾa/", ["s3"],
      note="A cor preta é negro (preto não existe em espanhol)."),
    V("v-blanco", "blanco, blanca", "branco, branca", "adj.", "/ˈblanko, ˈblanka/", ["s4"]),
    V("v-gris", "gris", "cinza", "adj.", "/ˈɡɾis/", ["s12"], note="Uma forma só; plural grises."),
    V("v-morado", "morado, morada", "roxo, roxa", "adj.", "/moˈɾado, moˈɾada/", ["s7"],
      note="O roxo do português é morado em espanhol."),
    V("v-ropa", "la ropa", "a roupa", "subst. f.", "/la ˈropa/", ["s9"],
      note="Normalmente no singular: la ropa (as roupas, em geral)."),
    V("v-camiseta", "la camiseta", "a camiseta", "subst. f.", "/la kamiˈseta/", ["s1"]),
    V("v-pantalones", "los pantalones", "a calça", "subst. m.", "/los pantaˈlones/", ["s3"],
      note="No plural em espanhol: los pantalones, unos pantalones."),
    V("v-zapatos", "los zapatos", "os sapatos", "subst. m.", "/los θaˈpatos/", ["s4"], note="Singular: el zapato."),
]

grammar = [
    G("g1", "As cores", [
        TXT("As cores são adjetivos e vêm **depois** do substantivo: **una camiseta roja**, **los zapatos blancos**. "
            "As terminadas em -o têm quatro formas (rojo, roja, rojos, rojas); as outras, duas (azul, azules; verde, "
            "verdes; gris, grises). Para perguntar: **¿De qué color es…?** (el color é masculino)."),
        TAB(["Cor", "Masculino", "Feminino", "Plural"], [
            ["vermelho", "rojo", "roja", "rojos, rojas"],
            ["preto", "negro", "negra", "negros, negras"],
            ["azul", "azul", "azul", "azules"],
            ["cinza", "gris", "gris", "grises"],
        ]),
        EX("s2"), EX("s3"), EX("s4"), EX("s12"), EX("s13"),
        WARN("✗ Una roja camiseta. → ✓ Una camiseta roja.\n\n"
             "✗ Los zapatos blanco. → ✓ Los zapatos blancos.\n\n"
             "✗ Una camiseta roxa. → ✓ Una camiseta morada (roxo é morado; rojo é vermelho)."),
        TIP("Heterotônicos das cores e das roupas: o espanhol diz **el nivel** (ni-VEL), não ní-vel, e **el océano** "
            "(o-CÉ-a-no, como o azul do mar). Na dúvida, procure o acento escrito: ele mostra a sílaba forte."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Llevar: o que a pessoa está usando", [
        TXT("Para a roupa que a pessoa está usando, o verbo é **llevar**: **¿Qué llevas?** **Llevo una camiseta "
            "roja.** **Javier lleva pantalones grises.** É o mesmo llevar de levar (T5), com outro sentido."),
        EX("s1"), EX("s5"), EX("s8"),
        WARN("✗ Uso una camiseta roja (calco de \"estou usando\"). → ✓ Llevo una camiseta roja."),
    ], practice=["e4", "e5"], minutes=4),
    G("g3", "La ropa, los pantalones, los zapatos", [
        TXT("**La ropa** fica normalmente no singular (toda a roupa): la ropa está en el armario. **Los pantalones** "
            "costumam ir no plural, mesmo sendo uma calça só (el pantalón também existe), e **los zapatos** é o par de "
            "sapatos."),
        EX("s9"), EX("s10"), EX("s11"),
        WARN("✗ Llevo una calza negra. → ✓ Llevo unos pantalones negros.\n\n"
             "✗ Los sapatos. → ✓ Los zapatos (com z)."),
        CULT("No inverno de Madrid, as pessoas se vestem de cores escuras: negro, gris e azul. As cores vivas, como el "
             "amarillo e el rojo, aparecem mais na primavera e no verão."),
    ], practice=["e6", "e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "Llevo una camiseta roja.", "Estou com uma camiseta vermelha."),
    S("s2", "¿De qué color es la camiseta?", "De que cor é a camiseta?"),
    S("s3", "Los pantalones son negros y la camiseta es azul.", "A calça é preta e a camiseta é azul."),
    S("s4", "Me gustan los zapatos blancos.", "Gosto dos sapatos brancos."),
    S("s5", "Mateo lleva una camiseta roja.", "O Mateo está com uma camiseta vermelha."),
    S("s6", "No me gusta el color verde.", "Não gosto da cor verde."),
    S("s7", "La mochila de Thiago es morada.", "A mochila do Thiago é roxa."),
    S("s8", "¿Qué llevas hoy?", "O que você está vestindo hoje?"),
    S("s9", "La ropa está en el armario.", "A roupa está no armário."),
    S("s10", "Los zapatos amarillos son muy bonitos.", "Os sapatos amarelos são muito bonitos."),
    S("s11", "La camiseta blanca es de Lucía.", "A camiseta branca é da Lucía."),
    S("s12", "Javier lleva pantalones grises.", "O Javier está com uma calça cinza."),
    S("s13", "Tiene los ojos azules.", "Ela tem os olhos azuis."),
]

situations = [
    SIT("d1", "O que a gente veste?",
        "Sexta, 6 de novembro, às 20h. A Lucía e a Júlia se arrumam para jantar no bar do Mateo.",
        ["lucia", "julia"], [
            L("d1-1", "lucia", "Júlia, ¿qué ropa llevas hoy?", "Júlia, que roupa você vai usar hoje?"),
            L("d1-2", "julia", "Llevo los pantalones negros y una camiseta blanca.", "Vou de calça preta e camiseta branca."),
            L("d1-3", "lucia", "¿Y los zapatos?", "E os sapatos?"),
            L("d1-4", "julia", "Los zapatos rojos. ¿Te gustan?", "Os sapatos vermelhos. Você gosta?"),
            L("d1-5", "lucia", "Sí, son muy bonitos. Yo llevo una camiseta morada.", "Gosto, são muito bonitos. Eu vou de camiseta roxa."),
            L("d1-6", "julia", "¿Morada? Me encanta el color morado.", "Roxa? Adoro a cor roxa."),
        ], minutes=2),
    SIT("d2", "Onde você está?",
        "Quinta, 5 de novembro, às 19h. O Thiago, já melhor, vai encontrar o Mateo na praça e liga para ele.",
        ["mateo", "thiago"], [
            L("d2-1", "mateo", "Thiago, estoy en la plaza. ¿Dónde estás?", "Thiago, estou na praça. Onde você está?"),
            L("d2-2", "thiago", "Estoy delante de la estación de metro.", "Estou na frente da estação de metrô."),
            L("d2-3", "mateo", "¿Qué ropa llevas?", "Que roupa você está usando?"),
            L("d2-4", "thiago", "Llevo una camiseta morada y pantalones azules.", "Estou com uma camiseta roxa e uma calça azul.",
              note="O Thiago quase disse ✗ camiseta roxa. Roxo em espanhol é morado; rojo é vermelho."),
            L("d2-5", "mateo", "Yo llevo una camiseta roja y zapatos blancos.", "Eu estou com uma camiseta vermelha e sapatos brancos."),
            L("d2-6", "thiago", "¡Ah, sí! Te veo.", "Ah, sim! Estou te vendo."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa?", "Llevo una camiseta ___.", ["roja", "rojo", "rojas"], 0,
       "Camiseta é feminino singular: roja."),
    MC("e2", "grammar", "Qual forma completa?", "Los zapatos son ___.", ["blancos", "blanco", "blancas"], 0),
    MC("e3", "vocabulary", "Em espanhol, rojo é…", "rojo", ["vermelho", "roxo", "rosa"], 0, "Roxo é morado."),
    FB("e4", "grammar", "Complete com o verbo llevar (yo).", "[[a]] una camiseta roja.", {"a": ["Llevo"]}),
    MC("e5", "grammar", "Qual verbo completa a pergunta sobre a roupa?", "¿Qué ___ hoy?",
       ["llevas", "traes", "pones"], 0, "Para a roupa do momento: llevar."),
    MC("e6", "vocabulary", "Como se diz \"a calça\"?", "a calça", ["los pantalones", "la calza", "el zapato"], 0,
       "Em espanhol, a calça fica no plural."),
    FB("e7", "vocabulary", "Complete: \"A camiseta é roxa.\"", "La camiseta es [[a]].", {"a": ["morada"]},
       "Roxo é morado."),
    LIS("e8", "Ouça e escolha o que foi dito.", "s3", "choose_text",
        ["Los pantalones son negros y la camiseta es azul.", "Los pantalones son azules y la camiseta es negra.",
         "Los pantalones son grises y la camiseta es azul."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s7", "choose_translation",
        ["A mochila do Thiago é roxa.", "A mochila do Thiago é vermelha.", "A camiseta do Thiago é roxa."], 0),
    ORD("e10", "Monte a frase.", "s10"),
    LIS("e11", "Ouça e escreva a frase.", "s12", "dictation", accept=["Javier lleva pantalones grises."]),
    MC("e12", "vocabulary", "Como se diz \"preto\"?", "preto", ["negro", "prieto", "gris"], 0),
    MC("e13", "grammar", "Escolha a frase certa: \"A roupa está no armário.\"", "A roupa está no armário.",
       ["La ropa está en el armario.", "Las ropa está en el armario.", "El ropa está en el armario."], 0),
]

LESSON = LESSON(
    "basico-t8-l4", "basico-t8", "Roupas e cores",
    "As cores com concordância, llevar para a roupa do momento e as peças básicas, com o falso amigo rojo.",
    ["Usar as cores depois do substantivo, com concordância", "Dizer o que a pessoa está usando com llevar",
     "Nomear as peças básicas de roupa", "Não cair em rojo (vermelho) × morado (roxo)"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
