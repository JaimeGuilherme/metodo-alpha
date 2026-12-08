from alpha import *

TOPIC = "pre-intermediario-t10"
# zero e 1º condicional · when/before/after/until + presente com sentido de futuro · before/after + -ing
LEX = ["if", "until", "before"]

SENTENCES = [
    S("t10l2-s1", "If it snows, we'll make a snowman.", "Se nevar, a gente vai fazer um boneco de neve.", highlight=["If it snows", "we'll make"]),
    S("t10l2-s2", "If he finds out, it won't be a surprise.", "Se ele descobrir, não vai ser surpresa.", highlight=["If he finds out", "won't be"]),
    S("t10l2-s3", "When Rafa arrives, we'll turn off the lights.", "Quando o Rafa chegar, a gente apaga as luzes.", highlight=["When Rafa arrives"]),
    S("t10l2-s4", "I'll buy the balloons when I finish work.", "Vou comprar as bexigas quando eu sair do trabalho.", highlight=["when I finish"]),
    S("t10l2-s5", "If you don't wear a hat, your ears hurt.", "Se você não usa gorro, as orelhas doem.", highlight=["If you don't wear"]),
    S("t10l2-s6", "When it snows, Lily makes a snowman.", "Quando neva, a Lily faz um boneco de neve."),
    S("t10l2-s7", "Before going out, put on your boots.", "Antes de sair, calce as botas.", highlight=["Before going out"]),
    S("t10l2-s8", "After making the snowman, we'll celebrate with hot tea.", "Depois de fazer o boneco de neve, a gente comemora com chá quente.", highlight=["After making"]),
    S("t10l2-s9", "I won't tell him until Sunday.", "Não vou contar para ele até domingo.", highlight=["until"]),
    S("t10l2-s10", "We need balloons and decorations.", "Precisamos de bexigas e decoração."),
    S("t10l2-s11", "How do you celebrate Christmas in Brazil?", "Como vocês comemoram o Natal no Brasil?"),
]

SITUATIONS = [
    SIT("t10l2-d1", "A festa surpresa",
        "Quarta-feira, 8 de dezembro. O aniversário de 29 anos do Rafa é no domingo, e a Bia tem um plano.",
        [
            L("t10l2-d1-1", "bia", "Rafa's birthday is on Sunday. Why don't we have a surprise party?", "O aniversário do Rafa é no domingo. Por que a gente não faz uma festa surpresa?"),
            L("t10l2-d1-2", "emma", "Great idea! Where?", "Ótima ideia! Onde?"),
            L("t10l2-d1-3", "bia", "At my place. If it snows, we'll stay inside and play games.", "Na minha casa. Se nevar, a gente fica dentro de casa e joga uns jogos.",
              note="Depois de *if*, o verbo fica no **presente**, mesmo falando do futuro: *If it snows…* ✗ *If it will snow…*"),
            L("t10l2-d1-4", "tom", "We need balloons and decorations.", "Precisamos de bexigas e decoração."),
            L("t10l2-d1-5", "bia", "I'll buy them when I finish work tomorrow.", "Vou comprar quando eu sair do trabalho amanhã.",
              note="Com *when*, *before*, *after* e *until*, também presente: *when I finish*. ✗ *when I will finish*."),
            L("t10l2-d1-6", "emma", "And what's the plan? What will we do when Rafa arrives?", "E qual é o plano? O que a gente vai fazer quando o Rafa chegar?"),
            L("t10l2-d1-7", "bia", "When Rafa arrives, we'll turn off the lights. Then we'll shout \"Surprise!\"", "Quando o Rafa chegar, a gente apaga as luzes. Aí a gente grita \"Surpresa!\""),
            L("t10l2-d1-8", "tom", "But don't tell Sam! If he finds out, he'll tell Rafa.", "Mas não conta para o Sam! Se ele descobrir, vai contar para o Rafa."),
            L("t10l2-d1-9", "bia", "Sam knows already. He's bringing the cake!", "O Sam já sabe. É ele que vai trazer o bolo!"),
        ], 2),
    SIT("t10l2-d2", "Se nevar no sábado…",
        "Quinta-feira, 9 de dezembro. Está nevando de novo, e a Linda encontra a Bia na entrada do prédio.",
        [
            L("t10l2-d2-1", "linda", "Bia, it's snowing again! Before going out, put on your boots.", "Bia, está nevando de novo! Antes de sair, calce as botas.",
              note="Depois de *before* e *after*, o verbo vai para **-ing**: *before going out*. ✗ *before to go out*."),
            L("t10l2-d2-2", "bia", "It's OK, I always wear boots when it snows.", "Pode deixar, eu sempre uso bota quando neva."),
            L("t10l2-d2-3", "linda", "Good. And wear a hat. If you don't wear a hat in December, your ears hurt!", "Ótimo. E usa gorro. Se você não usa gorro em dezembro, as orelhas doem!"),
            L("t10l2-d2-4", "bia", "I know! What are you doing this weekend?", "Eu sei! O que você vai fazer neste fim de semana?"),
            L("t10l2-d2-5", "linda", "Leo and Mia are coming. If it snows on Saturday, we'll make a snowman.", "O Leo e a Mia vêm. Se nevar no sábado, a gente vai fazer um boneco de neve."),
            L("t10l2-d2-6", "bia", "A snowman! Can I help?", "Um boneco de neve! Posso ajudar?"),
            L("t10l2-d2-7", "linda", "Of course. After making the snowman, we'll celebrate with hot tea!", "Claro. Depois de fazer o boneco, a gente comemora com chá quente!"),
        ], 2),
]

