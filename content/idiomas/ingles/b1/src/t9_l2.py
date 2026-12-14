from alpha import *

TOPIC = "intermediario-t9"
LEX = []

SENTENCES = [
    S("t9l2-s1", "These shoes are too tight. I'll take them back.", "Estes sapatos estão apertados demais. Vou devolvê-los.", highlight=["take them back"]),
    S("t9l2-s2", "Can I try it on?", "Posso experimentar?", highlight=["try it on"]),
    S("t9l2-s3", "The music is too loud. Please turn it down.", "A música está alta demais. Por favor, abaixe.", highlight=["turn it down"]),
    S("t9l2-s4", "I'm busy now. Can you call me back later?", "Estou ocupado agora. Você pode me ligar depois?", highlight=["call me back"]),
    S("t9l2-s5", "Your jacket is on the floor. Pick it up!", "A sua jaqueta está no chão. Pega!", highlight=["Pick it up"]),
    S("t9l2-s6", "I borrowed Emma's book, and I gave it back yesterday.", "Peguei o livro da Emma emprestado e devolvi ontem.", highlight=["gave it back"]),
    S("t9l2-s7", "I'd like a refund, please.", "Eu gostaria do reembolso, por favor."),
    S("t9l2-s8", "Can I exchange this for a bigger size?", "Posso trocar isto por um tamanho maior?"),
    S("t9l2-s9", "The laptop has a one-year warranty.", "O notebook tem garantia de um ano.", tts="The laptop has a one-year warranty."),
    S("t9l2-s10", "Do you have the receipt?", "Você está com o recibo?"),
    S("t9l2-s11", "What's your return policy?", "Qual é a política de devolução de vocês?"),
    S("t9l2-s12", "You can return it within thirty days.", "Você pode devolver em até trinta dias.", tts="You can return it within thirty days."),
    S("t9l2-s13", "Don't cut the tag off.", "Não tire a etiqueta.", literal="Não corte a etiqueta fora."),
    S("t9l2-s14", "The fitting room is on the left.", "O provador fica à esquerda."),
    S("t9l2-s15", "This jacket is too loose.", "Esta jaqueta está larga demais."),
    S("t9l2-s16", "Please pay at the cashier.", "Por favor, pague no caixa."),
]

