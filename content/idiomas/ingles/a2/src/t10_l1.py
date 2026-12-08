from alpha import *

TOPIC = "pre-intermediario-t10"
# narrativa: past simple + past continuous + sequenciadores (como a Writing Parte 7)
LEX = []

STORY = [
    ("t10l1-d2-1", "Last Saturday, Sam and I were ice skating in Millennium Park.", "No sábado passado, eu e o Sam estávamos patinando no gelo no Millennium Park.", None),
    ("t10l1-d2-2", "It was snowing, and the park was beautiful.", "Estava nevando, e o parque estava lindo.", None),
    ("t10l1-d2-3", "Suddenly, I fell, and my phone was on the ice.", "De repente, eu caí, e o meu celular foi parar no gelo.", None),
    ("t10l1-d2-4", "I looked for it, but I couldn't find it.", "Procurei, mas não consegui achar.", None),
    ("t10l1-d2-5", "Then a little kid found my phone and brought it to me.", "Aí uma criança pequena achou o meu celular e trouxe para mim.", None),
    ("t10l1-d2-6", "After that, her parents invited us for a hot drink.", "Depois disso, os pais dela convidaram a gente para uma bebida quente.", None),
    ("t10l1-d2-7", "In the end, it was a lucky day!", "No fim das contas, foi um dia de sorte!", None),
]
PASSAGE_STORY = " ".join(t for _, t, _, _ in STORY)

SENTENCES = [
    S("t10l1-s1", "I was walking home when it started to snow.", "Eu estava voltando para casa quando começou a nevar.", highlight=["was walking", "started"]),
    S("t10l1-s2", "Suddenly, the lights went out.", "De repente, as luzes apagaram.", highlight=["Suddenly"]),
    S("t10l1-s3", "At first, I was scared.", "No começo, eu fiquei com medo."),
    S("t10l1-s4", "Then Linda came to my door with some candles.", "Aí a Linda veio até a minha porta com umas velas.", highlight=["candles"]),
    S("t10l1-s5", "After that, we made tea and talked for hours.", "Depois disso, a gente fez chá e conversou por horas.", highlight=["After that"]),
    S("t10l1-s6", "In the end, the lights came back at midnight.", "No fim, a luz voltou à meia-noite.", highlight=["In the end"]),
    S("t10l1-s7", "You're lucky. Linda is a great neighbor.", "Você tem sorte. A Linda é uma ótima vizinha.", highlight=["lucky"]),
    S("t10l1-s8", "Luckily, I had my phone.", "Por sorte, eu estava com o celular.", highlight=["Luckily"]),
    S("t10l1-s9", "It was a wonderful moment.", "Foi um momento maravilhoso."),
    S("t10l1-s10", "Good luck!", "Boa sorte!"),
    S("t10l1-s11", "It was a lucky day!", "Foi um dia de sorte!"),
]

SITUATIONS = [
    SIT("t10l1-d1", "Uma noite sem luz",
        "Segunda-feira, 6 de dezembro. No escritório, a Emma pergunta à Bia sobre o fim de semana.",
        [
            L("t10l1-d1-1", "emma", "How was your weekend?", "Como foi o seu fim de semana?"),
            L("t10l1-d1-2", "bia", "Interesting! On Friday night, I was walking home when it started to snow.", "Interessante! Na sexta à noite, eu estava voltando para casa quando começou a nevar."),
            L("t10l1-d1-3", "emma", "Oh, no! Did you have an umbrella?", "Ah, não! Você estava com guarda-chuva?"),
            L("t10l1-d1-4", "bia", "No! And when I was opening my door, the lights went out.", "Não! E quando eu estava abrindo a porta, as luzes apagaram."),
            L("t10l1-d1-5", "emma", "What did you do?", "O que você fez?"),
            L("t10l1-d1-6", "bia", "At first, I was scared. Then Linda came to my door with some candles.", "No começo, fiquei com medo. Aí a Linda veio até a minha porta com umas velas."),
            L("t10l1-d1-7", "emma", "You're lucky. Linda is a great neighbor.", "Você tem sorte. A Linda é uma ótima vizinha.",
              note="\"Ter sorte\" é **be lucky**: *You're lucky*. ✗ *You have luck.*"),
            L("t10l1-d1-8", "bia", "I know! After that, we made tea and talked for hours.", "Eu sei! Depois disso, a gente fez chá e conversou por horas."),
            L("t10l1-d1-9", "emma", "And the lights?", "E a luz?"),
            L("t10l1-d1-10", "bia", "In the end, they came back at midnight. But it was a wonderful moment.", "No fim, voltou à meia-noite. Mas foi um momento maravilhoso."),
        ], 2),
    SIT("t10l1-d2", "A história do Rafa",
        "O Rafa conta, em três cenas, o que aconteceu no Millennium Park no sábado, 4 de dezembro. Ouça a leitura.",
        [L(i, "rafa", t, tr, tts=tts) for i, t, tr, tts in STORY], 2),
]

