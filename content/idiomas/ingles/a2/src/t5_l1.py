from alpha import *

TOPIC = "pre-intermediario-t5"
# a few (contável) × a little (incontável); lots of e a little já são do A1
LEX = ["few"]

SENTENCES = [
    S("t5l1-s1", "This soup has a lot of vegetables.", "Esta sopa tem muitos legumes.", highlight=["a lot of"]),
    S("t5l1-s2", "We need lots of tomatoes for this recipe.", "Precisamos de muitos tomates para esta receita.", highlight=["lots of"]),
    S("t5l1-s3", "Add a few onions.", "Coloque algumas cebolas.", highlight=["a few"]),
    S("t5l1-s4", "Put a little oil in the bowl.", "Coloque um pouco de óleo na tigela.", highlight=["a little"]),
    S("t5l1-s5", "Add a little salt and a little pepper.", "Coloque um pouco de sal e um pouco de pimenta.", highlight=["a little"]),
    S("t5l1-s6", "Would you like some lemon?", "Você quer um pouco de limão?", highlight=["some"]),
    S("t5l1-s7", "Can I have some bread, please?", "Pode me dar um pouco de pão, por favor?", highlight=["some"]),
    S("t5l1-s8", "Mix the butter and the sugar in a bowl.", "Misture a manteiga e o açúcar numa tigela."),
    S("t5l1-s9", "This is my mother's recipe.", "Esta é a receita da minha mãe."),
    S("t5l1-s10", "Use a big spoon.", "Use uma colher grande."),
    S("t5l1-s11", "There are only a few eggs in the fridge.", "Só tem uns poucos ovos na geladeira.", highlight=["a few"]),
    S("t5l1-s12", "I have a little time now.", "Agora eu tenho um pouco de tempo.", highlight=["a little"]),
    S("t5l1-s13", "We have lots of soup for the family.", "Temos muita sopa para a família."),
]

SITUATIONS = [
    SIT("t5l1-d1", "A sopa do Sam",
        "Sábado, 3 de abril. Na cozinha do restaurante da família, o Sam ensina a Bia e o Rafa a fazer uma sopa de legumes. A Emma vem jantar, então a sopa não leva carne.",
        [
            L("t5l1-d1-1", "sam", "OK, this is my mother's recipe. It has a lot of vegetables.", "Bom, esta é a receita da minha mãe. Ela tem muitos legumes."),
            L("t5l1-d1-2", "bia", "What do we need?", "Do que a gente precisa?"),
            L("t5l1-d1-3", "sam", "We need lots of tomatoes, a few onions and a little oil.", "Precisamos de muitos tomates, algumas cebolas e um pouco de óleo."),
            L("t5l1-d1-4", "rafa", "How many onions?", "Quantas cebolas?"),
            L("t5l1-d1-5", "sam", "Only a few. Three onions.", "Só algumas. Três cebolas."),
            L("t5l1-d1-6", "rafa", "And water?", "E água?"),
            L("t5l1-d1-7", "sam", "A lot of water. Eight cups.", "Bastante água. Oito xícaras.",
              note="O Rafa quase disse *a few water* (✗). *Water* é incontável: **a little water** ou **a lot of water**."),
            L("t5l1-d1-8", "bia", "Now we add salt?", "Agora a gente coloca sal?"),
            L("t5l1-d1-9", "sam", "Yes. Add a little salt and a little pepper. Use the big spoon.", "Isso. Coloquem um pouco de sal e um pouco de pimenta. Usem a colher grande."),
            L("t5l1-d1-10", "rafa", "Wow! It's very good!", "Nossa! Está muito bom!"),
        ], 3),
    SIT("t5l1-d2", "Na mesa",
        "Na hora do jantar, a Emma chega.",
        [
            L("t5l1-d2-1", "sam", "Emma, would you like some soup?", "Emma, você quer um pouco de sopa?"),
            L("t5l1-d2-2", "emma", "Yes, please! Is there meat in it?", "Quero, por favor! Tem carne?"),
            L("t5l1-d2-3", "sam", "No. Only vegetables.", "Não. Só legumes."),
            L("t5l1-d2-4", "emma", "Perfect! Can I have some bread, too?", "Perfeito! Pode me dar um pouco de pão também?"),
            L("t5l1-d2-5", "bia", "And would you like some lemon? It's very good in the soup.", "E você quer um pouco de limão? Fica muito bom na sopa."),
        ], 2),
]

