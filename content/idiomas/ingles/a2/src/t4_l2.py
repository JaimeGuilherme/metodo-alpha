from alpha import *

TOPIC = "pre-intermediario-t4"
# more/less + adjetivo longo; comparativos irregulares
LEX = ["more", "less", "better", "worse", "farther", "further"]

SENTENCES = [
    S("t4l2-s1", "This sofa is more comfortable than my bed.", "Este sofá é mais confortável que a minha cama.", highlight=["more comfortable than"]),
    S("t4l2-s2", "The apartment in Lincoln Park is more expensive, but it's more comfortable.", "O apartamento em Lincoln Park é mais caro, mas é mais confortável.", highlight=["more expensive", "more comfortable"]),
    S("t4l2-s3", "In my opinion, a safe area is more important than a big kitchen.", "Na minha opinião, uma região segura é mais importante que uma cozinha grande.", highlight=["In my opinion", "more important than"]),
    S("t4l2-s4", "Pilsen is less expensive than Lincoln Park.", "Pilsen é menos caro que Lincoln Park.", highlight=["less expensive"]),
    S("t4l2-s5", "Is the train better than the bus?", "O trem é melhor que o ônibus?", highlight=["better than"]),
    S("t4l2-s6", "The weather today is worse than yesterday.", "O tempo hoje está pior que ontem.", highlight=["worse than"]),
    S("t4l2-s7", "Uptown is farther from downtown.", "Uptown fica mais longe do centro.", highlight=["farther"]),
    S("t4l2-s8", "I agree with you.", "Eu concordo com você.", highlight=["agree"]),
    S("t4l2-s9", "I don't agree. Uptown is noisier.", "Eu não concordo. Uptown é mais barulhento.", highlight=["don't agree"]),
    S("t4l2-s10", "This map is very useful.", "Este mapa é muito útil."),
    S("t4l2-s11", "Lincoln Park is very popular with young people.", "Lincoln Park é muito popular entre os jovens."),
    S("t4l2-s12", "Sam's food is healthy and cheap.", "A comida do Sam é saudável e barata."),
    S("t4l2-s13", "The kitchen is ugly, but the price is perfect!", "A cozinha é feia, mas o preço é perfeito!"),
    S("t4l2-s14", "Basketball is more exciting than baseball.", "O basquete é mais emocionante que o beisebol.", highlight=["more exciting"]),
]

SITUATIONS = [
    SIT("t4l2-d1", "Visitando um apartamento",
        "Domingo, 14 de março. A Emma vai com o Rafa ver um apartamento em Lincoln Park.",
        [
            L("t4l2-d1-1", "emma", "Wow, this living room is bright! And the sofa is very comfortable.", "Nossa, esta sala é clara! E o sofá é muito confortável."),
            L("t4l2-d1-2", "rafa", "Yes, it's more comfortable than Bia's sofa!", "É, é mais confortável que o sofá da Bia!"),
            L("t4l2-d1-3", "emma", "But it's more expensive than the apartment in Uptown.", "Mas é mais caro que o apartamento de Uptown."),
            L("t4l2-d1-4", "rafa", "Yes. But Uptown is farther from my work.", "É. Mas Uptown fica mais longe do meu trabalho."),
            L("t4l2-d1-5", "emma", "In my opinion, a safe area is more important than a big kitchen.", "Na minha opinião, uma região segura é mais importante que uma cozinha grande."),
            L("t4l2-d1-6", "rafa", "I agree with you.", "Eu concordo com você.",
              note="O Rafa quase disse *I'm agree* (✗). Em inglês, *agree* é verbo: *I agree*, *I don't agree*."),
            L("t4l2-d1-7", "emma", "And Pilsen? It's less expensive.", "E Pilsen? É menos caro."),
            L("t4l2-d1-8", "rafa", "Yes. Pilsen is better for me, I think.", "É. Acho que Pilsen é melhor para mim.",
              note="O Rafa quase disse *more better* (✗). *Better* já é o comparativo de *good*: nunca use *more* junto."),
        ], 2),
    SIT("t4l2-d2", "Opiniões no escritório",
        "Segunda-feira, no escritório. O Tom e a Bia falam de esporte e de transporte.",
        [
            L("t4l2-d2-1", "tom", "Bia, in my opinion, basketball is more exciting than baseball.", "Bia, na minha opinião, o basquete é mais emocionante que o beisebol."),
            L("t4l2-d2-2", "bia", "I don't agree. Baseball is more popular in Chicago!", "Não concordo. O beisebol é mais popular em Chicago!"),
            L("t4l2-d2-3", "tom", "OK, OK. And the train? Is the train better than the bus?", "Tá, tá. E o trem? O trem é melhor que o ônibus?"),
            L("t4l2-d2-4", "bia", "Yes. It's faster. But in winter, the bus is worse!", "É. É mais rápido. Mas no inverno o ônibus é pior!"),
            L("t4l2-d2-5", "tom", "I agree. This map is very useful for the trains.", "Concordo. Este mapa é muito útil para os trens."),
        ], 2),
]

