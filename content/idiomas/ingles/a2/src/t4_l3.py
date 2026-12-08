from alpha import *

TOPIC = "pre-intermediario-t4"
# superlativo: "+est" libera adjetivo + -est/-iest; most e worst entram aqui (best já é do A1)
LEX = ["+est", "most", "worst"]

SENTENCES = [
    S("t4l3-s1", "Willis Tower is the tallest tower in Chicago.", "A Willis Tower é a torre mais alta de Chicago.", highlight=["the tallest", "in Chicago"]),
    S("t4l3-s2", "The view from the top is the best in the city.", "A vista lá de cima é a melhor da cidade.", highlight=["the best"]),
    S("t4l3-s3", "This is the most beautiful place in Chicago.", "Este é o lugar mais bonito de Chicago.", highlight=["the most beautiful"]),
    S("t4l3-s4", "Today is the coldest day of the week.", "Hoje é o dia mais frio da semana.", highlight=["the coldest", "of the week"]),
    S("t4l3-s5", "The Chicago River is green today!", "O rio Chicago está verde hoje!"),
    S("t4l3-s6", "Lake Michigan is very deep.", "O lago Michigan é muito fundo."),
    S("t4l3-s7", "The top of the tower is very high.", "O topo da torre é muito alto."),
    S("t4l3-s8", "Hotel prices are low in winter.", "Os preços dos hotéis são baixos no inverno."),
    S("t4l3-s9", "Many visitors come to see the green river.", "Muitos visitantes vêm ver o rio verde."),
    S("t4l3-s10", "Navy Pier is the most popular place for tourists.", "O Navy Pier é o lugar mais popular entre os turistas.", highlight=["the most popular"]),
    S("t4l3-s11", "That was the worst day of the week.", "Aquele foi o pior dia da semana.", highlight=["the worst"]),
    S("t4l3-s12", "Of the three apartments, the apartment in Pilsen is the cheapest.", "Dos três apartamentos, o de Pilsen é o mais barato.",
      highlight=["Of the three", "the cheapest"]),
    S("t4l3-s13", "Willis Tower has 108 floors.", "A Willis Tower tem 108 andares.", tts="Willis Tower has one hundred and eight floors."),
]

SITUATIONS = [
    SIT("t4l3-d1", "O rio verde",
        "Sábado, 13 de março. Chicago pinta o rio de verde para o St. Patrick's Day, e a Bia leva o Rafa para ver.",
        [
            L("t4l3-d1-1", "rafa", "Wow! The river is really green!", "Nossa! O rio está verde mesmo!"),
            L("t4l3-d1-2", "bia", "Yes! Many visitors come to see it. It's the most popular day of March.", "É! Muitos visitantes vêm ver. É o dia mais popular de março."),
            L("t4l3-d1-3", "rafa", "It's also the coldest day of the week!", "E também é o dia mais frio da semana!"),
            L("t4l3-d1-4", "bia", "Look, that's Willis Tower. It's the tallest tower in Chicago.", "Olha, aquela é a Willis Tower. É a torre mais alta de Chicago.",
              note="Repare: *in Chicago*, e não *of Chicago*. Com lugar, o superlativo usa **in**."),
            L("t4l3-d1-5", "rafa", "Can we go to the top?", "A gente pode subir até o topo?"),
            L("t4l3-d1-6", "bia", "Sure. The view from the top is the best in the city.", "Claro. A vista lá de cima é a melhor da cidade."),
            L("t4l3-d1-7", "rafa", "Is it expensive?", "É caro?"),
            L("t4l3-d1-8", "bia", "A bit. But tickets are cheaper online.", "Um pouco. Mas os ingressos são mais baratos pela internet."),
        ], 2),
    SIT("t4l3-d2", "Os três apartamentos",
        "À noite, o Rafa compara os três anúncios com a Bia.",
        [
            L("t4l3-d2-1", "bia", "OK, what apartment is the best?", "Tá, qual apartamento é o melhor?"),
            L("t4l3-d2-2", "rafa", "The apartment in Lincoln Park is the most comfortable.", "O de Lincoln Park é o mais confortável.",
              note="O Rafa quase disse *the most comfortablest* (✗). Com adjetivo longo, só *the most*: *the most comfortable*."),
            L("t4l3-d2-3", "bia", "And the most expensive!", "E o mais caro!"),
            L("t4l3-d2-4", "rafa", "Yes. Of the three apartments, the apartment in Pilsen is the cheapest.", "É. Dos três, o de Pilsen é o mais barato."),
            L("t4l3-d2-5", "bia", "And Uptown?", "E Uptown?"),
            L("t4l3-d2-6", "rafa", "Uptown has the worst street. It's the noisiest!", "Uptown tem a pior rua. É a mais barulhenta!"),
        ], 2),
]

VOCAB = [
    V("v2-tower", "tower", "torre", "substantivo", "ˈtaʊər", "t4l3-s1", note="Rima com *flower*: \"TÁU-er\"."),
    V("v2-river", "river", "rio", "substantivo", "ˈrɪvər", "t4l3-s5", note="Com nome: *the Chicago River* (com *the*)."),
    V("v2-deep", "deep", "fundo, profundo", "adjetivo", "diːp", "t4l3-s6", note="Superlativo: *the deepest*."),
    V("v2-high", "high", "alto (altura, preço, montanha)", "adjetivo", "haɪ", "t4l3-s7",
      note="*High* para coisas e altura em geral; *tall* para pessoas, árvores e prédios altos e finos."),
    V("v2-low", "low", "baixo (preço, nível)", "adjetivo", "loʊ", "t4l3-s8", note="Contrário de *high*. Para pessoas, \"baixo\" é *short*."),
    V("v2-place", "place", "lugar", "substantivo", "pleɪs", "t4l3-s3", note="*The best place in Chicago* = o melhor lugar de Chicago."),
    V("v2-visitor", "visitor", "visitante", "substantivo", "ˈvɪzɪtər", "t4l3-s9", note="De *visit* + *-or*."),
    V("v2-tourist", "tourist", "turista", "substantivo", "ˈtʊrɪst", "t4l3-s10", note="Em inglês, *tourist* serve para homem e mulher."),
    V("v2-top", "top", "topo, alto", "substantivo", "tɑːp", "t4l3-s2", note="*The top of the tower* = o alto da torre. *On top* = em cima."),
]

