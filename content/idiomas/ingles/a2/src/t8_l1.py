from alpha import *

TOPIC = "pre-intermediario-t8"
# adjetivos -ed × -ing e as preposições de sentimento
LEX = ["tiring", "about"]

SENTENCES = [
    S("t8l1-s1", "I'm bored. This movie is boring.", "Estou entediado. Este filme é chato.", highlight=["bored", "boring"]),
    S("t8l1-s2", "Are you interested in art?", "Você se interessa por arte?", highlight=["interested in"]),
    S("t8l1-s3", "Emma is excited about the marathon.", "A Emma está animada com a maratona.", highlight=["excited about"]),
    S("t8l1-s4", "We were surprised. The end was very surprising.", "Ficamos surpresos. O final foi muito surpreendente."),
    S("t8l1-s5", "Tom is worried about Ben.", "O Tom está preocupado com o Ben.", highlight=["worried about"]),
    S("t8l1-s6", "Lily is scared of dogs.", "A Lily tem medo de cachorro.", highlight=["scared of"]),
    S("t8l1-s7", "Are you afraid of the dark?", "Você tem medo do escuro?", highlight=["afraid of"]),
    S("t8l1-s8", "Linda was angry. The music was very loud.", "A Linda ficou brava. A música estava muito alta."),
    S("t8l1-s9", "I feel relaxed after yoga.", "Eu me sinto relaxada depois da ioga."),
    S("t8l1-s10", "I have a good feeling about the marathon.", "Tenho um bom pressentimento sobre a maratona."),
    S("t8l1-s11", "Running is tiring, but it's exciting.", "Correr é cansativo, mas é empolgante.", highlight=["tiring", "exciting"]),
    S("t8l1-s12", "I'm not bored. I'm tired!", "Não estou entediado. Estou cansado!"),
]

SITUATIONS = [
    SIT("t8l1-d1", "Animada e preocupada",
        "Segunda-feira, 9 de agosto. Faltam dois meses para a Maratona de Chicago, e a Emma chega cansada ao escritório.",
        [
            L("t8l1-d1-1", "bia", "Emma, you look tired. Are you OK?", "Emma, você está com cara de cansada. Tudo bem?"),
            L("t8l1-d1-2", "emma", "I'm fine. I went running for three hours yesterday. Running is tiring!", "Estou bem. Fui correr por três horas ontem. Correr cansa!"),
            L("t8l1-d1-3", "bia", "Wow! Are you excited about the marathon?", "Nossa! Você está animada com a maratona?"),
            L("t8l1-d1-4", "emma", "Yes, I'm very excited. But I'm a little worried, too.", "Sim, estou muito animada. Mas também estou um pouco preocupada."),
            L("t8l1-d1-5", "tom", "Why are you worried? You run every day!", "Por que você está preocupada? Você corre todo dia!"),
            L("t8l1-d1-6", "emma", "It's my first marathon. I'm scared of the last part.", "É a minha primeira maratona. Tenho medo da parte final."),
            L("t8l1-d1-7", "bia", "Don't be afraid. We're going to be there!", "Não tenha medo. A gente vai estar lá!"),
            L("t8l1-d1-8", "tom", "Ben and Lily are very interested in the marathon. They want to see you!", "O Ben e a Lily estão muito interessados na maratona. Eles querem te ver!"),
            L("t8l1-d1-9", "emma", "Really? That's great! I have a good feeling about it now.", "Sério? Que ótimo! Agora estou com um bom pressentimento."),
        ], 2),
    SIT("t8l1-d2", "Depois do cinema",
        "Sábado, 14 de agosto. O Rafa e o Sam saem do cinema.",
        [
            L("t8l1-d2-1", "sam", "Well, what did you think of the movie?", "E aí, o que você achou do filme?"),
            L("t8l1-d2-2", "rafa", "I was bored. It was very long and boring.", "Fiquei entediado. Foi muito longo e chato.",
              note="O Rafa quase disse *I was boring* (✗), que significa \"eu era chato\"! Como a pessoa se sente: **-ed** (*bored*). O que causa: **-ing** (*boring*)."),
            L("t8l1-d2-3", "sam", "Really? I was surprised. The end was very surprising!", "Sério? Eu fiquei surpreso. O final foi muito surpreendente!"),
            L("t8l1-d2-4", "rafa", "Maybe. But I'm more interested in funny movies.", "Pode ser. Mas eu me interesso mais por filme engraçado."),
            L("t8l1-d2-5", "sam", "OK, next time you choose!", "Tá, da próxima vez você escolhe!"),
            L("t8l1-d2-6", "rafa", "Great! Are you afraid of dogs? There is a big dog in my favorite movie!", "Ótimo! Você tem medo de cachorro? Tem um cachorro grande no meu filme favorito!"),
            L("t8l1-d2-7", "sam", "Me? No! Well… a little.", "Eu? Não! Bom… um pouco."),
        ], 2),
]

