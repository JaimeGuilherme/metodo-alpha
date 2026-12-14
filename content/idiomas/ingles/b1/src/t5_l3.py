from alpha import *

TOPIC = "intermediario-t5"
LEX = ["kept", "paid", "worn"]

SENTENCES = [
    S("t5l3-s1", "Visitors must be met by a member of staff.", "Os visitantes precisam ser recebidos por um funcionário.", highlight=["must be met"]),
    S("t5l3-s2", "This door must be kept closed.", "Esta porta deve ser mantida fechada.", highlight=["must be kept"]),
    S("t5l3-s3", "Tickets can be paid online.", "Os ingressos podem ser pagos pela internet.", highlight=["can be paid"]),
    S("t5l3-s4", "Food can't be eaten inside the library.", "Não se pode comer dentro da biblioteca.", literal="Comida não pode ser comida dentro da biblioteca.", highlight=["can't be eaten"]),
    S("t5l3-s5", "Books should be returned before Friday.", "Os livros devem ser devolvidos até sexta-feira.", highlight=["should be returned"]),
    S("t5l3-s6", "Pets are not allowed in the building.", "Não são permitidos animais de estimação no prédio.", highlight=["are not allowed"]),
    S("t5l3-s7", "Staff only.", "Somente funcionários."),
    S("t5l3-s8", "The door must be locked at night.", "A porta deve ser trancada à noite."),
    S("t5l3-s17", "You need permission to take photos here.", "Você precisa de autorização para tirar fotos aqui."),
    S("t5l3-s9", "The pool must be booked in advance.", "A piscina precisa ser reservada com antecedência.", highlight=["in advance"]),
    S("t5l3-s10", "There's an extra fee for towels.", "Há uma taxa extra para as toalhas."),
    S("t5l3-s11", "Any damage must be paid for.", "Qualquer dano precisa ser pago."),
    S("t5l3-s12", "Helmets must be worn at all times.", "O capacete deve ser usado o tempo todo."),
    S("t5l3-s13", "Am I allowed to park here?", "Eu posso estacionar aqui?", literal="Eu tenho permissão para estacionar aqui?", highlight=["allowed to"]),
    S("t5l3-s14", "The notice says the pool is closed on Mondays.", "O aviso diz que a piscina fecha às segundas."),
    S("t5l3-s15", "Your card should be kept with you.", "O seu crachá deve ficar sempre com você."),
    S("t5l3-s16", "The tickets can't be returned.", "Os ingressos não podem ser devolvidos."),
]

SITUATIONS = [
    SIT("t5l3-d1", "O primeiro dia no escritório novo",
        "Segunda-feira, 3 de abril. Primeiro dia do Rafa no emprego novo. A Ms. Reed mostra o prédio, e ele liga para a Bia na hora do almoço.",
        [
            L("t5l3-d1-1", "bia", "So? How's your first day?", "E aí? Como está o primeiro dia?"),
            L("t5l3-d1-2", "rafa", "Good, but there are so many rules! There's a notice on every door.", "Bom, mas tem tanta regra! Tem um aviso em cada porta."),
            L("t5l3-d1-3", "bia", "Like what?", "Tipo o quê?"),
            L("t5l3-d1-4", "rafa", "\"Visitors must be met by a member of staff.\" \"This door must be kept closed.\"", "\"Os visitantes precisam ser recebidos por um funcionário.\" \"Esta porta deve ser mantida fechada.\""),
            L("t5l3-d1-5", "bia", "That happens in every big office.", "Isso acontece em todo escritório grande."),
            L("t5l3-d1-6", "rafa", "And my card should be kept with me all the time.", "E o meu crachá tem que ficar comigo o tempo todo."),
            L("t5l3-d1-7", "bia", "Are you allowed to eat at your desk?", "Você pode comer na sua mesa?"),
            L("t5l3-d1-8", "rafa", "No. Food can't be eaten in the office. There's a kitchen on the ninth floor.", "Não. Não se pode comer no escritório. Tem uma cozinha no nono andar."),
            L("t5l3-d1-9", "bia", "Well, it sounds like a good place to work. Enjoy it!", "Bom, parece um bom lugar para trabalhar. Aproveita!"),
        ], 3),
    SIT("t5l3-d2", "As regras da academia",
        "Terça-feira, 4 de abril. O Tom quer voltar a nadar e vai com o Sam conhecer uma academia nova.",
        [
            L("t5l3-d2-1", "tom", "Look at this notice. \"The pool must be booked in advance.\"", "Olha este aviso. \"A piscina precisa ser reservada com antecedência.\""),
            L("t5l3-d2-2", "sam", "Can they be booked online?", "Dá para reservar pela internet?"),
            L("t5l3-d2-3", "tom", "Yes, and they can be paid online too.", "Dá, e dá para pagar pela internet também."),
            L("t5l3-d2-4", "sam", "What about the pool? Is it open every day?", "E a piscina? Abre todo dia?"),
            L("t5l3-d2-5", "tom", "The notice says the pool is closed on Mondays.", "O aviso diz que a piscina fecha às segundas."),
            L("t5l3-d2-6", "sam", "And towels? Should I bring one?", "E as toalhas? Eu devo trazer uma?"),
            L("t5l3-d2-7", "tom", "There's an extra fee for towels. Bring your own.", "Tem uma taxa extra para as toalhas. Traga a sua."),
            L("t5l3-d2-8", "sam", "Am I allowed to park here?", "Eu posso estacionar aqui?"),
            L("t5l3-d2-9", "tom", "No, it's staff only. Use the parking lot near the back door.", "Não, é só para funcionários. Use o estacionamento perto da porta dos fundos."),
        ], 3),
]

