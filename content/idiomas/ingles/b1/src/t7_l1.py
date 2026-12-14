from alpha import *

TOPIC = "intermediario-t7"
LEX = ["hung"]

SENTENCES = [
    S("t7l1-s1", "Linda said she was going to retire in June.", "A Linda disse que ia se aposentar em junho.", highlight=["said", "was going to"]),
    S("t7l1-s2", "She told me she was very happy.", "Ela me disse que estava muito feliz.", highlight=["told me", "was"]),
    S("t7l1-s3", "Mr. Clark said the app was beautiful.", "O Mr. Clark disse que o app estava lindo.", highlight=["said", "was"]),
    S("t7l1-s4", "He said they would launch it in September.", "Ele disse que iam lançar o app em setembro.", highlight=["would"]),
    S("t7l1-s5", "Bia told Rafa she could come back on Thursday.", "A Bia disse ao Rafa que podia voltar na quinta.", highlight=["told Rafa", "could"]),
    S("t7l1-s6", "\"I'm tired,\" she said.", "\"Estou cansada\", ela disse."),
    S("t7l1-s7", "She said she was tired.", "Ela disse que estava cansada."),
    S("t7l1-s8", "Tom said that his sister was engaged.", "O Tom disse que a irmã dele estava noiva."),
    S("t7l1-s9", "Don't hang up! I have more news.", "Não desliga! Tenho mais novidades.", highlight=["hang up"]),
    S("t7l1-s10", "She hung up before I could say goodbye.", "Ela desligou antes que eu pudesse me despedir."),
    S("t7l1-s11", "Is it true, or is it just a rumor?", "É verdade ou é só boato?"),
    S("t7l1-s12", "I don't like gossip.", "Eu não gosto de fofoca."),
    S("t7l1-s13", "The company announced a new app.", "A empresa anunciou um app novo."),
    S("t7l1-s14", "She didn't mention her plans.", "Ela não mencionou os planos dela."),
    S("t7l1-s15", "Why are you whispering?", "Por que você está cochichando?"),
    S("t7l1-s16", "My cousin is pregnant!", "A minha prima está grávida!"),
]

SITUATIONS = [
    SIT("t7l1-d1", "A grande notícia da Linda",
        "Segunda-feira, 15 de maio. O Sam encontra a Emma no clube de corrida, cheio de novidades.",
        [
            L("t7l1-d1-1", "sam", "Emma, did you hear the news? Linda said she was going to retire in June!", "Emma, você ouviu a notícia? A Linda disse que ia se aposentar em junho!"),
            L("t7l1-d1-2", "emma", "Really? Is it true, or is it just a rumor?", "Sério? É verdade ou é só boato?"),
            L("t7l1-d1-3", "sam", "It's true. She told me on Saturday.", "É verdade. Ela me contou no sábado."),
            L("t7l1-d1-4", "emma", "What did she say?", "O que ela disse?"),
            L("t7l1-d1-5", "sam", "She said she was very happy, but she would miss her students.", "Ela disse que estava muito feliz, mas que ia sentir falta dos alunos."),
            L("t7l1-d1-6", "emma", "That's so nice. Did she mention a party?", "Que legal. Ela falou de alguma festa?"),
            L("t7l1-d1-7", "sam", "Yes! She said the school was planning a party for her on June 9.", "Falou! Ela disse que a escola estava organizando uma festa para ela no dia 9 de junho.", tts="Yes! She said the school was planning a party for her on June ninth."),
            L("t7l1-d1-8", "emma", "Then we have to go. But don't tell everybody. No gossip!", "Então a gente tem que ir. Mas não conta para todo mundo. Nada de fofoca!"),
        ], 3),
    SIT("t7l1-d2", "Notícias de Nova York",
        "Quinta-feira, 11 de maio. A Bia está em Nova York com o cliente do app e liga para o Rafa.",
        [
            L("t7l1-d2-1", "rafa", "Bia! How was the meeting with Mr. Clark?", "Bia! Como foi a reunião com o Mr. Clark?"),
            L("t7l1-d2-2", "bia", "Amazing! He said the app was beautiful.", "Incrível! Ele disse que o app estava lindo."),
            L("t7l1-d2-3", "rafa", "That's great! Did he say anything more?", "Que ótimo! Ele disse mais alguma coisa?"),
            L("t7l1-d2-4", "bia", "He said they would launch it in September. They're going to announce it next week.", "Ele disse que iam lançar em setembro. Vão anunciar semana que vem."),
            L("t7l1-d2-5", "rafa", "Congratulations! Are you still coming back on Friday?", "Parabéns! Você ainda volta na sexta?"),
            L("t7l1-d2-6", "bia", "No. Mr. Clark told me I could stay until Saturday.", "Não. O Mr. Clark me disse que eu podia ficar até sábado."),
            L("t7l1-d2-7", "rafa", "Lucky you! Oh, my phone is dying…", "Que sorte! Ai, o meu celular está acabando a bateria…"),
            L("t7l1-d2-8", "bia", "Don't hang up! I have more news.", "Não desliga! Tenho mais novidades."),
            L("t7l1-d2-9", "rafa", "Sorry, Bia. Call me tonight!", "Desculpa, Bia. Me liga à noite!"),
        ], 3),
]

