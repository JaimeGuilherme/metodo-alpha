from alpha import *

TOPIC = "pre-intermediario-t5"
# too much / too many / (not) enough usam formas já ensinadas (too, much, many, enough)
LEX = []

SENTENCES = [
    S("t5l2-s1", "Don't throw away the bread.", "Não jogue o pão fora.", highlight=["throw away"]),
    S("t5l2-s2", "You have too many things!", "Você tem coisas demais!", highlight=["too many"]),
    S("t5l2-s3", "There's too much trash in the kitchen.", "Tem lixo demais na cozinha.", highlight=["too much"]),
    S("t5l2-s4", "We don't have enough boxes.", "Não temos caixas suficientes.", highlight=["enough boxes"]),
    S("t5l2-s5", "Do you have enough money for the rent?", "Você tem dinheiro suficiente para o aluguel?", highlight=["enough money"]),
    S("t5l2-s6", "Plastic and paper go in the blue box.", "Plástico e papel vão na caixa azul."),
    S("t5l2-s7", "Can I have a piece of cake?", "Posso pegar um pedaço de bolo?", highlight=["a piece of"]),
    S("t5l2-s8", "Two pounds of tomatoes, please.", "Um quilo de tomates, por favor.", literal="Duas libras de tomates, por favor."),
    S("t5l2-s9", "Half of my things are in boxes.", "Metade das minhas coisas está em caixas."),
    S("t5l2-s10", "Too much plastic is bad for the environment.", "Plástico demais faz mal ao meio ambiente.", highlight=["Too much"]),
    S("t5l2-s11", "There are too many people on the train.", "Tem gente demais no trem.", highlight=["too many people"]),
    S("t5l2-s12", "I don't have enough time.", "Eu não tenho tempo suficiente.", highlight=["enough time"]),
    S("t5l2-s13", "This box is too heavy. There are too many books in it.", "Esta caixa está pesada demais. Tem livros demais nela."),
]

SITUATIONS = [
    SIT("t5l2-d1", "Arrumando as caixas",
        "Quarta-feira, 21 de abril. O Rafa muda para o studio no sábado, dia 24, e arruma as coisas no apartamento da Bia.",
        [
            L("t5l2-d1-1", "bia", "Rafa, you have too many things!", "Rafa, você tem coisas demais!"),
            L("t5l2-d1-2", "rafa", "I know. And we don't have enough boxes.", "Eu sei. E não temos caixas suficientes."),
            L("t5l2-d1-3", "bia", "This box is too heavy. There are too many books in it.", "Esta caixa está pesada demais. Tem livros demais nela."),
            L("t5l2-d1-4", "rafa", "OK. I'll throw away the old papers.", "Tá. Vou jogar fora os papéis velhos."),
            L("t5l2-d1-5", "bia", "Good idea. And there's too much trash in the kitchen.", "Boa ideia. E tem lixo demais na cozinha."),
            L("t5l2-d1-6", "rafa", "Wait! Don't throw away the bread. It's for my sandwich!", "Espera! Não jogue o pão fora. É para o meu sanduíche!"),
            L("t5l2-d1-7", "bia", "Do you have enough money for the rent?", "Você tem dinheiro suficiente para o aluguel?",
              note="Repare: *enough money*, sem *of*. ✗ *enough of money*."),
            L("t5l2-d1-8", "rafa", "Yes. But I don't have enough time!", "Tenho. Mas não tenho tempo suficiente!"),
        ], 2),
    SIT("t5l2-d2", "O lixo da reciclagem",
        "No dia seguinte, o Rafa desce com os sacos de lixo e encontra a Linda.",
        [
            L("t5l2-d2-1", "linda", "Rafa, plastic and paper go in the blue box.", "Rafa, plástico e papel vão na caixa azul."),
            L("t5l2-d2-2", "rafa", "Oh! Sorry. I didn't know.", "Ah! Desculpa. Eu não sabia."),
            L("t5l2-d2-3", "linda", "No problem. Too much plastic is bad for the environment.", "Sem problema. Plástico demais faz mal ao meio ambiente."),
            L("t5l2-d2-4", "rafa", "I agree. There are too many bags here!", "Concordo. Tem sacola demais aqui!",
              note="O Rafa quase disse *too much bags* (✗). Com contável no plural, use **too many**."),
            L("t5l2-d2-5", "linda", "And half of the bags are yours!", "E metade das sacolas é sua!"),
        ], 2),
]

