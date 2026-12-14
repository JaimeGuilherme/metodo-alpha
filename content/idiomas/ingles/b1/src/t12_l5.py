from alpha import *

TOPIC = "intermediario-t12"
LEX = ["thrown"]

SENTENCES = [
    S("t12l5-s1", "Plastic bottles should be recycled.", "Garrafas de plástico deveriam ser recicladas.", highlight=["should be recycled"]),
    S("t12l5-s2", "The lights should be turned off at night.", "As luzes deveriam ser apagadas à noite.", highlight=["should be turned off"]),
    S("t12l5-s3", "Food waste shouldn't be thrown in the trash.", "Restos de comida não deveriam ir para o lixo comum.", highlight=["shouldn't be thrown"]),
    S("t12l5-s4", "We need to use less plastic.", "Precisamos usar menos plástico.", highlight=["need to use"]),
    S("t12l5-s5", "You don't need to buy new bags. Use the old ones.", "Você não precisa comprar sacolas novas. Use as velhas.", highlight=["don't need to buy"]),
    S("t12l5-s6", "The old windows need to be replaced.", "As janelas velhas precisam ser trocadas.", highlight=["need to be replaced"]),
    S("t12l5-s7", "Put the garbage outside on Tuesday.", "Coloca o lixo para fora na terça."),
    S("t12l5-s8", "We throw away too much food waste.", "Jogamos fora resto de comida demais."),
    S("t12l5-s9", "We should reduce, reuse and recycle.", "A gente deveria reduzir, reutilizar e reciclar."),
    S("t12l5-s10", "You can reuse glass bottles for many things.", "Dá para reutilizar garrafa de vidro para muita coisa."),
    S("t12l5-s11", "They put solar panels on the roof.", "Eles colocaram painéis solares no telhado."),
    S("t12l5-s12", "Our electricity bill went down a lot.", "A nossa conta de luz baixou muito."),
    S("t12l5-s13", "Food waste can be turned into compost.", "Resto de comida pode virar adubo.", highlight=["can be turned into"]),
    S("t12l5-s14", "We don't give out plastic straws anymore.", "A gente não dá mais canudo de plástico."),
    S("t12l5-s15", "Bring your own container for your lunch.", "Traga o seu próprio pote para o seu almoço."),
    S("t12l5-s16", "Paper and plastic should be separated.", "Papel e plástico deveriam ser separados.", highlight=["should be separated"]),
]

SITUATIONS = [
    SIT("t12l5-d1", "O food truck mais verde",
        "Sexta-feira, 20 de outubro. A Emma come no food truck do Sam e repara no lixo.",
        [
            L("t12l5-d1-1", "emma", "Sam, the tacos are great, but look at all this plastic!", "Sam, os tacos estão ótimos, mas olha todo esse plástico!"),
            L("t12l5-d1-2", "sam", "I know. We throw away so much every day. What should I do?", "Eu sei. A gente joga fora tanta coisa todo dia. O que eu deveria fazer?"),
            L("t12l5-d1-3", "emma", "First, plastic straws. You don't need to give them to everybody.", "Primeiro, os canudos de plástico. Você não precisa dar para todo mundo."),
            L("t12l5-d1-4", "sam", "OK. From today, we don't give out straws anymore. Only if people ask.", "Tá. A partir de hoje, a gente não dá mais canudo. Só se a pessoa pedir."),
            L("t12l5-d1-5", "emma", "And the food waste shouldn't be thrown in the trash. It can be turned into compost for the garden.", "E os restos de comida não deveriam ir para o lixo comum. Podem virar adubo para a horta."),
            L("t12l5-d1-6", "sam", "Great idea! I'll bring it on Saturday. And the plastic bottles?", "Ótima ideia! Levo no sábado. E as garrafas de plástico?"),
            L("t12l5-d1-7", "emma", "They should be recycled. Paper and plastic should be separated.", "Deveriam ser recicladas. Papel e plástico deveriam ser separados."),
            L("t12l5-d1-8", "sam", "Reduce, reuse and recycle. My mother says that all the time!", "Reduzir, reutilizar e reciclar. A minha mãe fala isso o tempo todo!"),
        ], 3),
    SIT("t12l5-d2", "Painéis solares",
        "No mesmo dia. A Linda conta à Bia o que mudou em casa este ano.",
        [
            L("t12l5-d2-1", "linda", "Bia, did you see my roof? We put solar panels on it in the spring.", "Bia, você viu o meu telhado? Colocamos painéis solares na primavera."),
            L("t12l5-d2-2", "bia", "Really? And did it help?", "É mesmo? E ajudou?"),
            L("t12l5-d2-3", "linda", "Oh yes. Our electricity bill went down a lot. But the old windows need to be replaced too.", "Ah, sim. A nossa conta de luz baixou muito. Mas as janelas velhas precisam ser trocadas também."),
            L("t12l5-d2-4", "bia", "In my apartment, I can't do much. I turn off the lights and use my own bags.", "No meu apartamento, não dá para fazer muito. Apago as luzes e uso as minhas próprias sacolas."),
            L("t12l5-d2-5", "linda", "That's important too. And you can reuse glass bottles for many things.", "Isso também é importante. E dá para reutilizar garrafa de vidro para muita coisa."),
            L("t12l5-d2-6", "bia", "I take a container to work for my lunch every day.", "Eu levo um pote para o trabalho com o meu almoço todo dia."),
            L("t12l5-d2-7", "linda", "Well done. Small things, every day. That's how we change things.", "Muito bem. Coisas pequenas, todo dia. É assim que a gente muda as coisas."),
        ], 3),
]

