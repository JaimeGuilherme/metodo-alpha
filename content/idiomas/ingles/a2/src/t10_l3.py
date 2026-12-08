from alpha import *

TOPIC = "pre-intermediario-t10"
# os tempos do A2 juntos (linha do tempo do ano) · modelos de e-mail (25+) e de história (35+)
LEX = []

DIARY = [
    ("t10l3-d2-1", "In January, I was scared to speak English at the office.", "Em janeiro, eu tinha medo de falar inglês no escritório.", None),
    ("t10l3-d2-2", "In April, I helped Rafa with his move, and I learned a lot of new vocabulary.", "Em abril, ajudei o Rafa com a mudança e aprendi muito vocabulário novo.", None),
    ("t10l3-d2-3", "In May, my mother visited me, and I was her guide in Chicago.", "Em maio, a minha mãe me visitou, e eu fui a guia dela em Chicago.", None),
    ("t10l3-d2-4", "In November, I checked in at a hotel in New York, and I didn't have any problems.", "Em novembro, fiz o check-in num hotel em Nova York e não tive nenhum problema.", None),
    ("t10l3-d2-5", "Now I can talk about my life in English.", "Agora eu consigo falar da minha vida em inglês.", None),
    ("t10l3-d2-6", "Next year, I'm going to take the A2 Key exam.", "No ano que vem, vou fazer a prova A2 Key.", "Next year, I'm going to take the A two Key exam."),
    ("t10l3-d2-7", "If I do well, I'll celebrate with my friends!", "Se eu for bem, vou comemorar com os meus amigos!", None),
]
PASSAGE_DIARY = " ".join(t for _, t, _, _ in DIARY)

SENTENCES = [
    S("t10l3-s1", "Your English has improved a lot this year.", "O seu inglês melhorou muito este ano.", highlight=["has improved"]),
    S("t10l3-s2", "What's my level now?", "Qual é o meu nível agora?"),
    S("t10l3-s3", "I use my dictionary every day.", "Eu uso o meu dicionário todo dia."),
    S("t10l3-s4", "Grammar is important, but vocabulary is more important.", "Gramática é importante, mas vocabulário é mais importante."),
    S("t10l3-s5", "I started learning English in 2026.", "Comecei a aprender inglês em 2026.", tts="I started learning English in twenty twenty-six.", highlight=["started learning"]),
    S("t10l3-s6", "I've been in Chicago since 2026.", "Estou em Chicago desde 2026.", tts="I've been in Chicago since twenty twenty-six.", highlight=["I've been", "since"]),
    S("t10l3-s7", "Next year, I'm going to read a book every month.", "No ano que vem, vou ler um livro por mês.", highlight=["I'm going to read"]),
    S("t10l3-s8", "If you read every day, you'll improve your vocabulary.", "Se você ler todo dia, vai melhorar o seu vocabulário.", highlight=["If you read", "you'll improve"]),
    S("t10l3-s9", "I've learned a lot this year.", "Aprendi muito este ano."),
    S("t10l3-s10", "Everybody makes mistakes.", "Todo mundo erra."),
    S("t10l3-s11", "What are your plans for next year?", "Quais são os seus planos para o ano que vem?"),
]

