from alpha import *

TOPIC = "basico-t5"

SENTENCES = [
    S("t5l1-s1", "Linda teaches English at a school.", "A Linda ensina inglês numa escola.", highlight=["teaches"]),
    S("t5l1-s2", "Emma works in an office.", "A Emma trabalha num escritório.", highlight=["works"]),
    S("t5l1-s3", "She uses a computer every day.", "Ela usa o computador todo dia.", highlight=["uses"]),
    S("t5l1-s4", "Sam studies at night.", "O Sam estuda à noite.", highlight=["studies"]),
    S("t5l1-s5", "Tom goes to work by car.", "O Tom vai para o trabalho de carro.", highlight=["goes"]),
    S("t5l1-s6", "Bia lives on Clark Street.", "A Bia mora na Clark Street.", highlight=["lives"]),
    S("t5l1-s7", "Rafa has a new job.", "O Rafa tem um emprego novo.", highlight=["has"]),
    S("t5l1-s8", "Sam washes the cups at the café.", "O Sam lava as xícaras no café.", highlight=["washes"]),
    S("t5l1-s9", "Tom watches TV on the weekend.", "O Tom assiste TV no fim de semana.", highlight=["watches"]),
    S("t5l1-s10", "Davi learns English at school.", "O Davi aprende inglês na escola.", highlight=["learns"]),
    S("t5l1-s11", "Tom opens the office at eight.", "O Tom abre o escritório às oito.", highlight=["opens"]),
    S("t5l1-s12", "The café closes at nine.", "O café fecha às nove.", highlight=["closes"]),
    S("t5l1-s13", "Linda asks, and the students answer.", "A Linda pergunta, e os alunos respondem.", highlight=["asks", "answer"]),
    S("t5l1-s14", "Rafa writes emails, and he cleans the apartment on Sunday.", "O Rafa escreve e-mails e limpa o apartamento no domingo.", highlight=["writes", "cleans"]),
    S("t5l1-s15", "I work in an office, and Emma works in an office, too.", "Eu trabalho num escritório, e a Emma também.", highlight=["work", "works"]),
]

SITUATIONS = [
    SIT("t5l1-d1", "As pessoas da minha vida",
        "Texto narrado: a Bia escreve para a mãe, Helena, sobre as pessoas que conheceu em Chicago.",
        [
            L("t5l1-d1-1", "bia", "Emma is an engineer. She works in my office, and she uses a computer every day.",
              "A Emma é engenheira. Ela trabalha no meu escritório e usa o computador todo dia."),
            L("t5l1-d1-2", "bia", "Tom is my manager. He opens the office at eight.", "O Tom é o meu gerente. Ele abre o escritório às oito."),
            L("t5l1-d1-3", "bia", "Linda teaches English at a school. She lives on my street.", "A Linda ensina inglês numa escola. Ela mora na minha rua."),
            L("t5l1-d1-4", "bia", "Sam is a barista. He washes the cups, and he studies at night.", "O Sam é barista. Ele lava as xícaras e estuda à noite."),
            L("t5l1-d1-5", "bia", "And Rafa has a new job. He goes to work by train.", "E o Rafa tem um emprego novo. Ele vai para o trabalho de trem."),
        ], 2),
    SIT("t5l1-d2", "O que a Linda faz?",
        "À noite, no apartamento, o Rafa quer saber mais sobre os vizinhos.",
        [
            L("t5l1-d2-1", "rafa", "Bia, Linda is a teacher?", "Bia, a Linda é professora?",
              note="Afirmação com entonação de pergunta. A pergunta completa com *does* vem na próxima lição."),
            L("t5l1-d2-2", "bia", "Yes. She teaches English at a school.", "É. Ela ensina inglês numa escola."),
            L("t5l1-d2-3", "rafa", "And Sam works at the café.", "E o Sam trabalha no café.",
              note="O Rafa quase disse *Sam work at the café*. Com *he/she*, o verbo ganha **-s**: *works*."),
            L("t5l1-d2-4", "bia", "Yes, and he studies at night, too.", "Isso, e ele também estuda à noite."),
        ], 1),
]

VOCAB = [
    V("v-teach", "teach", "ensinar", "verbo", "tiːtʃ", "t5l1-s1", note="3ª pessoa: *teaches* (+ **-es**, porque termina em *ch*)."),
    V("v-learn", "learn", "aprender", "verbo", "lɝːn", "t5l1-s10", note="*Learn* = aprender; *teach* = ensinar. Quem ensina não *learns*."),
    V("v-write", "write", "escrever", "verbo", "raɪt", "t5l1-s14", note="O *w* é mudo: \"ráit\". *Write down* (T2) é \"anotar\"."),
    V("v-ask", "ask", "perguntar, pedir", "verbo", "æsk", "t5l1-s13", note="/æ/ aberto: \"ésk\". Pronúncia difícil na 3ª pessoa: *asks* /æsks/."),
    V("v-answer", "answer", "responder; resposta", "verbo / substantivo", "ˈænsɚ", "t5l1-s13", note="O *w* é mudo: \"ÉN-sər\"."),
    V("v-open", "open", "abrir; aberto", "verbo / adjetivo", "ˈoʊpən", "t5l1-s11", note="Também é o adjetivo das placas: *OPEN* (aberto)."),
    V("v-close", "close", "fechar", "verbo", "kloʊz", "t5l1-s12", note="O verbo termina em /z/: \"klouz\". A placa *CLOSED* = fechado."),
    V("v-use", "use", "usar", "verbo", "juːz", "t5l1-s3", note="O verbo termina em /z/: \"iuuz\". *Uses* soa \"IUU-ziz\"."),
    V("v-wash", "wash", "lavar", "verbo", "wɑːʃ", "t5l1-s8", note="3ª pessoa: *washes* (+ **-es**, porque termina em *sh*)."),
    V("v-clean", "clean", "limpar; limpo", "verbo / adjetivo", "kliːn", "t5l1-s14"),
    V("v-computer", "computer", "computador", "substantivo", "kəmˈpjuːtɚ", "t5l1-s3", note="Sílaba forte no meio: \"kəm-PIÚU-rər\"."),
    V("v-school", "school", "escola", "substantivo", "skuːl", "t5l1-s10",
      note="Começa direto no *s*: \"skuul\", não \"iskuul\". *At school* = na escola."),
]

