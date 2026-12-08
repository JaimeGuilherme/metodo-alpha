from alpha import *

TOPIC = "pre-intermediario-t5"
# preposições de movimento que ainda não eram do A1 (out of, up, down e past já são)
LEX = ["into", "across", "along", "through", "over", "around"]

SENTENCES = [
    S("t5l4-s1", "Get in the car, please.", "Entra no carro, por favor.", highlight=["Get in"]),
    S("t5l4-s2", "We got out of the taxi near the river.", "Nós descemos do táxi perto do rio.", highlight=["got out of"]),
    S("t5l4-s3", "We walked along the river.", "Nós caminhamos ao longo do rio.", highlight=["along"]),
    S("t5l4-s4", "We walked across the bridge.", "Nós atravessamos a ponte a pé.", highlight=["across"]),
    S("t5l4-s5", "The path goes through the forest.", "A trilha passa pelo meio da floresta.", highlight=["through"]),
    S("t5l4-s6", "We walked up the hill and then down to the river.", "Nós subimos o morro e depois descemos até o rio.", highlight=["up", "down"]),
    S("t5l4-s7", "The bridge goes over the river.", "A ponte passa por cima do rio.", highlight=["over"]),
    S("t5l4-s8", "We walked around the lake.", "Nós demos a volta no lago.", highlight=["around"]),
    S("t5l4-s9", "We went into the forest.", "Nós entramos na floresta.", highlight=["into"]),
    S("t5l4-s10", "We walked past a big field.", "Nós passamos por um campo grande.", highlight=["past"]),
    S("t5l4-s11", "There are a lot of flowers in spring.", "Na primavera tem muitas flores."),
    S("t5l4-s12", "There are no mountains near Chicago.", "Não tem montanhas perto de Chicago."),
    S("t5l4-s13", "I love nature.", "Eu amo a natureza."),
    S("t5l4-s14", "The countryside is very quiet.", "O interior é muito tranquilo."),
    S("t5l4-s15", "We had lunch under a big tree.", "Nós almoçamos embaixo de uma árvore grande."),
    S("t5l4-s16", "Get on the bus, but get in the car.", "Suba no ônibus, mas entre no carro.", highlight=["Get on", "get in"]),
]

SITUATIONS = [
    SIT("t5l4-d1", "Rumo a Starved Rock",
        "Domingo, 18 de abril. Uma semana antes da mudança, a Emma leva a Bia e o Rafa de carro para Starved Rock, um parque estadual a duas horas de Chicago.",
        [
            L("t5l4-d1-1", "emma", "OK, everybody! Get in the car, please.", "Bom, pessoal! Entrem no carro, por favor."),
            L("t5l4-d1-2", "rafa", "I'm ready! Is it far?", "Estou pronto! É longe?"),
            L("t5l4-d1-3", "emma", "Two hours. There are no mountains near Chicago, but Starved Rock has hills and a forest.", "Duas horas. Não tem montanhas perto de Chicago, mas Starved Rock tem morros e uma floresta."),
            L("t5l4-d1-4", "bia", "I love nature! And the countryside is very quiet.", "Eu amo a natureza! E o interior é muito tranquilo."),
            L("t5l4-d1-5", "emma", "We're here! OK, get out of the car. The path goes through the forest.", "Chegamos! Bom, desçam do carro. A trilha passa pelo meio da floresta.",
              note="Carro e táxi: **get in** / **get out of**. Ônibus, trem e avião: **get on** / **get off** (A1). ✗ *get in the bus*."),
            L("t5l4-d1-6", "rafa", "Let's go into the forest!", "Vamos entrar na floresta!"),
        ], 2),
    SIT("t5l4-d2", "Contando o passeio",
        "Na segunda-feira, a Bia conta o passeio para o Tom no escritório.",
        [
            L("t5l4-d2-1", "tom", "How was your trip to Starved Rock?", "Como foi o passeio a Starved Rock?"),
            L("t5l4-d2-2", "bia", "Beautiful! We walked through the forest and up the hill.", "Lindo! Nós andamos pela floresta e subimos o morro."),
            L("t5l4-d2-3", "tom", "Did you see the river?", "Vocês viram o rio?"),
            L("t5l4-d2-4", "bia", "Yes. We walked along the river and across a small bridge.", "Vimos. Caminhamos ao longo do rio e atravessamos uma pontezinha.",
              note="Atravessar a pé é *walk across*: ✗ *cross by the bridge* → ✓ *walk across the bridge* (ou *cross the bridge*)."),
            L("t5l4-d2-5", "tom", "Were there many flowers?", "Tinha muitas flores?"),
            L("t5l4-d2-6", "bia", "A lot! We walked past a big field of flowers. Then we had lunch under a big tree.", "Muitas! Passamos por um campo cheio de flores. Depois almoçamos embaixo de uma árvore grande."),
            L("t5l4-d2-7", "tom", "Great! And Rafa?", "Que ótimo! E o Rafa?"),
            L("t5l4-d2-8", "bia", "Rafa walked around the lake two times. He was very tired!", "O Rafa deu a volta no lago duas vezes. Ele ficou muito cansado!"),
        ], 2),
]