VOCAB = [
    V("v2-comfortable", "comfortable", "confortável", "adjetivo", "ˈkʌmftərbəl", "t4l2-s1",
      note="Na fala, 3 sílabas: \"CÂMF-ter-bou\" (o *or* do meio some). Comparativo: *more comfortable*."),
    V("v2-important", "important", "importante", "adjetivo", "ɪmˈpɔːrtənt", "t4l2-s3", note="Acento na 2ª sílaba: \"im-PÓR-tant\"."),
    V("v2-popular", "popular", "popular, que faz sucesso", "adjetivo", "ˈpɑːpjələr", "t4l2-s11", note="*Popular with young people* = popular entre os jovens."),
    V("v2-useful", "useful", "útil", "adjetivo", "ˈjuːsfəl", "t4l2-s10", note="De *use* + *-ful*. O contrário é *useless* (inútil)."),
    V("v2-exciting", "exciting", "emocionante, empolgante", "adjetivo", "ɪkˈsaɪtɪŋ", "t4l2-s14",
      note="Não é \"excitante\" no sentido do português! *An exciting game* = um jogo emocionante."),
    V("v2-ugly", "ugly", "feio", "adjetivo", "ˈʌɡli", "t4l2-s13", note="Contrário: *beautiful*, *nice*. Comparativo: *uglier*."),
    V("v2-perfect", "perfect", "perfeito", "adjetivo", "ˈpɝːfɪkt", "t4l2-s13", note="Já é o máximo: não tem comparativo na fala do dia a dia."),
    V("v2-healthy", "healthy", "saudável", "adjetivo", "ˈhelθi", "t4l2-s12", note="De *health* (saúde). Comparativo: *healthier*."),
    V("v2-opinion", "opinion", "opinião", "substantivo", "əˈpɪnjən", "t4l2-s3", note="*In my opinion* = na minha opinião (com *in*, não *on*)."),
    V("v2-agree", "agree", "concordar", "verbo", "əˈɡriː", "t4l2-s8", note="*I agree with you.* Negativa: *I don't agree*. Nunca *I'm agree*."),
]

