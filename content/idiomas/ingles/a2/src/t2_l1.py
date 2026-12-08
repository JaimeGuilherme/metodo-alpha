from alpha import *

TOPIC = "pre-intermediario-t2"
# passados irregulares de alta frequência (did já veio no T1-l4)
LEX = ["went", "had", "got", "came", "saw", "ate", "drank", "made", "took", "gave"]

SENTENCES = [
    S("t2l1-s1", "We went to a concert on Saturday night.", "Nós fomos a um show no sábado à noite.", highlight=["went"]),
    S("t2l1-s2", "We saw a great band at the concert.", "Nós vimos uma banda ótima no show.", highlight=["saw"]),
    S("t2l1-s3", "We had pizza for dinner on Saturday.", "Nós comemos pizza no jantar de sábado.", highlight=["had"],
      note="*Have* também é \"comer, tomar\": *have pizza*, *have breakfast*. No passado, *had*."),
    S("t2l1-s4", "I got home at midnight.", "Eu cheguei em casa à meia-noite.", highlight=["got home"],
      note="*Get home* = chegar em casa, sem *to*."),
    S("t2l1-s5", "Emma came to the festival with us.", "A Emma veio ao festival com a gente.", highlight=["came"]),
    S("t2l1-s6", "I saw a beautiful painting at the art museum.", "Eu vi uma pintura linda no museu de arte.", highlight=["saw"]),
    S("t2l1-s7", "Sam ate ice cream in the snow!", "O Sam tomou sorvete na neve!", highlight=["ate"]),
    S("t2l1-s8", "We drank coffee at the café.", "Nós tomamos café na cafeteria.", highlight=["drank"]),
    S("t2l1-s9", "Tom made dinner for his family.", "O Tom fez o jantar para a família dele.", highlight=["made"]),
    S("t2l1-s10", "We took a taxi to the theater.", "Nós pegamos um táxi para o teatro.", highlight=["took"]),
    S("t2l1-s11", "Linda gave me two tickets for the movie theater.", "A Linda me deu dois ingressos para o cinema.", highlight=["gave"]),
    S("t2l1-s12", "I went home by bus.", "Eu fui para casa de ônibus.", highlight=["went home"]),
    S("t2l1-s13", "Did you go to the concert? Yes, I went with Emma.", "Você foi ao show? Fui, sim, com a Emma.", highlight=["Did", "go", "went"]),
    S("t2l1-s14", "What did you see at the movie theater?", "O que você viu no cinema?", highlight=["did", "see"]),
    S("t2l1-s15", "We had a wonderful meal at the restaurant.", "Nós fizemos uma refeição maravilhosa no restaurante.", highlight=["had"]),
]

SITUATIONS = [
    SIT("t2l1-d1", "Segunda-feira no escritório",
        "Segunda-feira, 18 de janeiro. A Emma quer saber do fim de semana da Bia.",
        [
            L("t2l1-d1-1", "emma", "Good morning, Bia! What did you do on the weekend?", "Bom dia, Bia! O que você fez no fim de semana?"),
            L("t2l1-d1-2", "bia", "Rafa and I went to a concert on Saturday.", "Eu e o Rafa fomos a um show no sábado."),
            L("t2l1-d1-3", "emma", "Nice! Who did you see?", "Que legal! Quem vocês viram?"),
            L("t2l1-d1-4", "bia", "A band from New Orleans. They were great!", "Uma banda de Nova Orleans. Eles foram ótimos!"),
            L("t2l1-d1-5", "emma", "Did you have dinner downtown?", "Vocês jantaram no centro?"),
            L("t2l1-d1-6", "bia", "Yes, we had pizza. I ate a lot!", "Sim, comemos pizza. Eu comi muito!"),
            L("t2l1-d1-7", "emma", "Ha! And how did you get home?", "Rá! E como vocês voltaram para casa?"),
            L("t2l1-d1-8", "bia", "We took a taxi. We got home at midnight.", "Pegamos um táxi. Chegamos em casa à meia-noite."),
        ], 2),
    SIT("t2l1-d2", "O festival de inverno",
        "No café, o Sam pergunta ao Rafa sobre o festival de inverno no Millennium Park.",
        [
            L("t2l1-d2-1", "sam", "Rafa, did you go to the winter festival?", "Rafa, você foi ao festival de inverno?"),
            L("t2l1-d2-2", "rafa", "Yes! I went on Sunday with Bia and Emma.", "Fui! Fui no domingo com a Bia e a Emma.",
              note="O Rafa quase disse *I goed* (✗). *Go* é irregular: o passado é *went*."),
            L("t2l1-d2-3", "sam", "What did you do there?", "O que vocês fizeram lá?"),
            L("t2l1-d2-4", "rafa", "We saw ice art, and we drank hot coffee.", "Vimos arte no gelo e tomamos café quente."),
            L("t2l1-d2-5", "sam", "Did you eat there too?", "Vocês comeram lá também?"),
            L("t2l1-d2-6", "rafa", "Yes, I ate a hot dog. It was cold, but it was fun!", "Comi, sim, um cachorro-quente. Estava frio, mas foi divertido!"),
            L("t2l1-d2-7", "sam", "Next time, come to the café too!", "Da próxima vez, venha ao café também!"),
        ], 2),
]

