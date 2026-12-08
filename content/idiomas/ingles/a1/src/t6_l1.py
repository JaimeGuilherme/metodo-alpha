from alpha import *

TOPIC = "basico-t6"

SENTENCES = [
    S("t6l1-s1", "Bia has lunch at twelve thirty.", "A Bia almoça ao meio-dia e meia.", highlight=["has lunch"]),
    S("t6l1-s2", "We have dinner at seven.", "Nós jantamos às sete.", highlight=["have dinner"]),
    S("t6l1-s3", "There's some water in the fridge.", "Tem água na geladeira.", highlight=["some water"]),
    S("t6l1-s4", "There isn't any bread.", "Não tem pão.", highlight=["any bread"]),
    S("t6l1-s5", "Is there any cheese in the fridge? Yes, there is.", "Tem queijo na geladeira? Tem, sim."),
    S("t6l1-s6", "I eat an apple every day.", "Eu como uma maçã todo dia.", highlight=["an apple"]),
    S("t6l1-s7", "There are some eggs on the table.", "Tem alguns ovos na mesa.", highlight=["some eggs"]),
    S("t6l1-s8", "Rafa doesn't eat fish.", "O Rafa não come peixe."),
    S("t6l1-s9", "Do you drink water at work? Yes, I do.", "Você bebe água no trabalho? Bebo, sim."),
    S("t6l1-s10", "Brazilian food is really nice.", "A comida brasileira é muito boa."),
    S("t6l1-s11", "Water is my favorite drink.", "A água é a minha bebida favorita."),
    S("t6l1-s12", "Sam drinks a lot of water.", "O Sam bebe muita água."),
    S("t6l1-s13", "I have rice and chicken for lunch.", "Eu como arroz com frango no almoço.", highlight=["for lunch"],
      literal="Eu tenho arroz e frango para o almoço."),
]

SITUATIONS = [
    SIT("t6l1-d1", "O que tem na geladeira?",
        "Noite de quarta. A Bia chega cansada do trabalho, e o Rafa abre a geladeira para pensar no jantar.",
        [
            L("t6l1-d1-1", "bia", "Rafa, is there any food in the fridge?", "Rafa, tem comida na geladeira?"),
            L("t6l1-d1-2", "rafa", "There's some cheese, and there are some eggs.", "Tem queijo e tem alguns ovos."),
            L("t6l1-d1-3", "rafa", "There isn't any bread.", "Não tem pão.",
              note="O Rafa quase disse *There aren't any breads*. *Bread* é incontável: não tem plural e fica com *isn't*."),
            L("t6l1-d1-4", "bia", "Is there any rice?", "Tem arroz?"),
            L("t6l1-d1-5", "rafa", "Yes, there is. And there's some chicken.", "Tem, sim. E tem frango."),
            L("t6l1-d1-6", "bia", "OK! We have rice and chicken for dinner.", "Beleza! A gente janta arroz com frango."),
        ], 2),
    SIT("t6l1-d2", "Na hora do almoço",
        "Meio-dia, no escritório. A Bia e a Emma falam de comida.",
        [
            L("t6l1-d2-1", "emma", "Bia, what time do you have lunch?", "Bia, a que horas você almoça?"),
            L("t6l1-d2-2", "bia", "At twelve thirty. And you?", "Ao meio-dia e meia. E você?"),
            L("t6l1-d2-3", "emma", "At one. Do you eat chicken?", "À uma. Você come frango?"),
            L("t6l1-d2-4", "bia", "Yes, I do. I eat chicken, rice and a lot of bread!", "Como, sim. Eu como frango, arroz e muito pão!"),
            L("t6l1-d2-5", "emma", "I don't eat chicken, and I don't eat fish.", "Eu não como frango e não como peixe.",
              note="Atenção: *too* não entra em frase negativa (✗ *I don't eat fish, too*). Por enquanto, repita o *don't*."),
            L("t6l1-d2-6", "bia", "What do you drink at lunch?", "O que você bebe no almoço?"),
            L("t6l1-d2-7", "emma", "Water. Water is my favorite drink.", "Água. A água é a minha bebida favorita."),
        ], 2),
]

