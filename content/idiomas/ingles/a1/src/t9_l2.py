from alpha import *

TOPIC = "basico-t9"

SENTENCES = [
    S("t9l2-s1", "It's raining.", "Está chovendo.", highlight=["It's raining"]),
    S("t9l2-s2", "It's snowing in Chicago.", "Está nevando em Chicago."),
    S("t9l2-s3", "What's the weather like today? It's sunny.", "Como está o tempo hoje? Está ensolarado.", highlight=["What's the weather like"]),
    S("t9l2-s4", "It's cold in winter.", "Faz frio no inverno."),
    S("t9l2-s5", "It's hot in summer.", "Faz calor no verão."),
    S("t9l2-s6", "It's windy today.", "Está ventando hoje.", literal="Está ventoso hoje."),
    S("t9l2-s7", "It's sunny, but it isn't hot.", "Está sol, mas não está quente."),
    S("t9l2-s8", "In Chicago, it snows a lot in winter.", "Em Chicago, neva muito no inverno."),
    S("t9l2-s9", "I love spring.", "Eu adoro a primavera."),
    S("t9l2-s10", "The park is beautiful in the fall.", "O parque fica lindo no outono."),
    S("t9l2-s11", "It's thirty-two degrees.", "Está fazendo trinta e dois graus."),
    S("t9l2-s12", "There's a lot of rain in April.", "Chove muito em abril.", literal="Tem muita chuva em abril."),
]

SITUATIONS = [
    SIT("t9l2-d1", "A primeira neve",
        "Uma manhã de dezembro, no escritório. A Emma olha pela janela.",
        [
            L("t9l2-d1-1", "emma", "Look, Bia! It's snowing!", "Olha, Bia! Está nevando!"),
            L("t9l2-d1-2", "bia", "Snow! It's my first winter in Chicago.", "Neve! É o meu primeiro inverno em Chicago."),
            L("t9l2-d1-3", "emma", "What's the weather like in Belo Horizonte in winter?", "Como é o tempo em Belo Horizonte no inverno?"),
            L("t9l2-d1-4", "bia", "It's sunny, and it isn't very cold.", "Faz sol e não é muito frio."),
            L("t9l2-d1-5", "emma", "Here, it's really cold in winter. Today it's twenty degrees.", "Aqui, faz muito frio no inverno. Hoje está fazendo vinte graus."),
            L("t9l2-d1-6", "bia", "Twenty? That's nice!", "Vinte? Que gostoso!"),
            L("t9l2-d1-7", "emma", "No, Bia! Twenty degrees Fahrenheit. That's very cold!", "Não, Bia! Vinte graus Fahrenheit. É muito frio!"),
        ], 2),
    SIT("t9l2-d2", "Sem guarda-chuva",
        "Sexta à tarde. O Rafa entra no café do Sam, todo molhado.",
        [
            L("t9l2-d2-1", "rafa", "Sam! It's raining, and I don't have an umbrella!", "Sam! Está chovendo, e eu estou sem guarda-chuva!",
              note="O Rafa quase disse *Is raining!*. Em inglês, frase de clima precisa de sujeito: ***It's** raining.*"),
            L("t9l2-d2-2", "sam", "Welcome to Chicago! It's windy, too.", "Bem-vindo a Chicago! E está ventando também."),
            L("t9l2-d2-3", "rafa", "What's the weather like in Mexico in December?", "Como é o tempo no México em dezembro?"),
            L("t9l2-d2-4", "sam", "In my city, it's sunny and hot.", "Na minha cidade, faz sol e calor."),
            L("t9l2-d2-5", "rafa", "I want to go to Mexico!", "Eu quero ir para o México!"),
        ], 2),
]

VOCAB = [
    V("v-weather", "weather", "tempo (clima do dia)", "substantivo", "ˈweðɚ", "t9l2-s3",
      note="*Weather* é o tempo lá fora; *time* é o tempo do relógio. Começa com /w/ e tem /ð/: \"UÉ-dhər\"."),
    V("v-rain", "rain", "chover; chuva", "verbo / substantivo", "reɪn", "t9l2-s1", note="Verbo: *It's raining.* Substantivo incontável: *a lot of rain*."),
    V("v-snow", "snow", "nevar; neve", "verbo / substantivo", "snoʊ", "t9l2-s2", note="\"snôu\", com /s/ seco no começo."),
    V("v-sunny", "sunny", "ensolarado, com sol", "adjetivo", "ˈsʌni", "t9l2-s3", note="De *sun* (sol). *It's sunny* = está sol."),
    V("v-windy", "windy", "com vento, ventando", "adjetivo", "ˈwɪndi", "t9l2-s6", note="De *wind* (vento). Chicago é a *Windy City*."),
    V("v-hot", "hot", "quente; calor", "adjetivo", "hɑːt", "t9l2-s5", note="*It's hot* = está calor. Para comida apimentada também: *hot sauce*."),
    V("v-cold", "cold", "frio; frio (resfriado)", "adjetivo", "koʊld", "t9l2-s4", note="*It's cold* = está frio. ✗ *It's making cold*."),
    V("v-degree", "degree", "grau", "substantivo", "dɪˈɡriː", "t9l2-s11", note="Nos EUA, em Fahrenheit: *32 degrees* = 0 °C."),
    V("v-spring", "spring", "primavera", "substantivo", "sprɪŋ", "t9l2-s9", note="Estações sem *the* em geral: *I love spring.*"),
    V("v-summer", "summer", "verão", "substantivo", "ˈsʌmɚ", "t9l2-s5"),
    V("v-fall", "fall", "outono", "substantivo", "fɑːl", "t9l2-s10", note="Nos EUA, *fall* (as folhas caem); no Reino Unido, *autumn*. Costuma vir com *the*: *in the fall*."),
    V("v-winter", "winter", "inverno", "substantivo", "ˈwɪntɚ", "t9l2-s4", note="No americano, o *t* depois de *n* quase some: \"UÍ-nər\"."),
]