SITUATIONS = [
    SIT("t9l2-d1", "Devolvendo o tênis",
        "Sábado, 22 de julho. O Rafa comprou um tênis de corrida para treinar com a Emma, mas ficou apertado. Ele volta à loja.",
        [
            L("t9l2-d1-1", "rafa", "Hi. I bought these running shoes last week, but they're too tight. Can I take them back?", "Oi. Comprei este tênis de corrida semana passada, mas ficou apertado. Posso devolver?"),
            L("t9l2-d1-2", "emma", "Sure. Do you have the receipt?", "Claro. Você está com o recibo?", note="A Emma trabalha meio período na loja de esportes nos fins de semana de julho."),
            L("t9l2-d1-3", "rafa", "Yes, here it is. What's your return policy?", "Sim, aqui está. Qual é a política de devolução de vocês?"),
            L("t9l2-d1-4", "emma", "You can return them within thirty days. Would you like a refund, or do you want to exchange them?", "Você pode devolver em até trinta dias. Quer o reembolso ou prefere trocar?", tts="You can return them within thirty days. Would you like a refund, or do you want to exchange them?"),
            L("t9l2-d1-5", "rafa", "I'd like to exchange them for a bigger size. Can I try them on first?", "Quero trocar por um tamanho maior. Posso experimentar primeiro?"),
            L("t9l2-d1-6", "emma", "Of course. The fitting room is on the left. Wait, the tag! Don't cut it off yet.", "Claro. O provador fica à esquerda. Espera, a etiqueta! Não tira ainda."),
            L("t9l2-d1-7", "rafa", "OK. These are perfect. I'll put them on now and wear them home!", "Tá. Estes estão perfeitos. Vou calçar agora e ir com eles para casa!"),
            L("t9l2-d1-8", "emma", "Great. Now you have no reason not to run with me tomorrow.", "Ótimo. Agora você não tem desculpa para não correr comigo amanhã."),
        ], 3),
    SIT("t9l2-d2", "O notebook do Tom",
        "Terça-feira, 25 de julho. O notebook do Tom parou de ligar. Ele fala com a Linda, que já teve um problema parecido.",
        [
            L("t9l2-d2-1", "tom", "My laptop doesn't work anymore. I turn it on, but the screen stays black.", "O meu notebook não funciona mais. Eu ligo, mas a tela fica preta."),
            L("t9l2-d2-2", "linda", "Does it have a warranty?", "Ele tem garantia?"),
            L("t9l2-d2-3", "tom", "Yes, a one-year warranty. I bought it in March.", "Sim, garantia de um ano. Comprei em março.", tts="Yes, a one-year warranty. I bought it in March."),
            L("t9l2-d2-4", "linda", "Then take it back to the store. They have to fix it or give you a new one.", "Então leva de volta para a loja. Eles têm que consertar ou te dar um novo."),
            L("t9l2-d2-5", "tom", "I called them, but they said they'd call me back. That was a week ago.", "Liguei para eles, mas disseram que iam me ligar de volta. Isso foi há uma semana."),
            L("t9l2-d2-6", "linda", "Don't wait. Pick it up and go there today. Take the receipt.", "Não espera. Pega e vai lá hoje. Leva o recibo."),
            L("t9l2-d2-7", "tom", "The receipt… I think I lost it.", "O recibo… Acho que eu perdi."),
            L("t9l2-d2-8", "linda", "Look in your email. Stores usually send it to you.", "Olha no seu e-mail. As lojas costumam mandar para você."),
        ], 3),
]

VOCAB = [
    V("v3-take-back", "take back", "devolver (a uma loja); levar de volta", "phrasal verb", "ˌteɪk ˈbæk", "t9l2-s1",
      note="Separável: *take the shoes back* ou *take back the shoes*; com pronome, sempre no meio: *take them back*.", tags=["phrasal-verb"]),
    V("v3-refund", "refund", "reembolso", "substantivo", "ˈriːfʌnd", "t9l2-s7", note="*Get a refund* = receber o dinheiro de volta."),
    V("v3-exchange", "exchange", "trocar", "verbo", "ɪksˈtʃeɪndʒ", "t9l2-s8", note="*Exchange something for something*."),
    V("v3-warranty", "warranty", "garantia (de produto)", "substantivo", "ˈwɔːrənti", "t9l2-s9"),
    V("v3-policy", "policy", "política, regra", "substantivo", "ˈpɑːləsi", "t9l2-s11", note="*Return policy* = política de devolução."),
    V("v3-within", "within", "dentro de, em até (prazo)", "preposição", "wɪˈðɪn", "t9l2-s12"),
    V("v3-tag", "tag", "etiqueta", "substantivo", "tæɡ", "t9l2-s13", note="*Price tag* = etiqueta de preço."),
    V("v3-fitting-room", "fitting room", "provador", "substantivo", "ˈfɪtɪŋ ruːm", "t9l2-s14"),
    V("v3-tight", "tight", "apertado", "adjetivo", "taɪt", "t9l2-s1"),
    V("v3-loose", "loose", "largo, folgado", "adjetivo", "luːs", "t9l2-s15", note="Pronúncia: \"LÚS\". Não confunda com *lose* (\"LÚZ\", perder)."),
    V("v3-cashier", "cashier", "caixa (pessoa ou lugar)", "substantivo", "kæˈʃɪr", "t9l2-s16"),
]

