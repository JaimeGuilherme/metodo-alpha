from alpha import *

TOPIC = "intermediario-t13"
LEX = []

SENTENCES = [
    S("t13l5-s1", "This is the lake where we watched the sunset.", "Este é o lago onde vimos o pôr do sol.", highlight=["where we watched"]),
    S("t13l5-s2", "The man who sold us the fish was a fisherman.", "O homem que vendeu o peixe para a gente era pescador.", highlight=["who sold us"]),
    S("t13l5-s3", "The boat that took us across the lake was very old.", "O barco que nos levou pelo lago era bem velho.", highlight=["that took us"]),
    S("t13l5-s4", "Chapala is a town which is famous for its lake.", "Chapala é uma cidade que é famosa pelo lago.", highlight=["which is famous"]),
    S("t13l5-s5", "Carmen has a cousin whose house is next to the lake.", "A Carmen tem uma prima cuja casa fica ao lado do lago.", highlight=["whose house"]),
    S("t13l5-s6", "Saturday was the day when everything went right.", "Sábado foi o dia em que tudo deu certo.", highlight=["when everything went right"]),
    S("t13l5-s7", "I write in my travel diary every night.", "Escrevo no meu diário de viagem toda noite."),
    S("t13l5-s8", "What caption should I write under this photo?", "Que legenda eu escrevo embaixo desta foto?"),
    S("t13l5-s9", "We watched the sunset from the pier.", "Vimos o pôr do sol do píer."),
    S("t13l5-s10", "The scenery around the lake is beautiful.", "A paisagem em volta do lago é linda."),
    S("t13l5-s11", "The view from the hill was breathtaking.", "A vista do morro era de tirar o fôlego."),
    S("t13l5-s12", "A mariachi band played during dinner.", "Uma banda de mariachi tocou durante o jantar."),
    S("t13l5-s13", "Today's diary entry is very long.", "A entrada de hoje no diário está bem longa."),
    S("t13l5-s14", "The town was quiet and peaceful.", "A cidade era tranquila e serena."),
    S("t13l5-s15", "The square was lively at night.", "A praça ficava animada à noite."),
    S("t13l5-s16", "It was the most memorable day of the trip.", "Foi o dia mais memorável da viagem."),
]

SITUATIONS = [
    SIT("t13l5-d1", "Legendas",
        "Sábado, 4 de novembro, à noite. Depois de um dia em Chapala, à beira do maior lago do México, a Bia e o Rafa escolhem fotos para o blog da Bia.",
        [
            L("t13l5-d1-1", "bia", "OK, this one. What caption should I write under this photo?", "Tá, esta. Que legenda eu escrevo embaixo desta foto?"),
            L("t13l5-d1-2", "rafa", "\"This is the lake where we watched the sunset.\" Short and nice.", "\"Este é o lago onde vimos o pôr do sol.\" Curto e bonito."),
            L("t13l5-d1-3", "bia", "Good. And this one? The old man with the hat.", "Boa. E esta? O senhor de chapéu."),
            L("t13l5-d1-4", "rafa", "\"The man who sold us the fish was a fisherman for fifty years.\"", "\"O homem que vendeu o peixe para a gente foi pescador por cinquenta anos.\"", tts="The man who sold us the fish was a fisherman for fifty years."),
            L("t13l5-d1-5", "bia", "And the boat! The boat that took us across the lake was so old. I was a bit scared.", "E o barco! O barco que nos levou pelo lago era tão velho. Fiquei com um pouco de medo."),
            L("t13l5-d1-6", "rafa", "But the view from the hill was breathtaking. That photo is the best.", "Mas a vista do morro era de tirar o fôlego. Essa foto é a melhor."),
            L("t13l5-d1-7", "bia", "Agreed. The scenery around the lake is so beautiful. People need to see this.", "Concordo. A paisagem em volta do lago é tão linda. As pessoas precisam ver isso."),
        ], 3),
    SIT("t13l5-d2", "O diário da Bia",
        "No mesmo dia, mais tarde. A Carmen encontra a Bia escrevendo na varanda.",
        [
            L("t13l5-d2-1", "carmen", "Still writing? You write in that diary every night!", "Ainda escrevendo? Você escreve nesse diário toda noite!"),
            L("t13l5-d2-2", "bia", "I don't want to forget anything. Today's diary entry is very long.", "Não quero esquecer nada. A entrada de hoje no diário está bem longa."),
            L("t13l5-d2-3", "carmen", "Read me a little.", "Lê um pouquinho para mim."),
            L("t13l5-d2-4", "bia", "\"Chapala is a town which is famous for its lake. In the morning, the town was quiet and peaceful. At night, the square was lively, and a mariachi band played during dinner.\"", "\"Chapala é uma cidade que é famosa pelo lago. De manhã, a cidade estava tranquila e serena. À noite, a praça estava animada, e uma banda de mariachi tocou durante o jantar.\""),
            L("t13l5-d2-5", "carmen", "Beautiful. Don't forget to write about my cousin!", "Lindo. Não esquece de escrever sobre a minha prima!"),
            L("t13l5-d2-6", "bia", "She's in the next part: \"Carmen has a cousin whose house is next to the lake. She made us lunch.\"", "Ela está na próxima parte: \"A Carmen tem uma prima cuja casa fica ao lado do lago. Ela fez almoço para a gente.\""),
            L("t13l5-d2-7", "carmen", "So, was it a good day?", "E então, foi um dia bom?"),
            L("t13l5-d2-8", "bia", "It was the most memorable day of the trip. Saturday was the day when everything went right!", "Foi o dia mais memorável da viagem. Sábado foi o dia em que tudo deu certo!"),
        ], 3),
]

