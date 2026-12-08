from alpha import *

TOPIC = "basico-t9"
PV = ["phrasal-verb"]

SENTENCES = [
    S("t9l3-s1", "I'm wearing a black jacket.", "Estou usando uma jaqueta preta.", highlight=["I'm wearing"]),
    S("t9l3-s2", "Put on your coat. It's cold.", "Põe o casaco. Está frio.", highlight=["Put on"]),
    S("t9l3-s3", "Take off your shoes, please.", "Tire os sapatos, por favor.", highlight=["Take off"]),
    S("t9l3-s4", "Can I try on this shirt?", "Posso experimentar esta camisa?", highlight=["try on"]),
    S("t9l3-s5", "What size are you? I'm a medium.", "Qual é o seu tamanho? Sou M.", literal="Que tamanho você é? Sou médio."),
    S("t9l3-s6", "These pants are really big.", "Esta calça está muito grande."),
    S("t9l3-s7", "Emma is wearing a green dress.", "A Emma está usando um vestido verde."),
    S("t9l3-s8", "Bia needs new clothes for the winter.", "A Bia precisa de roupas novas para o inverno."),
    S("t9l3-s9", "Tom usually wears a shirt to work.", "O Tom costuma usar camisa para trabalhar."),
    S("t9l3-s10", "My shoes are under the bed.", "Os meus sapatos estão debaixo da cama."),
    S("t9l3-s11", "Rafa is trying on a winter coat.", "O Rafa está experimentando um casaco de inverno."),
    S("t9l3-s12", "Do you have this jacket in a large?", "Vocês têm esta jaqueta no tamanho G?"),
]

SITUATIONS = [
    SIT("t9l3-d1", "Um casaco para o Rafa",
        "Sábado à tarde, numa loja de roupas. O Rafa só trouxe uma mala do Brasil, e o inverno de Chicago está chegando.",
        [
            L("t9l3-d1-1", "bia", "Rafa, it's really cold. You need a coat!", "Rafa, está muito frio. Você precisa de um casaco!"),
            L("t9l3-d1-2", "rafa", "Look, I'm wearing my jacket.", "Olha, estou usando a minha jaqueta.",
              note="O Rafa quase disse *I'm using my jacket*. Para roupa, \"usar\" é ***wear***. *Use* é usar um objeto (*use a pen*)."),
            L("t9l3-d1-3", "bia", "A jacket? For a Chicago winter? Try on this coat.", "Uma jaqueta? Para um inverno de Chicago? Experimenta este casaco."),
            L("t9l3-d1-4", "rafa", "What size is it?", "Que tamanho é?"),
            L("t9l3-d1-5", "bia", "It's a medium. What size are you?", "É M. Qual é o seu tamanho?"),
            L("t9l3-d1-6", "rafa", "Large. I'm really tall!", "G. Eu sou muito alto!"),
            L("t9l3-d1-7", "bia", "OK. Here's a large. And take off your jacket!", "Tá. Aqui está um G. E tira a jaqueta!"),
            L("t9l3-d1-8", "rafa", "Can I try on this black coat, too?", "Posso experimentar este casaco preto também?"),
            L("t9l3-d1-9", "bia", "Sure. Black is nice!", "Claro. Preto é bonito!"),
        ], 2),
    SIT("t9l3-d2", "Um vestido na neve",
        "Segunda de manhã, na porta do escritório. A Emma vê a Bia chegando.",
        [
            L("t9l3-d2-1", "emma", "Bia, you're wearing a dress! It's snowing!", "Bia, você está de vestido! Está nevando!"),
            L("t9l3-d2-2", "bia", "I know. My coat is in my bag!", "Eu sei. O meu casaco está na bolsa!"),
            L("t9l3-d2-3", "emma", "Put on your coat. It's cold.", "Põe o casaco. Está frio."),
            L("t9l3-d2-4", "bia", "OK, OK!", "Tá bom, tá bom!"),
        ], 1),
]

