from alpha import *

TOPIC = "pre-intermediario-t3"
LEX = []

SENTENCES = [
    S("t3l2-s1", "Come on! It's going to rain.", "Vamos! Vai chover.", highlight=["Come on", "going to rain"]),
    S("t3l2-s2", "Look at the sky! It's going to snow.", "Olha o céu! Vai nevar.", highlight=["going to snow"]),
    S("t3l2-s3", "There are big, dark clouds in the sky.", "Tem nuvens grandes e escuras no céu."),
    S("t3l2-s4", "It's very cloudy today.", "Está muito nublado hoje."),
    S("t3l2-s5", "Be careful! The street is wet.", "Cuidado! A rua está molhada.", highlight=["Be careful"]),
    S("t3l2-s6", "The traffic is terrible today.", "O trânsito está horrível hoje."),
    S("t3l2-s7", "Hurry up! We're going to miss the bus.", "Anda logo! Nós vamos perder o ônibus.", highlight=["going to miss"]),
    S("t3l2-s8", "I miss my family in Brazil.", "Eu sinto falta da minha família no Brasil.", highlight=["miss"]),
    S("t3l2-s9", "The weather forecast says it's going to snow tomorrow.", "A previsão do tempo diz que vai nevar amanhã."),
    S("t3l2-s10", "The temperature is going to drop tonight.", "A temperatura vai cair hoje à noite."),
    S("t3l2-s11", "My shoes are wet, but my coat is dry.", "Os meus sapatos estão molhados, mas o meu casaco está seco."),
    S("t3l2-s12", "Careful! You're going to fall!", "Cuidado! Você vai cair!", highlight=["going to fall"]),
    S("t3l2-s13", "We're late. Tom isn't going to be happy.", "Estamos atrasados. O Tom não vai ficar feliz.", highlight=["isn't going to be"]),
    S("t3l2-s14", "Is it going to be cold this weekend?", "Vai fazer frio neste fim de semana?"),
    S("t3l2-s15", "It's going to be a beautiful day.", "Vai ser um dia lindo."),
]

SITUATIONS = [
    SIT("t3l2-d1", "Saindo do escritório",
        "Quinta-feira, 4 de março, fim do expediente. A Emma e a Bia olham pela janela.",
        [
            L("t3l2-d1-1", "emma", "Look at the sky, Bia! It's going to rain.", "Olha o céu, Bia! Vai chover."),
            L("t3l2-d1-2", "bia", "Oh no. I don't have an umbrella.", "Ah, não. Eu não estou com guarda-chuva."),
            L("t3l2-d1-3", "emma", "Come on! We're going to miss the bus!", "Vamos! A gente vai perder o ônibus!"),
            L("t3l2-d1-4", "bia", "Wait! What does the weather forecast say?", "Espera! O que diz a previsão do tempo?"),
            L("t3l2-d1-5", "emma", "Storms tonight. And the temperature is going to drop.", "Tempestades à noite. E a temperatura vai cair."),
            L("t3l2-d1-6", "bia", "Then it's going to snow, not rain!", "Então vai nevar, não chover!"),
            L("t3l2-d1-7", "emma", "Ha! Welcome to Chicago in March!", "Rá! Bem-vinda a Chicago em março!"),
        ], 2),
    SIT("t3l2-d2", "De bicicleta na chuva?",
        "Na porta do café, o Rafa pega a bicicleta, e o Sam olha as nuvens.",
        [
            L("t3l2-d2-1", "sam", "Rafa, be careful! The streets are wet.", "Rafa, cuidado! As ruas estão molhadas."),
            L("t3l2-d2-2", "rafa", "It's OK. It's going to be dry soon.", "Tudo bem. Logo vai secar.",
              note="O Rafa quase disse *Is going to be dry* (✗). Como no presente, o clima precisa do sujeito *it*: *It's going to…*"),
            L("t3l2-d2-3", "sam", "No, it isn't. Look at those clouds!", "Não vai, não. Olha aquelas nuvens!"),
            L("t3l2-d2-4", "rafa", "Oh. You're right. It's going to rain again.", "Ah. Você tem razão. Vai chover de novo."),
            L("t3l2-d2-5", "sam", "Take the train today. The traffic is terrible.", "Pega o trem hoje. O trânsito está horrível."),
            L("t3l2-d2-6", "rafa", "OK, OK. I miss the summer!", "Tá bom, tá bom. Que saudade do verão!"),
        ], 2),
]

VOCAB = [
    V("v2-come-on", "come on", "vamos!, anda!, força!", "phrasal verb", "ˌkʌm ˈɑːn", "t3l2-s1",
      note="Item 25 da trilha. Interjeição para apressar ou animar alguém: *Come on! We're late.* Também é \"ah, para!\": *Come on, that's not true!*",
      tags=["phrasal-verb"]),
    V("v2-cloud", "cloud", "nuvem", "substantivo", "klaʊd", "t3l2-s3"),
    V("v2-cloudy", "cloudy", "nublado", "adjetivo", "ˈklaʊdi", "t3l2-s4", note="*Cloud* + *y*, como *sun → sunny* e *wind → windy* (A1)."),
    V("v2-careful", "careful", "cuidadoso; cuidado!", "adjetivo", "ˈkerfəl", "t3l2-s5", note="*Be careful!* = cuidado! Sozinho, *Careful!* também funciona."),
    V("v2-traffic", "traffic", "trânsito", "substantivo (incontável)", "ˈtræfɪk", "t3l2-s6",
      note="Incontável: *The traffic is terrible.* Engarrafamento é *traffic jam*."),
    V("v2-miss", "miss", "perder (ônibus, trem); sentir falta de", "verbo", "mɪs", "t3l2-s7",
      note="Dois sentidos: *miss the bus* (perder o ônibus) e *I miss my family* (sinto falta da minha família). Perder um objeto é *lose* (T2)."),
    V("v2-temperature", "temperature", "temperatura", "substantivo", "ˈtemprətʃər", "t3l2-s10",
      note="Nos EUA, em Fahrenheit: 32 °F = 0 °C. *The temperature is going to drop* = vai esfriar."),
    V("v2-weather-forecast", "weather forecast", "previsão do tempo", "substantivo", "ˈweðər ˌfɔːrkæst", "t3l2-s9",
      note="*The weather forecast says…* = a previsão diz…"),
    V("v2-wet", "wet", "molhado", "adjetivo", "wet", "t3l2-s5"),
    V("v2-dry", "dry", "seco", "adjetivo", "draɪ", "t3l2-s11", note="Contrário de *wet*. Também é verbo: secar."),
]