VOCAB = [
    V("v2-concert", "concert", "show (de música), concerto", "substantivo", "ˈkɑːnsərt", "t2l1-s1",
      note="Show de música é *concert*. *Show* em inglês é mais programa de TV ou espetáculo."),
    V("v2-band", "band", "banda", "substantivo", "bænd", "t2l1-s2"),
    V("v2-festival", "festival", "festival", "substantivo", "ˈfestəvəl", "t2l1-s5", note="Tônica no começo: \"FÉS-ti-vol\"."),
    V("v2-theater", "theater", "teatro", "substantivo", "ˈθiːətər", "t2l1-s10",
      note="Grafia americana *theater*; a britânica é *theatre*. O *th* é /θ/, com a língua entre os dentes."),
    V("v2-art", "art", "arte", "substantivo", "ɑːrt", "t2l1-s6", note="*Art museum* = museu de arte. Em Chicago, o famoso é o Art Institute."),
    V("v2-painting", "painting", "pintura, quadro", "substantivo", "ˈpeɪntɪŋ", "t2l1-s6"),
    V("v2-meal", "meal", "refeição", "substantivo", "miːl", "t2l1-s15", note="Café da manhã, almoço e jantar são *meals*."),
    V("v2-taxi", "taxi", "táxi", "substantivo", "ˈtæksi", "t2l1-s10", note="*Take a taxi* = pegar um táxi. Também se diz *cab*."),
    V("v2-ice-cream", "ice cream", "sorvete", "substantivo", "ˈaɪs kriːm", "t2l1-s7",
      note="Incontável: *some ice cream*. Para sorvete, o verbo é *eat* (*ate ice cream*), não *drink*."),
    V("v2-pizza", "pizza", "pizza", "substantivo", "ˈpiːtsə", "t2l1-s3",
      note="Chicago é famosa pela *deep-dish pizza*, alta como uma torta. A fina é *thin crust*."),
    V("v2-movie-theater", "movie theater", "cinema (o lugar)", "substantivo", "ˈmuːvi ˌθiːətər", "t2l1-s11",
      note="*Go to the movies* = ir ao cinema (A1). *Movie theater* é o prédio."),
]

