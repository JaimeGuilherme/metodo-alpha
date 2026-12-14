from alpha import *

TOPIC = "intermediario-t9"
LEX = ["such"]

SENTENCES = [
    S("t9l1-s1", "The lamp was so expensive that I didn't buy it.", "O abajur era tão caro que eu não comprei.", highlight=["so expensive that"]),
    S("t9l1-s2", "It was such a bad service that we left.", "Foi um atendimento tão ruim que a gente foi embora.", highlight=["such a bad service that"]),
    S("t9l1-s3", "They were such nice people!", "Eles eram pessoas tão legais!", highlight=["such nice people"]),
    S("t9l1-s4", "The delivery was so slow that the food was cold.", "A entrega foi tão lenta que a comida chegou fria."),
    S("t9l1-s5", "I'd like to make a complaint.", "Eu gostaria de fazer uma reclamação."),
    S("t9l1-s6", "The screen arrived cracked.", "A tela chegou rachada."),
    S("t9l1-s7", "This box is damaged.", "Esta caixa está danificada."),
    S("t9l1-s8", "I think the charger is faulty.", "Acho que o carregador está com defeito."),
    S("t9l1-s9", "I'm very disappointed with the service.", "Estou muito decepcionado com o atendimento."),
    S("t9l1-s10", "This is unacceptable.", "Isso é inaceitável."),
    S("t9l1-s11", "You charged me twice for the same order.", "Vocês me cobraram duas vezes pelo mesmo pedido."),
    S("t9l1-s12", "There's a stain on the shirt.", "Tem uma mancha na camisa."),
    S("t9l1-s13", "We've run out of coffee.", "Acabou o café.", literal="Nós ficamos sem café.", highlight=["run out of"]),
    S("t9l1-s14", "The store ran out of my size.", "A loja ficou sem o meu tamanho."),
    S("t9l1-s15", "Could I speak to the manager, please?", "Eu poderia falar com o gerente, por favor?"),
    S("t9l1-s16", "I'm afraid this isn't good enough.", "Sinto muito, mas isso não está bom o bastante."),
]

SITUATIONS = [
    SIT("t9l1-d1", "O abajur rachado",
        "Segunda-feira, 10 de julho. A Bia comprou um abajur pela internet para o apartamento. Ele chegou rachado, e ela liga para a loja.",
        [
            L("t9l1-d1-1", "bia", "Hello. I'd like to make a complaint about an order.", "Alô. Eu gostaria de fazer uma reclamação sobre um pedido."),
            L("t9l1-d1-2", "sam", "Of course. What's the problem?", "Claro. Qual é o problema?", note="O Sam está ajudando a Bia a treinar: ele faz o papel do atendente."),
            L("t9l1-d1-3", "bia", "The lamp arrived yesterday, and the box was damaged. The lamp is cracked.", "O abajur chegou ontem, e a caixa estava danificada. O abajur está rachado."),
            L("t9l1-d1-4", "sam", "I'm sorry to hear that. When did you order it?", "Sinto muito. Quando você fez o pedido?"),
            L("t9l1-d1-5", "bia", "Three weeks ago. The delivery was so slow that I called you twice.", "Há três semanas. A entrega foi tão lenta que eu liguei para vocês duas vezes."),
            L("t9l1-d1-6", "sam", "And did you get an answer?", "E você teve resposta?"),
            L("t9l1-d1-7", "bia", "No. And you charged me twice for the same order. I'm very disappointed. This is unacceptable.", "Não. E vocês me cobraram duas vezes pelo mesmo pedido. Estou muito decepcionada. Isso é inaceitável."),
            L("t9l1-d1-8", "sam", "Great, Bia! You look so angry that I want to give you your money back.", "Ótimo, Bia! Você parece tão brava que eu quero te devolver o dinheiro."),
            L("t9l1-d1-9", "bia", "Thanks, Sam. Now I'm ready to call the store.", "Valeu, Sam. Agora estou pronta para ligar para a loja."),
        ], 3),
    SIT("t9l1-d2", "Sem café",
        "Quinta-feira, 13 de julho. No café perto do studio, o Rafa pede o de sempre.",
        [
            L("t9l1-d2-1", "rafa", "Good morning. A large coffee, please.", "Bom dia. Um café grande, por favor."),
            L("t9l1-d2-2", "emma", "Rafa, look at the sign. They've run out of coffee!", "Rafa, olha a placa. Acabou o café!"),
            L("t9l1-d2-3", "rafa", "Run out of coffee? In a café? That's such a strange thing!", "Acabou o café? Num café? Que coisa tão estranha!"),
            L("t9l1-d2-4", "emma", "The machine is faulty too. They're waiting for someone to fix it.", "A máquina também está com defeito. Eles estão esperando alguém para consertar."),
            L("t9l1-d2-5", "rafa", "I'm so tired that I need coffee to work.", "Estou tão cansado que preciso de café para trabalhar."),
            L("t9l1-d2-6", "emma", "Let's go to the place on the corner. Their coffee is so good that there's always a line.", "Vamos ao lugar da esquina. O café deles é tão bom que sempre tem fila."),
            L("t9l1-d2-7", "rafa", "OK. But there's a stain on my shirt from yesterday's coffee. I hope nobody sees it.", "Tá. Mas tem uma mancha na minha camisa do café de ontem. Espero que ninguém veja."),
            L("t9l1-d2-8", "emma", "Don't worry. You're such a busy person that nobody expects a clean shirt!", "Não se preocupe. Você é uma pessoa tão ocupada que ninguém espera uma camisa limpa!"),
        ], 3),
]

