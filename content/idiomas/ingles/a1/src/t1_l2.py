from alpha import *

TOPIC = "basico-t1"

SENTENCES = [
    S("t1l2-s1", "What's your name?", "Qual é o seu nome?", literal="O que é o seu nome?"),
    S("t1l2-s2", "My name is Bia Martins.", "Meu nome é Bia Martins."),
    S("t1l2-s3", "My first name is Bia.", "Meu primeiro nome é Bia."),
    S("t1l2-s4", "My last name is Martins.", "Meu sobrenome é Martins.", literal="Meu último nome é Martins."),
    S("t1l2-s5", "How do you spell it?", "Como se escreve?", literal="Como você soletra isso?"),
    S("t1l2-s6", "B-I-A, Bia.", "B-I-A, Bia.", tts="B. I. A. Bia."),
    S("t1l2-s7", "M-A-R-T-I-N-S, Martins.", "M-A-R-T-I-N-S, Martins.", tts="M. A. R. T. I. N. S. Martins."),
    S("t1l2-s8", "Sorry? How do you spell it?", "Como? Como se escreve?"),
    S("t1l2-s9", "My email is bia.martins@example.com.", "Meu e-mail é bia.martins@example.com.",
      tts="My email is bia dot martins at example dot com."),
    S("t1l2-s10", "My name is Emma: E, double M, A.", "Meu nome é Emma: E, dois M, A.",
      tts="My name is Emma: E, double M, A."),
    S("t1l2-s11", "What's your phone number?", "Qual é o seu telefone?", literal="Qual é o seu número de telefone?"),
    S("t1l2-s12", "What's your email, please?", "Qual é o seu e-mail, por favor?"),
    S("t1l2-s13", "Sorry? What's the last letter?", "Como? Qual é a última letra?"),
    S("t1l2-s14", "My name is Gabi: G-A-B-I.", "Meu nome é Gabi: G-A-B-I.", tts="My name is Gabi: G. A. B. I."),
]

SITUATIONS = [
    SIT("t1l2-d1", "O cadastro com a Linda",
        "A Bia chega ao prédio onde vai morar. A Linda Park, dona do apartamento, preenche a ficha dela.",
        [
            L("t1l2-d1-1", "linda", "Hello! What's your name, please?", "Olá! Qual é o seu nome, por favor?"),
            L("t1l2-d1-2", "bia", "My name is Bia Martins.", "Meu nome é Bia Martins."),
            L("t1l2-d1-3", "linda", "Sorry? How do you spell it?", "Como? Como se escreve?"),
            L("t1l2-d1-4", "bia", "B-I-A. My last name is Martins: M-A-R-T-I-N-S.", "B-I-A. Meu sobrenome é Martins: M-A-R-T-I-N-S.",
              tts="B. I. A. My last name is Martins: M. A. R. T. I. N. S."),
            L("t1l2-d1-5", "linda", "Thank you. And your email?", "Obrigada. E o seu e-mail?"),
            L("t1l2-d1-6", "bia", "My email is bia.martins@example.com.", "Meu e-mail é bia.martins@example.com.",
              tts="My email is bia dot martins at example dot com."),
            L("t1l2-d1-7", "linda", "Bia dot Martins at example dot com?", "Bia ponto Martins arroba example ponto com?"),
            L("t1l2-d1-8", "bia", "Yes.", "Isso."),
            L("t1l2-d1-9", "linda", "Thank you, Bia. I'm Linda Park. Nice to meet you.", "Obrigada, Bia. Eu sou a Linda Park. Prazer em conhecer você."),
            L("t1l2-d1-10", "bia", "Nice to meet you, Linda.", "Prazer em conhecer você, Linda."),
        ], 2),
    SIT("t1l2-d2", "O nome no copo",
        "No café embaixo do prédio, o barista Sam anota o pedido da Bia.",
        [
            L("t1l2-d2-1", "sam", "Hi! What's your name?", "Oi! Qual é o seu nome?"),
            L("t1l2-d2-2", "bia", "Bia.", "Bia."),
            L("t1l2-d2-3", "sam", "Sorry? How do you spell it?", "Como? Como se escreve?"),
            L("t1l2-d2-4", "bia", "B-I-A.", "B-I-A.", tts="B. I. A."),
            L("t1l2-d2-5", "sam", "B-I-A. Thank you, Bia!", "B-I-A. Obrigado, Bia!", tts="B. I. A. Thank you, Bia!"),
        ], 1),
]

