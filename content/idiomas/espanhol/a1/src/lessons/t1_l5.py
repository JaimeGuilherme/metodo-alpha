from common import *

FORMS = "quién a"

vocabulary = [
    V("v-bienvenido", "bienvenido, bienvenida", "bem-vindo, bem-vinda", "adj.", "/bjenbeˈnido, bjenbeˈnida/",
      ["s4"], note="Concorda com a pessoa: bienvenido (homem), bienvenida (mulher), bienvenidos (grupo).",
      forms=["bienvenido", "bienvenida", "bienvenidos"]),
    V("v-amigo", "el amigo, la amiga", "o amigo, a amiga", "subst.", "/el aˈmiɡo, la aˈmiɡa/", ["s2"],
      forms=["amigo", "amiga"]),
    V("v-companero", "el compañero, la compañera", "o colega, a colega (de trabalho ou de casa)", "subst.",
      "/el kompaˈɲeɾo, la kompaˈɲeɾa/", ["s7"],
      note="Quem trabalha, estuda ou mora com você é tu compañero ou tu compañera.",
      forms=["compañero", "compañera"]),
    V("v-aqui", "aquí", "aqui", "adv.", "/aˈki/", ["d1-7"], note="Com acento no í."),
    V("v-hoy", "hoy", "hoje", "adv.", "/ˈoj/", ["d1-12"], note="O **h** é mudo: /ˈoj/."),
    V("v-tambien", "también", "também", "adv.", "/tamˈbjen/", ["s5"],
      note="Atenção à grafia e ao som: tam-**BIÉN**, com ditongo ie e acento no é."),
]

grammar = [
    G("g1", "As palavras de pergunta", [
        TXT("Em espanhol, as palavras de pergunta levam **acento** e a pergunta abre com **¿**."),
        TAB(["Palavra", "Sentido", "Exemplo"], [
            ["¿qué?", "que? o quê?", "¿De qué país es Mateo?"],
            ["¿quién?", "quem?", "¿Quién es ella?"],
            ["¿cómo?", "como?", "¿Cómo se llama ella?"],
            ["¿dónde? / ¿de dónde?", "onde? / de onde?", "¿De dónde es Javier?"],
            ["¿cuál?", "qual?", "¿Cuál es tu apellido?"],
        ]),
        EX("s1"), EX("s8"), EX("s3"), EX("s6"),
        WARN("✗ ¿Quem es ella? → ✓ ¿Quién es ella?\n\n"
             "✗ ¿Como se llama? → ✓ ¿Cómo se llama?\n\n"
             "Sem acento, como e que são outras palavras. Na pergunta, sempre com acento."),
    ], practice=["e1", "e2", "e3"], minutes=5),
    G("g2", "Bienvenida, también e o tú no trabalho", [
        TXT("Para dar as boas-vindas: **¡Bienvenido!** (homem), **¡Bienvenida!** (mulher). Com o lugar: "
            "**¡Bienvenida a Madrid!**"),
        EX("s4"),
        TXT("**También** é o \"também\" do português. Vem antes do verbo ou depois da palavra que reforça: "
            "**Yo también soy de Brasil.** / **Mateo también es mi amigo.**"),
        EX("s5"), EX("s9"),
        WARN("✗ también sem acento ou com til: ✗ tambien, ✗ também → ✓ también."),
        CULT("Na Espanha, é normal tratar o chefe e os colegas por **tú** desde o primeiro dia. O usted fica "
             "para pessoas mais velhas, clientes em situação formal ou quem você não conhece."),
    ], practice=["e5", "e11", "e12"], minutes=5),
]

sentences = [
    S("s1", "¿Quién es ella?", "Quem é ela?"),
    S("s2", "Es Lucía, mi amiga.", "É a Lucía, minha amiga."),
    S("s3", "¿Cómo se llama ella?", "Como ela se chama?"),
    S("s4", "¡Bienvenida a Madrid!", "Bem-vinda a Madrid!"),
    S("s5", "Yo también soy de Brasil.", "Eu também sou do Brasil."),
    S("s6", "¿Cuál es tu apellido?", "Qual é o seu sobrenome?"),
    S("s7", "Él es mi compañero y ella es mi amiga.", "Ele é meu colega e ela é minha amiga."),
    S("s8", "¿De dónde es Javier?", "De onde é o Javier?"),
    S("s9", "Thiago es mi amigo.", "Thiago é meu amigo."),
    S("s10", "¿De qué país es Mateo?", "De que país é o Mateo?"),
]

