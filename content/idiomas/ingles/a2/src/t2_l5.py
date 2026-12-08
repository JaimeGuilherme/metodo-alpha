from alpha import *

TOPIC = "pre-intermediario-t2"
# o past continuous (was/were + -ing) é liberado pelo validador a partir desta lição
LEX = ["while", "knew"]

SENTENCES = [
    S("t2l5-s1", "What were you doing at eight last night?", "O que você estava fazendo às oito ontem à noite?", highlight=["were you doing"]),
    S("t2l5-s2", "I was cooking dinner when the storm began.", "Eu estava fazendo o jantar quando a tempestade começou.",
      highlight=["was cooking", "when", "began"]),
    S("t2l5-s3", "While Bia was working, Rafa was cleaning the apartment.", "Enquanto a Bia trabalhava, o Rafa limpava o apartamento.",
      highlight=["While", "was working", "was cleaning"]),
    S("t2l5-s4", "The wind was very loud.", "O vento estava muito barulhento."),
    S("t2l5-s5", "It was snowing, and the sky was dark.", "Estava nevando, e o céu estava escuro.", highlight=["was snowing"]),
    S("t2l5-s6", "Our neighbor fell on the ground in front of our apartment.", "O nosso vizinho caiu no chão em frente ao nosso apartamento."),
    S("t2l5-s7", "I was walking home when I saw the ambulance.", "Eu estava voltando para casa quando vi a ambulância.",
      highlight=["was walking", "when", "saw"]),
    S("t2l5-s8", "We called an ambulance.", "Nós chamamos uma ambulância."),
    S("t2l5-s9", "Rafa dropped his phone in the snow.", "O Rafa deixou o celular cair na neve.", highlight=["dropped"]),
    S("t2l5-s10", "Linda was sitting by the fire.", "A Linda estava sentada perto da lareira.", highlight=["was sitting"]),
    S("t2l5-s11", "The children were shouting and playing in the snow.", "As crianças estavam gritando e brincando na neve.",
      highlight=["were shouting", "playing"]),
    S("t2l5-s12", "Were you sleeping when I called?", "Você estava dormindo quando eu liguei?", highlight=["Were you sleeping"]),
    S("t2l5-s13", "No, I wasn't. I was reading.", "Não, não estava. Eu estava lendo.", highlight=["wasn't", "was reading"]),
    S("t2l5-s14", "Linda's cat climbed on the table.", "O gato da Linda subiu na mesa.", highlight=["climbed"]),
    S("t2l5-s15", "There was a big storm on Tuesday night.", "Teve uma tempestade forte na terça à noite."),
]

SITUATIONS = [
    SIT("t2l5-d1", "A noite da nevasca",
        "Quarta-feira, 10 de fevereiro. Na véspera, uma nevasca parou Chicago. No escritório, a Emma conversa com a Bia.",
        [
            L("t2l5-d1-1", "emma", "What were you doing last night when the storm began?", "O que você estava fazendo ontem à noite quando a tempestade começou?"),
            L("t2l5-d1-2", "bia", "I was cooking dinner, and Rafa was watching TV.", "Eu estava fazendo o jantar, e o Rafa estava vendo TV."),
            L("t2l5-d1-3", "emma", "Was it loud at your apartment?", "Estava barulhento aí na sua casa?"),
            L("t2l5-d1-4", "bia", "Yes! The wind was very loud. Then we saw an ambulance in front of our apartment.", "Muito! O vento estava muito barulhento. Depois vimos uma ambulância na frente do nosso prédio."),
            L("t2l5-d1-5", "emma", "An ambulance? What happened?", "Uma ambulância? O que aconteceu?"),
            L("t2l5-d1-6", "bia", "Our neighbor fell on the ice. He was carrying some bags.", "O nosso vizinho caiu no gelo. Ele estava carregando umas sacolas."),
            L("t2l5-d1-7", "emma", "Oh no! Is he OK?", "Ah, não! Ele está bem?"),
            L("t2l5-d1-8", "bia", "Yes. Rafa went outside and helped him.", "Está. O Rafa saiu e ajudou ele."),
        ], 2),
    SIT("t2l5-d2", "O herói da nevasca",
        "No dia seguinte, a Linda encontra o Rafa na porta do prédio.",
        [
            L("t2l5-d2-1", "linda", "Rafa, thank you! You helped Mr. Lee last night.", "Rafa, obrigada! Você ajudou o Sr. Lee ontem à noite."),
            L("t2l5-d2-2", "rafa", "No problem. I was standing at the window when he fell.", "Imagina. Eu estava em pé na janela quando ele caiu."),
            L("t2l5-d2-3", "linda", "What were you doing at the window?", "O que você estava fazendo na janela?"),
            L("t2l5-d2-4", "rafa", "I was watching the snow. I knew he needed help.", "Eu estava olhando a neve. Eu soube que ele precisava de ajuda.",
              note="O Rafa quase disse *I was knowing* (✗). *Know* é verbo de estado e não vai para -ing: *I knew*."),
            L("t2l5-d2-5", "linda", "And while you were helping him, I called the ambulance.", "E enquanto você ajudava ele, eu chamei a ambulância."),
            L("t2l5-d2-6", "rafa", "Is he OK now?", "Ele está bem agora?"),
            L("t2l5-d2-7", "linda", "Yes, he's fine. His son came to get him this morning.", "Está, sim. O filho dele veio buscá-lo hoje de manhã."),
        ], 2),
]

