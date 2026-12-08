from alpha import *

TOPIC = "pre-intermediario-t4"
# comparativo curto: "+er" libera adjetivo + -er/-ier; "than" entra aqui
LEX = ["than", "+er"]

SENTENCES = [
    S("t4l1-s1", "Uptown is cheaper than Lincoln Park.", "Uptown é mais barato que Lincoln Park.", highlight=["cheaper than"]),
    S("t4l1-s2", "Lincoln Park is safer than Uptown, but it's expensive.", "Lincoln Park é mais seguro que Uptown, mas é caro.", highlight=["safer than"]),
    S("t4l1-s3", "This street is very noisy at night.", "Esta rua é muito barulhenta à noite."),
    S("t4l1-s4", "This room is bigger and brighter than my old room.", "Este quarto é maior e mais claro que o meu quarto antigo.", highlight=["bigger", "brighter than"]),
    S("t4l1-s5", "The kitchen is a bit dirty.", "A cozinha está um pouco suja.", highlight=["a bit"]),
    S("t4l1-s6", "Is this area safe at night?", "Esta região é segura à noite?"),
    S("t4l1-s7", "That street is dangerous at night.", "Aquela rua é perigosa à noite."),
    S("t4l1-s8", "The kitchen is very modern.", "A cozinha é muito moderna."),
    S("t4l1-s9", "My room is bright and warm.", "O meu quarto é claro e quentinho."),
    S("t4l1-s10", "It's cool in the morning, but it's warmer in the afternoon.", "De manhã está fresco, mas à tarde está mais quente.", highlight=["warmer"]),
    S("t4l1-s11", "Chicago is much colder than Belo Horizonte.", "Chicago é muito mais fria que Belo Horizonte.", highlight=["much colder than"]),
    S("t4l1-s12", "Rafa is two years older than Bia.", "O Rafa é dois anos mais velho que a Bia.", highlight=["older than"]),
    S("t4l1-s13", "This area is a lot quieter than downtown.", "Esta região é bem mais tranquila que o centro.", highlight=["a lot quieter"]),
    S("t4l1-s14", "The room is a bit smaller, but it's cheaper.", "O quarto é um pouco menor, mas é mais barato.", highlight=["a bit smaller"]),
]

SITUATIONS = [
    SIT("t4l1-d1", "Procurando apartamento na internet",
        "Sábado, 6 de março. O Rafa ainda dorme no sofá da Bia e agora procura um apartamento de verdade. Os dois olham os anúncios no computador.",
        [
            L("t4l1-d1-1", "rafa", "Look! This apartment is in Uptown. It's cheaper than the apartment in Lincoln Park.", "Olha! Este apartamento é em Uptown. É mais barato que o de Lincoln Park.",
              note="O Rafa quase disse *more cheaper* (✗). Adjetivo curto ganha **-er** e dispensa o *more*: *cheaper*."),
            L("t4l1-d1-2", "bia", "Yes, but Lincoln Park is safer.", "É, mas Lincoln Park é mais seguro."),
            L("t4l1-d1-3", "rafa", "Is Uptown dangerous?", "Uptown é perigoso?"),
            L("t4l1-d1-4", "bia", "No, it isn't dangerous. But that street is very noisy at night.", "Não, não é perigoso. Mas aquela rua é muito barulhenta à noite."),
            L("t4l1-d1-5", "rafa", "OK. And this one? The kitchen is very modern.", "Tá. E este? A cozinha é muito moderna."),
            L("t4l1-d1-6", "bia", "And the room is bigger and brighter. How much is it?", "E o quarto é maior e mais claro. Quanto é?"),
            L("t4l1-d1-7", "rafa", "It's 1,400 dollars a month.", "É 1.400 dólares por mês.", tts="It's fourteen hundred dollars a month."),
            L("t4l1-d1-8", "bia", "Wow! My apartment is a lot cheaper!", "Nossa! O meu apartamento é bem mais barato!"),
        ], 2),
    SIT("t4l1-d2", "Conversa no café",
        "Na semana seguinte, o Rafa pede a opinião do Sam, que cresceu em Pilsen.",
        [
            L("t4l1-d2-1", "rafa", "Sam, is Pilsen a good area?", "Sam, Pilsen é uma região boa?"),
            L("t4l1-d2-2", "sam", "Yes! It's quieter than downtown, and it's a bit cheaper.", "É! É mais tranquilo que o centro e é um pouco mais barato."),
            L("t4l1-d2-3", "rafa", "Is it safe at night?", "É seguro à noite?"),
            L("t4l1-d2-4", "sam", "My street is safe. And our restaurant is there!", "A minha rua é segura. E o nosso restaurante fica lá!"),
            L("t4l1-d2-5", "rafa", "Great! The apartments are smaller, right?", "Ótimo! Os apartamentos são menores, né?"),
            L("t4l1-d2-6", "sam", "Some are smaller, but they're warm and bright.", "Alguns são menores, mas são quentinhos e claros."),
        ], 2),
]

