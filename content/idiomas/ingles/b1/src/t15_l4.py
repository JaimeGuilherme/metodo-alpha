from alpha import *

TOPIC = "intermediario-t15"
LEX = []

SENTENCES = [
    S("t15l4-s1", "In this photo, I can see a family in a kitchen.", "Nesta foto, eu vejo uma família numa cozinha.", highlight=["In this photo, I can see"]),
    S("t15l4-s2", "In the foreground, there's a kid who is cutting vegetables.", "Em primeiro plano, tem uma criança que está cortando legumes.", highlight=["In the foreground"]),
    S("t15l4-s3", "In the background, I can see a window.", "Ao fundo, eu vejo uma janela.", highlight=["In the background"]),
    S("t15l4-s4", "They seem happy.", "Eles parecem felizes.", highlight=["seem"]),
    S("t15l4-s5", "It looks like a special day, maybe a birthday.", "Parece um dia especial, talvez um aniversário.", highlight=["It looks like"]),
    S("t15l4-s6", "Well, let me think.", "Bom, deixa eu pensar.", highlight=["Well", "let me think"]),
    S("t15l4-s7", "I don't know the word, but it's a kind of pan.", "Eu não sei a palavra, mas é um tipo de panela.", highlight=["a kind of"]),
    S("t15l4-s8", "Pardon? Could you repeat the question, please?", "Perdão? Você pode repetir a pergunta, por favor?"),
    S("t15l4-s9", "It depends on the person.", "Depende da pessoa.", highlight=["depends on"]),
    S("t15l4-s10", "What do you think?", "O que você acha?"),
    S("t15l4-s11", "My partner and I agree that a small party is better.", "Eu e o meu parceiro concordamos que uma festa pequena é melhor."),
    S("t15l4-s12", "That's an interesting idea, but I'm not sure.", "É uma ideia interessante, mas não tenho certeza."),
    S("t15l4-s13", "Don't stop talking. If you forget a word, explain it.", "Não pare de falar. Se esquecer uma palavra, explique."),
    S("t15l4-s14", "The woman on the right is probably the mother.", "A mulher à direita provavelmente é a mãe."),
    S("t15l4-s15", "Let's decide together.", "Vamos decidir juntos."),
    S("t15l4-s16", "Do you agree with me?", "Você concorda comigo?"),
]

