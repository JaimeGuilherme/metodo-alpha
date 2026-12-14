from alpha import *

TOPIC = "intermediario-t1"
LEX = ["felt"]

SENTENCES = [
    S("t1l5-s1", "It gets dark very early in Chicago in the winter.", "Escurece muito cedo em Chicago no inverno.",
      literal="Fica escuro muito cedo em Chicago no inverno.", highlight=["gets dark"]),
    S("t1l5-s2", "I got lost on the subway on my first day.", "Eu me perdi no metrô no meu primeiro dia.", highlight=["got lost"]),
    S("t1l5-s3", "At first, I got homesick every weekend.", "No começo, eu ficava com saudade de casa todo fim de semana.", highlight=["got homesick"]),
    S("t1l5-s4", "I felt lonely in my first winter here.", "Eu me senti sozinha no meu primeiro inverno aqui."),
    S("t1l5-s5", "Bia has become more confident at work.", "A Bia ficou mais confiante no trabalho.", highlight=["has become"]),
    S("t1l5-s6", "Tom's family moved to the suburbs in 2020.", "A família do Tom se mudou para o subúrbio em 2020.",
      tts="Tom's family moved to the suburbs in twenty twenty."),
    S("t1l5-s7", "The trains are very crowded in the morning.", "Os trens ficam muito lotados de manhã."),
    S("t1l5-s8", "I'm trying to cut down on coffee.", "Estou tentando diminuir o café.", highlight=["cut down on"]),
    S("t1l5-s9", "The traffic got worse after the holidays.", "O trânsito piorou depois das festas.", highlight=["got worse"]),
    S("t1l5-s10", "I used to live with my parents. Now I'm more independent.", "Eu morava com os meus pais. Agora sou mais independente."),
    S("t1l5-s11", "Linda lived in Brooklyn for twenty years.", "A Linda morou no Brooklyn por vinte anos.", highlight=["lived"],
      note="Com a duração exata (*for twenty years*), use o *past simple*, não *used to*."),
    S("t1l5-s12", "I moved to Chicago in 2026.", "Eu me mudei para Chicago em 2026.", tts="I moved to Chicago in twenty twenty-six.",
      note="Um fato que aconteceu uma vez: *past simple*."),
    S("t1l5-s13", "Rafa gets anxious before interviews.", "O Rafa fica ansioso antes de entrevistas."),
    S("t1l5-s14", "When I was a kid, I used to get bored on Sundays.", "Quando eu era criança, eu ficava entediada aos domingos."),
    S("t1l5-s15", "It started to snow, and it got very cold.", "Começou a nevar e ficou muito frio.", highlight=["started to", "got"]),
    S("t1l5-s16", "Emma cut down on sugar last year.", "A Emma diminuiu o açúcar no ano passado."),
]

SITUATIONS = [
    SIT("t1l5-d1", "Fotos do primeiro inverno",
        "Domingo, 30 de janeiro. Neva lá fora. A Bia e o Rafa olham fotos do primeiro inverno deles em Chicago.",
        [
            L("t1l5-d1-1", "rafa", "Look at this photo! It was our first week in Chicago.", "Olha esta foto! Foi a nossa primeira semana em Chicago."),
            L("t1l5-d1-2", "bia", "I remember. I got lost on the subway that day.", "Eu lembro. Eu me perdi no metrô naquele dia."),
            L("t1l5-d1-3", "rafa", "And you used to call your mother every night.", "E você ligava para a sua mãe toda noite."),
            L("t1l5-d1-4", "bia", "I got homesick every weekend. I felt very lonely.", "Eu ficava com saudade de casa todo fim de semana. Eu me sentia muito sozinha."),
            L("t1l5-d1-5", "rafa", "And now look at you! You've become very confident.", "E agora olha para você! Você ficou muito confiante."),
            L("t1l5-d1-6", "bia", "Thanks. And you used to drink six coffees a day!", "Valeu. E você tomava seis cafés por dia!"),
            L("t1l5-d1-7", "rafa", "I know. I'm trying to cut down on coffee. I get anxious.", "Eu sei. Estou tentando diminuir o café. Eu fico ansioso."),
            L("t1l5-d1-8", "bia", "Life has changed a lot, right?", "A vida mudou muito, né?"),
            L("t1l5-d1-9", "rafa", "Yes. But one thing is the same: it gets dark at four thirty!", "É. Mas uma coisa continua igual: escurece às quatro e meia!",
              note="Em inglês, a mudança de estado é *get* + adjetivo: *it gets dark*, *I got lost*, *I get anxious*."),
        ], 3),
    SIT("t1l5-d2", "A casa do Tom",
        "Segunda-feira, 31 de janeiro. Na hora do almoço, a Emma pergunta ao Tom sobre a vida no subúrbio.",
        [
            L("t1l5-d2-1", "emma", "Tom, did you use to live in the city?", "Tom, você morava na cidade?"),
            L("t1l5-d2-2", "tom", "Yes, we lived downtown for ten years.", "Sim, nós moramos no centro por dez anos."),
            L("t1l5-d2-3", "emma", "Why did you move to the suburbs?", "Por que vocês se mudaram para o subúrbio?"),
            L("t1l5-d2-4", "tom", "The kids got bigger, and our apartment got very small.", "As crianças cresceram, e o nosso apartamento ficou muito pequeno."),
            L("t1l5-d2-5", "emma", "Do you miss the city?", "Você sente falta da cidade?"),
            L("t1l5-d2-6", "tom", "Sometimes. But the trains are always crowded, and the traffic got worse.", "Às vezes. Mas os trens estão sempre lotados, e o trânsito piorou."),
            L("t1l5-d2-7", "emma", "And the kids? Are they happy?", "E as crianças? Elas estão felizes?"),
            L("t1l5-d2-8", "tom", "Very happy. They've become very independent.", "Muito felizes. Elas ficaram bem independentes."),
        ], 2),
]

