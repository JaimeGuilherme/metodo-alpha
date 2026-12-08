from alpha import *

TOPIC = "pre-intermediario-t4"
LEX = ["electric"]  # "the electric bill", ensinado na tabela bill × check × account

ADS = [
    ("t4l5-ad-1", "Uptown: one bedroom, second floor. 1,250 dollars a month. Big kitchen, but the street is noisy. Twenty minutes from downtown by train.",
     "Uptown: um quarto, segundo andar. 1.250 dólares por mês. Cozinha grande, mas a rua é barulhenta. A vinte minutos do centro de trem.",
     "Uptown: one bedroom, second floor. Twelve hundred and fifty dollars a month. Big kitchen, but the street is noisy. Twenty minutes from downtown by train."),
    ("t4l5-ad-2", "Lincoln Park: one bedroom, third floor. 1,400 dollars a month. Very safe area, modern kitchen, air conditioning and a washing machine.",
     "Lincoln Park: um quarto, terceiro andar. 1.400 dólares por mês. Região muito segura, cozinha moderna, ar-condicionado e máquina de lavar.",
     "Lincoln Park: one bedroom, third floor. Fourteen hundred dollars a month. Very safe area, modern kitchen, air conditioning and a washing machine."),
    ("t4l5-ad-3", "Pilsen: big studio, first floor. 1,050 dollars a month with heat. Bright and quiet. Five minutes from the train.",
     "Pilsen: studio grande, primeiro andar. 1.050 dólares por mês com aquecimento. Claro e tranquilo. A cinco minutos do trem.",
     "Pilsen: big studio, first floor. One thousand and fifty dollars a month with heat. Bright and quiet. Five minutes from the train."),
]
PASSAGE_ADS = " ".join(t for _, t, _, _ in ADS)

SENTENCES = [
    S("t4l5-s1", "I can't choose. The three apartments are nice.", "Não consigo escolher. Os três apartamentos são legais.", highlight=["choose"]),
    S("t4l5-s2", "The owner offered a lower price.", "O dono ofereceu um preço mais baixo.", highlight=["offered", "lower"]),
    S("t4l5-s3", "How much is the electric bill in winter?", "Quanto é a conta de luz no inverno?", highlight=["bill"]),
    S("t4l5-s4", "A studio is one big room with a kitchen and a bathroom.", "Um studio é um cômodo grande com cozinha e banheiro."),
    S("t4l5-s5", "The studio in Pilsen is the cheapest, and it's closer to the train.", "O studio de Pilsen é o mais barato e fica mais perto do trem.",
      highlight=["the cheapest", "closer"]),
    S("t4l5-s6", "The apartment in Lincoln Park is the best, but it's too expensive.", "O apartamento de Lincoln Park é o melhor, mas é caro demais.",
      highlight=["the best", "too expensive"]),
    S("t4l5-s7", "Uptown isn't as quiet as Pilsen.", "Uptown não é tão tranquilo quanto Pilsen.", highlight=["isn't as quiet as"]),
    S("t4l5-s8", "Can I have the check, please?", "A conta, por favor.", highlight=["check"]),
]

