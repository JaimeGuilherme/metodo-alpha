from alpha import *

TOPIC = "intermediario-t5"
LEX = ["grown", "sold", "spoken"]

SENTENCES = [
    S("t5l1-s1", "Coffee is grown in more than fifty countries.", "O café é cultivado em mais de cinquenta países.", highlight=["is grown"]),
    S("t5l1-s2", "Most of the coffee in this café is grown in Brazil.", "A maior parte do café desta cafeteria é cultivada no Brasil."),
    S("t5l1-s3", "The beans are roasted here in Chicago.", "Os grãos são torrados aqui em Chicago.", highlight=["are roasted"]),
    S("t5l1-s4", "These cups are made of cardboard.", "Estes copos são feitos de papelão.", highlight=["are made of"]),
    S("t5l1-s5", "Cheese is made from milk.", "O queijo é feito de leite.", highlight=["is made from"]),
    S("t5l1-s6", "This table is made of wood.", "Esta mesa é feita de madeira."),
    S("t5l1-s7", "Is coffee produced in Mexico too?", "O café também é produzido no México?"),
    S("t5l1-s8", "Brazil exports a lot of coffee.", "O Brasil exporta muito café."),
    S("t5l1-s9", "The café fills up fast on Saturday mornings.", "A cafeteria enche rápido nas manhãs de sábado.", highlight=["fills up"]),
    S("t5l1-s10", "Can you fill up my water bottle, please?", "Você pode encher a minha garrafa de água, por favor?"),
    S("t5l1-s11", "This product isn't sold in stores.", "Este produto não é vendido em lojas.", highlight=["isn't sold"]),
    S("t5l1-s12", "My uncle has a small coffee farm in Minas Gerais.", "O meu tio tem uma fazendinha de café em Minas Gerais."),
    S("t5l1-s13", "The farmers pick the coffee by hand.", "Os produtores colhem o café à mão."),
    S("t5l1-s14", "What does the label say?", "O que diz o rótulo?"),
    S("t5l1-s15", "The coffee is made by a small company in Pilsen.", "O café é feito por uma pequena empresa de Pilsen.", highlight=["by"]),
    S("t5l1-s16", "English is spoken in many countries.", "O inglês é falado em muitos países."),
]

SITUATIONS = [
    SIT("t5l1-d1", "De onde vem este café?",
        "Sábado, 1º de abril. A Bia e a Emma tomam café na cafeteria de sempre e leem o rótulo do pacote no balcão.",
        [
            L("t5l1-d1-1", "emma", "This coffee is amazing. Where is it from?", "Este café é incrível. De onde ele é?"),
            L("t5l1-d1-2", "bia", "Let me read the label. The beans are grown in Minas Gerais, in Brazil.", "Deixa eu ler o rótulo. Os grãos são cultivados em Minas Gerais, no Brasil."),
            L("t5l1-d1-3", "emma", "Minas Gerais? That's your part of Brazil!", "Minas Gerais? É a sua região do Brasil!"),
            L("t5l1-d1-4", "bia", "Yes! My uncle has a small coffee farm there.", "É! O meu tio tem uma fazendinha de café lá."),
            L("t5l1-d1-5", "emma", "And where are the beans roasted?", "E onde os grãos são torrados?"),
            L("t5l1-d1-6", "bia", "Here in Chicago. They're roasted by a small company in Pilsen.", "Aqui em Chicago. São torrados por uma pequena empresa de Pilsen."),
            L("t5l1-d1-7", "emma", "And the cups? Are they made of plastic?", "E os copos? São de plástico?"),
            L("t5l1-d1-8", "bia", "No, they're made of cardboard.", "Não, são de papelão."),
            L("t5l1-d1-9", "emma", "Look, the café is filling up. Let's take our coffee to the park.", "Olha, a cafeteria está enchendo. Vamos levar o café para o parque."),
            L("t5l1-d1-10", "bia", "Good idea. But first, let me fill up my water bottle.", "Boa ideia. Mas antes deixa eu encher a minha garrafa de água."),
        ], 3),
    SIT("t5l1-d2", "Tudo feito em casa",
        "Domingo, 2 de abril. O Rafa almoça no Rivera's, e o Sam mostra a cozinha.",
        [
            L("t5l1-d2-1", "rafa", "Sam, are the tacos made here every day?", "Sam, os tacos são feitos aqui todo dia?"),
            L("t5l1-d2-2", "sam", "Yes. Everything is made in our kitchen.", "São. Tudo é feito na nossa cozinha."),
            L("t5l1-d2-3", "rafa", "And the chicken?", "E o frango?"),
            L("t5l1-d2-4", "sam", "It's produced on a farm near Chicago.", "É produzido numa fazenda perto de Chicago."),
            L("t5l1-d2-5", "rafa", "What about the cheese?", "E o queijo?"),
            L("t5l1-d2-6", "sam", "It's made from milk from Wisconsin. My father loves Wisconsin cheese.", "É feito com leite de Wisconsin. O meu pai adora queijo de Wisconsin."),
            L("t5l1-d2-7", "rafa", "Will the food truck sell the same tacos?", "O food truck vai vender os mesmos tacos?"),
            L("t5l1-d2-8", "sam", "Of course. The kitchen in the truck is small, but the recipes are the same.", "Claro. A cozinha do caminhão é pequena, mas as receitas são as mesmas."),
            L("t5l1-d2-9", "rafa", "Then I'll be your first customer!", "Então eu vou ser o seu primeiro cliente!"),
        ], 3),
]

