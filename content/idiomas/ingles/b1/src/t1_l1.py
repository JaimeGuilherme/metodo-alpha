from alpha import *

TOPIC = "intermediario-t1"
# Formas novas ensinadas na Gramática desta lição (lista branca do validador)
LEX = []

SENTENCES = [
    S("t1l1-s1", "I used to play soccer every day when I was a kid.", "Eu jogava futebol todo dia quando era criança.",
      literal="Eu costumava jogar futebol todo dia quando eu era criança.", highlight=["used to"]),
    S("t1l1-s2", "Linda used to live in Brooklyn.", "A Linda morava no Brooklyn.", literal="A Linda costumava morar no Brooklyn.",
      note="*Used to* mostra que era assim e **não é mais**: hoje a Linda mora em Chicago."),
    S("t1l1-s3", "Rafa didn't use to cook. Now he cooks every weekend.", "O Rafa não cozinhava. Agora ele cozinha todo fim de semana.",
      highlight=["didn't use to"]),
    S("t1l1-s4", "Did you use to play outside?", "Você brincava na rua?", literal="Você costumava brincar do lado de fora?", highlight=["Did", "use to"]),
    S("t1l1-s5", "Yes, we used to play hide-and-seek in the street.", "Sim, a gente brincava de esconde-esconde na rua."),
    S("t1l1-s6", "We used to get together every Sunday at my grandmother's house.",
      "A gente se reunia todo domingo na casa da minha avó.", highlight=["get together"]),
    S("t1l1-s7", "I usually drink coffee in the morning.", "Eu normalmente tomo café de manhã.", highlight=["usually"],
      note="Hábito de **hoje** é *usually* + presente. *Used to* é só para o passado."),
    S("t1l1-s8", "My New Year's resolution is to read more books.", "A minha resolução de Ano-Novo é ler mais livros."),
    S("t1l1-s9", "Eating candy every night is a bad habit.", "Comer doce toda noite é um mau hábito."),
    S("t1l1-s10", "There used to be a playground near my house.", "Tinha um parquinho perto da minha casa.",
      literal="Costumava haver um parquinho perto da minha casa.", highlight=["There used to be"]),
    S("t1l1-s11", "I had a very happy childhood.", "Eu tive uma infância muito feliz."),
    S("t1l1-s12", "Sam used to go to school on his skateboard.", "O Sam ia para a escola de skate."),
    S("t1l1-s13", "This neighborhood used to be very quiet.", "Este bairro era muito tranquilo.", literal="Este bairro costumava ser muito tranquilo."),
    S("t1l1-s14", "My favorite toy was a red truck.", "O meu brinquedo favorito era um caminhãozinho vermelho."),
    S("t1l1-s15", "Did Emma use to run when she was a teenager?", "A Emma corria quando era adolescente?"),
    S("t1l1-s16", "No, she didn't. She used to swim.", "Não. Ela nadava.", note="Resposta curta com *did/didn't*, como no past simple."),
]

SITUATIONS = [
    SIT("t1l1-d1", "Resoluções de Ano-Novo",
        "Domingo, 2 de janeiro de 2028. A Bia e o Rafa tomam café da manhã e falam das resoluções para o ano novo.",
        [
            L("t1l1-d1-1", "bia", "So, Rafa, what are your New Year's resolutions?", "E aí, Rafa, quais são as suas resoluções de Ano-Novo?"),
            L("t1l1-d1-2", "rafa", "First, I want to eat less candy. It's a terrible habit.", "Primeiro, eu quero comer menos doce. É um hábito horrível."),
            L("t1l1-d1-3", "bia", "You didn't use to eat a lot of candy.", "Você não comia tanto doce.", note="*Didn't use to*, sem -d: depois de *didn't*, o verbo fica na forma básica."),
            L("t1l1-d1-4", "rafa", "I know! When I was a kid, I used to eat fruit after lunch.", "Eu sei! Quando eu era criança, eu comia fruta depois do almoço."),
            L("t1l1-d1-5", "bia", "And now you eat candy after every meal!", "E agora você come doce depois de toda refeição!"),
            L("t1l1-d1-6", "rafa", "Right. And my second resolution is to call my family more.", "Isso. E a minha segunda resolução é ligar mais para a minha família."),
            L("t1l1-d1-7", "bia", "We used to get together every Sunday in Belo Horizonte. I miss that.",
              "A gente se reunia todo domingo em Belo Horizonte. Eu sinto falta disso."),
            L("t1l1-d1-8", "rafa", "Me too. And what about you? What's your resolution?", "Eu também. E você? Qual é a sua resolução?"),
            L("t1l1-d1-9", "bia", "I want to read more books. I used to read every night.", "Eu quero ler mais livros. Eu lia toda noite."),
        ], 3),
    SIT("t1l1-d2", "O Brooklyn da Linda",
        "Sábado, 8 de janeiro. A Linda mostra ao Sam fotos antigas da rua onde ela cresceu, no Brooklyn.",
        [
            L("t1l1-d2-1", "sam", "Is this your street, Ms. Park?", "Esta é a sua rua, Ms. Park?"),
            L("t1l1-d2-2", "linda", "Yes! There used to be a small playground on the corner.", "É! Tinha um parquinho pequeno na esquina."),
            L("t1l1-d2-3", "sam", "Did you use to play there?", "A senhora brincava lá?"),
            L("t1l1-d2-4", "linda", "Every day. We used to play hide-and-seek until it got dark.", "Todo dia. A gente brincava de esconde-esconde até escurecer."),
            L("t1l1-d2-5", "sam", "Was the neighborhood quiet?", "O bairro era tranquilo?"),
            L("t1l1-d2-6", "linda", "No, it used to be very noisy! But I had a happy childhood.", "Não, era muito barulhento! Mas eu tive uma infância feliz."),
            L("t1l1-d2-7", "sam", "I used to go everywhere on my skateboard in Guadalajara.", "Eu ia para todo lugar de skate em Guadalajara."),
            L("t1l1-d2-8", "linda", "And now you go everywhere by bus!", "E agora você vai para todo lugar de ônibus!"),
        ], 2),
]

