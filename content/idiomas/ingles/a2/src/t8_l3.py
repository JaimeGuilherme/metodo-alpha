from alpha import *

TOPIC = "pre-intermediario-t8"
# pronomes possessivos, Whose…?, a friend of mine
LEX = ["whose", "mine"]

SENTENCES = [
    S("t8l3-s1", "Put away your things, please.", "Guardem as suas coisas, por favor.", highlight=["Put away"]),
    S("t8l3-s2", "Whose sweater is this?", "De quem é este suéter?", highlight=["Whose"]),
    S("t8l3-s3", "It's mine.", "É meu.", highlight=["mine"]),
    S("t8l3-s4", "Are these jeans yours?", "Esta calça jeans é sua?", highlight=["yours"]),
    S("t8l3-s5", "The boots are hers, and the sneakers are his.", "As botas são dela, e os tênis são dele.", highlight=["hers", "his"]),
    S("t8l3-s6", "This backpack isn't ours. It's theirs.", "Esta mochila não é nossa. É deles.", highlight=["ours", "theirs"]),
    S("t8l3-s7", "Whose cap is that? It's Sam's.", "De quem é aquele boné? É do Sam.", highlight=["Sam's"]),
    S("t8l3-s8", "Linda is a friend of mine.", "A Linda é uma amiga minha.", highlight=["a friend of mine"]),
    S("t8l3-s9", "I need a new belt.", "Preciso de um cinto novo."),
    S("t8l3-s10", "This T-shirt is too big for me.", "Esta camiseta é grande demais para mim."),
    S("t8l3-s11", "My sneakers are under the sofa.", "Os meus tênis estão embaixo do sofá."),
    S("t8l3-s12", "Is this your sweater or mine?", "Este suéter é seu ou meu?"),
]

SITUATIONS = [
    SIT("t8l3-d1", "De quem é isto?",
        "Sábado, 11 de setembro. Depois de uma noite de jogos no studio do Rafa, tem coisa de todo mundo pelo chão.",
        [
            L("t8l3-d1-1", "rafa", "OK, everybody. Put away your things, please. My studio is very small!", "Bom, pessoal. Guardem as suas coisas, por favor. O meu studio é muito pequeno!"),
            L("t8l3-d1-2", "rafa", "Whose sweater is this?", "De quem é este suéter?"),
            L("t8l3-d1-3", "bia", "It's mine. Thanks!", "É meu. Valeu!",
              note="Sem substantivo depois, use o pronome possessivo: *It's **mine***. ✗ *It's my.*"),
            L("t8l3-d1-4", "rafa", "And these sneakers? Are they yours, Emma?", "E estes tênis? São seus, Emma?"),
            L("t8l3-d1-5", "emma", "No, they aren't mine. Mine are under the sofa. Those are Sam's.", "Não, não são meus. Os meus estão embaixo do sofá. Esses são do Sam."),
            L("t8l3-d1-6", "sam", "Yes, they're mine. And whose cap is that?", "É, são meus. E de quem é aquele boné?"),
            L("t8l3-d1-7", "rafa", "That cap is mine. It's a Cubs cap!", "Aquele boné é meu. É um boné dos Cubs!",
              note="O Rafa quase disse *That cap is the mine* (✗). O pronome possessivo não leva *the*."),
            L("t8l3-d1-8", "bia", "And the backpack by the door? It isn't ours.", "E a mochila do lado da porta? Não é nossa."),
            L("t8l3-d1-9", "rafa", "It's Linda's. She's a friend of mine. She came for the games, too!", "É da Linda. Ela é uma amiga minha. Ela veio para os jogos também!"),
        ], 2),
    SIT("t8l3-d2", "Um ano no escritório",
        "Segunda-feira, 20 de setembro. A Bia começou no escritório há exatamente um ano, e o Tom tem uma surpresa.",
        [
            L("t8l3-d2-1", "tom", "Bia, you started here one year ago today!", "Bia, você começou aqui há um ano, hoje!"),
            L("t8l3-d2-2", "bia", "Really? One year! Time goes fast.", "Sério? Um ano! O tempo passa rápido."),
            L("t8l3-d2-3", "tom", "This is for you. It's a gift from the team.", "Isto é para você. É um presente da equipe."),
            L("t8l3-d2-4", "bia", "A new backpack! Is it really mine?", "Uma mochila nova! É minha mesmo?"),
            L("t8l3-d2-5", "emma", "Yes, it's yours! And the T-shirt in the backpack is yours, too.", "É sua, sim! E a camiseta dentro da mochila também é sua."),
            L("t8l3-d2-6", "bia", "Thank you! You're the best team!", "Obrigada! Vocês são a melhor equipe!"),
        ], 2),
]