VOCAB = [
    V("v3-fill-up", "fill up", "encher (por completo); lotar", "phrasal verb", "ˌfɪl ˈʌp", "t5l1-s9",
      note="*Fill up a bottle / the tank* (encher). Sem objeto: *The café fills up fast* (lota).", tags=["phrasal-verb"]),
    V("v3-made-of", "made of", "feito de (material que se vê)", "expressão", "ˈmeɪd əv", "t5l1-s4",
      note="*Made of*: o material continua visível (*made of wood*). *Made from*: o material se transforma (*cheese is made from milk*)."),
    V("v3-bean", "bean", "grão (de café); feijão", "substantivo", "biːn", "t5l1-s3", note="*Coffee beans* = grãos de café. *Black beans* = feijão-preto."),
    V("v3-roast", "roast", "torrar, assar", "verbo", "roʊst", "t5l1-s3"),
    V("v3-produce", "produce", "produzir", "verbo", "prəˈduːs", "t5l1-s7"),
    V("v3-product", "product", "produto", "substantivo", "ˈprɑːdʌkt", "t5l1-s11"),
    V("v3-farm", "farm", "fazenda, sítio", "substantivo", "fɑːrm", "t5l1-s12"),
    V("v3-farmer", "farmer", "produtor rural, agricultor", "substantivo", "ˈfɑːrmɚ", "t5l1-s13"),
    V("v3-export", "export", "exportar", "verbo", "ɪkˈspɔːrt", "t5l1-s8", note="O contrário é *import*. Como substantivo, a força vai para o início: *an EXport*."),
    V("v3-wood", "wood", "madeira", "substantivo", "wʊd", "t5l1-s6", note="Adjetivo: *wooden* (T2-l4)."),
    V("v3-cardboard", "cardboard", "papelão", "substantivo", "ˈkɑːrdbɔːrd", "t5l1-s4"),
    V("v3-label", "label", "rótulo, etiqueta", "substantivo", "ˈleɪbəl", "t5l1-s14", note="Pronúncia: \"LÊI-bol\"."),
]