VOCAB = [
    V("v2-get-in", "get in", "entrar (no carro, no táxi)", "phrasal verb", "ˌɡet ˈɪn", "t5l4-s1",
      note="Item 30 da trilha. Para carro e táxi (você entra abaixado). Ônibus e trem: *get on* (A1).", tags=["phrasal-verb"]),
    V("v2-get-out", "get out", "sair, descer (do carro, do táxi)", "phrasal verb", "ˌɡet ˈaʊt", "t5l4-s2",
      note="Item 31 da trilha. Com o lugar, use **of**: *get out of the car*. Sozinho e bravo, *Get out!* = sai daqui!", tags=["phrasal-verb"]),
    V("v2-hill", "hill", "morro, colina", "substantivo", "hɪl", "t5l4-s6", note="Menor que *mountain*. *Up the hill* = morro acima."),
    V("v2-mountain", "mountain", "montanha", "substantivo", "ˈmaʊntən", "t5l4-s12", note="O americano engole o *t*: \"MÁUN-n\"."),
    V("v2-forest", "forest", "floresta, mata", "substantivo", "ˈfɔːrɪst", "t5l4-s5", note="*Through the forest* = pelo meio da floresta."),
    V("v2-path", "path", "trilha, caminho", "substantivo", "pæθ", "t5l4-s5", note="O *th* final com a língua entre os dentes. Trilha de parque também é *trail*."),
    V("v2-field", "field", "campo", "substantivo", "fiːld", "t5l4-s10", note="Também campo de esporte: *a baseball field*."),
    V("v2-tree", "tree", "árvore", "substantivo", "triː", "t5l4-s15", note="*Under a tree* = embaixo de uma árvore."),
    V("v2-flower", "flower", "flor", "substantivo", "ˈflaʊər", "t5l4-s11", note="Rima com *tower*: \"FLÁU-er\"."),
    V("v2-nature", "nature", "natureza", "substantivo", "ˈneɪtʃər", "t5l4-s13", note="Sem *the*: *I love nature.*"),
    V("v2-countryside", "countryside", "interior, campo (fora da cidade)", "substantivo", "ˈkʌntriˌsaɪd", "t5l4-s14",
      note="*In the countryside* = no interior. Não confunda com *country* (país)."),
]

