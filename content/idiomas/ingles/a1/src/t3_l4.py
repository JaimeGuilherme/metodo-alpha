from alpha import *

TOPIC = "basico-t3"
PV = ["phrasal-verb"]

SENTENCES = [
    S("t3l4-s1", "Turn left on Main Street.", "Vire à esquerda na Main Street.", highlight=["Turn left"]),
    S("t3l4-s2", "Turn right at the bank.", "Vire à direita no banco.", highlight=["Turn right"]),
    S("t3l4-s3", "Go straight to the park.", "Siga reto até o parque.", highlight=["Go straight"]),
    S("t3l4-s4", "It's the first street on the left.", "É a primeira rua à esquerda.", highlight=["first", "on the left"]),
    S("t3l4-s5", "The station is the second street on the right.", "A estação é na segunda rua à direita.", highlight=["second"]),
    S("t3l4-s6", "Get on the bus at Main Street.", "Pegue o ônibus na Main Street.", highlight=["Get on"]),
    S("t3l4-s7", "Get off at the third stop.", "Desça no terceiro ponto.", highlight=["Get off", "third"]),
    S("t3l4-s8", "Walk to the bank and turn left.", "Vá a pé até o banco e vire à esquerda."),
    S("t3l4-s9", "Go by train. It's the third stop.", "Vá de trem. É a terceira parada.", highlight=["by train"]),
    S("t3l4-s10", "The bus stop is on the right.", "O ponto de ônibus fica à direita."),
    S("t3l4-s11", "Don't turn right. Turn left.", "Não vire à direita. Vire à esquerda."),
    S("t3l4-s12", "Is the station on the left? No, it's on the right.", "A estação fica à esquerda? Não, fica à direita."),
    S("t3l4-s13", "The second bus stop is in front of the hospital.", "O segundo ponto de ônibus fica na frente do hospital."),
]

SITUATIONS = [
    SIT("t3l4-d1", "Como chego ao museu?",
        "Domingo. A Bia quer ir ao museu e pede ajuda à Linda.",
        [
            L("t3l4-d1-1", "bia", "Linda, where is the museum?", "Linda, onde fica o museu?"),
            L("t3l4-d1-2", "linda", "Walk to Clark Street and turn left.", "Vá a pé até a Clark Street e vire à esquerda."),
            L("t3l4-d1-3", "bia", "Turn left on Clark Street. OK.", "Virar à esquerda na Clark Street. Certo."),
            L("t3l4-d1-4", "linda", "The bus stop is on the right, in front of the bank. Get on the bus at the stop.",
              "O ponto de ônibus fica à direita, na frente do banco. Pegue o ônibus no ponto."),
            L("t3l4-d1-5", "bia", "And the museum?", "E o museu?"),
            L("t3l4-d1-6", "linda", "Get off at the third stop. The museum is on the left.", "Desça no terceiro ponto. O museu fica à esquerda."),
            L("t3l4-d1-7", "bia", "The third stop, on the left. Thank you!", "Terceiro ponto, à esquerda. Obrigada!"),
        ], 2),
    SIT("t3l4-d2", "No ônibus",
        "A Bia já está no ônibus e liga para a Emma para conferir o caminho.",
        [
            L("t3l4-d2-1", "emma", "Bia, where are you?", "Bia, onde você está?"),
            L("t3l4-d2-2", "bia", "I'm on the bus. Is the museum at the second stop?", "Estou no ônibus. O museu fica no segundo ponto?"),
            L("t3l4-d2-3", "emma", "No, it isn't. Get off at the third stop.", "Não. Desça no terceiro ponto."),
            L("t3l4-d2-4", "bia", "OK. The third stop.", "Certo. O terceiro ponto."),
            L("t3l4-d2-5", "emma", "And turn right at the bank. The museum is next to the bank.",
              "E vire à direita no banco. O museu fica ao lado do banco."),
        ], 1),
]

VOCAB = [
    V("v-left", "left", "esquerda", "substantivo / advérbio", "left", "t3l4-s1", note="*Turn left* = vire à esquerda; *on the left* = à esquerda."),
    V("v-right", "right", "direita", "substantivo / advérbio", "raɪt", "t3l4-s2",
      note="*Right* também é \"certo, correto\". O *gh* é mudo: \"ráit\"."),
    V("v-go-straight", "go straight", "seguir reto", "expressão", "ˌɡoʊ ˈstreɪt", "t3l4-s3",
      note="Também se diz *go straight ahead*. O *gh* é mudo: \"streit\"."),
    V("v-bus", "bus", "ônibus", "substantivo", "bʌs", "t3l4-s6", note="/ʌ/ curto: \"bâs\". Plural: *buses*."),
    V("v-train", "train", "trem", "substantivo", "treɪn", "t3l4-s9"),
    V("v-stop", "stop", "ponto, parada (de ônibus, trem)", "substantivo", "stɑːp", "t3l4-s7",
      note="Ponto de ônibus: *bus stop*. Como verbo, *stop* = parar."),
    V("v-walk", "walk", "andar, ir a pé", "verbo", "wɑːk", "t3l4-s8",
      note="O *l* é mudo: \"wóok\". Não confunda com *work* /wɝːk/ (trabalhar)."),
    V("v-first", "first", "primeiro, primeira", "numeral ordinal", "fɝːst", "t3l4-s4", note="1st. O *first name* do T1 é o \"primeiro nome\"."),
    V("v-second", "second", "segundo, segunda", "numeral ordinal", "ˈsekənd", "t3l4-s5", note="2nd. Também é \"segundo\" de tempo."),
    V("v-third", "third", "terceiro, terceira", "numeral ordinal", "θɝːd", "t3l4-s7", note="3rd. Começa com /θ/, como *three*."),
    V("v-get-on", "get on", "embarcar, entrar (em ônibus, trem)", "phrasal verb", "ˌɡet ˈɑːn", "t3l4-s6",
      note="*Get* = chegar, pegar; *on* = em cima, para dentro. Para ônibus, trem e avião. Para carro e táxi, o normal é *get in*.", tags=PV),
    V("v-get-off", "get off", "descer, desembarcar (de ônibus, trem)", "phrasal verb", "ˌɡet ˈɑːf", "t3l4-s7",
      note="O contrário de *get on*: *Get off at the third stop.* Para carro e táxi, *get out*.", tags=PV),
]

