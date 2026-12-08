from alpha import *

TOPIC = "basico-t6"

SENTENCES = [
    S("t6l4-s1", "We need some milk.", "A gente precisa de leite.", highlight=["need"]),
    S("t6l4-s2", "How many bananas do we need?", "Quantas bananas a gente precisa?", highlight=["How many"]),
    S("t6l4-s3", "How much money do you have?", "Quanto dinheiro você tem?", highlight=["How much money"]),
    S("t6l4-s4", "I buy fruit and vegetables on Saturday.", "Eu compro frutas e legumes no sábado."),
    S("t6l4-s5", "A bottle of water, please.", "Uma garrafa de água, por favor.", highlight=["A bottle of"]),
    S("t6l4-s6", "There are two cans of tomatoes in the kitchen.", "Tem duas latas de tomate na cozinha.", highlight=["cans of"]),
    S("t6l4-s7", "Linda buys a box of cookies twice a month.", "A Linda compra uma caixa de biscoitos duas vezes por mês.", highlight=["a box of"]),
    S("t6l4-s8", "Emma doesn't eat meat.", "A Emma não come carne."),
    S("t6l4-s9", "We don't need any potatoes.", "A gente não precisa de batata."),
    S("t6l4-s10", "How much is a bottle of juice?", "Quanto custa uma garrafa de suco?"),
    S("t6l4-s11", "Do we need any bread? No, we don't.", "A gente precisa de pão? Não, não precisa."),
    S("t6l4-s12", "How many cans of tomatoes do we need?", "De quantas latas de tomate a gente precisa?"),
    S("t6l4-s13", "Sam buys meat and vegetables for the restaurant.", "O Sam compra carne e legumes para o restaurante."),
]

SITUATIONS = [
    SIT("t6l4-d1", "A lista de compras",
        "Domingo de manhã, no supermercado perto do metrô. A Bia está com a lista; o Rafa empurra o carrinho.",
        [
            L("t6l4-d1-1", "bia", "OK, Rafa. We need some milk, some bread and some fruit.", "Bom, Rafa. A gente precisa de leite, pão e frutas."),
            L("t6l4-d1-2", "rafa", "How many bananas do we need?", "Quantas bananas a gente precisa?"),
            L("t6l4-d1-3", "bia", "Six.", "Seis."),
            L("t6l4-d1-4", "rafa", "And how much milk?", "E quanto de leite?"),
            L("t6l4-d1-5", "bia", "One bottle.", "Uma garrafa."),
            L("t6l4-d1-6", "rafa", "Do we need any meat?", "A gente precisa de carne?"),
            L("t6l4-d1-7", "bia", "Yes, we do. Chicken for dinner. And two cans of tomatoes.", "Precisa, sim. Frango para o jantar. E duas latas de tomate."),
            L("t6l4-d1-8", "rafa", "How much money do you have?", "Quanto dinheiro você tem?",
              note="O Rafa quase disse *How many money?*. *Money* é incontável: a pergunta é com *How much*."),
            L("t6l4-d1-9", "bia", "Forty dollars. That's OK.", "Quarenta dólares. Dá."),
        ], 2),
    SIT("t6l4-d2", "A Linda no supermercado",
        "No mesmo supermercado, a Bia encontra a Linda com um carrinho cheio.",
        [
            L("t6l4-d2-1", "bia", "Hi, Linda! What do you need today?", "Oi, Linda! Do que você precisa hoje?"),
            L("t6l4-d2-2", "linda", "I need some fruit and a box of cookies. They're for my son and his children.",
              "Preciso de frutas e de uma caixa de biscoitos. São para o meu filho e os filhos dele."),
            L("t6l4-d2-3", "bia", "How many children does he have?", "Quantos filhos ele tem?"),
            L("t6l4-d2-4", "linda", "Two. Leo and Mia.", "Dois. O Leo e a Mia."),
            L("t6l4-d2-5", "bia", "Do they eat vegetables?", "Eles comem legumes?"),
            L("t6l4-d2-6", "linda", "Leo eats vegetables. Mia only eats bananas!", "O Leo come legumes. A Mia só come banana!"),
        ], 2),
]