GRAMMAR = [
    G("g-movimento", "Preposições de movimento: into, across, through…", 7, [
        T("Para dizer **por onde** alguém vai, o inglês usa verbo de movimento + preposição:\n\n"
          "- **into** = para dentro; **out of** = para fora;\n"
          "- **up** = para cima; **down** = para baixo;\n"
          "- **across** = de um lado para o outro (atravessar); **along** = ao longo de;\n"
          "- **through** = por dentro, pelo meio; **over** = por cima;\n"
          "- **past** = passando por (sem parar); **around** = em volta de."),
        TB(["Preposição", "Sentido", "Exemplo"],
           [["into", "para dentro", "into the forest"], ["across", "atravessando", "across the bridge"], ["along", "ao longo", "along the river"],
            ["through", "pelo meio", "through the forest"], ["over", "por cima", "over the river"], ["past", "passando por", "past a big field"],
            ["around", "em volta", "around the lake"], ["up / down", "subindo / descendo", "up the hill"]]),
        EX("t5l4-s3"), EX("t5l4-s4"), EX("t5l4-s5"), EX("t5l4-s8"),
        WARN("✗ *cross by the street* → ✓ *walk across the street* (ou *cross the street*)\n\n✗ *We walked in the forest* (para entrar) → ✓ *We walked into the forest*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-get-in-on", "Get in × get on, get out of × get off", 5, [
        T("Entrar e sair de veículos depende do tamanho:\n\n"
          "- **carro, táxi** (você entra abaixado): **get in** / **get out of**;\n"
          "- **ônibus, trem, avião, bicicleta** (você sobe e anda dentro): **get on** / **get off**."),
        TB(["Veículo", "Entrar", "Sair"], [["car, taxi", "get in", "get out of"], ["bus, train, plane", "get on", "get off"]]),
        EX("t5l4-s1"), EX("t5l4-s2"), EX("t5l4-s16"),
        WARN("✗ *get in the bus* → ✓ *get on the bus*\n\n✗ *get out the car* → ✓ *get out of the car*"),
        CULT("Starved Rock é o parque estadual mais visitado de Illinois: trilhas pela floresta, cânions de pedra e cachoeiras que aparecem na primavera, com o degelo."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete: \"atravessamos a ponte\".", "We walked ___ the bridge.", ["across", "along", "into"], 0, "De um lado para o outro: **across**."),
    MC("e2", "grammar", "Complete: \"ao longo do rio\".", "We walked ___ the river.", ["along", "across", "over"], 0, "Ao longo de: **along**."),
    MC("e3", "grammar", "Complete: \"pelo meio da floresta\".", "The path goes ___ the forest.", ["through", "over", "past"], 0, "Por dentro, pelo meio: **through**."),
    FB("e4", "grammar", "Complete: \"demos a volta no lago\".", "We walked [[1]] the lake.", [["around"]], "Em volta: **around**."),
    MC("e5", "grammar", "Complete: \"entramos na floresta\".", "We went ___ the forest.", ["into", "in to", "inside of"], 0, "Para dentro: **into**."),
    MC("e6", "grammar", "Complete com o veículo certo.", "___ the car, please.", ["Get in", "Get on", "Get into of"], 0, "Carro: **get in**."),
    FB("e7", "grammar", "Complete: \"descemos do táxi\".", "We got [[1]] the taxi near the river.", [["out of"]], "Táxi: **get out of**."),
    MC("e8", "vocabulary", "O que é *countryside*?", "The countryside is very quiet.", ["o interior, o campo", "o país", "a cidade"], 0,
       "*Countryside* = fora da cidade. *Country* = país."),
    MC("e9", "vocabulary", "Complete: \"Não tem montanhas perto de Chicago.\"", "There are no ___ near Chicago.", ["mountains", "hills", "fields"], 0, "*Mountain* = montanha."),
    ORD("e10", "Monte a frase: \"Nós caminhamos ao longo do rio.\"", sentence="t5l4-s3", distractors=["across"]),
    LS("e11", "Qual frase você ouviu?", "t5l4-d2-2", "choose_text",
       ["Beautiful! We walked through the forest and up the hill.", "Beautiful! We walked around the forest and down the hill.",
        "Beautiful! We walked past the forest and up the hill."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l4-s1", "dictation", accept=["Get in the car, please."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t5-l4", TOPIC, "Pela ponte, pelo parque",
    "Preposições de movimento (into, across, along, through, over, past, around, up, down), get in × get on, e vocabulário de natureza num passeio a Starved Rock.",
    ["Dizer por onde alguém vai com preposições de movimento", "Escolher entre get in e get on",
     "Usar get out of", "Descrever um passeio na natureza"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
