from common import *

FORMS = "llueve"

vocabulary = [
    V("v-calor", "el calor", "o calor", "subst. m.", "/el kaˈloɾ/", ["s3"],
      note="Masculino: mucho calor. Hace calor (o tempo); tengo calor (a pessoa)."),
    V("v-frio", "el frío", "o frio", "subst. m.", "/el ˈfɾio/", ["s2"],
      note="Com acento: frío. Hace frío (o tempo); tengo frío (a pessoa)."),
    V("v-sol", "el sol", "o sol", "subst. m.", "/el ˈsol/", ["s6"], note="Hace sol: está fazendo sol."),
    V("v-viento", "el viento", "o vento", "subst. m.", "/el ˈbjento/", ["s2"], note="Com ditongo: viento. Hace viento."),
    V("v-llover", "llover (o>ue; impessoal)", "chover", "verbo", "/ʝoˈbeɾ/", ["s4"],
      note="Verbo do tempo: só se usa llueve (chove), como vuelve, de volver."),
    V("v-nublado", "nublado, nublada", "nublado, nublada", "adj.", "/nuˈblado, nuˈblada/", ["s5"],
      note="Com estar: hoy está nublado."),
    V("v-primavera", "la primavera", "a primavera", "subst. f.", "/la pɾimaˈbeɾa/", ["s10"]),
    V("v-verano", "el verano", "o verão", "subst. m.", "/el beˈɾano/", ["s3"]),
    V("v-otono", "el otoño", "o outono", "subst. m.", "/el oˈtoɲo/", ["s11"], note="Com ñ: otoño."),
    V("v-invierno", "el invierno", "o inverno", "subst. m.", "/el inˈbjeɾno/", ["s12"], note="Com ditongo: invierno."),
    V("v-que-tiempo-hace", "¿Qué tiempo hace?", "como está o tempo?", "expressão", "/ˈke ˈtjempo ˈaθe/", ["s1"],
      tags=EXPRESION,
      note="≠ português: o tempo (clima) se faz em espanhol: hace calor, hace frío (✗ está calor)."),
    V("v-abrigo", "el abrigo", "o casaco (de inverno)", "subst. m.", "/el aˈbɾiɡo/", ["s7"], tags=FALSO_AMIGO,
      note="≠ português: abrigo é casaco. Abrigo, no sentido de refúgio, é el refugio."),
]

