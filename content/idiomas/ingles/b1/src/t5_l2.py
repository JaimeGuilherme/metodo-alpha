from alpha import *

TOPIC = "intermediario-t5"
LEX = ["built"]

SENTENCES = [
    S("t5l2-s1", "This building was built in 1929.", "Este prédio foi construído em 1929.", tts="This building was built in nineteen twenty-nine.", highlight=["was built"]),
    S("t5l2-s2", "The first skyscraper was built in Chicago.", "O primeiro arranha-céu foi construído em Chicago."),
    S("t5l2-s3", "It was pulled down in 1931.", "Ele foi demolido em 1931.", tts="It was pulled down in nineteen thirty-one.", highlight=["was pulled down"]),
    S("t5l2-s4", "The elevator was invented in the 1850s.", "O elevador foi inventado na década de 1850.", tts="The elevator was invented in the eighteen fifties."),
    S("t5l2-s5", "These houses were designed by a famous architect.", "Estas casas foram projetadas por um arquiteto famoso.", highlight=["were designed by"]),
    S("t5l2-s6", "When was the tower completed?", "Quando a torre foi concluída?", highlight=["was the tower completed"]),
    S("t5l2-s7", "The old houses weren't made of brick.", "As casas antigas não eram de tijolo."),
    S("t5l2-s8", "Modern skyscrapers are made of steel and glass.", "Os arranha-céus modernos são feitos de aço e vidro."),
    S("t5l2-s9", "The bridge is made of concrete.", "A ponte é de concreto."),
    S("t5l2-s10", "They pulled down the old theater and built a hotel.", "Eles demoliram o teatro antigo e construíram um hotel.", highlight=["pulled down"]),
    S("t5l2-s11", "I love the style of these old buildings.", "Eu adoro o estilo destes prédios antigos."),
    S("t5l2-s12", "The wooden houses were replaced by brick houses.", "As casas de madeira foram substituídas por casas de tijolo."),
    S("t5l2-s13", "Who was this building designed by?", "Quem projetou este prédio?", literal="Por quem este prédio foi projetado?"),
    S("t5l2-s14", "Rafa's new office is on the ninth floor.", "O escritório novo do Rafa fica no nono andar."),
    S("t5l2-s15", "Many buildings were destroyed in the fire.", "Muitos prédios foram destruídos no incêndio."),
    S("t5l2-s16", "Was your house built a long time ago?", "A sua casa foi construída há muito tempo?"),
]

