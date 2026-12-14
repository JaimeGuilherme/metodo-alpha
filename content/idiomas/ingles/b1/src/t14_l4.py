from alpha import *

TOPIC = "intermediario-t14"
LEX = ["nor"]

SENTENCES = [
    S("t14l4-s1", "I love spicy food. So do I.", "Eu adoro comida apimentada. Eu também.", highlight=["So do I"]),
    S("t14l4-s2", "I don't like olives. Neither do I.", "Eu não gosto de azeitona. Nem eu.", highlight=["Neither do I"]),
    S("t14l4-s3", "I'm tired. So am I.", "Estou cansado. Eu também.", highlight=["So am I"]),
    S("t14l4-s4", "I can't sing. Neither can I.", "Eu não sei cantar. Nem eu.", highlight=["Neither can I"]),
    S("t14l4-s5", "I went to bed late. So did I.", "Fui dormir tarde. Eu também.", highlight=["So did I"]),
    S("t14l4-s6", "Both Emma and Bia love jazz.", "Tanto a Emma quanto a Bia adoram jazz.", highlight=["Both", "and"]),
    S("t14l4-s7", "We can either cook or order a pizza.", "A gente pode ou cozinhar ou pedir uma pizza.", highlight=["either", "or"]),
    S("t14l4-s8", "Neither Rafa nor Sam can cook a turkey.", "Nem o Rafa nem o Sam sabem fazer peru.", highlight=["Neither", "nor"]),
    S("t14l4-s9", "I can't stand karaoke.", "Eu não suporto karaokê."),
    S("t14l4-s10", "Tom is really into board games.", "O Tom curte muito jogos de tabuleiro."),
    S("t14l4-s11", "I'm a big fan of old movies.", "Sou muito fã de filmes antigos."),
    S("t14l4-s12", "Sam is crazy about soccer.", "O Sam é louco por futebol."),
    S("t14l4-s13", "We have a lot in common.", "A gente tem muita coisa em comum."),
    S("t14l4-s14", "Our tastes in music are very similar.", "Os nossos gostos musicais são bem parecidos."),
    S("t14l4-s15", "Pizza with pineapple? No, thanks!", "Pizza com abacaxi? Não, obrigado!"),
    S("t14l4-s16", "Please don't put mushrooms in the salad.", "Por favor, não coloca cogumelo na salada."),
]

SITUATIONS = [
    SIT("t14l4-d1", "O que temos em comum?",
        "Quinta-feira, 16 de novembro. A turma come pizza no studio do Rafa e faz uma brincadeira: descobrir o que todos têm em comum.",
        [
            L("t14l4-d1-1", "emma", "OK, game time! I'll say something, and you answer. I love spicy food.", "Bom, hora do jogo! Eu digo uma coisa e vocês respondem. Eu adoro comida apimentada."),
            L("t14l4-d1-2", "sam", "So do I!", "Eu também!"),
            L("t14l4-d1-3", "bia", "I don't like olives.", "Eu não gosto de azeitona."),
            L("t14l4-d1-4", "rafa", "Neither do I. And I can't stand pizza with pineapple!", "Nem eu. E eu não suporto pizza com abacaxi!"),
            L("t14l4-d1-5", "sam", "Neither can I. Rafa, we have a lot in common.", "Nem eu. Rafa, a gente tem muita coisa em comum."),
            L("t14l4-d1-6", "emma", "I can't sing.", "Eu não sei cantar."),
            L("t14l4-d1-7", "bia", "Me neither! That's why I can't stand karaoke.", "Nem eu! É por isso que eu não suporto karaokê."),
            L("t14l4-d1-8", "rafa", "Both Emma and Bia love jazz, right? Your tastes in music are very similar.", "Tanto a Emma quanto a Bia adoram jazz, né? Os gostos musicais de vocês são bem parecidos."),
            L("t14l4-d1-9", "emma", "True. And I'm a big fan of old movies. So is Linda!", "Verdade. E eu sou muito fã de filmes antigos. A Linda também!"),
        ], 3),
    SIT("t14l4-d2", "O cardápio de Ação de Graças",
        "Na mesma noite. O Tom liga para combinar quem leva o quê ao jantar de Ação de Graças, na quinta que vem.",
        [
            L("t14l4-d2-1", "tom", "So, who's cooking what next Thursday? Kate and I will make the turkey.", "Então, quem faz o quê na quinta que vem? A Kate e eu vamos fazer o peru."),
            L("t14l4-d2-2", "sam", "Good, because neither Rafa nor I can cook a turkey!", "Ótimo, porque nem o Rafa nem eu sabemos fazer peru!"),
            L("t14l4-d2-3", "tom", "Sam, you can either bring tacos or make a salad.", "Sam, você pode ou trazer tacos ou fazer uma salada."),
            L("t14l4-d2-4", "sam", "Tacos, of course. I'm crazy about my mother's recipe.", "Tacos, claro. Eu sou louco pela receita da minha mãe."),
            L("t14l4-d2-5", "bia", "I'll make Brazilian cheese bread. And please, Tom, don't put mushrooms in the salad.", "Eu faço pão de queijo. E por favor, Tom, não coloca cogumelo na salada."),
            L("t14l4-d2-6", "tom", "Ha! Ben says the same thing. He's really into board games too, so bring some!", "Rá! O Ben diz a mesma coisa. Ele também curte muito jogo de tabuleiro, então tragam alguns!"),
        ], 3),
]