VOCAB = [
    V("v2-bored", "bored", "entediado", "adjetivo", "bɔːrd", "t8l1-s1", note="*-ed* = como a pessoa se sente. *Boring* = chato, que dá tédio. ✗ *I'm boring* = sou chato!"),
    V("v2-interested", "interested", "interessado", "adjetivo", "ˈɪntrəstɪd", "t8l1-s2", note="Com **in**: *interested in art*. ✗ *interesting in*."),
    V("v2-excited", "excited", "animado, empolgado", "adjetivo", "ɪkˈsaɪtɪd", "t8l1-s3", note="Com **about**: *excited about the marathon*. Não é \"excitado\"."),
    V("v2-surprised", "surprised", "surpreso", "adjetivo", "sərˈpraɪzd", "t8l1-s4", note="O que causa a surpresa é *surprising*."),
    V("v2-worried", "worried", "preocupado", "adjetivo", "ˈwɝːid", "t8l1-s5", note="Com **about**: *worried about Ben*."),
    V("v2-scared", "scared", "com medo, assustado", "adjetivo", "skerd", "t8l1-s6", note="Com **of**: *scared of dogs*. *Scary* = assustador: *a scary movie*."),
    V("v2-afraid", "afraid", "com medo", "adjetivo", "əˈfreɪd", "t8l1-s7", note="Com **of**: *afraid of the dark*. *Afraid* não vem antes do substantivo: *a scared dog*, não *an afraid dog*."),
    V("v2-angry", "angry", "bravo, irritado", "adjetivo", "ˈæŋɡri", "t8l1-s8", note="*Angry with* (alguém) / *angry about* (algo)."),
    V("v2-relaxed", "relaxed", "relaxado, tranquilo", "adjetivo", "rɪˈlækst", "t8l1-s9", note="O *-ed* soa /t/: \"ri-LÉKST\". O que relaxa é *relaxing*."),
    V("v2-feeling", "feeling", "sentimento, sensação, pressentimento", "substantivo", "ˈfiːlɪŋ", "t8l1-s10", note="*I have a good feeling about it* = estou com um bom pressentimento."),
]

