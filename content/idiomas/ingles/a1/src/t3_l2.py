from alpha import *

TOPIC = "basico-t3"
PV = ["phrasal-verb"]

SENTENCES = [
    S("t3l2-s1", "The lamp is on the table.", "O abajur está na mesa.", highlight=["on"]),
    S("t3l2-s2", "The plant is next to the window.", "A planta está ao lado da janela.", highlight=["next to"]),
    S("t3l2-s3", "My keys are under the sofa.", "As minhas chaves estão embaixo do sofá.", highlight=["under"]),
    S("t3l2-s4", "The picture is on the wall.", "O quadro está na parede.", highlight=["on"]),
    S("t3l2-s5", "The TV is between the window and the shelf.", "A TV está entre a janela e a prateleira.", highlight=["between"]),
    S("t3l2-s6", "Your bag is behind the door.", "A sua bolsa está atrás da porta.", highlight=["behind"]),
    S("t3l2-s7", "There's a plant in front of the window.", "Tem uma planta na frente da janela.", highlight=["in front of"]),
    S("t3l2-s8", "The books are on the shelf.", "Os livros estão na prateleira."),
    S("t3l2-s9", "Where is my phone? It's on the floor.", "Onde está o meu celular? Está no chão."),
    S("t3l2-s10", "Where are the keys? They're in the fridge!", "Onde estão as chaves? Estão na geladeira!", highlight=["in"]),
    S("t3l2-s11", "Turn on the light, please.", "Acenda a luz, por favor.", highlight=["Turn on"]),
    S("t3l2-s12", "Turn off the TV, please.", "Desligue a TV, por favor.", highlight=["Turn off"]),
    S("t3l2-s13", "Don't turn off the lamp.", "Não apague o abajur."),
]

SITUATIONS = [
    SIT("t3l2-d1", "A Linda mostra o apartamento",
        "No primeiro dia, a Linda mostra à Bia onde fica cada coisa no apartamento.",
        [
            L("t3l2-d1-1", "linda", "Bia, the light is here. Turn on the light, please.", "Bia, a luz é aqui. Acenda a luz, por favor."),
            L("t3l2-d1-2", "bia", "OK. Oh, nice!", "Certo. Ah, que legal!"),
            L("t3l2-d1-3", "linda", "The TV is next to the window, and the lamp is on the table.", "A TV está ao lado da janela, e o abajur está na mesa."),
            L("t3l2-d1-4", "bia", "Where is the fridge?", "Onde está a geladeira?"),
            L("t3l2-d1-5", "linda", "It's in the kitchen, between the window and the door.", "Está na cozinha, entre a janela e a porta."),
            L("t3l2-d1-6", "bia", "And the shelf?", "E a prateleira?"),
            L("t3l2-d1-7", "linda", "It's on the wall, behind the sofa.", "Está na parede, atrás do sofá."),
            L("t3l2-d1-8", "bia", "Thank you, Linda.", "Obrigada, Linda."),
            L("t3l2-d1-9", "linda", "And please turn off the TV and the lights.", "E, por favor, desligue a TV e as luzes.",
              note="*Turn off* serve para aparelhos e para luzes: desligar, apagar."),
        ], 2),
    SIT("t3l2-d2", "Cadê as chaves?",
        "Segunda de manhã, antes do trabalho. A Emma passou para buscar a Bia.",
        [
            L("t3l2-d2-1", "bia", "Where are my keys?", "Onde estão as minhas chaves?"),
            L("t3l2-d2-2", "emma", "Are they in your bag?", "Estão na sua bolsa?"),
            L("t3l2-d2-3", "bia", "No, they aren't.", "Não, não estão."),
            L("t3l2-d2-4", "emma", "Look! They're under the sofa.", "Olhe! Estão embaixo do sofá."),
            L("t3l2-d2-5", "bia", "Oh, thank you, Emma!", "Ah, obrigada, Emma!"),
            L("t3l2-d2-6", "emma", "And your phone is on the floor!", "E o seu celular está no chão!"),
        ], 1),
]

VOCAB = [
    V("v-lamp", "lamp", "abajur, luminária", "substantivo", "læmp", "t3l2-s1",
      note="Não é \"lâmpada\" (a lâmpada é *light bulb*). Termina em /p/: \"lémp\", sem \"i\" no fim."),
    V("v-light", "light", "luz", "substantivo", "laɪt", "t3l2-s11", note="O *gh* é mudo: \"láit\"."),
    V("v-tv", "TV", "TV, televisão", "substantivo", "ˌtiːˈviː", "t3l2-s12", note="Soletrado à americana: T /tiː/ + V /viː/."),
    V("v-fridge", "fridge", "geladeira", "substantivo", "frɪdʒ", "t3l2-s10", note="Forma curta de *refrigerator*."),
    V("v-shelf", "shelf", "prateleira", "substantivo", "ʃelf", "t3l2-s8", note="Plural irregular: *shelves*."),
    V("v-picture", "picture", "quadro, imagem, foto", "substantivo", "ˈpɪktʃɚ", "t3l2-s4"),
    V("v-plant", "plant", "planta", "substantivo", "plænt", "t3l2-s2", note="/æ/ aberto: \"plént\"."),
    V("v-window", "window", "janela", "substantivo", "ˈwɪndoʊ", "t3l2-s2"),
    V("v-floor", "floor", "chão; andar (de prédio)", "substantivo", "flɔːr", "t3l2-s9",
      note="Também é \"andar\": *the second floor*. Nos EUA, o térreo é o *first floor*."),
    V("v-wall", "wall", "parede, muro", "substantivo", "wɔːl", "t3l2-s4"),
    V("v-turn-on", "turn on", "ligar (aparelho); acender (luz)", "phrasal verb", "ˌtɝːn ˈɑːn", "t3l2-s11",
      note="*Turn* = girar; *on* = ligado. Vale para luz, TV, computador: *Turn on the light.*", tags=PV),
    V("v-turn-off", "turn off", "desligar (aparelho); apagar (luz)", "phrasal verb", "ˌtɝːn ˈɑːf", "t3l2-s12",
      note="O contrário de *turn on*: *off* = desligado. *Turn off the TV.*", tags=PV),
]

