from alpha import *

TOPIC = "intermediario-t7"
LEX = []

SENTENCES = [
    S("t7l5-s1", "Can I take a message?", "Quer deixar recado?", literal="Posso anotar um recado?", highlight=["take a message"]),
    S("t7l5-s2", "Could I leave a message for Bia?", "Eu poderia deixar um recado para a Bia?", highlight=["leave a message"]),
    S("t7l5-s3", "I'm afraid she's unavailable right now.", "Infelizmente ela não pode atender agora.", highlight=["unavailable"]),
    S("t7l5-s4", "Emma speaking. How can I help you?", "Emma falando. Em que posso ajudar?", highlight=["speaking"]),
    S("t7l5-s5", "Rafa called. He said he would be late.", "O Rafa ligou. Ele disse que ia se atrasar."),
    S("t7l5-s6", "He asked you to get back to him.", "Ele pediu para você dar um retorno a ele.", highlight=["get back to him"]),
    S("t7l5-s7", "I'll get back to you tomorrow.", "Eu te dou um retorno amanhã.", highlight=["get back to"]),
    S("t7l5-s8", "Please leave a message after the beep.", "Por favor, deixe um recado depois do sinal."),
    S("t7l5-s9", "I left a message on her voicemail.", "Deixei um recado na caixa postal dela."),
    S("t7l5-s10", "My extension is two-four-five.", "O meu ramal é dois-quatro-cinco."),
    S("t7l5-s11", "Who's the caller?", "Quem está ligando?", literal="Quem é a pessoa que ligou?"),
    S("t7l5-s12", "I wrote a note and left it on her desk.", "Escrevi um bilhete e deixei na mesa dela."),
    S("t7l5-s13", "Could you spell your last name, please?", "Você poderia soletrar o seu sobrenome, por favor?"),
    S("t7l5-s14", "She's out of the office until Monday.", "Ela está fora do escritório até segunda."),
    S("t7l5-s15", "Hold on, I'll get a pen.", "Espera, vou pegar uma caneta."),
    S("t7l5-s16", "He said it wasn't urgent.", "Ele disse que não era urgente."),
]

SITUATIONS = [
    SIT("t7l5-d1", "O recado para a Bia",
        "Quinta-feira, 1º de junho. O Rafa liga para o escritório da Bia, e a Emma atende.",
        [
            L("t7l5-d1-1", "emma", "Good afternoon. Emma speaking. How can I help you?", "Boa tarde. Emma falando. Em que posso ajudar?"),
            L("t7l5-d1-2", "rafa", "Hi, Emma. It's Rafa. Could I speak to Bia, please?", "Oi, Emma. É o Rafa. Eu poderia falar com a Bia, por favor?"),
            L("t7l5-d1-3", "emma", "I'm afraid she's unavailable right now. She's in a meeting. Can I take a message?", "Infelizmente ela não pode atender agora. Está numa reunião. Quer deixar recado?"),
            L("t7l5-d1-4", "rafa", "Yes, please. Tell her I'll be late tonight. My meeting finishes at seven.", "Quero, por favor. Diz para ela que eu vou me atrasar hoje. A minha reunião termina às sete."),
            L("t7l5-d1-5", "emma", "Hold on, I'll get a pen. OK. Anything more?", "Espera, vou pegar uma caneta. Pronto. Mais alguma coisa?"),
            L("t7l5-d1-6", "rafa", "Could you ask her to get back to me? It isn't urgent.", "Você poderia pedir para ela me retornar? Não é urgente."),
            L("t7l5-d1-7", "emma", "Sure. I'll write a note and leave it on her desk.", "Claro. Vou escrever um bilhete e deixar na mesa dela."),
            L("t7l5-d1-8", "emma", "Bia, Rafa called. He said he would be late tonight, and he asked you to get back to him. He said it wasn't urgent.", "Bia, o Rafa ligou. Ele disse que ia se atrasar hoje e pediu para você retornar. Disse que não era urgente."),
            L("t7l5-d1-9", "bia", "Thanks, Emma! I'll call him after the meeting.", "Valeu, Emma! Ligo para ele depois da reunião."),
        ], 3),
    SIT("t7l5-d2", "A caixa postal da Linda",
        "Sexta-feira, 2 de junho. O Tom liga para a Linda para falar da festa, mas cai na caixa postal.",
        [
            L("t7l5-d2-1", "linda", "Hi, this is Linda. I'm unavailable right now. Please leave a message after the beep, and I'll get back to you.", "Oi, aqui é a Linda. Não posso atender agora. Por favor, deixe um recado depois do sinal, que eu retorno."),
            L("t7l5-d2-2", "tom", "Hi, Linda, it's Tom. I'm calling about the party next Friday.", "Oi, Linda, é o Tom. Estou ligando por causa da festa na sexta que vem."),
            L("t7l5-d2-3", "tom", "The school asked me to say a few words at the party, and I'd love to. Could you get back to me this weekend?", "A escola me pediu para dizer algumas palavras na festa, e eu adoraria. Você poderia me retornar neste fim de semana?"),
            L("t7l5-d2-4", "tom", "I'm out of the office on Monday, so call my cell phone. Thanks. Bye!", "Estou fora do escritório na segunda, então liga no meu celular. Obrigado. Tchau!"),
            L("t7l5-d2-5", "sam", "Did you talk to Linda?", "Você falou com a Linda?"),
            L("t7l5-d2-6", "tom", "No, I left a message on her voicemail. I told her the school had asked me to say a few words.", "Não, deixei um recado na caixa postal dela. Disse que a escola tinha me pedido para dizer algumas palavras."),
            L("t7l5-d2-7", "sam", "Did she get back to you?", "Ela te deu retorno?"),
            L("t7l5-d2-8", "tom", "Not yet. She's probably busy with her last week at school.", "Ainda não. Ela deve estar ocupada com a última semana na escola."),
        ], 3),
]

