from alpha import *

TOPIC = "intermediario-t12"
LEX = []

SENTENCES = [
    S("t12l1-s1", "It will definitely be hotter next summer.", "Com certeza vai fazer mais calor no próximo verão.", highlight=["will definitely"]),
    S("t12l1-s2", "Look at those clouds. It's going to rain.", "Olha essas nuvens. Vai chover.", highlight=["It's going to rain"]),
    S("t12l1-s3", "It might snow this weekend, but I'm not sure.", "Pode nevar neste fim de semana, mas não tenho certeza.", highlight=["might snow"]),
    S("t12l1-s4", "Prices may go up again next year.", "Os preços podem subir de novo no ano que vem.", highlight=["may go up"]),
    S("t12l1-s5", "Summers are likely to get hotter in Chicago.", "É provável que os verões fiquem mais quentes em Chicago.", highlight=["are likely to get"]),
    S("t12l1-s6", "It's unlikely to snow in October.", "É pouco provável que neve em outubro.", highlight=["unlikely to snow"]),
    S("t12l1-s7", "We'll probably use up all the water.", "Provavelmente vamos gastar toda a água.", highlight=["use up"]),
    S("t12l1-s8", "Don't use up all the hot water!", "Não gaste toda a água quente!", highlight=["use up"]),
    S("t12l1-s9", "The climate is changing fast.", "O clima está mudando rápido."),
    S("t12l1-s10", "The temperature will rise by two degrees.", "A temperatura vai subir dois graus.", tts="The temperature will rise by two degrees."),
    S("t12l1-s11", "Her prediction was right.", "A previsão dela estava certa."),
    S("t12l1-s12", "We only have one planet.", "Só temos um planeta."),
    S("t12l1-s13", "The ice is melting.", "O gelo está derretendo."),
    S("t12l1-s14", "Air pollution is a big problem in many cities.", "A poluição do ar é um grande problema em muitas cidades."),
    S("t12l1-s15", "Climate change is a global problem.", "A mudança climática é um problema global."),
    S("t12l1-s16", "The lake will definitely not freeze this year.", "O lago com certeza não vai congelar este ano."),
]

SITUATIONS = [
    SIT("t12l1-d1", "Previsões",
        "Segunda-feira, 9 de outubro. Está fazendo 28 graus em pleno outubro, e a Emma e a Bia conversam no parque à beira do lago.",
        [
            L("t12l1-d1-1", "bia", "It's October, and it's so hot! Is it always like this in Chicago?", "É outubro, e está tão quente! É sempre assim em Chicago?"),
            L("t12l1-d1-2", "emma", "Not really. The climate is changing fast. Summers are likely to get hotter here.", "Não muito. O clima está mudando rápido. É provável que os verões fiquem mais quentes aqui."),
            L("t12l1-d1-3", "bia", "Will it snow this winter?", "Vai nevar neste inverno?"),
            L("t12l1-d1-4", "emma", "Oh, it will definitely snow. But it's unlikely to snow in October now.", "Ah, com certeza vai nevar. Mas é pouco provável que neve em outubro hoje em dia."),
            L("t12l1-d1-5", "bia", "Linda says that when she was young, people walked on the ice on the lake in winter.", "A Linda diz que, quando ela era jovem, as pessoas andavam no gelo do lago no inverno."),
            L("t12l1-d1-6", "emma", "Now the ice is melting earlier every year. Scientists say the temperature might rise by two degrees.", "Agora o gelo derrete mais cedo a cada ano. Os cientistas dizem que a temperatura pode subir dois graus.", tts="Now the ice is melting earlier every year. Scientists say the temperature might rise by two degrees."),
            L("t12l1-d1-7", "bia", "That's scary. We only have one planet.", "Que assustador. Só temos um planeta."),
            L("t12l1-d1-8", "emma", "Exactly. That's why I'm starting a garden with my neighbors. I'll tell you about it!", "Exatamente. Por isso vou começar uma horta com os meus vizinhos. Vou te contar!"),
        ], 3),
    SIT("t12l1-d2", "A água quente",
        "Na mesma noite. O Rafa sai do banho no studio em Pilsen e liga para o Sam, que mora no mesmo prédio.",
        [
            L("t12l1-d2-1", "sam", "Rafa, did you use up all the hot water again?", "Rafa, você gastou toda a água quente de novo?"),
            L("t12l1-d2-2", "rafa", "Sorry! It's going to be hot again tomorrow, so you don't need hot water!", "Desculpa! Vai fazer calor de novo amanhã, então você não precisa de água quente!"),
            L("t12l1-d2-3", "sam", "Very funny. You stay in the shower for thirty minutes!", "Muito engraçado. Você fica trinta minutos no chuveiro!", tts="Very funny. You stay in the shower for thirty minutes!"),
            L("t12l1-d2-4", "rafa", "OK, my prediction: next month I'll use less water.", "Tá, a minha previsão: no mês que vem vou usar menos água."),
            L("t12l1-d2-5", "sam", "You might, but I don't think so!", "Pode ser, mas acho que não!"),
            L("t12l1-d2-6", "rafa", "I will definitely try. Emma says pollution and climate change are everyone's problem.", "Com certeza vou tentar. A Emma diz que a poluição e a mudança climática são problema de todos."),
            L("t12l1-d2-7", "sam", "She's right. Prices may go up too. Water isn't free!", "Ela tem razão. Os preços podem subir também. Água não é de graça!"),
        ], 3),
]