VOCAB = [
    V("v-food", "food", "comida", "substantivo (incontável)", "fuːd", "t6l1-s10", note="Incontável: *some food*, nunca *a food* nem *foods* no sentido de \"comida\"."),
    V("v-drink", "drink", "beber; bebida", "verbo / substantivo", "drɪŋk", ["t6l1-s9", "t6l1-s11"],
      note="Verbo: *I drink water.* Substantivo contável: *a drink*, *my favorite drink*."),
    V("v-water", "water", "água", "substantivo (incontável)", "ˈwɑːɾɚ", "t6l1-s3",
      note="No americano, o *t* entre vogais vira um *r* rápido: \"UÓ-dər\"."),
    V("v-bread", "bread", "pão", "substantivo (incontável)", "bred", "t6l1-s4", note="Incontável: *some bread*. ✗ *a bread*, ✗ *breads*."),
    V("v-rice", "rice", "arroz", "substantivo (incontável)", "raɪs", "t6l1-s13", note="Incontável: *some rice*. Feijão é *beans* (sempre no plural)."),
    V("v-egg", "egg", "ovo", "substantivo (contável)", "eɡ", "t6l1-s7", note="Contável: *an egg*, *two eggs*."),
    V("v-apple", "apple", "maçã", "substantivo (contável)", "ˈæpəl", "t6l1-s6", note="Começa com som de vogal: **an** apple."),
    V("v-chicken", "chicken", "frango; galinha", "substantivo", "ˈtʃɪkɪn", "t6l1-s13",
      note="Como comida, é incontável: *I eat chicken.* O animal é contável: *a chicken*."),
    V("v-fish", "fish", "peixe", "substantivo", "fɪʃ", "t6l1-s8", note="Como comida, é incontável: *I don't eat fish.*"),
    V("v-cheese", "cheese", "queijo", "substantivo (incontável)", "tʃiːz", "t6l1-s5", note="O *ch* soa \"tch\" e o *s* final soa /z/: \"tchíz\"."),
    V("v-lunch", "lunch", "almoço", "substantivo", "lʌntʃ", "t6l1-s1",
      note="Falso cognato: *lunch* é o **almoço**, não o lanche. Lanche é *snack*."),
    V("v-dinner", "dinner", "jantar", "substantivo", "ˈdɪnɚ", "t6l1-s2", note="*Have dinner* = jantar. Sem *the* antes da refeição."),
]

