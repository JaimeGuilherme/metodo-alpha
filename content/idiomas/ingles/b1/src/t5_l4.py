from alpha import *

TOPIC = "intermediario-t5"
LEX = ["fried", "served"]

SENTENCES = [
    S("t5l4-s1", "First, the tomatoes are washed and cut.", "Primeiro, os tomates são lavados e cortados.", highlight=["First", "are washed and cut"]),
    S("t5l4-s2", "Then they are boiled for ten minutes.", "Depois eles são fervidos por dez minutos.", highlight=["Then", "are boiled"]),
    S("t5l4-s3", "Next, salt and onions are added.", "Em seguida, acrescentam-se sal e cebola.", literal="Em seguida, sal e cebolas são adicionados.", highlight=["Next"]),
    S("t5l4-s4", "After that, the salsa is poured into a bowl.", "Depois disso, o molho é despejado numa tigela.", highlight=["After that", "is poured"]),
    S("t5l4-s5", "Finally, it is served with tacos.", "Por fim, é servido com tacos.", highlight=["Finally"]),
    S("t5l4-s6", "The plastic bottles are collected every Tuesday.", "As garrafas de plástico são recolhidas toda terça."),
    S("t5l4-s7", "The bottles are turned into new shirts.", "As garrafas são transformadas em camisetas novas.", highlight=["turned into"]),
    S("t5l4-s8", "Water turns into ice when it's very cold.", "A água vira gelo quando faz muito frio.", highlight=["turns into"]),
    S("t5l4-s9", "Glass and metal are put in the blue bin.", "Vidro e metal vão para a lixeira azul.", literal="Vidro e metal são colocados na lixeira azul."),
    S("t5l4-s10", "The trash is sorted before it is recycled.", "O lixo é separado antes de ser reciclado."),
    S("t5l4-s11", "The chicken is fried in a little oil.", "O frango é frito num pouco de óleo."),
    S("t5l4-s12", "The bread is baked every morning.", "O pão é assado toda manhã."),
    S("t5l4-s13", "How is the bread made?", "Como se faz o pão?", literal="Como o pão é feito?"),
    S("t5l4-s14", "The process takes about two hours.", "O processo leva umas duas horas."),
    S("t5l4-s15", "In a few years, this small café turned into a big company.", "Em poucos anos, esta cafeteria pequena virou uma grande empresa."),
    S("t5l4-s16", "Can you add a little flour?", "Você pode pôr um pouco de farinha?"),
]

SITUATIONS = [
    SIT("t5l4-d1", "O molho do food truck",
        "Quinta-feira, 6 de abril. O Sam ensina ao Rafa como é feito o molho de tomate que vai no food truck.",
        [
            L("t5l4-d1-1", "rafa", "So how is the salsa made? It's the best part of the tacos.", "Então, como o molho é feito? É a melhor parte dos tacos."),
            L("t5l4-d1-2", "sam", "It's easy. First, the tomatoes are washed and cut.", "É fácil. Primeiro, os tomates são lavados e cortados."),
            L("t5l4-d1-3", "rafa", "And then?", "E depois?"),
            L("t5l4-d1-4", "sam", "Then they are boiled for ten minutes. Next, salt and onions are added.", "Depois eles são fervidos por dez minutos. Em seguida, acrescentam-se sal e cebola."),
            L("t5l4-d1-5", "rafa", "Is anything fried?", "Alguma coisa é frita?"),
            L("t5l4-d1-6", "sam", "Only the onions, in a little oil. After that, the salsa is poured into a bowl.", "Só a cebola, num pouco de óleo. Depois disso, o molho é despejado numa tigela."),
            L("t5l4-d1-7", "rafa", "How long does the process take?", "Quanto tempo leva o processo?"),
            L("t5l4-d1-8", "sam", "About an hour. Finally, it is served with the tacos.", "Mais ou menos uma hora. Por fim, é servido com os tacos."),
            L("t5l4-d1-9", "rafa", "That's not a recipe. That's a secret!", "Isso não é receita. É segredo!"),
        ], 3),
    SIT("t5l4-d2", "As lixeiras novas",
        "Sexta-feira, 7 de abril. O prédio da Linda ganhou lixeiras de reciclagem, e a Emma, que entende do assunto, explica como funcionam.",
        [
            L("t5l4-d2-1", "linda", "Emma, which bin is for glass?", "Emma, qual lixeira é a do vidro?"),
            L("t5l4-d2-2", "emma", "The blue one. Glass and metal are put in the blue bin.", "A azul. Vidro e metal vão para a lixeira azul."),
            L("t5l4-d2-3", "linda", "And the plastic bottles?", "E as garrafas de plástico?"),
            L("t5l4-d2-4", "emma", "In the green one. They're collected every Tuesday.", "Na verde. Elas são recolhidas toda terça."),
            L("t5l4-d2-5", "linda", "What happens to them?", "O que acontece com elas?"),
            L("t5l4-d2-6", "emma", "First, the trash is sorted. Then the bottles are washed and turned into new things.", "Primeiro, o lixo é separado. Depois as garrafas são lavadas e transformadas em coisas novas."),
            L("t5l4-d2-7", "linda", "Like what?", "Tipo o quê?"),
            L("t5l4-d2-8", "emma", "Shirts, bags… My running shirt was made from old bottles!", "Camisetas, bolsas… A minha camiseta de corrida foi feita de garrafas velhas!"),
            L("t5l4-d2-9", "linda", "Well, I'll recycle everything from now on.", "Bom, de agora em diante eu vou reciclar tudo."),
        ], 3),
]