VOCAB = [
    V("v-buy", "buy", "comprar", "verbo", "baɪ", "t6l4-s4", note="Soa igual a *bye* (tchau): \"bái\". 3ª pessoa: *she buys*."),
    V("v-need", "need", "precisar (de)", "verbo", "niːd", "t6l4-s1", note="Sem preposição: *I need milk* (✗ *I need of milk*)."),
    V("v-money", "money", "dinheiro", "substantivo (incontável)", "ˈmʌni", "t6l4-s3", note="Incontável: *How much money?* (✗ *How many money?*). Soa \"MÂ-ni\"."),
    V("v-bottle", "bottle", "garrafa", "substantivo", "ˈbɑːɾəl", "t6l4-s5", note="O *tt* vira um *r* rápido no americano: \"BÁ-dəl\"."),
    V("v-can", "can", "lata", "substantivo", "kæn", "t6l4-s6", note="*A can of tomatoes* = uma lata de tomate. O verbo *can* (poder) é outra palavra, no Tópico 8."),
    V("v-box", "box", "caixa", "substantivo", "bɑːks", "t6l4-s7", note="Plural com -es: *boxes*."),
    V("v-fruit", "fruit", "fruta, frutas", "substantivo", "fruːt", "t6l4-s4", note="Em geral, incontável: *some fruit*, *I eat fruit*."),
    V("v-vegetables", "vegetables", "legumes e verduras", "substantivo (plural)", "ˈvedʒtəbəlz", "t6l4-s4",
      note="Três sílabas: \"VÉDJ-tə-bəls\". Não confunda com *vegetarian* (vegetariano)."),
    V("v-meat", "meat", "carne", "substantivo (incontável)", "miːt", "t6l4-s8", note="Soa igual a *meet* (conhecer): \"mít\"."),
    V("v-banana", "banana", "banana", "substantivo", "bəˈnænə", "t6l4-s2", note="Sílaba forte no meio, com /æ/: \"bə-NÉ-nə\"."),
    V("v-tomato", "tomato", "tomate", "substantivo", "təˈmeɪɾoʊ", "t6l4-s6", note="Plural com -es: *tomatoes*. No americano: \"tə-MÊI-dou\"."),
    V("v-potato", "potato", "batata", "substantivo", "pəˈteɪɾoʊ", "t6l4-s9", note="Plural com -es: *potatoes*."),
]