VOCAB = [
    V("v2-put-away", "put away", "guardar (no lugar)", "phrasal verb", "ˌpʊt əˈweɪ", "t8l3-s1",
      note="Item 41 da trilha. *Put away your things* = guarde as suas coisas. Diferente de *throw away* (jogar fora).", tags=["phrasal-verb"]),
    V("v2-sweater", "sweater", "suéter, blusa de frio", "substantivo", "ˈswetər", "t8l3-s2", note="\"SUÉ-ter\". O britânico diz *jumper*."),
    V("v2-t-shirt", "T-shirt", "camiseta", "substantivo", "ˈtiː ʃɝːt", "t8l3-s10", note="Com *T* maiúsculo: o formato da letra T."),
    V("v2-jeans", "jeans", "calça jeans", "substantivo", "dʒiːnz", "t8l3-s4", note="Sempre no plural: *These jeans are…* Uma: *a pair of jeans*."),
    V("v2-boots", "boots", "botas", "substantivo", "buːts", "t8l3-s5", note="Uma bota: *a boot*. Essencial no inverno de Chicago."),
    V("v2-sneakers", "sneakers", "tênis", "substantivo", "ˈsniːkərz", "t8l3-s11", note="Americano. No britânico, *trainers*. *Tennis* é só o esporte."),
    V("v2-backpack", "backpack", "mochila", "substantivo", "ˈbækpæk", "t8l3-s6", note="*Back* (costas) + *pack*."),
    V("v2-cap", "cap", "boné", "substantivo", "kæp", "t8l3-s7", note="*A baseball cap*. *Hat* é chapéu ou gorro."),
    V("v2-belt", "belt", "cinto", "substantivo", "belt", "t8l3-s9", note="*Seat belt* = cinto de segurança."),
]

GRAMMAR = [
    G("g-possessivos", "Mine, yours, hers: pronomes possessivos", 6, [
        T("O **adjetivo possessivo** vem antes do substantivo (*my sweater*). O **pronome possessivo** fica sozinho, no lugar do substantivo:\n\n"
          "- *This is **my** sweater.* → *This sweater is **mine**.*\n"
          "- *Are these **your** jeans?* → *Are these jeans **yours**?*"),
        TB(["Adjetivo", "Pronome"],
           [["my", "mine"], ["your", "yours"], ["his", "his"], ["her", "hers"], ["our", "ours"], ["their", "theirs"]]),
        EX("t8l3-s3"), EX("t8l3-s4"), EX("t8l3-s5"), EX("t8l3-s6"),
        WARN("✗ *It's my.* → ✓ *It's mine.*\n\n✗ *the mine* → ✓ *mine* (sem *the*)\n\n✗ *hers's*, *your's* → ✓ *hers*, *yours* (sem apóstrofo)"),
        TIP("*A friend of mine* = um amigo meu: *Linda is a friend of mine.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-whose", "Whose…? De quem é?", 4, [
        T("Para perguntar o dono, use **Whose** + substantivo:\n\n"
          "- *Whose sweater is this?* → *It's mine.*\n"
          "- *Whose cap is that?* → *It's Sam's.*\n\n"
          "Para responder com nome, use *'s*: *It's Sam's. They're Linda's.*"),
        EX("t8l3-s2"), EX("t8l3-s7"),
        TIP("*Whose* e *who's* (*who is*) têm o mesmo som: /huːz/. Pelo contexto você sabe qual é."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete.", "This sweater isn't Emma's. It's ___.", ["mine", "my", "the mine"], 0, "Sozinho: **mine**."),
    MC("e2", "grammar", "Complete.", "Are these jeans ___?", ["yours", "your", "the yours"], 0, "Pronome possessivo: **yours**."),
    MC("e3", "grammar", "Complete.", "The boots are Emma's. They're ___.", ["hers", "her", "her's"], 0, "Dela: **hers** (sem apóstrofo)."),
    FB("e4", "grammar", "Complete com o pronome possessivo de *we*.", "This backpack isn't [[1]].", [["ours"]], "*Our* → **ours**."),
    MC("e5", "grammar", "Complete a pergunta.", "___ cap is that?", ["Whose", "Who's", "Who"], 0, "Dono: **Whose** + substantivo."),
    MC("e6", "grammar", "Responda.", "Whose sneakers are those?", ["They're Sam's.", "They're Sam.", "They're of Sam."], 0, "Com nome: *'s*."),
    MC("e7", "vocabulary", "O que significa *put away*?", "Put away your things, please.", ["guardar", "jogar fora", "colocar a roupa"], 0,
       "*Put away* = guardar no lugar."),
    MC("e8", "vocabulary", "O que são *sneakers*?", "My sneakers are under the sofa.", ["tênis", "meias", "chinelos"], 0, "*Sneakers* = tênis."),
    MC("e9", "vocabulary", "O que é *a backpack*?", "This backpack isn't ours.", ["mochila", "bolsa de mão", "jaqueta"], 0, "*Backpack* = mochila."),
    ORD("e10", "Monte a frase: \"A Linda é uma amiga minha.\"", sentence="t8l3-s8", distractors=["my"]),
    LS("e11", "Qual frase você ouviu?", "t8l3-s2", "choose_text",
       ["Whose sweater is this?", "Who's sweater is this?", "Whose sweaters are these?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l3-s3", "dictation", accept=["It's mine."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t8-l3", TOPIC, "De quem é?",
    "Pronomes possessivos (mine, yours, his, hers, ours, theirs), Whose…?, a friend of mine, roupas e o phrasal verb put away.",
    ["Usar os pronomes possessivos", "Perguntar o dono com Whose…?",
     "Usar a friend of mine", "Usar put away e o vocabulário de roupas"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