VOCAB = [
    V("v-wear", "wear", "usar, vestir (roupa)", "verbo", "wer", "t9l3-s1", note="Para roupa, sapato e óculos: *wear*. ✗ *use a jacket*. Soa igual a *where*: \"uér\"."),
    V("v-clothes", "clothes", "roupas", "substantivo (plural)", "kloʊz", "t9l3-s8", note="Sempre plural. Soa quase \"klôuz\": o *th* praticamente some."),
    V("v-shirt", "shirt", "camisa", "substantivo", "ʃɝːt", "t9l3-s4", note="\"chârt\". Camiseta é *T-shirt*."),
    V("v-pants", "pants", "calça", "substantivo (plural)", "pænts", "t9l3-s6",
      note="Plural, como *glasses*: *my pants are…*. No Reino Unido, *pants* é cueca e calça é *trousers*."),
    V("v-dress", "dress", "vestido", "substantivo", "dres", "t9l3-s7"),
    V("v-shoes", "shoes", "sapatos, calçados", "substantivo (plural)", "ʃuːz", "t9l3-s10", note="Singular: *a shoe*. O *s* final soa /z/."),
    V("v-jacket", "jacket", "jaqueta", "substantivo", "ˈdʒækɪt", "t9l3-s1", note="\"DJÉ-kit\". Mais leve que *coat*."),
    V("v-coat", "coat", "casaco (pesado)", "substantivo", "koʊt", "t9l3-s2", note="O casaco de inverno. \"kôut\"."),
    V("v-size", "size", "tamanho", "substantivo", "saɪz", "t9l3-s5", note="*What size are you?* As letras: *small* (P), *medium* (M), *large* (G)."),
    V("v-put-on", "put on", "vestir, pôr (roupa)", "phrasal verb", "ˌpʊt ˈɑːn", "t9l3-s2",
      note="*Put* = pôr; *on* = em cima, sobre o corpo. É o movimento de vestir; *wear* é estar com a roupa.", tags=PV),
    V("v-take-off", "take off", "tirar (roupa, sapato)", "phrasal verb", "ˌteɪk ˈɑːf", "t9l3-s3",
      note="*Take* = pegar, levar; *off* = para fora, longe. O contrário de *put on*. (Avião decolando também é *take off*.)", tags=PV),
    V("v-try-on", "try on", "experimentar (roupa)", "phrasal verb", "ˌtraɪ ˈɑːn", "t9l3-s4",
      note="*Try* = tentar; *on* = sobre o corpo. Comida se experimenta com *try* sozinho (*try the tacos*).", tags=PV),
]

