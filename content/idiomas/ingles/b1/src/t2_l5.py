from alpha import *

TOPIC = "intermediario-t2"
LEX = ["such", "sent"]

SENTENCES = [
    S("t2l5-s1", "Guess what happened to me today!", "Adivinha o que aconteceu comigo hoje!"),
    S("t2l5-s2", "No way! Are you serious?", "Não acredito! Você está falando sério?", highlight=["No way!"]),
    S("t2l5-s3", "You're kidding! What happened next?", "Você está brincando! E o que aconteceu depois?", highlight=["What happened next?"]),
    S("t2l5-s4", "I sent a funny message to the team by mistake.", "Eu mandei uma mensagem engraçada para a equipe sem querer."),
    S("t2l5-s5", "I was so embarrassed!", "Eu fiquei com tanta vergonha!", highlight=["so"],
      note="*Embarrassed* é \"envergonhado, sem graça\". Falso amigo: \"embaraçada\" (grávida) é *pregnant*!"),
    S("t2l5-s6", "There was an awkward silence in the meeting.", "Houve um silêncio constrangedor na reunião."),
    S("t2l5-s7", "Sam told us a hilarious story.", "O Sam contou para a gente uma história hilária."),
    S("t2l5-s8", "It's an unbelievable story, but it's true.", "É uma história inacreditável, mas é verdade."),
    S("t2l5-s9", "I was terrified when the elevator stopped between two floors.", "Eu fiquei apavorada quando o elevador parou entre dois andares."),
    S("t2l5-s10", "Everybody was shocked.", "Todo mundo ficou chocado."),
    S("t2l5-s11", "It was such a funny night!", "Foi uma noite tão divertida!", highlight=["such a"]),
    S("t2l5-s12", "She's such a nice person.", "Ela é uma pessoa tão legal."),
    S("t2l5-s13", "That's a great anecdote.", "Essa é uma ótima história."),
    S("t2l5-s14", "And then what happened?", "E aí, o que aconteceu?"),
    S("t2l5-s15", "Luckily, nobody saw it.", "Por sorte, ninguém viu."),
    S("t2l5-s16", "The guest was so famous, and Sam had no idea!", "O hóspede era tão famoso, e o Sam não fazia ideia!"),
]

SITUATIONS = [
    SIT("t2l5-d1", "A mensagem errada",
        "Sexta-feira, 25 de fevereiro. Depois do trabalho, a Bia conta ao Rafa e à Emma o que aconteceu de manhã.",
        [
            L("t2l5-d1-1", "bia", "Guess what happened to me today!", "Adivinha o que aconteceu comigo hoje!"),
            L("t2l5-d1-2", "rafa", "What? Tell us!", "O quê? Conta!"),
            L("t2l5-d1-3", "bia", "I wanted to send a funny photo of Tom to Emma. But I sent it to all the team by mistake!",
              "Eu queria mandar uma foto engraçada do Tom para a Emma. Mas mandei para a equipe toda sem querer!"),
            L("t2l5-d1-4", "rafa", "No way! You're kidding!", "Não acredito! Você está brincando!"),
            L("t2l5-d1-5", "emma", "It's true. I was there. There was an awkward silence.", "É verdade. Eu estava lá. Houve um silêncio constrangedor."),
            L("t2l5-d1-6", "rafa", "And what happened next?", "E o que aconteceu depois?"),
            L("t2l5-d1-7", "bia", "Tom looked at his phone and laughed. He thought it was hilarious!", "O Tom olhou o celular e riu. Ele achou hilário!"),
            L("t2l5-d1-8", "rafa", "Luckily! But were you embarrassed?", "Ainda bem! Mas você ficou com vergonha?"),
            L("t2l5-d1-9", "bia", "I was so embarrassed! It was such a long day.", "Fiquei com tanta vergonha! Foi um dia tão longo."),
        ], 3),
    SIT("t2l5-d2", "O hóspede famoso",
        "Sábado, 26 de fevereiro. No café, o Sam conta uma história do hotel para a Linda e a Bia.",
        [
            L("t2l5-d2-1", "sam", "I have an unbelievable story for you.", "Eu tenho uma história inacreditável para vocês."),
            L("t2l5-d2-2", "linda", "Go on, dear!", "Conta, querido!"),
            L("t2l5-d2-3", "sam", "Last night, a man came to the front desk. He didn't have his passport, so I didn't give him a room.", "Ontem à noite, um homem chegou à recepção. Ele não estava com o passaporte, então eu não dei um quarto para ele."),
            L("t2l5-d2-4", "bia", "And then what happened?", "E aí, o que aconteceu?"),
            L("t2l5-d2-5", "sam", "My manager ran to the desk. The man was a famous singer! I had no idea.", "O meu gerente correu até a recepção. O homem era um cantor famoso! Eu não fazia ideia."),
            L("t2l5-d2-6", "linda", "Oh, no! Was he angry?", "Ah, não! Ele ficou bravo?"),
            L("t2l5-d2-7", "sam", "No! He laughed. He said, \"You're such a good receptionist!\"", "Não! Ele riu. Ele disse: \"Você é um ótimo recepcionista!\""),
            L("t2l5-d2-8", "bia", "That's a great anecdote, Sam.", "Essa é uma ótima história, Sam."),
        ], 3),
]