SITUATIONS = [
    SIT("t10l3-d1", "O inglês do Rafa",
        "Sexta-feira, 10 de dezembro. No café, a Emma comenta como o inglês do Rafa mudou.",
        [
            L("t10l3-d1-1", "emma", "Rafa, your English has improved a lot this year!", "Rafa, o seu inglês melhorou muito este ano!"),
            L("t10l3-d1-2", "rafa", "Really? Thanks! I started learning English in 2026, and I've learned a lot this year.", "Sério? Valeu! Comecei a aprender inglês em 2026, e aprendi muito este ano.",
              tts="Really? Thanks! I started learning English in twenty twenty-six, and I've learned a lot this year.",
              note="O Rafa quase disse *I'm learning English since 2026* (✗). Com *since*, nunca o present continuous. No A2, diga *I started learning English in 2026*."),
            L("t10l3-d1-3", "emma", "You can tell stories, ask for help, and talk on the phone. I think you're A2 now!", "Você conta histórias, pede ajuda e fala ao telefone. Acho que você já é A2!",
              tts="You can tell stories, ask for help, and talk on the phone. I think you're A two now!"),
            L("t10l3-d1-4", "rafa", "What's my level in grammar?", "E qual é o meu nível em gramática?"),
            L("t10l3-d1-5", "emma", "Good! But you make some mistakes.", "Bom! Mas você erra algumas coisas."),
            L("t10l3-d1-6", "rafa", "I know. But everybody makes mistakes!", "Eu sei. Mas todo mundo erra!"),
            L("t10l3-d1-7", "emma", "That's true. What are your plans for next year?", "Verdade. Quais são os seus planos para o ano que vem?"),
            L("t10l3-d1-8", "rafa", "I'm going to read a book in English every month. And I'm going to use my dictionary every day.", "Vou ler um livro em inglês por mês. E vou usar o meu dicionário todo dia."),
            L("t10l3-d1-9", "emma", "Good plan! If you read every day, you'll improve your vocabulary.", "Bom plano! Se você ler todo dia, vai melhorar o seu vocabulário."),
        ], 2),
    SIT("t10l3-d2", "Meu inglês em 2027",
        "A Bia escreve no diário um resumo do ano dela em inglês. Ouça a leitura.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in DIARY], 2),
]

VOCAB = [
    V("v2-level", "level", "nível", "substantivo", "ˈlevəl", "t10l3-s2", note="*Your level is A2* = o seu nível é A2."),
    V("v2-improve", "improve", "melhorar (aperfeiçoar)", "verbo", "ɪmˈpruːv", "t10l3-s1", note="Regular. *Improve your English.* Para saúde, use *get better*."),
    V("v2-grammar", "grammar", "gramática", "substantivo", "ˈɡræmər", "t10l3-s4", note="Com dois *m* e termina em *-ar*."),
    V("v2-vocabulary", "vocabulary", "vocabulário", "substantivo", "voʊˈkæbjəleri", "t10l3-s4", note="Incontável: *a lot of vocabulary*."),
    V("v2-dictionary", "dictionary", "dicionário", "substantivo", "ˈdɪkʃəneri", "t10l3-s3", note="No americano, a última parte soa \"-ne-ri\"."),
]

GRAMMAR = [
    G("g-linha-do-tempo", "O ano inteiro: os tempos do A2 juntos", 7, [
        T("Para falar do seu ano em inglês, você usa os tempos do A2 juntos:"),
        TB(["Tempo", "Uso", "Exemplo"],
           [["past simple", "fatos do ano", "In May, my mother visited me."], ["past continuous", "cenário", "It was snowing when we arrived."],
            ["present perfect", "resultado / experiência", "I've learned a lot this year."], ["for / since", "desde quando (be, live, know, work, have)", "I've been in Chicago since 2026."],
            ["going to", "plano", "I'm going to read a book every month."], ["1º condicional", "possibilidade", "If I do well, I'll celebrate."]]),
        EX("t10l3-s1"), EX("t10l3-s5"), EX("t10l3-s6"), EX("t10l3-s7"), EX("t10l3-s8"),
        WARN("✗ *I'm learning English since 2026.* → ✓ *I started learning English in 2026.* / ✓ *I've been in Chicago since 2026.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-modelos", "Modelos para a prova: e-mail (25+) e história (35+)", 6, [
        T("**E-mail de 25 palavras ou mais** (Writing Parte 6): responda às três perguntas.\n\n"
          "*Hi, Emma! Thanks for your email. My favorite part of the year was our trip to New York. Next year, I'm going to study for the A2 Key exam. Why don't we study together on Saturdays? Love, Bia.*\n\n"
          "**História de 35 palavras ou mais** (Writing Parte 7): três cenas, com sequenciadores.\n\n"
          "*Last Saturday, Sam and I were ice skating in the park. Suddenly, I fell, and I lost my phone. Then a kid found it. In the end, his parents invited us for a hot drink. It was a lucky day!*"),
        TIP("Antes de entregar, confira: o verbo está no tempo certo? Respondi a tudo? Contei as palavras?"),
    ], practice=["e5"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I started learning English in 2026.", "I'm learning English since 2026.", "I learn English since 2026."], 0,
       "Com *since*, nunca o presente. Use *I started… in 2026*."),
    MC("e2", "grammar", "Complete.", "I've ___ in Chicago since 2026.", ["been", "was", "am"], 0, "*Since* com present perfect: *I've been*."),
    MC("e3", "grammar", "Complete.", "Next year, I'm ___ read a book every month.", ["going to", "go to", "will to"], 0, "Plano: *going to*."),
    FB("e4", "grammar", "Complete o 1º condicional.", "If you read every day, you'[[1]] improve your vocabulary.", [["ll"]], "Resultado: *'ll* (*will*)."),
    MC("e5", "reading", "Leia o diário da Bia e responda.", "When did Bia's mother visit her?", ["In May.", "In April.", "In November."], 0,
       passage=PASSAGE_DIARY, expl="*In May, my mother visited me.*"),
    MC("e6", "reading", "Leia o diário da Bia e responda.", "What is Bia going to do next year?", ["Take the A2 Key exam.", "Go to New York.", "Help Rafa with his move."], 0,
       passage=PASSAGE_DIARY, expl="*Next year, I'm going to take the A2 Key exam.*"),
    MC("e7", "vocabulary", "O que significa *improve*?", "Your English has improved a lot.", ["melhorar", "provar", "mudar"], 0, "*Improve* = melhorar."),
    MC("e8", "vocabulary", "O que é *a dictionary*?", "I use my dictionary every day.", ["um dicionário", "um diário", "uma gramática"], 0, "*Dictionary* = dicionário."),
    MC("e9", "vocabulary", "O que significa *Everybody makes mistakes*?", "Escolha o sentido.", ["Todo mundo erra.", "Todo mundo faz bagunça.", "Todo mundo aprende."], 0,
       "*Make a mistake* = errar."),
    ORD("e10", "Monte a frase: \"Aprendi muito este ano.\"", sentence="t10l3-s9", distractors=["learning"]),
    LS("e11", "Qual frase você ouviu?", "t10l3-s1", "choose_text",
       ["Your English has improved a lot this year.", "Your English improved a lot last year.", "Your English has improved a little this year."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l3-s10", "dictation", accept=["Everybody makes mistakes."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t10-l3", TOPIC, "Meu inglês em 2027",
    "Os tempos do A2 juntos numa linha do tempo do ano, o diário da Bia e modelos de e-mail (25+ palavras) e de história (35+ palavras) para a prova.",
    ["Usar os tempos do A2 juntos", "Falar do seu progresso no inglês",
     "Fazer planos para o ano que vem", "Seguir os modelos de e-mail e de história"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
