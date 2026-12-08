from alpha import *

TOPIC = "basico-t6"

SENTENCES = [
    S("t6l2-s1", "I'd like a coffee, please.", "Eu queria um café, por favor.", highlight=["I'd like"], literal="Eu gostaria de um café, por favor."),
    S("t6l2-s2", "Can I have a large coffee, please?", "Me vê um café grande, por favor?", highlight=["Can I have"], literal="Posso ter um café grande, por favor?"),
    S("t6l2-s3", "Would you like some milk?", "Você quer leite?", highlight=["Would you like"], literal="Você gostaria de algum leite?"),
    S("t6l2-s4", "No sugar, thank you.", "Sem açúcar, obrigado."),
    S("t6l2-s5", "Is that for here or to go?", "É para comer aqui ou para viagem?"),
    S("t6l2-s6", "To go, please.", "Para viagem, por favor.", highlight=["To go"]),
    S("t6l2-s7", "For here, please.", "Para comer aqui, por favor.", highlight=["For here"]),
    S("t6l2-s8", "I'd like a medium tea.", "Eu queria um chá médio."),
    S("t6l2-s9", "Can I have an apple juice, please?", "Me vê um suco de maçã, por favor?"),
    S("t6l2-s10", "Tom drinks coffee with milk and sugar.", "O Tom toma café com leite e açúcar."),
    S("t6l2-s11", "Would you like a cookie? No, thank you.", "Você quer um biscoito? Não, obrigado."),
    S("t6l2-s12", "A sandwich and a small coffee, please.", "Um sanduíche e um café pequeno, por favor."),
    S("t6l2-s13", "What would you like?", "O que você vai querer?", literal="O que você gostaria?"),
    S("t6l2-s14", "I'd like a cup of tea.", "Eu queria uma xícara de chá."),
]

SITUATIONS = [
    SIT("t6l2-d1", "O café de sempre",
        "Oito e meia da manhã, no café do Sam, embaixo do prédio da Bia.",
        [
            L("t6l2-d1-1", "sam", "Good morning, Bia! What would you like?", "Bom dia, Bia! O que vai ser?"),
            L("t6l2-d1-2", "bia", "Good morning, Sam! I'd like a large coffee, please.", "Bom dia, Sam! Eu queria um café grande, por favor."),
            L("t6l2-d1-3", "sam", "Would you like some milk?", "Quer leite?"),
            L("t6l2-d1-4", "bia", "Yes, please. No sugar, thank you.", "Quero, sim. Sem açúcar, obrigada."),
            L("t6l2-d1-5", "sam", "For here or to go?", "Para tomar aqui ou para viagem?"),
            L("t6l2-d1-6", "bia", "To go, please. I start work at nine.", "Para viagem, por favor. Eu começo a trabalhar às nove."),
            L("t6l2-d1-7", "sam", "Here you are.", "Aqui está."),
        ], 2),
    SIT("t6l2-d2", "O primeiro café do Rafa",
        "Sábado de manhã. O Rafa vai sozinho ao café do Sam pela primeira vez.",
        [
            L("t6l2-d2-1", "rafa", "Hi, Sam! Can I have a coffee and a sandwich, please?", "Oi, Sam! Me vê um café e um sanduíche, por favor?",
              note="O Rafa quase disse *Give me a coffee*, tradução de \"me dá um café\". Em inglês, isso soa rude. *Can I have…?* e *I'd like…* são o jeito normal de pedir."),
            L("t6l2-d2-2", "sam", "A small, medium or large coffee?", "Café pequeno, médio ou grande?"),
            L("t6l2-d2-3", "rafa", "Medium, please.", "Médio, por favor."),
            L("t6l2-d2-4", "sam", "Would you like a cookie, too?", "Quer um biscoito também?"),
            L("t6l2-d2-5", "rafa", "No, thank you. For here, please.", "Não, obrigado. Para comer aqui, por favor."),
            L("t6l2-d2-6", "sam", "OK. Here you are, Rafa.", "Beleza. Aqui está, Rafa."),
        ], 2),
]

