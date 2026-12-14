from alpha import *

TOPIC = "intermediario-t14"
LEX = []

ARTICLE = [
    ("t14l6-d1-1", "Should stores open on Thanksgiving?",
     "As lojas deveriam abrir no Dia de Ação de Graças?", None),
    ("t14l6-d1-2", "Every year, more stores open on Thanksgiving evening, and many people go shopping after dinner.",
     "Todo ano, mais lojas abrem na noite de Ação de Graças, e muita gente vai às compras depois do jantar.", None),
    ("t14l6-d1-3", "In my opinion, this is a bad idea.",
     "Na minha opinião, isso é uma má ideia.", None),
    ("t14l6-d1-4", "Firstly, store workers miss the most important family meal of the year.",
     "Em primeiro lugar, os funcionários das lojas perdem a refeição em família mais importante do ano.", None),
    ("t14l6-d1-5", "Secondly, the holiday is about being thankful, not about buying more things.",
     "Em segundo lugar, o feriado é sobre ser grato, não sobre comprar mais coisas.", None),
    ("t14l6-d1-6", "Some people say that the low prices help families with small budgets. That's a good point.",
     "Algumas pessoas dizem que os preços baixos ajudam famílias com orçamento pequeno. É um bom argumento.", None),
    ("t14l6-d1-7", "However, the same prices are available online the next day.",
     "No entanto, os mesmos preços estão disponíveis na internet no dia seguinte.", None),
    ("t14l6-d1-8", "Although shopping can be fun, I think one day without it won't hurt anybody.",
     "Embora fazer compras possa ser divertido, acho que um dia sem isso não vai machucar ninguém.", None),
]
PASSAGE_ARTICLE = " ".join(t for _, t, _, _ in ARTICLE)

SENTENCES = [
    S("t14l6-s1", "Happy Thanksgiving! Come in, it's cold outside.", "Feliz Dia de Ação de Graças! Entrem, está frio lá fora."),
    S("t14l6-s2", "What are you thankful for this year?", "Pelo que você é grato este ano?"),
    S("t14l6-s3", "Could you pass the potatoes, please?", "Você pode passar as batatas, por favor?"),
    S("t14l6-s4", "Kate made a pumpkin pie for dessert.", "A Kate fez uma torta de abóbora de sobremesa."),
    S("t14l6-s5", "Tom carved the turkey at the table.", "O Tom cortou o peru na mesa."),
    S("t14l6-s6", "Take some leftovers home!", "Leva um pouco das sobras para casa!"),
    S("t14l6-s7", "The stuffing is my grandmother's recipe.", "O recheio é receita da minha avó."),
]