SITUATIONS = [
    SIT("t4l5-d1", "Três anúncios",
        "Sábado, 27 de março. O Rafa lê em voz alta os três anúncios finais. Ouça a leitura.",
        [L(i, "rafa", t, tr, tts=tts) for i, t, tr, tts in ADS], 2),
    SIT("t4l5-d2", "A escolha",
        "Na mesma tarde, a Linda passa no apartamento da Bia, e os três discutem a escolha do Rafa.",
        [
            L("t4l5-d2-1", "rafa", "I can't choose. The three apartments are nice.", "Não consigo escolher. Os três apartamentos são legais."),
            L("t4l5-d2-2", "linda", "What's the safest area?", "Qual é a região mais segura?"),
            L("t4l5-d2-3", "bia", "Lincoln Park. It's the best apartment, but it's too expensive for Rafa.", "Lincoln Park. É o melhor apartamento, mas é caro demais para o Rafa."),
            L("t4l5-d2-4", "rafa", "Yes. And Uptown isn't as quiet as Pilsen.", "É. E Uptown não é tão tranquilo quanto Pilsen."),
            L("t4l5-d2-5", "linda", "And the studio in Pilsen?", "E o studio de Pilsen?"),
            L("t4l5-d2-6", "rafa", "It's the cheapest, and it's closer to the train. The owner offered a lower price, too.", "É o mais barato e fica mais perto do trem. E o dono ofereceu um preço mais baixo."),
            L("t4l5-d2-7", "linda", "Is the heat in the rent?", "O aquecimento está no aluguel?"),
            L("t4l5-d2-8", "rafa", "Yes. But how much is the electric bill?", "Está. Mas quanto é a conta de luz?",
              note="O Rafa quase disse *the electric account* (✗). Conta para pagar (luz, gás, internet) é **bill**. *Account* é conta no banco."),
            L("t4l5-d2-9", "linda", "In a studio, the bill is low. It's one big room!", "Num studio, a conta é baixa. É um cômodo só!"),
            L("t4l5-d2-10", "bia", "Rafa, did you choose?", "Rafa, você escolheu?"),
            L("t4l5-d2-11", "rafa", "Yes! I'm going to rent the studio in Pilsen!", "Escolhi! Vou alugar o studio de Pilsen!"),
            L("t4l5-d2-12", "linda", "Great! It's the best apartment for you.", "Ótimo! É o melhor apartamento para você."),
        ], 3),
    SIT("t4l5-d3", "A conta, por favor",
        "Para comemorar, a Bia e o Rafa jantam no restaurante da família do Sam.",
        [
            L("t4l5-d3-1", "bia", "That was the best dinner of the month!", "Esse foi o melhor jantar do mês!"),
            L("t4l5-d3-2", "rafa", "I agree. Sam, can I have the check, please?", "Concordo. Sam, a conta, por favor."),
            L("t4l5-d3-3", "sam", "No check today. Dinner is on me!", "Hoje não tem conta. O jantar é por minha conta!"),
            L("t4l5-d3-4", "rafa", "Really? Thank you, Sam!", "Sério? Obrigado, Sam!"),
        ], 1),
]

VOCAB = [
    V("v2-choose", "choose", "escolher", "verbo", "tʃuːz", "t4l5-s1", note="Irregular: *choose – chose – chosen*. O substantivo é *choice* (escolha)."),
    V("v2-offer", "offer", "oferecer; oferta", "verbo / substantivo", "ˈɔːfər", "t4l5-s2", note="Regular: *offered*. *Make an offer* = fazer uma proposta."),
    V("v2-bill", "bill", "conta (de luz, gás, internet)", "substantivo", "bɪl", "t4l5-s3",
      note="*The electric bill* = a conta de luz. No restaurante, o americano pede *the check*."),
    V("v2-studio", "studio", "quitinete, studio (apartamento de um cômodo)", "substantivo", "ˈstuːdioʊ", "t4l5-s4",
      note="Um cômodo com cozinha e banheiro. Pronúncia americana: \"STÚ-di-ou\"."),
]