GRAMMAR = [
    G("g-contavel", "Contável × incontável", 6, [
        T("Em inglês, os substantivos se dividem em dois grupos:\n\n"
          "- **Contáveis**: dá para contar um por um. Aceitam *a/an* e plural: *an apple*, *two apples*, *an egg*, *three eggs*.\n"
          "- **Incontáveis**: líquidos, massas e coisas que não se contam uma a uma. **Não** aceitam *a/an* e **não** têm plural: *water*, *bread*, *rice*, *cheese*, *food*.\n\n"
          "*Chicken* e *fish* são incontáveis quando são comida (*I eat chicken*) e contáveis quando são o animal (*a chicken*)."),
        TB(["Contável", "Incontável"], [["an apple, two apples", "water"], ["an egg, three eggs", "bread"], ["a drink, two drinks", "rice"], ["a book, four books", "cheese"]]),
        EX("t6l1-s6"), EX("t6l1-s7"),
        WARN("- ✗ *I eat a bread.* → ✓ *I eat bread.* / *I eat some bread.*\n- ✗ *breads*, ✗ *rices*, ✗ *cheeses* (no sentido de comida)\n"
             "- Em português, \"um pão\" é normal. Em inglês, *bread* é a massa: o pãozinho é *a roll*."),
    ], practice=["e1", "e2", "e5"]),
    G("g-some-any-inc", "Some e any com incontáveis", 5, [
        T("A regra do T3 (*some* na afirmativa, *any* na negativa e na pergunta) vale também para os incontáveis. A diferença é o verbo: incontável é **singular**.\n\n"
          "- *There's **some** water.*\n- *There isn't **any** bread.*\n- *Is there **any** cheese?*"),
        PAT("Afirmativa", "There's", "some", "<incontável>", "<lugar>."),
        PAT("Negativa", "There isn't", "any", "<incontável>."),
        EX("t6l1-s3"), EX("t6l1-s4"), EX("t6l1-s5"),
        WARN("- ✗ *There are some water.* → ✓ *There's some water.*\n- ✗ *There aren't any breads.* → ✓ *There isn't any bread.*"),
    ], practice=["e3", "e4", "e8"]),
    G("g-refeicoes", "As refeições: have lunch, have dinner", 4, [
        T("Para as refeições, o inglês usa **have** (como *have breakfast*, do T4), **sem** artigo: *have lunch* (almoçar), *have dinner* (jantar). "
          "Para dizer o que se come numa refeição, use **for**: *rice and chicken **for lunch*** (no almoço).\n\nNa 3ª pessoa, *have* vira *has*: *Bia **has** lunch at twelve thirty.*"),
        EX("t6l1-s1"), EX("t6l1-s2"), EX("t6l1-s13"),
        TIP("**Pronúncia:** o *ch* de *chicken*, *cheese* e *lunch* soa \"tch\" /tʃ/. E o *t* de *water* vira um *r* rápido no americano: \"UÓ-dər\"."),
        CULT("Nos EUA, o almoço costuma ser rápido (muita gente almoça na própria mesa de trabalho), e o **jantar** é a refeição principal, cedo: entre 6 e 7 da noite."),
    ], practice=["e6", "e7", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "There's some ___ on the table.", ["bread", "breads", "a bread"], 0, "*Bread* é incontável: sem *a* e sem plural."),
    MC("e2", "grammar", "Qual destas palavras é contável (aceita *a/an* e plural)?", "Escolha a palavra contável.", ["apple", "water", "rice"], 0,
       "*An apple, two apples.* *Water* e *rice* são incontáveis."),
    FB("e3", "grammar", "Complete: \"Não tem pão.\"", "There isn't [[1]] bread.", [["any"]]),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["There's some water in the fridge.", "There are some water in the fridge.", "There's some waters in the fridge."], 0,
       "Incontável é singular: *There's some water*."),
    FB("e5", "grammar", "Complete com *a* ou *an*: \"Eu como uma maçã todo dia.\"", "I eat [[1]] apple every day.", [["an"]], "*Apple* começa com som de vogal → *an*."),
    MC("e6", "vocabulary", "O que significa *lunch*?", "I have lunch at one.", ["almoço", "lanche", "jantar"], 0, "Falso cognato: *lunch* = almoço; lanche = *snack*."),
    FB("e7", "vocabulary", "Complete: \"Nós jantamos às sete.\"", "We have [[1]] at seven.", [["dinner"]]),
    ORD("e8", "Monte a frase: \"Tem água na geladeira.\"", sentence="t6l1-s3"),
    MC("e9", "grammar", "Complete a frase.", "Bia ___ lunch at twelve thirty.", ["has", "have", "takes"], 0, "*Bia* = *she* → *has lunch*."),
    LS("e10", "Qual frase você ouviu?", "t6l1-s8", "choose_text", ["Rafa doesn't eat fish.", "Rafa doesn't eat chicken.", "Rafa eats fish."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l1-s11", "choose_translation",
       ["A água é a minha bebida favorita.", "A água é a minha comida favorita.", "Eu não bebo água."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l1-s7", "dictation", accept=["There are some eggs on the table."]),
    ORD("e13", "Monte a frase: \"Eu como arroz com frango no almoço.\"", sentence="t6l1-s13", use=P),
]

LESSON = lesson(
    "basico-t6-l1", TOPIC, "Comida e bebida",
    "Comida e bebida do dia a dia, a diferença entre contável e incontável, some/any com incontáveis e as refeições.",
    ["Diferenciar substantivos contáveis e incontáveis", "Usar some e any com incontáveis",
     "Falar das refeições com have lunch e have dinner"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