VOCAB = [
    V("v3-notice", "notice", "aviso (escrito), placa", "substantivo", "ˈnoʊtɪs", "t5l3-s14", note="Em placas e murais. *Sign* (A1) é a placa em si; *notice* é o aviso escrito."),
    V("v3-staff", "staff", "funcionários, equipe", "substantivo", "stæf", "t5l3-s7", note="Coletivo: *a member of staff* = um funcionário. *Staff only* = só funcionários."),
    V("v3-allowed", "allowed", "permitido", "adjetivo", "əˈlaʊd", "t5l3-s6", note="*be allowed to* + verbo = ter permissão para: *Am I allowed to park here?*"),
    V("v3-member", "member", "membro, sócio", "substantivo", "ˈmembɚ", "t5l3-s1", note="*A member of staff* = um funcionário. *Members* de uma academia = sócios."),
    V("v3-lock", "lock", "trancar; fechadura", "verbo", "lɑːk", "t5l3-s8", note="Destrancar: *unlock*."),
    V("v3-return", "return", "devolver; voltar", "verbo", "rɪˈtɝːn", "t5l3-s5", note="*Return a book* = devolver. ✗ *return back*: o *back* sobra."),
    V("v3-permission", "permission", "permissão, autorização", "substantivo", "pɚˈmɪʃən", "t5l3-s17"),
    V("v3-damage", "damage", "dano, estrago", "substantivo", "ˈdæmɪdʒ", "t5l3-s11", note="Incontável: *any damage*, nunca ✗ *a damage*."),
    V("v3-in-advance", "in advance", "com antecedência", "expressão", "ɪn ədˈvæns", "t5l3-s9"),
    V("v3-extra", "extra", "extra, adicional", "adjetivo", "ˈekstrə", "t5l3-s10"),
    V("v3-fee", "fee", "taxa, tarifa", "substantivo", "fiː", "t5l3-s10", note="Valor cobrado por um serviço: *an extra fee*, *a booking fee*."),
    V("v3-helmet", "helmet", "capacete", "substantivo", "ˈhelmɪt", "t5l3-s12"),
]

