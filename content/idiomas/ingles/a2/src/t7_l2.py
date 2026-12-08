from alpha import *

TOPIC = "pre-intermediario-t7"
# must / mustn't (regra escrita e proibição)
LEX = ["must", "mustn't"]

SENTENCES = [
    S("t7l2-s1", "Turn up the music, please!", "Aumenta a música, por favor!", highlight=["Turn up"]),
    S("t7l2-s2", "You must turn down the music after ten.", "Vocês têm que abaixar a música depois das dez.", highlight=["must turn down"]),
    S("t7l2-s3", "You mustn't smoke in the apartment.", "É proibido fumar no apartamento.", highlight=["mustn't smoke"]),
    S("t7l2-s4", "You can't park here. There's no parking on this street.", "Você não pode estacionar aqui. Nesta rua é proibido estacionar.", highlight=["can't park"]),
    S("t7l2-s5", "You must wear a seat belt.", "Você tem que usar cinto de segurança.", highlight=["must wear"]),
    S("t7l2-s6", "You don't have to come, but you can.", "Você não precisa vir, mas pode.", highlight=["don't have to"]),
    S("t7l2-s7", "You mustn't use this door. It's an emergency exit.", "Você não pode usar esta porta. É uma saída de emergência.", highlight=["mustn't use"]),
    S("t7l2-s8", "Please don't touch the paintings.", "Por favor, não toque nos quadros."),
    S("t7l2-s9", "Visitors must not enter this room.", "Visitantes não podem entrar nesta sala.", highlight=["must not enter"]),
    S("t7l2-s10", "In an emergency, call 911.", "Numa emergência, ligue para o 911.", tts="In an emergency, call nine one one."),
    S("t7l2-s11", "Visitors must be quiet after ten.", "Os visitantes têm que fazer silêncio depois das dez.", highlight=["must be"]),
    S("t7l2-s12", "You mustn't park here, but you don't have to pay on Sundays.", "Aqui é proibido estacionar, mas aos domingos você não precisa pagar.",
      highlight=["mustn't", "don't have to"]),
]

SITUATIONS = [
    SIT("t7l2-d1", "Música alta",
        "Sábado, 19 de junho. A Bia recebe os amigos em casa. Às dez e meia, a Linda, que mora no mesmo prédio, bate na porta.",
        [
            L("t7l2-d1-1", "rafa", "I love this song! Turn up the music, please!", "Eu amo essa música! Aumenta, por favor!"),
            L("t7l2-d1-2", "bia", "Wait, Rafa. Someone is at the door.", "Espera, Rafa. Tem alguém na porta."),
            L("t7l2-d1-3", "linda", "Hi, Bia. I'm sorry, but it's ten thirty. You must turn down the music after ten.", "Oi, Bia. Desculpa, mas são dez e meia. Vocês têm que abaixar a música depois das dez."),
            L("t7l2-d1-4", "bia", "Oh, I'm sorry, Linda! Is that a rule?", "Ah, desculpa, Linda! Isso é regra?"),
            L("t7l2-d1-5", "linda", "Yes. Look at the sign downstairs: \"Visitors must be quiet after ten.\"", "É. Olha a placa lá embaixo: \"Os visitantes têm que fazer silêncio depois das dez.\""),
            L("t7l2-d1-6", "rafa", "OK! I'm turning down the music now.", "Tá! Estou abaixando a música agora.",
              note="O Rafa quase disse *We don't must play loud music* (✗). *Must* não usa *do*: a negativa é **mustn't**."),
            L("t7l2-d1-7", "linda", "Thank you! And please, you mustn't smoke on the balcony.", "Obrigada! E, por favor, é proibido fumar na varanda."),
            L("t7l2-d1-8", "bia", "Nobody smokes here, Linda. No problem!", "Ninguém fuma aqui, Linda. Sem problema!"),
        ], 2),
    SIT("t7l2-d2", "No carro da Emma",
        "No domingo, a Emma leva o Sam ao museu de carro.",
        [
            L("t7l2-d2-1", "emma", "Sam, you must wear a seat belt.", "Sam, você tem que usar o cinto de segurança."),
            L("t7l2-d2-2", "sam", "Sorry! Can I park here?", "Desculpa! Posso estacionar aqui?"),
            L("t7l2-d2-3", "emma", "No, you can't park here. There's no parking on this street.", "Não, aqui não pode. Nesta rua é proibido estacionar."),
            L("t7l2-d2-4", "sam", "And at the museum? Do we have to pay?", "E no museu? A gente tem que pagar?"),
            L("t7l2-d2-5", "emma", "No, we don't have to pay. But we mustn't touch the paintings!", "Não, não precisamos pagar. Mas é proibido tocar nos quadros!",
              note="*Don't have to* = não precisa (é opcional). *Mustn't* = não pode (é proibido). São coisas bem diferentes!"),
        ], 2),
]