VOCAB = [
    V("v-whats-your-name", "What's your name?", "Qual é o seu nome?", "expressão", "ˌwʌts jʊr ˈneɪm", "t1l2-s1",
      note="*What's* = *what is*. *Your* = seu, sua (os possessivos completos vêm no Tópico 2)."),
    V("v-my-name-is", "My name is…", "Meu nome é…", "expressão", "maɪ ˈneɪm ɪz", "t1l2-s2",
      note="Mais formal que *I'm…*. Os dois estão certos."),
    V("v-first-name", "first name", "primeiro nome; nome", "substantivo", "ˈfɝːst ˌneɪm", "t1l2-s3"),
    V("v-last-name", "last name", "sobrenome", "substantivo", "ˈlæst ˌneɪm", "t1l2-s4",
      note="Nos EUA, o sobrenome usado é o último, que em geral é o do pai. *Bia Martins* → *last name: Martins*."),
    V("v-how-do-you-spell-it", "How do you spell it?", "Como se escreve?", "expressão", "ˌhaʊ də jə ˈspel ɪt", "t1l2-s5",
      note="Pergunta-padrão para nomes, ruas e e-mails. *Spell* = soletrar."),
    V("v-letter", "letter", "letra", "substantivo", "ˈletɚ", "t1l2-s13",
      note="No inglês americano, o *tt* entre vogais soa quase como o \"r\" de \"caro\": \"lérer\"."),
    V("v-double", "double", "duplo; dois (ao soletrar letra repetida)", "adjetivo", "ˈdʌbəl", "t1l2-s10",
      note="*Emma* = E, *double M*, A. Também se pode dizer \"E, M, M, A\"."),
    V("v-email", "email", "e-mail", "substantivo", "ˈiːmeɪl", "t1l2-s12", note="Soa \"íi-meil\"."),
    V("v-at", "at", "arroba (@, num e-mail)", "preposição", "æt", "t1l2-d1-7",
      note="Em e-mails, *@* se lê *at*. Em outras frases, *at* é preposição (\"em\", \"às\")."),
    V("v-dot", "dot", "ponto (num e-mail ou site)", "substantivo", "dɑːt", "t1l2-d1-7",
      note="*.com* = *dot com*. No fim de uma frase, o ponto se chama *period*."),
    V("v-sorry-question", "Sorry?", "Como? (pedindo para repetir)", "expressão", "ˈsɑːri", "t1l2-s8",
      note="Com entonação de pergunta, pede para a pessoa repetir. Mais educado que *What?*."),
    V("v-phone-number", "phone number", "número de telefone", "substantivo", "ˈfoʊn ˌnʌmbɚ", "t1l2-s11",
      note="Os números de 0 a 10 vêm na próxima lição."),
]

GRAMMAR = [
    G("g-alfabeto", "O alfabeto em inglês", 6, [
        T("As letras são as mesmas do português, mas os **nomes** delas mudam. O jeito mais fácil de aprender é por grupos de som: todas as letras de um grupo rimam entre si."),
        TB(["Som", "Letras do grupo"],
           [["/eɪ/ (\"ei\")", "A H J K"], ["/iː/ (\"ii\")", "B C D E G P T V Z"], ["/e/ (\"é\")", "F L M N S X"],
            ["/aɪ/ (\"ai\")", "I Y"], ["/oʊ/ (\"ou\")", "O"], ["/juː/ (\"iu\")", "Q U W"], ["/ɑːr/ (\"ar\")", "R"]]),
        WARN("As trocas mais comuns de brasileiros:\n\n"
             "- **E** soa /iː/ (\"ii\") e **I** soa /aɪ/ (\"ai\"): é o contrário do que parece.\n"
             "- **G** soa /dʒiː/ (\"djii\") e **J** soa /dʒeɪ/ (\"djei\").\n"
             "- **H** soa /eɪtʃ/ (\"eitch\"); **R**, /ɑːr/; **Y**, /waɪ/ (\"uai\").\n"
             "- **W** se diz *double U* (\"dâbol iu\"). **Z** é /ziː/ (\"zii\") no inglês americano."),
        TIP("**IPA aos poucos:** /iː/ é um \"i\" longo, /aɪ/ é \"ai\", /eɪ/ é \"ei\". Os dois pontos (ː) indicam som **longo**."),
        EX("t1l2-s14"),
    ], practice=["e1", "e2"]),
    G("g-soletrar", "Soletrar nomes e e-mails", 5, [
        T("Para pedir a grafia, use **How do you spell it?** A resposta vem letra por letra. Letra repetida pode ser dita com **double**: *Emma* = E, *double M*, A."),
        EX("t1l2-s5"), EX("t1l2-s7"), EX("t1l2-s10"),
        T("Para perguntar dados pessoais, use **What's your…?** (*What's* = *What is*):\n\n"
          "- *What's your name?*\n- *What's your email?*\n- *What's your phone number?*"),
        PAT("E-mail em voz alta", "bia", "dot", "martins", "at", "example", "dot", "com"),
        EX("t1l2-s9"),
        CULT("Em cafés americanos, o barista costuma perguntar o seu nome para escrever no copo. Nomes brasileiros quase sempre vêm com *How do you spell it?*: tenha a sua soletração pronta."),
    ], practice=["e6", "e7", "e12"]),
    G("g-repetir", "Pedir para repetir: Sorry?", 2, [
        T("Não entendeu? Diga **Sorry?**, com entonação de pergunta. É o jeito educado de pedir que a pessoa repita. Para um detalhe, junte uma pergunta: *Sorry? What's the last letter?*"),
        EX("t1l2-s8"), EX("t1l2-s13"),
        WARN("*What?* sozinho soa brusco, quase como \"Hã?\". Prefira *Sorry?*."),
    ], practice=["e9"]),
]

