from alpha import *

TOPIC = "pre-intermediario-t9"
# integração: todos os tempos juntos · cartão-postal
LEX = []

POSTCARD = [
    ("t9l5-d3-1", "Dear Linda, here we are in New York!", "Querida Linda, aqui estamos em Nova York!", None),
    ("t9l5-d3-2", "Your tips were great. We took the ferry yesterday, and we saw the Statue of Liberty.", "As suas dicas foram ótimas. Pegamos a balsa ontem e vimos a Estátua da Liberdade.", None),
    ("t9l5-d3-3", "Last night we saw a musical on Broadway. It was amazing!", "Ontem à noite vimos um musical na Broadway. Foi incrível!", None),
    ("t9l5-d3-4", "Today we walked across the Brooklyn Bridge, and we visited your old street in Brooklyn.", "Hoje atravessamos a Ponte do Brooklyn a pé e visitamos a sua antiga rua no Brooklyn.", None),
    ("t9l5-d3-5", "I bought a souvenir for you, but it's a surprise!", "Comprei uma lembrancinha para você, mas é surpresa!", None),
    ("t9l5-d3-6", "We're flying home on Sunday. See you soon! Love, Bia.", "Voltamos para casa no domingo. Até logo! Beijos, Bia.", None),
]
PASSAGE_POSTCARD = " ".join(t for _, t, _, _ in POSTCARD)

SENTENCES = [
    S("t9l5-s1", "We took the ferry to Staten Island.", "Pegamos a balsa para Staten Island.", highlight=["ferry"]),
    S("t9l5-s2", "We saw a musical on Broadway.", "Vimos um musical na Broadway."),
    S("t9l5-s3", "I bought a souvenir for Linda.", "Comprei uma lembrancinha para a Linda."),
    S("t9l5-s4", "We waited in line for an hour.", "Esperamos na fila por uma hora.", highlight=["in line"]),
    S("t9l5-s5", "Have you ever been on a ferry?", "Você já andou de balsa?", highlight=["Have you ever been"]),
    S("t9l5-s6", "We're seeing a musical tonight.", "A gente vai ver um musical hoje à noite.", highlight=["We're seeing"]),
    S("t9l5-s7", "It's bigger than in the photos.", "É maior do que nas fotos."),
    S("t9l5-s8", "You should see a musical.", "Vocês deviam ver um musical."),
    S("t9l5-s9", "We've already bought the tickets.", "Já compramos os ingressos.", highlight=["already bought"]),
    S("t9l5-s10", "The line is very long in the morning.", "A fila é muito longa de manhã."),
]

