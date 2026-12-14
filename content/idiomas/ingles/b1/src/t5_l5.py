from alpha import *

TOPIC = "intermediario-t5"
LEX = ["stolen", "million"]

SENTENCES = [
    S("t5l5-s1", "A painting was stolen from a museum last night.", "Um quadro foi roubado de um museu ontem à noite.", highlight=["was stolen"]),
    S("t5l5-s2", "The thief was arrested two hours later.", "O ladrão foi preso duas horas depois.", highlight=["was arrested"]),
    S("t5l5-s3", "The police found the painting in a car.", "A polícia encontrou o quadro num carro."),
    S("t5l5-s4", "The phone was invented by Alexander Graham Bell.", "O telefone foi inventado por Alexander Graham Bell."),
    S("t5l5-s5", "Alexander Graham Bell invented the phone.", "Alexander Graham Bell inventou o telefone."),
    S("t5l5-s6", "Gold was discovered in California in 1848.", "Foi descoberto ouro na Califórnia em 1848.", tts="Gold was discovered in California in eighteen forty-eight."),
    S("t5l5-s7", "Two people were injured in the accident.", "Duas pessoas ficaram feridas no acidente.", literal="Duas pessoas foram feridas no acidente."),
    S("t5l5-s8", "A cat was rescued from a tree in Pilsen.", "Um gato foi resgatado de uma árvore em Pilsen."),
    S("t5l5-s9", "Did you read the article about the museum?", "Você leu a reportagem sobre o museu?"),
    S("t5l5-s10", "The headline says \"Thief Arrested in Two Hours\".", "A manchete diz \"Ladrão preso em duas horas\"."),
    S("t5l5-s11", "Which invention changed the world the most?", "Que invenção mais mudou o mundo?"),
    S("t5l5-s12", "She was a scientist, not an inventor.", "Ela era cientista, não inventora."),
    S("t5l5-s13", "Somebody stole my bike!", "Alguém roubou a minha bicicleta!"),
    S("t5l5-s14", "My bike was stolen!", "Roubaram a minha bicicleta!", literal="A minha bicicleta foi roubada!"),
    S("t5l5-s15", "The painting is worth two million dollars.", "O quadro vale dois milhões de dólares."),
    S("t5l5-s17", "The crime happened at night.", "O crime aconteceu à noite."),
    S("t5l5-s18", "Rafa loves science and inventions.", "O Rafa adora ciência e invenções."),
    S("t5l5-s16", "Firefighters rescued three people from the building.", "Os bombeiros resgataram três pessoas do prédio."),
]

SITUATIONS = [
    SIT("t5l5-d1", "A notícia do dia",
        "Sexta-feira, 7 de abril. No intervalo do trabalho, a Emma lê uma notícia no celular para a Bia.",
        [
            L("t5l5-d1-1", "emma", "Did you see the news? A painting was stolen from a museum last night!", "Você viu a notícia? Um quadro foi roubado de um museu ontem à noite!"),
            L("t5l5-d1-2", "bia", "Here in Chicago? Which museum?", "Aqui em Chicago? Qual museu?"),
            L("t5l5-d1-3", "emma", "A small one near the river. The painting is worth two million dollars.", "Um pequeno, perto do rio. O quadro vale dois milhões de dólares."),
            L("t5l5-d1-4", "bia", "Wow. Do they know who stole it?", "Nossa. Eles sabem quem roubou?"),
            L("t5l5-d1-5", "emma", "Yes! The thief was arrested two hours later.", "Sabem! O ladrão foi preso duas horas depois."),
            L("t5l5-d1-6", "bia", "Only two hours? How?", "Só duas horas? Como?"),
            L("t5l5-d1-7", "emma", "The police found the painting in his car. He parked in front of the museum!", "A polícia encontrou o quadro no carro dele. Ele estacionou na frente do museu!"),
            L("t5l5-d1-8", "bia", "That's not a very smart thief.", "Não é um ladrão muito esperto."),
            L("t5l5-d1-9", "emma", "Look at the headline: \"Thief Arrested in Two Hours\".", "Olha a manchete: \"Ladrão preso em duas horas\"."),
        ], 3),
    SIT("t5l5-d2", "Noite de perguntas",
        "Quinta-feira, 6 de abril. O Tom e o Rafa jogam um quiz num bar de Pilsen.",
        [
            L("t5l5-d2-1", "tom", "Next question: \"Who was the phone invented by?\"", "Próxima pergunta: \"Quem inventou o telefone?\""),
            L("t5l5-d2-2", "rafa", "Easy. Alexander Graham Bell invented the phone.", "Fácil. Alexander Graham Bell inventou o telefone."),
            L("t5l5-d2-3", "tom", "Good. \"When was gold discovered in California?\"", "Boa. \"Quando foi descoberto ouro na Califórnia?\""),
            L("t5l5-d2-4", "rafa", "I think it was discovered in 1848.", "Eu acho que foi descoberto em 1848.", tts="I think it was discovered in eighteen forty-eight."),
            L("t5l5-d2-5", "tom", "Right again! You're good at this.", "Certo de novo! Você é bom nisso."),
            L("t5l5-d2-6", "rafa", "I read a lot of articles about inventions.", "Eu leio muitas reportagens sobre invenções."),
            L("t5l5-d2-7", "tom", "Last one: \"Which invention changed the world the most?\"", "Última: \"Que invenção mais mudou o mundo?\""),
            L("t5l5-d2-8", "rafa", "That's not a question for a game. That's a question for a long dinner!", "Isso não é pergunta de jogo. É pergunta para um jantar longo!"),
        ], 3),
]

