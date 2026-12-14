from alpha import *

TOPIC = "intermediario-t15"
LEX = []

SENTENCES = [
    S("t15l5-s1", "I used to live in Brazil.", "Eu morava no Brasil.", highlight=["used to"]),
    S("t15l5-s2", "I've worked here for two years.", "Trabalho aqui há dois anos.", highlight=["I've worked", "for"]),
    S("t15l5-s3", "When I arrived, the train had already left.", "Quando cheguei, o trem já tinha saído.", highlight=["had already left"]),
    S("t15l5-s4", "I want you to come to my party.", "Quero que você venha à minha festa.", highlight=["want you to"]),
    S("t15l5-s5", "Can you tell me where the station is?", "Você pode me dizer onde fica a estação?", highlight=["where the station is"]),
    S("t15l5-s6", "I'm looking forward to seeing you.", "Estou ansioso para te ver.", highlight=["looking forward to seeing"]),
    S("t15l5-s7", "The man who lives next door is a doctor.", "O homem que mora ao lado é médico.", highlight=["who"]),
    S("t15l5-s8", "If I had more money, I would travel.", "Se eu tivesse mais dinheiro, viajaria.", highlight=["If I had"]),
    S("t15l5-s9", "He told me that he was tired.", "Ele me disse que estava cansado.", highlight=["told me"]),
    S("t15l5-s10", "She asked me where I lived.", "Ela me perguntou onde eu morava.", highlight=["where I lived"]),
    S("t15l5-s11", "Would you mind waiting a minute?", "Você se importa de esperar um minuto?", highlight=["mind waiting"]),
    S("t15l5-s12", "Could you explain it to me?", "Você pode me explicar?", highlight=["explain it to me"]),
    S("t15l5-s13", "Avoid these common mistakes.", "Evite estes erros comuns."),
    S("t15l5-s14", "This is a typical trap for Brazilians.", "Esta é uma armadilha típica para brasileiros."),
    S("t15l5-s15", "Can you spot the mistake?", "Você consegue achar o erro?"),
    S("t15l5-s16", "Even native speakers make mistakes.", "Até os falantes nativos cometem erros."),
]

SITUATIONS = [
    SIT("t15l5-d1", "O quiz da Linda",
        "Domingo, 10 de dezembro. A Linda fez um quiz com os erros que o Rafa cometia no começo do ano. Ele quer provar que aprendeu.",
        [
            L("t15l5-d1-1", "linda", "OK, Rafa. These are your typical mistakes from January. Can you spot the mistake and say it correctly?", "Bom, Rafa. Estes são os seus erros típicos de janeiro. Você consegue achar o erro e dizer do jeito certo?"),
            L("t15l5-d1-2", "rafa", "Easy. First one: I used to live in Brazil. Not \"use\". It's \"used\".", "Fácil. Primeiro: I used to live in Brazil. Não \"use\". É \"used\"."),
            L("t15l5-d1-3", "linda", "Good. And how long have you worked at your new job?", "Boa. E há quanto tempo você trabalha no emprego novo?"),
            L("t15l5-d1-4", "rafa", "I've worked there for nine months. Present perfect with \"for\".", "Trabalho lá há nove meses. Present perfect com \"for\"."),
            L("t15l5-d1-5", "linda", "Great. Now, what did Tom say about the party?", "Ótimo. Agora, o que o Tom disse sobre a festa?"),
            L("t15l5-d1-6", "rafa", "He told me that he was tired, but he's coming. With a person, it's \"told me\". I know!", "Ele me disse que estava cansado, mas vem. Com pessoa, é \"told me\". Eu sei!"),
            L("t15l5-d1-7", "linda", "You're a different student now. Even native speakers make mistakes, you know. Mine is spelling!", "Você é outro aluno agora. Até os falantes nativos cometem erros, sabia? O meu é ortografia!"),
        ], 3),
    SIT("t15l5-d2", "Armadilhas na festa",
        "Segunda-feira, 11 de dezembro. O Sam e a Bia preparam a festa do Rafa e brincam de achar armadilhas.",
        [
            L("t15l5-d2-1", "sam", "Bia, I want you to help me with the decorations. Would you mind waiting a minute? I need to find the tape.", "Bia, quero que você me ajude com a decoração. Você se importa de esperar um minuto? Preciso achar a fita."),
            L("t15l5-d2-2", "bia", "No problem. Sam, you said \"I want you to help me\". Perfect. That's a typical trap for Brazilians.", "Sem problema. Sam, você disse \"I want you to help me\". Perfeito. Essa é uma armadilha típica para brasileiros."),
            L("t15l5-d2-3", "sam", "Really? Could you explain it to me?", "É mesmo? Você pode me explicar?"),
            L("t15l5-d2-4", "bia", "Portuguese is different here. In English, you need the person and \"to\" after \"want\".", "O português usa outra estrutura (\"quero que você…\"). Em inglês, você precisa da pessoa e de \"to\" depois de \"want\"."),
            L("t15l5-d2-5", "sam", "Interesting. In Spanish, it's the same as Portuguese. OK, last one: I'm looking forward to seeing everybody tomorrow!", "Interessante. Em espanhol, é igual ao português. Bom, última: I'm looking forward to seeing everybody tomorrow!"),
            L("t15l5-d2-6", "bia", "\"To seeing\". Perfect again! Avoid these common mistakes, and the exam will be easy.", "\"To seeing\", com -ing. Perfeito de novo! Evite estes erros comuns, e a prova vai ser fácil."),
        ], 3),
]