situations = [
    SIT("d1", "Primeiro dia no escritório",
        "Primeiro dia da Júlia no escritório de arquitetura. Javier, o chefe, recebe a Júlia. Logo depois, "
        "Mateo chega com os cafés do bar da esquina.",
        ["javier", "julia", "mateo"], [
            L("d1-1", "javier", "Buenos días. ¿Tú eres Júlia?", "Bom dia. Você é a Júlia?"),
            L("d1-2", "julia", "Sí, soy Júlia Ferreira. Buenos días.", "Sim, sou a Júlia Ferreira. Bom dia."),
            L("d1-3", "javier", "Hola, Júlia. Yo soy Javier Ortega. ¡Bienvenida!", "Oi, Júlia. Eu sou o Javier Ortega. Bem-vinda!"),
            L("d1-4", "julia", "Gracias. Encantada.", "Obrigada. Prazer."),
            L("d1-5", "javier", "Encantado. ¿De dónde eres, Júlia?", "Prazer. De onde você é, Júlia?"),
            L("d1-6", "julia", "Soy de Brasil, de Salvador. ¿Y tú?", "Sou do Brasil, de Salvador. E você?"),
            L("d1-7", "javier", "Yo soy de aquí, de Madrid.", "Eu sou daqui, de Madrid."),
            L("d1-8", "mateo", "¡Buenos días! ¿Qué tal?", "Bom dia! Tudo bem?"),
            L("d1-9", "javier", "Hola, Mateo. ¡Muy bien!", "Oi, Mateo. Muito bem!"),
            L("d1-10", "julia", "¡Hola, Mateo! ¿Tú aquí?", "Oi, Mateo! Você aqui?"),
            L("d1-11", "mateo", "¡Sí! Javier es mi amigo.", "Sim! O Javier é meu amigo."),
            L("d1-12", "javier", "¡Y hoy aquí somos de tres países!", "E hoje aqui somos de três países!"),
            L("d1-13", "mateo", "¡Bienvenida a Madrid, Júlia!", "Bem-vinda a Madrid, Júlia!"),
        ], minutes=4),
    SIT("d2", "Texto: a Júlia se apresenta",
        "Júlia grava uma apresentação curta, em espanhol, para o grupo de conversa do bairro.",
        ["julia"], [
            L("d2-1", "julia", "¡Hola! Me llamo Júlia Ferreira.", "Oi! Eu me chamo Júlia Ferreira."),
            L("d2-2", "julia", "Soy brasileña, de Salvador.", "Sou brasileira, de Salvador."),
            L("d2-3", "julia", "Lucía es mi amiga. Es española, de Madrid.", "A Lucía é minha amiga. Ela é espanhola, de Madrid."),
            L("d2-4", "julia", "Mateo también es mi amigo. Es colombiano, de Bogotá.",
              "O Mateo também é meu amigo. Ele é colombiano, de Bogotá."),
            L("d2-5", "julia", "Javier también es de Madrid.", "O Javier também é de Madrid."),
            L("d2-6", "julia", "¡Hasta luego!", "Até mais!"),
        ], minutes=2),
]

PASSAGE = ("¡Hola! Me llamo Júlia Ferreira. Soy brasileña, de Salvador. Lucía es mi amiga. Es española, de Madrid. "
           "Mateo también es mi amigo. Es colombiano, de Bogotá. Javier también es de Madrid. ¡Hasta luego!")

exercises = [
    FB("e1", "grammar", "Complete a pergunta: \"De onde você é?\"", "¿De [[a]] eres?", {"a": ["dónde"]},
       "Dónde, com acento, porque é palavra de pergunta."),
    FB("e2", "grammar", "Complete a pergunta: \"Quem é ela?\"", "¿[[a]] es ella?", {"a": ["Quién"]},
       "Quem = quién, com acento."),
    MC("e3", "grammar", "Qual pergunta está escrita corretamente?", "Como você se chama?",
       ["¿Cómo te llamas?", "¿Como te llamas?", "¿Cómo tú llamas?"], 0,
       "Cómo leva acento na pergunta, e o verbo é te llamas."),
    MC("e4", "vocabulary", "O que significa también?", "también", ["também", "talvez", "tampouco"], 0),
    MC("e5", "grammar", "Javier é o chefe da Júlia. Na Espanha, como ela costuma falar com ele?", "Javier",
       ["Com tú, como com os colegas", "Sempre com usted"], 0,
       "Na Espanha, o tú no trabalho é normal, inclusive com o chefe."),
    LIS("e6", "Ouça e escolha o que foi dito.", "d1-12", "choose_text",
        ["¡Y hoy aquí somos de tres países!", "¡Y hoy aquí somos de dos países!", "¡Y hoy aquí sois de tres países!"], 0),
    LIS("e7", "Ouça e escolha a tradução.", "d2-4", "choose_translation",
        ["O Mateo também é meu amigo. Ele é colombiano, de Bogotá.",
         "O Mateo é meu colega. Ele é mexicano, de Bogotá.",
         "O Mateo não é meu amigo. Ele é colombiano, de Madrid."], 0),
    ORD("e8", "Monte a frase.", "s7"),
    MC("e9", "reading", "Leia o texto da Júlia e responda.", "De onde é o Mateo?",
       ["De Bogotá, na Colômbia.", "De Madrid, na Espanha.", "De Salvador, no Brasil."], 0,
       "Mateo también es mi amigo. Es colombiano, de Bogotá.", passage=PASSAGE),
    MC("e10", "reading", "Leia o texto da Júlia e responda.", "Quem é de Madrid?",
       ["A Lucía e o Javier", "A Júlia e o Mateo", "Só a Júlia"], 0,
       "Lucía es española, de Madrid. Javier también es de Madrid.", passage=PASSAGE),
    FB("e11", "vocabulary", "Javier dá as boas-vindas à Júlia. Complete.", "¡[[a]], Júlia!", {"a": ["Bienvenida"]},
       "Para uma mulher: bienvenida."),
    MC("e12", "vocabulary", "Qual frase está escrita corretamente?", "Eu também sou do Brasil.",
       ["Yo también soy de Brasil.", "Yo também soy de Brasil.", "Yo tambien soy de Brasil."], 0,
       "Também em espanhol é también: sem til e com acento no é."),
]

LESSON = LESSON(
    "basico-t1-l5", "basico-t1", "Integração: boas-vindas ao escritório",
    "O primeiro dia da Júlia no escritório: perguntas com qué, quién, cómo, dónde e cuál, e um texto de apresentação.",
    ["Fazer perguntas com qué, quién, cómo, dónde e cuál", "Dar as boas-vindas",
     "Usar también", "Entender um diálogo longo e um texto de apresentação"],
    30, 60, vocabulary, grammar, sentences, situations, exercises)