VOCAB = [
    V("v-coffee", "coffee", "café (a bebida)", "substantivo", "ˈkɑːfi", "t6l2-s1",
      note="O lugar é *café* (T3). Pronúncia: \"CÁ-fi\". No pedido, *a coffee* = um copo de café."),
    V("v-tea", "tea", "chá", "substantivo", "tiː", "t6l2-s8", note="Soa igual à letra T: \"tí\"."),
    V("v-milk", "milk", "leite", "substantivo (incontável)", "mɪlk", "t6l2-s3", note="Incontável: *some milk*. O *l* final soa como \"u\": \"míuk\"."),
    V("v-juice", "juice", "suco", "substantivo", "dʒuːs", "t6l2-s9", note="\"djús\". *Apple juice* = suco de maçã (o sabor vem antes)."),
    V("v-sugar", "sugar", "açúcar", "substantivo (incontável)", "ˈʃʊɡɚ", "t6l2-s4", note="Começa com som de *sh*: \"CHÚ-gər\"."),
    V("v-sandwich", "sandwich", "sanduíche", "substantivo", "ˈsænwɪtʃ", "t6l2-s12", note="O *d* quase some: \"SÉN-uitch\"."),
    V("v-cookie", "cookie", "biscoito doce, cookie", "substantivo", "ˈkʊki", "t6l2-s11", note="No Reino Unido, *biscuit*."),
    V("v-medium", "medium", "médio (tamanho)", "adjetivo", "ˈmiːdiəm", "t6l2-s8", note="\"MÍ-di-əm\". Os tamanhos: *small*, *medium*, *large*."),
    V("v-large", "large", "grande (tamanho)", "adjetivo", "lɑːrdʒ", "t6l2-s2",
      note="Falso cognato: *large* é **grande**, não \"largo\" (largo = *wide*). Para tamanho de bebida e de roupa, *large* é mais comum que *big*."),
    V("v-for-here", "for here", "para comer (ou beber) aqui", "expressão", "fɚ ˈhɪr", "t6l2-s7"),
    V("v-to-go", "to go", "para viagem, para levar", "expressão", "tə ˈɡoʊ", "t6l2-s6", note="Pergunta do atendente: *For here or to go?*"),
    V("v-would-you-like", "Would you like…?", "Você quer…? Você gostaria de…?", "expressão", "wʊd jə ˈlaɪk", "t6l2-s3",
      note="Oferta educada. Responda *Yes, please.* ou *No, thank you.*"),
]