VOCAB = [
    V("v3-cant-stand", "can't stand", "não suportar", "expressão", "kænt ˈstænd", "t14l4-s9", note="+ substantivo ou -ing: *I can't stand waiting.*"),
    V("v3-be-into", "into", "(be into) curtir, gostar muito de", "expressão", "ˈɪntuː", "t14l4-s10", note="Informal: *He's into board games.*"),
    V("v3-fan", "fan", "fã", "substantivo", "fæn", "t14l4-s11"),
    V("v3-crazy-about", "crazy about", "louco por", "expressão", "ˈkreɪzi əˌbaʊt", "t14l4-s12"),
    V("v3-in-common", "in common", "em comum", "expressão", "ɪn ˈkɑːmən", "t14l4-s13"),
    V("v3-turkey", "turkey", "peru", "substantivo", "ˈtɝːki", "t14l4-s8", note="*Turkey* com T maiúsculo é a Turquia."),
    V("v3-salad", "salad", "salada", "substantivo", "ˈsæləd", "t14l4-s16"),
    V("v3-pineapple", "pineapple", "abacaxi", "substantivo", "ˈpaɪnæpəl", "t14l4-s15"),
    V("v3-mushroom", "mushroom", "cogumelo", "substantivo", "ˈmʌʃruːm", "t14l4-s16"),
    V("v3-olive", "olive", "azeitona", "substantivo", "ˈɑːlɪv", "t14l4-s2"),
    V("v3-karaoke", "karaoke", "karaokê", "substantivo", "ˌkeriˈoʊki", "t14l4-s9", note="Pronúncia americana: \"kéri-ÔU-ki\"."),
]

