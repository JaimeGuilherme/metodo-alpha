from alpha import *

TOPIC = "intermediario-t5"
LEX = []

GUIDE = [
    ("t5l6-d1-1", "Welcome to the Chicago Architecture Walk. The tour takes about two hours.",
     "Bem-vindos ao Passeio de Arquitetura de Chicago. O passeio leva umas duas horas.", None),
    ("t5l6-d1-2", "In 1871, most of the city was destroyed by a great fire.",
     "Em 1871, a maior parte da cidade foi destruída por um grande incêndio.", "In eighteen seventy-one, most of the city was destroyed by a great fire."),
    ("t5l6-d1-3", "After the fire, the old wooden houses were replaced by buildings made of brick and concrete.",
     "Depois do incêndio, as casas antigas de madeira foram substituídas por prédios de tijolo e concreto.", None),
    ("t5l6-d1-4", "The first skyscraper in the world was built here in 1885. It was pulled down in 1931.",
     "O primeiro arranha-céu do mundo foi construído aqui em 1885. Foi demolido em 1931.",
     "The first skyscraper in the world was built here in eighteen eighty-five. It was pulled down in nineteen thirty-one."),
    ("t5l6-d1-5", "Our first stop is a historic building from 1929. Look at the columns and the roof!",
     "A nossa primeira parada é um prédio histórico de 1929. Olhem as colunas e o telhado!",
     "Our first stop is a historic building from nineteen twenty-nine. Look at the columns and the roof!"),
    ("t5l6-d1-6", "Its lobby is decorated with gold, and it can be visited for free on weekdays.",
     "O saguão é decorado com ouro e pode ser visitado de graça nos dias de semana.", None),
    ("t5l6-d1-7", "Photos can be taken inside, but the offices are staff only.",
     "Pode-se tirar fotos lá dentro, mas os escritórios são só para funcionários.", None),
    ("t5l6-d1-8", "Today, modern towers are made of steel and glass, and the height of some towers is amazing.",
     "Hoje as torres modernas são feitas de aço e vidro, e a altura de algumas é impressionante.", None),
    ("t5l6-d1-9", "Comfortable shoes should be worn. Enjoy the walk!",
     "Recomenda-se usar sapatos confortáveis. Bom passeio!", None),
]
PASSAGE_GUIDE = " ".join(t for _, t, _, _ in GUIDE)

SENTENCES = [
    S("t5l6-s1", "This historic building was built in 1929.", "Este prédio histórico foi construído em 1929.", tts="This historic building was built in nineteen twenty-nine."),
    S("t5l6-s2", "The roof is made of glass.", "O telhado é de vidro."),
    S("t5l6-s3", "The lobby is decorated with gold.", "O saguão é decorado com ouro."),
    S("t5l6-s4", "There are four big columns at the entrance.", "Há quatro colunas grandes na entrada."),
    S("t5l6-s5", "What's the height of the tower?", "Qual é a altura da torre?"),
    S("t5l6-s6", "Tom's birthday cake was made by Sam's mother.", "O bolo de aniversário do Tom foi feito pela mãe do Sam."),
]

SITUATIONS = [
    SIT("t5l6-d1", "O texto do guia",
        "Domingo, 9 de abril, aniversário do Tom. A Emma organizou um passeio de arquitetura pelo centro como surpresa. Antes de sair, ela lê em voz alta o folheto do passeio.",
        [L(i, "emma", t, tr, tts=tts) for i, t, tr, tts in GUIDE], 4),
    SIT("t5l6-d2", "O aniversário do Tom",
        "Domingo, 9 de abril. Depois do passeio, a turma comemora no Rivera's.",
        [
            L("t5l6-d2-1", "emma", "Happy birthday, Tom! Did you like the tour?", "Feliz aniversário, Tom! Você gostou do passeio?"),
            L("t5l6-d2-2", "tom", "I loved it. I've lived here for years, but I didn't know that the first skyscraper was built in Chicago.", "Adorei. Eu moro aqui há anos, mas não sabia que o primeiro arranha-céu foi construído em Chicago."),
            L("t5l6-d2-3", "linda", "And that it was pulled down! Cities change so fast.", "E que foi demolido! As cidades mudam tão rápido."),
            L("t5l6-d2-4", "rafa", "My favorite was the lobby. It's decorated with gold!", "O meu preferido foi o saguão. É decorado com ouro!"),
            L("t5l6-d2-5", "bia", "I loved the roof. As a designer, I took about a hundred photos.", "Eu adorei o telhado. Como designer, tirei umas cem fotos."),
            L("t5l6-d2-6", "sam", "OK, everybody, the cake is here!", "Pronto, pessoal, o bolo chegou!"),
            L("t5l6-d2-7", "tom", "Wow! Who was it made by?", "Nossa! Quem fez?"),
            L("t5l6-d2-8", "sam", "It was made by my mother. The recipe is a secret, of course.", "Foi feito pela minha mãe. A receita é segredo, claro."),
            L("t5l6-d2-9", "emma", "And the present was bought by all of us. Open it!", "E o presente foi comprado por todos nós. Abre!"),
            L("t5l6-d2-10", "tom", "A book about the buildings of Chicago! Thank you, everybody.", "Um livro sobre os prédios de Chicago! Obrigado, pessoal."),
            L("t5l6-d2-11", "linda", "Now you can be our tour guide next time.", "Agora você pode ser o nosso guia da próxima vez."),
            L("t5l6-d2-12", "tom", "OK. But comfortable shoes must be worn!", "Tá bom. Mas sapatos confortáveis são obrigatórios!"),
        ], 4),
]