VOCAB = [
    V("v3-cut-down-on", "cut down (on)", "diminuir, reduzir (o consumo de algo)", "phrasal verb", "ˌkʌt ˈdaʊn ɑːn", "t1l5-s8",
      note="Com o que você reduz, use *on*: *cut down on coffee*. Sem objeto, sem *on*: *I'm trying to cut down*. *Cut* não muda no passado.",
      tags=["phrasal-verb"]),
    V("v3-get-lost", "get lost", "perder-se", "expressão", "ˌɡet ˈlɔːst", "t1l5-s2",
      note="\"Eu me perdi\" é *I got lost*, sem *me*. Atenção: *Get lost!* sozinho é \"suma daqui!\"."),
    V("v3-get-worse", "get worse", "piorar", "expressão", "ˌɡet ˈwɝːs", "t1l5-s9", note="O contrário é *get better* (melhorar), do A2."),
    V("v3-homesick", "homesick", "com saudade de casa", "adjetivo", "ˈhoʊmsɪk", "t1l5-s3",
      note="*Feel homesick* ou *get homesick*. É a saudade de casa e da família quando você está longe."),
    V("v3-lonely", "lonely", "solitário, sozinho (triste)", "adjetivo", "ˈloʊnli", "t1l5-s4",
      note="*Alone* (A2) é estar sem companhia. *Lonely* é **sentir-se** sozinho e triste."),
    V("v3-confident", "confident", "confiante", "adjetivo", "ˈkɑːnfɪdənt", "t1l5-s5", note="Falso amigo: \"confidente\" (pessoa) é *confidant*."),
    V("v3-independent", "independent", "independente", "adjetivo", "ˌɪndɪˈpendənt", "t1l5-s10"),
    V("v3-suburbs", "suburbs", "subúrbio, bairros residenciais fora do centro", "substantivo", "ˈsʌbɝːbz", "t1l5-s6",
      note="Nos EUA, *the suburbs* são bairros de casas com quintal, longe do centro, muitas vezes de classe média. Não é periferia pobre."),
    V("v3-crowded", "crowded", "lotado, cheio de gente", "adjetivo", "ˈkraʊdɪd", "t1l5-s7"),
    V("v3-change", "change", "mudar; trocar", "verbo", "tʃeɪndʒ", "t1l5-d1-8",
      note="*Life has changed* = a vida mudou. Mudar de casa é *move*: *We moved to the suburbs*."),
    V("v3-anxious", "anxious", "ansioso, preocupado", "adjetivo", "ˈæŋkʃəs", "t1l5-s13",
      note="Pronúncia: \"ÉNK-shus\". *Get anxious about something* = ficar ansioso com algo."),
]