SITUATIONS = [
    SIT("t15l4-d1", "Descrevendo uma foto",
        "Sexta-feira, 8 de dezembro. A Emma faz o papel de examinadora e mostra uma foto para a Bia descrever, como na Parte 2 de Speaking.",
        [
            L("t15l4-d1-1", "emma", "OK, Bia. Here's your photo. Please tell me what you can see.", "Bom, Bia. Aqui está a sua foto. Por favor, me diga o que você vê."),
            L("t15l4-d1-2", "bia", "In this photo, I can see a family in a kitchen. In the foreground, there's a kid who is cutting vegetables.", "Nesta foto, eu vejo uma família numa cozinha. Em primeiro plano, tem uma criança que está cortando legumes."),
            L("t15l4-d1-3", "bia", "The woman on the right is probably the mother. She's holding… I don't know the word, but it's a kind of pan.", "A mulher à direita provavelmente é a mãe. Ela está segurando… Eu não sei a palavra, mas é um tipo de panela."),
            L("t15l4-d1-4", "bia", "In the background, I can see a window, and it's snowing outside. They seem happy. It looks like a special day, maybe a birthday.", "Ao fundo, eu vejo uma janela, e está nevando lá fora. Eles parecem felizes. Parece um dia especial, talvez um aniversário."),
            L("t15l4-d1-5", "emma", "Perfect! You didn't stop talking, and you explained the word you forgot.", "Perfeito! Você não parou de falar e explicou a palavra que esqueceu."),
            L("t15l4-d1-6", "bia", "That's the strategy. Don't stop talking. If you forget a word, explain it.", "Essa é a estratégia. Não pare de falar. Se esquecer uma palavra, explique."),
        ], 3),
    SIT("t15l4-d2", "Discutindo com o parceiro",
        "No mesmo dia. Agora a Bia e o Rafa treinam a Parte 4: discutir um tema juntos. A Emma faz a pergunta.",
        [
            L("t15l4-d2-1", "emma", "Now, talk together. Is it better to have a big party or a small party for a birthday?", "Agora, conversem juntos. É melhor dar uma festa grande ou pequena num aniversário?"),
            L("t15l4-d2-2", "rafa", "Pardon? Could you repeat the question, please?", "Perdão? Você pode repetir a pergunta, por favor?"),
            L("t15l4-d2-3", "emma", "Sure. A big party or a small party for a birthday?", "Claro. Uma festa grande ou pequena num aniversário?"),
            L("t15l4-d2-4", "rafa", "Well, let me think. In my opinion, a big party is more fun. What do you think?", "Bom, deixa eu pensar. Na minha opinião, uma festa grande é mais divertida. O que você acha?"),
            L("t15l4-d2-5", "bia", "That's an interesting idea, but I'm not sure. It depends on the person. With a small party, you can talk to everybody.", "É uma ideia interessante, mas não tenho certeza. Depende da pessoa. Numa festa pequena, você consegue conversar com todo mundo."),
            L("t15l4-d2-6", "rafa", "That's a good point. Do you agree with me that friends are the most important thing?", "É um bom argumento. Você concorda comigo que os amigos são o mais importante?"),
            L("t15l4-d2-7", "bia", "Totally. Let's decide together. My partner and I agree that a small party is better!", "Totalmente. Vamos decidir juntos. Eu e o meu parceiro concordamos que uma festa pequena é melhor!"),
            L("t15l4-d2-8", "rafa", "Wait, I didn't agree! But OK, my party on Tuesday will be small.", "Espera, eu não concordei! Mas tá, a minha festa na terça vai ser pequena."),
        ], 3),
]

VOCAB = [
    V("v3-in-the-foreground", "in the foreground", "em primeiro plano", "expressão", "ɪn ðə ˈfɔːrɡraʊnd", "t15l4-s2"),
    V("v3-in-the-background", "in the background", "ao fundo, no fundo", "expressão", "ɪn ðə ˈbækɡraʊnd", "t15l4-s3"),
    V("v3-seem", "seem", "parecer", "verbo", "siːm", "t15l4-s4", note="*seem* + adjetivo: *They seem happy.*"),
    V("v3-let-me-think", "let me think", "deixa eu pensar", "expressão", "ˌlet mi ˈθɪŋk", "t15l4-s6"),
    V("v3-a-kind-of", "a kind of", "um tipo de", "expressão", "ə ˈkaɪnd əv", "t15l4-s7"),
    V("v3-pardon", "pardon", "perdão? (não entendi)", "interjeição", "ˈpɑːrdən", "t15l4-s8"),
    V("v3-repeat", "repeat", "repetir", "verbo", "rɪˈpiːt", "t15l4-s8"),
    V("v3-explain", "explain", "explicar", "verbo", "ɪkˈspleɪn", "t15l4-s13", note="✗ *explain me* → ✓ *explain to me*."),
    V("v3-strategy", "strategy", "estratégia", "substantivo", "ˈstrætədʒi", "t15l4-d1-6"),
    V("v3-partner", "partner", "parceiro, parceira (de dupla)", "substantivo", "ˈpɑːrtnɚ", "t15l4-s11"),
]

