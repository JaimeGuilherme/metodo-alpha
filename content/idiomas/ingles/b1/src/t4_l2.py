from alpha import *

TOPIC = "intermediario-t4"
LEX = ["which", "word", "words"]

SENTENCES = [
    S("t4l2-s1", "This is the laptop which the company gave me.", "Este é o notebook que a empresa me deu.", highlight=["which the company gave me"]),
    S("t4l2-s2", "Where's the charger that was on my desk?", "Cadê o carregador que estava na minha mesa?", highlight=["that was"]),
    S("t4l2-s3", "The headphones I bought last week don't work.", "Os fones que eu comprei semana passada não funcionam.", highlight=["I bought"]),
    S("t4l2-s4", "Is this the mug you want?", "É esta a caneca que você quer?", highlight=["you want"]),
    S("t4l2-s5", "I need something that cuts paper. Oh, the scissors!", "Preciso de algo que corte papel. Ah, a tesoura!"),
    S("t4l2-s6", "Linda looked up the word in her old dictionary.", "A Linda procurou a palavra no dicionário antigo dela.", highlight=["looked up"]),
    S("t4l2-s7", "If you don't know a word, look up the meaning online.", "Se você não sabe uma palavra, procure o significado na internet."),
    S("t4l2-s8", "Does this backpack belong to you?", "Esta mochila é sua?", literal="Esta mochila pertence a você?"),
    S("t4l2-s9", "This old printer is useless.", "Esta impressora velha não serve para nada."),
    S("t4l2-s10", "I bought a second-hand bike for fifty dollars.", "Eu comprei uma bicicleta usada por cinquenta dólares."),
    S("t4l2-s11", "My desk is always messy, but Bia's is always tidy.", "A minha mesa está sempre bagunçada, mas a da Bia está sempre arrumada."),
    S("t4l2-s12", "Can you give me some tape?", "Você me passa um pouco de fita adesiva?"),
    S("t4l2-s13", "The shirt you gave me is my favorite.", "A camisa que você me deu é a minha favorita."),
    S("t4l2-s14", "It's a word which I use every day.", "É uma palavra que eu uso todo dia."),
    S("t4l2-s15", "What's the meaning of this word?", "Qual é o significado desta palavra?"),
    S("t4l2-s16", "These are the keys I lost yesterday!", "Estas são as chaves que eu perdi ontem!"),
]

SITUATIONS = [
    SIT("t4l2-d1", "A mesa bagunçada",
        "Sábado, 18 de março. O Rafa começa no emprego novo em abril, e a Bia vai ao studio dele em Pilsen ajudar a organizar a mesa.",
        [
            L("t4l2-d1-1", "bia", "Wow, your desk is so messy!", "Nossa, a sua mesa está tão bagunçada!"),
            L("t4l2-d1-2", "rafa", "I know. I'm looking for the charger that came with my laptop.", "Eu sei. Estou procurando o carregador que veio com o meu notebook."),
            L("t4l2-d1-3", "bia", "Is this the charger you need?", "É este o carregador de que você precisa?"),
            L("t4l2-d1-4", "rafa", "No, that's the one which goes with my phone.", "Não, esse é o que vai com o meu celular."),
            L("t4l2-d1-5", "bia", "And these headphones? Are they useless?", "E estes fones? Não servem mais?"),
            L("t4l2-d1-6", "rafa", "No! Those are the headphones you gave me for my birthday!", "Não! Esses são os fones que você me deu de aniversário!"),
            L("t4l2-d1-7", "bia", "Sorry! What about this mug?", "Desculpa! E esta caneca?"),
            L("t4l2-d1-8", "rafa", "That's the mug Sam brought from Mexico. I love it.", "Essa é a caneca que o Sam trouxe do México. Eu adoro."),
            L("t4l2-d1-9", "bia", "OK. And here's a box of old things you never use.", "Tá. E aqui tem uma caixa de coisas velhas que você nunca usa."),
            L("t4l2-d1-10", "rafa", "Wait! I need the scissors that are in that box.", "Espera! Eu preciso da tesoura que está nessa caixa."),
            L("t4l2-d1-11", "bia", "Rafa, you need a tidy desk for your new job.", "Rafa, você precisa de uma mesa arrumada para o emprego novo."),
            L("t4l2-d1-12", "rafa", "I know, I know!", "Eu sei, eu sei!"),
        ], 3),
    SIT("t4l2-d2", "O dicionário da Linda",
        "Domingo, 19 de março. A Emma passa no apartamento da Linda, que está escrevendo o livro de memórias.",
        [
            L("t4l2-d2-1", "emma", "What are you doing, Linda?", "O que você está fazendo, Linda?"),
            L("t4l2-d2-2", "linda", "I'm looking up a word in the dictionary my father gave me.", "Estou procurando uma palavra no dicionário que o meu pai me deu."),
            L("t4l2-d2-3", "emma", "A paper dictionary? You can look up words online!", "Um dicionário de papel? Dá para procurar palavras na internet!"),
            L("t4l2-d2-4", "linda", "I know, dear. But this is a dictionary which I've had for fifty years.", "Eu sei, querida. Mas este é um dicionário que eu tenho há cinquenta anos."),
            L("t4l2-d2-5", "emma", "What's the word you're looking for?", "Qual é a palavra que você está procurando?"),
            L("t4l2-d2-6", "linda", "\"Memoir.\" I always forget how to spell it!", "\"Memoir.\" Eu sempre esqueço como se escreve!"),
            L("t4l2-d2-7", "emma", "M-E-M-O-I-R.", "M-E-M-O-I-R.", tts="M, E, M, O, I, R."),
            L("t4l2-d2-8", "linda", "Thank you, dear. You're more useful than my dictionary!", "Obrigada, querida. Você é mais útil do que o meu dicionário!"),
            L("t4l2-d2-9", "emma", "I understand. It's a beautiful old book.", "Eu entendo. É um livro antigo lindo."),
        ], 3),
]