SITUATIONS = [
    SIT("t9l5-d1", "As dicas da Linda",
        "Domingo, 21 de novembro. A Linda cresceu no Brooklyn e chama a Bia e o Rafa para um café antes da viagem.",
        [
            L("t9l5-d1-1", "linda", "So, you're going to New York on Thursday!", "Então vocês vão para Nova York na quinta!"),
            L("t9l5-d1-2", "bia", "Yes! Do you have any tips for us?", "Sim! Você tem alguma dica para a gente?"),
            L("t9l5-d1-3", "linda", "Of course. Take the Staten Island Ferry. It's free, and you can see the Statue of Liberty.", "Claro. Peguem a balsa de Staten Island. É de graça, e vocês podem ver a Estátua da Liberdade."),
            L("t9l5-d1-4", "rafa", "Free? That sounds great!", "De graça? Parece ótimo!"),
            L("t9l5-d1-5", "linda", "And you should see a musical on Broadway. But the tickets are expensive.", "E vocês deviam ver um musical na Broadway. Mas os ingressos são caros."),
            L("t9l5-d1-6", "bia", "We've already bought the tickets! We're seeing a musical on Friday night.", "Já compramos os ingressos! Vamos ver um musical na sexta à noite."),
            L("t9l5-d1-7", "linda", "Wonderful! But be careful: the line for the ferry is very long in the morning.", "Que maravilha! Mas cuidado: a fila da balsa é muito longa de manhã.",
              note="Fila, no americano, é **line**: *wait in line*. *Queue* é britânico."),
            L("t9l5-d1-8", "rafa", "What about souvenirs?", "E as lembrancinhas?"),
            L("t9l5-d1-9", "linda", "Don't buy souvenirs in Times Square. They're cheaper in Brooklyn.", "Não comprem lembrancinha na Times Square. No Brooklyn é mais barato."),
        ], 3),
    SIT("t9l5-d2", "Na balsa",
        "Sexta-feira, 26 de novembro. A Bia e o Rafa estão na balsa de Staten Island.",
        [
            L("t9l5-d2-1", "rafa", "Look, Bia! There's the Statue of Liberty!", "Olha, Bia! Lá está a Estátua da Liberdade!"),
            L("t9l5-d2-2", "bia", "It's amazing! It's bigger than in the photos.", "É incrível! É maior do que nas fotos."),
            L("t9l5-d2-3", "rafa", "We waited in line for an hour, but the ferry was free!", "A gente esperou na fila por uma hora, mas a balsa foi de graça!"),
            L("t9l5-d2-4", "bia", "Linda was right. Let's take a photo!", "A Linda tinha razão. Vamos tirar uma foto!"),
            L("t9l5-d2-5", "rafa", "Have you ever been on a ferry?", "Você já andou de balsa?"),
            L("t9l5-d2-6", "bia", "Yes, once, in Rio. But this is my first time in New York!", "Já, uma vez, no Rio. Mas esta é a minha primeira vez em Nova York!"),
            L("t9l5-d2-7", "rafa", "And tonight we're seeing a musical on Broadway.", "E hoje à noite a gente vai ver um musical na Broadway."),
            L("t9l5-d2-8", "bia", "And tomorrow we're going to walk across the Brooklyn Bridge and buy souvenirs for everybody!", "E amanhã a gente vai atravessar a Ponte do Brooklyn a pé e comprar lembrancinhas para todo mundo!"),
        ], 2),
    SIT("t9l5-d3", "O cartão-postal da Bia",
        "Sábado, 27 de novembro. No hotel, a Bia escreve um cartão-postal para a Linda. Ouça a leitura.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in POSTCARD], 2),
]

VOCAB = [
    V("v2-ferry", "ferry", "balsa, barca", "substantivo", "ˈferi", "t9l5-s1", note="*Take the ferry* = pegar a balsa. A de Staten Island é de graça."),
    V("v2-musical", "musical", "musical (espetáculo)", "substantivo", "ˈmjuːzɪkəl", "t9l5-s2", note="Também adjetivo: *a musical family*."),
    V("v2-souvenir", "souvenir", "lembrancinha, suvenir", "substantivo", "ˌsuːvəˈnɪr", "t9l5-s3", note="Palavra francesa: acento no fim, \"su-ve-NÍR\"."),
    V("v2-line", "line", "fila; linha", "substantivo", "laɪn", "t9l5-s4", note="Americano: *wait in line*. O britânico diz *queue*."),
]

GRAMMAR = [
    G("g-tempos-juntos", "Todos os tempos juntos", 7, [
        T("Numa viagem, você usa quase tudo o que aprendeu no A2:"),
        TB(["Tempo", "Uso", "Exemplo"],
           [["past simple", "o que aconteceu", "We took the ferry yesterday."], ["present perfect", "experiência / já", "Have you ever been on a ferry?"],
            ["present continuous", "plano marcado", "We're seeing a musical tonight."], ["going to", "intenção", "We're going to walk across the bridge."],
            ["should", "conselho", "You should see a musical."], ["comparativo", "comparar", "It's bigger than in the photos."]]),
        EX("t9l5-s4"), EX("t9l5-s5"), EX("t9l5-s6"), EX("t9l5-s9"),
        WARN("✗ *We waited in the queue.* (britânico) → ✓ *We waited in line.* (americano)"),
        TIP("Cartão-postal: saudação (*Dear Linda*), o que você fez (passado), como foi (*It was amazing!*), o plano (*We're flying home on Sunday*) e a despedida (*Love, Bia*)."),
        CULT("A **Staten Island Ferry** é de graça e passa perto da Estátua da Liberdade. Os musicais da **Broadway** são caros, mas há bilheterias com desconto no mesmo dia, como a da Times Square."),
    ], practice=["e4", "e5", "e6", "e7"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o cartão-postal da Bia e responda.", "What did Bia and Rafa see from the ferry?", ["The Statue of Liberty.", "The Brooklyn Bridge.", "Times Square."], 0,
       passage=PASSAGE_POSTCARD, expl="*We took the ferry yesterday, and we saw the Statue of Liberty.*"),
    MC("e2", "reading", "Leia o cartão-postal da Bia e responda.", "What did they do today?", ["They walked across the Brooklyn Bridge.", "They saw a musical.", "They flew home."], 0,
       passage=PASSAGE_POSTCARD, expl="*Today we walked across the Brooklyn Bridge.*"),
    MC("e3", "reading", "Leia o cartão-postal da Bia e responda.", "When are they going home?", ["On Sunday.", "On Saturday.", "Next week."], 0,
       passage=PASSAGE_POSTCARD, expl="*We're flying home on Sunday.*"),
    MC("e4", "grammar", "Complete.", "We ___ the ferry yesterday.", ["took", "have taken", "take"], 0, "Com *yesterday*: past simple."),
    MC("e5", "grammar", "Complete.", "Have you ever ___ on a ferry?", ["been", "went", "was"], 0, "Present perfect: *been*."),
    FB("e6", "grammar", "Complete o plano marcado.", "We're [[1]] a musical tonight.", [["seeing"]], "Plano marcado: present continuous."),
    MC("e7", "grammar", "Complete.", "It's ___ than in the photos.", ["bigger", "more big", "biggest"], 0, "Comparativo curto: *bigger*."),
    MC("e8", "vocabulary", "Como se diz \"esperar na fila\" no americano?", "We waited ___ for an hour.", ["in line", "in the queue", "in the row"], 0,
       "Americano: *wait in line*."),
    MC("e9", "vocabulary", "O que é *a souvenir*?", "I bought a souvenir for Linda.", ["uma lembrancinha", "uma lembrança na memória", "um cartão-postal"], 0,
       "*Souvenir* = lembrancinha de viagem."),
    MC("e10", "vocabulary", "O que é *a ferry*?", "We took the ferry to Staten Island.", ["uma balsa", "um feriado", "uma ponte"], 0, "*Ferry* = balsa."),
    LS("e11", "Qual frase você ouviu?", "t9l5-s9", "choose_text",
       ["We've already bought the tickets.", "We already buy the tickets.", "We've just bought the tickets."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l5-s4", "dictation", accept=["We waited in line for an hour."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t9-l5", TOPIC, "Integração: a viagem a Nova York",
    "Revisão de todos os tempos do A2 na viagem a Nova York: as dicas da Linda, a balsa de Staten Island e o cartão-postal da Bia.",
    ["Usar os tempos do A2 juntos", "Pedir e dar dicas de viagem",
     "Entender um cartão-postal narrado", "Usar o vocabulário de turismo"],
    30, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