VOCAB = [
    V("v3-take-a-message", "take a message", "anotar um recado", "expressão", "ˌteɪk ə ˈmesɪdʒ", "t7l5-s1",
      note="Quem atende *takes a message*; quem liga *leaves a message*."),
    V("v3-unavailable", "unavailable", "indisponível", "adjetivo", "ˌʌnəˈveɪləbəl", "t7l5-s3", note="O contrário de *available* (T3-l3)."),
    V("v3-speaking", "speaking", "falando (ao atender o telefone)", "expressão", "ˈspiːkɪŋ", "t7l5-s4", note="*Emma speaking* = Emma falando. *Who's speaking?* = quem fala?"),
    V("v3-get-back-to", "get back to", "dar um retorno (a alguém)", "expressão", "ˌɡet ˈbæk tuː", "t7l5-s7"),
    V("v3-beep", "beep", "bipe, sinal sonoro", "substantivo", "biːp", "t7l5-s8"),
    V("v3-voicemail", "voicemail", "caixa postal", "substantivo", "ˈvɔɪsmeɪl", "t7l5-s9"),
    V("v3-extension", "extension", "ramal", "substantivo", "ɪkˈstenʃən", "t7l5-s10"),
    V("v3-caller", "caller", "pessoa que liga", "substantivo", "ˈkɔːlɚ", "t7l5-s11"),
    V("v3-note", "note", "bilhete, anotação", "substantivo", "noʊt", "t7l5-s12", note="*Take notes* = fazer anotações."),
    V("v3-out-of-the-office", "out of the office", "fora do escritório", "expressão", "ˌaʊt əv ði ˈɑːfɪs", "t7l5-s14"),
]

