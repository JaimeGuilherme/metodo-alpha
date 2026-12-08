from alpha import *

TOPIC = "basico-t8"

SENTENCES = [
    S("t8l4-s1", "Can I have a gym card, please?", "Pode me dar uma carteirinha da academia, por favor?", literal="Posso ter um cartão da academia, por favor?"),
    S("t8l4-s2", "The pool is free with the gym card.", "A piscina é grátis com a carteirinha da academia."),
    S("t8l4-s3", "It's forty dollars a month.", "Custa quarenta dólares por mês.", highlight=["a month"]),
    S("t8l4-s4", "Bring a towel, please.", "Traga uma toalha, por favor."),
    S("t8l4-s5", "Can I swim here on Sunday?", "Posso nadar aqui no domingo?"),
    S("t8l4-s6", "The gym opens at six a.m. from Monday to Friday.", "A academia abre às seis da manhã de segunda a sexta."),
]

SIGN = ("Clark Street Gym\nOpen: Monday to Friday, 6 a.m. to 10 p.m. Saturday and Sunday, 8 a.m. to 8 p.m.\n"
        "Price: $40 a month. Students: $30 a month.\nPool: free with the gym card.\nTowels: $2.")
FORM = ("Last name: Costa\nFirst name: Rafael\nDate of birth: 12/12/1998\nNationality: Brazilian\n"
        "Address: 12 Clark Street, Apt. 3, Chicago, IL 60610\nPhone: 312-555-0163\nEmail: rafa.costa@example.com\nSignature: R. Costa")

MESSAGE = [
    ("Hi, Emma!", "Oi, Emma!"),
    ("I have a gym card now, and the pool is free!", "Agora eu tenho carteirinha da academia, e a piscina é grátis!"),
    ("I can swim on Sunday morning.", "Eu posso nadar no domingo de manhã."),
    ("Can you come, too? You can run, and I can swim.", "Você também pode vir? Você corre, e eu nado."),
    ("Thanks! Rafa.", "Valeu! Rafa."),
]

SITUATIONS = [
    SIT("t8l4-d1", "A inscrição do Rafa",
        "Sábado à tarde. A Bia leva o Rafa à academia onde ela nada, perto de casa, na Clark Street.",
        [
            L("t8l4-d1-1", "bia", "This is my gym. I go swimming here on Saturday.", "Esta é a minha academia. Eu nado aqui no sábado."),
            L("t8l4-d1-2", "rafa", "Nice! How much is it?", "Legal! Quanto custa?"),
            L("t8l4-d1-3", "bia", "It's forty dollars a month.", "Quarenta dólares por mês."),
            L("t8l4-d1-4", "rafa", "And for students?", "E para estudantes?"),
            L("t8l4-d1-5", "bia", "Thirty dollars. But you aren't a student, Rafa!", "Trinta dólares. Mas você não é estudante, Rafa!"),
            L("t8l4-d1-6", "rafa", "Ha! OK. Can I use the pool?", "Rá! Tá bom. Posso usar a piscina?"),
            L("t8l4-d1-7", "bia", "Yes, you can. The pool is free with the gym card.", "Pode, sim. A piscina é grátis com a carteirinha."),
            L("t8l4-d1-8", "rafa", "Can you help me with the form?", "Você me ajuda com o formulário?",
              note="O Rafa quase disse *Do you can help me?*. *Can* não usa *do*: a pergunta começa direto com *Can you…?*"),
            L("t8l4-d1-9", "bia", "Of course. Write your last name first!", "Claro. Escreva o sobrenome primeiro!"),
            L("t8l4-d1-10", "rafa", "I know! And my address is your address.", "Eu sei! E o meu endereço é o seu endereço."),
            L("t8l4-d1-11", "bia", "Yes! And bring a towel. Towels aren't free here.", "Isso! E traga uma toalha. As toalhas não são grátis aqui."),
            L("t8l4-d1-12", "rafa", "OK. Can I swim on Sunday?", "Beleza. Posso nadar no domingo?"),
            L("t8l4-d1-13", "bia", "Sure. The gym opens at eight on Sunday.", "Claro. A academia abre às oito no domingo."),
        ], 3),
    SIT("t8l4-d2", "A mensagem do Rafa",
        "Texto narrado: no sábado à noite, o Rafa manda uma mensagem para a Emma.",
        [L(f"t8l4-d2-{i + 1}", "rafa", en, pt) for i, (en, pt) in enumerate(MESSAGE)], 1),
]

VOCAB = [
    V("v-card", "card", "cartão; carteirinha", "substantivo", "kɑːrd", "t8l4-s1", note="*Gym card*, *library card*, *credit card*: o cartão que identifica ou paga."),
    V("v-pool", "pool", "piscina", "substantivo", "puːl", "t8l4-s2", note="Forma completa: *swimming pool*. O *l* final soa como \"u\": \"púu\"."),
    V("v-free", "free", "grátis; livre", "adjetivo", "friː", "t8l4-s2", note="Os dois sentidos: *The pool is free* (grátis) e *free time* (livre, T5)."),
    V("v-a-month", "a month", "por mês", "expressão", "ə ˈmʌnθ", "t8l4-s3", note="Igual a *once a week* (T5): *forty dollars a month*, *twice a month*."),
    V("v-towel", "towel", "toalha", "substantivo", "ˈtaʊəl", "t8l4-s4", note="\"TÁU-əl\"."),
]

