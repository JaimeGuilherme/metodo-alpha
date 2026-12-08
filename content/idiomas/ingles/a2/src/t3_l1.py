from alpha import *

TOPIC = "pre-intermediario-t3"
# be going to é liberado pelo validador a partir desta lição; "be" (base) aparece em "be going to"
LEX = ["be"]

SENTENCES = [
    S("t3l1-s1", "I'm going to rent an apartment.", "Eu vou alugar um apartamento.", highlight=["I'm going to rent"]),
    S("t3l1-s2", "Rafa is going to look for an apartment next month.", "O Rafa vai procurar um apartamento no mês que vem.",
      highlight=["is going to look for"]),
    S("t3l1-s3", "Are you going to share an apartment?", "Você vai dividir um apartamento?", highlight=["Are you going to share"]),
    S("t3l1-s4", "No, I'm not. I'm going to live alone.", "Não, não vou. Eu vou morar sozinho.", highlight=["I'm not", "I'm going to live"]),
    S("t3l1-s5", "I'm going to save money for the furniture.", "Eu vou economizar dinheiro para os móveis.", highlight=["going to save"]),
    S("t3l1-s6", "We aren't going to spend a lot on furniture.", "Nós não vamos gastar muito com móveis.", highlight=["aren't going to spend"]),
    S("t3l1-s7", "Bia saw an ad for an apartment near the lake.", "A Bia viu um anúncio de um apartamento perto do lago."),
    S("t3l1-s8", "One day, I'm going to have my own house.", "Um dia, eu vou ter a minha própria casa.", highlight=["One day", "own"]),
    S("t3l1-s9", "What are you going to do tonight?", "O que você vai fazer hoje à noite?", highlight=["are you going to do"]),
    S("t3l1-s10", "I'm going to call my parents tonight.", "Eu vou ligar para os meus pais hoje à noite."),
    S("t3l1-s11", "My dream is to live near the lake.", "O meu sonho é morar perto do lago."),
    S("t3l1-s12", "The rent is very expensive downtown.", "O aluguel é muito caro no centro."),
    S("t3l1-s13", "Rafa is going to move soon.", "O Rafa vai se mudar logo.", highlight=["soon"]),
    S("t3l1-s14", "Is Emma going to come with us?", "A Emma vai vir com a gente?"),
    S("t3l1-s15", "I'm going to the gym tonight.", "Eu vou para a academia hoje à noite.", highlight=["I'm going to the gym"],
      note="Aqui não há verbo depois de *to*: é o *go* no present continuous (*I'm going to* + lugar)."),
]

SITUATIONS = [
    SIT("t3l1-d1", "A grande notícia do Rafa",
        "Domingo, 21 de fevereiro. No apartamento da Bia, o Rafa conta o plano dele.",
        [
            L("t3l1-d1-1", "rafa", "Bia, I have news. I'm going to rent an apartment.", "Bia, tenho novidade. Eu vou alugar um apartamento.",
              note="O Rafa quase disse *I go to rent* (✗). Plano para o futuro é *I'm going to rent*."),
            L("t3l1-d1-2", "bia", "Really? When?", "Sério? Quando?"),
            L("t3l1-d1-3", "rafa", "Soon. I'm going to look for one next month.", "Logo. Eu vou procurar um no mês que vem."),
            L("t3l1-d1-4", "bia", "Are you going to live alone?", "Você vai morar sozinho?"),
            L("t3l1-d1-5", "rafa", "Yes. I'm not going to share. I want my own apartment.", "Vou. Não vou dividir. Eu quero o meu próprio apartamento."),
            L("t3l1-d1-6", "bia", "But the rent is expensive in Chicago!", "Mas o aluguel é caro em Chicago!"),
            L("t3l1-d1-7", "rafa", "I know. I'm going to save money. I'm not going to eat at restaurants.", "Eu sei. Vou economizar. Não vou comer em restaurante."),
            L("t3l1-d1-8", "bia", "And the furniture?", "E os móveis?"),
            L("t3l1-d1-9", "rafa", "I'm going to buy it online. It's not very expensive.", "Vou comprar pela internet. Não é muito caro."),
            L("t3l1-d1-10", "bia", "Wow. My sofa is going to be very happy!", "Nossa. O meu sofá vai ficar muito feliz!"),
        ], 2),
    SIT("t3l1-d2", "O sonho da Emma",
        "No café, o Sam e a Emma falam dos planos para a primavera.",
        [
            L("t3l1-d2-1", "emma", "What are you going to do this weekend, Sam?", "O que você vai fazer neste fim de semana, Sam?"),
            L("t3l1-d2-2", "sam", "I'm going to work at the restaurant on Sunday. And you?", "Vou trabalhar no restaurante no domingo. E você?"),
            L("t3l1-d2-3", "emma", "I'm going to run by the lake. One day, I'm going to run the Chicago Marathon!", "Vou correr na beira do lago. Um dia, eu vou correr a Maratona de Chicago!"),
            L("t3l1-d2-4", "sam", "Is that your dream?", "Esse é o seu sonho?"),
            L("t3l1-d2-5", "emma", "Yes! I'm going to start in the spring.", "É! Vou começar na primavera."),
            L("t3l1-d2-6", "sam", "Are you going to run every day?", "Você vai correr todo dia?"),
            L("t3l1-d2-7", "emma", "No, three times a week. I'm not going to run on Sundays.", "Não, três vezes por semana. Não vou correr aos domingos."),
        ], 2),
]