GRAMMAR = [
    G("g-telefone", "Ao telefone", 6, [
        T("Frases prontas para usar no telefone em inglês:"),
        TB(["Situação", "Frase"],
           [["atender", "Good afternoon. Emma speaking."],
            ["pedir para falar", "Could I speak to Bia, please?"],
            ["a pessoa não pode atender", "I'm afraid she's unavailable right now."],
            ["oferecer anotar recado", "Can I take a message?"],
            ["deixar recado", "Could I leave a message for Bia?"],
            ["pedir para esperar", "Hold on, I'll get a pen."],
            ["pedir retorno", "Could you ask her to get back to me?"]]),
        EX("t7l5-s4"), EX("t7l5-s1"), EX("t7l5-s2"), EX("t7l5-s3"),
        TIP("*I'm afraid…* aqui não é medo: é um jeito educado de dar uma notícia ruim (= infelizmente)."),
    ], practice=["e1", "e2", "e6"]),
    G("g-passar-recado", "Passando o recado", 7, [
        T("Para passar um recado, junte tudo o que você viu no Tópico:\n\n"
          "- o que a pessoa **disse** → *He said he would be late.* (T7-l1)\n- o que ela **pediu** → *He asked you to get back to him.* (T7-l4)\n"
          "- o que ela **perguntou** → *She asked if you were free tonight.* (T7-l3)\n\n"
          "Num bilhete escrito, o estilo é curto: *Rafa called. Will be late. Please call him.*"),
        EX("t7l5-s5"), EX("t7l5-s6"), EX("t7l5-s16"), EX("t7l5-s12"),
        WARN("✗ *He said me to call him.* → ✓ *He asked you to call him.*\n\n✗ *He said he will be late.* (contando depois) → ✓ *He said he would be late.*"),
    ], practice=["e3", "e4", "e5", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Você atende o telefone no trabalho. O que diz?", "Escolha a frase certa.",
       ["Good afternoon. Emma speaking.", "Good afternoon. I am Emma talking.", "Good afternoon. Here speaks Emma."], 0, "Ao atender: *Emma speaking*."),
    MC("e2", "grammar", "A Bia não pode atender. O que você oferece?", "I'm afraid she's unavailable right now. ___",
       ["Can I take a message?", "Can I leave a message?", "Can you take a message?"], 0, "Quem atende oferece *take a message*."),
    MC("e3", "grammar", "O Rafa disse: \"I'll be late.\" Como você passa o recado?", "Rafa called. He said he ___ late.", ["would be", "will be", "is"], 0, "*Will* vira *would*."),
    MC("e4", "grammar", "O Rafa pediu: \"Please get back to me.\" Como você passa o recado?", "He asked you ___ back to him.", ["to get", "get", "getting"], 0,
       "*asked* + pessoa + *to*."),
    FB("e5", "grammar", "Ele disse: \"It isn't urgent.\" Complete.", "He said it [[1]] urgent.", [["wasn't", "was not"]], "*Isn't* vira *wasn't*."),
    MC("e6", "vocabulary", "O que significa *I'm afraid* nesta frase?", "I'm afraid she's unavailable right now.", ["infelizmente", "estou com medo", "acho que"], 0,
       "*I'm afraid* = infelizmente (educado)."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "I left a message on her ___.", ["voicemail", "extension", "caller"], 0, "*Voicemail* = caixa postal."),
    MC("e8", "vocabulary", "O que significa *get back to you*?", "I'll get back to you tomorrow.", ["te dou um retorno", "volto para casa", "devolvo para você"], 0,
       "*Get back to someone* = dar retorno."),
    ORD("e9", "Monte a frase: \"Ele pediu para você dar um retorno a ele.\"", sentence="t7l5-s6", distractors=["said"]),
    LS("e10", "Qual frase você ouviu?", "t7l5-s8", "choose_text",
       ["Please leave a message after the beep.", "Please leave a message before the beep.", "Please take a message after the beep."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l5-s14", "choose_translation",
       ["Ela está fora do escritório até segunda.", "Ela saiu do escritório na segunda.", "Ela trabalha no escritório até segunda."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l5-s13", "dictation", accept=["Could you spell your last name, please?"], use=P),
]

LESSON = lesson(
    "intermediario-t7-l5", TOPIC, "Recados",
    "Frases do telefone no B1 (speaking, I'm afraid, take/leave a message), anotar e passar recados juntando say, tell e ask, e o vocabulário de escritório e caixa postal.",
    ["Atender e fazer ligações com as frases certas", "Anotar e deixar recados",
     "Passar um recado com said, told e asked", "Entender mensagens de caixa postal"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
