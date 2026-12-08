from alpha import *

TOPIC = "pre-intermediario-t8"
# too × either, Me too / Me neither, both
LEX = ["either", "neither", "both"]

SENTENCES = [
    S("t8l5-s1", "I'm a little shy. Me too!", "Sou um pouco tímida. Eu também!", highlight=["Me too"]),
    S("t8l5-s2", "I'm not lazy. Me neither.", "Não sou preguiçosa. Nem eu.", highlight=["Me neither"]),
    S("t8l5-s3", "I don't like the cold. I don't like it either.", "Não gosto do frio. Também não gosto.", highlight=["either"]),
    S("t8l5-s4", "I love Chicago, and Sam loves it, too.", "Eu amo Chicago, e o Sam também ama.", highlight=["too"]),
    S("t8l5-s5", "We're both from Belo Horizonte.", "Nós dois somos de Belo Horizonte.", highlight=["both"]),
    S("t8l5-s6", "Bia and Rafa are from the same city.", "A Bia e o Rafa são da mesma cidade.", highlight=["the same"]),
    S("t8l5-s7", "Emma is very friendly.", "A Emma é muito simpática."),
    S("t8l5-s8", "Linda is kind to everybody.", "A Linda é gentil com todo mundo."),
    S("t8l5-s9", "Sam is smart and polite.", "O Sam é inteligente e educado."),
    S("t8l5-s10", "Rafa isn't lazy. He works out every week.", "O Rafa não é preguiçoso. Ele malha toda semana."),
    S("t8l5-s11", "This is a test about your character.", "Este é um teste sobre a sua personalidade."),
    S("t8l5-s12", "We both love baseball.", "Nós dois adoramos beisebol.", highlight=["both"]),
]

SITUATIONS = [
    SIT("t8l5-d1", "O teste de personalidade",
        "Sexta-feira, 1º de outubro. No intervalo do escritório, a Emma acha um teste on-line.",
        [
            L("t8l5-d1-1", "emma", "Look, Bia! This is a test about your character. Are you shy?", "Olha, Bia! Este é um teste sobre a sua personalidade. Você é tímida?"),
            L("t8l5-d1-2", "bia", "Yes, I'm a little shy.", "Sou, sou um pouco tímida."),
            L("t8l5-d1-3", "emma", "Me too! I'm shy at parties.", "Eu também! Sou tímida em festa."),
            L("t8l5-d1-4", "bia", "But I'm not lazy.", "Mas não sou preguiçosa."),
            L("t8l5-d1-5", "emma", "Me neither. I get up at five every day!", "Nem eu. Acordo às cinco todo dia!",
              note="Depois de uma frase **negativa**, a resposta é **Me neither** (nem eu). ✗ *Me too*."),
            L("t8l5-d1-6", "bia", "I don't like big parties.", "Não gosto de festa grande."),
            L("t8l5-d1-7", "emma", "I don't like them either.", "Eu também não gosto.",
              note="Na negativa, *também* é **either**, no fim. ✗ *I don't like them too*."),
            L("t8l5-d1-8", "bia", "What does the test say?", "O que o teste diz?"),
            L("t8l5-d1-9", "emma", "It says we're both friendly and kind. We have the same character!", "Diz que nós duas somos simpáticas e gentis. Temos a mesma personalidade!"),
        ], 2),
    SIT("t8l5-d2", "Eu também, nem eu",
        "No café, o Sam e o Rafa conversam enquanto o café está vazio.",
        [
            L("t8l5-d2-1", "sam", "I can't cook very well.", "Eu não cozinho muito bem."),
            L("t8l5-d2-2", "rafa", "I can't either! And your family has a restaurant!", "Nem eu! E a sua família tem um restaurante!"),
            L("t8l5-d2-3", "sam", "I know! But I love Chicago food.", "Eu sei! Mas eu amo a comida de Chicago."),
            L("t8l5-d2-4", "rafa", "Me too. Pizza is my favorite.", "Eu também. Pizza é a minha preferida."),
            L("t8l5-d2-5", "sam", "I don't like the cold in Chicago.", "Não gosto do frio de Chicago."),
            L("t8l5-d2-6", "rafa", "Me neither. But we both love baseball!", "Nem eu. Mas nós dois adoramos beisebol!",
              note="O Rafa quase disse *Me too* (✗). A frase do Sam é negativa (*I don't like…*), então é **Me neither**."),
            L("t8l5-d2-7", "sam", "Yes! Go, Cubs!", "É! Vai, Cubs!"),
        ], 2),
]