VOCAB = [
    V("v2-dirty", "dirty", "sujo", "adjetivo", "ˈdɝːti", "t4l1-s5", note="Contrário: *clean*. Comparativo: *dirtier* (o *y* vira *i*)."),
    V("v2-noisy", "noisy", "barulhento", "adjetivo", "ˈnɔɪzi", "t4l1-s3", note="De *noise* (barulho). Comparativo: *noisier*."),
    V("v2-safe", "safe", "seguro", "adjetivo", "seɪf", "t4l1-s6", note="Comparativo: *safer* (termina em *e*: só ganha *-r*)."),
    V("v2-dangerous", "dangerous", "perigoso", "adjetivo", "ˈdeɪndʒərəs", "t4l1-s7", note="Contrário de *safe*. Palavra longa: o comparativo é com *more* (próxima lição)."),
    V("v2-modern", "modern", "moderno", "adjetivo", "ˈmɑːdərn", "t4l1-s8", note="Acento na 1ª sílaba: \"MÁ-dern\"."),
    V("v2-bright", "bright", "claro, iluminado; brilhante", "adjetivo", "braɪt", "t4l1-s9", note="*A bright room* = um quarto bem iluminado. Contrário: *dark*."),
    V("v2-warm", "warm", "morno, quentinho, agradável", "adjetivo", "wɔːrm", "t4l1-s9", note="*Warm* é um calor agradável; *hot* é quente demais."),
    V("v2-cool", "cool", "fresco; legal (informal)", "adjetivo", "kuːl", "t4l1-s10", note="Para o tempo, *cool* é entre *warm* e *cold*. Na gíria, *That's cool!* = que legal!"),
    V("v2-area", "area", "região, área, bairro", "substantivo", "ˈeriə", "t4l1-s6", note="*A safe area* = uma região segura. Três sílabas: \"É-ri-a\"."),
    V("v2-a-bit", "a bit", "um pouco", "expressão", "ə ˈbɪt", "t4l1-s5", note="Antes de adjetivo (*a bit dirty*) ou de comparativo (*a bit smaller*)."),
]

