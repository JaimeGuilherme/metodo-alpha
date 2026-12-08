from alpha import *

TOPIC = "pre-intermediario-t4"
# as…as e too já são do A1; enough entra aqui
LEX = ["enough"]

SENTENCES = [
    S("t4l4-s1", "This apartment is as big as Bia's apartment.", "Este apartamento é tão grande quanto o da Bia.", highlight=["as big as"]),
    S("t4l4-s2", "Pilsen isn't as expensive as Lincoln Park.", "Pilsen não é tão caro quanto Lincoln Park.", highlight=["isn't as expensive as"]),
    S("t4l4-s3", "Lincoln Park is too expensive for me.", "Lincoln Park é caro demais para mim.", highlight=["too expensive"]),
    S("t4l4-s4", "The bedroom isn't big enough for my bed.", "O quarto não é grande o suficiente para a minha cama.", highlight=["big enough"]),
    S("t4l4-s5", "Is the kitchen warm enough in winter?", "A cozinha é quente o suficiente no inverno?", highlight=["warm enough"]),
    S("t4l4-s6", "There isn't much space in the kitchen.", "Não tem muito espaço na cozinha."),
    S("t4l4-s7", "The closet is very small.", "O armário embutido é muito pequeno."),
    S("t4l4-s8", "The apartment has a small balcony.", "O apartamento tem uma varandinha."),
    S("t4l4-s9", "Linda has a beautiful garden.", "A Linda tem um jardim lindo."),
    S("t4l4-s10", "The kids play in the yard.", "As crianças brincam no quintal."),
    S("t4l4-s11", "Is there a garage?", "Tem garagem?"),
    S("t4l4-s12", "The rent is 1,100 dollars with heat.", "O aluguel é 1.100 dólares com aquecimento.", tts="The rent is eleven hundred dollars with heat."),
    S("t4l4-s13", "In summer, you need air conditioning.", "No verão, você precisa de ar-condicionado."),
    S("t4l4-s14", "The washing machine is downstairs.", "A máquina de lavar fica lá embaixo."),
    S("t4l4-s15", "It's too cold to sit on the balcony.", "Está frio demais para sentar na varanda.", highlight=["too cold"]),
]

SITUATIONS = [
    SIT("t4l4-d1", "O apartamento de Pilsen",
        "Sábado, 20 de março. O Sam vai com o Rafa ver o apartamento de Pilsen, perto do restaurante da família dele.",
        [
            L("t4l4-d1-1", "sam", "What do you think?", "O que você acha?"),
            L("t4l4-d1-2", "rafa", "It's nice. It isn't as big as Bia's apartment, but it's bright.", "É legal. Não é tão grande quanto o da Bia, mas é claro."),
            L("t4l4-d1-3", "sam", "And the bedroom?", "E o quarto?"),
            L("t4l4-d1-4", "rafa", "The bedroom isn't big enough for my bed. And the closet is very small.", "O quarto não é grande o suficiente para a minha cama. E o armário é muito pequeno.",
              note="O Rafa quase disse *enough big* (✗). *Enough* vem **depois** do adjetivo: *big enough*."),
            L("t4l4-d1-5", "sam", "Is there a balcony?", "Tem varanda?"),
            L("t4l4-d1-6", "rafa", "Yes, a small balcony. But it's too cold to sit on the balcony now!", "Tem, uma varandinha. Mas agora está frio demais para sentar nela!"),
            L("t4l4-d1-7", "sam", "And the rent?", "E o aluguel?"),
            L("t4l4-d1-8", "rafa", "The rent is 1,100 dollars with heat. It isn't too expensive.", "O aluguel é 1.100 dólares com aquecimento. Não é caro demais.",
              tts="The rent is eleven hundred dollars with heat. It isn't too expensive.",
              note="O Rafa quase disse *too much expensive* (✗). Antes de adjetivo, só **too**: *too expensive*."),
        ], 2),
    SIT("t4l4-d2", "Dicas da Linda",
        "No domingo, a Linda dá dicas ao Rafa sobre apartamentos em Chicago.",
        [
            L("t4l4-d2-1", "linda", "Is there a washing machine in the apartment?", "Tem máquina de lavar no apartamento?"),
            L("t4l4-d2-2", "rafa", "No. The washing machine is downstairs.", "Não. A máquina de lavar fica lá embaixo."),
            L("t4l4-d2-3", "linda", "That's OK. Many apartments in Chicago are like that. And air conditioning?", "Tudo bem. Muitos apartamentos em Chicago são assim. E ar-condicionado?"),
            L("t4l4-d2-4", "rafa", "No. Do I need air conditioning?", "Não. Eu preciso de ar-condicionado?"),
            L("t4l4-d2-5", "linda", "Yes! In summer, Chicago is as hot as Rio!", "Precisa! No verão, Chicago é tão quente quanto o Rio!"),
            L("t4l4-d2-6", "rafa", "Really? OK. Thanks, Linda!", "Sério? Tá. Obrigado, Linda!"),
        ], 2),
]

