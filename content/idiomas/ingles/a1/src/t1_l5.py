from alpha import *

TOPIC = "basico-t1"
PHONE_BIA = "three one two, five five five, oh one four seven"

SENTENCES = [
    S("t1l5-s1", "Welcome to the team!", "Bem-vinda à equipe!"),
    S("t1l5-s2", "You're new here.", "Você é nova aqui."),
    S("t1l5-s3", "Who is she? She's Linda Park.", "Quem é ela? Ela é a Linda Park.", highlight=["Who"]),
    S("t1l5-s4", "Who is he? He's Tom.", "Quem é ele? Ele é o Tom.", highlight=["Who"]),
    S("t1l5-s5", "The office is here.", "O escritório é aqui."),
    S("t1l5-s6", "How are you today?", "Como você está hoje?"),
    S("t1l5-s7", "Nice to meet you, too.", "Prazer em conhecer você também.", highlight=["too"]),
    S("t1l5-s8", "Tom is here, too.", "O Tom está aqui também.", highlight=["too"]),
    S("t1l5-s9", "What's your last name?", "Qual é o seu sobrenome?", highlight=["What's"]),
    S("t1l5-s10", "Where are they from?", "De onde eles são?", highlight=["Where"]),
    S("t1l5-s11", "Welcome to Chicago, Bia!", "Bem-vinda a Chicago, Bia!"),
    S("t1l5-s12", "I'm new, and Emma is new, too.", "Eu sou nova, e a Emma também é nova."),
]

SITUATIONS = [
    SIT("t1l5-d1", "Boas-vindas à equipe",
        "No fim do primeiro dia, o Tom reúne a equipe para dar as boas-vindas oficiais à Bia.",
        [
            L("t1l5-d1-1", "tom", "Good morning, team!", "Bom dia, equipe!"),
            L("t1l5-d1-2", "tom", "Bia Martins is here today. She's new.", "A Bia Martins está aqui hoje. Ela é nova."),
            L("t1l5-d1-3", "emma", "Hi, Bia! Welcome to the team!", "Oi, Bia! Bem-vinda à equipe!"),
            L("t1l5-d1-4", "bia", "Thank you! Hello, I'm Bia. Nice to meet you.", "Obrigada! Olá, eu sou a Bia. Prazer em conhecer vocês.",
              note="*You* também é \"vocês\": aqui, a Bia fala com a equipe toda."),
            L("t1l5-d1-5", "tom", "Bia, where are you from?", "Bia, de onde você é?"),
            L("t1l5-d1-6", "bia", "I'm from Brazil. I'm Brazilian.", "Sou do Brasil. Sou brasileira."),
            L("t1l5-d1-7", "tom", "Welcome to Chicago, too!", "Bem-vinda a Chicago também!"),
            L("t1l5-d1-8", "bia", "Thank you, Tom.", "Obrigada, Tom."),
            L("t1l5-d1-9", "emma", "Bia, how are you today?", "Bia, como você está hoje?"),
            L("t1l5-d1-10", "bia", "I'm fine, thank you. And you?", "Estou bem, obrigada. E você?"),
            L("t1l5-d1-11", "emma", "I'm fine, too.", "Estou bem também."),
        ], 3),
    SIT("t1l5-d2", "A Bia se apresenta",
        "Texto narrado: a apresentação que a Bia preparou para a equipe.",
        [
            L("t1l5-d2-1", "bia", "Hello! My name is Bia Martins.", "Olá! Meu nome é Bia Martins."),
            L("t1l5-d2-2", "bia", "I'm Brazilian. I'm from Belo Horizonte, Brazil.", "Sou brasileira. Sou de Belo Horizonte, no Brasil."),
            L("t1l5-d2-3", "bia", "I'm new here.", "Sou nova aqui."),
            L("t1l5-d2-4", "bia", "My email is bia.martins@example.com.", "Meu e-mail é bia.martins@example.com.",
              tts="My email is bia dot martins at example dot com."),
            L("t1l5-d2-5", "bia", "My phone number is 312-555-0147.", "Meu telefone é 312-555-0147.",
              tts=f"My phone number is {PHONE_BIA}."),
            L("t1l5-d2-6", "bia", "Emma and Tom are American. They're from Chicago.", "A Emma e o Tom são americanos. Eles são de Chicago."),
            L("t1l5-d2-7", "bia", "Sam isn't American. He's from Mexico.", "O Sam não é americano. Ele é do México."),
            L("t1l5-d2-8", "bia", "Nice to meet you!", "Prazer em conhecer vocês!"),
        ], 2),
]

VOCAB = [
    V("v-welcome", "welcome", "bem-vindo, bem-vinda; boas-vindas", "interjeição", "ˈwelkəm", "t1l5-s1",
      note="*Welcome to* + lugar: *Welcome to Chicago!* Não varia em gênero nem número."),
    V("v-new", "new", "novo, nova", "adjetivo", "nuː", "t1l5-s2", note="No inglês americano soa \"nuu\"."),
    V("v-here", "here", "aqui", "advérbio", "hɪr", "t1l5-s2", note="O *h* é aspirado, um sopro leve: \"hír\"."),
    V("v-team", "team", "equipe, time", "substantivo", "tiːm", "t1l5-s1", note="/iː/ longo: \"tiim\"."),
    V("v-office", "office", "escritório", "substantivo", "ˈɑːfɪs", "t1l5-s5",
      note="A sílaba forte é a primeira: \"ÁA-fis\"."),
    V("v-today", "today", "hoje", "advérbio", "təˈdeɪ", "t1l5-s6", note="A sílaba forte é a segunda: \"tə-DEI\"."),
    V("v-too", "too", "também (no fim da frase)", "advérbio", "tuː", "t1l5-s7",
      note="Vai no **fim** da frase, depois de vírgula ou não: *Nice to meet you, too.* Mesmo som de *two*."),
]