GRAMMAR = [
    G("g-speaking-p2", "Speaking, Parte 2: descrever uma foto", 9, [
        T("Na Parte 2, você fala **cerca de um minuto** sobre uma foto. Siga um roteiro:\n\n"
          "1. **Visão geral:** *In this photo, I can see…*\n"
          "2. **Lugares:** *In the foreground,… / In the background,… / On the right,…*\n"
          "3. **Ações:** present continuous (*a boy who is cutting vegetables*)\n"
          "4. **Dedução:** *They seem happy. / It looks like a special day. / She's probably the mother.*\n"
          "5. **Palavra esquecida:** explique (*it's a kind of pan*) e continue."),
        EX("t15l4-s1"), EX("t15l4-s2"), EX("t15l4-s3"), EX("t15l4-s4"), EX("t15l4-s5"), EX("t15l4-s7"),
        WARN("✗ *In this photo, I see a kid cuts vegetables.* → ✓ *I can see a kid who is cutting vegetables.*\n\n✗ *They seem to happy.* → ✓ *They seem happy.*\n\n✗ Ficar em silêncio procurando uma palavra → explique com *a kind of…* e siga."),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-speaking-p4", "Speaking, Parte 4: discutir e preencher pausas", 6, [
        T("Na Parte 4, você conversa com o **parceiro** sobre um tema. O examinador quer ver **interação**: dê opinião, pergunte a opinião do outro, concorde ou discorde.\n\n"
          "**Preenchedores** para ganhar tempo sem silêncio: *Well,… / Let me think. / That's an interesting idea.*\n\n"
          "**Não entendeu?** *Pardon? Could you repeat the question, please?* (pedir para repetir não tira nota)."),
        EX("t15l4-s6"), EX("t15l4-s8"), EX("t15l4-s9"), EX("t15l4-s10"), EX("t15l4-s16"),
        CULT("No B1 Preliminary, o Speaking é feito em dupla, com dois examinadores: um conversa com vocês, o outro só avalia. Os candidatos que mais pontuam são os que escutam o parceiro e respondem ao que ele disse, não os que falam mais."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Como começar a descrição de uma foto?", "Escolha a opção certa.", ["In this photo, I can see a family.", "This photo is see a family.", "In this photo, I am seeing family."], 0, "*In this photo, I can see…*"),
    MC("e2", "grammar", "Complete a frase.", "In the foreground, there's a kid who ___ vegetables.", ["is cutting", "cut", "cuts now"], 0, "Ação na foto: *present continuous*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["They seem happy.", "They seem to happy.", "They are seem happy."], 0, "*seem* + adjetivo."),
    FB("e4", "grammar", "Complete: \"Depende da pessoa.\"", "It depends [[1]] the person.", [["on"]], "*Depend on* (não *of*)."),
    MC("e5", "grammar", "Você esqueceu a palavra *ladle* (concha). O que dizer?", "Escolha a melhor estratégia.", ["It's a kind of big spoon.", "I don't know. Next question.", "…"], 0, "Explique com *a kind of…*"),
    MC("e6", "vocabulary", "O que significa *in the background*?", "In the background, I can see a window.", ["ao fundo", "em primeiro plano", "à esquerda"], 0, "*In the background* = ao fundo."),
    MC("e7", "vocabulary", "Você não entendeu a pergunta. O que dizer?", "Escolha a opção certa.", ["Pardon? Could you repeat the question, please?", "What? Again!", "I don't understand English."], 0, "*Pardon? Could you repeat…?*"),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Well, let me ___.", ["think", "seem", "repeat"], 0, "*Let me think* = deixa eu pensar."),
    ORD("e9", "Monte a frase: \"Bom, deixa eu pensar.\"", sentence="t15l4-s6", distractors=["make"]),
    LS("e10", "Qual frase você ouviu?", "t15l4-s14", "choose_text",
       ["The woman on the right is probably the mother.", "The woman on the left is probably the mother.", "The woman on the right is the teacher."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t15l4-s5", "choose_translation",
       ["Parece um dia especial, talvez um aniversário.", "É um dia normal, sem festa.", "Parece um aniversário, com certeza."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t15l4-s15", "dictation", accept=["Let's decide together.", "Let us decide together."], use=P),
]

LESSON = lesson(
    "intermediario-t15-l4", TOPIC, "Estratégias de Speaking",
    "Estratégias para o Speaking do B1 Preliminary: descrever uma foto (Parte 2), discutir com o parceiro (Parte 4) e preencher pausas com Well e Let me think.",
    ["Descrever uma foto com um roteiro", "Explicar uma palavra esquecida e continuar",
     "Interagir com o parceiro numa discussão", "Pedir para repetir e ganhar tempo"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