VOCAB = [
    V("v2-rent", "rent", "aluguel; alugar", "verbo / substantivo", "rent", "t3l1-s1",
      note="*Rent an apartment* = alugar um apartamento; *the rent* = o aluguel. Nos EUA, é comum pagar um *deposit* (caução) de um mês."),
    V("v2-own", "own", "próprio (my own…)", "adjetivo", "oʊn", "t3l1-s8",
      note="Sempre depois do possessivo: *my own house*, *her own car*. Rima com *phone*."),
    V("v2-furniture", "furniture", "móveis, mobília", "substantivo (incontável)", "ˈfɝːnɪtʃər", "t3l1-s5",
      note="Incontável: *some furniture*, nunca *furnitures*. Um móvel é *a piece of furniture*."),
    V("v2-save", "save", "economizar, guardar (dinheiro)", "verbo", "seɪv", "t3l1-s5", note="*Save money* = economizar dinheiro."),
    V("v2-spend", "spend", "gastar (dinheiro); passar (tempo)", "verbo", "spend", "t3l1-s6",
      note="Irregular: *spend – spent – spent*. *Spend money on* = gastar com."),
    V("v2-share", "share", "dividir, compartilhar", "verbo", "ʃer", "t3l1-s3", note="*Share an apartment* = dividir apartamento."),
    V("v2-ad", "ad", "anúncio", "substantivo", "æd", "t3l1-s7", note="Forma curta de *advertisement*. *An ad for an apartment* = um anúncio de apartamento."),
    V("v2-soon", "soon", "logo, em breve", "advérbio", "suːn", "t3l1-s13", note="*See you soon!* = até breve!"),
    V("v2-next", "next", "que vem, próximo", "adjetivo", "nekst", "t3l1-s2",
      note="*Next month* = no mês que vem, sem *the* e sem *in*: ✗ *in the next month* nesse sentido."),
    V("v2-tonight", "tonight", "hoje à noite", "advérbio", "təˈnaɪt", "t3l1-s9", note="Sem *in* nem *at*: *I'm going to call them tonight.*"),
    V("v2-one-day", "one day", "um dia (no futuro)", "expressão", "ˈwʌn ˌdeɪ", "t3l1-s8", note="Sonho sem data: *One day, I'm going to…*"),
    V("v2-dream", "dream", "sonho; sonhar", "substantivo", "driːm", "t3l1-s11", note="*My dream is to…* = o meu sonho é…"),
]

