from alpha import *

TOPIC = "basico-t3"

SENTENCES = [
    S("t3l1-s1", "There's a sofa in the living room.", "Tem um sofá na sala.", literal="Há um sofá na sala.", highlight=["There's"]),
    S("t3l1-s2", "There are two bedrooms.", "Tem dois quartos.", highlight=["There are"]),
    S("t3l1-s3", "There isn't a table in the kitchen.", "Não tem mesa na cozinha.", highlight=["There isn't"]),
    S("t3l1-s4", "There aren't any chairs.", "Não tem nenhuma cadeira.", highlight=["There aren't any"]),
    S("t3l1-s5", "Is there a bathroom? Yes, there is.", "Tem banheiro? Sim, tem."),
    S("t3l1-s6", "Are there any chairs in the kitchen? No, there aren't.", "Tem cadeiras na cozinha? Não, não tem."),
    S("t3l1-s7", "My apartment is small.", "O meu apartamento é pequeno."),
    S("t3l1-s8", "Emma's house is big.", "A casa da Emma é grande."),
    S("t3l1-s9", "There are some books on the table.", "Tem alguns livros na mesa.", highlight=["some"]),
    S("t3l1-s10", "The kitchen is small, and the living room is big.", "A cozinha é pequena, e a sala é grande."),
    S("t3l1-s11", "This is my bedroom. There's a bed and a desk.", "Este é o meu quarto. Tem uma cama e uma escrivaninha."),
    S("t3l1-s12", "It's an apartment, not a house.", "É um apartamento, não uma casa."),
    S("t3l1-s13", "Bia's room is small.", "O quarto da Bia é pequeno."),
]

SITUATIONS = [
    SIT("t3l1-d1", "O apartamento da Bia",
        "Sábado de manhã. A Emma visita o apartamento novo da Bia pela primeira vez.",
        [
            L("t3l1-d1-1", "emma", "Bia, is this your apartment?", "Bia, este é o seu apartamento?"),
            L("t3l1-d1-2", "bia", "Yes, it is. Come in, please!", "Sim, é. Entre, por favor!"),
            L("t3l1-d1-3", "emma", "Oh, nice! Is there a bedroom?", "Ah, que legal! Tem quarto?"),
            L("t3l1-d1-4", "bia", "Yes, there is. There's one bedroom and one bathroom.", "Sim, tem. Tem um quarto e um banheiro."),
            L("t3l1-d1-5", "emma", "And is there a kitchen?", "E tem cozinha?"),
            L("t3l1-d1-6", "bia", "Yes. The kitchen is small, and the living room is big.", "Tem. A cozinha é pequena, e a sala é grande."),
            L("t3l1-d1-7", "emma", "There's a sofa in the living room. Is it new?", "Tem um sofá na sala. É novo?"),
            L("t3l1-d1-8", "bia", "Yes, it is. And there are some books on the table.", "Sim, é. E tem alguns livros na mesa."),
            L("t3l1-d1-9", "emma", "Are there any chairs in the kitchen?", "Tem cadeiras na cozinha?"),
            L("t3l1-d1-10", "bia", "No, there aren't. Sit down on the sofa, please!", "Não, não tem. Sente-se no sofá, por favor!"),
        ], 2),
    SIT("t3l1-d2", "Tem sofá?",
        "O Rafa, amigo da Bia, liga do Brasil. Ele vem morar em Chicago e quer saber como é o apartamento dela.",
        [
            L("t3l1-d2-1", "rafa", "Hi, Bia! Is your apartment big?", "Oi, Bia! O seu apartamento é grande?"),
            L("t3l1-d2-2", "bia", "No, it isn't. It's small.", "Não, não é. É pequeno."),
            L("t3l1-d2-3", "rafa", "Is there a bed in your room?", "Tem cama no seu quarto?",
              note="O Rafa quase disse *Have a bed in your room?*. O \"tem\" de existência do português vira **there is**."),
            L("t3l1-d2-4", "bia", "Yes, there is. And there's a sofa in the living room.", "Sim, tem. E tem um sofá na sala."),
            L("t3l1-d2-5", "rafa", "A sofa! Is it big?", "Um sofá! É grande?"),
            L("t3l1-d2-6", "bia", "Yes, it is!", "É, sim!"),
        ], 1),
]

VOCAB = [
    V("v-apartment", "apartment", "apartamento", "substantivo", "əˈpɑːrtmənt", "t3l1-s7",
      note="No inglês britânico: *flat*. Começa com vogal → *an apartment*."),
    V("v-house", "house", "casa", "substantivo", "haʊs", "t3l1-s8", note="*H* aspirado: \"háus\", não \"ráus\"."),
    V("v-room", "room", "quarto, cômodo, sala", "substantivo", "ruːm", "t3l1-s13",
      note="Qualquer cômodo. Para \"quarto de dormir\", o mais preciso é *bedroom*."),
    V("v-bedroom", "bedroom", "quarto (de dormir)", "substantivo", "ˈbedruːm", "t3l1-s2"),
    V("v-bathroom", "bathroom", "banheiro", "substantivo", "ˈbæθruːm", "t3l1-s5",
      note="Nos EUA, *bathroom* também é o banheiro de um restaurante ou escritório: *Where's the bathroom?*"),
    V("v-kitchen", "kitchen", "cozinha", "substantivo", "ˈkɪtʃən", "t3l1-s3"),
    V("v-living-room", "living room", "sala de estar", "substantivo", "ˈlɪvɪŋ ˌruːm", "t3l1-s1"),
    V("v-bed", "bed", "cama", "substantivo", "bed", "t3l1-s11", note="Termina seco em /d/: \"béd\", não \"bédi\"."),
    V("v-table", "table", "mesa", "substantivo", "ˈteɪbəl", "t3l1-s9", note="Mesa de jantar ou de centro. Mesa de trabalho é *desk*."),
    V("v-sofa", "sofa", "sofá", "substantivo", "ˈsoʊfə", "t3l1-s1", note="Sílaba forte na primeira: \"SÔU-fə\". Também se diz *couch*."),
    V("v-big", "big", "grande", "adjetivo", "bɪɡ", "t3l1-s8", note="Termina em /ɡ/: \"big\", não \"bigui\"."),
    V("v-small", "small", "pequeno, pequena", "adjetivo", "smɔːl", "t3l1-s7", note="Começa direto no *s*: \"smól\", não \"ismól\"."),
]

