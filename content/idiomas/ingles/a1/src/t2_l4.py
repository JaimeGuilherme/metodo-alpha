from alpha import *

TOPIC = "basico-t2"

SENTENCES = [
    S("t2l4-s1", "This is my bag.", "Esta é a minha bolsa.", highlight=["my"]),
    S("t2l4-s2", "Is this your wallet?", "Esta é a sua carteira?", highlight=["your"]),
    S("t2l4-s3", "Yes, it is. Thank you!", "Sim, é. Obrigado!"),
    S("t2l4-s4", "Tom's car is new.", "O carro do Tom é novo.", highlight=["Tom's"]),
    S("t2l4-s5", "Emma's umbrella is here.", "O guarda-chuva da Emma está aqui.", highlight=["Emma's"]),
    S("t2l4-s6", "Tom? His phone is here.", "O Tom? O celular dele está aqui.", highlight=["His"]),
    S("t2l4-s7", "Emma? Her keys are here, too.", "A Emma? As chaves dela também estão aqui.", highlight=["Her"]),
    S("t2l4-s8", "Our office is new.", "O nosso escritório é novo.", highlight=["Our"]),
    S("t2l4-s9", "Their tickets are here.", "Os ingressos deles estão aqui.", highlight=["Their"]),
    S("t2l4-s10", "Here you are.", "Aqui está.", note="Ao entregar algo a alguém. Também se diz *Here you go.*"),
    S("t2l4-s11", "Is this Linda's book?", "Este é o livro da Linda?"),
    S("t2l4-s12", "No, it isn't. It's Sam's book.", "Não, não é. É o livro do Sam."),
    S("t2l4-s13", "Where are my glasses?", "Onde estão os meus óculos?"),
    S("t2l4-s14", "That's Bia's cup, and this is my cup.", "Aquela é a xícara da Bia, e esta é a minha."),
    S("t2l4-s15", "Emma? Her watch is new.", "A Emma? O relógio dela é novo."),
    S("t2l4-s16", "Tom and Emma are here. Their bags are here, too.", "O Tom e a Emma estão aqui. As bolsas deles também estão aqui."),
    S("t2l4-s17", "The laptop is new, and its bag is new, too.", "O laptop é novo, e a bolsa dele também é nova.", highlight=["its"]),
]

SITUATIONS = [
    SIT("t2l4-d1", "As coisas do Tom",
        "Depois da reunião, a Bia e a Emma encontram objetos esquecidos na sala.",
        [
            L("t2l4-d1-1", "bia", "Emma, is this your umbrella?", "Emma, este é o seu guarda-chuva?"),
            L("t2l4-d1-2", "emma", "No, it isn't. It's Tom's umbrella.", "Não, não é. É o guarda-chuva do Tom."),
            L("t2l4-d1-3", "bia", "And these keys? Are they Tom's keys, too?", "E estas chaves? Também são do Tom?"),
            L("t2l4-d1-4", "emma", "Yes, they are. And that's his wallet!", "Sim, são. E aquela é a carteira dele!"),
            L("t2l4-d1-5", "bia", "Tom! Your keys, your wallet and your umbrella!", "Tom! As suas chaves, a sua carteira e o seu guarda-chuva!"),
            L("t2l4-d1-6", "tom", "Oh! Thank you, Bia.", "Ah! Obrigado, Bia."),
            L("t2l4-d1-7", "bia", "Here you are.", "Aqui está."),
            L("t2l4-d1-8", "tom", "And where are my glasses?", "E onde estão os meus óculos?"),
            L("t2l4-d1-9", "emma", "Look at this, Tom! Your glasses!", "Olhe isto, Tom! Os seus óculos!"),
            L("t2l4-d1-10", "tom", "Oh, sorry! Thank you, team.", "Ah, desculpem! Obrigado, equipe."),
        ], 2),
    SIT("t2l4-d2", "De quem é a xícara?",
        "No café, o Sam entrega os pedidos da equipe.",
        [
            L("t2l4-d2-1", "sam", "Bia! Is this your cup?", "Bia! Esta xícara é sua?"),
            L("t2l4-d2-2", "bia", "No, it isn't. That's my cup.", "Não, não é. Aquela é a minha."),
            L("t2l4-d2-3", "sam", "OK. And this cup? Is it Emma's?", "Certo. E esta xícara? É da Emma?"),
            L("t2l4-d2-4", "bia", "Yes, it is. Thank you, Sam!", "Sim, é. Obrigada, Sam!"),
            L("t2l4-d2-5", "sam", "Here you are.", "Aqui está."),
        ], 1),
]