VOCAB = [
    V("v3-used-to", "used to", "costumava (hábito ou estado do passado)", "expressão", "ˈjuːst tə", "t1l1-s2",
      note="Pronúncia: /ˈjuːst tə/, com som de **s**, nunca \"iuzed\". Só existe no passado: para hoje, use *usually*."),
    V("v3-get-together", "get together", "reunir-se, encontrar-se (amigos, família)", "phrasal verb", "ˌɡet təˈɡeðɚ", "t1l1-s6",
      note="Intransitivo: *We get together on Sundays*. Também vira substantivo: *a get-together* (um encontro informal).",
      tags=["phrasal-verb"]),
    V("v3-childhood", "childhood", "infância", "substantivo", "ˈtʃaɪldhʊd", "t1l1-s11",
      note="*In my childhood* existe, mas o natural é *when I was a kid* ou *when I was a child*."),
    V("v3-habit", "habit", "hábito", "substantivo", "ˈhæbɪt", "t1l1-s9",
      note="*A good habit*, *a bad habit*. Não confunda com *usually* (advérbio)."),
    V("v3-resolution", "resolution", "resolução (promessa de Ano-Novo)", "substantivo", "ˌrezəˈluːʃən", "t1l1-s8",
      note="*A New Year's resolution*: a promessa que muita gente faz em 1º de janeiro."),
    V("v3-toy", "toy", "brinquedo", "substantivo", "tɔɪ", "t1l1-s14"),
    V("v3-candy", "candy", "doce, bala (de pacote)", "substantivo", "ˈkændi", "t1l1-s9",
      note="Americano. Bala, chiclete e chocolate de pacote são *candy*. Sobremesa é *dessert*."),
    V("v3-neighborhood", "neighborhood", "bairro, vizinhança", "substantivo", "ˈneɪbɚhʊd", "t1l1-s13",
      note="Grafia americana; no britânico, *neighbourhood*."),
    V("v3-playground", "playground", "parquinho, pátio de brincar", "substantivo", "ˈpleɪɡraʊnd", "t1l1-s10"),
    V("v3-hide-and-seek", "hide-and-seek", "esconde-esconde", "substantivo", "ˌhaɪd ən ˈsiːk", "t1l1-s5",
      note="Com *play* e sem artigo: *play hide-and-seek*."),
    V("v3-skateboard", "skateboard", "skate (a prancha)", "substantivo", "ˈskeɪtbɔːrd", "t1l1-s12",
      note="*On my skateboard* = de skate. O esporte é *skateboarding*."),
]