GRAMMAR = [
    G("g-direcoes", "Dar direções com o imperativo", 6, [
        T("Direções usam o imperativo do Tópico 2: **turn left**, **turn right**, **go straight**, **walk to…**. Para dizer onde algo fica: **on the left** / **on the right**."),
        PAT("Virar", "Turn", "left / right", "on / at", "<lugar>."),
        PAT("Posição", "It's", "on the", "left / right."),
        EX("t3l4-s1"), EX("t3l4-s2"), EX("t3l4-s3"), EX("t3l4-s12"),
        WARN("- Rua com nome: *turn left **on** Main Street*. Ponto de referência: *turn right **at** the bank*.\n"
             "- ✗ *in the left* → ✓ ***on** the left*."),
        TIP("**Pronúncia:** *walk* /wɑːk/ (o *l* é mudo, \"wóok\") e *work* /wɝːk/ (com *r*, \"wêrk\") são palavras diferentes. Abra bem a boca em *walk*."),
    ], practice=["e1", "e2", "e3"]),
    G("g-transporte", "Transporte: by bus, get on, get off", 5, [
        T("Para dizer o meio de transporte, use **by** + o meio, sem artigo: *by bus*, *by train*, *by car*. Ir a pé é **walk**.\n\n"
          "Para entrar e sair do ônibus ou do trem: **get on** e **get off**."),
        EX("t3l4-s9"), EX("t3l4-s6"), EX("t3l4-s7"), EX("t3l4-s10"),
        CULT("Em Chicago, o trem urbano se chama **the L** (de *elevated*: boa parte corre em trilhos suspensos). Nas paradas, o aviso é *Doors closing*: hora de *get on* ou *get off*."),
    ], practice=["e6", "e7"]),
    G("g-ordinais-1-3", "Primeiro, segundo, terceiro", 3, [
        T("Os 3 primeiros ordinais são irregulares: **first** (1st), **second** (2nd), **third** (3rd). Eles vêm depois de *the*: *the first street*, *the third stop*. Os outros ordinais chegam no Tópico 4, com as datas."),
        EX("t3l4-s4"), EX("t3l4-s5"), EX("t3l4-s13"),
    ], practice=["e5"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "O que significa *Turn right*?", "Turn right.", ["Vire à direita.", "Vire à esquerda.", "Siga reto."], 0),
    FB("e2", "grammar", "Complete: \"É a primeira rua à esquerda.\"", "It's the first street on the [[1]].", [["left"]]),
    MC("e3", "grammar", "Complete a frase.", "The bus stop is ___ the right.", ["on", "in", "at"], 0, "Posição: ***on** the left / right*."),
    MC("e4", "vocabulary", "Como dizer \"Siga reto até o parque\"?", "Escolha a frase.",
       ["Go straight to the park.", "Turn straight to the park.", "Get on the park."], 0),
    MC("e5", "vocabulary", "Qual ordinal é *third*?", "third", ["3º (terceiro)", "1º (primeiro)", "2º (segundo)"], 0),
    FB("e6", "vocabulary", "Complete: \"Desça no terceiro ponto.\"", "Get [[1]] at the third stop.", [["off"]]),
    MC("e7", "grammar", "Como dizer \"Vá de trem\"?", "Escolha a frase.", ["Go by train.", "Go by the train.", "Go in train."], 0,
       "Meio de transporte: *by* + meio, sem artigo."),
    ORD("e8", "Monte a frase: \"Vá a pé até o banco e vire à esquerda.\"", sentence="t3l4-s8"),
    LS("e9", "Qual frase você ouviu?", "t3l4-s5", "choose_text",
       ["The station is the second street on the right.", "The station is the first street on the right.",
        "The station is the second street on the left."], 0),
    LS("e10", "O que significa a frase que você ouviu?", "t3l4-s11", "choose_translation",
       ["Não vire à direita. Vire à esquerda.", "Vire à direita. Não vire à esquerda.", "Siga reto. Vire à esquerda."], 0),
    MC("e11", "phonetic", "Em qual palavra o *l* é mudo?", "Escolha a palavra.", ["walk", "left", "plant"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l4-s6", "dictation", accept=["Get on the bus at Main Street."]),
    ORD("e13", "Monte a frase: \"O ponto de ônibus fica à direita.\"", sentence="t3l4-s10", use=P),
]

LESSON = lesson(
    "basico-t3-l4", TOPIC, "Direções e transporte",
    "Turn left, turn right, go straight, on the left/right, by bus e by train, os ordinais first, second e third e os phrasal verbs get on e get off.",
    ["Dar e entender direções simples", "Dizer o meio de transporte com by", "Usar get on e get off com ônibus e trem",
     "Usar first, second e third"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