GRAMMAR = [
    G("g-ed-ing", "Bored ou boring? Adjetivos -ed e -ing", 6, [
        T("Muitos adjetivos têm duas formas:\n\n"
          "- **-ed**: como a **pessoa se sente** (*I'm bored* = estou entediado).\n"
          "- **-ing**: a **coisa que causa** o sentimento (*The movie is boring* = o filme é chato).\n\n"
          "*I'm bored. This movie is boring.*"),
        TB(["Como me sinto (-ed)", "O que causa (-ing)"],
           [["bored", "boring"], ["interested", "interesting"], ["excited", "exciting"], ["surprised", "surprising"],
            ["relaxed", "relaxing"], ["tired", "tiring"]]),
        EX("t8l1-s1"), EX("t8l1-s4"), EX("t8l1-s11"), EX("t8l1-s12"),
        WARN("✗ *I'm boring.* (= sou chato!) → ✓ *I'm bored.* (= estou entediado)\n\n✗ *I'm tiring.* → ✓ *I'm tired.*"),
        TIP("Revisão do *-ed*: /d/ em *bored*, *scared*; /t/ em *relaxed*; /ɪd/ depois de *t* e *d*: *interested*, *excited*."),
    ], practice=["e1", "e2", "e3"]),
    G("g-afraid-of", "Afraid of, interested in, worried about", 5, [
        T("Cada adjetivo de sentimento tem a sua preposição. Decore em bloco:"),
        TB(["Adjetivo", "Preposição", "Exemplo"],
           [["afraid / scared", "of", "Lily is scared of dogs."], ["interested", "in", "Are you interested in art?"],
            ["excited / worried", "about", "Tom is worried about Ben."], ["angry", "with (alguém) / about (algo)", "Linda was angry with the neighbors."]]),
        EX("t8l1-s2"), EX("t8l1-s3"), EX("t8l1-s5"), EX("t8l1-s6"), EX("t8l1-s7"),
        WARN("✗ *I'm interesting in art.* → ✓ *I'm interested in art.*\n\n✗ *afraid from the dark* → ✓ *afraid of the dark*"),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete.", "This movie is very long. I'm ___.", ["bored", "boring", "bore"], 0, "Como a pessoa se sente: **-ed**."),
    MC("e2", "grammar", "Complete.", "Running is ___, but it's exciting.", ["tiring", "tired", "tire"], 0, "O que causa o cansaço: **-ing**."),
    MC("e3", "grammar", "O que significa *I'm boring*?", "Escolha o sentido.", ["Eu sou chato.", "Estou entediado.", "Estou cansado."], 0,
       "*I'm boring* = sou chato. Entediado é *bored*."),
    FB("e4", "grammar", "Complete com a preposição.", "Are you interested [[1]] art?", [["in"]], "*Interested* **in**."),
    MC("e5", "grammar", "Complete.", "Lily is scared ___ dogs.", ["of", "from", "with"], 0, "*Scared / afraid* **of**."),
    MC("e6", "grammar", "Complete.", "Tom is worried ___ Ben.", ["about", "of", "in"], 0, "*Worried* **about**."),
    MC("e7", "vocabulary", "O que significa *excited* aqui?", "Emma is excited about the marathon.", ["animada", "excitada", "cansada"], 0,
       "*Excited* = animado, empolgado."),
    MC("e8", "vocabulary", "O que significa *I have a good feeling about it*?", "Escolha o sentido.",
       ["Estou com um bom pressentimento.", "Estou me sentindo bem.", "Tenho bons sentimentos por ele."], 0, "*Feeling* = sensação, pressentimento."),
    MC("e9", "vocabulary", "Escolha o adjetivo.", "Linda was ___. The music was very loud.", ["angry", "relaxed", "interested"], 0, "*Angry* = brava."),
    ORD("e10", "Monte a frase: \"A Lily tem medo de cachorro.\"", sentence="t8l1-s6", distractors=["from"]),
    LS("e11", "Qual frase você ouviu?", "t8l1-s1", "choose_text",
       ["I'm bored. This movie is boring.", "I'm boring. This movie is bored.", "I'm tired. This movie is boring."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l1-s12", "dictation", accept=["I'm not bored. I'm tired!", "I'm not bored. I'm tired."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t8-l1", TOPIC, "Entediado ou entediante?",
    "Adjetivos -ed (como a pessoa se sente) e -ing (o que causa), e as preposições de sentimento: afraid of, interested in, worried about.",
    ["Diferenciar bored de boring", "Usar a preposição certa com cada sentimento",
     "Falar de medo, preocupação e animação", "Pronunciar o -ed dos adjetivos"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
