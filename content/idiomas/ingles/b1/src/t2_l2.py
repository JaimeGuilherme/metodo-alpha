from alpha import *

TOPIC = "intermediario-t2"
LEX = ["stole", "caught"]

SENTENCES = [
    S("t2l2-s1", "I was walking to work when I slipped on the ice.", "Eu estava indo a pé para o trabalho quando escorreguei no gelo.",
      highlight=["was walking", "slipped"]),
    S("t2l2-s2", "The sidewalk was icy, and nobody had cleaned it.", "A calçada estava congelada, e ninguém tinha limpado.", highlight=["had cleaned"]),
    S("t2l2-s3", "A thief stole a purse in the hotel lobby.", "Um ladrão roubou uma bolsa no saguão do hotel.", highlight=["stole"]),
    S("t2l2-s4", "He ran away as soon as he saw the police.", "Ele fugiu assim que viu a polícia.", highlight=["ran away", "as soon as"]),
    S("t2l2-s5", "Sam chased him down the street.", "O Sam correu atrás dele pela rua."),
    S("t2l2-s6", "The police caught him an hour later.", "A polícia pegou o ladrão uma hora depois.", highlight=["caught"]),
    S("t2l2-s7", "A witness had seen everything from the café.", "Uma testemunha tinha visto tudo do café."),
    S("t2l2-s8", "While the guests were having breakfast, the thief came in.", "Enquanto os hóspedes tomavam café da manhã, o ladrão entrou.",
      highlight=["were having", "came in"]),
    S("t2l2-s9", "After the police had left, Sam made coffee for everyone.", "Depois que a polícia foi embora, o Sam fez café para todo mundo.",
      highlight=["After", "had left"]),
    S("t2l2-s10", "There was a car crash downtown this morning.", "Houve uma batida de carro no centro hoje de manhã."),
    S("t2l2-s11", "Did you read the headlines this morning?", "Você leu as manchetes hoje de manhã?"),
    S("t2l2-s12", "The dog ran away from its owner in the park.", "O cachorro fugiu do dono no parque."),
    S("t2l2-s13", "As soon as I got home, I called my mother.", "Assim que cheguei em casa, liguei para a minha mãe."),
    S("t2l2-s14", "Before the police arrived, the thief had run away.", "Antes de a polícia chegar, o ladrão já tinha fugido.", highlight=["had run away"]),
    S("t2l2-s15", "It's easy to steal a bag in a crowded place.", "É fácil roubar uma bolsa num lugar lotado."),
    S("t2l2-s16", "The guests were waiting in the lobby.", "Os hóspedes estavam esperando no saguão."),
]

SITUATIONS = [
    SIT("t2l2-d1", "Um sábado agitado no hotel",
        "Sábado, 12 de fevereiro. O Sam chega do trabalho e conta à Bia o que aconteceu no hotel.",
        [
            L("t2l2-d1-1", "bia", "Sam, you look tired. What happened?", "Sam, você parece cansado. O que aconteceu?"),
            L("t2l2-d1-2", "sam", "A thief stole a purse in the lobby this morning.", "Um ladrão roubou uma bolsa no saguão hoje de manhã."),
            L("t2l2-d1-3", "bia", "No! Where were you?", "Não! Onde você estava?"),
            L("t2l2-d1-4", "sam", "I was working at the front desk. The guests were having breakfast.", "Eu estava trabalhando na recepção. Os hóspedes estavam tomando café da manhã."),
            L("t2l2-d1-5", "bia", "And the thief?", "E o ladrão?"),
            L("t2l2-d1-6", "sam", "He ran away as soon as he saw me. I chased him down the street!", "Ele fugiu assim que me viu. Eu corri atrás dele pela rua!"),
            L("t2l2-d1-7", "bia", "Did you catch him?", "Você pegou ele?"),
            L("t2l2-d1-8", "sam", "No, but a witness had seen everything, and the police caught him an hour later.",
              "Não, mas uma testemunha tinha visto tudo, e a polícia pegou ele uma hora depois."),
        ], 3),
    SIT("t2l2-d2", "Gelo na calçada",
        "Quarta-feira, 9 de fevereiro. O Rafa chega ao café do Sam mancando. A Emma está lá.",
        [
            L("t2l2-d2-1", "emma", "Rafa! What happened to your leg?", "Rafa! O que aconteceu com a sua perna?"),
            L("t2l2-d2-2", "rafa", "I was running to the bus stop when I slipped on the ice.", "Eu estava correndo para o ponto de ônibus quando escorreguei no gelo."),
            L("t2l2-d2-3", "emma", "Was the sidewalk icy?", "A calçada estava congelada?"),
            L("t2l2-d2-4", "rafa", "Very icy. Nobody had cleaned it.", "Muito. Ninguém tinha limpado."),
            L("t2l2-d2-5", "emma", "Did you go to the doctor?", "Você foi ao médico?"),
            L("t2l2-d2-6", "rafa", "Yes. As soon as I got home, I called Kate.", "Fui. Assim que cheguei em casa, liguei para a Kate.",
              note="A Kate, esposa do Tom, é médica (A1). Ela só fala na história no T8 e no T14."),
            L("t2l2-d2-7", "emma", "And did you catch the bus?", "E você pegou o ônibus?"),
            L("t2l2-d2-8", "rafa", "No. By the time I got up, it had left!", "Não. Quando eu levantei, ele já tinha ido embora!"),
        ], 3),
]