VOCAB = [
    V("v3-look-up", "look up", "procurar (palavra, informação)", "phrasal verb", "ˌlʊk ˈʌp", "t4l2-s6",
      note="Procurar num dicionário, num site ou numa lista: *look up a word*. Sem objeto, *look up* é \"olhar para cima\".", tags=["phrasal-verb"]),
    V("v3-charger", "charger", "carregador", "substantivo", "ˈtʃɑːrdʒɚ", "t4l2-s2", note="*Charge your phone* = carregar o celular."),
    V("v3-headphones", "headphones", "fones de ouvido", "substantivo", "ˈhedfoʊnz", "t4l2-s3", note="Sempre no plural. Os pequenos, de encaixar: *earbuds*."),
    V("v3-mug", "mug", "caneca", "substantivo", "mʌɡ", "t4l2-s4"),
    V("v3-scissors", "scissors", "tesoura", "substantivo", "ˈsɪzɚz", "t4l2-s5", note="Sempre no plural: *the scissors are…*, *a pair of scissors*."),
    V("v3-tape", "tape", "fita adesiva", "substantivo", "teɪp", "t4l2-s12"),
    V("v3-meaning", "meaning", "significado", "substantivo", "ˈmiːnɪŋ", "t4l2-s15", note="Vem de *mean* (A2): *What does it mean?* = *What's the meaning?*"),
    V("v3-belong", "belong (to)", "pertencer (a), ser de", "verbo", "bɪˈlɔːŋ", "t4l2-s8", note="Com **to**: *It belongs to me.* No dia a dia: *Is it yours?*"),
    V("v3-useless", "useless", "inútil, que não serve para nada", "adjetivo", "ˈjuːsləs", "t4l2-s9", note="O contrário é *useful* (A2)."),
    V("v3-second-hand", "second-hand", "usado, de segunda mão", "adjetivo", "ˌsekənd ˈhænd", "t4l2-s10", note="O contrário: *brand-new* (novinho)."),
    V("v3-messy", "messy", "bagunçado", "adjetivo", "ˈmesi", "t4l2-s11", note="*Mess* = bagunça."),
    V("v3-tidy", "tidy", "arrumado", "adjetivo", "ˈtaɪdi", "t4l2-s11"),
]