GRAMMAR = [
    G("g-preposicoes-lugar", "Preposições de lugar", 7, [
        T("O \"em\" do português se divide em inglês: **in** (dentro) e **on** (em cima, encostado numa superfície). As outras preposições dizem a posição exata."),
        TB(["Preposição", "Sentido", "Exemplo"],
           [["in", "dentro de", "in the fridge"], ["on", "em cima de; na (parede, chão)", "on the table, on the wall"],
            ["under", "embaixo de", "under the sofa"], ["next to", "ao lado de", "next to the window"],
            ["behind", "atrás de", "behind the door"], ["in front of", "na frente de", "in front of the window"],
            ["between", "entre (duas coisas)", "between the window and the shelf"]]),
        EX("t3l2-s1"), EX("t3l2-s3"), EX("t3l2-s5"), EX("t3l2-s6"), EX("t3l2-s7"),
        WARN("- Parede e chão levam **on**: ✗ *in the wall* → ✓ *on the wall*; ✓ *on the floor*.\n"
             "- ✗ *next of the window* → ✓ *next to the window*.\n"
             "- ✗ *in front the window* → ✓ *in front **of** the window*."),
        TIP("**Pronúncia:** nada de \"i\" no fim das palavras: *lamp* (não \"lémpi\"), *bed* (não \"bédi\"), *shelf* (não \"shélfi\")."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-where-is", "Onde está? Where is / Where are", 4, [
        PAT("Pergunta", "Where is / Where are", "<coisa>?"),
        PAT("Resposta", "It's / They're", "<preposição>", "<lugar>."),
        EX("t3l2-s9"), EX("t3l2-s10"),
        T("No singular, *It's…*; no plural, *They're…* (*keys*, *books*, *glasses*)."),
    ], practice=["e6"]),
    G("g-turn-on-off", "Phrasal verbs: turn on e turn off", 3, [
        T("Dois phrasal verbs para aparelhos e luzes: **turn on** (ligar, acender) e **turn off** (desligar, apagar). No A1, use sempre na ordem *turn on* + o aparelho."),
        EX("t3l2-s11"), EX("t3l2-s12"), EX("t3l2-s13"),
        CULT("Em casas e escritórios americanos, é comum um aviso perto da porta: *Please turn off the lights.*"),
    ], practice=["e8", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "O abajur está em cima da mesa. Complete.", "The lamp is ___ the table.", ["on", "in", "under"], 0),
    MC("e2", "grammar", "As chaves estão dentro da geladeira. Complete.", "The keys are ___ the fridge.", ["in", "on", "between"], 0),
    FB("e3", "grammar", "Complete: \"A planta está ao lado da janela.\"", "The plant is [[1]] the window.", [["next to"]]),
    MC("e4", "grammar", "O quadro está na parede. Complete.", "The picture is ___ the wall.", ["on", "in", "next"], 0,
       "Parede é superfície → **on**."),
    FB("e5", "grammar", "Complete: \"A TV está entre a janela e a prateleira.\"", "The TV is [[1]] the window and the shelf.", [["between"]]),
    MC("e6", "grammar", "Complete a pergunta.", "Where ___ my glasses?", ["are", "is", "am"], 0, "*Glasses* é plural → *Where **are**…?*"),
    ORD("e7", "Monte a frase: \"A sua bolsa está atrás da porta.\"", sentence="t3l2-s6"),
    MC("e8", "vocabulary", "Está escuro. O que você pede?", "Escolha a frase.",
       ["Turn on the light, please.", "Turn off the light, please.", "Sit down, please."], 0),
    FB("e9", "vocabulary", "Complete: \"Desligue a TV, por favor.\"", "Turn [[1]] the TV, please.", [["off"]]),
    LS("e10", "Qual frase você ouviu?", "t3l2-s7", "choose_text",
       ["There's a plant in front of the window.", "There's a plant behind the window.", "There's a lamp in front of the window."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l2-s3", "choose_translation",
       ["As minhas chaves estão embaixo do sofá.", "As minhas chaves estão em cima do sofá.", "As minhas chaves estão atrás do sofá."], 0),
    MC("e12", "vocabulary", "O que significa *lamp*?", "lamp", ["abajur", "lâmpada", "lâmina"], 0,
       "*Lamp* é o abajur (a luminária). A lâmpada é *light bulb*."),
    LS("e13", "Escreva a frase que você ouviu.", "t3l2-s11", "dictation", accept=["Turn on the light, please."], use=P),
]

LESSON = lesson(
    "basico-t3-l2", TOPIC, "Onde está?",
    "As preposições de lugar (in, on, under, next to, behind, in front of, between), Where is/are…? e os phrasal verbs turn on e turn off.",
    ["Dizer onde as coisas estão com as preposições de lugar", "Perguntar Where is…? / Where are…?",
     "Ligar e desligar aparelhos com turn on e turn off"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