VOCAB = [
    V("v3-no-way", "No way!", "Não acredito! / De jeito nenhum!", "expressão", "ˌnoʊ ˈweɪ", "t2l5-s2",
      note="Reação de surpresa a uma história. Também é recusa: *Lend you my car? No way!*"),
    V("v3-youre-kidding", "You're kidding!", "Você está brincando!", "expressão", "jʊr ˈkɪdɪŋ", "t2l5-s3", note="Também: *Are you kidding?* e *You're joking!*"),
    V("v3-guess-what", "Guess what!", "Adivinha!", "expressão", "ˈɡes ˌwʌt", "t2l5-s1", note="Abre uma novidade: *Guess what happened to me!*"),
    V("v3-awkward", "awkward", "constrangedor, sem graça", "adjetivo", "ˈɔːkwɚd", "t2l5-s6", note="*An awkward silence* = um silêncio constrangedor."),
    V("v3-hilarious", "hilarious", "hilário, muito engraçado", "adjetivo", "hɪˈleriəs", "t2l5-s7", note="Adjetivo extremo: *absolutely hilarious*, não *very hilarious*."),
    V("v3-unbelievable", "unbelievable", "inacreditável", "adjetivo", "ˌʌnbɪˈliːvəbəl", "t2l5-s8"),
    V("v3-terrified", "terrified", "apavorado", "adjetivo", "ˈterəfaɪd", "t2l5-s9", note="Mais forte que *scared* (A2). Com *of*: *terrified of elevators*."),
    V("v3-shocked", "shocked", "chocado", "adjetivo", "ʃɑːkt", "t2l5-s10"),
    V("v3-embarrassed", "embarrassed", "envergonhado, sem graça", "adjetivo", "ɪmˈberəst", "t2l5-s5",
      note="Falso amigo! \"Embaraçada\" no sentido de grávida é *pregnant*."),
    V("v3-anecdote", "anecdote", "história curta (real e engraçada)", "substantivo", "ˈænɪkdoʊt", "t2l5-s13",
      note="No dia a dia, também se diz só *a story*. Não é \"piada\" (*joke*, A2)."),
    V("v3-silence", "silence", "silêncio", "substantivo", "ˈsaɪləns", "t2l5-s6", note="*In silence* = em silêncio. Adjetivo: *quiet*."),
    V("v3-by-mistake", "by mistake", "sem querer, por engano", "expressão", "baɪ mɪˈsteɪk", "t2l5-s4"),
]