GRAMMAR = [
    G("g-comparativo-curto", "Comparativo curto: cheaper than", 7, [
        T("Para comparar duas coisas com um adjetivo **curto** (1 sílaba, ou 2 terminando em *-y*), some **-er** e use **than** (do que):\n\n"
          "- regra geral: *cheap → cheaper*, *old → older*, *bright → brighter*;\n"
          "- termina em *e*: só **-r**: *safe → safer*, *nice → nicer*;\n"
          "- consoante + *y*: **-ier**: *noisy → noisier*, *dirty → dirtier*, *easy → easier*;\n"
          "- consoante-vogal-consoante: **dobra** a última: *big → bigger*, *hot → hotter*."),
        TB(["Adjetivo", "Comparativo", "Regra"],
           [["cheap", "cheaper", "+er"], ["safe", "safer", "+r"], ["noisy", "noisier", "y → ier"], ["big", "bigger", "dobra + er"]]),
        PAT("Comparação", "<A>", "is", "<adjetivo + er>", "than", "<B>"),
        EX("t4l1-s1"), EX("t4l1-s2"), EX("t4l1-s4"), EX("t4l1-s12"),
        WARN("✗ *more cheaper*, ✗ *more big* → ✓ *cheaper*, *bigger*\n\n✗ *bigger that my room* → ✓ *bigger than my room*"),
        TIP("Na fala, *than* é fraco: /ðən/ (\"dhân\"), colado no adjetivo: *cheaper than* = \"TCHÍ-per-dhân\"."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-much-abit", "Muito mais, um pouco mais: much, a lot, a bit", 5, [
        T("Para dizer **quanto** mais, coloque antes do comparativo:\n\n"
          "- **much** / **a lot** = muito mais: *Chicago is much colder than Belo Horizonte.*\n"
          "- **a bit** = um pouco mais: *The room is a bit smaller.*\n\n"
          "Não use *very* com comparativo: *very* vai com o adjetivo simples (*very noisy*)."),
        EX("t4l1-s11"), EX("t4l1-s13"), EX("t4l1-s14"),
        WARN("✗ *very colder* → ✓ *much colder* / *a lot colder*"),
        CULT("Nos anúncios de Chicago, o aluguel vem por mês (*$1,400/month*), e muitos prédios antigos têm aquecimento incluído (*heat included*), um detalhe importante no inverno."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com o comparativo.", "Uptown is ___ than Lincoln Park.", ["cheaper", "more cheaper", "cheap"], 0, "Adjetivo curto: **-er**, sem *more*."),
    FB("e2", "grammar", "Escreva o comparativo de *big*.", "This room is [[1]] than my old room.", [["bigger"]], "Consoante-vogal-consoante: dobra o *g*: **bigger**."),
    FB("e3", "grammar", "Escreva o comparativo de *noisy*.", "This street is [[1]] than our street.", [["noisier"]], "Consoante + *y*: **-ier**: *noisier*."),
    MC("e4", "grammar", "Complete.", "Lincoln Park is safer ___ Uptown.", ["than", "that", "then"], 0, "Comparativo + **than**."),
    MC("e5", "grammar", "Complete: \"Chicago é muito mais fria que Belo Horizonte.\"", "Chicago is ___ colder than Belo Horizonte.", ["much", "very", "more"], 0,
       "Com comparativo: *much* ou *a lot*, nunca *very*."),
    MC("e6", "grammar", "Complete: \"um pouco menor\".", "The room is ___ smaller, but it's cheaper.", ["a bit", "very", "a lot of"], 0, "*A bit* + comparativo = um pouco mais."),
    MC("e7", "vocabulary", "Qual é o contrário de *safe*?", "That street is ___ at night.", ["dangerous", "modern", "bright"], 0, "*Safe* (seguro) × *dangerous* (perigoso)."),
    MC("e8", "vocabulary", "O que significa *noisy*?", "This street is very noisy at night.", ["barulhenta", "escura", "suja"], 0, "*Noisy* vem de *noise* (barulho)."),
    ORD("e9", "Monte a frase: \"O Rafa é dois anos mais velho que a Bia.\"", sentence="t4l1-s12", distractors=["more"]),
    LS("e10", "Qual frase você ouviu?", "t4l1-s4", "choose_text",
       ["This room is bigger and brighter than my old room.", "This room is big and bright like my old room.", "This room is bigger than my old room."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t4l1-s13", "choose_translation",
       ["Esta região é bem mais tranquila que o centro.", "Esta região é tão tranquila quanto o centro.", "O centro é bem mais tranquilo que esta região."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l1-s1", "dictation", accept=["Uptown is cheaper than Lincoln Park."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t4-l1", TOPIC, "Mais barato, maior",
    "Comparativo dos adjetivos curtos (-er, -ier, consoante dobrada) com than, e much/a lot/a bit para dizer quanto mais.",
    ["Comparar duas coisas com adjetivos curtos", "Escrever o comparativo com -er, -ier e consoante dobrada",
     "Dizer muito mais e um pouco mais", "Descrever um apartamento e uma região"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