VOCAB = [
    V("v2-storm", "storm", "tempestade", "substantivo", "stɔːrm", "t2l5-s2",
      note="*Snowstorm* = nevasca; *thunderstorm* = tempestade com raios."),
    V("v2-wind", "wind", "vento", "substantivo", "wɪnd", "t2l5-s4", note="Chicago é a *Windy City*: *windy* = com vento (A1)."),
    V("v2-drop", "drop", "deixar cair", "verbo", "drɑːp", "t2l5-s9",
      note="Regular com consoante dobrada: *dropped*. *I dropped my phone* = deixei o celular cair."),
    V("v2-shout", "shout", "gritar", "verbo", "ʃaʊt", "t2l5-s11", note="*Shout at someone* = gritar com alguém."),
    V("v2-climb", "climb", "subir (escalando), escalar", "verbo", "klaɪm", "t2l5-s14",
      note="O *b* é mudo: /klaɪm/, \"cláim\"."),
    V("v2-ground", "ground", "chão (lá fora), solo", "substantivo", "ɡraʊnd", "t2l5-s6",
      note="*Ground* é o chão da rua ou da terra; dentro de casa, é *floor*."),
    V("v2-ambulance", "ambulance", "ambulância", "substantivo", "ˈæmbjələns", "t2l5-s8",
      note="Tônica no começo: \"ÉM-biu-lens\". Nos EUA, o número de emergência é 911 (*nine one one*)."),
    V("v2-neighbor", "neighbor", "vizinho, vizinha", "substantivo", "ˈneɪbər", "t2l5-s6",
      note="Grafia americana; a britânica é *neighbour*. O *gh* é mudo."),
    V("v2-fire", "fire", "fogo; lareira; incêndio", "substantivo", "ˈfaɪər", "t2l5-s10",
      note="*By the fire* = perto da lareira. *Fire!* = fogo! (incêndio)."),
    V("v2-sky", "sky", "céu", "substantivo", "skaɪ", "t2l5-s5", note="*The sky was dark* = o céu estava escuro."),
]