GRAMMAR = [
    G("g-reagir-historias", "Reagir a uma história", 6, [
        T("Quem ouve uma história em inglês **reage o tempo todo**. Isso mostra interesse e faz a pessoa continuar:\n\n"
          "- surpresa: **No way!**, **You're kidding!**, **Are you serious?**, **Really?**\n"
          "- pedir mais: **What happened next?**, **And then what happened?**, **Go on!**\n"
          "- comentar: **That's hilarious!**, **How embarrassing!**, **Oh, no!**\n\n"
          "Para **começar** uma história: **Guess what!**, **You won't believe this.**"),
        TB(["Momento", "Expressões"],
           [["abrir a história", "Guess what! / You won't believe this."], ["surpresa", "No way! / You're kidding! / Are you serious?"],
            ["pedir mais", "What happened next? / And then what happened? / Go on!"], ["comentar", "That's hilarious! / Oh, no!"]]),
        EX("t2l5-s1"), EX("t2l5-s2"), EX("t2l5-s3"), EX("t2l5-s14"),
        TIP("Anedotas quase sempre usam o passado simples. Repare em **send → sent** (irregular): *I sent a message to the team by mistake.*"),
        TIP("**Entonação:** nas reações de surpresa, a voz sobe bastante: *No WAY!*, *You're KIDding!* Dita em tom baixo e reto, a mesma frase soa irônica ou desinteressada."),
    ], practice=["e1", "e2", "e3"]),
    G("g-so-such", "So e such para dar ênfase", 6, [
        T("Para intensificar numa história:\n\n"
          "- **so** + adjetivo (sem substantivo): *I was so embarrassed!*, *It was so funny!*\n"
          "- **such** + **a/an** + adjetivo + substantivo: *It was such a funny night!*, *She's such a nice person.*\n\n"
          "Com substantivo no plural ou incontável, *such* vem sem artigo: *such nice people*, *such good weather*."),
        TB(["Estrutura", "Exemplo"],
           [["so + adjetivo", "I was so embarrassed!"], ["such a/an + adjetivo + substantivo", "It was such a funny night!"],
            ["such + adjetivo + plural", "They're such nice people."]]),
        EX("t2l5-s5"), EX("t2l5-s11"), EX("t2l5-s12"), EX("t2l5-s16"),
        WARN("✗ *It was so a funny night.* → ✓ *It was such a funny night.*\n\n✗ *She's such nice person.* → ✓ *She's such a nice person.*\n\n✗ *It was so much funny.* → ✓ *It was so funny.*"),
        CULT("Nos EUA, contar uma história engraçada sobre si mesmo (*a funny story about yourself*) é um jeito comum de quebrar o gelo, até no trabalho. Rir dos próprios erros é bem visto."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Seu amigo conta algo surpreendente. Qual é a melhor reação?", "I sent a funny message to the team by mistake.",
       ["No way!", "Guess what!", "By mistake!"], 0, "Surpresa: *No way!* (Não acredito!)."),
    MC("e2", "vocabulary", "Você quer que a pessoa continue a história. O que você diz?", "Escolha a opção certa.",
       ["What happened next?", "Guess what?", "Such a night!"], 0, "Pedir mais: *What happened next?*"),
    MC("e3", "vocabulary", "Como começar a contar uma novidade?", "Escolha a opção certa.",
       ["Guess what happened to me today!", "No way happened to me today!", "You're kidding happened to me today!"], 0,
       "*Guess what…!* abre a história."),
    MC("e4", "grammar", "Complete a frase.", "It was ___ funny night!", ["such a", "so a", "so"], 0, "Adjetivo + substantivo singular: **such a**."),
    MC("e5", "grammar", "Complete a frase.", "I was ___ embarrassed!", ["so", "such", "such a"], 0, "Adjetivo sozinho: **so**."),
    FB("e6", "grammar", "Complete: \"Ela é uma pessoa tão legal.\"", "She's [[1]] a nice person.", [["such"]], "*Such a* + adjetivo + substantivo."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "There was an ___ silence in the meeting.", ["awkward", "hilarious", "unbelievable"], 0,
       "*Awkward* = constrangedor."),
    MC("e8", "vocabulary", "O que significa *embarrassed*?", "I was so embarrassed!", ["com vergonha", "grávida", "chateada"], 0,
       "Falso amigo: *embarrassed* = envergonhado, sem graça."),
    ORD("e9", "Monte a frase: \"Foi uma noite tão divertida!\"", sentence="t2l5-s11", distractors=["so"]),
    LS("e10", "Qual frase você ouviu?", "t2l5-s3", "choose_text",
       ["You're kidding! What happened next?", "You're kidding! What happens next?", "You're kind! What happened next?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l5-s8", "choose_translation",
       ["É uma história inacreditável, mas é verdade.", "É uma história engraçada, mas é mentira.", "É uma história triste, mas é verdade."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l5-s10", "dictation", accept=["Everybody was shocked."], use=P),
]

LESSON = lesson(
    "intermediario-t2-l5", TOPIC, "Contando uma anedota",
    "Começar e reagir a histórias (Guess what!, No way!, What happened next?), a entonação de surpresa, so e such para ênfase e os adjetivos de sentimentos fortes.",
    ["Começar uma história com Guess what!", "Reagir com No way!, You're kidding! e What happened next?",
     "Dar ênfase com so e such", "Contar uma situação constrangedora ou engraçada"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
