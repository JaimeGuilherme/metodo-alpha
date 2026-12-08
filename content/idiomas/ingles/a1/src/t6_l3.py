from alpha import *

TOPIC = "basico-t6"

SENTENCES = [
    S("t6l3-s1", "The bag is sixty dollars.", "A bolsa custa sessenta dólares.", literal="A bolsa é sessenta dólares."),
    S("t6l3-s2", "The laptop is a thousand dollars.", "O laptop custa mil dólares."),
    S("t6l3-s3", "How much is this cup? It's four dollars.", "Quanto custa esta xícara? Custa quatro dólares.", highlight=["How much is"]),
    S("t6l3-s4", "How much are these apples? They're ninety cents.", "Quanto custam estas maçãs? Custam noventa centavos.", highlight=["How much are"]),
    S("t6l3-s5", "How much does it cost?", "Quanto custa?", highlight=["does it cost"]),
    S("t6l3-s6", "It costs seventy dollars.", "Custa setenta dólares."),
    S("t6l3-s7", "The price is a hundred twenty dollars.", "O preço é cento e vinte dólares."),
    S("t6l3-s8", "That umbrella is really expensive.", "Aquele guarda-chuva é muito caro."),
    S("t6l3-s9", "The coffee is cheap here.", "O café é barato aqui."),
    S("t6l3-s10", "Eighty dollars? That's expensive!", "Oitenta dólares? Que caro!", literal="Oitenta dólares? Isso é caro!"),
    S("t6l3-s11", "The sandwich is $6.50.", "O sanduíche custa 6,50 dólares.", tts="The sandwich is six fifty."),
    S("t6l3-s12", "Rafa's bike is two hundred dollars.", "A bicicleta do Rafa custa duzentos dólares."),
    S("t6l3-s13", "The tea is a dollar seventy-five.", "O chá custa um dólar e setenta e cinco."),
]

SITUATIONS = [
    SIT("t6l3-d1", "Um computador para o Rafa",
        "Sábado à tarde, numa loja de eletrônicos. O Rafa precisa de um computador para o trabalho novo, e a Bia vai junto.",
        [
            L("t6l3-d1-1", "rafa", "Bia, how much is this computer?", "Bia, quanto custa este computador?",
              note="O Rafa quase disse *How much costs this computer?*, tradução de \"quanto custa\". Em inglês: *How much **is** it?* ou *How much **does** it **cost**?*"),
            L("t6l3-d1-2", "bia", "It's nine hundred ninety-nine dollars.", "Custa novecentos e noventa e nove dólares."),
            L("t6l3-d1-3", "rafa", "Nine hundred…? That's expensive!", "Novecentos…? Que caro!"),
            L("t6l3-d1-4", "bia", "That computer is cheap. It's four hundred dollars.", "Aquele computador é barato. Custa quatrocentos dólares."),
            L("t6l3-d1-5", "rafa", "And how much are these bags?", "E quanto custam estas mochilas?"),
            L("t6l3-d1-6", "bia", "They're sixty dollars.", "Custam sessenta dólares."),
        ], 2),
    SIT("t6l3-d2", "A conta no café",
        "Segunda de manhã. A Emma passa no café do Sam antes do trabalho.",
        [
            L("t6l3-d2-1", "emma", "Sam, how much is a large coffee?", "Sam, quanto custa um café grande?"),
            L("t6l3-d2-2", "sam", "It's $4.50.", "Custa 4,50.", tts="It's four fifty."),
            L("t6l3-d2-3", "emma", "And how much are the cookies?", "E quanto custam os biscoitos?"),
            L("t6l3-d2-4", "sam", "They're $1.75.", "Custam 1,75.", tts="They're a dollar seventy-five."),
            L("t6l3-d2-5", "emma", "A large coffee and two cookies, please.", "Um café grande e dois biscoitos, por favor."),
            L("t6l3-d2-6", "sam", "That's eight dollars.", "Dá oito dólares."),
            L("t6l3-d2-7", "emma", "Here you are.", "Aqui está."),
        ], 2),
]