VOCAB = [
    V("v3-crime", "crime", "crime", "substantivo", "kraɪm", "t5l5-s17"),
    V("v3-science", "science", "ciência", "substantivo", "ˈsaɪəns", "t5l5-s18", note="Quem trabalha com ciência: *scientist*."),
    V("v3-arrest", "arrest", "prender (a polícia)", "verbo", "əˈrest", "t5l5-s2"),
    V("v3-rescue", "rescue", "resgatar, salvar", "verbo", "ˈreskjuː", "t5l5-s16"),
    V("v3-injured", "injured", "ferido (num acidente)", "adjetivo", "ˈɪndʒɚd", "t5l5-s7", note="*Hurt* (A2) é mais informal; *injured* é o das notícias."),
    V("v3-discover", "discover", "descobrir", "verbo", "dɪˈskʌvɚ", "t5l5-s6", note="Descobrir algo que já existia. Criar algo novo é *invent* (T5-l2)."),
    V("v3-invention", "invention", "invenção", "substantivo", "ɪnˈvenʃən", "t5l5-s11"),
    V("v3-inventor", "inventor", "inventor", "substantivo", "ɪnˈventɚ", "t5l5-s12"),
    V("v3-scientist", "scientist", "cientista", "substantivo", "ˈsaɪəntɪst", "t5l5-s12"),
    V("v3-article", "article", "artigo, reportagem", "substantivo", "ˈɑːrtɪkəl", "t5l5-s9"),
    V("v3-worth", "worth", "que vale (um valor)", "adjetivo", "wɝːθ", "t5l5-s15", note="*It's worth two million dollars* = vale dois milhões de dólares."),
    V("v3-gold", "gold", "ouro", "substantivo", "ɡoʊld", "t5l5-s6"),
]