VOCAB = [
    V("v2-space", "space", "espaço", "substantivo", "speɪs", "t4l4-s6", note="Incontável no sentido de \"lugar\": *much space*, *a lot of space*."),
    V("v2-closet", "closet", "armário embutido, closet", "substantivo", "ˈklɑːzɪt", "t4l4-s7", note="Nos EUA, quase todo quarto tem um *closet* na parede."),
    V("v2-balcony", "balcony", "varanda, sacada", "substantivo", "ˈbælkəni", "t4l4-s8", note="Acento na 1ª sílaba: \"BÉL-co-ni\"."),
    V("v2-garden", "garden", "jardim; horta", "substantivo", "ˈɡɑːrdən", "t4l4-s9", note="Pode ter flores ou verduras: *a vegetable garden* = uma horta."),
    V("v2-yard", "yard", "quintal", "substantivo", "jɑːrd", "t4l4-s10", note="Americano: o terreno em volta da casa (*front yard*, *backyard*)."),
    V("v2-garage", "garage", "garagem", "substantivo", "ɡəˈrɑːʒ", "t4l4-s11", note="Acento na 2ª sílaba no americano: \"ga-RÁJ\"."),
    V("v2-heat", "heat", "aquecimento; calor", "substantivo", "hiːt", "t4l4-s12", note="Nos anúncios, *heat included* = aquecimento incluído no aluguel."),
    V("v2-air-conditioning", "air conditioning", "ar-condicionado", "substantivo", "ˈer kənˌdɪʃənɪŋ", "t4l4-s13",
      note="Incontável: *Do you have air conditioning?* Na fala, também *AC* (\"ei-ci\")."),
    V("v2-washing-machine", "washing machine", "máquina de lavar roupa", "substantivo", "ˈwɑːʃɪŋ məˌʃiːn", "t4l4-s14",
      note="Em muitos prédios, as máquinas ficam no porão e funcionam com moedas ou cartão."),
]