GRAMMAR = [
    G("g-passiva-presente", "A voz passiva no presente", 7, [
        T("Na **voz passiva**, o foco está no que **acontece com** a coisa, não em quem faz. Use quando quem faz não importa, é óbvio ou é desconhecido:\n\n"
          "- ativa: *Farmers grow coffee in Brazil.*\n- passiva: *Coffee **is grown** in Brazil.*"),
        PAT("Estrutura", "<sujeito>", "am / is / are", "<particípio>"),
        TB(["Afirmativa", "Negativa", "Pergunta"],
           [["Coffee is grown in Brazil.", "This product isn't sold in stores.", "Is coffee produced in Mexico?"],
            ["The beans are roasted here.", "The cups aren't made of plastic.", "Where are the beans roasted?"]]),
        T("Para dizer **quem** faz, use **by**: *The coffee is made **by** a small company in Pilsen.* Só use *by* quando a informação é importante."),
        EX("t5l1-s1"), EX("t5l1-s3"), EX("t5l1-s11"), EX("t5l1-s15"),
        WARN("✗ *Coffee is grow in Brazil.* → ✓ *Coffee is grown in Brazil.*\n\n✗ *The cups is made of cardboard.* → ✓ *The cups are made of cardboard.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-made-of-from", "Made of × made from", 5, [
        T("As duas são \"feito de\", mas com uma diferença:\n\n"
          "- **made of**: o material **continua visível** → *This table is made of wood.*\n"
          "- **made from**: o material **se transforma** → *Cheese is made from milk.*\n\n"
          "Alguns particípios irregulares que aparecem muito na passiva: *grow → grown*, *make → made*, *sell → sold*, *speak → spoken*."),
        EX("t5l1-s4"), EX("t5l1-s5"), EX("t5l1-s6"), EX("t5l1-s16"),
        CULT("Minas Gerais é o maior estado produtor de café do Brasil, e o Brasil é o maior exportador de café do mundo. Em Chicago, muitas cafeterias trabalham com torrefações locais e dizem no rótulo de que fazenda vem o grão."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Coffee ___ in more than fifty countries.", ["is grown", "grows", "is grow"], 0, "Passiva: *is* + particípio (*grown*)."),
    MC("e2", "grammar", "Complete a frase.", "The beans ___ here in Chicago.", ["are roasted", "is roasted", "roasted"], 0, "Plural: *are* + particípio."),
    FB("e3", "grammar", "Complete: \"Este produto não é vendido em lojas.\"", "This product isn't [[1]] in stores.", [["sold"]], "Particípio de *sell*: *sold*."),
    MC("e4", "grammar", "Complete a frase.", "The coffee is made ___ a small company in Pilsen.", ["by", "of", "from"], 0, "Quem faz: *by*."),
    MC("e5", "grammar", "Complete a frase.", "Cheese is made ___ milk.", ["from", "of", "by"], 0, "O leite se transforma: *made from*."),
    MC("e6", "grammar", "Complete a frase.", "This table is made ___ wood.", ["of", "from", "by"], 0, "A madeira continua visível: *made of*."),
    MC("e7", "vocabulary", "O que significa *fill up* nesta frase?", "The café fills up fast on Saturday mornings.", ["lota", "esvazia", "fecha"], 0,
       "Sem objeto, *fill up* = lotar."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "These cups are made of ___.", ["cardboard", "beans", "labels"], 0, "*Cardboard* = papelão."),
    ORD("e9", "Monte a frase: \"Estes copos são feitos de papelão.\"", sentence="t5l1-s4", distractors=["from"]),
    LS("e10", "Qual frase você ouviu?", "t5l1-s16", "choose_text",
       ["English is spoken in many countries.", "English is speaking in many countries.", "English was spoken in many countries."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t5l1-s12", "choose_translation",
       ["O meu tio tem uma fazendinha de café em Minas Gerais.", "O meu tio trabalha numa cafeteria em Minas Gerais.", "O meu tio comprou café de Minas Gerais."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l1-s8", "dictation", accept=["Brazil exports a lot of coffee."], use=P),
]

LESSON = lesson(
    "intermediario-t5-l1", TOPIC, "É feito de…",
    "A voz passiva no presente (is made, are sold), o by de quem faz, made of × made from, o vocabulário de produção e o phrasal verb fill up.",
    ["Usar a passiva no presente para falar de produtos e processos", "Dizer quem faz com by",
     "Escolher entre made of e made from", "Usar fill up para encher e lotar"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