GRAMMAR = [
    G("g-so-neither", "So do I / Neither do I; both… and, either… or, neither… nor", 10, [
        T("Para dizer **eu também** ou **nem eu**, repita o auxiliar da frase da outra pessoa:\n\n"
          "- afirmativa → **So** + auxiliar + **I**: *I love it. → So do I.* / *I'm tired. → So am I.* / *I went. → So did I.*\n"
          "- negativa → **Neither** + auxiliar + **I**: *I don't like it. → Neither do I.* / *I can't sing. → Neither can I.*\n\n"
          "Informal: *Me too* (depois de afirmativa) e *Me neither* (depois de negativa)."),
        TB(["Frase", "Eu também / Nem eu"],
           [["I love spicy food.", "So do I."], ["I'm tired.", "So am I."], ["I went to bed late.", "So did I."],
            ["I don't like olives.", "Neither do I."], ["I can't sing.", "Neither can I."]]),
        EX("t14l4-s1"), EX("t14l4-s2"), EX("t14l4-s3"), EX("t14l4-s4"), EX("t14l4-s5"),
        T("Para **dois itens**: *both… and* (os dois), *either… or* (um ou outro), *neither… nor* (nenhum dos dois, com verbo afirmativo)."),
        EX("t14l4-s6"), EX("t14l4-s7"), EX("t14l4-s8"),
        WARN("✗ *I don't like olives. Me too.* → ✓ *Neither do I.* / *Me neither.*\n\n✗ *So I do.* → ✓ *So do I.*\n\n✗ *Neither Rafa nor Sam can't cook.* → ✓ *Neither Rafa nor Sam can cook.* (*neither* já é negativo)"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-gostos", "Gostos comparados", 4, [
        T("Gostar muito: *be into*, *be crazy about*, *be a big fan of*. Não suportar: *can't stand*. Comparar: *have a lot in common*, *similar*."),
        EX("t14l4-s9"), EX("t14l4-s10"), EX("t14l4-s13"), EX("t14l4-s14"),
        CULT("Pizza com abacaxi é um dos grandes debates de comida nos EUA: muita gente adora, muita gente não suporta. Em Chicago, a briga clássica é outra: a pizza alta (*deep-dish*) ou a fina."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Responda \"eu também\".", "I love spicy food. — ___", ["So do I.", "So I do.", "Neither do I."], 0, "Afirmativa: *So do I*."),
    MC("e2", "grammar", "Responda \"nem eu\".", "I don't like olives. — ___", ["Neither do I.", "Me too.", "So do I."], 0, "Negativa: *Neither do I* (ou *Me neither*)."),
    MC("e3", "grammar", "Responda \"eu também\".", "I went to bed late. — ___", ["So did I.", "So do I.", "So went I."], 0, "Passado: *So did I*."),
    FB("e4", "grammar", "Complete: \"Nem o Rafa nem o Sam sabem fazer peru.\"", "Neither Rafa [[1]] Sam can cook a turkey.", [["nor"]], "*Neither… nor*."),
    MC("e5", "grammar", "Responda \"nem eu\".", "I can't sing. — ___", ["Neither can I.", "Neither do I.", "So can't I."], 0, "Repita o auxiliar: *can*."),
    MC("e6", "vocabulary", "O que significa *can't stand*?", "I can't stand karaoke.", ["não suportar", "não conseguir ficar em pé", "adorar"], 0, "*Can't stand* = não suportar."),
    MC("e7", "vocabulary", "O que significa *in common*?", "We have a lot in common.", ["em comum", "em casa", "em grupo"], 0, "*In common* = em comum."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Tom is really ___ board games.", ["into", "crazy", "fan"], 0, "*Be into* = curtir."),
    ORD("e9", "Monte a frase: \"Tanto a Emma quanto a Bia adoram jazz.\"", sentence="t14l4-s6", distractors=["or"]),
    LS("e10", "Qual frase você ouviu?", "t14l4-s7", "choose_text",
       ["We can either cook or order a pizza.", "We can both cook and order a pizza.", "We can't cook or order a pizza."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t14l4-s14", "choose_translation",
       ["Os nossos gostos musicais são bem parecidos.", "Os nossos gostos musicais são bem diferentes.", "A gente gosta das mesmas comidas."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t14l4-s13", "dictation", accept=["We have a lot in common."], use=P),
]

LESSON = lesson(
    "intermediario-t14-l4", TOPIC, "Eu também",
    "So do I e Neither do I com o auxiliar certo, both… and, either… or e neither… nor, e o vocabulário de gostos comparados.",
    ["Responder So do I e Neither do I com o auxiliar certo", "Usar Me neither depois de negativa",
     "Usar both… and, either… or e neither… nor", "Comparar gostos"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