VOCAB = [
    V("v3-common", "common", "comum", "adjetivo", "ˈkɑːmən", "t15l5-s13", note="*a common mistake* = um erro comum."),
    V("v3-avoid", "avoid", "evitar", "verbo", "əˈvɔɪd", "t15l5-s13", note="*avoid* + -ing: *Avoid making this mistake.*"),
    V("v3-typical", "typical", "típico", "adjetivo", "ˈtɪpɪkəl", "t15l5-s14"),
    V("v3-trap", "trap", "armadilha", "substantivo", "træp", "t15l5-s14"),
    V("v3-spot", "spot", "notar, achar (um detalhe)", "verbo", "spɑːt", "t15l5-s15"),
    V("v3-native-speaker", "native speaker", "falante nativo", "substantivo", "ˌneɪtɪv ˈspiːkɚ", "t15l5-s16"),
]

GRAMMAR = [
    G("g-armadilhas-b1", "As armadilhas do B1 para brasileiros", 12, [
        T("Estes são os erros que mais aparecem em brasileiros no B1. Todos foram vistos no Nível: aqui estão juntos, para revisar antes da prova."),
        TB(["Tema", "Errado", "Certo"],
           [["used to", "I use to live in Brazil.", "I used to live in Brazil."],
            ["present perfect", "I work here since two years.", "I've worked here for two years."],
            ["past perfect", "When I arrived, the train left.", "When I arrived, the train had already left."],
            ["want + pessoa", "I want that you come.", "I want you to come."],
            ["pergunta indireta", "Can you tell me where is the station?", "Can you tell me where the station is?"],
            ["look forward to", "I'm looking forward to see you.", "I'm looking forward to seeing you."],
            ["relativas", "The man which lives next door…", "The man who lives next door…"],
            ["2º condicional", "If I would have more money…", "If I had more money, I would…"],
            ["say / tell", "He said me that…", "He told me that…"],
            ["discurso indireto", "She asked me where did I live.", "She asked me where I lived."],
            ["would you mind", "Would you mind to wait?", "Would you mind waiting?"],
            ["explain", "Could you explain me?", "Could you explain it to me?"]]),
        EX("t15l5-s1"), EX("t15l5-s2"), EX("t15l5-s3"), EX("t15l5-s4"), EX("t15l5-s5"), EX("t15l5-s6"),
        EX("t15l5-s7"), EX("t15l5-s8"), EX("t15l5-s9"), EX("t15l5-s10"), EX("t15l5-s11"), EX("t15l5-s12"),
        WARN("Outras armadilhas do Nível: ✗ *during two hours* → ✓ *for two hours*; ✗ *discuss about* → ✓ *discuss*; ✗ *married with* → ✓ *married to*; "
             "✗ *Although…, but…* → ✓ *Although…,…*; ✗ *In my opinion, I think* → escolha um; ✗ *depend of* → ✓ *depend on*."),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-achar-erros", "Como achar os seus erros", 3, [
        T("Na hora de revisar um texto, procure **um tipo de erro por vez**: primeiro os verbos (tempo certo?), depois as preposições (*for/since, on/of*), depois a ordem das palavras nas perguntas indiretas."),
        EX("t15l5-s13"), EX("t15l5-s15"), EX("t15l5-s16"),
        CULT("Muitos professores de inglês sugerem um *error log*: um caderno com os seus erros mais comuns e a forma certa ao lado. Reler a lista uma vez por semana ajuda a não repetir as mesmas armadilhas."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["I've worked here for two years.", "I work here since two years.", "I'm working here for two years."], 0, "*Present perfect* + *for*."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["Can you tell me where the station is?", "Can you tell me where is the station?", "Can you tell me where does the station is?"], 0, "Pergunta indireta: ordem de afirmação."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["I want you to come to my party.", "I want that you come to my party.", "I want you come to my party."], 0, "*want* + pessoa + *to*."),
    FB("e4", "grammar", "Complete: \"Estou ansioso para te ver.\"", "I'm looking forward to [[1]] you.", [["seeing"]], "*look forward to* + -ing."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["She asked me where I lived.", "She asked me where did I live.", "She asked to me where I lived."], 0, "Discurso indireto: sem *did*."),
    MC("e6", "vocabulary", "O que significa *spot*?", "Can you spot the mistake?", ["achar, notar", "corrigir", "apagar"], 0, "*Spot* = notar."),
    MC("e7", "vocabulary", "O que significa *avoid*?", "Avoid these common mistakes.", ["evitar", "estudar", "repetir"], 0, "*Avoid* = evitar."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "This is a typical ___ for Brazilians.", ["trap", "spot", "common"], 0, "*Trap* = armadilha."),
    ORD("e9", "Monte a frase: \"Você pode me explicar?\"", sentence="t15l5-s12", distractors=["me"]),
    LS("e10", "Qual frase você ouviu?", "t15l5-s11", "choose_text",
       ["Would you mind waiting a minute?", "Would you like waiting a minute?", "Would you mind to wait a minute?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t15l5-s16", "choose_translation",
       ["Até os falantes nativos cometem erros.", "Os falantes nativos nunca erram.", "Só os alunos cometem erros."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t15l5-s8", "dictation", accept=["If I had more money, I would travel.", "If I had more money, I'd travel."], use=P),
]

LESSON = lesson(
    "intermediario-t15-l5", TOPIC, "Armadilhas do B1",
    "Revisão dos erros de brasileiro mais comuns do Nível (used to, for/since, past perfect, want + to, perguntas indiretas, say/tell e mais), com estratégia para achar os próprios erros.",
    ["Reconhecer as armadilhas do B1 para brasileiros", "Corrigir os erros mais comuns do Nível",
     "Revisar um texto procurando um tipo de erro por vez", "Montar o seu próprio caderno de erros"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