VOCAB = [
    V("v2-celebrate", "celebrate", "comemorar, celebrar", "verbo", "ˈseləbreɪt", "t10l2-s11", note="Regular. O substantivo é *celebration* (comemoração)."),
    V("v2-snowman", "snowman", "boneco de neve", "substantivo", "ˈsnoʊmæn", "t10l2-s1", note="*Snow* + *man*. Plural: *snowmen*. *Make / build a snowman.*"),
    V("v2-balloon", "balloon", "bexiga, balão", "substantivo", "bəˈluːn", "t10l2-s10", note="Acento no fim: \"ba-LÚN\". Dois *l* e dois *o*."),
    V("v2-decoration", "decoration", "decoração, enfeite", "substantivo", "ˌdekəˈreɪʃən", "t10l2-s10", note="*Christmas decorations* = enfeites de Natal."),
]

GRAMMAR = [
    G("g-condicional", "If it snows…: zero e 1º condicional", 7, [
        T("**Zero condicional** (sempre verdade, rotina): **if** + presente, presente.\n\n"
          "- *If you don't wear a hat, your ears hurt.*\n"
          "- *When it snows, Lily makes a snowman.*\n\n"
          "**1º condicional** (uma possibilidade no futuro): **if** + presente, **will** + verbo.\n\n"
          "- *If it snows, we'll make a snowman.*\n"
          "- *If he finds out, it won't be a surprise.*"),
        TB(["Tipo", "if…", "resultado"],
           [["zero (sempre)", "If you don't wear a hat,", "your ears hurt."], ["1º (futuro possível)", "If it snows on Saturday,", "we'll make a snowman."]]),
        PAT("1º condicional", "If", "<sujeito> + <presente>", ",", "<sujeito> + will / won't + <verbo>"),
        EX("t10l2-s1"), EX("t10l2-s2"), EX("t10l2-s5"), EX("t10l2-s6"),
        WARN("✗ *If it will snow, we'll stay inside.* → ✓ *If it snows, we'll stay inside.*\n\nO *will* fica só no resultado, nunca depois de *if*."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-when-before-until", "When, before, after, until + presente", 6, [
        T("Depois de **when, before, after** e **until**, o verbo fica no **presente**, mesmo com sentido de futuro:\n\n"
          "- *When Rafa **arrives**, we'll turn off the lights.*\n"
          "- *I'll buy the balloons when I **finish** work.*\n"
          "- *I won't tell him **until** Sunday.*\n\n"
          "Depois de **before** e **after**, você também pode usar **-ing**: *Before **going** out, put on your boots.*"),
        EX("t10l2-s3"), EX("t10l2-s4"), EX("t10l2-s7"), EX("t10l2-s8"), EX("t10l2-s9"),
        WARN("✗ *When I will arrive, I'll call you.* → ✓ *When I arrive, I'll call you.*\n\n✗ *before to leave* → ✓ *before leaving*"),
        CULT("Em dezembro, os americanos celebram o **Natal** (25/12) e muitas famílias judias celebram o **Hanukkah**, a festa das luzes, com oito noites de velas. É comum desejar *Happy Holidays!* para incluir todo mundo. No **Ano-Novo**, Chicago tem fogos no Navy Pier."),
    ], practice=["e5", "e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete.", "If it ___ on Saturday, we'll make a snowman.", ["snows", "will snow", "snowed"], 0, "Depois de *if*: presente."),
    MC("e2", "grammar", "Complete.", "If he finds out, it ___ a surprise.", ["won't be", "isn't being", "doesn't be"], 0, "Resultado no futuro: *won't* + verbo."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["If it snows, we'll stay inside.", "If it will snow, we'll stay inside.", "If it snows, we stay inside tomorrow."], 0, "*If* + presente, *will* no resultado."),
    MC("e4", "grammar", "Complete o zero condicional.", "If you don't wear a hat, your ears ___.", ["hurt", "will hurting", "hurting"], 0,
       "Zero condicional: presente nos dois lados."),
    MC("e5", "grammar", "Complete.", "When Rafa ___, we'll turn off the lights.", ["arrives", "will arrive", "arrive"], 0, "Depois de *when*: presente."),
    FB("e6", "grammar", "Complete com a forma certa de *go*.", "Before [[1]] out, put on your boots.", [["going"]], "*Before* + **-ing**."),
    MC("e7", "grammar", "Complete.", "I won't tell him ___ Sunday.", ["until", "if", "when"], 0, "*Until* = até."),
    MC("e8", "vocabulary", "O que é *a snowman*?", "If it snows, we'll make a snowman.", ["um boneco de neve", "um homem com frio", "uma bola de neve"], 0,
       "*Snowman* = boneco de neve."),
    MC("e9", "vocabulary", "O que significa *celebrate*?", "How do you celebrate Christmas in Brazil?", ["comemorar", "decorar", "convidar"], 0,
       "*Celebrate* = comemorar."),
    ORD("e10", "Monte a frase: \"Se nevar, a gente vai fazer um boneco de neve.\"", sentence="t10l2-s1", distractors=["will"]),
    LS("e11", "Qual frase você ouviu?", "t10l2-s3", "choose_text",
       ["When Rafa arrives, we'll turn off the lights.", "When Rafa will arrive, we'll turn off the lights.", "When Rafa arrives, we turn off the lights."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l2-s9", "dictation", accept=["I won't tell him until Sunday."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t10-l2", TOPIC, "Se nevar…",
    "Zero e 1º condicional (If it snows, we'll…), when/before/after/until com presente para o futuro e before/after + -ing, no planejamento da festa surpresa do Rafa.",
    ["Usar o 1º condicional", "Usar o zero condicional para rotinas",
     "Usar o presente depois de when, before, after e until", "Usar before e after com -ing"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