GRAMMAR = [
    G("g-pv-separaveis", "Phrasal verbs separáveis com pronome no meio", 9, [
        T("Muitos phrasal verbs que você já conhece são **separáveis**: o objeto pode ficar depois ou no meio.\n\n"
          "- *Take back the shoes.* / *Take the shoes back.* (os dois estão certos)\n\n"
          "Mas, com **pronome** (*it, them, me, him, her, us*), o pronome fica **sempre no meio**:\n\n"
          "- *Take them back.* / *Try it on.* / *Turn it down.* / *Call me back.*"),
        TB(["Phrasal verb (A1/A2/B1)", "Com substantivo", "Com pronome"],
           [["try on", "try on the jacket", "try it on"], ["turn down", "turn down the music", "turn it down"],
            ["call back", "call back the store", "call me back"], ["pick up", "pick up your jacket", "pick it up"],
            ["give back", "give back the book", "give it back"], ["throw away", "throw away the receipt", "throw it away"],
            ["take back", "take back the shoes", "take them back"]]),
        EX("t9l2-s1"), EX("t9l2-s2"), EX("t9l2-s3"), EX("t9l2-s4"),
        WARN("✗ *Take back it.* → ✓ *Take it back.*\n\n✗ *Can I try on it?* → ✓ *Can I try it on?*\n\n✗ *Please turn down it.* → ✓ *Please turn it down.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-devolver-trocar", "Devolver e trocar numa loja", 4, [
        T("Na loja: *Do you have the receipt?* → *What's your return policy?* → *I'd like a refund* ou *Can I exchange this for…?*"),
        EX("t9l2-s7"), EX("t9l2-s8"), EX("t9l2-s11"), EX("t9l2-s12"),
        CULT("Nos EUA, a maioria das lojas aceita devolução em 30 dias, com recibo e etiqueta, mesmo sem defeito. Algumas dão *store credit* (crédito na loja) em vez de dinheiro."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["Take them back.", "Take back them.", "Take back they."], 0, "Pronome no meio."),
    MC("e2", "grammar", "Complete a pergunta.", "Can I ___?", ["try it on", "try on it", "try it"], 0, "*Try it on*."),
    FB("e3", "grammar", "Complete: \"A música está alta demais. Abaixe.\"", "The music is too loud. Please turn [[1]] down.", [["it"]], "Pronome no meio: *turn it down*."),
    MC("e4", "grammar", "Complete a frase.", "I'm busy now. Can you call ___ later?", ["me back", "back me", "me"], 0, "*Call me back*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Take the shoes back. / Take back the shoes.", "Take back them. / Take them back.", "Take the shoes back. / Take back it."], 0, "Com substantivo, os dois lugares servem."),
    MC("e6", "vocabulary", "O que é *a refund*?", "I'd like a refund, please.", ["reembolso", "recibo", "desconto"], 0, "*Refund* = reembolso."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "This jacket is too ___. I need a smaller size.", ["loose", "tight", "faulty"], 0, "*Loose* = larga."),
    MC("e8", "vocabulary", "O que é *a warranty*?", "The laptop has a one-year warranty.", ["garantia", "recibo", "entrega"], 0, "*Warranty* = garantia."),
    ORD("e9", "Monte a frase: \"Estes sapatos estão apertados demais. Vou devolvê-los.\"", sentence="t9l2-s1", distractors=["it"]),
    LS("e10", "Qual frase você ouviu?", "t9l2-s12", "choose_text",
       ["You can return it within thirty days.", "You can return it within thirteen days.", "You can't return it after three days."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l2-s13", "choose_translation",
       ["Não tire a etiqueta.", "Não perca o recibo.", "Não corte o preço."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l2-s14", "dictation", accept=["The fitting room is on the left."], use=P),
]

LESSON = lesson(
    "intermediario-t9-l2", TOPIC, "Devolver e trocar",
    "Phrasal verbs separáveis com o pronome no meio (take it back, try it on, call me back), inclusive os do A1 e do A2, o vocabulário de loja, recibo e garantia e o phrasal verb take back.",
    ["Separar o phrasal verb com o pronome no meio", "Revisar os phrasal verbs separáveis do A1 e do A2",
     "Devolver e trocar um produto numa loja", "Usar take back"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