GRAMMAR = [
    G("g-it-clima", "It's raining, it's cold: o it obrigatório", 6, [
        T("Em português, \"está chovendo\" não tem sujeito. Em inglês, toda frase precisa de um: para o clima, o sujeito é **it**.\n\n"
          "- Chuva e neve **agora**: present continuous, *It's raining.*, *It's snowing.*\n- Como está o tempo: *be* + adjetivo, *It's cold.*, *It's sunny.*, *It's windy.*\n"
          "- O clima **em geral** (hábito): present simple, *It snows a lot in winter.*"),
        EX("t9l2-s1"), EX("t9l2-s2"), EX("t9l2-s6"), EX("t9l2-s8"),
        WARN("- ✗ *Is raining.* → ✓ ***It's** raining.*\n- ✗ *Here is cold.* → ✓ *It's cold here.*\n- ✗ *It's making cold.* (\"está fazendo frio\") → ✓ *It's cold.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-weather-like", "What's the weather like? e as estações", 5, [
        T("Para perguntar como está o tempo: **What's the weather like?** (o *like* aqui é \"como\", não \"gostar\"). Resposta: *It's sunny.* *It's raining.*\n\n"
          "As estações usam **in**: *in winter*, *in summer*, *in spring* e, no americano, *in the fall*."),
        EX("t9l2-s3"), EX("t9l2-s4"), EX("t9l2-s5"), EX("t9l2-s10"),
        WARN("- ✗ *How is the weather like?* → ✓ *What's the weather like?* (ou *How's the weather?*)\n- ✗ *on winter* → ✓ *in winter*"),
        TIP("**Pronúncia:** *weather* (tempo) e *whether* (se) soam iguais: \"UÉ-dhər\". E *cold* tem o *l* escuro: \"kôuld\", não \"cou-di\"."),
    ], practice=["e4", "e5", "e8"]),
    G("g-fahrenheit", "Fahrenheit: quanto é 20 graus?", 4, [
        T("Os EUA medem a temperatura em **Fahrenheit**. Os pontos de referência ajudam mais do que a conta:\n\n"
          "- 32 °F = 0 °C (a água congela)\n- 50 °F = 10 °C (frio)\n- 70 °F = 21 °C (agradável)\n- 90 °F = 32 °C (calor forte)\n\n"
          "Conta rápida: tire 30 e divida por 2. Assim, 70 °F ≈ (70 − 30) ÷ 2 = 20 °C."),
        EX("t9l2-s11"),
        CULT("Chicago tem invernos duros: em janeiro, é comum ficar abaixo de 20 °F (cerca de −7 °C), com neve e o vento do lago Michigan. O apelido *Windy City* vem daí (e, dizem, dos políticos que falam demais). No verão, passa fácil dos 85 °F (29 °C)."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Como se diz \"Está chovendo\"?", "Escolha a frase certa.", ["It's raining.", "Is raining.", "It raining."], 0, "Frase de clima precisa do sujeito *it*."),
    FB("e2", "grammar", "Complete: \"Está nevando em Chicago.\"", "It's [[1]] in Chicago.", [["snowing"]]),
    MC("e3", "grammar", "Como se diz \"Está frio aqui\"?", "Escolha a frase certa.", ["It's cold here.", "Here is cold.", "It's making cold here."], 0),
    MC("e4", "grammar", "Complete a pergunta.", "What's the weather ___ today?", ["like", "how", "is"], 0),
    MC("e5", "vocabulary", "Como se diz \"outono\" no inglês americano?", "in the ___", ["fall", "autumn", "spring"], 0, "*Autumn* é britânico; nos EUA, *fall*."),
    MC("e6", "vocabulary", "Em Chicago, faz 32 °F. Como está?", "It's thirty-two degrees.", ["Muito frio: 0 °C.", "Calor: 32 °C.", "Agradável: 20 °C."], 0),
    MC("e7", "vocabulary", "O termômetro marca 90 °F. Como está o tempo?", "It's ninety degrees.", ["It's hot.", "It's cold.", "It's snowing."], 0),
    FB("e8", "vocabulary", "Complete: \"Faz calor no verão.\"", "It's hot in [[1]].", [["summer"]]),
    ORD("e9", "Monte a pergunta e a resposta: \"Como está o tempo hoje? Está ensolarado.\"", sentence="t9l2-s3"),
    LS("e10", "Qual frase você ouviu?", "t9l2-s7", "choose_text", ["It's sunny, but it isn't hot.", "It's sunny, and it's hot.", "It isn't sunny, but it's hot."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l2-s8", "choose_translation",
       ["Em Chicago, neva muito no inverno.", "Em Chicago, está nevando muito agora.", "Em Chicago, não neva no inverno."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l2-s6", "dictation", accept=["It's windy today.", "It is windy today."]),
    ORD("e13", "Monte a frase: \"O parque fica lindo no outono.\"", sentence="t9l2-s10", use=P),
]

LESSON = lesson(
    "basico-t9-l2", TOPIC, "O tempo e as estações",
    "It's raining, it's cold: o it obrigatório do clima, What's the weather like?, as estações e a temperatura em Fahrenheit.",
    ["Falar do tempo com It's + -ing / adjetivo", "Perguntar What's the weather like? e usar as estações com in",
     "Entender a temperatura em Fahrenheit"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