GRAMMAR = [
    G("g-id-like", "Pedir com educação: I'd like…", 5, [
        T("**I'd like** (= *I would like*) é o jeito educado de pedir: \"eu queria\", \"eu gostaria de\". Depois vem o que você quer, com *a/an* (contável) ou *some* (incontável)."),
        PAT("Pedido", "I'd like", "<a/an + item>", "please."),
        EX("t6l2-s1"), EX("t6l2-s8"), EX("t6l2-s14"),
        WARN("- ✗ *I like a coffee.* → ✓ *I'd like a coffee.* (*I like coffee* = eu gosto de café; o *'d* muda tudo)\n"
             "- ✗ *Give me a coffee.* (\"me dá um café\" soa rude em inglês) → ✓ *Can I have a coffee, please?*\n"
             "- *I want a coffee.* não é errado, mas soa seco. No balcão, prefira *I'd like* ou *Can I have*."),
        TIP("**Pronúncia:** o *'d* de *I'd like* é curtinho, quase um toque de língua: \"AID-laik\". Preste atenção: é ele que separa *I'd like* (eu queria) de *I like* (eu gosto)."),
    ], practice=["e1", "e2"]),
    G("g-can-i-have", "Can I have…? (fórmula de pedido)", 4, [
        T("**Can I have…?** é a outra fórmula de pedido mais comum no balcão: \"me vê um…?\". Por enquanto, use o bloco inteiro; o verbo *can* tem a lição própria no Tópico 8. O atendente costuma responder entregando o pedido: *Here you are.* (T2)."),
        PAT("Pedido", "Can I have", "<a/an + item>", "please?"),
        EX("t6l2-s2"), EX("t6l2-s9"),
    ], practice=["e3", "e8"]),
    G("g-would-you-like", "Would you like…? e For here or to go?", 5, [
        T("O atendente oferece com **Would you like…?** (você quer…?). Nas ofertas, o inglês usa **some** mesmo na pergunta: *Would you like **some** milk?* "
          "Responda **Yes, please.** ou **No, thank you.**\n\nPara saber se você vai comer ali ou levar: **For here or to go?**"),
        EX("t6l2-s3"), EX("t6l2-s11"), EX("t6l2-s13"), EX("t6l2-s5"),
        WARN("- ✗ *Yes, I would like.* → ✓ *Yes, please.*\n- ✗ *Yes, I like.* (= sim, eu gosto) → ✓ *Yes, please.*"),
        CULT("Nos cafés americanos, você pede e paga no balcão, diz o tamanho (*small*, *medium*, *large*) e muitas vezes o atendente escreve seu nome no copo. "
             "Ao lado do caixa costuma ter um potinho de gorjeta (*tip jar*): deixar o troco é comum, mas não obrigatório."),
    ], practice=["e4", "e5", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual é o jeito educado de pedir um café?", "Escolha o pedido.", ["I'd like a coffee, please.", "I like a coffee, please.", "Give me a coffee."], 0,
       "*I'd like* = eu queria. *I like* = eu gosto. *Give me* soa rude."),
    FB("e2", "grammar", "Complete: \"Eu queria um chá médio.\"", "[[1]] like a medium tea.", [["I'd", "I would"]]),
    FB("e3", "grammar", "Complete: \"Me vê um café grande, por favor?\"", "Can I [[1]] a large coffee, please?", [["have"]]),
    MC("e4", "grammar", "O Sam pergunta: *Would you like some milk?* Você quer. Responda.", "Would you like some milk?",
       ["Yes, please.", "Yes, I would like.", "Yes, I like."], 0),
    MC("e5", "vocabulary", "Como se diz \"para viagem\" num café americano?", "For here or ___?", ["to go", "to travel", "for go"], 0),
    MC("e6", "vocabulary", "O que significa *large*?", "a large coffee", ["grande", "largo", "comprido"], 0, "Falso cognato: *large* = grande."),
    FB("e7", "vocabulary", "Complete: \"Me vê um suco de maçã, por favor?\"", "Can I have an apple [[1]], please?", [["juice"]]),
    ORD("e8", "Monte o pedido: \"Um sanduíche e um café pequeno, por favor.\"", sentence="t6l2-s12"),
    MC("e9", "grammar", "Complete a oferta.", "Would you like ___ milk?", ["some", "a", "an"], 0, "*Milk* é incontável, e nas ofertas usamos *some*."),
    LS("e10", "Qual frase você ouviu?", "t6l2-s2", "choose_text",
       ["Can I have a large coffee, please?", "Can I have a small coffee, please?", "I'd like a large tea, please."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l2-s5", "choose_translation",
       ["É para comer aqui ou para viagem?", "É para você ou para ela?", "Você quer leite ou açúcar?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l2-s1", "dictation", accept=["I'd like a coffee, please.", "I would like a coffee, please."]),
    ORD("e13", "Monte a pergunta: \"O que você vai querer?\"", sentence="t6l2-s13", use=P),
]

LESSON = lesson(
    "basico-t6-l2", TOPIC, "No café",
    "Pedir no balcão com I'd like e Can I have, entender as ofertas com Would you like e responder a For here or to go?",
    ["Pedir com I'd like… e Can I have…?", "Entender Would you like…? e responder com Yes, please / No, thank you",
     "Escolher o tamanho e dizer se é para comer aqui ou para viagem"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