VOCAB = [
    V("v3-use-up", "use up", "gastar tudo, consumir até acabar", "phrasal verb", "ˌjuːz ˈʌp", "t12l1-s8",
      note="Separável: *use up the water* / *use it up*.", tags=["phrasal-verb"]),
    V("v3-climate", "climate", "clima (de uma região, a longo prazo)", "substantivo", "ˈklaɪmət", "t12l1-s9", note="*Weather* = o tempo de hoje; *climate* = o clima ao longo dos anos."),
    V("v3-unlikely", "unlikely", "improvável", "adjetivo", "ʌnˈlaɪkli", "t12l1-s6", note="*be unlikely to* + verbo."),
    V("v3-rise", "rise", "subir, aumentar", "verbo", "raɪz", "t12l1-s10", note="Irregular: *rise – rose – risen*."),
    V("v3-prediction", "prediction", "previsão, palpite", "substantivo", "prɪˈdɪkʃən", "t12l1-s11"),
    V("v3-planet", "planet", "planeta", "substantivo", "ˈplænət", "t12l1-s12"),
    V("v3-melt", "melt", "derreter", "verbo", "melt", "t12l1-s13"),
    V("v3-pollution", "pollution", "poluição", "substantivo", "pəˈluːʃən", "t12l1-s14"),
    V("v3-global", "global", "global, mundial", "adjetivo", "ˈɡloʊbəl", "t12l1-s15"),
    V("v3-climate-change", "climate change", "mudança climática", "substantivo", "ˈklaɪmət tʃeɪndʒ", "t12l1-s15"),
    V("v3-freeze", "freeze", "congelar", "verbo", "friːz", "t12l1-s16", note="Irregular: *freeze – froze – frozen*."),
]

GRAMMAR = [
    G("g-previsoes", "Previsões e probabilidade", 10, [
        T("Para falar do futuro com **mais ou menos certeza**:"),
        TB(["Certeza", "Forma", "Exemplo"],
           [["100%", "will definitely", "It will definitely be hotter."], ["90%", "be likely to / will probably", "Summers are likely to get hotter."],
            ["evidência agora", "be going to", "Look at those clouds. It's going to rain."], ["50%", "may / might", "It might snow this weekend."],
            ["10%", "be unlikely to / probably won't", "It's unlikely to snow in October."], ["0%", "definitely won't", "The lake will definitely not freeze."]]),
        EX("t12l1-s1"), EX("t12l1-s2"), EX("t12l1-s3"), EX("t12l1-s4"), EX("t12l1-s5"), EX("t12l1-s6"),
        WARN("✗ *It might to snow.* → ✓ *It might snow.* (sem *to* depois de *may/might*)\n\n✗ *It's likely snow.* → ✓ *It's likely to snow.*\n\n"
             "Posição: *will definitely* / *will probably* (afirmativa) e *definitely won't* / *probably won't* (negativa)."),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-clima", "Clima e use up", 4, [
        T("*Use up* = gastar até acabar. *Don't use up all the hot water!*"),
        EX("t12l1-s7"), EX("t12l1-s9"), EX("t12l1-s13"), EX("t12l1-s15"),
        CULT("Chicago tem invernos muito frios, e o lago Michigan às vezes congela perto da margem. Com a mudança climática, o gelo dura menos a cada inverno, e as ondas de calor no verão estão mais comuns."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Você tem 100% de certeza.", "It ___ be hotter next summer.", ["will definitely", "might", "is unlikely to"], 0, "100%: *will definitely*."),
    MC("e2", "grammar", "Você vê nuvens escuras agora.", "Look at those clouds. ___ rain.", ["It's going to", "It might to", "It is likely"], 0, "Evidência: *be going to*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["It might snow.", "It might to snow.", "It might snows."], 0, "*Might* + verbo sem *to*."),
    FB("e4", "grammar", "Complete: \"É provável que os verões fiquem mais quentes.\"", "Summers are [[1]] to get hotter.", [["likely"]], "*Be likely to*."),
    MC("e5", "grammar", "Você acha que quase não vai nevar.", "It's ___ to snow in October.", ["unlikely", "definitely", "going"], 0, "*Be unlikely to*."),
    MC("e6", "vocabulary", "O que significa *use up*?", "Don't use up all the hot water!", ["gastar tudo", "esquentar", "guardar"], 0, "*Use up* = gastar até acabar."),
    MC("e7", "vocabulary", "O que significa *melt*?", "The ice is melting.", ["derreter", "congelar", "crescer"], 0, "*Melt* = derreter."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Air ___ is a big problem in many cities.", ["pollution", "prediction", "planet"], 0, "*Pollution* = poluição."),
    ORD("e9", "Monte a frase: \"Não gaste toda a água quente!\"", sentence="t12l1-s8", distractors=["down"]),
    LS("e10", "Qual frase você ouviu?", "t12l1-s3", "choose_text",
       ["It might snow this weekend, but I'm not sure.", "It will snow this weekend, I'm sure.", "It might rain this weekend, but I'm not sure."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t12l1-s15", "choose_translation",
       ["A mudança climática é um problema global.", "O clima global está ótimo.", "A mudança de cidade é um problema."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t12l1-s12", "dictation", accept=["We only have one planet."], use=P),
]

LESSON = lesson(
    "intermediario-t12-l1", TOPIC, "O que vai acontecer?",
    "Previsões com will, going to, may e might, os graus de certeza (will definitely, be likely to, be unlikely to), o vocabulário do clima e o phrasal verb use up.",
    ["Fazer previsões com will, going to, may e might", "Graduar a certeza com definitely, likely e unlikely",
     "Falar do clima e da mudança climática", "Usar use up"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