VOCAB = [
    V("v2-turn-up", "turn up", "aumentar (o volume)", "phrasal verb", "ˌtɝːn ˈʌp", "t7l2-s1",
      note="Item 36 da trilha. *Turn up the music / the TV.* Também *turn up the heat* (aumentar o aquecimento).", tags=["phrasal-verb"]),
    V("v2-turn-down", "turn down", "abaixar (o volume)", "phrasal verb", "ˌtɝːn ˈdaʊn", "t7l2-s2",
      note="Item 37 da trilha. Contrário de *turn up*. Não confunda com *turn off* (desligar, A1).", tags=["phrasal-verb"]),
    V("v2-smoke", "smoke", "fumar; fumaça", "verbo / substantivo", "smoʊk", "t7l2-s3", note="Placa: *No smoking* = proibido fumar."),
    V("v2-parking", "parking", "estacionamento (o ato de estacionar)", "substantivo", "ˈpɑːrkɪŋ", "t7l2-s4",
      note="Placa: *No parking*. O lugar é *parking lot* (americano). *Park* (verbo) = estacionar."),
    V("v2-enter", "enter", "entrar (formal, em placas)", "verbo", "ˈentər", "t7l2-s9", note="Placa: *Do not enter*. Na fala, *come in* ou *go in*."),
    V("v2-touch", "touch", "tocar, encostar", "verbo", "tʌtʃ", "t7l2-s8", note="Placa de museu: *Please do not touch.*"),
    V("v2-seat-belt", "seat belt", "cinto de segurança", "substantivo", "ˈsiːt belt", "t7l2-s5", note="*Wear a seat belt* / *Put on your seat belt.*"),
    V("v2-emergency", "emergency", "emergência", "substantivo", "ɪˈmɝːdʒənsi", "t7l2-s10", note="Nos EUA, o número de emergência é o 911 (\"nine one one\")."),
    V("v2-exit", "exit", "saída", "substantivo", "ˈeɡzɪt", "t7l2-s7", note="Contrário de *entrance*. *Emergency exit* = saída de emergência."),
]