VOCAB = [
    V("v3-garbage", "garbage", "lixo", "substantivo", "ˈɡɑːrbɪdʒ", "t12l5-s7", note="Nos EUA, *garbage* e *trash* são sinônimos. Incontável."),
    V("v3-waste", "waste", "desperdício, resíduo; desperdiçar", "substantivo", "weɪst", "t12l5-s8", note="*Food waste* = resto de comida. Verbo: *Don't waste water.*"),
    V("v3-reduce", "reduce", "reduzir", "verbo", "rɪˈduːs", "t12l5-s9"),
    V("v3-reuse", "reuse", "reutilizar", "verbo", "ˌriːˈjuːz", "t12l5-s10", note="*re-* (de novo) + *use*."),
    V("v3-solar-panel", "solar panel", "painel solar", "substantivo", "ˌsoʊlɚ ˈpænəl", "t12l5-s11"),
    V("v3-electricity", "electricity", "eletricidade, luz", "substantivo", "ɪˌlekˈtrɪsəti", "t12l5-s12", note="*Electricity bill* = conta de luz."),
    V("v3-compost", "compost", "adubo, composto orgânico", "substantivo", "ˈkɑːmpoʊst", "t12l5-s13"),
    V("v3-straw", "straw", "canudo", "substantivo", "strɔː", "t12l5-s14"),
    V("v3-container", "container", "pote, recipiente", "substantivo", "kənˈteɪnɚ", "t12l5-s15"),
    V("v3-separate", "separate", "separar", "verbo", "ˈsepəreɪt", "t12l5-s16", note="Como adjetivo (*separado*), a pronúncia muda: \"SÉ-prat\"."),
]

GRAMMAR = [
    G("g-should-be", "should be + particípio e need to", 10, [
        T("**should be** + particípio = o que **deveria ser feito** (passiva com conselho). **need to** + verbo = o que é preciso fazer; **need to be** + particípio = o que precisa ser feito."),
        TB(["Forma", "Sentido", "Exemplo"],
           [["should be + particípio", "deveria ser feito", "Plastic bottles should be recycled."], ["shouldn't be + particípio", "não deveria ser feito", "Food waste shouldn't be thrown in the trash."],
            ["need to + verbo", "precisar fazer", "We need to use less plastic."], ["don't need to + verbo", "não precisar fazer", "You don't need to buy new bags."],
            ["need to be + particípio", "precisar ser feito", "The old windows need to be replaced."]]),
        T("Lembre: *throw – threw – thrown* (jogar). *Throw away* = jogar fora."),
        EX("t12l5-s1"), EX("t12l5-s2"), EX("t12l5-s3"), EX("t12l5-s4"), EX("t12l5-s5"), EX("t12l5-s6"),
        WARN("✗ *Bottles should be recycle.* → ✓ *Bottles should be recycled.*\n\n✗ *Bottles should recycled.* → ✓ *Bottles should be recycled.*\n\n"
             "✗ *You don't need buy new bags.* → ✓ *You don't need to buy new bags.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-reciclagem", "Reciclagem e energia", 4, [
        T("Os três R: *reduce* (reduzir), *reuse* (reutilizar), *recycle* (reciclar). Em casa: *solar panels*, *electricity bill*, *compost*."),
        EX("t12l5-s9"), EX("t12l5-s11"), EX("t12l5-s13"), EX("t12l5-s16"),
        CULT("Em Chicago, a coleta seletiva usa uma lixeira azul (*blue cart*) para papel, plástico e vidro. Várias cidades americanas proibiram canudos de plástico ou só dão canudo quando o cliente pede."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Plastic bottles should be ___.", ["recycled", "recycle", "recycling"], 0, "*Should be* + particípio."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Food waste shouldn't be thrown in the trash.", "Food waste shouldn't thrown in the trash.", "Food waste shouldn't be throw in the trash."], 0, "*Shouldn't be* + particípio."),
    MC("e3", "grammar", "Complete a frase.", "You don't need ___ new bags.", ["to buy", "buy", "buying"], 0, "*Need to* + verbo."),
    FB("e4", "grammar", "Complete: \"As janelas velhas precisam ser trocadas.\"", "The old windows need to [[1]] replaced.", [["be"]], "*Need to be* + particípio."),
    MC("e5", "grammar", "Complete a frase.", "Paper and plastic should be ___.", ["separated", "separate", "separating"], 0, "*Should be* + particípio."),
    MC("e6", "vocabulary", "O que significa *reuse*?", "You can reuse glass bottles for many things.", ["reutilizar", "reciclar", "reduzir"], 0, "*Reuse* = reutilizar."),
    MC("e7", "vocabulary", "O que é *a straw*?", "We don't give out plastic straws anymore.", ["um canudo", "uma sacola", "um pote"], 0, "*Straw* = canudo."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Our electricity ___ went down a lot.", ["bill", "waste", "panel"], 0, "*Electricity bill* = conta de luz."),
    ORD("e9", "Monte a frase: \"Garrafas de plástico deveriam ser recicladas.\"", sentence="t12l5-s1", distractors=["recycle"]),
    LS("e10", "Qual frase você ouviu?", "t12l5-s13", "choose_text",
       ["Food waste can be turned into compost.", "Food waste can't be turned into compost.", "Food waste should be thrown away."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t12l5-s11", "choose_translation",
       ["Eles colocaram painéis solares no telhado.", "Eles consertaram o telhado.", "Eles compraram uma casa com painéis solares."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t12l5-s4", "dictation", accept=["We need to use less plastic."], use=P),
]

LESSON = lesson(
    "intermediario-t12-l5", TOPIC, "Soluções",
    "should be + particípio e need to (be) para falar do que deveria ou precisa ser feito, e o vocabulário de reciclagem, lixo e energia.",
    ["Usar should be + particípio", "Usar need to e need to be + particípio",
     "Falar de reciclagem e lixo", "Falar de energia em casa"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