GRAMMAR = [
    G("g-inscricao", "Fazer uma inscrição: tudo do Tópico 8", 6, [
        T("Uma inscrição junta as três lições do Tópico: **pedir** (*Can I have a gym card?*, *Can you help me with the form?*), "
          "**perguntar o que é permitido** (*Can I use the pool?* → *Yes, you can.*) e **preencher o formulário** no padrão americano.\n\n"
          "Para preços por período, use **a**: *forty dollars **a** month*, *once **a** week*."),
        EX("t8l4-s1"), EX("t8l4-s5"), EX("t8l4-s3"), EX("t8l4-s2"),
        WARN("- ✗ *Do you can help me?* → ✓ *Can you help me?*\n- ✗ *forty dollars for month* / ✗ *per the month* → ✓ *forty dollars a month*"),
    ], practice=["e8", "e9", "e10"]),
    G("g-ler-placas", "Ler placas e cartazes", 4, [
        T("Placas e cartazes cortam palavras: *Open: Monday to Friday, 6 a.m. to 10 p.m.* quer dizer *The gym is open from Monday to Friday…* "
          "Procure as palavras-chave (*Open*, *Price*, *free*) e os números, e responda com frase completa: *It opens at six.*"),
        EX("t8l4-s6"), EX("t8l4-s4"),
        TIP("**Pronúncia:** *towel* tem duas sílabas curtas, \"TÁU-əl\". E *pool* × *pull* (puxe, das placas do T3): *pool* tem *u* longo (\"púu\"), *pull* tem *u* curto (\"pul\")."),
        CULT("Academias americanas costumam ter preço mensal, desconto para estudantes e piscina incluída. Toalha raramente é de graça, e muitas pedem um documento com foto e um formulário com contato de emergência (*emergency contact*)."),
    ], practice=["e1", "e2", "e3", "e4"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o cartaz da academia e responda.", "How much is the gym for Rafa? He isn't a student.", ["$40 a month.", "$30 a month.", "It's free."], 0, passage=SIGN),
    MC("e2", "reading", "Leia o cartaz da academia e responda.", "What time does the gym open on Saturday?", ["At 8 a.m.", "At 6 a.m.", "At 10 a.m."], 0, passage=SIGN),
    MC("e3", "reading", "Leia o cartaz da academia e responda.", "Can Rafa use the pool with the gym card?", ["Yes, he can. It's free.", "No, he can't.", "Yes, but it's $2."], 0, passage=SIGN),
    MC("e4", "reading", "Leia o cartaz da academia e responda.", "Are the towels free?", ["No, they aren't. They're $2.", "Yes, they are.", "No, they're $30."], 0, passage=SIGN),
    MC("e5", "reading", "Leia o formulário do Rafa e responda.", "What's Rafa's first name on the form?", ["Rafael.", "Rafa.", "Costa."], 0, passage=FORM),
    MC("e6", "reading", "Leia o formulário do Rafa e responda.", "What's Rafa's zip code?", ["60610.", "312.", "1998."], 0, passage=FORM),
    FB("e7", "vocabulary", "Complete o formulário da Emma, que é americana.", "Nationality: [[1]]", [["American"]]),
    MC("e8", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.", ["Can you help me with the form?", "Do you can help me with the form?", "You can help me with the form?"], 0),
    MC("e9", "vocabulary", "O que significa *free* em *The pool is free*?", "The pool is free.", ["grátis", "vazia", "aberta"], 0),
    LS("e10", "Qual frase você ouviu?", "t8l4-s3", "choose_text", ["It's forty dollars a month.", "It's fourteen dollars a month.", "It's forty dollars a week."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t8l4-s2", "choose_translation",
       ["A piscina é grátis com a carteirinha da academia.", "A piscina fica aberta com a carteirinha.", "A carteirinha da academia é grátis."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l4-s4", "dictation", accept=["Bring a towel, please."]),
    ORD("e13", "Monte a pergunta: \"Posso nadar aqui no domingo?\"", sentence="t8l4-s5", use=P),
]

LESSON = lesson(
    "basico-t8-l4", TOPIC, "Integração: a inscrição do Rafa na academia",
    "O Rafa se inscreve na academia da Bia: o cartaz de preços e horários, os pedidos com can, o formulário preenchido e a mensagem para a Emma.",
    ["Ler um cartaz de preços e horários", "Pedir e perguntar o que é permitido com Can I…? / Can you…?",
     "Preencher um formulário de inscrição no padrão americano"],
    25, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