GRAMMAR = [
    G("g-past-continuous", "O past continuous: was/were + -ing", 6, [
        T("O **past continuous** mostra uma ação **em andamento** num momento do passado, como o \"estava fazendo\" do português: "
          "*At eight, I was cooking dinner* (às oito, eu estava fazendo o jantar).\n\n"
          "Forma: **was/were + verbo -ing**. A escolha entre *was* e *were* segue o passado de *be* (T1)."),
        TB(["", "Exemplo"],
           [["Afirmativa", "I was cooking. They were playing."], ["Negativa", "I wasn't sleeping. They weren't working."],
            ["Pergunta", "Were you sleeping? What were you doing?"], ["Resposta curta", "Yes, I was. / No, I wasn't."]]),
        PAT("Afirmativa", "<sujeito>", "<was / were>", "<verbo + ing>", "<resto>"),
        EX("t2l5-s1"), EX("t2l5-s5"), EX("t2l5-s12"), EX("t2l5-s13"),
        WARN("✗ *I was cook dinner.* → ✓ *I was cooking dinner.*\n\n✗ *They was playing.* → ✓ *They were playing.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-when-while", "When × while", 6, [
        T("Os dois passados juntos contam uma cena:\n\n"
          "- **when** + past simple: a ação curta que **interrompe** a outra. *I was cooking dinner **when** the storm began.*\n"
          "- **while** + past continuous: duas ações **em andamento ao mesmo tempo**. ***While** Bia was working, Rafa was cleaning.*\n\n"
          "A frase com *when* ou *while* pode vir no começo (com vírgula) ou no meio."),
        TB(["Conector", "Pede", "Exemplo"],
           [["when", "a ação curta (past simple)", "I was walking home when I saw the ambulance."],
            ["while", "a ação longa (past continuous)", "While you were helping him, I called the ambulance."]]),
        EX("t2l5-s2"), EX("t2l5-s3"), EX("t2l5-s7"),
        WARN("✗ *When I arrived, she cooked.* (quando o sentido é \"ela estava cozinhando\") → ✓ *When I arrived, she was cooking.*\n\n"
             "✗ *While the storm began, I was cooking.* → ✓ *When the storm began, I was cooking.*"),
    ], practice=["e4", "e5", "e6"]),
    G("g-estado-revisao", "Verbos de estado não vão para -ing (revisão)", 3, [
        T("Como no presente (A1), verbos de **estado** (*know, like, love, want, need, understand*) ficam no past simple, "
          "mesmo quando o português usa \"estava\": *I knew he needed help* (eu sabia que ele precisava de ajuda)."),
        WARN("✗ *I was knowing.* → ✓ *I knew.*\n\n✗ *She was wanting a coffee.* → ✓ *She wanted a coffee.*"),
        CULT("Em fevereiro, Chicago costuma ter nevascas fortes. Os vizinhos limpam a neve da calçada (*shovel the snow*) e se ajudam quando alguém escorrega no gelo."),
    ], practice=["e7"]),
]

EXERCISES = [
    FB("e1", "grammar", "Complete com o past continuous de *cook*.", "I [[1]] dinner when the storm began.", [["was cooking"]],
       "*I* + **was** + verbo -ing."),
    MC("e2", "grammar", "Complete a frase.", "The children ___ shouting and playing in the snow.", ["were", "was", "did"], 0,
       "*The children* é plural: **were**."),
    MC("e3", "grammar", "Escolha a resposta curta.", "Were you sleeping when I called? No, I ___.", ["wasn't", "didn't", "weren't"], 0,
       "A resposta curta repete o *was*: *No, I **wasn't***."),
    MC("e4", "grammar", "Complete com when ou while.", "___ Bia was working, Rafa was cleaning the apartment.", ["While", "When", "During"], 0,
       "Duas ações longas ao mesmo tempo: **while**."),
    MC("e5", "grammar", "Complete a frase.", "I was walking home when I ___ the ambulance.", ["saw", "was seeing", "see"], 0,
       "A ação curta que acontece no meio da outra vai no past simple: **saw**."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I was cooking dinner when the storm began.", "I cooked dinner while the storm began.", "I was cook dinner when the storm began."], 0,
       "Ação longa no past continuous + interrupção com *when* no past simple."),
    MC("e7", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I knew he needed help.", "I was knowing he needed help.", "I was know he needed help."], 0, "*Know* é verbo de estado: **knew**."),
    MC("e8", "vocabulary", "O que significa *ground*?", "Our neighbor fell on the ground in front of our apartment.",
       ["chão", "prédio", "gelo"], 0, "*Ground* = o chão lá fora."),
    ORD("e9", "Monte a frase: \"O Rafa deixou o celular cair na neve.\"", sentence="t2l5-s9", distractors=["droped"]),
    LS("e10", "Qual frase você ouviu?", "t2l5-s5", "choose_text",
       ["It was snowing, and the sky was dark.", "It snowed, and the sky was dark.", "It was snowing, and the sky was blue."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l5-s10", "choose_translation",
       ["A Linda estava sentada perto da lareira.", "A Linda sentou perto da janela.", "A Linda estava sentada no chão."], 0),
    LS("e12", "Escreva a pergunta que você ouviu.", "t2l5-s1", "dictation", accept=["What were you doing at eight last night?"], use=P),
]

LESSON = lesson(
    "pre-intermediario-t2-l5", TOPIC, "O que você estava fazendo?",
    "O past continuous (was/were + -ing), when × while para contar uma cena e a revisão dos verbos de estado.",
    ["Descrever o que estava acontecendo num momento do passado", "Usar when para a interrupção e while para ações ao mesmo tempo",
     "Não usar -ing com verbos de estado"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