VOCAB = [
    V("v2-lucky", "lucky", "sortudo, de sorte", "adjetivo", "ˈlʌki", "t10l1-s11", note="*Be lucky* = ter sorte: *You're lucky!* ✗ *You have luck.* O advérbio é *luckily* (por sorte)."),
    V("v2-luck", "luck", "sorte", "substantivo", "lʌk", "t10l1-s10", note="*Good luck!* = boa sorte! Para \"ter sorte\", use *be lucky*."),
    V("v2-moment", "moment", "momento", "substantivo", "ˈmoʊmənt", "t10l1-s9", note="*Just a moment, please* = só um momento, por favor."),
    V("v2-candle", "candle", "vela", "substantivo", "ˈkændəl", "t10l1-s4", note="De aniversário ou para quando falta luz."),
]

GRAMMAR = [
    G("g-narrativa", "Contar uma história: os dois passados", 6, [
        T("Numa história, o **past continuous** monta o cenário (o que estava acontecendo) e o **past simple** conta os fatos (o que aconteceu):\n\n"
          "- *I **was walking** home when it **started** to snow.*\n"
          "- *When I **was opening** my door, the lights **went out**.*"),
        TB(["Tempo", "Na história", "Exemplo"],
           [["past continuous", "cenário, ação em andamento", "It was snowing."], ["past simple", "fato, ação que interrompe", "Suddenly, I fell."]]),
        EX("t10l1-s1"), EX("t10l1-s2"),
        TIP("*When* + past simple interrompe a ação longa: *I was walking home when it started to snow.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-sequenciadores", "Sequenciadores: first, then, suddenly, in the end", 5, [
        T("Para organizar a história em cenas, use os sequenciadores:"),
        TB(["Começo", "Meio", "Fim"],
           [["At first,", "Then,", "In the end,"], ["First,", "After that,", "Luckily,"], ["Last Saturday,", "Suddenly,", "It was a lucky day!"]]),
        EX("t10l1-s3"), EX("t10l1-s4"), EX("t10l1-s5"), EX("t10l1-s6"), EX("t10l1-s8"),
        WARN("✗ *You have luck.* → ✓ *You're lucky.*\n\n✗ *I had luck.* → ✓ *I was lucky.* / *Luckily, …*"),
        TIP("Na *A2 Key* (Writing Parte 7), você escreve uma história de **35 palavras ou mais** a partir de três figuras: uma cena para cada figura, com um sequenciador em cada uma."),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete.", "I ___ home when it started to snow.", ["was walking", "walked", "am walking"], 0, "Ação em andamento: past continuous."),
    MC("e2", "grammar", "Complete.", "When I was opening my door, the lights ___ out.", ["went", "were going", "go"], 0, "Ação que interrompe: past simple."),
    MC("e3", "reading", "Leia a história do Rafa e responda.", "What was the weather like?", ["It was snowing.", "It was sunny.", "It was raining."], 0,
       passage=PASSAGE_STORY, expl="*It was snowing, and the park was beautiful.*"),
    MC("e4", "reading", "Leia a história do Rafa e responda.", "Who found Rafa's phone?", ["A little kid.", "Sam.", "A police officer."], 0,
       passage=PASSAGE_STORY, expl="*Then a little kid found my phone and brought it to me.*"),
    FB("e5", "grammar", "Complete com o sequenciador do fim.", "In the [[1]], the lights came back at midnight.", [["end"]], "*In the end* = no fim das contas."),
    MC("e6", "grammar", "Como se diz \"Você tem sorte\"?", "Escolha a frase certa.", ["You're lucky.", "You have luck.", "You're luck."], 0, "*Be lucky*."),
    MC("e7", "vocabulary", "O que significa *Luckily*?", "Luckily, I had my phone.", ["Por sorte", "Finalmente", "Infelizmente"], 0, "*Luckily* = por sorte."),
    MC("e8", "vocabulary", "O que é *a candle*?", "Linda came to my door with some candles.", ["uma vela", "uma lanterna", "um cobertor"], 0, "*Candle* = vela."),
    MC("e9", "vocabulary", "O que significa *Suddenly*?", "Suddenly, the lights went out.", ["De repente", "Depois", "Devagar"], 0, "*Suddenly* = de repente."),
    ORD("e10", "Monte a frase: \"Eu estava voltando para casa quando começou a nevar.\"", sentence="t10l1-s1", distractors=["walked"]),
    LS("e11", "Qual frase você ouviu?", "t10l1-s6", "choose_text",
       ["In the end, the lights came back at midnight.", "At the end, the lights came back at midnight.", "In the end, the lights went out at midnight."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l1-s10", "dictation", accept=["Good luck!", "Good luck."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t10-l1", TOPIC, "Contando uma história",
    "Narrativa com past simple e past continuous, sequenciadores (at first, then, suddenly, in the end) e uma história em três cenas como a da prova.",
    ["Contar uma história com os dois passados", "Organizar cenas com sequenciadores",
     "Usar lucky, luckily e luck", "Escrever uma história de 35 palavras ou mais"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