GRAMMAR = [
    G("g-there-is", "There is e there are: o \"tem\" de existência", 6, [
        T("Em português, dizemos \"**tem** um sofá na sala\". Em inglês, para dizer que algo **existe** num lugar, usa-se **there is** (singular) e **there are** (plural)."),
        TB(["", "Singular", "Plural"],
           [["Afirmativa", "There's a sofa.", "There are two bedrooms."],
            ["Negativa", "There isn't a table.", "There aren't any chairs."],
            ["Pergunta", "Is there a bathroom?", "Are there any chairs?"],
            ["Resposta curta", "Yes, there is. / No, there isn't.", "Yes, there are. / No, there aren't."]]),
        EX("t3l1-s1"), EX("t3l1-s2"), EX("t3l1-s3"), EX("t3l1-s5"),
        WARN("O \"tem\" de existência **não** é *have*:\n\n"
             "- ✗ *Have a bed in my room.* → ✓ *There's a bed in my room.*\n"
             "- ✗ *There are a sofa.* → ✓ *There's a sofa.* (singular → *is*)\n\n"
             "A contração *there's* é normal; no plural, escreva *there are*."),
        TIP("**Pronúncia:** *there* /ðer/ começa com o /ð/ de *this*. *There's* soa \"dhérz\", uma sílaba só."),
    ], practice=["e2", "e3", "e4"], variations=[
        VAR("var-there", "A mesma estrutura, quatro formas", "Forma", [
            ("There's", "t3l1-s1"), ("There are", "t3l1-s2"), ("There isn't", "t3l1-s3"), ("There aren't any", "t3l1-s4")]),
    ]),
    G("g-some-any", "Some e any", 4, [
        T("Com plural, use **some** (alguns, algumas) na afirmativa e **any** (nenhum / algum) na negativa e na pergunta:\n\n"
          "- *There are **some** books.*\n- *There aren't **any** chairs.*\n- *Are there **any** chairs?*"),
        EX("t3l1-s9"), EX("t3l1-s4"), EX("t3l1-s6"),
        CULT("Anúncios de apartamento nos EUA contam os quartos: *studio* (sem quarto separado), *one-bedroom*, *two-bedroom*. E *bathroom* é o banheiro em qualquer lugar."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Qual cômodo é \"cozinha\"?", "cozinha", ["kitchen", "bathroom", "bedroom"], 0),
    MC("e2", "grammar", "Complete a frase.", "There ___ a sofa in the living room.", ["is", "are", "have"], 0, "Um sofá (singular) → *there **is***."),
    MC("e3", "grammar", "Complete a frase.", "There ___ two bedrooms.", ["are", "is", "have"], 0),
    MC("e4", "grammar", "Como dizer \"Tem uma cama no meu quarto\"?", "Escolha a frase certa.",
       ["There's a bed in my room.", "Have a bed in my room.", "There are a bed in my room."], 0,
       "O \"tem\" de existência é *there is*, e com um item só fica no singular."),
    FB("e5", "grammar", "Complete: \"Não tem nenhuma cadeira.\"", "There aren't [[1]] chairs.", [["any"]]),
    FB("e6", "grammar", "Complete: \"Tem alguns livros na mesa.\"", "There are [[1]] books on the table.", [["some"]]),
    ORD("e7", "Monte a pergunta: \"Tem banheiro? Sim, tem.\"", sentence="t3l1-s5"),
    LS("e8", "Qual frase você ouviu?", "t3l1-s10", "choose_text",
       ["The kitchen is small, and the living room is big.", "The kitchen is big, and the living room is small.",
        "The bedroom is small, and the living room is big."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t3l1-s3", "choose_translation",
       ["Não tem mesa na cozinha.", "Tem uma mesa na cozinha.", "Não tem cadeira na cozinha."], 0),
    MC("e10", "vocabulary", "Qual é o contrário de *big*?", "big ↔ ?", ["small", "new", "old"], 0),
    LS("e11", "Escreva a frase que você ouviu.", "t3l1-s2", "dictation", accept=["There are two bedrooms.", "There are 2 bedrooms."]),
    MC("e12", "grammar", "Alguém pergunta: *Are there any chairs in the kitchen?* Não tem. Responda.", "Are there any chairs?",
       ["No, there aren't.", "No, there isn't.", "No, they aren't."], 0, "Plural → *No, there **aren't**.*"),
    ORD("e13", "Monte a frase: \"É um apartamento, não uma casa.\"", sentence="t3l1-s12", use=P),
]

LESSON = lesson(
    "basico-t3-l1", TOPIC, "Minha casa",
    "Os cômodos da casa, there is/there are (o \"tem\" de existência) e some/any.",
    ["Descrever uma casa ou um apartamento", "Usar there is e there are em todas as formas",
     "Usar some na afirmativa e any na negativa e na pergunta"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