VOCAB = [
    V("v2-recipe", "recipe", "receita (de cozinha)", "substantivo", "ˈresəpi", "t5l1-s9", note="Três sílabas: \"RÉ-ci-pi\". A receita médica é *prescription*."),
    V("v2-butter", "butter", "manteiga", "substantivo (incontável)", "ˈbʌtər", "t5l1-s8", note="No americano, o *tt* soa quase como um *r* do português: \"BÂ-rer\"."),
    V("v2-oil", "oil", "óleo; azeite", "substantivo (incontável)", "ɔɪl", "t5l1-s4", note="Azeite de oliva é *olive oil*."),
    V("v2-salt", "salt", "sal", "substantivo (incontável)", "sɔːlt", "t5l1-s5", note="*A little salt* = um pouco de sal."),
    V("v2-pepper", "pepper", "pimenta-do-reino; pimentão", "substantivo", "ˈpepər", "t5l1-s5", note="*Salt and pepper* vêm juntos na mesa americana."),
    V("v2-onion", "onion", "cebola", "substantivo", "ˈʌnjən", "t5l1-s3", note="Começa com som de *a* fechado: \"ÂN-ion\"."),
    V("v2-spoon", "spoon", "colher", "substantivo", "spuːn", "t5l1-s10", note="*A teaspoon* = colher de chá; *a tablespoon* = colher de sopa."),
    V("v2-bowl", "bowl", "tigela", "substantivo", "boʊl", "t5l1-s8", note="Rima com *hole*: \"bôul\". *A bowl of soup* = um prato fundo de sopa."),
    V("v2-mix", "mix", "misturar", "verbo", "mɪks", "t5l1-s8", note="*Mix the butter and the sugar.*"),
    V("v2-add", "add", "acrescentar, colocar", "verbo", "æd", "t5l1-s3", note="Na receita: *Add a little salt.* Regular: *added*."),
    V("v2-soup", "soup", "sopa", "substantivo (incontável)", "suːp", "t5l1-s1", note="Se pronuncia \"súp\", sem o *o*."),
    V("v2-lemon", "lemon", "limão (amarelo)", "substantivo", "ˈlemən", "t5l1-s6", note="O limão verde é *lime*. Nos EUA, o mais comum é o amarelo."),
]

GRAMMAR = [
    G("g-alot-few-little", "Muito, alguns, um pouco: a lot of, a few, a little", 7, [
        T("**A lot of** / **lots of** = muito(s), com qualquer substantivo:\n\n"
          "- *a lot of vegetables* (contável), *a lot of water* (incontável).\n\n"
          "Para **pouca quantidade**, o inglês separa:\n\n"
          "- **a few** + contável no plural: *a few onions*, *a few eggs* (alguns, uns poucos);\n"
          "- **a little** + incontável: *a little oil*, *a little salt*, *a little time* (um pouco de)."),
        TB(["", "Contável (plural)", "Incontável"],
           [["muito", "a lot of onions", "a lot of water"], ["pouco", "a few onions", "a little water"]]),
        EX("t5l1-s1"), EX("t5l1-s2"), EX("t5l1-s3"), EX("t5l1-s4"),
        WARN("✗ *a few water* → ✓ *a little water*\n\n✗ *a little eggs* → ✓ *a few eggs*\n\n✗ *much people* → ✓ *a lot of people*"),
        TIP("Sem o *a*, o sentido fica negativo: *few people* = quase ninguém; *a few people* = algumas pessoas."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-some-ofertas", "Some em ofertas e pedidos", 4, [
        T("Você já sabe que *some* aparece na afirmativa e *any* na pergunta. A exceção: em **ofertas** e **pedidos**, a pergunta usa **some**:\n\n"
          "- oferta: *Would you like some soup?*\n"
          "- pedido: *Can I have some bread, please?*"),
        EX("t5l1-s6"), EX("t5l1-s7"),
        WARN("✗ *Would you like any soup?* (oferta) → ✓ *Would you like some soup?*"),
        CULT("Receitas americanas medem em xícaras e colheres (*cups*, *tablespoons*, *teaspoons*), não em gramas: *1 cup of water* tem cerca de 240 ml."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com contável.", "Add ___ onions.", ["a few", "a little", "much"], 0, "*Onions* é contável no plural: **a few**."),
    MC("e2", "grammar", "Complete com incontável.", "Put ___ oil in the bowl.", ["a little", "a few", "many"], 0, "*Oil* é incontável: **a little**."),
    FB("e3", "grammar", "Complete com *a few* ou *a little*.", "There are only [[1]] eggs in the fridge.", [["a few"]], "*Eggs* é contável: **a few**."),
    FB("e4", "grammar", "Complete com *a few* ou *a little*.", "I have [[1]] time now.", [["a little"]], "*Time* é incontável: **a little**."),
    MC("e5", "grammar", "Ofereça sopa.", "___ some soup?", ["Would you like", "Do you like any", "Would you like any"], 0, "Oferta: *Would you like some…?*"),
    MC("e6", "grammar", "Peça pão.", "Can I have ___ bread, please?", ["some", "any", "a few"], 0, "Pedido: *some*."),
    MC("e7", "vocabulary", "O que significa *recipe*?", "This is my mother's recipe.", ["receita", "recibo", "refeição"], 0, "*Recipe* = receita de cozinha."),
    MC("e8", "vocabulary", "Complete: \"Misture a manteiga e o açúcar numa tigela.\"", "Mix the ___ and the sugar in a bowl.", ["butter", "salt", "oil"], 0,
       "*Butter* = manteiga."),
    MC("e9", "vocabulary", "Qual palavra soa /suːp/?", "This soup has a lot of vegetables.", ["soup", "spoon", "salt"], 0, "*Soup* = \"súp\"."),
    ORD("e10", "Monte a frase: \"Coloque um pouco de sal e um pouco de pimenta.\"", sentence="t5l1-s5", distractors=["few"]),
    LS("e11", "Qual frase você ouviu?", "t5l1-d1-3", "choose_text",
       ["We need lots of tomatoes, a few onions and a little oil.", "We need a few tomatoes, lots of onions and a little oil.",
        "We need lots of tomatoes, a little onion and a few oils."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l1-s3", "dictation", accept=["Add a few onions."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t5-l1", TOPIC, "Cozinhando com o Sam",
    "A lot of e lots of para muito; a few (contável) e a little (incontável) para pouco; some em ofertas e pedidos; vocabulário de cozinha.",
    ["Falar de quantidade com a lot of e lots of", "Escolher entre a few e a little", "Oferecer e pedir com some",
     "Seguir uma receita simples"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
