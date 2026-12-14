from alpha import *

TOPIC = "intermediario-t9"
LEX = []

EMAIL = [
    ("t9l6-d1-1", "Dear Sam's Tacos, I am writing to complain about my visit to your food truck on Saturday, August 26.",
     "Prezado Sam's Tacos, escrevo para reclamar da minha visita ao seu food truck no sábado, 26 de agosto.", "Dear Sam's Tacos, I am writing to complain about my visit to your food truck on Saturday, August twenty-sixth."),
    ("t9l6-d1-2", "First, the line was so long that I waited forty minutes for my order.",
     "Primeiro, a fila estava tão grande que esperei quarenta minutos pelo meu pedido.", None),
    ("t9l6-d1-3", "Then, when I finally got my food, the portion was very small, and the vegetarian tacos were so spicy that I couldn't eat them.",
     "Depois, quando finalmente recebi a comida, a porção era muito pequena, e os tacos vegetarianos estavam tão apimentados que eu não consegui comer.", None),
    ("t9l6-d1-4", "I also paid with my debit card, and you charged me twice.",
     "Também paguei com cartão de débito, e vocês me cobraram duas vezes.", None),
    ("t9l6-d1-5", "I was very disappointed, because my friends say your food is great.",
     "Fiquei muito decepcionado, porque os meus amigos dizem que a sua comida é excelente.", None),
    ("t9l6-d1-6", "I would like a refund for the second charge, please.",
     "Eu gostaria de um reembolso da segunda cobrança, por favor.", None),
    ("t9l6-d1-7", "I look forward to hearing from you. Yours sincerely, Mark Lopez.",
     "Aguardo o seu retorno. Atenciosamente, Mark Lopez.", None),
]
PASSAGE_EMAIL = " ".join(t for _, t, _, _ in EMAIL)

SENTENCES = [
    S("t9l6-s1", "We finally got our license from the city.", "Finalmente conseguimos a nossa licença da prefeitura."),
    S("t9l6-s2", "The inspection is on Tuesday.", "A inspeção é na terça."),
    S("t9l6-s3", "Come to our grand opening on Saturday!", "Venha à nossa inauguração no sábado!"),
    S("t9l6-s4", "Do you have anything vegetarian?", "Vocês têm alguma coisa vegetariana?"),
    S("t9l6-s5", "This salsa is too spicy for me.", "Este molho está apimentado demais para mim."),
    S("t9l6-s7", "The portions here are very big.", "As porções aqui são muito grandes."),
    S("t9l6-s6", "Please accept our apology and this voucher for a free meal.", "Por favor, aceite as nossas desculpas e este vale para uma refeição grátis."),
]

SITUATIONS = [
    SIT("t9l6-d1", "Um e-mail de reclamação",
        "Domingo, 27 de agosto. Um dia depois da inauguração, o food truck recebe um e-mail. A Emma lê em voz alta para o Sam. Leia e ouça.",
        [L(i, "emma", t, tr, tts=tts) for i, t, tr, tts in EMAIL], 4),
    SIT("t9l6-d2", "Depois da inauguração",
        "Domingo, 27 de agosto, à tarde. Depois da prova da Emma, a turma come tacos e ajuda o Sam a responder ao cliente.",
        [
            L("t9l6-d2-1", "sam", "He's right, isn't he? The line was so long. We ran out of food at two o'clock!", "Ele tem razão, né? A fila estava enorme. A comida acabou às duas da tarde!"),
            L("t9l6-d2-2", "tom", "That's a good problem. It means people love your food.", "Esse é um problema bom. Quer dizer que as pessoas adoram a sua comida."),
            L("t9l6-d2-3", "bia", "But you charged him twice. You have to pay him back.", "Mas vocês cobraram duas vezes. Você tem que devolver o dinheiro dele."),
            L("t9l6-d2-4", "sam", "I know. My cousin is checking the bank statement now.", "Eu sei. O meu primo está conferindo o extrato agora."),
            L("t9l6-d2-5", "linda", "Write back today. Start with an apology, say what happened, and offer him something.", "Responde hoje. Começa com um pedido de desculpas, explica o que aconteceu e oferece alguma coisa a ele."),
            L("t9l6-d2-6", "rafa", "Give him a voucher for a free meal. Then he'll come back.", "Dá um vale para uma refeição grátis. Aí ele volta."),
            L("t9l6-d2-7", "sam", "Good idea. And the vegetarian tacos are too spicy, aren't they?", "Boa ideia. E os tacos vegetarianos estão apimentados demais, né?"),
            L("t9l6-d2-8", "emma", "For me, they're perfect! But maybe put the salsa in a small cup.", "Para mim, estão perfeitos! Mas talvez você possa servir o molho num potinho."),
            L("t9l6-d2-9", "sam", "OK: \"Dear Mr. Lopez, please accept our apology. We have paid you back, and here is a voucher for a free meal.\"", "Tá: \"Prezado Sr. Lopez, por favor aceite as nossas desculpas. Já devolvemos o seu dinheiro, e aqui está um vale para uma refeição grátis.\""),
            L("t9l6-d2-10", "linda", "Perfect. Short and polite.", "Perfeito. Curto e educado."),
        ], 4),
]

