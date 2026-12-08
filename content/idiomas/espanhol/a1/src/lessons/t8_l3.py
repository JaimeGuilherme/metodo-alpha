from common import *

FORMS = "duele duelen pasa"

vocabulary = [
    V("v-cabeza", "la cabeza", "a cabeça", "subst. f.", "/la kaˈbeθa/", ["s1"]),
    V("v-estomago", "el estómago", "o estômago", "subst. m.", "/el esˈtomaɡo/", ["s13"]),
    V("v-espalda", "la espalda", "as costas", "subst. f.", "/la esˈpalda/", ["s7"],
      note="As costas é la espalda, no singular: me duele la espalda."),
    V("v-brazo", "el brazo", "o braço", "subst. m.", "/el ˈbɾaθo/", ["s10"]),
    V("v-pierna", "la pierna", "a perna", "subst. f.", "/la ˈpjeɾna/", ["s10"]),
    V("v-mano", "la mano", "a mão", "subst. f.", "/la ˈmano/", ["s8"],
      note="Feminino, apesar do -o: la mano, las manos."),
    V("v-pie", "el pie", "o pé", "subst. m.", "/el ˈpje/", ["s2"], note="Plural: los pies. A pie = a pé."),
    V("v-garganta", "la garganta", "a garganta", "subst. f.", "/la ɡaɾˈɡanta/", ["s3"]),
    V("v-diente", "el diente", "o dente", "subst. m.", "/el ˈdjente/", ["s9"], note="Com ditongo: diente, dientes."),
    V("v-fiebre", "la fiebre", "a febre", "subst. f.", "/la ˈfjebɾe/", ["s5"], note="Com ditongo: fiebre. Tener fiebre."),
    V("v-doler", "doler (o>ue; 3ª pessoa)", "doer", "verbo", "/doˈleɾ/", ["s1"],
      note="Funciona como gustar: me duele la cabeza, me duelen los pies. Só se usa duele e duelen."),
    V("v-dolor", "el dolor", "a dor", "subst. m.", "/el doˈloɾ/", ["s6"],
      note="Masculino em espanhol: el dolor, un dolor de cabeza (✗ la dolor)."),
]