VOCAB = [
    V("v3-historic", "historic", "histórico (importante na história)", "adjetivo", "hɪˈstɔːrɪk", "t5l6-s1", note="*A historic building* = um prédio histórico."),
    V("v3-roof", "roof", "telhado, teto (de fora)", "substantivo", "ruːf", "t5l6-s2", note="O teto visto de dentro é *ceiling*."),
    V("v3-decorate", "decorate", "decorar, enfeitar", "verbo", "ˈdekəreɪt", "t5l6-s3"),
    V("v3-column", "column", "coluna", "substantivo", "ˈkɑːləm", "t5l6-s4", note="O *n* final é mudo: \"CÁ-lom\"."),
    V("v3-height", "height", "altura", "substantivo", "haɪt", "t5l6-s5", note="Pronúncia: \"RÁIT\", sem o som de *g*. Adjetivo: *high*."),
]

GRAMMAR = [
    G("g-revisao-t5", "Revisão: a voz passiva", 6, [
        T("O Tópico mostrou como falar de **como as coisas são feitas** e **o que aconteceu com elas**. No texto do guia e na festa do Tom, todas as formas aparecem:"),
        TB(["Forma", "Estrutura", "Exemplo do Tópico"],
           [["presente", "is / are + particípio", "Modern towers are made of steel and glass."],
            ["passado", "was / were + particípio", "The first skyscraper was built here in 1885."],
            ["com modal", "can / must / should + be + particípio", "Photos can be taken inside."],
            ["com phrasal verb", "be + particípio + partícula", "It was pulled down in 1931."],
            ["com by", "passiva + by + quem fez", "The cake was made by my mother."]]),
        EX("t5l6-s1"), EX("t5l6-s3"), EX("t5l6-s6"),
        WARN("✗ *The skyscraper was build in 1885.* → ✓ *…was built in 1885.*\n\n✗ *The fire was happened in 1871.* → ✓ *The fire happened in 1871.*\n\n"
             "✗ *Photos can taken inside.* → ✓ *Photos can be taken inside.*"),
        CULT("O Chicago Architecture Center organiza passeios a pé e de barco pelo centro. Muitos saguões de prédios históricos podem ser visitados de graça, e todo outono a cidade abre dezenas de prédios ao público num fim de semana especial."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o texto do guia e responda.", "What happened to the wooden houses after the fire?",
       ["They were replaced by brick and stone buildings.", "They were painted.", "They were moved to Pilsen."], 0, passage=PASSAGE_GUIDE,
       expl="*The old wooden houses were replaced by buildings made of brick and concrete.*"),
    MC("e2", "reading", "Leia o texto do guia e responda.", "When can the lobby be visited for free?",
       ["On weekdays.", "On weekends.", "Every day."], 0, passage=PASSAGE_GUIDE, expl="*It can be visited for free on weekdays.*"),
    MC("e3", "reading", "Leia o texto do guia e responda.", "Where can't visitors go?",
       ["Into the offices.", "Into the lobby.", "Near the columns."], 0, passage=PASSAGE_GUIDE, expl="*The offices are staff only.*"),
    MC("e4", "grammar", "Complete a frase.", "The first skyscraper ___ here in 1885.", ["was built", "built", "is built"], 0, "Passado na passiva: *was built*."),
    MC("e5", "grammar", "Complete a frase.", "Photos can ___ inside.", ["be taken", "taken", "be take"], 0, "Modal + *be* + particípio."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["The fire happened in 1871.", "The fire was happened in 1871.", "The fire was happen in 1871."], 0, "*Happen* não tem passiva."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "What's the ___ of the tower?", ["height", "roof", "column"], 0, "*Height* = altura."),
    FB("e8", "vocabulary", "Complete: \"O saguão é decorado com ouro.\"", "The lobby is [[1]] with gold.", [["decorated"]], "Particípio de *decorate*."),
    ORD("e9", "Monte a frase: \"O bolo de aniversário do Tom foi feito pela mãe do Sam.\"", sentence="t5l6-s6", distractors=["from"]),
    LS("e10", "Qual frase você ouviu?", "t5l6-s4", "choose_text",
       ["There are four big columns at the entrance.", "There were four big columns at the entrance.", "There are four big rooms at the entrance."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t5l6-s2", "choose_translation",
       ["O telhado é de vidro.", "O teto é de madeira.", "O telhado foi pintado."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l6-s3", "dictation", accept=["The lobby is decorated with gold."], use=P),
]

LESSON = lesson(
    "intermediario-t5-l6", TOPIC, "Integração: o passeio de arquitetura",
    "Revisão do Tópico com o texto do guia de um passeio de arquitetura pelo centro de Chicago e a festa de aniversário do Tom no Rivera's.",
    ["Entender um texto de guia turístico cheio de passivas", "Revisar a passiva no presente, no passado e com modais",
     "Acompanhar uma conversa longa com os seis personagens", "Descrever prédios: altura, telhado, colunas e decoração"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