VOCAB = [
    V("v3-license", "license", "licença, alvará", "substantivo", "ˈlaɪsəns", "t9l6-s1", note="*Driver's license* = carteira de motorista."),
    V("v3-inspection", "inspection", "inspeção, vistoria", "substantivo", "ɪnˈspekʃən", "t9l6-s2"),
    V("v3-grand-opening", "grand opening", "inauguração", "substantivo", "ˌɡrænd ˈoʊpənɪŋ", "t9l6-s3"),
    V("v3-portion", "portion", "porção", "substantivo", "ˈpɔːrʃən", "t9l6-s7"),
    V("v3-vegetarian", "vegetarian", "vegetariano", "adjetivo", "ˌvedʒəˈteriən", "t9l6-s4"),
    V("v3-spicy", "spicy", "apimentado", "adjetivo", "ˈspaɪsi", "t9l6-s5", note="*Hot* também serve: *Is it hot?* = É apimentado?"),
    V("v3-apology", "apology", "pedido de desculpas", "substantivo", "əˈpɑːlədʒi", "t9l6-s6", note="Verbo: *apologize* (T6-l2)."),
    V("v3-voucher", "voucher", "vale", "substantivo", "ˈvaʊtʃɚ", "t9l6-s6"),
]

GRAMMAR = [
    G("g-email-reclamacao", "Revisão e o e-mail de reclamação (Writing Parte 1)", 9, [
        T("O e-mail do Sr. Lopez é um bom modelo para a **Writing Parte 1** do B1 (cerca de 100 palavras). Ele tem **quatro partes**:"),
        TB(["Parte", "O que dizer", "Frase do e-mail"],
           [["abertura", "por que você escreve", "I am writing to complain about…"],
            ["problemas", "o que aconteceu, com so/such… that", "The line was so long that I waited forty minutes."],
            ["pedido", "o que você quer", "I would like a refund, please."],
            ["fecho", "despedida formal", "I look forward to hearing from you. Yours sincerely,"]]),
        T("A resposta da empresa segue a ordem do conselho da Linda: **desculpas** → **explicação** → **solução** (*We have paid you back*, *a voucher*)."),
        EX("t9l6-s6"), EX("t9l6-s1"), EX("t9l6-s5"),
        WARN("✗ *I write to complain…* → ✓ *I am writing to complain…*\n\n✗ *I look forward to hear from you.* → ✓ *I look forward to hearing from you.*\n\n"
             "✗ *You have to pay back him.* → ✓ *You have to pay him back.*"),
        CULT("Food trucks em Chicago precisam de licença da prefeitura e passam por inspeção sanitária antes de abrir. Muitos anunciam onde vão estacionar a cada dia nas redes sociais."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o e-mail do Sr. Lopez e responda.", "How long did Mr. Lopez wait for his order?",
       ["Forty minutes.", "Fourteen minutes.", "Two hours."], 0, passage=PASSAGE_EMAIL, expl="*I waited forty minutes for my order.*"),
    MC("e2", "reading", "Leia o e-mail do Sr. Lopez e responda.", "Why couldn't he eat the vegetarian tacos?",
       ["They were too spicy.", "They were cold.", "They were too small."], 0, passage=PASSAGE_EMAIL,
       expl="*The vegetarian tacos were so spicy that I couldn't eat them.*"),
    MC("e3", "reading", "Leia o e-mail do Sr. Lopez e responda.", "What does Mr. Lopez want?",
       ["A refund for the second charge.", "A free meal.", "To speak to the manager."], 0, passage=PASSAGE_EMAIL, expl="*I would like a refund for the second charge.*"),
    MC("e4", "grammar", "Como começa um e-mail de reclamação?", "___ to complain about my visit.", ["I am writing", "I write", "I wrote"], 0, "*I am writing to…*"),
    MC("e5", "grammar", "Complete a frase.", "The line was ___ long that I waited forty minutes.", ["so", "such", "such a"], 0, "*So* + adjetivo."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["You have to pay him back.", "You have to pay back him.", "You have to pay him."], 0, "Pronome no meio."),
    MC("e7", "vocabulary", "O que é *a grand opening*?", "Come to our grand opening on Saturday!", ["uma inauguração", "uma promoção", "um feriado"], 0, "*Grand opening* = inauguração."),
    FB("e8", "vocabulary", "Complete: \"Este molho está apimentado demais.\"", "This salsa is too [[1]] for me.", [["spicy", "hot"]], "*Spicy* = apimentado."),
    ORD("e9", "Monte a frase: \"Finalmente conseguimos a nossa licença da prefeitura.\"", sentence="t9l6-s1", distractors=["licenses"]),
    LS("e10", "Qual frase você ouviu?", "t9l6-s4", "choose_text",
       ["Do you have anything vegetarian?", "Do you have anything spicy?", "Is everything vegetarian?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l6-s6", "choose_translation",
       ["Por favor, aceite as nossas desculpas e este vale para uma refeição grátis.", "Por favor, pague a refeição com este vale.", "Desculpe, não aceitamos vales."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l6-s2", "dictation", accept=["The inspection is on Tuesday."], use=P),
]

LESSON = lesson(
    "intermediario-t9-l6", TOPIC, "Integração: o lançamento do food truck",
    "Revisão do Tópico com o e-mail de reclamação de um cliente, modelo da Writing Parte 1, e a conversa da turma para responder com desculpas, explicação e solução.",
    ["Entender e escrever um e-mail de reclamação no formato da Writing Parte 1", "Revisar so/such, phrasal verbs com pronome e question tags",
     "Responder a um cliente com desculpas e solução", "Falar de licenças, cardápio e inauguração"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
