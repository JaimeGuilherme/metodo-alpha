from alpha import *

TOPIC = "basico-t6"

SENTENCES = [
    S("t6l5-s1", "Can I have the menu, please?", "Pode me trazer o cardápio, por favor?", literal="Posso ter o cardápio, por favor?"),
    S("t6l5-s2", "We'd like to order, please.", "A gente gostaria de pedir, por favor.", highlight=["We'd like to order"]),
    S("t6l5-s3", "Can I have a glass of water, please?", "Pode me trazer um copo de água, por favor?", highlight=["a glass of"]),
    S("t6l5-s4", "The food is delicious!", "A comida está deliciosa!"),
    S("t6l5-s5", "Can we have the check, please?", "Pode trazer a conta, por favor?", highlight=["the check"]),
    S("t6l5-s6", "Is the tip in the check? No, it isn't.", "A gorjeta está na conta? Não, não está."),
    S("t6l5-s7", "We pay at the table.", "A gente paga na mesa."),
    S("t6l5-s8", "Sam's family has a Mexican restaurant on Main Street.", "A família do Sam tem um restaurante mexicano na Main Street."),
    S("t6l5-s9", "On Sunday, Sam is a waiter at his family's restaurant.", "No domingo, o Sam é garçom no restaurante da família."),
]

MENU = ("Rivera's Mexican Restaurant, Main Street. Menu: Tacos (three): $9.50. Chicken and rice: $12.00. "
        "Fish tacos: $11.00. Vegetables and rice: $10.00. Drinks: Water: free. Apple juice: $3.00. Coffee: $2.50.")

SITUATIONS = [
    SIT("t6l5-d1", "Jantar no restaurante do Sam",
        "Domingo à noite. A Bia, o Rafa e a Emma vão jantar no restaurante mexicano da família do Sam, que trabalha de garçom aos domingos.",
        [
            L("t6l5-d1-1", "sam", "Good evening! Welcome to my family's restaurant!", "Boa noite! Bem-vindos ao restaurante da minha família!"),
            L("t6l5-d1-2", "bia", "Hi, Sam! Can we have the menu, please?", "Oi, Sam! Pode trazer o cardápio, por favor?"),
            L("t6l5-d1-3", "sam", "Here you are. Would you like some water?", "Aqui está. Querem água?"),
            L("t6l5-d1-4", "emma", "Yes, please. Three glasses of water.", "Queremos, sim. Três copos de água."),
            L("t6l5-d1-5", "sam", "OK. What would you like to eat?", "Beleza. O que vocês vão querer comer?"),
            L("t6l5-d1-6", "emma", "I'd like the vegetables and rice, please. I don't eat meat.", "Eu queria o arroz com legumes, por favor. Eu não como carne."),
            L("t6l5-d1-7", "rafa", "And I'd like the chicken and rice.", "E eu queria o frango com arroz."),
            L("t6l5-d1-8", "bia", "I'd like the tacos, please.", "Eu queria os tacos, por favor."),
            L("t6l5-d1-9", "sam", "Would you like a drink?", "Querem alguma bebida?"),
            L("t6l5-d1-10", "rafa", "An apple juice, please.", "Um suco de maçã, por favor."),
            L("t6l5-d1-11", "rafa", "Sam, the food is delicious!", "Sam, a comida está deliciosa!"),
        ], 3),
    SIT("t6l5-d2", "A conta",
        "Fim do jantar. O Rafa pede a conta pela primeira vez nos EUA.",
        [
            L("t6l5-d2-1", "rafa", "Sam, can we have the check, please?", "Sam, pode trazer a conta, por favor?",
              note="O Rafa quase pediu *the account*. *Account* é conta de banco; a conta do restaurante é **check** (no Reino Unido, *bill*)."),
            L("t6l5-d2-2", "sam", "Here you are. It's $34.50.", "Aqui está. Dá 34,50.", tts="Here you are. It's thirty-four fifty."),
            L("t6l5-d2-3", "rafa", "Is the tip in the check?", "A gorjeta está na conta?"),
            L("t6l5-d2-4", "emma", "No, it isn't. We pay the tip, too.", "Não, não está. A gente paga a gorjeta também."),
            L("t6l5-d2-5", "bia", "Thank you, Sam! The tacos are delicious!", "Obrigada, Sam! Os tacos estão deliciosos!"),
            L("t6l5-d2-6", "sam", "Thank you! Good night!", "Obrigado! Boa noite!"),
        ], 2),
]

VOCAB = [
    V("v-menu", "menu", "cardápio", "substantivo", "ˈmenjuː", "t6l5-s1", note="\"MÉ-niu\"."),
    V("v-order", "order", "pedir (no restaurante); pedido", "verbo / substantivo", "ˈɔːrdɚ", "t6l5-s2",
      note="*I'd like to order* = eu gostaria de fazer o pedido. Para pedir um favor, o verbo é outro (*ask*, T5)."),
    V("v-glass", "glass", "copo (de vidro)", "substantivo", "ɡlæs", "t6l5-s3",
      note="*A glass of water* = um copo de água. No plural, *glasses* também quer dizer óculos (T2)."),
    V("v-check", "check", "conta (do restaurante)", "substantivo", "tʃek", "t6l5-s5",
      note="No Reino Unido, *bill*. ✗ *the account* (conta de banco)."),
    V("v-tip", "tip", "gorjeta; dica", "substantivo", "tɪp", "t6l5-s6", note="Nos EUA, a gorjeta não vem na conta: o cliente acrescenta."),
    V("v-pay", "pay", "pagar", "verbo", "peɪ", "t6l5-s7", note="*Pay the check*, *pay the tip* (sem preposição). 3ª pessoa: *she pays*."),
    V("v-delicious", "delicious", "delicioso", "adjetivo", "dɪˈlɪʃəs", "t6l5-s4", note="\"di-LÍ-chəs\": o *ci* soa como *ch*."),
]

