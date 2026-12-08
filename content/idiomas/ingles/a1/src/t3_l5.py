from alpha import *

TOPIC = "basico-t3"
ADDR_TTS = "twelve Clark Street, apartment three"

SENTENCES = [
    S("t3l5-s1", "What's your address?", "Qual é o seu endereço?"),
    S("t3l5-s2", "My address is 12 Clark Street, Apartment 3.", "O meu endereço é Clark Street, 12, apartamento 3.",
      tts=f"My address is {ADDR_TTS}."),
    S("t3l5-s3", "The bank is on the corner.", "O banco fica na esquina."),
    S("t3l5-s4", "The station is two blocks from here.", "A estação fica a dois quarteirões daqui."),
    S("t3l5-s5", "Is it far? No, it isn't.", "É longe? Não, não é."),
    S("t3l5-s6", "Look at the map.", "Olhe o mapa."),
    S("t3l5-s7", "The museum is far. Go by subway.", "O museu é longe. Vá de metrô."),
]

SITUATIONS = [
    SIT("t3l5-d1", "Qual é o seu endereço?",
        "O Rafa liga do Brasil de novo. Ele quer mandar uma encomenda para a Bia.",
        [
            L("t3l5-d1-1", "rafa", "Bia, what's your address?", "Bia, qual é o seu endereço?"),
            L("t3l5-d1-2", "bia", "It's 12 Clark Street, Apartment 3, Chicago.", "É Clark Street, 12, apartamento 3, Chicago.",
              tts="It's twelve Clark Street, apartment three, Chicago."),
            L("t3l5-d1-3", "rafa", "Twelve Clark Street. Is it far from the station?", "Clark Street, 12. É longe da estação?"),
            L("t3l5-d1-4", "bia", "No, it isn't. The subway station is two blocks from my apartment.",
              "Não, não é. A estação de metrô fica a dois quarteirões do meu apartamento."),
            L("t3l5-d1-5", "rafa", "Is there a supermarket near your apartment?", "Tem um supermercado perto do seu apartamento?"),
            L("t3l5-d1-6", "bia", "Yes, there is. It's on the corner, next to the bank. And Sam's café is on my street, too.",
              "Tem, sim. Fica na esquina, ao lado do banco. E o café do Sam também fica na minha rua."),
            L("t3l5-d1-7", "rafa", "OK! Thank you, Bia.", "Beleza! Obrigado, Bia."),
        ], 2),
    SIT("t3l5-d2", "O meu bairro",
        "Texto narrado: a mensagem que a Bia escreve para a família, com um mapa do bairro em anexo.",
        [
            L("t3l5-d2-1", "bia", "My apartment is on Clark Street.", "O meu apartamento fica na Clark Street."),
            L("t3l5-d2-2", "bia", "It's small, and there's one bedroom.", "É pequeno, e tem um quarto."),
            L("t3l5-d2-3", "bia", "There's a café on my street. It's Sam's café!", "Tem um café na minha rua. É o café do Sam!"),
            L("t3l5-d2-4", "bia", "The supermarket is on the corner, next to the bank.", "O supermercado fica na esquina, ao lado do banco."),
            L("t3l5-d2-5", "bia", "The subway station is two blocks from my apartment.", "A estação de metrô fica a dois quarteirões do meu apartamento."),
            L("t3l5-d2-6", "bia", "The museum is far from my apartment. It's three stops by subway.", "O museu é longe do meu apartamento. São três paradas de metrô."),
            L("t3l5-d2-7", "bia", "Look at the map!", "Olhem o mapa!"),
        ], 2),
]

VOCAB = [
    V("v-corner", "corner", "esquina; canto", "substantivo", "ˈkɔːrnɚ", "t3l5-s3", note="*On the corner* = na esquina; *in the corner* = no canto (de uma sala)."),
    V("v-block", "block", "quarteirão", "substantivo", "blɑːk", "t3l5-s4",
      note="Nas cidades americanas, a distância se conta em quarteirões: *two blocks from here*."),
    V("v-address", "address", "endereço", "substantivo", "ˈædres", "t3l5-s1", note="Com dois *d* e dois *s* em inglês."),
    V("v-far", "far", "longe", "adjetivo / advérbio", "fɑːr", "t3l5-s5", note="*Far from* = longe de. O contrário é *near* (perto)."),
    V("v-subway", "subway", "metrô", "substantivo", "ˈsʌbweɪ", "t3l5-s7", note="No Reino Unido, *the underground* (ou *the Tube*, em Londres)."),
    V("v-map", "map", "mapa", "substantivo", "mæp", "t3l5-s6", note="/æ/ aberto e /p/ final seco: \"mép\"."),
]