VOCAB = [
    V("v3-run-away", "run away", "fugir", "phrasal verb", "ˌrʌn əˈweɪ", "t2l2-s4",
      note="*Run away from* + lugar ou pessoa: *The dog ran away from its owner*. Passado *ran away*; particípio *run away*.", tags=["phrasal-verb"]),
    V("v3-thief", "thief", "ladrão", "substantivo", "θiːf", "t2l2-s3", note="Plural irregular: *thieves*."),
    V("v3-steal", "steal", "roubar (um objeto)", "verbo", "stiːl", "t2l2-s15",
      note="Irregular: *steal, stole, stolen*. Você rouba **o objeto** (*steal a purse*); a pessoa ou o banco é *rob*."),
    V("v3-witness", "witness", "testemunha", "substantivo", "ˈwɪtnəs", "t2l2-s7"),
    V("v3-headline", "headline", "manchete", "substantivo", "ˈhedlaɪn", "t2l2-s11"),
    V("v3-crash", "crash", "batida, acidente (de carro)", "substantivo", "kræʃ", "t2l2-s10", note="*A car crash*. Também é verbo: *crash into a tree*."),
    V("v3-slip", "slip", "escorregar", "verbo", "slɪp", "t2l2-s1", note="Passado com consoante dobrada: *slipped*."),
    V("v3-icy", "icy", "congelado, com gelo", "adjetivo", "ˈaɪsi", "t2l2-s2"),
    V("v3-sidewalk", "sidewalk", "calçada", "substantivo", "ˈsaɪdwɔːk", "t2l2-s2", note="Americano. No britânico, *pavement*."),
    V("v3-chase", "chase", "perseguir, correr atrás", "verbo", "tʃeɪs", "t2l2-s5"),
    V("v3-catch", "catch", "pegar, apanhar", "verbo", "kætʃ", "t2l2-d1-7",
      note="Irregular: *catch, caught, caught*. *Catch a thief*, *catch the bus* (conseguir pegar), *catch a cold*."),
    V("v3-lobby", "lobby", "saguão, recepção (de prédio ou hotel)", "substantivo", "ˈlɑːbi", "t2l2-s16"),
]