VOCAB = [
    V("v3-run-out", "run out (of)", "acabar, ficar sem", "phrasal verb", "ˌrʌn ˈaʊt", "t9l1-s13",
      note="*We've run out of coffee* = acabou o café. Sem *of* quando a coisa é o sujeito: *The coffee ran out.*", tags=["phrasal-verb"]),
    V("v3-complaint", "complaint", "reclamação", "substantivo", "kəmˈpleɪnt", "t9l1-s5", note="Verbo: *complain* (T6-l2). *Make a complaint* = fazer uma reclamação."),
    V("v3-cracked", "cracked", "rachado, trincado", "adjetivo", "krækt", "t9l1-s6"),
    V("v3-damaged", "damaged", "danificado", "adjetivo", "ˈdæmɪdʒd", "t9l1-s7"),
    V("v3-faulty", "faulty", "com defeito", "adjetivo", "ˈfɔːlti", "t9l1-s8"),
    V("v3-disappointed", "disappointed", "decepcionado", "adjetivo", "ˌdɪsəˈpɔɪntɪd", "t9l1-s9", note="*Disappointed with/in*. Falso amigo de \"desapontado\" só na força: é bem forte."),
    V("v3-unacceptable", "unacceptable", "inaceitável", "adjetivo", "ˌʌnəkˈseptəbəl", "t9l1-s10"),
    V("v3-charge", "charge", "cobrar", "verbo", "tʃɑːrdʒ", "t9l1-s11", note="Também é carregar uma bateria: *charge your phone*."),
    V("v3-stain", "stain", "mancha", "substantivo", "steɪn", "t9l1-s12"),
    V("v3-delivery", "delivery", "entrega", "substantivo", "dɪˈlɪvəri", "t9l1-s4"),
    V("v3-service", "service", "atendimento, serviço", "substantivo", "ˈsɝːvɪs", "t9l1-s2", note="*Customer service* = atendimento ao cliente (SAC)."),
]