GRAMMAR = [
    G("g-must", "Must e mustn't: regras e proibições", 7, [
        T("**Must** + verbo na base = tem que (regra forte, muitas vezes escrita: placas, avisos, regulamentos):\n\n"
          "- *You must wear a seat belt.*\n"
          "- *Visitors must be quiet after ten.*\n\n"
          "**Mustn't** (*must not*) = é proibido: *You mustn't smoke in the apartment.*\n\n"
          "Na fala do dia a dia, para proibição, o americano usa muito **can't**: *You can't park here.*\n\n"
          "*Must* é igual para todas as pessoas, não usa *do* e nunca leva *to*."),
        TB(["Forma", "Sentido", "Exemplo"],
           [["must", "tem que (regra)", "You must wear a seat belt."], ["mustn't / can't", "é proibido", "You mustn't smoke here."],
            ["don't have to", "não precisa", "You don't have to pay."]]),
        EX("t7l2-s5"), EX("t7l2-s3"), EX("t7l2-s4"), EX("t7l2-s9"),
        WARN("✗ *You must to wear a seat belt.* → ✓ *You must wear a seat belt.*\n\n✗ *You don't must smoke.* → ✓ *You mustn't smoke.*"),
        TIP("Em *mustn't*, o primeiro *t* é mudo: \"MÂ-sant\" /ˈmʌsənt/."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-mustnt-dont-have", "Mustn't × don't have to", 5, [
        T("Em português, \"não precisa\" e \"não pode\" são diferentes, e em inglês também:\n\n"
          "- **mustn't** = não pode, é proibido: *You mustn't touch the paintings.*\n"
          "- **don't have to** = não precisa, é opcional: *You don't have to come, but you can.*"),
        TB(["Frase", "Sentido"], [["You mustn't pay.", "É proibido pagar."], ["You don't have to pay.", "Você não precisa pagar."]]),
        EX("t7l2-s6"), EX("t7l2-s12"),
        WARN("✗ *You mustn't come to the party.* (quando é opcional) → ✓ *You don't have to come to the party.*"),
        CULT("Muitos prédios de Chicago têm *quiet hours*, em geral das 22h às 8h. Na prova A2 Key, a Parte 1 de leitura traz placas e avisos curtos como *No parking*, *Do not enter* e *Emergency exit*."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a regra.", "You ___ wear a seat belt.", ["must", "must to", "musts"], 0, "*Must* + verbo na base, sem *to*."),
    MC("e2", "grammar", "Complete a proibição.", "You ___ smoke in the apartment.", ["mustn't", "don't must", "don't have to"], 0, "Proibido: **mustn't**."),
    FB("e3", "grammar", "Complete a regra da placa.", "Visitors [[1]] be quiet after ten.", [["must"]], "Regra escrita: **must**."),
    MC("e4", "grammar", "Na fala, como se diz que é proibido estacionar?", "You ___ park here.", ["can't", "don't have to", "must"], 0, "Na fala: *can't*."),
    MC("e5", "grammar", "O museu é grátis. Complete.", "We ___ pay at the museum.", ["don't have to", "mustn't", "must"], 0, "Não precisa: *don't have to*."),
    MC("e6", "grammar", "O que a frase quer dizer?", "You mustn't touch the paintings.", ["É proibido tocar nos quadros.", "Você não precisa tocar nos quadros.", "Você tem que tocar nos quadros."], 0,
       "*Mustn't* = proibido."),
    MC("e7", "vocabulary", "O que significa *turn down*?", "You must turn down the music after ten.", ["abaixar o volume", "desligar", "aumentar o volume"], 0,
       "*Turn down* = abaixar."),
    MC("e8", "vocabulary", "O que diz a placa *Emergency exit*?", "It's an emergency exit.", ["saída de emergência", "entrada proibida", "estacionamento"], 0,
       "*Exit* = saída."),
    MC("e9", "vocabulary", "Complete: \"cinto de segurança\".", "You must wear a ___.", ["seat belt", "suit", "tie"], 0, "*Seat belt*."),
    ORD("e10", "Monte a frase: \"Vocês têm que abaixar a música depois das dez.\"", sentence="t7l2-s2", distractors=["to"]),
    LS("e11", "Qual frase você ouviu?", "t7l2-s6", "choose_text",
       ["You don't have to come, but you can.", "You mustn't come, but you can.", "You have to come, but you can't."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l2-s1", "dictation", accept=["Turn up the music, please!", "Turn up the music, please."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t7-l2", TOPIC, "Placas e proibições",
    "Must para regras, mustn't e can't para proibições, a diferença entre mustn't e don't have to, placas e os phrasal verbs turn up e turn down.",
    ["Entender regras e placas com must", "Dizer o que é proibido com mustn't e can't",
     "Diferenciar mustn't e don't have to", "Usar turn up e turn down"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