GRAMMAR = [
    G("g-passiva-modais", "A passiva com modais", 7, [
        T("Avisos, regras e placas usam muito a passiva com modais, porque o importante é a regra, não quem a cumpre:\n\n"
          "- *must be* + particípio → obrigação\n- *can be / can't be* + particípio → possibilidade ou proibição\n- *should be* + particípio → recomendação"),
        PAT("Estrutura", "<sujeito>", "must / can / should", "be", "<particípio>"),
        TB(["Modal", "Exemplo", "Sentido"],
           [["must be", "This door must be kept closed.", "obrigação"],
            ["can be", "Tickets can be paid online.", "possibilidade"],
            ["can't be", "Food can't be eaten inside the library.", "proibição"],
            ["should be", "Books should be returned before Friday.", "recomendação"]]),
        T("Dois particípios irregulares novos: *keep → kept*, *pay → paid*, *wear → worn*. E o *be* nunca some depois do modal."),
        EX("t5l3-s2"), EX("t5l3-s3"), EX("t5l3-s4"), EX("t5l3-s5"),
        WARN("✗ *Tickets can paid online.* → ✓ *Tickets can be paid online.*\n\n✗ *This door must be keep closed.* → ✓ *This door must be kept closed.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-avisos-reading", "Lendo avisos e placas", 5, [
        T("Na Reading Parte 1 do B1 Preliminary, você lê um aviso curto e escolhe a frase que diz a mesma coisa. Os avisos costumam usar:\n\n"
          "- **passiva com modais**: *The pool must be booked in advance.*\n- **allowed**: *Pets are not allowed.* = Você não pode trazer animais.\n"
          "- **frases sem verbo**: *Staff only.* = Só funcionários podem entrar.\n\n"
          "Dica: procure a ideia (obrigação, proibição, possibilidade), não as mesmas palavras."),
        EX("t5l3-s6"), EX("t5l3-s7"), EX("t5l3-s9"), EX("t5l3-s13"),
        TIP("*Am I allowed to…?* é um jeito educado de pedir permissão em lugares com regras: *Am I allowed to take photos?*"),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete o aviso.", "Tickets can ___ online.", ["be paid", "paid", "be pay"], 0, "Modal + *be* + particípio."),
    MC("e2", "grammar", "Complete o aviso.", "This door must be ___ closed.", ["kept", "keep", "keeping"], 0, "Particípio de *keep*: *kept*."),
    FB("e3", "grammar", "Complete: \"Os livros devem ser devolvidos até sexta-feira.\"", "Books should [[1]] returned before Friday.", [["be"]], "Depois do modal vem *be*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Food can't be eaten inside the library.", "Food can't eaten inside the library.", "Food can't be eat inside the library."], 0, "*can't be* + particípio (*eaten*)."),
    MC("e5", "reading", "O aviso diz: \"Pets are not allowed in the building.\" O que ele quer dizer?", "Pets are not allowed in the building.",
       ["You can't bring animals into the building.", "Animals must stay near the entrance.", "You must ask before you bring a pet."], 0, "*Not allowed* = proibido."),
    MC("e6", "reading", "O aviso diz: \"The pool must be booked in advance.\" O que ele quer dizer?", "The pool must be booked in advance.",
       ["You need to book the pool before the day.", "You can book the pool when you arrive.", "The pool is free for new members."], 0, "*In advance* = antes, com antecedência."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "There's an extra ___ for towels.", ["fee", "staff", "notice"], 0, "*Fee* = taxa."),
    MC("e8", "vocabulary", "O que significa *Staff only*?", "Staff only.", ["Somente funcionários.", "Funcionários na entrada.", "Equipe pequena."], 0, "*Staff* = funcionários."),
    ORD("e9", "Monte a frase: \"Os ingressos podem ser pagos pela internet.\"", sentence="t5l3-s3", distractors=["must"]),
    LS("e10", "Qual frase você ouviu?", "t5l3-s12", "choose_text",
       ["Helmets must be worn at all times.", "Helmets can be worn at all times.", "Helmets must wear at all times."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t5l3-s16", "choose_translation",
       ["Os ingressos não podem ser devolvidos.", "Os ingressos devem ser devolvidos.", "Os ingressos não podem ser pagos."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l3-s8", "dictation", accept=["The door must be locked at night."], use=P),
]

LESSON = lesson(
    "intermediario-t5-l3", TOPIC, "Deve ser feito",
    "A passiva com modais (must/can/should be + particípio), be allowed to, e a leitura de avisos e placas no formato da Reading Parte 1.",
    ["Entender e escrever regras com a passiva com modais", "Pedir permissão com Am I allowed to…?",
     "Ler avisos curtos e achar a frase de mesmo sentido", "Usar o vocabulário de regras, taxas e placas"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