GRAMMAR = [
    G("g-irregulares-1", "Verbos irregulares 1: os mais usados", 7, [
        T("Muitos verbos comuns **não** usam -ed: o passado tem forma própria, e é preciso decorar. "
          "A boa notícia: a forma é **a mesma para todas as pessoas**, como no -ed."),
        TB(["Base", "Passado", "Exemplo"],
           [["go", "went", "We went to a concert."], ["have", "had", "We had pizza."], ["get", "got", "I got home at midnight."],
            ["come", "came", "Emma came with us."], ["see", "saw", "I saw a painting."], ["eat", "ate", "Sam ate ice cream."],
            ["drink", "drank", "We drank coffee."], ["make", "made", "Tom made dinner."], ["take", "took", "We took a taxi."],
            ["give", "gave", "Linda gave me two tickets."], ["do", "did", "What did you do?"]]),
        EX("t2l1-s1"), EX("t2l1-s7"), EX("t2l1-s10"),
        WARN("✗ *I goed to the festival.* → ✓ *I went to the festival.*\n\n✗ *Sam eated ice cream.* → ✓ *Sam ate ice cream.*"),
    ], practice=["e1", "e2", "e4"]),
    G("g-irregulares-did", "Na negativa e na pergunta, nada muda", 5, [
        T("O irregular só aparece na **afirmativa**. Na pergunta e na negativa, o *did* carrega o passado e o verbo volta para a base, "
          "igual aos regulares do T1."),
        PAT("Pergunta", "Did", "<sujeito>", "<verbo na base>", "<resto>?"),
        TB(["Afirmativa", "Negativa", "Pergunta"],
           [["I went.", "I didn't go.", "Did you go?"], ["She saw it.", "She didn't see it.", "Did she see it?"]]),
        EX("t2l1-s13"), EX("t2l1-s14"),
        WARN("✗ *Did you went to the concert?* → ✓ *Did you go to the concert?*\n\n✗ *I didn't saw the band.* → ✓ *I didn't see the band.*"),
    ], practice=["e3", "e9"]),
    G("g-went-home", "Went home, got home: casa sem to", 4, [
        T("Com **home**, não se usa *to*: *go home*, *come home*, *get home* (chegar em casa). "
          "Com outros lugares, o *to* continua: *went to the theater*, *went to a concert*."),
        EX("t2l1-s12"), EX("t2l1-s4"),
        WARN("✗ *I went to home.* → ✓ *I went home.*"),
        TIP("Pronúncia: *ate* soa igual a *eight* /eɪt/. *Saw* é /sɑː/, \"sá\", e *took* é /tʊk/, \"túk\", curtinho."),
        CULT("Em Chicago, *deep-dish pizza* é programa de turista e de morador. Os de Chicago costumam brincar que a fina (*thin crust*) é a pizza do dia a dia."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    FB("e1", "grammar", "Complete com o passado de *go*.", "We [[1]] to a concert on Saturday night.", [["went"]],
       "*Go* é irregular: **went**."),
    MC("e2", "grammar", "Complete a frase.", "Sam ___ ice cream in the snow!", ["ate", "eated", "eat"], 0, "*Eat → ate*. Nunca *eated*."),
    MC("e3", "grammar", "Complete a pergunta.", "Did you ___ the concert?", ["see", "saw", "sees"], 0,
       "Depois de *did*, o verbo fica na base: **see**."),
    FB("e4", "grammar", "Complete com o passado de *take*.", "We [[1]] a taxi to the theater.", [["took"]], "*Take → took*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I went home by bus.", "I went to home by bus.", "I goed home by bus."], 0, "*Home* não leva *to*, e *go* vira *went*."),
    MC("e6", "phonetic", "Qual palavra soa igual a *ate*?", "Sam ate ice cream in the snow!", ["eight", "eat", "at"], 0,
       "*Ate* e *eight* são /eɪt/."),
    MC("e7", "vocabulary", "O que é *movie theater*?", "Linda gave me two tickets for the movie theater.",
       ["cinema", "teatro", "museu"], 0, "*Movie theater* = cinema (o lugar)."),
    ORD("e8", "Monte a frase: \"Nós pegamos um táxi para o teatro.\"", sentence="t2l1-s10", distractors=["taked"]),
    MC("e9", "grammar", "Escolha a resposta certa.", "Did you go to the concert?", ["Yes, I did.", "Yes, I went.", "Yes, I go."], 0,
       "A resposta curta usa o auxiliar: *Yes, I **did***."),
    LS("e10", "Qual frase você ouviu?", "t2l1-s5", "choose_text",
       ["Emma came to the festival with us.", "Emma comes to the festival with us.", "Emma came to the concert with us."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l1-s6", "choose_translation",
       ["Eu vi uma pintura linda no museu de arte.", "Eu fiz uma pintura linda no museu de arte.", "Eu vejo pinturas lindas no museu."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l1-s4", "dictation", accept=["I got home at midnight."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t2-l1", TOPIC, "Verbos irregulares 1",
    "Os passados irregulares mais usados (went, had, got, came, saw, ate, drank, made, took, gave), com did nas perguntas e went home sem to.",
    ["Usar os 10 passados irregulares mais frequentes", "Perguntar e negar com did + verbo na base",
     "Dizer went home e got home sem to", "Contar um fim de semana de passeios"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