GRAMMAR = [
    G("g-more-less", "Adjetivo longo: more comfortable, less expensive", 6, [
        T("Adjetivos **longos** (2 sílabas sem *-y*, ou 3 ou mais) não ganham *-er*. Use **more** (mais) ou **less** (menos) antes:\n\n"
          "- *comfortable → more comfortable*;\n"
          "- *expensive → more expensive* / *less expensive*;\n"
          "- *important → more important*.\n\n"
          "Adjetivos de 2 sílabas com *-y* seguem a regra curta: *noisy → noisier*, *healthy → healthier*, *ugly → uglier*."),
        TB(["Adjetivo", "Mais", "Menos"],
           [["expensive", "more expensive", "less expensive"], ["comfortable", "more comfortable", "less comfortable"], ["healthy", "healthier", "less healthy"]]),
        PAT("Comparação", "<A>", "is", "more / less", "<adjetivo longo>", "than", "<B>"),
        EX("t4l2-s1"), EX("t4l2-s4"), EX("t4l2-s14"),
        WARN("✗ *expensiver* → ✓ *more expensive*\n\n✗ *more noisy* → ✓ *noisier*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-better-worse", "Os irregulares: better, worse, farther", 5, [
        T("Três comparativos não seguem regra nenhuma:\n\n"
          "- **good → better** (melhor);\n"
          "- **bad → worse** (pior);\n"
          "- **far → farther** (mais longe). Também existe **further**, mais comum no sentido de \"adicional\"."),
        TB(["Adjetivo", "Comparativo"], [["good", "better"], ["bad", "worse"], ["far", "farther / further"]]),
        EX("t4l2-s5"), EX("t4l2-s6"), EX("t4l2-s7"),
        WARN("✗ *more better*, ✗ *more good*, ✗ *gooder* → ✓ *better*\n\n✗ *more bad* → ✓ *worse*"),
    ], practice=["e4", "e5", "e6"]),
    G("g-agree", "Dar opinião: In my opinion, I agree", 4, [
        T("Para dar e discutir opiniões:\n\n"
          "- **In my opinion, …** = na minha opinião;\n"
          "- **I agree (with you).** = concordo (com você);\n"
          "- **I don't agree.** = não concordo.\n\n"
          "*Agree* é **verbo**, como *like*: não leva *am*."),
        EX("t4l2-s3"), EX("t4l2-s8"), EX("t4l2-s9"),
        WARN("✗ *I'm agree.* → ✓ *I agree.*\n\n✗ *I'm not agree.* → ✓ *I don't agree.*"),
        TIP("*Comfortable* tem 4 letras a mais do que se ouve: o americano fala \"CÂMF-ter-bou\", em 3 sílabas."),
    ], practice=["e7", "e8"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com o comparativo.", "This sofa is ___ than my bed.", ["more comfortable", "comfortabler", "more comfortabler"], 0,
       "Adjetivo longo: **more** + adjetivo."),
    MC("e2", "grammar", "Complete: \"menos caro\".", "Pilsen is ___ expensive than Lincoln Park.", ["less", "more", "much"], 0, "*Less* + adjetivo = menos."),
    MC("e3", "grammar", "Qual comparativo está certo para *healthy*?", "Sam's food is ___ than fast food.", ["healthier", "more healthy", "more healthier"], 0,
       "2 sílabas com *-y*: **-ier**."),
    FB("e4", "grammar", "Escreva o comparativo de *good*.", "Is the train [[1]] than the bus?", [["better"]], "*Good → better*."),
    FB("e5", "grammar", "Escreva o comparativo de *bad*.", "The weather today is [[1]] than yesterday.", [["worse"]], "*Bad → worse*."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Pilsen is better for me.", "Pilsen is more better for me.", "Pilsen is more good for me."], 0, "*Better* já é comparativo."),
    MC("e7", "grammar", "Concorde com a Emma.", "A safe area is more important. ___", ["I agree with you.", "I'm agree with you.", "I agree to you."], 0,
       "*Agree* é verbo: *I agree with you*."),
    MC("e8", "vocabulary", "Complete: \"Na minha opinião…\"", "___ my opinion, basketball is more exciting.", ["In", "On", "For"], 0, "*In my opinion*."),
    MC("e9", "vocabulary", "O que significa *exciting*?", "Basketball is more exciting than baseball.", ["emocionante", "excitante", "cansativo"], 0,
       "*Exciting* = emocionante, empolgante."),
    ORD("e10", "Monte a frase: \"Este mapa é muito útil.\"", sentence="t4l2-s10", distractors=["more"]),
    LS("e11", "Qual frase você ouviu?", "t4l2-s2", "choose_text",
       ["The apartment in Lincoln Park is more expensive, but it's more comfortable.",
        "The apartment in Lincoln Park is less expensive, but it's more comfortable.",
        "The apartment in Lincoln Park is more expensive, but it's less comfortable."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l2-s8", "dictation", accept=["I agree with you."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t4-l2", TOPIC, "Mais confortável, melhor",
    "Comparativo dos adjetivos longos com more e less, os irregulares better, worse e farther, e como dar opinião com In my opinion e I agree.",
    ["Comparar com adjetivos longos (more/less)", "Usar better, worse e farther",
     "Dar opinião e concordar ou discordar", "Evitar more better e I'm agree"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