SITUATIONS = [
    SIT("t5l2-d1", "O prédio do escritório novo",
        "Quarta-feira, 5 de abril. O Rafa começou no emprego novo na segunda. Na hora do almoço, a Emma vai encontrá-lo no centro.",
        [
            L("t5l2-d1-1", "emma", "So this is your new office! What a beautiful building.", "Então este é o seu escritório novo! Que prédio lindo."),
            L("t5l2-d1-2", "rafa", "It was built in 1929. My office is on the ninth floor.", "Foi construído em 1929. O meu escritório fica no nono andar.",
              tts="It was built in nineteen twenty-nine. My office is on the ninth floor."),
            L("t5l2-d1-3", "emma", "Who was it designed by?", "Quem projetou?"),
            L("t5l2-d1-4", "rafa", "I don't know. I'll look up the architect's name.", "Não sei. Vou procurar o nome do arquiteto."),
            L("t5l2-d1-5", "emma", "Did you know the first skyscraper was built here in Chicago?", "Você sabia que o primeiro arranha-céu foi construído aqui em Chicago?"),
            L("t5l2-d1-6", "rafa", "Really? Where is it?", "Sério? Onde ele fica?"),
            L("t5l2-d1-7", "emma", "It isn't there anymore. It was pulled down in 1931.", "Ele não existe mais. Foi demolido em 1931.",
              tts="It isn't there anymore. It was pulled down in nineteen thirty-one."),
            L("t5l2-d1-8", "rafa", "That's too bad. I love old buildings with style.", "Que pena. Eu adoro prédios antigos com estilo."),
            L("t5l2-d1-9", "emma", "Me too. The new ones are all made of steel and glass.", "Eu também. Os novos são todos de aço e vidro."),
        ], 3),
    SIT("t5l2-d2", "A loja que sumiu",
        "Sábado, 8 de abril. O Sam ajuda a Linda a escanear fotos antigas para o livro de memórias dela.",
        [
            L("t5l2-d2-1", "sam", "Is this the record store from your street?", "Esta é a loja de discos da sua rua?"),
            L("t5l2-d2-2", "linda", "Yes. The building was pulled down in 1999.", "É. O prédio foi demolido em 1999.", tts="Yes. The building was pulled down in nineteen ninety-nine."),
            L("t5l2-d2-3", "sam", "Why? Was it too old?", "Por quê? Estava velho demais?"),
            L("t5l2-d2-4", "linda", "No. A big company bought the building, and they built apartments.", "Não. Uma empresa grande comprou o prédio e construiu apartamentos."),
            L("t5l2-d2-5", "sam", "Were the apartments expensive?", "Os apartamentos eram caros?"),
            L("t5l2-d2-6", "linda", "Very! And the old wooden houses were replaced by tall buildings.", "Muito! E as casas antigas de madeira foram substituídas por prédios altos."),
            L("t5l2-d2-7", "sam", "That happened in Pilsen, too.", "Isso aconteceu em Pilsen também."),
            L("t5l2-d2-8", "linda", "Cities change, dear. That's why I'm writing this book.", "As cidades mudam, querido. É por isso que eu estou escrevendo este livro."),
        ], 3),
]

VOCAB = [
    V("v3-pull-down", "pull down", "demolir, derrubar (um prédio)", "phrasal verb", "ˌpʊl ˈdaʊn", "t5l2-s10",
      note="*Pull down a building* = demolir. Mais formal: *demolish*. Na passiva: *It was pulled down in 1931.*", tags=["phrasal-verb"]),
    V("v3-skyscraper", "skyscraper", "arranha-céu", "substantivo", "ˈskaɪˌskreɪpɚ", "t5l2-s2"),
    V("v3-steel", "steel", "aço", "substantivo", "stiːl", "t5l2-s8"),
    V("v3-brick", "brick", "tijolo", "substantivo", "brɪk", "t5l2-s7", note="Como material, antes do substantivo: *a brick house*."),
    V("v3-concrete", "concrete", "concreto", "substantivo", "ˈkɑːnkriːt", "t5l2-s9"),
    V("v3-design", "design", "projetar, desenhar", "verbo", "dɪˈzaɪn", "t5l2-s5", note="Também é substantivo: *the design of the app*. Quem faz: *designer* (A1)."),
    V("v3-complete", "complete", "concluir, terminar (uma obra)", "verbo", "kəmˈpliːt", "t5l2-s6", note="Mais formal que *finish*. Também é adjetivo: *complete* = completo."),
    V("v3-invent", "invent", "inventar (criar algo novo)", "verbo", "ɪnˈvent", "t5l2-s4", note="Inventar uma história ou desculpa é *make up* (T4-l4)."),
    V("v3-style", "style", "estilo", "substantivo", "staɪl", "t5l2-s11"),
    V("v3-replace", "replace", "substituir", "verbo", "rɪˈpleɪs", "t5l2-s12", note="*Replace A with B* / *A was replaced by B*."),
]