VOCAB = [
    V("v3-turn-into", "turn into", "transformar(-se) em, virar", "phrasal verb", "ˌtɝːn ˈɪntuː", "t5l4-s8",
      note="*Water turns into ice* (vira). Na passiva: *The bottles are turned into shirts* (são transformadas).", tags=["phrasal-verb"]),
    V("v3-boil", "boil", "ferver", "verbo", "bɔɪl", "t5l4-s2"),
    V("v3-pour", "pour", "despejar, servir (líquido)", "verbo", "pɔːr", "t5l4-s4", note="Pronúncia: rima com *more*."),
    V("v3-fry", "fry", "fritar", "verbo", "fraɪ", "t5l4-s11", note="Passado e particípio: *fried*. *French fries* = batata frita."),
    V("v3-bake", "bake", "assar (no forno)", "verbo", "beɪk", "t5l4-s12", note="Para pão e bolo. Carne no forno: *roast* (T5-l1)."),
    V("v3-recycle", "recycle", "reciclar", "verbo", "riːˈsaɪkəl", "t5l4-s10"),
    V("v3-collect", "collect", "recolher, coletar; colecionar", "verbo", "kəˈlekt", "t5l4-s6"),
    V("v3-sort", "sort", "separar, classificar", "verbo", "sɔːrt", "t5l4-s10"),
    V("v3-bin", "bin", "lixeira", "substantivo", "bɪn", "t5l4-s9", note="Nos EUA também se diz *trash can*."),
    V("v3-salsa", "salsa", "molho (mexicano, de tomate e pimenta)", "substantivo", "ˈsɑːlsə", "t5l4-s4", note="Nos EUA, *salsa* é o molho mexicano. Molho em geral: *sauce*."),
    V("v3-process", "process", "processo", "substantivo", "ˈprɑːses", "t5l4-s14"),
    V("v3-flour", "flour", "farinha", "substantivo", "flaʊɚ", "t5l4-s16", note="Pronuncia-se igual a *flower* (flor)."),
]