VOCAB = [
    V("v-sixty", "sixty", "sessenta", "numeral", "ˈsɪksti", "t6l3-s1", note="*SIX-ty* (sílaba forte no começo) × *six-TEEN* (16, forte no fim)."),
    V("v-seventy", "seventy", "setenta", "numeral", "ˈsevənti", "t6l3-s6"),
    V("v-eighty", "eighty", "oitenta", "numeral", "ˈeɪɾi", "t6l3-s10", note="O *gh* é mudo e o *t* vira *r* rápido: \"ÊI-di\"."),
    V("v-ninety", "ninety", "noventa", "numeral", "ˈnaɪnti", "t6l3-s4", note="Escreve-se com *e*: *ninety* (mas *nineteen*, *ninth*)."),
    V("v-hundred", "hundred", "cem; centena", "numeral", "ˈhʌndrəd", "t6l3-s7",
      note="*A hundred* ou *one hundred* = 100. Sem -s depois de número: *two hundred*. O *h* é aspirado."),
    V("v-thousand", "thousand", "mil", "numeral", "ˈθaʊzənd", "t6l3-s2", note="*A thousand* = 1,000. Começa com /θ/ (língua entre os dentes)."),
    V("v-dollar", "dollar", "dólar", "substantivo", "ˈdɑːlɚ", "t6l3-s1", note="Símbolo antes do número: *$60*. Informal: *bucks* (*sixty bucks*)."),
    V("v-cent", "cent", "centavo", "substantivo", "sent", "t6l3-s4", note="*Ninety cents* = 90¢ = $0.90."),
    V("v-cost", "cost", "custar", "verbo", "kɑːst", "t6l3-s6", note="*How much does it cost?* → *It costs…* Mais comum ainda: *How much is it?*"),
    V("v-price", "price", "preço", "substantivo", "praɪs", "t6l3-s7"),
    V("v-expensive", "expensive", "caro", "adjetivo", "ɪkˈspensɪv", "t6l3-s8", note="Sílaba forte no meio: \"iks-PÉN-siv\"."),
    V("v-cheap", "cheap", "barato", "adjetivo", "tʃiːp", "t6l3-s9", note="\"tchíp\", com *i* longo. Não confunda com *chip*."),
]