grammar = [
    G("g1", "Me duele, me duelen", [
        TXT("**Doler** funciona como gustar: a parte do corpo é que dói, e a pessoa vem no pronome **me, te, le, nos, "
            "os, les**. Por isso o verbo concorda com o que dói: **me duele** + singular, **me duelen** + plural. É o "
            "grupo o > ue: duele, duelen."),
        TAB(["Pessoa", "Uma coisa", "Várias coisas"], [
            ["(a mí)", "me duele la cabeza", "me duelen los pies"],
            ["(a ti)", "te duele la garganta", "te duelen las piernas"],
            ["(a él, a ella, a usted)", "le duele la espalda", "le duelen los dientes"],
        ]),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s7"),
        WARN("✗ Me duele los pies. → ✓ Me duelen los pies.\n\n"
             "✗ Me duelen la cabeza. → ✓ Me duele la cabeza.\n\n"
             "✗ A Thiago duele la garganta. → ✓ A Thiago le duele la garganta."),
        TIP("Heterotônicos do corpo e da saúde: **el cerebro** (ce-RE-bro, em português cé-re-bro) e **la alergia** "
            "(a-LER-gia, em português a-ler-GI-a). Já **estómago** tem a força no mesmo lugar: es-TÓ-ma-go."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "O corpo com artigo", [
        TXT("Com as partes do corpo, o espanhol usa o **artigo**, não o possessivo: o pronome já diz de quem é. "
            "**Me duele la cabeza** (minha cabeça dói). Para perguntar o que a pessoa tem: **¿Qué te pasa?** (o que "
            "você tem?) ou, com usted, **¿Qué le pasa?**"),
        EX("s8"), EX("s10"), EX("s12"),
        WARN("✗ Me duele mi cabeza. → ✓ Me duele la cabeza.\n\n"
             "✗ Mi cabeza duele. → ✓ Me duele la cabeza.\n\n"
             "✗ el mano → ✓ la mano (feminino)."),
    ], practice=["e4", "e5", "e13"], minutes=4),
    G("g3", "El dolor e la fiebre", [
        TXT("Para o sintoma, use **tener**: **tengo dolor de cabeza**, **tengo fiebre**, **tengo un poco de fiebre**. "
            "**El dolor** é masculino em espanhol (heterogenérico, como el viaje e la leche). Para dizer que está "
            "doente: **estoy enfermo, estoy enferma**."),
        EX("s5"), EX("s6"), EX("s9"), EX("s11"),
        WARN("✗ Tengo una dolor de cabeza. → ✓ Tengo dolor de cabeza.\n\n"
             "✗ Estoy con fiebre. → ✓ Tengo fiebre."),
        CULT("Na Espanha, para uma consulta no centro de saúde é preciso marcar hora; nas farmácias (a cruz verde do T3), "
             "o farmacêutico dá conselhos para um dolor de cabeza ou de garganta."),
    ], practice=["e6", "e7"], minutes=4),
]

sentences = [
    S("s1", "Me duele la cabeza.", "Minha cabeça dói."),
    S("s2", "Me duelen los pies.", "Meus pés doem."),
    S("s3", "¿Te duele la garganta?", "Sua garganta dói?"),
    S("s4", "A Thiago le duele mucho la garganta.", "A garganta do Thiago dói muito."),
    S("s5", "Thiago tiene fiebre.", "O Thiago está com febre."),
    S("s6", "Tengo dolor de cabeza.", "Estou com dor de cabeça."),
    S("s7", "¿Le duele la espalda, doña Carmen?", "As costas da senhora doem, dona Carmen?"),
    S("s8", "Me duele la mano derecha.", "Minha mão direita dói."),
    S("s9", "A Lucas le duele un diente.", "O Lucas está com dor de dente."),
    S("s10", "Me duelen las piernas y los brazos.", "Minhas pernas e meus braços doem."),
    S("s11", "Tengo un poco de fiebre.", "Estou com um pouco de febre."),
    S("s12", "¿Qué te pasa?", "O que você tem?"),
    S("s13", "No me duele el estómago.", "Meu estômago não dói."),
]

situations = [
    SIT("d1", "O Thiago está doente",
        "Quarta, 4 de novembro, de manhã. O Thiago não sai do sofá, e a Lucía, que é enfermeira, pergunta o que ele tem.",
        ["lucia", "thiago"], [
            L("d1-1", "lucia", "Thiago, ¿qué te pasa? ¿Estás enfermo?", "Thiago, o que você tem? Está doente?"),
            L("d1-2", "thiago", "Sí, estoy mal. Me duele la cabeza.", "Estou, estou mal. Minha cabeça dói."),
            L("d1-3", "lucia", "¿Te duele la garganta también?", "A garganta também dói?"),
            L("d1-4", "thiago", "Sí, mucho. Y me duelen los brazos y las piernas.",
              "Dói, muito. E meus braços e minhas pernas doem.",
              note="O Thiago quase disse ✗ me duele los brazos. Doler concorda com o que dói: me duelen los brazos."),
            L("d1-5", "lucia", "Creo que tienes fiebre.", "Acho que você está com febre."),
            L("d1-6", "thiago", "¿Fiebre? ¡Qué pena! Hoy quiero ir al centro.", "Febre? Que pena! Hoje quero ir ao centro."),
            L("d1-7", "lucia", "Hoy no. Tienes que descansar en casa.", "Hoje não. Você tem que descansar em casa."),
            L("d1-8", "thiago", "Vale. ¿Puedes llamar al médico?", "Tá bom. Você pode ligar para o médico?"),
            L("d1-9", "lucia", "Yo soy enfermera, Thiago. Tienes que beber mucha agua y dormir.",
              "Eu sou enfermeira, Thiago. Você tem que beber muita água e dormir."),
        ], minutes=3),
    SIT("d2", "As costas de doña Carmen",
        "Quarta, 4 de novembro, às 18h30, no portal. A Júlia encontra doña Carmen.",
        ["julia", "carmen"], [
            L("d2-1", "julia", "Buenas tardes, doña Carmen. ¿Cómo está usted?", "Boa tarde, dona Carmen. Como vai a senhora?"),
            L("d2-2", "carmen", "Un poco mal, hija. Me duele la espalda.", "Meio mal, minha filha. Minhas costas doem."),
            L("d2-3", "julia", "¿Le duele mucho?", "Dói muito?",
              note="Com usted, o pronome é le: ¿Le duele? Com tú, seria ¿Te duele?"),
            L("d2-4", "carmen", "Sí, y también me duelen los pies.", "Dói, e os pés também doem."),
            L("d2-5", "julia", "¿Tiene fiebre?", "A senhora está com febre?"),
            L("d2-6", "carmen", "No, fiebre no. Pero estoy muy cansada.", "Não, febre não. Mas estou muito cansada."),
            L("d2-7", "julia", "Lucía es enfermera. ¿La llamo?", "A Lucía é enfermeira. Eu a chamo?"),
            L("d2-8", "carmen", "Gracias, hija. Eres muy buena.", "Obrigada, minha filha. Você é muito boa."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa?", "Me ___ los pies.", ["duelen", "duele", "dolor"], 0,
       "Los pies é plural: duelen."),
    MC("e2", "grammar", "Qual forma completa?", "Me ___ la cabeza.", ["duele", "duelen", "dolor"], 0),
    FB("e3", "grammar", "Complete com o pronome (a Thiago).", "A Thiago [[a]] duele la garganta.", {"a": ["le"]}),
    MC("e4", "grammar", "Escolha a frase certa: \"Minha cabeça dói.\"", "Minha cabeça dói.",
       ["Me duele la cabeza.", "Me duele mi cabeza.", "Mi cabeza duele."], 0,
       "Com o corpo: pronome + artigo, sem possessivo."),
    MC("e5", "vocabulary", "Qual artigo completa?", "Me duele ___ mano.", ["la", "el", "mi"], 0,
       "La mano é feminino."),
    MC("e6", "vocabulary", "Escolha a frase certa: \"Estou com dor de cabeça.\"", "Estou com dor de cabeça.",
       ["Tengo dolor de cabeza.", "Tengo una dolor de cabeza.", "Estoy con dolor de cabeza."], 0,
       "El dolor é masculino, e o sintoma vai com tener."),
    FB("e7", "vocabulary", "Complete: \"O Thiago está com febre.\"", "Thiago tiene [[a]].", {"a": ["fiebre"]}),
    LIS("e8", "Ouça e escolha o que foi dito.", "s10", "choose_text",
        ["Me duelen las piernas y los brazos.", "Me duelen las manos y los brazos.", "Me duelen las piernas y los pies."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s7", "choose_translation",
        ["As costas da senhora doem, dona Carmen?", "A cabeça da senhora dói, dona Carmen?",
         "A senhora está cansada, dona Carmen?"], 0),
    ORD("e10", "Monte a frase.", "s4"),
    LIS("e11", "Ouça e escreva a frase.", "s3", "dictation", accept=["¿Te duele la garganta?"]),
    MC("e12", "vocabulary", "Em espanhol, la espalda é…", "la espalda", ["as costas", "o ombro", "a espada"], 0),
    MC("e13", "grammar", "Com usted, como se pergunta \"o que a senhora tem?\"", "O que a senhora tem?",
       ["¿Qué le pasa?", "¿Qué te pasa?", "¿Qué la pasa?"], 0),
]

LESSON = LESSON(
    "basico-t8-l3", "basico-t8", "Me duele…",
    "O corpo, doler como gustar (me duele, me duelen), tener fiebre e o heterogenérico el dolor.",
    ["Dizer o que dói com me duele / me duelen", "Usar o artigo com as partes do corpo",
     "Falar de sintomas com tener dolor de… e tener fiebre", "Perguntar ¿Qué te pasa?"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