GRAMMAR = [
    G("g-terceira-pessoa", "He, she, it: o verbo ganha -s", 7, [
        T("No present simple, **só** a 3ª pessoa do singular (*he*, *she*, *it*, ou um nome: *Emma*, *Tom*, *the café*) muda: o verbo ganha **-s**. As outras pessoas continuam como no Tópico 4."),
        TB(["Regra", "Base", "He / she / it"],
           [["+ s (a maioria)", "work, live, use, open", "works, lives, uses, opens"],
            ["+ es depois de s, x, ch, sh, o", "teach, wash, watch, go, do", "teaches, washes, watches, goes, does"],
            ["consoante + y → ies", "study", "studies"],
            ["irregular", "have", "has"]]),
        EX("t5l1-s2"), EX("t5l1-s1"), EX("t5l1-s4"), EX("t5l1-s5"), EX("t5l1-s7"),
        WARN("O -s é a única marca da 3ª pessoa, e brasileiro costuma esquecer:\n\n"
             "- ✗ *She work in an office.* → ✓ *She **works** in an office.*\n- ✗ *He have a new job.* → ✓ *He **has** a new job.*\n- ✗ *Sam study at night.* → ✓ *Sam **studies** at night.*"),
    ], practice=["e1", "e2", "e3", "e4"], variations=[
        VAR("var-3p", "As três terminações e o irregular", "Forma", [
            ("+ s", "t5l1-s2"), ("+ es", "t5l1-s1"), ("+ ies", "t5l1-s4"), ("has", "t5l1-s7")]),
    ]),
    G("g-som-do-s", "Os três sons do -s", 4, [
        T("O -s da 3ª pessoa tem os **mesmos três sons** do plural (T2-l3):\n\n"
          "- /s/ depois de som surdo (p, t, k, f): *works*, *asks*, *writes*;\n"
          "- /z/ depois de som vibrado e de vogal: *lives*, *learns*, *opens*, *goes*;\n"
          "- /ɪz/ depois de s, z, ch, sh: *teaches*, *washes*, *uses*, *closes*."),
        EX("t5l1-s14"), EX("t5l1-s12"),
        TIP("**Pronúncia:** *does* soa /dʌz/ (\"dâz\"), não \"dous\"; *says* soa /sez/ (\"séz\"). E não engula o -s: ele é a diferença entre *I work* e *she works*."),
    ], practice=["e10"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Emma ___ in an office.", ["works", "work", "working"], 0, "*Emma* = *she* → verbo + **s**."),
    FB("e2", "grammar", "Complete com o verbo *teach*: \"A Linda ensina inglês.\"", "Linda [[1]] English.", [["teaches"]], "Termina em *ch* → **-es**."),
    FB("e3", "grammar", "Complete com o verbo *study*: \"O Sam estuda à noite.\"", "Sam [[1]] at night.", [["studies"]], "Consoante + *y* → **-ies**."),
    MC("e4", "grammar", "Complete a frase.", "Rafa ___ a new job.", ["has", "have", "haves"], 0, "*Have* é irregular: *he/she **has***."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Tom goes to work by car.", "Tom go to work by car.", "Tom gos to work by car."], 0),
    ORD("e6", "Monte a frase: \"Ela usa o computador todo dia.\"", sentence="t5l1-s3"),
    LS("e7", "Qual frase você ouviu?", "t5l1-s8", "choose_text",
       ["Sam washes the cups at the café.", "Sam wash the cups at the café.", "Sam watches the cups at the café."], 0),
    LS("e8", "O que significa a frase que você ouviu?", "t5l1-s11", "choose_translation",
       ["O Tom abre o escritório às oito.", "O Tom fecha o escritório às oito.", "O Tom chega ao escritório às oito."], 0),
    MC("e9", "vocabulary", "Qual é o contrário de *teach*?", "teach ↔ ?", ["learn", "answer", "write"], 0),
    MC("e10", "phonetic", "Em qual verbo o -s soa /ɪz/ (\"iz\")?", "Escolha o verbo.", ["teaches", "works", "lives"], 0,
       "Depois de *ch*, o -es vira uma sílaba a mais: \"TÍI-tchiz\"."),
    LS("e11", "Escreva a frase que você ouviu.", "t5l1-s12", "dictation", accept=["The café closes at nine.", "The cafe closes at nine.", "The café closes at 9."]),
    MC("e12", "vocabulary", "O que significa *answer*?", "the students answer", ["responder", "perguntar", "aprender"], 0),
    ORD("e13", "Monte a frase: \"A Bia mora na Clark Street.\"", sentence="t5l1-s6", use=P),
]

LESSON = lesson(
    "basico-t5-l1", TOPIC, "Ele trabalha, ela estuda",
    "A 3ª pessoa do present simple: -s, -es, -ies e os irregulares has, does e goes, com os três sons do -s.",
    ["Usar o present simple com he, she e it", "Aplicar as regras do -s, -es e -ies", "Usar has, does e goes",
     "Pronunciar o -s final nos três sons"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