GRAMMAR = [
    G("g-endereco", "Endereço americano", 4, [
        T("Nos EUA, o endereço começa pelo **número**, depois vem a rua e, por fim, o apartamento: **12 Clark Street, Apartment 3** (abreviado: *Apt. 3*)."),
        EX("t3l5-s1"), EX("t3l5-s2"),
        TIP("O número do endereço é dito como número normal (*twelve Clark Street*). Nos endereços com 3 ou 4 algarismos, ele se lê em blocos de dois (*1420* = *fourteen twenty*), como você vai ver quando chegarem os números maiores."),
        CULT("Distância em cidade americana se mede em **quarteirões** (*blocks*): *The station is two blocks from here.*"),
    ], practice=["e1", "e2"]),
    G("g-revisao-t3", "Descrever o bairro", 5, [
        T("Tudo do Tópico 3 numa descrição: **there is/are** para o que existe, **preposições** para a posição, **near/far** para a distância e o **imperativo** para o caminho."),
        EX("t3l5-s3"), EX("t3l5-s4"), EX("t3l5-s5"), EX("t3l5-s7"),
        WARN("Distância com *from*: ✗ *far of the station* → ✓ *far **from** the station*."),
    ], practice=["e3", "e4"]),
]

PASSAGE = ("My apartment is on Clark Street. It's small, and there's one bedroom. There's a café on my street. "
           "The supermarket is on the corner, next to the bank. The subway station is two blocks from my apartment. "
           "The museum is far from my apartment.")

EXERCISES = [
    MC("e1", "grammar", "Como é o endereço no formato americano?", "Escolha o endereço.",
       ["12 Clark Street, Apartment 3", "Clark Street 12, Apartment 3", "Apartment 3, Street Clark, 12"], 0,
       "Nos EUA: **número + rua**, depois o apartamento."),
    FB("e2", "vocabulary", "Complete: \"Qual é o seu endereço?\"", "What's your [[1]]?", [["address"]]),
    MC("e3", "grammar", "Complete a frase.", "Is the museum far ___ here?", ["from", "of", "to"], 0),
    MC("e4", "vocabulary", "O banco fica onde duas ruas se cruzam. Ele fica…", "The bank is…", ["on the corner.", "on the block.", "on the map."], 0),
    MC("e5", "reading", "Leia o texto e responda.", "Where is the supermarket?",
       ["On the corner, next to the bank.", "On Clark Street, next to the café.", "Two blocks from the apartment."], 0, passage=PASSAGE),
    MC("e6", "reading", "Leia o texto e responda.", "Is the museum near the apartment?",
       ["No, it isn't.", "Yes, it is.", "No, there isn't."], 0, passage=PASSAGE),
    MC("e7", "reading", "Leia o texto e responda.", "Is there a café on Bia's street?",
       ["Yes, there is.", "No, there isn't.", "Yes, it is."], 0, passage=PASSAGE, expl="*There's a café on my street.* → *Yes, there is.*"),
    LS("e8", "Qual frase você ouviu?", "t3l5-s4", "choose_text",
       ["The station is two blocks from here.", "The station is three blocks from here.", "The station is two stops from here."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t3l5-s7", "choose_translation",
       ["O museu é longe. Vá de metrô.", "O museu é perto. Vá a pé.", "O museu é longe. Vá de ônibus."], 0),
    ORD("e10", "Monte a pergunta: \"É longe? Não, não é.\"", sentence="t3l5-s5"),
    MC("e11", "vocabulary", "Como se diz \"metrô\" nos EUA?", "metrô", ["subway", "train stop", "underground bus"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l5-s6", "dictation", accept=["Look at the map."], use=P),
]

LESSON = lesson(
    "basico-t3-l5", TOPIC, "Integração: um bairro novo",
    "O endereço da Bia, a distância em quarteirões e a mensagem dela sobre o bairro: tudo do Tópico 3.",
    ["Dizer e entender um endereço americano", "Falar de distância com near, far e blocks",
     "Descrever um bairro com there is/are, preposições e direções"],
    25, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