SITUATIONS = [
    SIT("t14l6-d1", "O artigo de opinião da Emma",
        "Quinta-feira, 23 de novembro, de manhã. A Emma publica um artigo de opinião no blog de uma revista. Ouça e leia.",
        [L(i, "emma", t, tr, tts=tts) for i, t, tr, tts in ARTICLE], 4),
    SIT("t14l6-d2", "Ação de Graças na casa do Tom",
        "O mesmo dia, 16h, na casa do Tom e da Kate. A mesa está pronta, e o Ben e a Lily ajudam a servir.",
        [
            L("t14l6-d2-1", "kate", "Happy Thanksgiving! Come in, it's cold outside. Tom is in the kitchen with the turkey.", "Feliz Dia de Ação de Graças! Entrem, está frio lá fora. O Tom está na cozinha com o peru."),
            L("t14l6-d2-2", "bia", "Thank you for inviting us, Kate. I brought Brazilian cheese bread, and Linda made the stuffing.", "Obrigada pelo convite, Kate. Eu trouxe pão de queijo, e a Linda fez o recheio."),
            L("t14l6-d2-3", "linda", "The stuffing is my grandmother's recipe. Be careful, it's hot!", "O recheio é receita da minha avó. Cuidado, está quente!"),
            L("t14l6-d2-4", "tom", "OK, everybody, sit down. In our family, before we eat, everybody says what they're thankful for this year.", "Bom, pessoal, sentem. Na nossa família, antes de comer, todo mundo diz pelo que é grato este ano."),
            L("t14l6-d2-5", "sam", "I'm thankful for the food truck and for my mother's tacos. And for this turkey!", "Eu sou grato pelo food truck e pelos tacos da minha mãe. E por este peru!"),
            L("t14l6-d2-6", "bia", "I'm thankful for my new life in Chicago. Two years ago, I didn't know any of you. Now you're my family.", "Eu sou grata pela minha vida nova em Chicago. Dois anos atrás, eu não conhecia nenhum de vocês. Agora vocês são a minha família."),
            L("t14l6-d2-7", "kate", "Oh, Bia. So am I. I mean, I'm thankful for all of you too. Could you pass the potatoes, please?", "Ah, Bia. Eu também. Quer dizer, eu também sou grata por todos vocês. Você pode passar as batatas, por favor?"),
            L("t14l6-d2-8", "emma", "By the way, did anybody read my article? Should stores open on Thanksgiving?", "A propósito, alguém leu o meu artigo? As lojas deveriam abrir no Dia de Ação de Graças?"),
            L("t14l6-d2-9", "rafa", "I did. I totally agree with you. Although I love shopping, today is for family.", "Eu li. Concordo totalmente com você. Embora eu adore fazer compras, hoje é dia de família."),
            L("t14l6-d2-10", "kate", "I agree too. I worked at a hospital on Thanksgiving for years. Neither the doctors nor the nurses wanted to be there!", "Eu também concordo. Trabalhei num hospital no Dia de Ação de Graças durante anos. Nem os médicos nem as enfermeiras queriam estar lá!"),
            L("t14l6-d2-11", "tom", "Well, nobody is working today. Kate made a pumpkin pie for dessert. And take some leftovers home!", "Bom, hoje ninguém está trabalhando. A Kate fez uma torta de abóbora de sobremesa. E levem um pouco das sobras para casa!"),
        ], 4),
]

VOCAB = [
    V("v3-thankful", "thankful", "grato, agradecido", "adjetivo", "ˈθæŋkfəl", "t14l6-s2", note="*thankful for* + coisa: *I'm thankful for my family.*"),
    V("v3-pumpkin", "pumpkin", "abóbora", "substantivo", "ˈpʌmpkɪn", "t14l6-s4"),
    V("v3-pie", "pie", "torta", "substantivo", "paɪ", "t14l6-s4"),
    V("v3-carve", "carve", "cortar (carne assada); esculpir", "verbo", "kɑːrv", "t14l6-s5"),
    V("v3-leftovers", "leftovers", "sobras (de comida)", "substantivo", "ˈleftoʊvɚz", "t14l6-s6"),
    V("v3-stuffing", "stuffing", "recheio (do peru)", "substantivo", "ˈstʌfɪŋ", "t14l6-s7"),
]