GRAMMAR = [
    G("g-as-as", "Tão… quanto: as big as, not as expensive as", 5, [
        T("Para dizer que duas coisas são **iguais**, use **as** + adjetivo + **as**:\n\n"
          "- *This apartment is **as big as** Bia's apartment.* (tão grande quanto)\n\n"
          "Na negativa, **not as … as** = não tão… quanto (é menor, mais barato…):\n\n"
          "- *Pilsen **isn't as expensive as** Lincoln Park.* (= Pilsen é mais barato)\n\n"
          "O adjetivo fica **simples**, sem *-er* e sem *more*."),
        PAT("Igualdade", "<A>", "is / isn't", "as", "<adjetivo>", "as", "<B>"),
        EX("t4l4-s1"), EX("t4l4-s2"),
        WARN("✗ *as bigger as* → ✓ *as big as*\n\n✗ *as expensive than* → ✓ *as expensive as*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-too-enough", "Demais e o suficiente: too expensive, big enough", 7, [
        T("**Too** + adjetivo = demais (é um **problema**):\n\n"
          "- *Lincoln Park is **too expensive** for me.* (não dá para pagar)\n"
          "- *It's **too cold** to sit on the balcony.*\n\n"
          "Adjetivo + **enough** = o suficiente (*enough* vem **depois**):\n\n"
          "- *The bedroom isn't **big enough** for my bed.*\n"
          "- *Is the kitchen **warm enough** in winter?*\n\n"
          "Compare: *very expensive* (muito caro, mas talvez dê) × *too expensive* (caro demais, não dá)."),
        TB(["Estrutura", "Exemplo", "Sentido"],
           [["too + adjetivo", "too expensive", "caro demais"], ["adjetivo + enough", "big enough", "grande o suficiente"],
            ["not + adjetivo + enough", "not warm enough", "não é quente o suficiente"]]),
        EX("t4l4-s3"), EX("t4l4-s15"), EX("t4l4-s4"), EX("t4l4-s5"),
        WARN("✗ *too much expensive* → ✓ *too expensive*\n\n✗ *enough big* → ✓ *big enough*"),
        CULT("Em muitos prédios antigos de Chicago, a lavanderia fica no porão (*the laundry room*), com máquinas que funcionam com moedas de 25 centavos ou cartão. Ar-condicionado raramente vem incluído: muita gente compra um aparelho de janela no verão."),
    ], practice=["e4", "e5", "e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete: \"tão grande quanto\".", "This apartment is ___ Bia's apartment.", ["as big as", "as bigger as", "as big than"], 0,
       "*As* + adjetivo simples + *as*."),
    MC("e2", "grammar", "O que a frase quer dizer?", "Pilsen isn't as expensive as Lincoln Park.",
       ["Pilsen é mais barato que Lincoln Park.", "Pilsen é tão caro quanto Lincoln Park.", "Pilsen é mais caro que Lincoln Park."], 0,
       "*Not as expensive as* = não é tão caro quanto, ou seja, é mais barato."),
    FB("e3", "grammar", "Complete a igualdade.", "In summer, Chicago is [[1]] hot [[2]] Rio!", [["as"], ["as"]], "*As hot as* = tão quente quanto."),
    MC("e4", "grammar", "Complete: \"caro demais\".", "Lincoln Park is ___ for me.", ["too expensive", "too much expensive", "expensive enough"], 0,
       "Antes de adjetivo: só *too*."),
    MC("e5", "grammar", "Complete: \"grande o suficiente\".", "The bedroom isn't ___ for my bed.", ["big enough", "enough big", "too big"], 0, "*Enough* vem depois do adjetivo."),
    FB("e6", "grammar", "Complete com *too* ou *enough*.", "Is the kitchen warm [[1]] in winter?", [["enough"]], "Adjetivo + **enough**."),
    MC("e7", "grammar", "Qual frase mostra um problema (não dá)?", "Escolha a frase certa.",
       ["It's too cold to sit on the balcony.", "It's very nice to sit on the balcony.", "It's warm enough to sit on the balcony."], 0,
       "*Too* = demais, com sentido de problema."),
    MC("e8", "vocabulary", "O que é *a washing machine*?", "The washing machine is downstairs.", ["máquina de lavar roupa", "máquina de lavar louça", "secadora"], 0,
       "*Washing machine* = máquina de lavar roupa."),
    MC("e9", "vocabulary", "Complete: \"As crianças brincam no quintal.\"", "The kids play in the ___.", ["yard", "closet", "garage"], 0, "*Yard* = quintal."),
    ORD("e10", "Monte a frase: \"Lincoln Park é caro demais para mim.\"", sentence="t4l4-s3", distractors=["much"]),
    LS("e11", "O que significa a frase que você ouviu?", "t4l4-s12", "choose_translation",
       ["O aluguel é 1.100 dólares com aquecimento.", "O aluguel é 1.100 dólares sem aquecimento.", "O aluguel é 1.400 dólares com aquecimento."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l4-s4", "dictation", accept=["The bedroom isn't big enough for my bed.", "The bedroom is not big enough for my bed."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t4-l4", TOPIC, "Tão… quanto, demais, o suficiente",
    "As…as e not as…as para comparar, too + adjetivo para problemas, adjetivo + enough para o suficiente, e as partes de um apartamento americano.",
    ["Dizer que duas coisas são iguais (as…as)", "Usar not as…as", "Usar too e enough no lugar certo",
     "Descrever o espaço de um apartamento"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