GRAMMAR = [
    G("g-rel-which", "A coisa que…: which / that", 6, [
        T("Para coisas e animais, a oração relativa usa **which** ou **that** (nos EUA, *that* é mais comum na fala):"),
        TB(["Frase", "Tradução"],
           [["Where's the charger that was on my desk?", "Cadê o carregador que estava na minha mesa?"],
            ["This is the laptop which the company gave me.", "Este é o notebook que a empresa me deu."],
            ["I need something that cuts paper.", "Preciso de algo que corte papel."]]),
        T("Resumo: **who** → pessoas; **which** → coisas; **that** → pessoas e coisas."),
        EX("t4l2-s1"), EX("t4l2-s2"), EX("t4l2-s14"),
        WARN("✗ *The colleague which sits next to me…* → ✓ *The colleague who sits next to me…*\n\n✗ *Where's the charger that it was on my desk?* → ✓ *Where's the charger that was on my desk?*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-rel-omitido", "O pronome que some: the book I bought", 6, [
        T("Quando a pessoa ou coisa é o **objeto** da oração relativa (depois dela vem outro sujeito: *I, you, Sam…*), "
          "o *who/which/that* pode sumir. Na fala, é assim que quase todo mundo diz:"),
        TB(["Com pronome", "Sem pronome (mais comum na fala)"],
           [["The headphones that I bought don't work.", "The headphones I bought don't work."],
            ["Is this the mug which you want?", "Is this the mug you want?"],
            ["The shirt that you gave me is my favorite.", "The shirt you gave me is my favorite."]]),
        T("Quando o pronome é o **sujeito** (depois dele vem o verbo), ele **não** pode sumir: *the charger **that was** on my desk* (sem ele, *the charger was on my desk* vira outra frase)."),
        EX("t4l2-s3"), EX("t4l2-s4"), EX("t4l2-s13"), EX("t4l2-s16"),
        WARN("✗ *The book that I bought it is great.* → ✓ *The book (that) I bought is great.*\n\nNa relativa, o objeto não se repete."),
        TIP("Com *look up*, por enquanto, deixe a palavra depois: *look up the word*, *look up words online*, *look up the meaning*. A posição com pronome (*look … up*) fica para mais adiante."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Where's the charger ___ was on my desk?", ["that", "who", "it"], 0, "Coisa: *that* ou *which*."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["This is the laptop which the company gave me.", "This is the laptop who the company gave me.", "This is the laptop which the company gave me it."], 0,
       "Coisa: *which*; e o objeto não se repete."),
    FB("e3", "grammar", "Complete: \"É uma palavra que eu uso todo dia.\"", "It's a word [[1]] I use every day.", [["which", "that"]], "Coisa: *which* ou *that*."),
    MC("e4", "grammar", "Em qual frase o pronome relativo pode sumir?", "Escolha a opção certa.",
       ["The headphones that I bought don't work.", "The charger that was on my desk is new.", "I need something that cuts paper."], 0,
       "Só quando vem outro sujeito depois (*I bought*)."),
    MC("e5", "grammar", "Complete a frase.", "The shirt you gave ___ is my favorite.", ["me", "me it", "it me"], 0, "O objeto (*the shirt*) não se repete."),
    MC("e6", "vocabulary", "O que significa *look up* nesta frase?", "Linda looked up the word in her old dictionary.", ["procurou", "olhou para cima", "esqueceu"], 0,
       "*Look up a word* = procurar uma palavra."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "My desk is always ___, but Bia's is always tidy.", ["messy", "useless", "second-hand"], 0,
       "*Messy* = bagunçado."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "I need something that cuts paper. Oh, the ___!", ["scissors", "tape", "charger"], 0,
       "*Scissors* = tesoura."),
    ORD("e9", "Monte a frase: \"Estas são as chaves que eu perdi ontem!\"", sentence="t4l2-s16", distractors=["them"]),
    LS("e10", "Qual frase você ouviu?", "t4l2-s10", "choose_text",
       ["I bought a second-hand bike for fifty dollars.", "I bought a brand-new bike for fifty dollars.", "I bought a second-hand bike for fifteen dollars."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t4l2-s8", "choose_translation", ["Esta mochila é sua?", "Esta mochila é nova?", "Você quer esta mochila?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l2-s15", "dictation", accept=["What's the meaning of this word?", "What is the meaning of this word?"], use=P),
]

LESSON = lesson(
    "intermediario-t4-l2", TOPIC, "A coisa que…",
    "Orações relativas com which e that para coisas, o pronome relativo que some (the book I bought), objetos do dia a dia e o phrasal verb look up.",
    ["Dizer de qual coisa você fala com which e that", "Omitir o pronome relativo quando ele é objeto",
     "Nomear objetos do dia a dia, de casa e do trabalho", "Usar look up para procurar palavras e informações"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