GRAMMAR = [
    G("g-get-adjetivo", "Get + adjetivo: ficar, tornar-se", 7, [
        T("Para dizer que algo **mudou de estado**, o inglês do dia a dia usa **get** + adjetivo. Em português, quase sempre é \"ficar\":\n\n"
          "- *It gets dark early.* (escurece cedo)\n- *I got lost.* (eu me perdi)\n- *The traffic got worse.* (o trânsito piorou)\n- *Rafa gets anxious.* (o Rafa fica ansioso)\n\n"
          "**Become** (A2) tem o mesmo sentido, mas é mais formal e combina com mudanças lentas: *Bia has become more confident.*"),
        TB(["Get + adjetivo", "Sentido"],
           [["get dark", "escurecer"], ["get lost", "perder-se"], ["get worse / get better", "piorar / melhorar"],
            ["get homesick", "ficar com saudade de casa"], ["get anxious / get bored", "ficar ansioso / entediado"]]),
        EX("t1l5-s1"), EX("t1l5-s9"), EX("t1l5-s5"), EX("t1l5-s15"),
        WARN("✗ *It became to rain.* → ✓ *It started to rain.*\n\n*Become* não leva *to* + verbo. Para \"começar a\", use *start to* ou *start* + -ing."),
        TIP("*Get* no passado é *got*: *I got lost*, *It got very cold*. Para sentimentos, também se usa *feel* (passado *felt*): *I felt lonely*."),
    ], practice=["e1", "e2", "e3", "e9"], variations=[
        VAR("var-get-adj", "Get + adjetivo em vários tempos", "Tempo", [
            ("presente", "t1l5-s1"), ("passado", "t1l5-s2"), ("passado (comparativo)", "t1l5-s9"), ("hábito do passado", "t1l5-s14")]),
    ]),
    G("g-used-to-past", "Used to × past simple", 6, [
        T("**Used to** fala de hábitos ou estados que **duraram um tempo e acabaram**: *I used to live with my parents.*\n\n"
          "O **past simple** serve para tudo isso também, e é **obrigatório** em dois casos:\n\n"
          "1. um fato que aconteceu **uma vez**: *I moved to Chicago in 2026.*\n"
          "2. uma duração ou um número exato: *Linda lived in Brooklyn for twenty years.* · *I called her three times.*"),
        TB(["Situação", "Forma", "Exemplo"],
           [["hábito ou estado que acabou", "used to ou past simple", "I used to live with my parents."],
            ["fato único", "só past simple", "I moved to Chicago in 2026."],
            ["duração exata", "só past simple", "Linda lived in Brooklyn for twenty years."]]),
        EX("t1l5-s10"), EX("t1l5-s12"), EX("t1l5-s11"),
        WARN("✗ *I used to move to Chicago in 2026.* → ✓ *I moved to Chicago in 2026.*\n\n✗ *Linda used to live in Brooklyn for twenty years.* → ✓ *Linda lived in Brooklyn for twenty years.*\n\n"
             "E não confunda com *be used to* (estar acostumado): isso fica para o B2."),
        CULT("Nos EUA, *the suburbs* têm fama de lugar de família: casas com quintal, escolas boas e muito carro. Quem mora no centro diz *I live downtown*."),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "It ___ dark very early in Chicago in the winter.", ["gets", "becomes to", "does"], 0,
       "Mudança de estado: **get** + adjetivo (*get dark* = escurecer)."),
    FB("e2", "grammar", "Complete: \"Eu me perdi no metrô.\"", "I [[1]] lost on the subway.", [["got"]], "\"Perder-se\" é *get lost*; no passado, **got lost**."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["It started to snow.", "It became to snow.", "It got to snow."], 0, "\"Começar a\" é *start to*: *become* não leva *to* + verbo."),
    MC("e4", "grammar", "Complete a frase.", "I ___ to Chicago in 2026.", ["moved", "used to move", "use to move"], 0,
       "Fato único, com data: *past simple*."),
    MC("e5", "grammar", "Complete a frase.", "Linda ___ in Brooklyn for twenty years.", ["lived", "used to live", "has lived"], 0,
       "Duração exata e terminada: *past simple*."),
    MC("e6", "grammar", "Complete a frase.", "I ___ with my parents. Now I'm more independent.", ["used to live", "use to live", "am living"], 0,
       "Estado do passado que acabou: *used to live*."),
    MC("e7", "vocabulary", "O que significa *cut down on* na frase?", "I'm trying to cut down on coffee.",
       ["diminuir", "cortar de vez", "comprar mais"], 0, "*Cut down on* = reduzir o consumo de algo."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "At first, I got ___ every weekend. I missed my family.",
       ["homesick", "crowded", "confident"], 0, "*Homesick* = com saudade de casa."),
    ORD("e9", "Monte a frase: \"O trânsito piorou depois das festas.\"", sentence="t1l5-s9", distractors=["became"]),
    LS("e10", "Qual frase você ouviu?", "t1l5-s8", "choose_text",
       ["I'm trying to cut down on coffee.", "I'm trying to cut down the coffee.", "I tried to cut down on coffee."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t1l5-s7", "choose_translation",
       ["Os trens ficam muito lotados de manhã.", "Os trens ficam vazios de manhã.", "Os trens atrasam muito de manhã."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t1l5-s4", "dictation", accept=["I felt lonely in my first winter here."], use=P),
]

LESSON = lesson(
    "intermediario-t1-l5", TOPIC, "A vida mudou",
    "Get + adjetivo e become para mudanças, used to × past simple e o vocabulário de mudança de vida e de cidade.",
    ["Dizer que algo mudou com get + adjetivo", "Diferenciar get e become",
     "Escolher entre used to e o past simple", "Contar como a sua vida mudou depois de uma mudança"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