GRAMMAR = [
    G("g-superlativo", "Superlativo: the tallest, the most beautiful, the best", 7, [
        T("Para dizer que algo é **o mais** de um grupo, use **the** + superlativo:\n\n"
          "- adjetivo curto: **the** + adjetivo + **-est**: *tall → the tallest*, *cheap → the cheapest*, *noisy → the noisiest*, *big → the biggest*;\n"
          "- adjetivo longo: **the most** + adjetivo: *the most beautiful*, *the most popular*;\n"
          "- irregulares: *good → the best*, *bad → the worst*, *far → the farthest*.\n\n"
          "As regras de grafia são as mesmas do comparativo (*-r*, *-ier*, consoante dobrada)."),
        TB(["Adjetivo", "Comparativo", "Superlativo"],
           [["tall", "taller", "the tallest"], ["noisy", "noisier", "the noisiest"], ["popular", "more popular", "the most popular"],
            ["good", "better", "the best"], ["bad", "worse", "the worst"]]),
        EX("t4l3-s1"), EX("t4l3-s3"), EX("t4l3-s10"), EX("t4l3-s11"),
        WARN("✗ *the most tall* → ✓ *the tallest*\n\n✗ *the most comfortablest* → ✓ *the most comfortable*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-in-of", "In Chicago, of the three", 5, [
        T("Depois do superlativo:\n\n"
          "- **in** + lugar ou grupo: *the tallest tower **in** Chicago*, *the best **in** the city*;\n"
          "- **of** + período ou número: *the coldest day **of** the week*, *the cheapest **of** the three*."),
        TB(["Depois do superlativo", "Exemplo"], [["in + lugar", "the best in the city"], ["of + período", "the coldest day of the week"], ["of + número", "the cheapest of the three"]]),
        EX("t4l3-s2"), EX("t4l3-s4"), EX("t4l3-s12"),
        WARN("✗ *the tallest tower of Chicago* → ✓ *the tallest tower in Chicago*"),
        CULT("No sábado antes do St. Patrick's Day (17 de março), Chicago tinge o rio de verde com um corante vegetal, e o centro recebe um grande desfile. A Willis Tower tem um mirante de vidro no 103º andar."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com o superlativo.", "Willis Tower is ___ tower in Chicago.", ["the tallest", "the most tall", "the taller"], 0,
       "Adjetivo curto: **the** + **-est**."),
    FB("e2", "grammar", "Escreva o superlativo de *popular*.", "Navy Pier is [[1]] place for tourists.", [["the most popular"]], "Adjetivo longo: **the most** + adjetivo."),
    FB("e3", "grammar", "Escreva o superlativo de *noisy*.", "Uptown has [[1]] street.", [["the noisiest"]], "*y* vira *i* + **-est**."),
    MC("e4", "grammar", "Complete: \"o pior dia\".", "That was ___ day of the week.", ["the worst", "the baddest", "the most bad"], 0, "*Bad → worse → the worst*."),
    MC("e5", "grammar", "Complete com a preposição.", "The view from the top is the best ___ the city.", ["in", "of", "on"], 0, "Lugar: **in**."),
    MC("e6", "grammar", "Complete com a preposição.", "Today is the coldest day ___ the week.", ["of", "in", "at"], 0, "Período: **of**."),
    MC("e7", "vocabulary", "Qual é o contrário de *high*?", "Hotel prices are ___ in winter.", ["low", "short", "deep"], 0,
       "Preço: *high* × *low*. *Short* é para pessoas."),
    MC("e8", "vocabulary", "Complete: \"o topo da torre\".", "The ___ of the tower is very high.", ["top", "place", "river"], 0, "*The top* = o alto, o topo."),
    MC("e9", "vocabulary", "O que significa *deep*?", "Lake Michigan is very deep.", ["fundo", "grande", "frio"], 0, "*Deep* = fundo, profundo."),
    ORD("e10", "Monte a frase: \"Este é o lugar mais bonito de Chicago.\"", sentence="t4l3-s3", distractors=["of"]),
    LS("e11", "Qual frase você ouviu?", "t4l3-s12", "choose_text",
       ["Of the three apartments, the apartment in Pilsen is the cheapest.", "Of the three apartments, the apartment in Pilsen is cheaper.",
        "Of the two apartments, the apartment in Pilsen is the cheapest."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l3-s1", "dictation", accept=["Willis Tower is the tallest tower in Chicago."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t4-l3", TOPIC, "O melhor de Chicago",
    "Superlativo com -est, the most e os irregulares the best e the worst; in + lugar e of + período depois do superlativo.",
    ["Dizer o maior, o mais bonito, o melhor", "Escrever o superlativo dos adjetivos curtos e longos",
     "Usar in e of depois do superlativo", "Falar dos pontos turísticos de Chicago"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