GRAMMAR = [
    G("g-going-to", "Be going to: o plano já decidido", 7, [
        T("Para falar de um **plano ou intenção** (algo que você já decidiu fazer), use **be going to + verbo na base**. "
          "É o \"vou fazer\" do português.\n\n"
          "O *be* muda com a pessoa (*am / is / are*); o *going to* não muda."),
        TB(["", "Exemplo"],
           [["Afirmativa", "I'm going to rent an apartment. She's going to start in the spring."],
            ["Negativa", "I'm not going to share. We aren't going to spend a lot."],
            ["Pergunta", "Are you going to live alone? What are you going to do?"], ["Resposta curta", "Yes, I am. / No, I'm not."]]),
        PAT("Afirmativa", "<sujeito>", "<am / is / are>", "going to", "<verbo na base>", "<resto>"),
        EX("t3l1-s1"), EX("t3l1-s3"), EX("t3l1-s4"), EX("t3l1-s9"),
        WARN("✗ *I go to rent an apartment.* → ✓ *I'm going to rent an apartment.*\n\n"
             "✗ *I going to rent.* → ✓ *I'm going to rent.* (o *be* é obrigatório)"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-going-to-lugar", "Going to + lugar e o gonna da fala", 4, [
        T("Cuidado com dois *going to* diferentes:\n\n"
          "- *going to* + **verbo** = plano: *I'm going to call my parents.*\n"
          "- *going to* + **lugar** = o verbo *go* no present continuous: *I'm going to the gym* (estou indo / vou para a academia).\n\n"
          "Na fala rápida, *going to* + verbo soa **gonna**: \"I'm gonna call\". Entenda quando ouvir, mas **não escreva** *gonna*."),
        EX("t3l1-s15"), EX("t3l1-s10"),
        TIP("*Gonna* só aparece antes de verbo. Para lugar, ninguém diz \"I'm gonna the gym\"."),
    ], practice=["e5", "e6"]),
    G("g-expressoes-futuro", "Quando? next, tonight, soon, one day", 4, [
        T("Expressões de futuro que combinam com *going to*: **tonight** (hoje à noite), **next week / month / year** (que vem), "
          "**soon** (logo) e **one day** (um dia, sem data). Elas vão no fim ou, com vírgula, no começo da frase."),
        EX("t3l1-s2"), EX("t3l1-s8"), EX("t3l1-s13"),
        CULT("Nos EUA, os anúncios de aluguel (*ads*) informam o *rent* mensal, o *deposit* e se as contas estão incluídas. Muitos jovens dividem apartamento (*share*) para economizar."),
    ], practice=["e7"]),
]

EXERCISES = [
    FB("e1", "grammar", "Complete com a forma certa de *be*.", "Rafa [[1]] going to look for an apartment next month.", [["is"]],
       "*Rafa* = *he*: **is** going to."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I'm going to rent an apartment.", "I go to rent an apartment.", "I going to rent an apartment."], 0,
       "Plano: **be going to** + verbo na base."),
    MC("e3", "grammar", "Escolha a resposta curta.", "Are you going to share an apartment? No, I'm ___.", ["not", "don't", "no"], 0,
       "*No, I'm **not**.*"),
    MC("e4", "grammar", "Complete a pergunta.", "What are you going ___ tonight?", ["to do", "do", "doing"], 0, "*Going **to** + verbo na base*."),
    MC("e5", "grammar", "Em qual frase *going to* é seguido de um lugar?", "Escolha a frase.",
       ["I'm going to the gym tonight.", "I'm going to call my parents tonight.", "I'm going to save money."], 0,
       "*To the gym* é lugar: é o *go* no present continuous."),
    MC("e6", "phonetic", "Como *going to* + verbo soa na fala rápida?", "I'm going to call my parents.",
       ["gonna", "gotta", "wanna"], 0, "\"I'm gonna call\". Só na fala: na escrita, use *going to*."),
    MC("e7", "vocabulary", "O que significa *next month*?", "Rafa is going to look for an apartment next month.",
       ["no mês que vem", "no mês passado", "este mês"], 0),
    MC("e8", "vocabulary", "O que significa *furniture*?", "I'm going to save money for the furniture.", ["móveis", "aluguel", "comida"], 0,
       "*Furniture* = móveis (incontável)."),
    ORD("e9", "Monte a frase: \"Um dia, eu vou ter a minha própria casa.\"", sentence="t3l1-s8", distractors=["go"]),
    LS("e10", "Qual frase você ouviu?", "t3l1-s6", "choose_text",
       ["We aren't going to spend a lot on furniture.", "We aren't going to save a lot on furniture.", "We didn't spend a lot on furniture."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l1-s11", "choose_translation",
       ["O meu sonho é morar perto do lago.", "Eu sonhei que morava perto do lago.", "Eu vou morar perto do lago."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l1-s1", "dictation", accept=["I'm going to rent an apartment.", "I am going to rent an apartment."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t3-l1", TOPIC, "Vou procurar um apartamento",
    "Be going to para planos e intenções, going to + lugar, o gonna da fala e as expressões de futuro.",
    ["Falar de planos com be going to", "Perguntar e responder sobre planos", "Diferenciar going to + verbo e going to + lugar",
     "Usar next, tonight, soon e one day"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