GRAMMAR = [
    G("g-restaurante", "No restaurante: do cardápio à conta", 6, [
        T("Um jantar inteiro cabe em poucas frases que você já conhece:\n\n"
          "1. Pedir o cardápio: **Can I have the menu, please?** (com mais gente: **Can we have…?**)\n"
          "2. Avisar que vai pedir: **We'd like to order, please.**\n"
          "3. Pedir o prato: **I'd like the chicken and rice, please.** (com *the*: é o prato do cardápio)\n"
          "4. Responder às ofertas: *Would you like a drink?* → **An apple juice, please.**\n"
          "5. Pedir a conta: **Can we have the check, please?**"),
        EX("t6l5-s1"), EX("t6l5-s2"), EX("t6l5-s3"), EX("t6l5-s5"),
        WARN("- ✗ *Can we have the account?* → ✓ *Can we have the **check**?*\n- ✗ *I'd like a chicken and rice.* → ✓ *I'd like **the** chicken and rice.* (o prato do cardápio)"),
    ], practice=["e1", "e2", "e7"]),
    G("g-gorjeta", "Pagar e dar gorjeta nos EUA", 4, [
        T("Num restaurante com garçom, você pede a conta e paga **na mesa** (*We pay at the table*), em geral com cartão. A conta traz o imposto, mas **não** a gorjeta: você escreve o valor dela no recibo."),
        EX("t6l5-s6"), EX("t6l5-s7"),
        CULT("A gorjeta (*tip*) nos EUA é praticamente obrigatória em restaurantes com garçom: de **15% a 20%** da conta. Ela é parte do salário do garçom. Água da torneira é de graça (*free*), e o garçom costuma encher o copo de novo sem você pedir."),
        TIP("**Pronúncia:** *check* começa com \"tch\" (/tʃ/), como *cheese* e *chicken*. E *delicious* tem a sílaba forte no meio: \"di-LÍ-chəs\"."),
    ], practice=["e8", "e9"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "No restaurante, como se pede a conta?", "Escolha o pedido.",
       ["Can we have the check, please?", "Can we have the account, please?", "Can we have the count, please?"], 0, "*Account* é conta de banco."),
    FB("e2", "vocabulary", "Complete: \"Pode me trazer um copo de água, por favor?\"", "Can I have a [[1]] of water, please?", [["glass"]]),
    MC("e3", "vocabulary", "O que significa *tip* no restaurante?", "the tip", ["gorjeta", "conta", "cardápio"], 0),
    MC("e4", "reading", "Leia o cardápio e responda.", "How much is the chicken and rice?", ["Twelve dollars.", "Nine fifty.", "Ten dollars."], 0, passage=MENU),
    MC("e5", "reading", "Leia o cardápio. A Emma não come carne nem peixe. O que ela pede?", "What does Emma order?",
       ["The vegetables and rice.", "The chicken and rice.", "The fish tacos."], 0, passage=MENU),
    MC("e6", "reading", "Leia o cardápio e responda.", "How much is the water?", ["It's free.", "It's three dollars.", "It's two fifty."], 0, passage=MENU),
    FB("e7", "vocabulary", "Complete: \"A gente gostaria de pedir, por favor.\"", "We'd like to [[1]], please.", [["order"]]),
    MC("e8", "grammar", "Complete a frase.", "In the United States, people ___ the tip at the table.", ["pay", "pays", "to pay"], 0, "*People* é plural → *pay*."),
    MC("e9", "grammar", "O Rafa pergunta: *Is the tip in the check?* Não está. Responda.", "Is the tip in the check?",
       ["No, it isn't.", "No, it doesn't.", "No, it not."], 0),
    LS("e10", "Qual frase você ouviu?", "t6l5-d1-6", "choose_text",
       ["I'd like the vegetables and rice, please. I don't eat meat.", "I'd like the chicken and rice, please. I don't eat fish.",
        "I like the vegetables and rice. I don't eat meat."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l5-s4", "choose_translation",
       ["A comida está deliciosa!", "A comida está barata!", "A comida é mexicana!"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l5-s1", "dictation", accept=["Can I have the menu, please?"]),
    ORD("e13", "Monte a frase: \"A família do Sam tem um restaurante mexicano na Main Street.\"", sentence="t6l5-s8", use=P),
]

LESSON = lesson(
    "basico-t6-l5", TOPIC, "Integração: jantar no restaurante",
    "Um jantar no restaurante mexicano da família do Sam: pedir o cardápio, fazer o pedido, ler os preços e pagar a conta com a gorjeta.",
    ["Pedir o cardápio, fazer o pedido e pedir a conta", "Ler um cardápio com preços em dólar",
     "Entender como funciona a gorjeta nos EUA"],
    25, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