GRAMMAR = [
    G("g-wh-words", "Palavras de pergunta: what, where, who, how", 6, [
        T("As perguntas abertas começam com uma **palavra de pergunta** e seguem a mesma ordem das perguntas com *to be*: palavra + verbo + sujeito."),
        TB(["Palavra", "Sentido", "Exemplo"],
           [["What", "o que, qual", "What's your name?"], ["Where", "onde", "Where are you from?"],
            ["Who", "quem", "Who is she?"], ["How", "como", "How are you?"]]),
        PAT("Pergunta aberta", "<What / Where / Who / How>", "is / are", "<sujeito>", "<resto>?"),
        EX("t1l5-s3"), EX("t1l5-s9"), EX("t1l5-s10"), EX("t1l5-s6"),
        WARN("A pergunta precisa do verbo antes do sujeito: ✗ *Where you are from?* → ✓ *Where are you from?*"),
        TIP("**Pronúncia:** *who* soa /huː/ (\"huu\"), com o *h* aspirado; o *w* é mudo. Já em *what* e *where*, o *h* é que é mudo: /wʌt/, /wer/."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-welcome-too", "Receber alguém: welcome e too", 4, [
        T("**Welcome to** + lugar ou grupo recebe alguém: *Welcome to the team!* / *Welcome to Chicago!*\n\n"
          "**Too** = também, e vai no **fim** da frase: *Nice to meet you, too.* / *Tom is here, too.*"),
        EX("t1l5-s1"), EX("t1l5-s7"), EX("t1l5-s8"), EX("t1l5-s12"),
        WARN("✗ *Too nice to meet you.* → ✓ *Nice to meet you, too.* No início da frase, *too* muda de sentido (\"demais\")."),
        CULT("Em empresas americanas, todo mundo se chama pelo **primeiro nome**, inclusive o gerente: a Bia diz *Tom*, e não *Mr. Wilson*. O sobrenome com *Mr.* fica para situações bem formais."),
    ], practice=["e5", "e6"]),
]

PASSAGE_BIA = ("Hello! My name is Bia Martins. I'm Brazilian. I'm from Belo Horizonte, Brazil. "
               "My phone number is 312-555-0147.")
PASSAGE_TEAM = "Emma and Tom are American. They're from Chicago. Sam isn't American. He's from Mexico."

EXERCISES = [
    MC("e1", "vocabulary", "O que significa *who*?", "Who is she?", ["quem", "onde", "como"], 0),
    MC("e2", "grammar", "Complete com a palavra de pergunta.", "___ are you from?", ["Where", "Who", "What"], 0),
    MC("e3", "grammar", "Complete com a palavra de pergunta.", "___ is he? He's Tom.", ["Who", "Where", "How"], 0),
    MC("e4", "grammar", "Complete com a palavra de pergunta.", "___ are you today? I'm fine.", ["How", "Who", "Where"], 0),
    FB("e5", "vocabulary", "Complete: \"Prazer em conhecer você também.\"", "Nice to meet you, [[1]].", [["too"]]),
    FB("e6", "vocabulary", "Complete: \"Bem-vinda à equipe!\"", "[[1]] to the team!", [["Welcome"]]),
    ORD("e7", "Monte a frase: \"Você é nova aqui.\"", sentence="t1l5-s2"),
    LS("e8", "Qual frase você ouviu?", "t1l5-d1-7", "choose_text",
       ["Welcome to Chicago, too!", "Welcome to the team, too!", "Welcome to Chicago, Tom!"], 0),
    LS("e9", "O que significa a pergunta que você ouviu?", "t1l5-s6", "choose_translation",
       ["Como você está hoje?", "Quem é você hoje?", "De onde você é?"], 0),
    MC("e10", "reading", "Leia o texto e responda.", "Where is Bia from?",
       ["Belo Horizonte, Brazil.", "Chicago.", "Mexico."], 0, passage=PASSAGE_BIA),
    MC("e11", "reading", "Leia o texto e responda.", "Is Sam American?",
       ["No, he isn't.", "Yes, he is.", "No, they aren't."], 0, passage=PASSAGE_TEAM,
       expl="*Sam isn't American. He's from Mexico.* Sobre uma pessoa (*he*): *No, he isn't.*"),
    MC("e12", "vocabulary", "No escritório, como a Bia chama o gerente Tom Wilson no dia a dia?", "Tom Wilson",
       ["Tom", "Mr. Tom", "Sir Wilson"], 0,
       "Nos EUA, no trabalho, usa-se o primeiro nome. *Mr.* vai com o **sobrenome** (*Mr. Wilson*) e só em situações formais."),
    LS("e13", "Escreva a frase que você ouviu.", "t1l5-s1", "dictation", accept=["Welcome to the team!"], use=P),
]

LESSON = lesson(
    "basico-t1-l5", TOPIC, "Integração: boas-vindas à equipe",
    "A reunião de boas-vindas da Bia e a apresentação dela: tudo do Tópico 1 numa conversa só.",
    ["Fazer perguntas com what, where, who e how", "Dar e responder boas-vindas", "Usar too (também) no fim da frase",
     "Entender uma apresentação pessoal completa"],
    25, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