GRAMMAR = [
    G("g-wear", "I'm wearing… × I wear…", 5, [
        T("**Wear** é usar roupa, sapato ou óculos. Com o present continuous, é a roupa de **agora**: *I'm wearing a black jacket.* "
          "Com o present simple, é o **costume**: *Tom usually wears a shirt to work.*\n\n"
          "*Clothes*, *pants* e *shoes* são **plurais**: *These pants are big.* *My shoes are under the bed.*"),
        EX("t9l3-s1"), EX("t9l3-s7"), EX("t9l3-s9"), EX("t9l3-s6"),
        WARN("- ✗ *I'm using a jacket.* → ✓ *I'm wearing a jacket.*\n- ✗ *This pant is big.* → ✓ *These pants are big.*\n- ✗ *a clothes* → ✓ *clothes* / *some clothes*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-put-take-try", "Put on, take off, try on", 5, [
        T("Três phrasal verbs de roupa, sempre na ordem **verbo + partícula + roupa**:\n\n"
          "- **put on** = vestir (o movimento): *Put on your coat.*\n- **take off** = tirar: *Take off your shoes.*\n- **try on** = experimentar na loja: *Can I try on this shirt?*\n\n"
          "*Put on* é a ação de vestir; *wear* é estar vestido. Você *puts on* o casaco às 8h e *is wearing* o casaco o dia inteiro."),
        EX("t9l3-s2"), EX("t9l3-s3"), EX("t9l3-s4"), EX("t9l3-s11"),
        WARN("- ✗ *Dress your coat.* (\"vista o casaco\") → ✓ *Put on your coat.*\n- ✗ *Can I prove this shirt?* (\"provar\") → ✓ *Can I try on this shirt?*"),
        TIP("**Pronúncia:** nos phrasal verbs, a força vai na **partícula**: *put ON*, *take OFF*, *try ON*. E o *t* de *put on* liga na vogal: \"pu-RÓN\"."),
    ], practice=["e4", "e5", "e6"]),
    G("g-size", "What size? Tamanhos americanos", 3, [
        T("Na loja: **What size are you?** → *I'm a medium.* / *I'm a large.* Para pedir outro tamanho: **Do you have this jacket in a large?**"),
        EX("t9l3-s5"), EX("t9l3-s12"),
        CULT("Os tamanhos americanos costumam ser maiores que os brasileiros: quem veste M no Brasil muitas vezes veste S nos EUA. Calçados usam outra numeração (um 40 brasileiro é por volta de 9 masculino ou 10 feminino). Na dúvida, *try on*."),
    ], practice=["e7", "e8"]),
]

EXERCISES = [
    MC("e1", "grammar", "Como se diz \"Estou usando uma jaqueta preta\"?", "Escolha a frase certa.",
       ["I'm wearing a black jacket.", "I'm using a black jacket.", "I'm wearing a jacket black."], 0, "Roupa: *wear*. Cor antes do substantivo."),
    MC("e2", "grammar", "Complete a frase.", "These pants ___ really big.", ["are", "is", "am"], 0, "*Pants* é plural."),
    FB("e3", "grammar", "Complete com *wear*: \"O Tom costuma usar camisa para trabalhar.\"", "Tom usually [[1]] a shirt to work.", [["wears"]]),
    MC("e4", "vocabulary", "Está frio. O que você diz para um amigo?", "___ your coat.", ["Put on", "Take off", "Try on"], 0),
    FB("e5", "vocabulary", "Complete: \"Tire os sapatos, por favor.\"", "[[1]] off your shoes, please.", [["Take"]]),
    MC("e6", "vocabulary", "Na loja, você quer provar uma camisa. O que pergunta?", "Escolha a pergunta.",
       ["Can I try on this shirt?", "Can I prove this shirt?", "Can I put on this shirt?"], 0),
    MC("e7", "vocabulary", "O que significa *size*?", "What size are you?", ["tamanho", "cor", "preço"], 0),
    MC("e8", "grammar", "Você quer a jaqueta no tamanho G. O que pergunta?", "Escolha a pergunta.",
       ["Do you have this jacket in a large?", "Do you have this jacket in big?", "Do you have a large this jacket?"], 0),
    ORD("e9", "Monte a frase: \"Põe o casaco. Está frio.\"", sentence="t9l3-s2"),
    LS("e10", "Qual frase você ouviu?", "t9l3-s7", "choose_text",
       ["Emma is wearing a green dress.", "Emma is wearing a green shirt.", "Emma usually wears a green dress."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l3-s11", "choose_translation",
       ["O Rafa está experimentando um casaco de inverno.", "O Rafa está comprando um casaco de inverno.", "O Rafa está tirando o casaco de inverno."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l3-s3", "dictation", accept=["Take off your shoes, please."]),
    ORD("e13", "Monte a pergunta: \"Posso experimentar esta camisa?\"", sentence="t9l3-s4", use=P),
]

LESSON = lesson(
    "basico-t9-l3", TOPIC, "Roupas",
    "I'm wearing… para a roupa de agora, os plurais pants/clothes/shoes, os phrasal verbs put on, take off e try on, e os tamanhos americanos.",
    ["Dizer o que está vestindo com I'm wearing…", "Usar put on, take off e try on", "Perguntar e dizer o tamanho com What size?"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