VOCAB = [
    V("v2-same", "same", "mesmo, igual", "adjetivo", "seɪm", "t8l5-s6", note="Sempre com *the*: *the same city*."),
    V("v2-shy", "shy", "tímido", "adjetivo", "ʃaɪ", "t8l5-s1", note="\"XAI\"."),
    V("v2-friendly", "friendly", "simpático, amigável", "adjetivo", "ˈfrendli", "t8l5-s7", note="Termina em *-ly*, mas é **adjetivo**: *a friendly person*. Não existe *friendlily*."),
    V("v2-kind", "kind", "gentil, bondoso", "adjetivo", "kaɪnd", "t8l5-s8", note="*Kind to* alguém. *What kind of…?* (que tipo de) é outro sentido."),
    V("v2-lazy", "lazy", "preguiçoso", "adjetivo", "ˈleɪzi", "t8l5-s10", note="\"LÊI-zi\"."),
    V("v2-smart", "smart", "inteligente, esperto", "adjetivo", "smɑːrt", "t8l5-s9", note="No americano, *smart* é a palavra do dia a dia para inteligente."),
    V("v2-polite", "polite", "educado", "adjetivo", "pəˈlaɪt", "t8l5-s9", note="Educado no trato. *Educated* = que estudou (falso amigo)."),
    V("v2-character", "character", "personalidade; personagem", "substantivo", "ˈkerəktər", "t8l5-s11", note="O *ch* soa *k*: \"KÉ-rak-ter\"."),
]

GRAMMAR = [
    G("g-too-either", "Too, either, Me too, Me neither", 6, [
        T("Para dizer **também**:\n\n"
          "- Frase **afirmativa** → **too**: *I love Chicago. Sam loves it, too.* / *Me too!*\n"
          "- Frase **negativa** → **either**: *I don't like the cold. I don't like it either.* / *Me neither.*"),
        TB(["Frase", "Resposta curta", "Frase completa"],
           [["I'm shy.", "Me too.", "I'm shy, too."], ["I'm not lazy.", "Me neither.", "I'm not lazy either."], ["I can't cook.", "Me neither.", "I can't cook either."]]),
        EX("t8l5-s1"), EX("t8l5-s2"), EX("t8l5-s3"), EX("t8l5-s4"),
        WARN("✗ *I'm not lazy. Me too.* → ✓ *Me neither.*\n\n✗ *I don't like it too.* → ✓ *I don't like it either.*"),
        TIP("No americano, *either* e *neither* soam \"ÍI-der\" e \"NÍI-der\": /ˈiːðɚ/, /ˈniːðɚ/."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-both", "Both: os dois, as duas", 4, [
        T("**Both** = os dois / as duas / ambos. Vem antes do verbo principal e depois de *be*:\n\n"
          "- *We **both** love baseball.*\n"
          "- *We're **both** from Belo Horizonte.*\n"
          "- *Both Bia and Rafa are from Brazil.*"),
        EX("t8l5-s5"), EX("t8l5-s12"),
        TIP("*The same* = o mesmo: *the same city*, *the same character*."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Responda: \"I'm not lazy.\"", "Escolha a resposta.", ["Me neither.", "Me too.", "Me either."], 0, "Negativa → **Me neither**."),
    MC("e2", "grammar", "Responda: \"I'm a little shy.\"", "Escolha a resposta.", ["Me too.", "Me neither.", "Me either."], 0, "Afirmativa → **Me too**."),
    MC("e3", "grammar", "Complete.", "I don't like the cold. I don't like it ___.", ["either", "too", "neither"], 0, "Negativa → **either**, no fim."),
    FB("e4", "grammar", "Complete.", "I love Chicago, and Sam loves it, [[1]].", [["too"]], "Afirmativa → **too**."),
    MC("e5", "grammar", "Complete.", "We ___ love baseball.", ["both", "two", "same"], 0, "*Both* antes do verbo principal."),
    MC("e6", "grammar", "Complete.", "Bia and Rafa are from ___ city.", ["the same", "same", "a same"], 0, "*The same*."),
    MC("e7", "vocabulary", "O que significa *polite*?", "Sam is smart and polite.", ["educado", "político", "bonito"], 0, "*Polite* = educado."),
    MC("e8", "vocabulary", "O que significa *friendly*?", "Emma is very friendly.", ["simpática", "amiga", "rápida"], 0,
       "*Friendly* é adjetivo: simpático, amigável."),
    MC("e9", "vocabulary", "Qual é o contrário de *lazy*?", "Rafa isn't lazy.", ["hard-working", "shy", "kind"], 0,
       "*Hard-working* = esforçado (T6)."),
    ORD("e10", "Monte a frase: \"Nós dois adoramos beisebol.\"", sentence="t8l5-s12", distractors=["two"]),
    LS("e11", "Qual frase você ouviu?", "t8l5-s3", "choose_text",
       ["I don't like the cold. I don't like it either.", "I don't like the cold. I don't like it too.", "I like the cold. I like it, too."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l5-s2", "dictation", accept=["I'm not lazy. Me neither."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t8-l5", TOPIC, "Eu também (não)",
    "Too e either, Me too e Me neither, both e the same, e adjetivos de personalidade.",
    ["Concordar com Me too e Me neither", "Usar too na afirmativa e either na negativa",
     "Usar both e the same", "Descrever a personalidade de alguém"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