VOCAB = [
    V("v2-throw-away", "throw away", "jogar fora", "phrasal verb", "ˌθroʊ əˈweɪ", "t5l2-s1",
      note="Item 28 da trilha. Irregular: *throw – threw – thrown*. O objeto pode vir no meio: *throw it away*.", tags=["phrasal-verb"]),
    V("v2-trash", "trash", "lixo", "substantivo (incontável)", "træʃ", "t5l2-s3", note="Americano. O britânico diz *rubbish*. *Take out the trash* = levar o lixo para fora."),
    V("v2-plastic", "plastic", "plástico", "substantivo / adjetivo", "ˈplæstɪk", "t5l2-s6", note="*A plastic bag* = uma sacola plástica."),
    V("v2-paper", "paper", "papel", "substantivo (incontável)", "ˈpeɪpər", "t5l2-s6", note="Incontável: *a piece of paper* = uma folha de papel."),
    V("v2-thing", "thing", "coisa", "substantivo", "θɪŋ", "t5l2-s2", note="O *th* é com a língua entre os dentes: não é \"fing\" nem \"ting\"."),
    V("v2-piece", "piece", "pedaço", "substantivo", "piːs", "t5l2-s7", note="Torna contável o incontável: *a piece of cake*, *a piece of paper*."),
    V("v2-pound", "pound", "libra (peso, 454 g)", "substantivo", "paʊnd", "t5l2-s8", note="Abreviação: *lb*. *Two pounds* ≈ 900 g. Também é a moeda britânica."),
    V("v2-half", "half", "metade, meio", "substantivo / adjetivo", "hæf", "t5l2-s9", note="O *l* é mudo: \"héf\". Plural: *halves*."),
    V("v2-environment", "environment", "meio ambiente", "substantivo", "ɪnˈvaɪrənmənt", "t5l2-s10", note="Com *the*: *good for the environment*."),
]

GRAMMAR = [
    G("g-too-much-many", "Demais: too much, too many", 6, [
        T("**Too** + adjetivo você já conhece (*too expensive*). Antes de **substantivo**, use:\n\n"
          "- **too many** + contável no plural: *too many things*, *too many people*;\n"
          "- **too much** + incontável: *too much trash*, *too much plastic*.\n\n"
          "É a mesma divisão de *many* × *much*."),
        TB(["", "Contável (plural)", "Incontável"], [["demais", "too many books", "too much trash"]]),
        EX("t5l2-s2"), EX("t5l2-s3"), EX("t5l2-s11"), EX("t5l2-s10"),
        WARN("✗ *too much people* → ✓ *too many people*\n\n✗ *too much bags* → ✓ *too many bags*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-enough-noun", "Suficiente: enough money, not enough boxes", 5, [
        T("Com **substantivo**, *enough* vem **antes** (com adjetivo, vem depois: *big enough*):\n\n"
          "- *Do you have **enough money**?*\n"
          "- *We don't have **enough boxes**.* (faltam caixas)\n"
          "- *I don't have **enough time**.*\n\n"
          "Serve para contável e incontável, e não leva *of*."),
        TB(["Com", "Posição", "Exemplo"], [["substantivo", "antes", "enough money"], ["adjetivo", "depois", "big enough"]]),
        EX("t5l2-s5"), EX("t5l2-s4"), EX("t5l2-s12"),
        WARN("✗ *enough of money* → ✓ *enough money*\n\n✗ *money enough* → ✓ *enough money*"),
        CULT("Em Chicago, a reciclagem vai no contêiner azul (*the blue cart*). Nos mercados, o peso vem em libras: *a pound of tomatoes* é pouco menos de meio quilo."),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com contável.", "You have too ___ things!", ["many", "much", "enough"], 0, "*Things* é contável no plural: **too many**."),
    MC("e2", "grammar", "Complete com incontável.", "There's too ___ trash in the kitchen.", ["much", "many", "few"], 0, "*Trash* é incontável: **too much**."),
    FB("e3", "grammar", "Complete com *too much* ou *too many*.", "There are [[1]] people on the train.", [["too many"]], "*People* é contável no plural: **too many**."),
    MC("e4", "grammar", "Complete: \"dinheiro suficiente\".", "Do you have ___ for the rent?", ["enough money", "money enough", "enough of money"], 0,
       "Com substantivo, *enough* vem antes e sem *of*."),
    FB("e5", "grammar", "Complete com *enough*.", "We don't have [[1]] boxes.", [["enough"]], "*Enough* + substantivo."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I don't have enough time.", "I don't have time enough.", "I don't have enough of time."], 0, "*Enough time*."),
    MC("e7", "vocabulary", "O que significa *throw away*?", "Don't throw away the bread.", ["jogar fora", "guardar", "comer"], 0, "*Throw away* = jogar fora."),
    MC("e8", "vocabulary", "Complete: \"um pedaço de bolo\".", "Can I have a ___ of cake?", ["piece", "half", "pound"], 0, "*A piece of cake*."),
    MC("e9", "vocabulary", "Como se diz \"meio ambiente\"?", "Too much plastic is bad for the ___.", ["environment", "plastic", "paper"], 0,
       "*The environment*."),
    ORD("e10", "Monte a frase: \"Não jogue o pão fora.\"", sentence="t5l2-s1", distractors=["out"]),
    LS("e11", "O que significa a frase que você ouviu?", "t5l2-s9", "choose_translation",
       ["Metade das minhas coisas está em caixas.", "Todas as minhas coisas estão em caixas.", "Algumas das minhas coisas estão em caixas."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l2-s2", "dictation", accept=["You have too many things!", "You have too many things."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t5-l2", TOPIC, "Demais e de menos",
    "Too much e too many para excesso, enough antes do substantivo para o suficiente, o phrasal verb throw away e a reciclagem em Chicago.",
    ["Dizer que algo é demais com too much e too many", "Usar enough antes do substantivo",
     "Usar throw away", "Falar de lixo e reciclagem"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