GRAMMAR = [
    G("g-revisao-t14", "Revisão: um texto de opinião", 7, [
        T("O artigo da Emma junta tudo do Tópico: **opinião**, **argumentos organizados**, **o outro lado** e **conclusão**."),
        TB(["Parte do texto", "Exemplo do artigo"],
           [["pergunta / tema", "Should stores open on Thanksgiving?"], ["opinião", "In my opinion, this is a bad idea."],
            ["argumentos", "Firstly, … Secondly, …"], ["o outro lado", "Some people say that… That's a good point."],
            ["contraste", "However, the same prices are available online."], ["conclusão", "Although shopping can be fun, I think…"]]),
        EX("t14l6-s2"), EX("t14l6-s3"),
        WARN("✗ *In my opinion, I think this is a bad idea.* → ✓ *In my opinion, this is a bad idea.*\n\n✗ *Although shopping can be fun, but…* → ✓ *Although shopping can be fun, I think…*\n\n"
             "✗ *I'm thankful with my family.* → ✓ *I'm thankful for my family.*"),
    ], practice=["e4", "e5", "e6"]),
    G("g-acao-de-gracas", "Ação de Graças: comida e gratidão", 5, [
        T("O jantar de Ação de Graças tem *turkey* (cortado à mesa: *carve the turkey*), *stuffing*, batatas e *pumpkin pie*. No fim, os convidados levam *leftovers* para casa."),
        EX("t14l6-s4"), EX("t14l6-s5"), EX("t14l6-s6"), EX("t14l6-s7"),
        CULT("O Dia de Ação de Graças é sempre na quarta quinta-feira de novembro. Muitas famílias fazem uma rodada de *what are you thankful for?* antes de comer. No dia seguinte vem a *Black Friday*, e algumas lojas já abrem na própria quinta à noite, o que gera debate todo ano."),
    ], practice=["e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o artigo da Emma e responda.", "What is Emma's opinion?",
       ["Stores shouldn't open on Thanksgiving.", "Stores should open on Thanksgiving.", "Thanksgiving should be a shopping day."], 0, passage=PASSAGE_ARTICLE,
       expl="*In my opinion, this is a bad idea.*"),
    MC("e2", "reading", "Leia o artigo da Emma e responda.", "What argument does Emma think is a good point?",
       ["Low prices help families with small budgets.", "Workers like working on holidays.", "Stores are quieter at night."], 0, passage=PASSAGE_ARTICLE,
       expl="*Some people say that the low prices help families with small budgets. That's a good point.*"),
    MC("e3", "reading", "Leia o artigo da Emma e responda.", "Why does Emma think the low prices are not a strong reason?",
       ["The same prices are available online the next day.", "The prices are not really low.", "Families don't need anything."], 0, passage=PASSAGE_ARTICLE,
       expl="*However, the same prices are available online the next day.*"),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["In my opinion, this is a bad idea.", "In my opinion, I think this is a bad idea.", "I'm agree this is a bad idea."], 0, "Escolha um: *In my opinion* ou *I think*."),
    MC("e5", "grammar", "Responda \"eu também\".", "I'm thankful for all of you. — ___", ["So am I.", "So do I.", "Neither am I."], 0, "Com *be*: *So am I*."),
    MC("e6", "grammar", "Complete a frase.", "Neither the doctors ___ the nurses wanted to be there.", ["nor", "or", "and"], 0, "*Neither… nor*."),
    MC("e7", "vocabulary", "O que são *leftovers*?", "Take some leftovers home!", ["sobras de comida", "presentes", "convidados"], 0, "*Leftovers* = sobras."),
    FB("e8", "vocabulary", "Complete: \"Pelo que você é grato este ano?\"", "What are you [[1]] for this year?", [["thankful", "grateful"]], "*Thankful for*."),
    ORD("e9", "Monte a frase: \"Você pode passar as batatas, por favor?\"", sentence="t14l6-s3", distractors=["give"]),
    LS("e10", "Qual frase você ouviu?", "t14l6-s5", "choose_text",
       ["Tom carved the turkey at the table.", "Tom cooked the turkey in the morning.", "Tom carried the turkey to the table."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t14l6-s1", "choose_translation",
       ["Feliz Dia de Ação de Graças! Entrem, está frio lá fora.", "Feliz Natal! Entrem, está frio lá fora.", "Feliz Ação de Graças! Vamos lá para fora."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t14l6-s4", "dictation", accept=["Kate made a pumpkin pie for dessert."], use=P),
]

LESSON = lesson(
    "intermediario-t14-l6", TOPIC, "Integração: Ação de Graças na casa do Tom",
    "Revisão do Tópico com o artigo de opinião da Emma sobre lojas abertas no feriado e o jantar de Ação de Graças na casa do Tom e da Kate.",
    ["Entender um texto de opinião organizado", "Reconhecer opinião, argumentos, o outro lado e conclusão",
     "Falar de gratidão e da comida de Ação de Graças", "Acompanhar uma conversa longa à mesa"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