VOCAB = [
    V("v3-hang-up", "hang up", "desligar (o telefone)", "phrasal verb", "ˌhæŋ ˈʌp", "t7l1-s9",
      note="Passado: *hung up*. *She hung up on me* = ela desligou na minha cara.", tags=["phrasal-verb"]),
    V("v3-retire", "retire", "aposentar-se", "verbo", "rɪˈtaɪɚ", "t7l1-s1"),
    V("v3-rumor", "rumor", "boato", "substantivo", "ˈruːmɚ", "t7l1-s11", note="No inglês britânico: *rumour*."),
    V("v3-gossip", "gossip", "fofoca; fofocar", "substantivo", "ˈɡɑːsɪp", "t7l1-s12", note="Incontável: *some gossip*, não ✗ *a gossip* nesse sentido."),
    V("v3-announce", "announce", "anunciar", "verbo", "əˈnaʊns", "t7l1-s13"),
    V("v3-mention", "mention", "mencionar, falar de", "verbo", "ˈmenʃən", "t7l1-s14"),
    V("v3-whisper", "whisper", "cochichar, sussurrar", "verbo", "ˈwɪspɚ", "t7l1-s15"),
    V("v3-engaged", "engaged", "noivo(a)", "adjetivo", "ɪnˈɡeɪdʒd", "t7l1-s8", note="*Get engaged* = ficar noivo."),
    V("v3-launch", "launch", "lançar (um produto)", "verbo", "lɔːntʃ", "t7l1-s4"),
    V("v3-pregnant", "pregnant", "grávida", "adjetivo", "ˈpreɡnənt", "t7l1-s16"),
]

GRAMMAR = [
    G("g-say-tell", "Say ou tell?", 6, [
        T("Os dois verbos significam \"dizer\", mas funcionam diferente:\n\n"
          "- **say** + o que foi dito: *She **said** (that) she was tired.*\n"
          "- **tell** + **a pessoa** + o que foi dito: *She **told me** (that) she was tired.*\n\n"
          "O *that* é opcional. Passados irregulares: *say → said*, *tell → told*, e o do phrasal verb da lição: *hang up → hung up*."),
        TB(["Say", "Tell"],
           [["Linda said she was going to retire.", "Linda told me she was going to retire."],
            ["Mr. Clark said the app was beautiful.", "Mr. Clark told Bia the app was beautiful."]]),
        EX("t7l1-s1"), EX("t7l1-s2"), EX("t7l1-s5"),
        WARN("✗ *He said me that he was tired.* → ✓ *He told me that he was tired.* / ✓ *He said that he was tired.*\n\n"
             "✗ *She told that she was happy.* → ✓ *She said that she was happy.* (*tell* precisa da pessoa)"),
    ], practice=["e1", "e2", "e4"]),
    G("g-recuo-basico", "Discurso indireto: o recuo dos tempos", 7, [
        T("Quando você conta o que alguém **disse**, o verbo normalmente \"volta\" um tempo no passado:"),
        TB(["A pessoa disse", "Você conta"],
           [["\"I'm tired.\" (am / is)", "She said she was tired."],
            ["\"I'm going to retire.\"", "She said she was going to retire."],
            ["\"We will launch it in September.\"", "He said they would launch it in September."],
            ["\"You can stay until Saturday.\"", "He told me I could stay until Saturday."]]),
        T("Os pronomes também mudam: o *I* de quem falou vira *she/he*, e o *you* pode virar *me*."),
        EX("t7l1-s6"), EX("t7l1-s7"), EX("t7l1-s3"), EX("t7l1-s4"),
    ], practice=["e3", "e5", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "She ___ me she was very happy.", ["told", "said", "say"], 0, "Com a pessoa (*me*): *told*."),
    MC("e2", "grammar", "Complete a frase.", "Linda ___ she was going to retire in June.", ["said", "told", "tell"], 0, "Sem a pessoa: *said*."),
    MC("e3", "grammar", "Ele disse: \"We will launch it in September.\" Como você conta?", "He said they ___ it in September.", ["would launch", "will launch", "launch"], 0,
       "*Will* vira *would*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["He told me that he was tired.", "He said me that he was tired.", "He told that he was tired."], 0, "*Tell* + pessoa; *say* sem pessoa."),
    FB("e5", "grammar", "Ela disse: \"I'm tired.\" Complete.", "She said she [[1]] tired.", [["was"]], "*Am* vira *was*."),
    MC("e6", "vocabulary", "O que significa *hang up*?", "Don't hang up! I have more news.", ["desligar o telefone", "pendurar a roupa", "esperar na linha"], 0,
       "*Hang up* = desligar."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Is it true, or is it just a ___?", ["rumor", "launch", "whisper"], 0, "*Rumor* = boato."),
    MC("e8", "vocabulary", "O que significa *engaged* nesta frase?", "Tom said that his sister was engaged.", ["noiva", "casada", "grávida"], 0, "*Engaged* = noivo(a)."),
    ORD("e9", "Monte a frase: \"Ela me disse que estava muito feliz.\"", sentence="t7l1-s2", distractors=["said"]),
    LS("e10", "Qual frase você ouviu?", "t7l1-s10", "choose_text",
       ["She hung up before I could say goodbye.", "She hung up after I said goodbye.", "She called before I could say goodbye."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l1-s14", "choose_translation",
       ["Ela não mencionou os planos dela.", "Ela não mudou os planos dela.", "Ela mencionou os planos dela."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l1-s12", "dictation", accept=["I don't like gossip.", "I do not like gossip."], use=P),
]

LESSON = lesson(
    "intermediario-t7-l1", TOPIC, "Say ou tell?",
    "O discurso indireto com say e tell, o recuo básico dos tempos (is → was, will → would, can → could), o vocabulário de notícias e fofocas leves, e o phrasal verb hang up.",
    ["Escolher entre say e tell", "Contar o que alguém disse com o recuo dos tempos",
     "Ajustar os pronomes no discurso indireto", "Usar hang up e o vocabulário de notícias"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