GRAMMAR = [
    G("g-revisao-comparar", "Revisão: comparar e escolher", 6, [
        T("Na hora de escolher, as estruturas do Tópico aparecem juntas:\n\n"
          "- **comparativo** (2 coisas): *closer to the train*, *more expensive than*;\n"
          "- **superlativo** (3 ou mais): *the cheapest*, *the best*, *the safest area*;\n"
          "- **as…as** (igualdade): *Uptown isn't as quiet as Pilsen*;\n"
          "- **too** / **enough** (problema ou suficiente): *too expensive*, *big enough*."),
        TB(["Estrutura", "Exemplo"],
           [["comparativo", "closer to the train"], ["superlativo", "the cheapest"], ["as…as", "isn't as quiet as"], ["too", "too expensive"]]),
        EX("t4l5-s5"), EX("t4l5-s6"), EX("t4l5-s7"),
        WARN("✗ *the more cheap* → ✓ *the cheapest*\n\n✗ *It's the most good apartment* → ✓ *It's the best apartment*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-bill-check", "Bill, check ou account?", 4, [
        T("Três palavras para \"conta\":\n\n"
          "- **bill** = conta para pagar (luz, gás, internet, telefone): *the electric bill*;\n"
          "- **check** = conta do restaurante (americano): *Can I have the check, please?*;\n"
          "- **account** = conta no banco ou num site: *a bank account*."),
        TB(["Palavra", "Onde", "Exemplo"],
           [["bill", "luz, gás, internet", "the electric bill"], ["check", "restaurante", "Can I have the check?"], ["account", "banco, site", "a bank account"]]),
        EX("t4l5-s3"), EX("t4l5-s8"),
        WARN("✗ *the electric account* → ✓ *the electric bill*"),
        CULT("Nos anúncios americanos, *studio* é o apartamento de um cômodo só, e *one bedroom* tem sala e quarto separados. Antes de alugar, é comum pagar um depósito e mostrar comprovante de renda."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia os anúncios e responda.", "What apartment is the cheapest?", ["The studio in Pilsen.", "The apartment in Uptown.", "The apartment in Lincoln Park."], 0,
       passage=PASSAGE_ADS, expl="Pilsen: 1.050 dólares, o menor preço dos três."),
    MC("e2", "reading", "Leia os anúncios e responda.", "What apartment has air conditioning?", ["The apartment in Lincoln Park.", "The studio in Pilsen.", "The apartment in Uptown."], 0,
       passage=PASSAGE_ADS, expl="*Modern kitchen, air conditioning and a washing machine.*"),
    MC("e3", "reading", "Leia os anúncios e responda.", "Is the studio in Pilsen farther from the train than the apartment in Uptown?",
       ["No. It's closer to the train.", "Yes. It's farther.", "They are the same."], 0, passage=PASSAGE_ADS,
       expl="Pilsen fica a cinco minutos do trem."),
    MC("e4", "grammar", "Complete: \"o melhor apartamento\".", "It's ___ apartment, but it's too expensive.", ["the best", "the most good", "the better"], 0,
       "*Good → better → the best*."),
    MC("e5", "vocabulary", "Complete: \"a conta de luz\".", "How much is the electric ___ in winter?", ["bill", "account", "check"], 0, "Conta para pagar: **bill**."),
    MC("e6", "vocabulary", "No restaurante, o americano pede…", "Can I have the ___, please?", ["check", "bill account", "account"], 0, "No restaurante: *the check*."),
    MC("e7", "vocabulary", "O que significa *choose*?", "I can't choose. The three apartments are nice.", ["escolher", "mudar", "alugar"], 0, "*Choose* = escolher."),
    FB("e8", "vocabulary", "Complete com o passado de *offer*.", "The owner [[1]] a lower price.", [["offered"]], "*Offer* é regular: **offered**."),
    ORD("e9", "Monte a frase: \"Uptown não é tão tranquilo quanto Pilsen.\"", sentence="t4l5-s7", distractors=["than"]),
    LS("e10", "Qual frase você ouviu?", "t4l5-d2-11", "choose_text",
       ["Yes! I'm going to rent the studio in Pilsen!", "Yes! I rented the studio in Pilsen!", "Yes! I'm going to rent the apartment in Uptown!"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t4l5-s5", "choose_translation",
       ["O studio de Pilsen é o mais barato e fica mais perto do trem.", "O studio de Pilsen é mais caro, mas fica perto do trem.",
        "O studio de Pilsen é o mais barato, mas fica longe do trem."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l5-s1", "dictation", accept=["I can't choose. The three apartments are nice.", "I cannot choose. The three apartments are nice."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t4-l5", TOPIC, "Integração: escolhendo o apartamento do Rafa",
    "Revisão do Tópico com três anúncios e a conversa da escolha: comparativo, superlativo, as…as, too/enough e bill × check × account.",
    ["Ler e comparar anúncios de apartamento", "Usar comparativo e superlativo juntos para escolher",
     "Diferenciar bill, check e account", "Acompanhar uma conversa longa sobre uma decisão"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