GRAMMAR = [
    G("g-passiva-passado", "A voz passiva no passado", 7, [
        T("Para contar a história de um prédio, de uma invenção ou de uma cidade, use a passiva no passado: **was / were + particípio**."),
        PAT("Estrutura", "<sujeito>", "was / were", "<particípio>"),
        TB(["Afirmativa", "Negativa", "Pergunta"],
           [["This building was built in 1929.", "The old houses weren't made of brick.", "When was the tower completed?"],
            ["These houses were designed by a famous architect.", "It wasn't pulled down.", "Who was this building designed by?"]]),
        T("Com phrasal verb, a partícula fica junto do particípio: *It was **pulled down** in 1931.*"),
        EX("t5l2-s1"), EX("t5l2-s3"), EX("t5l2-s5"), EX("t5l2-s6"),
        WARN("✗ *The house was build in 1929.* → ✓ *The house was built in 1929.*\n\n✗ *It was happened in 1871.* → ✓ *It happened in 1871.* (*happen* não tem passiva)"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-materiais-obra", "Materiais e obras", 5, [
        T("Para falar do que um prédio é feito, junte a passiva da lição anterior com os materiais:\n\n"
          "- *Modern skyscrapers are made of steel and glass.*\n- *The bridge is made of concrete.*\n- *The wooden houses were replaced by brick houses.*\n\n"
          "Particípios irregulares comuns em obras: *build → built*, *make → made*, *pull down → pulled down* (regular)."),
        EX("t5l2-s8"), EX("t5l2-s9"), EX("t5l2-s12"),
        CULT("O primeiro arranha-céu do mundo, o Home Insurance Building, ficou pronto em Chicago em 1885, com estrutura de aço. Foi demolido em 1931. Depois do incêndio de 1871, a cidade virou um laboratório de arquitetura."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "This building ___ in 1929.", ["was built", "was build", "built"], 0, "Passiva no passado: *was* + particípio (*built*)."),
    MC("e2", "grammar", "Complete a frase.", "These houses ___ by a famous architect.", ["were designed", "was designed", "designed"], 0, "Plural: *were* + particípio."),
    FB("e3", "grammar", "Complete: \"Ele foi demolido em 1931.\"", "It was [[1]] down in 1931.", [["pulled"]], "*Pull down* na passiva: *was pulled down*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["The fire happened in 1871.", "The fire was happened in 1871.", "The fire was happen in 1871."], 0, "*Happen* não tem passiva."),
    MC("e5", "grammar", "Complete a pergunta.", "When ___ the tower completed?", ["was", "did", "were"], 0, "Passiva no passado, singular: *was*."),
    MC("e6", "vocabulary", "Complete com a palavra certa.", "Modern skyscrapers are made of ___ and glass.", ["steel", "cardboard", "wool"], 0, "*Steel* = aço."),
    MC("e7", "vocabulary", "O que significa *pull down* nesta frase?", "They pulled down the old theater and built a hotel.", ["demoliram", "pintaram", "fecharam"], 0,
       "*Pull down* = demolir."),
    MC("e8", "vocabulary", "O que é um *skyscraper*?", "The first skyscraper was built in Chicago.", ["arranha-céu", "ponte", "estação"], 0, "*Skyscraper* = arranha-céu."),
    ORD("e9", "Monte a frase: \"Estas casas foram projetadas por um arquiteto famoso.\"", sentence="t5l2-s5", distractors=["was"]),
    LS("e10", "Qual frase você ouviu?", "t5l2-s15", "choose_text",
       ["Many buildings were destroyed in the fire.", "Many buildings are destroyed in the fire.", "Many buildings weren't destroyed in the fire."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t5l2-s12", "choose_translation",
       ["As casas de madeira foram substituídas por casas de tijolo.", "As casas de tijolo foram substituídas por casas de madeira.", "As casas de madeira foram pintadas."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l2-s14", "dictation", accept=["Rafa's new office is on the ninth floor."], use=P),
]

LESSON = lesson(
    "intermediario-t5-l2", TOPIC, "Foi construído em…",
    "A voz passiva no passado (was built, were invented), perguntas na passiva, a arquitetura de Chicago e o phrasal verb pull down.",
    ["Contar a história de prédios e invenções com a passiva no passado", "Fazer perguntas na passiva (When was it built?)",
     "Falar de materiais de construção e estilos", "Usar pull down para demolições"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