VOCAB = [
    V("v3-diary", "diary", "diário", "substantivo", "ˈdaɪəri", "t13l5-s7"),
    V("v3-caption", "caption", "legenda (de foto)", "substantivo", "ˈkæpʃən", "t13l5-s8"),
    V("v3-sunset", "sunset", "pôr do sol", "substantivo", "ˈsʌnset", "t13l5-s9", note="Nascer do sol: *sunrise*."),
    V("v3-scenery", "scenery", "paisagem, cenário", "substantivo", "ˈsiːnɚi", "t13l5-s10", note="Incontável: *the scenery is beautiful*."),
    V("v3-breathtaking", "breathtaking", "de tirar o fôlego", "adjetivo", "ˈbreθteɪkɪŋ", "t13l5-s11"),
    V("v3-mariachi", "mariachi", "mariachi (música e banda mexicana)", "substantivo", "ˌmɑːriˈɑːtʃi", "t13l5-s12"),
    V("v3-entry", "entry", "registro, entrada (num diário, num blog)", "substantivo", "ˈentri", "t13l5-s13"),
    V("v3-fisherman", "fisherman", "pescador", "substantivo", "ˈfɪʃɚmən", "t13l5-s2"),
    V("v3-peaceful", "peaceful", "tranquilo, sereno", "adjetivo", "ˈpiːsfəl", "t13l5-s14"),
    V("v3-lively", "lively", "animado, cheio de vida", "adjetivo", "ˈlaɪvli", "t13l5-s15", note="Pronúncia: \"LÁIV-li\"."),
    V("v3-memorable", "memorable", "memorável, inesquecível", "adjetivo", "ˈmemɚəbəl", "t13l5-s16"),
]

GRAMMAR = [
    G("g-relativas-narrativa", "Relativas numa narrativa (revisão)", 10, [
        T("Num diário ou blog, as **orações relativas** juntam informação e deixam o texto mais fluido:"),
        TB(["Pronome", "Para", "Exemplo"],
           [["who / that", "pessoas", "The man who sold us the fish was a fisherman."], ["which / that", "coisas", "The boat that took us across the lake was very old."],
            ["where", "lugares", "This is the lake where we watched the sunset."], ["whose", "posse (cujo)", "Carmen has a cousin whose house is next to the lake."],
            ["when", "tempo", "Saturday was the day when everything went right."]]),
        EX("t13l5-s1"), EX("t13l5-s2"), EX("t13l5-s3"), EX("t13l5-s4"), EX("t13l5-s5"), EX("t13l5-s6"),
        WARN("✗ *The man which sold us the fish* → ✓ *The man who sold us the fish*\n\n✗ *the lake where we watched the sunset there* → ✓ *the lake where we watched the sunset* (sem repetir o lugar)\n\n"
             "✗ *a cousin who her house is next to the lake* → ✓ *a cousin whose house is next to the lake*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-diario", "Escrever um diário de viagem", 4, [
        T("Um bom registro de viagem tem **onde** e **quando**, **o que aconteceu** (passado), **detalhes** (adjetivos como *peaceful*, *lively*, *breathtaking*) e **como você se sentiu**."),
        EX("t13l5-s10"), EX("t13l5-s11"), EX("t13l5-s14"), EX("t13l5-s16"),
        CULT("O lago de Chapala, a uma hora de Guadalajara, é o maior lago natural do México. O mariachi nasceu no estado de Jalisco, onde fica Guadalajara, e hoje é Patrimônio Cultural da Humanidade."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "The man ___ sold us the fish was a fisherman.", ["who", "which", "where"], 0, "Pessoa: *who*."),
    MC("e2", "grammar", "Complete a frase.", "This is the lake ___ we watched the sunset.", ["where", "which", "who"], 0, "Lugar: *where*."),
    MC("e3", "grammar", "Complete a frase.", "Carmen has a cousin ___ house is next to the lake.", ["whose", "who", "that"], 0, "Posse: *whose*."),
    FB("e4", "grammar", "Complete: \"O barco que nos levou pelo lago era bem velho.\"", "The boat [[1]] took us across the lake was very old.", [["that", "which"]], "Coisa: *that* ou *which*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["This is the lake where we watched the sunset.", "This is the lake where we watched the sunset there.", "This is the lake which we watched the sunset."], 0, "*where* sem repetir *there*."),
    MC("e6", "vocabulary", "O que é *a caption*?", "What caption should I write under this photo?", ["uma legenda", "um diário", "uma foto"], 0, "*Caption* = legenda."),
    MC("e7", "vocabulary", "O que significa *lively*?", "The square was lively at night.", ["animado", "vazio", "escuro"], 0, "*Lively* = animado."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "The view from the hill was ___.", ["breathtaking", "peaceful", "lively"], 0, "*Breathtaking* = de tirar o fôlego."),
    ORD("e9", "Monte a frase: \"Este é o lago onde vimos o pôr do sol.\"", sentence="t13l5-s1", distractors=["which"]),
    LS("e10", "Qual frase você ouviu?", "t13l5-s12", "choose_text",
       ["A mariachi band played during dinner.", "A mariachi band played after dinner.", "A rock band played during dinner."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t13l5-s16", "choose_translation",
       ["Foi o dia mais memorável da viagem.", "Foi o pior dia da viagem.", "Foi o último dia da viagem."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t13l5-s7", "dictation", accept=["I write in my travel diary every night."], use=P),
]

LESSON = lesson(
    "intermediario-t13-l5", TOPIC, "Diário de viagem",
    "Orações relativas (who, which, that, where, whose, when) numa narrativa de viagem, legendas de fotos e registros de diário, com o passeio ao lago de Chapala.",
    ["Usar orações relativas para dar detalhes", "Escrever legendas de fotos",
     "Escrever um registro curto de diário de viagem", "Descrever lugares com adjetivos variados"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