GRAMMAR = [
    G("g-numeros-grandes", "Números de 60 a 1,000", 6, [
        T("As dezenas seguem o padrão de *thirty*, *forty*, *fifty* (T4): **sixty**, **seventy**, **eighty**, **ninety**. "
          "Para as centenas, diga o número + **hundred**, sem -s: *two hundred*, *nine hundred*. Depois vem o resto, como uma dezena comum: *nine hundred ninety-nine*.\n\n"
          "No inglês americano, o *and* entre a centena e a dezena é opcional (*a hundred twenty* ou *a hundred and twenty*); no britânico, ele é obrigatório."),
        TB(["Número", "Em inglês"], [["60, 70, 80, 90", "sixty, seventy, eighty, ninety"], ["100", "a hundred / one hundred"], ["120", "a hundred twenty"],
                                     ["300", "three hundred"], ["999", "nine hundred ninety-nine"], ["1,000", "a thousand / one thousand"], ["2,500", "two thousand five hundred"]]),
        EX("t6l3-s7"), EX("t6l3-s12"), EX("t6l3-s2"),
        WARN("- ✗ *two hundreds dollars* → ✓ *two hundred dollars*\n- ✗ *two thousands* → ✓ *two thousand*\n"
             "- Atenção à pontuação: nos EUA, o **ponto** separa os centavos e a **vírgula** separa os milhares. *$1,000* = mil dólares; *$4.50* = quatro dólares e cinquenta centavos."),
        TIP("**Pronúncia:** como no T4, a sílaba forte separa os pares: *SIX-ty* (60) × *six-TEEN* (16), *EIGH-ty* (80) × *eigh-TEEN* (18). Na dúvida, o vendedor entende se você disser os algarismos: *six, zero*."),
    ], practice=["e1", "e2", "e5"]),
    G("g-how-much", "How much is it? / How much are they?", 5, [
        T("Para perguntar o preço, use **How much** + *be*. O verbo concorda com a coisa:\n\n"
          "- Uma coisa: **How much is** this cup? → **It's** four dollars.\n- Várias coisas: **How much are** these apples? → **They're** ninety cents.\n\n"
          "Também existe **How much does it cost?** → *It costs…*"),
        PAT("Uma coisa", "How much is", "<this / the + item>", "?"),
        PAT("Várias coisas", "How much are", "<these / the + itens>", "?"),
        EX("t6l3-s3"), EX("t6l3-s4"), EX("t6l3-s5"), EX("t6l3-s6"),
        WARN("- ✗ *How much costs it?* → ✓ *How much is it?* / *How much does it cost?*\n- ✗ *How much is these apples?* → ✓ *How much **are** these apples?*"),
    ], practice=["e3", "e4", "e6"]),
    G("g-precos", "Como ler preços", 4, [
        T("No dia a dia, o preço é lido em dois blocos, sem dizer *dollars* e *cents*: *$6.50* = **six fifty**; *$4.50* = **four fifty**. "
          "No modo completo: *six dollars and fifty cents*.\n\n*$1.75* = **a dollar seventy-five**. Só centavos: *90¢* = **ninety cents**."),
        EX("t6l3-s11"), EX("t6l3-s13"),
        CULT("Nos EUA, o preço da etiqueta quase nunca inclui o imposto (*sales tax*): ele é somado no caixa e muda de estado para estado. Em Chicago, fica acima de 10%. Então, *$10.00* na prateleira vira mais de 11 dólares na hora de pagar."),
    ], practice=["e9", "e7", "e8"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Como se diz 80 em inglês?", "80", ["eighty", "eighteen", "eight hundred"], 0),
    MC("e2", "grammar", "Qual está correto?", "$200", ["two hundred dollars", "two hundreds dollars", "two hundred dollar"], 0, "Depois de número, *hundred* fica sem -s."),
    FB("e3", "grammar", "Complete: \"Quanto custa esta xícara?\"", "How much [[1]] this cup?", [["is"]]),
    MC("e4", "grammar", "Complete a pergunta.", "How much ___ these apples?", ["are", "is", "does"], 0, "*These apples* é plural → *are*."),
    LS("e5", "Qual frase você ouviu?", "t6l3-s1", "choose_text", ["The bag is sixty dollars.", "The bag is sixteen dollars.", "The bag is six dollars."], 0,
       "*SIX-ty*: a sílaba forte vem no começo."),
    MC("e6", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.", ["How much does it cost?", "How much costs it?", "How much it costs?"], 0),
    FB("e7", "vocabulary", "Complete: \"Aquele guarda-chuva é muito caro.\"", "That umbrella is really [[1]].", [["expensive"]]),
    MC("e8", "vocabulary", "Qual é o contrário de *expensive*?", "expensive ≠ ___", ["cheap", "price", "cent"], 0),
    MC("e9", "vocabulary", "Como se lê *$6.50* no dia a dia?", "$6.50", ["six fifty", "six point fifty", "sixty-five"], 0),
    MC("e10", "reading", "Nos EUA, o que significa *$1,000*?", "$1,000", ["mil dólares", "um dólar", "um dólar e zero centavos"], 0,
       "Nos EUA, a vírgula separa os milhares."),
    LS("e11", "O que significa a frase que você ouviu?", "t6l3-s2", "choose_translation",
       ["O laptop custa mil dólares.", "O laptop custa cem dólares.", "O laptop custa dez dólares."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l3-s12", "dictation", accept=["Rafa's bike is two hundred dollars.", "Rafa's bike is $200."]),
    ORD("e13", "Monte a frase: \"Quanto custam estas maçãs? Custam noventa centavos.\"", sentence="t6l3-s4", use=P),
]

LESSON = lesson(
    "basico-t6-l3", TOPIC, "Números grandes e preços",
    "As dezenas de 60 a 90, centenas e milhares, perguntar o preço com How much e ler preços em dólar.",
    ["Contar de 60 a 1,000", "Perguntar o preço com How much is it? / How much are they?", "Ler preços em dólares e centavos"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