GRAMMAR = [
    G("g-so-such", "so… that e such… that", 8, [
        T("Para dizer que algo é **tão** X **que** causa um resultado:\n\n"
          "- **so** + adjetivo (ou advérbio) + **that** → *The lamp was so expensive that I didn't buy it.*\n"
          "- **such a/an** + adjetivo + substantivo singular + **that** → *It was such a bad service that we left.*\n"
          "- **such** + adjetivo + substantivo plural ou incontável → *They were such nice people!*\n\n"
          "O *that* pode ficar implícito na fala: *I was so tired I went to bed.*"),
        TB(["Depois de…", "Use", "Exemplo"],
           [["adjetivo sozinho", "so", "so slow, so good"], ["a/an + adjetivo + substantivo", "such a", "such a strange thing"],
            ["adjetivo + plural / incontável", "such", "such nice people"]]),
        EX("t9l1-s1"), EX("t9l1-s2"), EX("t9l1-s3"), EX("t9l1-s4"),
        WARN("✗ *It was so much expensive.* → ✓ *It was so expensive.*\n\n✗ *It was such expensive shoe that…* → ✓ *They were such expensive shoes that…* (ou *It was such an expensive shoe*)\n\n"
             "✗ *It was so a bad service.* → ✓ *It was such a bad service.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-reclamacao", "Linguagem de reclamação e run out of", 4, [
        T("Uma reclamação educada e firme tem três partes: **abrir** (*I'd like to make a complaint*), **explicar** (*The screen arrived cracked*, *You charged me twice*) e **pedir** (*Could I speak to the manager?*)."),
        EX("t9l1-s5"), EX("t9l1-s11"), EX("t9l1-s15"), EX("t9l1-s16"),
        TIP("*I'm afraid…* suaviza uma frase negativa: *I'm afraid this isn't good enough.* Soa firme sem ser grosseiro."),
        EX("t9l1-s13"),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "The lamp was ___ expensive that I didn't buy it.", ["so", "such", "such a"], 0, "Adjetivo sozinho: *so*."),
    MC("e2", "grammar", "Complete a frase.", "It was ___ bad service that we left.", ["such a", "so", "so a"], 0, "*a* + adjetivo + substantivo: *such a*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["It was so expensive.", "It was so much expensive.", "It was such expensive."], 0, "*So* + adjetivo, sem *much*."),
    FB("e4", "grammar", "Complete: \"Eles eram pessoas tão legais!\"", "They were [[1]] nice people!", [["such"]], "Plural: *such* sem *a*."),
    MC("e5", "grammar", "Complete a frase.", "I'm ___ tired that I can't work.", ["so", "such", "such a"], 0, "*So* + adjetivo."),
    MC("e6", "vocabulary", "O que significa *We've run out of coffee*?", "We've run out of coffee.", ["Acabou o café.", "Saímos para tomar café.", "O café está frio."], 0, "*Run out of* = ficar sem."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "I think the charger is ___.", ["faulty", "disappointed", "unacceptable"], 0, "*Faulty* = com defeito."),
    MC("e8", "vocabulary", "O que significa *charge* nesta frase?", "You charged me twice for the same order.", ["cobrar", "carregar", "trocar"], 0, "*Charge* = cobrar."),
    ORD("e9", "Monte a frase: \"Eu gostaria de fazer uma reclamação.\"", sentence="t9l1-s5", distractors=["do"]),
    LS("e10", "Qual frase você ouviu?", "t9l1-s4", "choose_text",
       ["The delivery was so slow that the food was cold.", "The delivery was so fast that the food was hot.", "The delivery was slow, but the food was good."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l1-s9", "choose_translation",
       ["Estou muito decepcionado com o atendimento.", "Estou muito satisfeito com o atendimento.", "O atendimento estava fechado."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l1-s12", "dictation", accept=["There's a stain on the shirt.", "There is a stain on the shirt."], use=P),
]

LESSON = lesson(
    "intermediario-t9-l1", TOPIC, "Quero reclamar",
    "so… that e such… that, a linguagem de uma reclamação educada e firme, o vocabulário de defeitos e atendimento e o phrasal verb run out (of).",
    ["Usar so + adjetivo e such (a) + adjetivo + substantivo", "Mostrar consequência com that",
     "Fazer uma reclamação educada e firme", "Usar run out (of)"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