GRAMMAR = [
    G("g-processos-passiva", "Processos na passiva", 7, [
        T("Para descrever um **processo** (uma receita, uma fábrica, a reciclagem), o inglês usa a **passiva no presente**: o que importa é o que acontece com o material, não quem faz.\n\n"
          "Os **sequenciadores** organizam os passos: *First, … Then, … Next, … After that, … Finally, …*"),
        PAT("Estrutura", "First / Then / Next / After that / Finally", "<sujeito>", "is / are", "<particípio>"),
        TB(["Passo", "Frase"],
           [["First,", "the tomatoes are washed and cut."],
            ["Then", "they are boiled for ten minutes."],
            ["Next,", "salt and onions are added."],
            ["After that,", "the salsa is poured into a bowl."],
            ["Finally,", "it is served with tacos."]]),
        EX("t5l4-s1"), EX("t5l4-s2"), EX("t5l4-s4"), EX("t5l4-s5"),
        WARN("✗ *First, the tomatoes wash.* → ✓ *First, the tomatoes are washed.* (o tomate não se lava sozinho)\n\n✗ *First, the beans roast.* → ✓ *First, the beans are roasted.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-turn-into", "Turn into", 5, [
        T("*Turn into* é virar, transformar(-se) em:\n\n"
          "- sem objeto: *Water **turns into** ice.* (vira)\n- na passiva: *The bottles **are turned into** new shirts.* (são transformadas)\n"
          "- no passado: *This small café **turned into** a big business.*\n\n"
          "Particípios novos nesta lição: *fry → fried* e *serve → served*."),
        EX("t5l4-s7"), EX("t5l4-s8"), EX("t5l4-s15"),
        CULT("Chicago separa o lixo reciclável em lixeiras azuis. Garrafas PET recicladas viram fibra para roupas esportivas, e muitas marcas dizem no rótulo quantas garrafas foram usadas em cada peça."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a receita.", "First, the tomatoes ___.", ["are washed", "wash", "are wash"], 0, "Passiva: *are* + particípio."),
    MC("e2", "grammar", "Complete a receita.", "Then they ___ for ten minutes.", ["are boiled", "boil", "is boiled"], 0, "*They* = plural: *are boiled*."),
    FB("e3", "grammar", "Complete: \"Depois disso, o molho é despejado numa tigela.\"", "After that, the salsa is [[1]] into a bowl.", [["poured"]], "Particípio de *pour*: *poured*."),
    MC("e4", "grammar", "Qual palavra fecha a sequência?", "___, it is served with tacos.", ["Finally", "First", "Next"], 0, "O último passo: *Finally*."),
    MC("e5", "grammar", "Complete a frase.", "The bottles are ___ new shirts.", ["turned into", "turned", "turn into"], 0, "Passiva de *turn into*."),
    MC("e6", "vocabulary", "Complete com a palavra certa.", "The bread is ___ every morning.", ["baked", "boiled", "poured"], 0, "Pão vai ao forno: *bake*."),
    MC("e7", "vocabulary", "O que significa *sort* nesta frase?", "The trash is sorted before it is recycled.", ["separado", "queimado", "vendido"], 0, "*Sort* = separar."),
    MC("e8", "vocabulary", "Qual palavra soa igual a *flower*?", "Can you add a little flour?", ["flour", "floor", "four"], 0, "*Flour* e *flower* têm a mesma pronúncia."),
    ORD("e9", "Monte a frase: \"A água vira gelo quando faz muito frio.\"", sentence="t5l4-s8", distractors=["is"]),
    LS("e10", "Qual frase você ouviu?", "t5l4-s6", "choose_text",
       ["The plastic bottles are collected every Tuesday.", "The plastic bottles were collected on Tuesday.", "The plastic bottles collect every Tuesday."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t5l4-s15", "choose_translation",
       ["Em poucos anos, esta cafeteria pequena virou uma grande empresa.", "Em poucos anos, esta cafeteria pequena vai fechar.", "Esta cafeteria grande virou um negócio pequeno."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l4-s13", "dictation", accept=["How is the bread made?"], use=P),
]

LESSON = lesson(
    "intermediario-t5-l4", TOPIC, "Passo a passo",
    "Descrever processos e receitas com a passiva no presente e os sequenciadores (first, then, next, after that, finally), a reciclagem e o phrasal verb turn into.",
    ["Descrever uma receita ou um processo na passiva", "Organizar os passos com sequenciadores",
     "Falar de reciclagem e de cozinha", "Usar turn into na ativa e na passiva"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