GRAMMAR = [
    G("g-much-many", "How many × How much", 6, [
        T("As duas perguntas significam \"quanto(s)\". A escolha depende do substantivo:\n\n"
          "- **How many** + contável no plural: *How many bananas?* *How many children?*\n"
          "- **How much** + incontável: *How much milk?* *How much money?*\n\n"
          "Você já conhece *How much is it?* (preço, T6-l3): é o mesmo *much*, porque *money* é incontável."),
        TB(["How many (contável)", "How much (incontável)"], [["How many bananas?", "How much milk?"], ["How many eggs?", "How much water?"], ["How many cans?", "How much money?"]]),
        EX("t6l4-s2"), EX("t6l4-s3"), EX("t6l4-s12"),
        WARN("- ✗ *How many money?* → ✓ *How much money?*\n- ✗ *How much bananas?* → ✓ *How many bananas?*"),
    ], practice=["e1", "e2", "e6"]),
    G("g-embalagens", "A bottle of, a can of, a box of", 5, [
        T("Para contar um incontável, conte a **embalagem**: *a bottle of water*, *a box of cookies*, *two bottles of juice*. O plural vai na embalagem.\n\n"
          "Palavras terminadas em **-o** depois de consoante costumam fazer o plural com **-es**: *tomatoes*, *potatoes*. (Exceção do T2: *photos*.)"),
        PAT("Embalagem", "<a / two / three>", "<bottle / can / box>", "of", "<item>"),
        EX("t6l4-s5"), EX("t6l4-s6"), EX("t6l4-s7"),
        WARN("- ✗ *two waters* (no mercado) → ✓ *two bottles of water*\n- ✗ *tomatos* → ✓ *tomatoes*\n- ✗ *a bottle water* → ✓ *a bottle **of** water*"),
        TIP("**Pronúncia:** no americano, o *t* entre vogais vira um *r* rápido: *bottle* \"BÁ-dəl\", *tomato* \"tə-MÊI-dou\", *potato* \"pə-TÊI-dou\"."),
    ], practice=["e3", "e4"]),
    G("g-need", "Need e buy com some/any", 4, [
        T("**Need** (precisar) e **buy** (comprar) vêm direto antes da coisa, **sem preposição**. Com eles, vale a regra de sempre: *some* na afirmativa, *any* na negativa e na pergunta.\n\n"
          "- *We need **some** milk.*\n- *We don't need **any** potatoes.*\n- *Do we need **any** bread?*"),
        EX("t6l4-s1"), EX("t6l4-s9"), EX("t6l4-s11"), EX("t6l4-s13"),
        WARN("- ✗ *I need of milk.* → ✓ *I need milk.* (\"precisar **de**\" não leva preposição em inglês)"),
        CULT("Nos supermercados americanos (*grocery stores*), é comum ter caixas de autoatendimento (*self-checkout*), e a sacola pode ser cobrada. Lembre: o imposto (*sales tax*) é somado no caixa."),
    ], practice=["e5", "e8"]),
]

LIST = "Bia's list: We need some milk, six bananas and two cans of tomatoes. We don't need any bread."

EXERCISES = [
    MC("e1", "grammar", "Complete a pergunta.", "How ___ apples do we need?", ["many", "much", "a lot"], 0, "*Apples* é contável no plural → *How many*."),
    MC("e2", "grammar", "Complete a pergunta.", "How ___ money do you have?", ["much", "many", "a lot"], 0, "*Money* é incontável → *How much*."),
    FB("e3", "grammar", "Complete: \"Uma garrafa de água, por favor.\"", "A [[1]] of water, please.", [["bottle"]]),
    MC("e4", "grammar", "Qual é o plural certo de *tomato*?", "two ___", ["tomatoes", "tomatos", "tomato"], 0),
    FB("e5", "grammar", "Complete: \"A gente não precisa de batata.\"", "We don't need [[1]] potatoes.", [["any"]]),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["How much money do you have?", "How many money do you have?", "How much moneys do you have?"], 0),
    MC("e7", "vocabulary", "O que significa *vegetables*?", "fruit and vegetables", ["legumes e verduras", "vegetarianos", "frutas"], 0),
    FB("e8", "grammar", "Complete com *buy*: \"A Linda compra uma caixa de biscoitos duas vezes por mês.\"", "Linda [[1]] a box of cookies twice a month.", [["buys"]]),
    ORD("e9", "Monte a pergunta: \"Quantas bananas a gente precisa?\"", sentence="t6l4-s2"),
    LS("e10", "Qual frase você ouviu?", "t6l4-s1", "choose_text", ["We need some milk.", "We need some meat.", "We don't need any milk."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l4-s8", "choose_translation",
       ["A Emma não come carne.", "A Emma não compra carne.", "A Emma come muita carne."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l4-s10", "dictation", accept=["How much is a bottle of juice?"]),
    MC("e13", "reading", "Leia a lista e responda.", "How many bananas do they need?", ["Six.", "Two.", "They don't need any."], 0, passage=LIST),
]

LESSON = lesson(
    "basico-t6-l4", TOPIC, "No supermercado",
    "How much × How many, as embalagens (a bottle of, a can of, a box of), frutas, legumes e carne, e need/buy com some/any.",
    ["Escolher entre How much e How many", "Contar incontáveis pela embalagem: a bottle of, a can of, a box of",
     "Fazer a lista de compras com need, buy, some e any"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