VOCAB = [
    V("v-bag", "bag", "bolsa, sacola, mochila", "substantivo", "bæɡ", "t2l4-s1",
      note="/æ/ é um \"é\" bem aberto, com a boca abrindo para baixo: \"bég\". Termina em /ɡ/, sem \"i\": não é \"bégui\"."),
    V("v-key", "key", "chave", "substantivo", "kiː", "t2l4-s7", note="Soa \"kii\": o *e* e o *y* formam um \"i\" longo."),
    V("v-wallet", "wallet", "carteira (de dinheiro)", "substantivo", "ˈwɑːlɪt", "t2l4-s2"),
    V("v-phone", "phone", "telefone, celular", "substantivo", "foʊn", "t2l4-s6",
      note="Celular também é *cell phone* (EUA) ou *mobile phone* (Reino Unido); no dia a dia, só *phone*."),
    V("v-umbrella", "umbrella", "guarda-chuva", "substantivo", "ʌmˈbrelə", "t2l4-s5", note="Começa com vogal → *an umbrella*."),
    V("v-watch", "watch", "relógio (de pulso)", "substantivo", "wɑːtʃ", "t2l4-s15",
      note="Relógio de parede é *clock*. Como verbo, *watch* = assistir (Tópico 4)."),
    V("v-book", "book", "livro", "substantivo", "bʊk", "t2l4-s11"),
    V("v-car", "car", "carro", "substantivo", "kɑːr", "t2l4-s4", note="O *r* final do inglês americano é pronunciado, com a língua curvada para trás."),
    V("v-glasses", "glasses", "óculos", "substantivo (plural)", "ˈɡlæsɪz", "t2l4-s13",
      note="Sempre no plural: *my glasses **are**…* Também significa \"copos de vidro\"; o contexto decide."),
    V("v-cup", "cup", "xícara, copo (de café)", "substantivo", "kʌp", "t2l4-s14", note="/ʌ/ é um \"â\" curto: \"kâp\"."),
    V("v-ticket", "ticket", "ingresso, passagem, bilhete", "substantivo", "ˈtɪkɪt", "t2l4-s9"),
    V("v-here-you-are", "Here you are.", "Aqui está. (ao entregar algo)", "expressão", "ˌhɪr juː ˈɑːr", "t2l4-s10"),
]