GRAMMAR = [
    G("g-ativa-passiva", "Ativa ou passiva?", 7, [
        T("As duas frases dizem a mesma coisa, mas o **foco** muda:\n\n"
          "- ativa: *Alexander Graham Bell invented the phone.* → o foco é **quem** inventou\n"
          "- passiva: *The phone was invented by Alexander Graham Bell.* → o foco é **o que** foi inventado\n\n"
          "Use a **passiva** quando quem faz é desconhecido, óbvio ou sem importância (*My bike was stolen!*, *The thief was arrested.* — pela polícia, claro)."),
        TB(["Ativa", "Passiva"],
           [["Somebody stole my bike!", "My bike was stolen!"],
            ["The police arrested the thief.", "The thief was arrested."],
            ["Firefighters rescued three people.", "Three people were rescued."]]),
        T("Particípio irregular: *steal → stolen*. E atenção: *two million dollars* (sem *s* depois do número). Em notícias, a passiva aparece o tempo todo: *Two people were injured*, *A cat was rescued*."),
        EX("t5l5-s1"), EX("t5l5-s2"), EX("t5l5-s4"), EX("t5l5-s5"),
        WARN("✗ *My bike was stole.* → ✓ *My bike was stolen.*\n\n✗ *Somebody robbed my bike.* → ✓ *Somebody stole my bike.* (*rob* é para pessoas e lugares)"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-noticia-curta", "Lendo uma notícia curta", 5, [
        T("Notícias em inglês têm um estilo próprio:\n\n"
          "- **manchete** sem *was/were* e sem artigo: *Thief Arrested in Two Hours* = *A thief was arrested in two hours.*\n"
          "- **primeira frase** com o fato principal, quase sempre na passiva: *A painting was stolen from a museum last night.*\n"
          "- depois, os detalhes: quem, onde, como."),
        EX("t5l5-s10"), EX("t5l5-s7"), EX("t5l5-s8"),
        TIP("Na Reading do B1 Preliminary, notícias curtas aparecem nas Partes 3 e 5. Ao ler uma manchete, complete mentalmente com *was/were*."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a notícia.", "A painting ___ from a museum last night.", ["was stolen", "stole", "was stole"], 0, "Passiva: *was* + *stolen*."),
    MC("e2", "grammar", "Qual frase tem o foco em quem fez?", "Escolha a frase na voz ativa.",
       ["Alexander Graham Bell invented the phone.", "The phone was invented by Alexander Graham Bell.", "The phone was invented."], 0, "Na ativa, quem fez vem primeiro."),
    FB("e3", "grammar", "Complete: \"O ladrão foi preso duas horas depois.\"", "The thief was [[1]] two hours later.", [["arrested"]], "*was* + particípio de *arrest*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Somebody stole my bike!", "Somebody robbed my bike!", "My bike was steal!"], 0, "Rouba-se a coisa com *steal*."),
    MC("e5", "reading", "A manchete diz \"Thief Arrested in Two Hours\". O que aconteceu?", "Thief Arrested in Two Hours",
       ["A thief was arrested two hours after the crime.", "A thief stole something for two hours.", "The police looked for the thief for two days."], 0, "Manchete: *Thief (was) arrested…*"),
    MC("e6", "vocabulary", "Complete com a palavra certa.", "Two people were ___ in the accident.", ["injured", "stolen", "discovered"], 0, "*Injured* = ferido."),
    MC("e7", "vocabulary", "O que significa *headline*?", "The headline says \"Thief Arrested in Two Hours\".", ["manchete", "reportagem", "jornal"], 0, "*Headline* = manchete."),
    MC("e8", "vocabulary", "Complete a frase.", "Gold was ___ in California in 1848.", ["discovered", "invented", "arrested"], 0, "O ouro já existia lá: *discover*."),
    ORD("e9", "Monte a frase: \"O ladrão foi preso duas horas depois.\"", sentence="t5l5-s2", distractors=["by"]),
    LS("e10", "Qual frase você ouviu?", "t5l5-s8", "choose_text",
       ["A cat was rescued from a tree in Pilsen.", "A cat rescued a tree in Pilsen.", "A cat was found in a tree in Pilsen."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t5l5-s14", "choose_translation",
       ["Roubaram a minha bicicleta!", "Eu roubei uma bicicleta!", "Acharam a minha bicicleta!"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l5-s9", "dictation", accept=["Did you read the article about the museum?"], use=P),
]

LESSON = lesson(
    "intermediario-t5-l5", TOPIC, "Ativa ou passiva?",
    "Escolher entre a voz ativa e a passiva pelo foco da frase, ler notícias curtas e manchetes, e o vocabulário de invenções, descobertas e crimes leves.",
    ["Escolher entre ativa e passiva pelo foco", "Ler manchetes e notícias curtas",
     "Falar de invenções e descobertas", "Usar steal × rob corretamente"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
