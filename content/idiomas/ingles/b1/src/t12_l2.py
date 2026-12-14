from alpha import *

TOPIC = "intermediario-t12"
LEX = ["built"]

SENTENCES = [
    S("t12l2-s1", "A new park will be built near the river.", "Um parque novo vai ser construído perto do rio.", highlight=["will be built"]),
    S("t12l2-s2", "The bridge will be closed for two weeks.", "A ponte vai ficar fechada por duas semanas.", highlight=["will be closed"], tts="The bridge will be closed for two weeks."),
    S("t12l2-s3", "Five hundred trees will be planted this year.", "Quinhentas árvores vão ser plantadas este ano.", highlight=["will be planted"], tts="Five hundred trees will be planted this year."),
    S("t12l2-s4", "The old buses will be replaced by electric ones.", "Os ônibus velhos vão ser substituídos por elétricos.", highlight=["will be replaced"]),
    S("t12l2-s5", "When will the work be finished?", "Quando a obra vai ficar pronta?", highlight=["will the work be finished"]),
    S("t12l2-s6", "The street won't be opened until spring.", "A rua não vai ser aberta até a primavera.", highlight=["won't be opened"]),
    S("t12l2-s7", "They're going to build a new stadium.", "Vão construir um estádio novo."),
    S("t12l2-s8", "There's construction on my street.", "Tem obra na minha rua."),
    S("t12l2-s9", "The city will add bike lanes in Pilsen.", "A cidade vai acrescentar ciclovias em Pilsen."),
    S("t12l2-s10", "Take the highway. It's faster.", "Pega a rodovia. É mais rápido."),
    S("t12l2-s11", "The mayor talked about the plan on TV.", "O prefeito falou do plano na TV."),
    S("t12l2-s12", "The city council will vote next month.", "A câmara municipal vai votar no mês que vem."),
    S("t12l2-s13", "The noise from the work starts at seven.", "O barulho da obra começa às sete.", tts="The noise from the work starts at seven."),
    S("t12l2-s14", "The new library was built in two years.", "A biblioteca nova foi construída em dois anos.", tts="The new library was built in two years."),
    S("t12l2-s15", "The project will be paid for by the city.", "O projeto vai ser pago pela cidade.", highlight=["will be paid for"]),
    S("t12l2-s16", "The old factory will be turned into apartments.", "A fábrica velha vai ser transformada em apartamentos.", highlight=["will be turned into"]),
]

SITUATIONS = [
    SIT("t12l2-d1", "Obra na rua",
        "Quarta-feira, 11 de outubro, 7h. O Rafa acorda com barulho de obra e encontra o Sam na porta do prédio, em Pilsen.",
        [
            L("t12l2-d1-1", "rafa", "What's that noise? It's seven in the morning!", "Que barulho é esse? São sete da manhã!", tts="What's that noise? It's seven in the morning!"),
            L("t12l2-d1-2", "sam", "There's construction on our street. Didn't you read the sign?", "Tem obra na nossa rua. Você não leu o aviso?"),
            L("t12l2-d1-3", "rafa", "No. What are they doing?", "Não. O que eles estão fazendo?"),
            L("t12l2-d1-4", "sam", "The city will add bike lanes in Pilsen. And the street will be closed for two weeks.", "A cidade vai acrescentar ciclovias em Pilsen. E a rua vai ficar fechada por duas semanas.", tts="The city will add bike lanes in Pilsen. And the street will be closed for two weeks."),
            L("t12l2-d1-5", "rafa", "Two weeks! And where will the food truck be parked?", "Duas semanas! E onde o food truck vai ser estacionado?"),
            L("t12l2-d1-6", "sam", "Around the corner, I guess. But bike lanes are good for everybody.", "Na esquina, acho. Mas ciclovia é bom para todo mundo."),
            L("t12l2-d1-7", "rafa", "True. When will the work be finished?", "Verdade. Quando a obra vai ficar pronta?"),
            L("t12l2-d1-8", "sam", "The sign says the street won't be opened until November.", "O aviso diz que a rua não vai ser aberta até novembro."),
        ], 3),
    SIT("t12l2-d2", "O plano da cidade",
        "Quinta-feira, 12 de outubro. A Linda lê o jornal para o Tom na varanda.",
        [
            L("t12l2-d2-1", "linda", "Tom, listen to this. The mayor has a new green plan for Chicago.", "Tom, escuta isso. O prefeito tem um plano verde novo para Chicago."),
            L("t12l2-d2-2", "tom", "Really? What does it say?", "É mesmo? O que diz?"),
            L("t12l2-d2-3", "linda", "Five hundred trees will be planted this year, and a new park will be built near the river.", "Quinhentas árvores vão ser plantadas este ano, e um parque novo vai ser construído perto do rio.", tts="Five hundred trees will be planted this year, and a new park will be built near the river."),
            L("t12l2-d2-4", "tom", "Nice. Who will pay for it?", "Legal. Quem vai pagar?"),
            L("t12l2-d2-5", "linda", "The project will be paid for by the city. And the old buses will be replaced by electric ones.", "O projeto vai ser pago pela cidade. E os ônibus velhos vão ser substituídos por elétricos."),
            L("t12l2-d2-6", "tom", "And the old factory on our street?", "E a fábrica velha da nossa rua?"),
            L("t12l2-d2-7", "linda", "It will be turned into apartments. The city council will vote next month.", "Vai ser transformada em apartamentos. A câmara municipal vai votar no mês que vem."),
            L("t12l2-d2-8", "tom", "Good. I'm tired of looking at that ugly building!", "Bom. Estou cansado de olhar aquele prédio feio!"),
        ], 3),
]