grammar = [
    G("g1", "¿Qué tiempo hace? Hace calor, llueve, está nublado", [
        TXT("Para o tempo (clima), o espanhol usa três estruturas: **hace** + substantivo (**hace calor**, **hace "
            "frío**, **hace sol**, **hace viento**, **hace buen tiempo**), **llueve** (chove) e **está** + adjetivo "
            "(**está nublado**). A pergunta é **¿Qué tiempo hace?**"),
        TAB(["Estrutura", "Exemplos"], [
            ["hace + substantivo", "hace calor, hace frío, hace sol, hace viento"],
            ["verbo", "llueve"],
            ["está + adjetivo", "está nublado"],
        ]),
        EX("s1"), EX("s2"), EX("s4"), EX("s5"), EX("s6"), EX("s13"),
        WARN("✗ Hoy está calor. → ✓ Hoy hace calor.\n\n"
             "✗ Está frío y viento. → ✓ Hace frío y viento.\n\n"
             "✗ Hace nublado. → ✓ Está nublado."),
        TIP("Heterotônicos do tempo: **la atmósfera** (at-MÓS-fe-ra; em português at-mos-FE-ra). E atenção a **frío**, "
            "com acento no í: são duas sílabas, FRÍ-o."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Hace frío × tengo frío", [
        TXT("O tempo **faz** frio; a pessoa **tem** frio: **Hace frío** (o dia está frio) × **Tengo frío** (eu estou "
            "com frio). Com mucho: **hace mucho calor**, **tengo mucho frío** (calor e frío são masculinos)."),
        EX("s8"), EX("s9"), EX("s7"),
        WARN("✗ Estoy con frío. → ✓ Tengo frío.\n\n"
             "✗ Hace mucha calor. → ✓ Hace mucho calor."),
    ], practice=["e4", "e5", "e13"], minutes=4),
    G("g3", "As estações", [
        TXT("**La primavera**, **el verano**, **el otoño**, **el invierno**: em + estação, sem artigo, como os meses "
            "(**en verano**, **en invierno**). As estações ficam invertidas entre a Espanha e o Brasil: em novembro é "
            "outono em Madrid e primavera em Salvador."),
        EX("s3"), EX("s10"), EX("s11"), EX("s12"),
        CULT("Madrid tem clima continental: verão muito quente e seco (mais de 35 graus em julho) e inverno frio, com "
             "manhãs abaixo de zero. Por isso o **abrigo** é peça obrigatória de novembro a março."),
    ], practice=["e6", "e7"], minutes=4),
]

sentences = [
    S("s1", "¿Qué tiempo hace hoy?", "Como está o tempo hoje?"),
    S("s2", "Hoy hace frío y viento.", "Hoje está frio e ventando."),
    S("s3", "En verano hace mucho calor en Madrid.", "No verão faz muito calor em Madrid."),
    S("s4", "En Madrid no llueve mucho.", "Em Madrid não chove muito."),
    S("s5", "Hoy está nublado.", "Hoje está nublado."),
    S("s6", "Hace sol, pero hace frío.", "Está fazendo sol, mas está frio."),
    S("s7", "Tienes que comprar un abrigo.", "Você tem que comprar um casaco."),
    S("s8", "Tengo mucho frío.", "Estou com muito frio."),
    S("s9", "En Salvador nunca hace frío.", "Em Salvador nunca faz frio."),
    S("s10", "La primavera es muy bonita en Madrid.", "A primavera é muito bonita em Madrid."),
    S("s11", "Me encanta el otoño.", "Adoro o outono."),
    S("s12", "En diciembre es invierno en España.", "Em dezembro é inverno na Espanha."),
    S("s13", "Hace buen tiempo.", "O tempo está bom."),
]

situations = [
    SIT("d1", "Frio em Madrid",
        "Sábado, 7 de novembro, às 10h. O Thiago, já sem febre, quer sair de camiseta.",
        ["thiago", "lucia", "julia"], [
            L("d1-1", "thiago", "Buenos días. ¿Qué tiempo hace hoy?", "Bom dia. Como está o tempo hoje?"),
            L("d1-2", "lucia", "Hace sol, pero hace mucho frío.", "Está fazendo sol, mas está muito frio."),
            L("d1-3", "thiago", "¿Frío? En Brasil ahora es primavera.", "Frio? No Brasil agora é primavera."),
            L("d1-4", "julia", "Sí, pero aquí es otoño, y en diciembre es invierno.", "É, mas aqui é outono, e em dezembro é inverno."),
            L("d1-5", "thiago", "Yo llevo una camiseta. No tengo frío.", "Eu vou de camiseta. Não estou com frio."),
            L("d1-6", "lucia", "¿Una camiseta? ¿No tienes abrigo?", "De camiseta? Você não tem casaco?"),
            L("d1-7", "thiago", "No. En Brasil hace calor.", "Não. No Brasil faz calor.",
              note="O Thiago quase disse ✗ En Brasil está calor. Para o tempo, é hace: hace calor, hace frío."),
            L("d1-8", "julia", "Thiago, tienes que comprar un abrigo hoy.", "Thiago, você tem que comprar um casaco hoje."),
            L("d1-9", "thiago", "Vale. ¿Vamos al centro?", "Tá bom. Vamos ao centro?"),
            L("d1-10", "lucia", "Sí. Creo que por la tarde llueve.", "Vamos. Acho que à tarde chove."),
            L("d1-11", "julia", "Y en invierno hace mucho viento.", "E no inverno venta muito."),
            L("d1-12", "thiago", "¡Qué frío! Vamos.", "Que frio! Vamos."),
        ], minutes=4),
    SIT("d2", "Texto: a mensagem da Júlia para a família",
        "À noite, a Júlia escreve para a família, em Salvador.",
        ["julia"], [
            L("d2-1", "julia", "Hola, familia. En Madrid ahora es otoño.", "Oi, família. Em Madrid agora é outono."),
            L("d2-2", "julia", "Hoy hace sol, pero hace mucho frío.", "Hoje está fazendo sol, mas está muito frio."),
            L("d2-3", "julia", "Thiago no tiene abrigo y hoy compramos uno en el centro.",
              "O Thiago não tem casaco, e hoje a gente compra um no centro."),
            L("d2-4", "julia", "¿Qué tiempo hace en Salvador?", "Como está o tempo em Salvador?"),
            L("d2-5", "julia", "¡Hasta luego!", "Até mais!"),
        ], minutes=2),
]

PASSAGE = ("Hola, familia. En Madrid ahora es otoño. Hoy hace sol, pero hace mucho frío. Thiago no tiene abrigo y hoy "
           "compramos uno en el centro. ¿Qué tiempo hace en Salvador?")

exercises = [
    MC("e1", "grammar", "Qual verbo completa?", "Hoy ___ calor.", ["hace", "está", "es"], 0,
       "Para o tempo: hace calor."),
    MC("e2", "grammar", "Qual verbo completa?", "Hoy ___ nublado.", ["está", "hace", "tiene"], 0,
       "Com o adjetivo nublado: está."),
    MC("e3", "grammar", "Escolha a frase certa: \"Chove muito.\"", "Chove muito.",
       ["Llueve mucho.", "Llove mucho.", "Hace lluvia mucho."], 0, "Llover é o > ue: llueve."),
    MC("e4", "grammar", "Escolha a frase certa: \"Estou com frio.\"", "Estou com frio.",
       ["Tengo frío.", "Estoy con frío.", "Hace frío yo."], 0, "A pessoa tem frio: tengo frío."),
    FB("e5", "grammar", "Complete: \"Faz muito calor.\"", "Hace [[a]] calor.", {"a": ["mucho"]},
       "Calor é masculino: mucho calor."),
    MC("e6", "vocabulary", "Em espanhol, el abrigo é…", "el abrigo", ["o casaco", "o refúgio", "o guarda-chuva"], 0,
       "Refúgio é el refugio."),
    FB("e7", "vocabulary", "Complete com a estação: \"No verão faz muito calor.\"", "En [[a]] hace mucho calor.",
       {"a": ["verano"]}),
    MC("e8", "reading", "Leia a mensagem da Júlia. Como está o tempo hoje em Madrid?", "Como está o tempo hoje em Madrid?",
       ["Sol e muito frio", "Chuva e frio", "Sol e calor"], 0, passage=PASSAGE),
    MC("e9", "reading", "Leia de novo. O que eles compram hoje?", "O que eles compram hoje?",
       ["Um casaco para o Thiago", "Uma camiseta para a Júlia", "Sapatos para o Thiago"], 0, passage=PASSAGE),
    LIS("e10", "Ouça e escolha o que foi dito.", "s3", "choose_text",
        ["En verano hace mucho calor en Madrid.", "En invierno hace mucho frío en Madrid.",
         "En verano hace mucho sol en Madrid."], 0),
    LIS("e11", "Ouça e escolha a tradução.", "s6", "choose_translation",
        ["Está fazendo sol, mas está frio.", "Está fazendo sol e calor.", "Está nublado, mas não está frio."], 0),
    ORD("e12", "Monte a frase.", "s9"),
    LIS("e13", "Ouça e escreva a frase.", "s2", "dictation", accept=["Hoy hace frío y viento."]),
]

LESSON = LESSON(
    "basico-t8-l5", "basico-t8", "Clima e estações",
    "O tempo com hace, llueve e está nublado, hace frío × tengo frío, as estações e os itens da trilha "
    "¿Qué tiempo hace? e abrigo.",
    ["Perguntar e dizer como está o tempo", "Distinguir hace frío (tempo) de tengo frío (pessoa)",
     "Falar das estações", "Não cair em está calor nem em abrigo"],
    30, 60, vocabulary, grammar, sentences, situations, exercises)