GRAMMAR = [
    G("g-tres-passados", "Os três passados juntos", 7, [
        T("Uma boa história no passado usa três tempos, cada um com uma função:\n\n"
          "- **past continuous** (*was/were* + -ing): o **cenário**, o que estava acontecendo;\n"
          "- **past simple**: os **fatos principais**, na ordem em que aconteceram;\n"
          "- **past perfect** (*had* + particípio): o que tinha acontecido **antes**."),
        TB(["Função", "Tempo", "Exemplo"],
           [["cenário", "past continuous", "The guests were having breakfast."],
            ["fatos em sequência", "past simple", "A thief came in and stole a purse."],
            ["antes da história", "past perfect", "A witness had seen everything."]]),
        EX("t2l2-s1"), EX("t2l2-s8"), EX("t2l2-s7"), EX("t2l2-s2"),
        WARN("✗ *While the guests had breakfast, the thief was coming in.* → ✓ *While the guests **were having** breakfast, the thief **came** in.*\n\n"
             "O cenário longo fica no contínuo; o fato curto que interrompe fica no simples."),
        TIP("Verbos irregulares desta lição: *steal → stole*, *catch → caught*, *run → ran* (particípio *run*)."),
    ], practice=["e1", "e2", "e3", "e9"], variations=[
        VAR("var-tres-passados", "Os três passados", "Tempo", [
            ("continuous + simple", "t2l2-s1"), ("cenário com while", "t2l2-s8"), ("past perfect", "t2l2-s7"), ("past perfect negativo", "t2l2-s2")]),
    ]),
    G("g-as-soon-as", "As soon as, after e before na sequência", 5, [
        T("Três conectores para ordenar fatos no passado:\n\n"
          "- **as soon as** = assim que: *He ran away as soon as he saw the police.*\n"
          "- **after** = depois que: *After the police had left, Sam made coffee.*\n"
          "- **before** = antes que: *Before the police arrived, the thief had run away.*\n\n"
          "Com *after* e *before*, a ordem já fica clara, então o *past perfect* é opcional: *After the police left…* também está certo. "
          "Com *before*, ele dá ênfase ao que já estava pronto."),
        EX("t2l2-s4"), EX("t2l2-s9"), EX("t2l2-s14"), EX("t2l2-s13"),
        WARN("✗ *As soon as I had got home, I was calling my mother.* → ✓ *As soon as I got home, I called my mother.*\n\nDois fatos rápidos em sequência: *past simple* nos dois."),
        CULT("Nos jornais americanos, as manchetes (*headlines*) usam o presente para fatos do passado: *Thief Steals Purse in Hotel Lobby*. É o chamado \"presente de manchete\"."),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I ___ to work when I slipped on the ice.", ["was walking", "walked", "had walked"], 0,
       "Cenário interrompido: *past continuous*."),
    FB("e2", "grammar", "Complete: \"Uma testemunha tinha visto tudo.\"", "A witness [[1]] seen everything from the café.", [["had"]],
       "Antes da história: *had* + particípio."),
    MC("e3", "grammar", "Complete a frase.", "While the guests were having breakfast, the thief ___ in.", ["came", "was coming", "had come"], 0,
       "O fato curto que interrompe o cenário: *past simple*."),
    MC("e4", "grammar", "Complete a frase.", "He ran away ___ he saw the police.", ["as soon as", "while", "during"], 0,
       "*As soon as* = assim que."),
    MC("e5", "grammar", "Complete a frase.", "Before the police arrived, the thief ___.", ["had run away", "has run away", "was run away"], 0,
       "Já estava feito antes da chegada da polícia: *had run away*."),
    MC("e6", "vocabulary", "O que significa *run away* na frase?", "The dog ran away from its owner in the park.", ["fugiu", "correu na pista", "voltou correndo"], 0,
       "*Run away* = fugir."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "A ___ stole a purse in the hotel lobby.", ["thief", "witness", "headline"], 0, "*Thief* = ladrão."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "The ___ was icy, and nobody had cleaned it.", ["sidewalk", "lobby", "crash"], 0, "*Sidewalk* = calçada."),
    ORD("e9", "Monte a frase: \"Enquanto os hóspedes tomavam café da manhã, o ladrão entrou.\"", sentence="t2l2-s8", distractors=["had"]),
    LS("e10", "Qual frase você ouviu?", "t2l2-s14", "choose_text",
       ["Before the police arrived, the thief had run away.", "Before the police arrived, the thief ran away.", "After the police arrived, the thief had run away."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l2-s6", "choose_translation",
       ["A polícia pegou o ladrão uma hora depois.", "A polícia chegou uma hora antes.", "O ladrão fugiu da polícia por uma hora."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l2-s4", "dictation", accept=["He ran away as soon as he saw the police."], use=P),
]

LESSON = lesson(
    "intermediario-t2-l2", TOPIC, "Os três passados juntos",
    "Past simple, past continuous e past perfect na mesma história, as soon as, after e before, e o vocabulário de notícias e imprevistos.",
    ["Combinar os três passados numa história", "Ordenar fatos com as soon as, after e before",
     "Entender e contar uma notícia curta", "Falar de roubos, quedas e acidentes do dia"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