GRAMMAR = [
    G("g-going-to-previsao", "Going to para previsões: estou vendo que vai acontecer", 6, [
        T("O *going to* também faz **previsões com evidência**: você vê (ou sabe) algo **agora** que mostra o que vai acontecer.\n\n"
          "*Look at the sky! It's going to rain.* (estou vendo as nuvens)\n\n"
          "*Careful! You're going to fall!* (estou vendo você escorregar)"),
        TB(["Evidência agora", "Previsão"],
           [["Look at the sky!", "It's going to rain."], ["The street is wet.", "You're going to fall!"],
            ["The weather forecast says…", "it's going to snow tomorrow."]]),
        EX("t3l2-s2"), EX("t3l2-s12"), EX("t3l2-s9"),
    ], practice=["e1", "e2", "e3"]),
    G("g-it-clima", "It's going to rain: o clima continua com it", 4, [
        T("Como no presente (*It's raining*) e no passado (*It was cold*), o clima no futuro precisa do sujeito **it**: "
          "*It's going to rain*, *It's going to be cold*, *Is it going to snow?*"),
        EX("t3l2-s14"), EX("t3l2-s15"),
        WARN("✗ *Is going to rain.* → ✓ *It's going to rain.*\n\n✗ *Going to be cold tomorrow.* → ✓ *It's going to be cold tomorrow.*"),
    ], practice=["e4", "e5"]),
    G("g-come-on-careful", "Come on! Be careful! Hurry up!", 4, [
        T("Três exclamações para o dia a dia:\n\n"
          "- **Come on!** = vamos!, anda! (apressar ou animar);\n"
          "- **Be careful!** = cuidado! (o imperativo de *be*);\n"
          "- **Hurry up!** = anda logo! (A1)."),
        EX("t3l2-s1"), EX("t3l2-s5"), EX("t3l2-s7"),
        TIP("*Miss* tem dois sentidos: *We're going to miss the bus* (perder o ônibus) e *I miss my family* (sentir falta)."),
        CULT("Em março, Chicago pode ter neve, chuva e sol na mesma semana. Por isso todo mundo confere o *weather forecast* antes de sair, e o assunto rende conversa em qualquer elevador."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    FB("e1", "grammar", "Complete a previsão.", "Look at the sky! It's [[1]] to snow.", [["going"]], "Previsão com evidência: *It's **going** to snow*."),
    MC("e2", "grammar", "Complete a frase.", "Careful! You ___ going to fall!", ["are", "is", "do"], 0, "*You **are** going to fall!*"),
    MC("e3", "grammar", "Complete a frase.", "We're late. Tom isn't going to ___ happy.", ["be", "is", "being"], 0,
       "Depois de *going to*, o verbo fica na base: **be**."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["It's going to rain.", "Is going to rain.", "It going to rain."], 0, "O clima precisa de *it* e do *be*: *It's going to rain*."),
    MC("e5", "grammar", "Complete a pergunta.", "___ it going to be cold this weekend?", ["Is", "Does", "Are"], 0, "*Is it going to…?*"),
    MC("e6", "vocabulary", "O que significa *miss* aqui?", "Hurry up! We're going to miss the bus.", ["perder", "sentir falta", "esperar"], 0,
       "*Miss the bus* = perder o ônibus."),
    MC("e7", "vocabulary", "O que significa *miss* aqui?", "I miss my family in Brazil.", ["sinto falta", "perco", "espero"], 0,
       "*I miss my family* = sinto falta da minha família."),
    MC("e8", "vocabulary", "O que é *weather forecast*?", "The weather forecast says it's going to snow tomorrow.",
       ["previsão do tempo", "temperatura", "tempestade"], 0),
    ORD("e9", "Monte a frase: \"Cuidado! A rua está molhada.\"", sentence="t3l2-s5", distractors=["dry"]),
    LS("e10", "Qual frase você ouviu?", "t3l2-s10", "choose_text",
       ["The temperature is going to drop tonight.", "The temperature is going to drop tomorrow.", "The temperature dropped last night."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l2-s11", "choose_translation",
       ["Os meus sapatos estão molhados, mas o meu casaco está seco.", "Os meus sapatos estão secos, mas o meu casaco está molhado.",
        "Os meus sapatos e o meu casaco estão molhados."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l2-s1", "dictation", accept=["Come on! It's going to rain.", "Come on! It is going to rain."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t3-l2", TOPIC, "Vai chover!",
    "Going to para previsões com evidência, o clima com it no futuro, miss nos dois sentidos e o phrasal verb come on.",
    ["Prever o que vai acontecer a partir do que você vê", "Falar do tempo no futuro com it", "Apressar e avisar alguém: Come on! Be careful!"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