VOCAB = [
    V("v3-build", "build", "construir", "verbo", "bɪld", "t12l2-s7", note="Irregular: *build – built – built*."),
    V("v3-construction", "construction", "obra, construção", "substantivo", "kənˈstrʌkʃən", "t12l2-s8"),
    V("v3-stadium", "stadium", "estádio", "substantivo", "ˈsteɪdiəm", "t12l2-s7"),
    V("v3-bike-lane", "bike lane", "ciclovia, ciclofaixa", "substantivo", "ˈbaɪk leɪn", "t12l2-s9"),
    V("v3-highway", "highway", "rodovia, estrada", "substantivo", "ˈhaɪweɪ", "t12l2-s10"),
    V("v3-mayor", "mayor", "prefeito, prefeita", "substantivo", "ˈmeɪɚ", "t12l2-s11"),
    V("v3-council", "council", "câmara, conselho", "substantivo", "ˈkaʊnsəl", "t12l2-s12", note="*City council* = câmara municipal."),
    V("v3-vote", "vote", "votar; voto", "verbo", "voʊt", "t12l2-s12"),
]

GRAMMAR = [
    G("g-passiva-will", "Passiva com will be + particípio", 10, [
        T("Para dizer o que **vai ser feito** (o foco é a coisa, não quem faz): **will be** + **particípio**."),
        TB(["Forma", "Exemplo"],
           [["afirmativa", "A new park will be built near the river."], ["negativa", "The street won't be opened until spring."],
            ["pergunta", "When will the work be finished?"], ["com by (quem faz)", "The project will be paid for by the city."]]),
        EX("t12l2-s1"), EX("t12l2-s2"), EX("t12l2-s3"), EX("t12l2-s4"), EX("t12l2-s5"), EX("t12l2-s6"),
        T("Compare com a voz ativa: *They're going to build a new stadium.* (foco em quem faz) × *A new stadium will be built.* (foco no estádio)."),
        WARN("✗ *A new park will be build.* → ✓ *A new park will be built.* (particípio!)\n\n✗ *The trees will planted.* → ✓ *The trees will be planted.* (não esqueça o *be*)\n\n"
             "✗ *The street will be not opened.* → ✓ *The street won't be opened.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-cidade", "A cidade em obras", 4, [
        T("*Construction* = obra. *Bike lane* = ciclovia. *Turn into* (T5) = transformar em: *The factory will be turned into apartments.*"),
        EX("t12l2-s8"), EX("t12l2-s9"), EX("t12l2-s14"), EX("t12l2-s16"),
        CULT("Chicago tem um plano de clima com metas para plantar árvores, trocar ônibus a diesel por elétricos e ampliar as ciclovias. Muitas fábricas antigas de bairros como Pilsen viraram apartamentos e ateliês."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "A new park will be ___ near the river.", ["built", "build", "building"], 0, "Particípio de *build*: *built*."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Five hundred trees will be planted.", "Five hundred trees will planted.", "Five hundred trees will be plant."], 0, "*Will be* + particípio."),
    MC("e3", "grammar", "Como perguntar quando a obra fica pronta?", "Escolha a opção certa.",
       ["When will the work be finished?", "When the work will be finished?", "When will be the work finished?"], 0, "*Will* + sujeito + *be* + particípio."),
    FB("e4", "grammar", "Complete: \"A rua não vai ser aberta até a primavera.\"", "The street [[1]] be opened until spring.", [["won't", "will not"]], "Negativa: *won't be*."),
    MC("e5", "grammar", "Complete a frase.", "The project will be paid for ___ the city.", ["by", "of", "from"], 0, "Quem faz: *by*."),
    MC("e6", "vocabulary", "O que é *a bike lane*?", "The city will add bike lanes in Pilsen.", ["uma ciclovia", "uma rodovia", "um estacionamento"], 0, "*Bike lane* = ciclovia."),
    MC("e7", "vocabulary", "Quem é *the mayor*?", "The mayor talked about the plan on TV.", ["o prefeito", "o vereador", "o vizinho"], 0, "*Mayor* = prefeito."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "There's ___ on my street.", ["construction", "council", "stadium"], 0, "*Construction* = obra."),
    ORD("e9", "Monte a frase: \"Um parque novo vai ser construído perto do rio.\"", sentence="t12l2-s1", distractors=["build"]),
    LS("e10", "Qual frase você ouviu?", "t12l2-s4", "choose_text",
       ["The old buses will be replaced by electric ones.", "The old buses were replaced by electric ones.", "The new buses will be electric."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t12l2-s16", "choose_translation",
       ["A fábrica velha vai ser transformada em apartamentos.", "A fábrica velha foi fechada.", "Os apartamentos vão ser vendidos."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t12l2-s8", "dictation", accept=["There's construction on my street.", "There is construction on my street."], use=P),
]

LESSON = lesson(
    "intermediario-t12-l2", TOPIC, "Será construído",
    "A voz passiva com will be + particípio para falar de obras e planos da cidade, e o vocabulário de construção e serviços públicos.",
    ["Formar a passiva com will be + particípio", "Fazer perguntas e negativas na passiva futura",
     "Falar de obras e planos da cidade", "Usar a passiva para falar de planos"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