GRAMMAR = [
    G("g-used-to", "Used to: o que era e não é mais", 7, [
        T("*Used to* + verbo na forma básica fala de **hábitos e estados do passado que não existem mais**. "
          "Em português, quase sempre vira o imperfeito: *I used to play* = eu jogava, eu costumava jogar.\n\n"
          "A forma é a mesma para todas as pessoas, e a negativa e a pergunta usam *did*, como o past simple."),
        TB(["Forma", "Exemplo", "Tradução"],
           [["afirmativa", "I used to play soccer.", "Eu jogava futebol."],
            ["negativa", "He didn't use to cook.", "Ele não cozinhava."],
            ["pergunta", "Did you use to play outside?", "Você brincava na rua?"],
            ["resposta curta", "Yes, I did. / No, I didn't.", "Sim. / Não."]]),
        PAT("Afirmativa", "<sujeito>", "used to", "<verbo>"),
        PAT("Negativa e pergunta", "didn't / Did", "<sujeito>", "use to", "<verbo>"),
        EX("t1l1-s1"), EX("t1l1-s3"), EX("t1l1-s4"), EX("t1l1-s16"),
        WARN("✗ *He didn't used to cook.* → ✓ *He didn't use to cook.*\n\n✗ *Did you used to play?* → ✓ *Did you use to play?*\n\n"
             "Depois de *did* e *didn't*, o verbo volta para a forma básica: **use to**, sem -d."),
        TIP("**Pronúncia:** *used to* e *use to* soam iguais: /ˈjuːst tə/, com **s**. O *d* some, e o *to* fica fraco."),
    ], practice=["e1", "e2", "e3", "e9"], variations=[
        VAR("var-used-to", "Used to em todas as formas", "Forma", [
            ("afirmativa", "t1l1-s1"), ("negativa", "t1l1-s3"), ("pergunta", "t1l1-s4"), ("resposta curta", "t1l1-s16")]),
    ]),
    G("g-used-to-usually", "Used to × usually e There used to be", 6, [
        T("Dois hábitos, dois tempos:\n\n"
          "- hábito de **hoje**: *usually* + presente (*I usually drink coffee*);\n"
          "- hábito do **passado**, que acabou: *used to* (*I used to drink tea*).\n\n"
          "*Used to* também serve para **estados** do passado: *This neighborhood used to be quiet*, *Linda used to live in Brooklyn*. "
          "E *there used to be* é o \"tinha\" de algo que existia e não existe mais."),
        TB(["Quando", "Estrutura", "Exemplo"],
           [["hoje", "usually + presente", "I usually drink coffee."],
            ["passado (acabou)", "used to + verbo", "I used to drink tea."],
            ["existia e não existe mais", "there used to be", "There used to be a playground here."]]),
        EX("t1l1-s7"), EX("t1l1-s13"), EX("t1l1-s10"),
        WARN("✗ *I use to drink coffee every morning.* (hoje) → ✓ *I usually drink coffee every morning.*\n\n"
             "Em inglês, *use to* não existe no presente afirmativo. É o erro mais comum de brasileiro com essa estrutura."),
        CULT("*New Year's resolutions* (as resoluções de Ano-Novo) são assunto obrigatório em janeiro nos EUA: comer melhor, ir à academia, ler mais. "
             "A piada é que quase ninguém chega a fevereiro com todas elas."),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com a forma certa.", "Linda ___ in Brooklyn. Now she lives in Chicago.",
       ["used to live", "use to live", "is used to live"], 0, "Estado do passado que acabou: *used to* + verbo na forma básica."),
    FB("e2", "grammar", "Complete: \"O Rafa não cozinhava.\"", "Rafa didn't [[1]] to cook.", [["use"]],
       "Depois de *didn't*, a forma é **use to**, sem -d."),
    MC("e3", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.",
       ["Did you use to play outside?", "Did you used to play outside?", "Used you to play outside?"], 0,
       "A pergunta usa *Did* + sujeito + **use to**."),
    MC("e4", "grammar", "Hábito de hoje ou do passado? Complete.", "I ___ drink coffee in the morning. It's a habit.",
       ["usually", "used to", "use to"], 0, "É uma rotina de **hoje**: *usually* + presente."),
    MC("e5", "grammar", "Complete a frase.", "___ a playground near my house, but now it's a parking lot.",
       ["There used to be", "There use to be", "It used to have"], 0, "Algo que existia e não existe mais: **There used to be**."),
    MC("e6", "vocabulary", "O que significa *get together*?", "We used to get together every Sunday.",
       ["reunir-se", "levantar-se", "voltar para casa"], 0, "*Get together* = encontrar-se com amigos ou família."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Eating candy every night is a bad ___.",
       ["habit", "toy", "childhood"], 0, "*A bad habit* = um mau hábito."),
    ORD("e8", "Monte a frase: \"A gente se reunia todo domingo na casa da minha avó.\"", sentence="t1l1-s6", distractors=["use"]),
    ORD("e9", "Monte a pergunta: \"A Emma corria quando era adolescente?\"", sentence="t1l1-s15", distractors=["used"]),
    LS("e10", "Qual frase você ouviu?", "t1l1-s3", "choose_text",
       ["Rafa didn't use to cook. Now he cooks every weekend.", "Rafa used to cook. Now he doesn't cook on weekends.",
        "Rafa doesn't cook. He used to cook every weekend."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t1l1-s13", "choose_translation",
       ["Este bairro era muito tranquilo.", "Este bairro é muito tranquilo.", "Este bairro vai ficar muito tranquilo."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t1l1-s2", "dictation", accept=["Linda used to live in Brooklyn."], use=P),
]

LESSON = lesson(
    "intermediario-t1-l1", TOPIC, "Eu costumava…",
    "Used to para hábitos e estados do passado: afirmativa, negativa, perguntas, used to × usually e there used to be.",
    ["Falar de hábitos do passado com used to", "Fazer perguntas e negar com did e use to",
     "Diferenciar used to (passado) de usually (hoje)", "Contar a sua infância e as suas resoluções de Ano-Novo"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