EXERCISES = [
    MC("e1", "phonetic", "Qual letra tem o som /aɪ/ (\"ai\")?", "/aɪ/", ["I", "E", "A"], 0,
       "**I** soa /aɪ/. O **E** soa /iː/, e o **A**, /eɪ/."),
    MC("e2", "phonetic", "Qual letra soa /dʒeɪ/ (\"djei\")?", "/dʒeɪ/", ["J", "G", "H"], 0,
       "**J** = /dʒeɪ/. **G** = /dʒiː/ e **H** = /eɪtʃ/."),
    LS("e3", "Qual sobrenome você ouviu?", "t1l2-s7", "choose_text",
       ["M-A-R-T-I-N-S, Martins.", "M-A-R-T-E-N-S, Martens.", "M-A-R-T-I-M-S, Martims."], 0),
    LS("e4", "Qual nome foi soletrado? Escreva só o nome.", "t1l2-s14", "dictation", accept=["Gabi"],
       expl="G (/dʒiː/), A (/eɪ/), B (/biː/), I (/aɪ/): **Gabi**."),
    MC("e5", "phonetic", "Qual letra rima com B, C e D?", "B, C, D…", ["E", "I", "A"], 0,
       "B, C, D e **E** terminam todas em /iː/."),
    MC("e6", "vocabulary", "Como se lê o símbolo @ num e-mail?", "@", ["at", "dot", "double"], 0,
       "*@* = **at**; *.* = **dot**."),
    FB("e7", "vocabulary", "Complete: \"Meu e-mail é bia.martins@example.com.\"", "My [[1]] is bia.martins@example.com.",
       [["email", "e-mail"]]),
    ORD("e8", "Monte a pergunta: \"Como se escreve?\"", sentence="t1l2-s5"),
    MC("e9", "vocabulary", "Você não entendeu o nome da pessoa. O que diz?", "Escolha a reação educada.",
       ["Sorry?", "Goodbye.", "Nice to meet you."], 0,
       "*Sorry?* com entonação de pergunta pede para repetir."),
    FB("e10", "vocabulary", "Complete: \"Qual é o seu sobrenome?\"", "What's your [[1]] name?", [["last"]],
       "*Last name* = sobrenome; *first name* = nome."),
    LS("e11", "O que significa a frase que você ouviu?", "t1l2-s8", "choose_translation",
       ["Como? Como se escreve?", "Qual é o seu nome?", "Meu sobrenome é Martins."], 0),
    MC("e12", "vocabulary", "Como se diz em voz alta o e-mail ana.lee@example.com?", "ana.lee@example.com",
       ["ana dot lee at example dot com", "ana at lee dot example at com", "ana dot lee dot example at com"], 0,
       "O ponto é *dot* e a arroba é *at*, na ordem em que aparecem."),
    ORD("e13", "Monte a frase: \"Meu nome é Bia Martins.\"", sentence="t1l2-s2", use=P),
]

LESSON = lesson(
    "basico-t1-l2", TOPIC, "O alfabeto e como soletrar",
    "Os nomes das letras por grupos de som, How do you spell it? e e-mails em voz alta.",
    ["Dizer as letras do alfabeto em inglês", "Soletrar o nome e o sobrenome", "Dizer e entender um e-mail",
     "Pedir para repetir com Sorry?"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