GRAMMAR = [
    G("g-possessivos", "Possessivos: my, your, his, her…", 6, [
        T("O possessivo vem **antes** do substantivo e não muda com plural ou gênero da coisa: *my bag*, *my bags*."),
        TB(["Pessoa", "Possessivo", "Exemplo"],
           [["I", "my (meu, minha)", "my bag"], ["you", "your (seu, sua; de vocês)", "your wallet"], ["he", "his (dele)", "his phone"],
            ["she", "her (dela)", "her keys"], ["it", "its (dele, dela: coisa)", "its bag"], ["we", "our (nosso, nossa)", "our office"],
            ["they", "their (deles, delas)", "their tickets"]]),
        EX("t2l4-s6"), EX("t2l4-s7"), EX("t2l4-s8"), EX("t2l4-s9"),
        WARN("Em português, \"seu/sua\" concorda com a **coisa**. Em inglês, *his* e *her* concordam com o **dono**:\n\n"
             "- A bolsa da Emma: ✗ *his bag* → ✓ ***her** bag* (a Emma é mulher).\n"
             "- O carro do Tom: ✓ ***his** car* (o Tom é homem).\n\n"
             "E não confunda *its* (dele, de uma coisa) com *it's* (= *it is*)."),
        TIP("**Pronúncia:** o *h* de *his* e *her* é aspirado, um sopro leve. Não é o \"r\" de \"rato\": *his* não soa \"ris\"."),
    ], practice=["e1", "e2", "e4"]),
    G("g-genitivo", "O 's: o carro do Tom", 4, [
        T("Para dizer de quem é algo, acrescente **'s** ao dono e coloque a coisa depois: *Tom's car* = o carro do Tom."),
        PAT("Posse", "<dono>'s", "<coisa>"),
        EX("t2l4-s4"), EX("t2l4-s5"), EX("t2l4-s12"),
        WARN("✗ *the car of Tom* → ✓ *Tom's car*. A ordem é a contrária da do português."),
    ], practice=["e3", "e5"]),
    G("g-is-this-your", "Is this your…? e Here you are", 3, [
        T("Para devolver algo, pergunte **Is this your…?** (ou *Are these your…?* no plural). Ao entregar, diga **Here you are.**"),
        EX("t2l4-s2"), EX("t2l4-s3"), EX("t2l4-s10"),
    ], practice=["e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "A bolsa é da Emma. Complete.", "Emma and ___ bag.", ["her", "his", "their"], 0,
       "O possessivo concorda com o **dono**: Emma → *her*."),
    MC("e2", "grammar", "O carro é do Tom. Complete.", "Tom and ___ car.", ["his", "her", "its"], 0),
    FB("e3", "grammar", "Complete: \"É o carro do Tom.\"", "It's [[1]] car.", [["Tom's"]]),
    FB("e4", "grammar", "Complete: \"O nosso escritório é novo.\"", "[[1]] office is new.", [["Our"]]),
    MC("e5", "grammar", "Qual é a forma natural em inglês?", "O carro do Tom é novo.",
       ["Tom's car is new.", "The car of Tom is new.", "Tom car is new."], 0, "Posse com *'s*: *Tom's car*."),
    MC("e6", "vocabulary", "Você devolve a carteira a alguém. O que diz?", "Escolha a frase.",
       ["Here you are.", "Nice to meet you.", "Come in."], 0),
    ORD("e7", "Monte a pergunta: \"Esta é a sua carteira?\"", sentence="t2l4-s2"),
    LS("e8", "Qual frase você ouviu?", "t2l4-s12", "choose_text",
       ["No, it isn't. It's Sam's book.", "No, it isn't. It's Tom's book.", "Yes, it is. It's Sam's book."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t2l4-s16", "choose_translation",
       ["O Tom e a Emma estão aqui. As bolsas deles também estão aqui.", "O Tom e a Emma estão aqui. As bolsas dela também estão aqui.",
        "O Tom e a Emma não estão aqui. As bolsas deles estão aqui."], 0),
    MC("e10", "vocabulary", "O que significa *glasses* nesta frase?", "Where are my glasses?", ["óculos", "bolsas", "relógios"], 0),
    MC("e11", "vocabulary", "Qual palavra é \"guarda-chuva\"?", "guarda-chuva", ["umbrella", "wallet", "ticket"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l4-s4", "dictation", accept=["Tom's car is new.", "Toms car is new."]),
    ORD("e13", "Monte a frase: \"Aquela é a xícara da Bia, e esta é a minha.\"", sentence="t2l4-s14", use=P),
]

LESSON = lesson(
    "basico-t2-l4", TOPIC, "Possessivos",
    "My, your, his, her, its, our, their, o 's (Tom's car) e como devolver objetos com Is this your…? e Here you are.",
    ["Usar os possessivos concordando com o dono", "Indicar posse com 's", "Perguntar Is this your…? e entregar com Here you are"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
