from alpha import *

TOPIC = "basico-t2"
PV = ["phrasal-verb"]

SENTENCES = [
    S("t2l2-s1", "Please come in.", "Entre, por favor.", highlight=["come in"]),
    S("t2l2-s2", "Sit down here, please.", "Sente-se aqui, por favor.", highlight=["Sit down"]),
    S("t2l2-s3", "Stand up, please.", "Fique de pé, por favor.", highlight=["Stand up"]),
    S("t2l2-s4", "Look at this notebook.", "Olhe para este caderno.", highlight=["Look at"]),
    S("t2l2-s5", "Listen to Tom, please.", "Escute o Tom, por favor.", highlight=["Listen to"]),
    S("t2l2-s6", "Write down your email, please.", "Anote o seu e-mail, por favor.", highlight=["Write down"]),
    S("t2l2-s7", "Don't stand up, Emma.", "Não se levante, Emma.", highlight=["Don't"]),
    S("t2l2-s8", "What's this? It's a pen.", "O que é isto? É uma caneta.", highlight=["this"]),
    S("t2l2-s9", "That's my desk, and this is your chair.", "Aquela é a minha mesa, e esta é a sua cadeira.", highlight=["That's", "this"]),
    S("t2l2-s10", "This is a laptop, not a notebook.", "Isto é um laptop, não um caderno."),
    S("t2l2-s11", "Is that a door?", "Aquilo é uma porta?"),
    S("t2l2-s12", "This is Emma. She's an engineer.", "Esta é a Emma. Ela é engenheira.", highlight=["This is"]),
    S("t2l2-s13", "Don't look at the laptop. Listen to Emma.", "Não olhe para o laptop. Escute a Emma."),
    S("t2l2-s14", "Sit down and write down the phone number.", "Sente-se e anote o número de telefone."),
]

SITUATIONS = [
    SIT("t2l2-d1", "A mesa nova da Bia",
        "A Bia bate na porta da sala do Tom. Ele mostra onde ela vai trabalhar.",
        [
            L("t2l2-d1-1", "tom", "Please come in, Bia!", "Entre, por favor, Bia!"),
            L("t2l2-d1-2", "bia", "Thank you, Tom.", "Obrigada, Tom."),
            L("t2l2-d1-3", "tom", "Sit down here, please. This is your desk, and that's your chair.",
              "Sente-se aqui, por favor. Esta é a sua mesa, e aquela é a sua cadeira."),
            L("t2l2-d1-4", "bia", "And is this my laptop?", "E este é o meu laptop?"),
            L("t2l2-d1-5", "tom", "Yes, it is. And this is your notebook.", "Sim, é. E este é o seu caderno."),
            L("t2l2-d1-6", "tom", "Emma, come in!", "Emma, entre!"),
            L("t2l2-d1-7", "emma", "Hi, Tom! Hi, Bia!", "Oi, Tom! Oi, Bia!"),
            L("t2l2-d1-8", "bia", "Hi, Emma! Please sit down.", "Oi, Emma! Sente-se, por favor."),
            L("t2l2-d1-9", "tom", "Bia, listen to Emma. She's an engineer, and the laptop is new.",
              "Bia, escute a Emma. Ela é engenheira, e o laptop é novo."),
            L("t2l2-d1-10", "emma", "Look at this, Bia. Write down the email, please: help@example.com.",
              "Olhe isto, Bia. Anote o e-mail, por favor: help@example.com.",
              tts="Look at this, Bia. Write down the email, please: help at example dot com."),
            L("t2l2-d1-11", "bia", "OK. Help at example dot com.", "Certo. Help arroba example ponto com.",
              note="*help* = ajuda. É o e-mail do suporte técnico."),
        ], 3),
    SIT("t2l2-d2", "Não se levante!",
        "Mais tarde, a Bia vai até a mesa da Emma. A Emma começa a se levantar.",
        [
            L("t2l2-d2-1", "bia", "Don't stand up, Emma!", "Não se levante, Emma!"),
            L("t2l2-d2-2", "emma", "OK! What's that, Bia?", "Tá bom! O que é isso, Bia?"),
            L("t2l2-d2-3", "bia", "It's a phone number. Write down the number, please.", "É um número de telefone. Anote o número, por favor."),
            L("t2l2-d2-4", "emma", "OK. Three, one, two, five, five, five, oh, one, two, two.",
              "Certo. Três, um, dois, cinco, cinco, cinco, zero, um, dois, dois."),
            L("t2l2-d2-5", "bia", "Yes. Thank you!", "Isso. Obrigada!"),
        ], 1),
]

VOCAB = [
    V("v-pen", "pen", "caneta", "substantivo", "pen", "t2l2-s8"),
    V("v-notebook", "notebook", "caderno", "substantivo", "ˈnoʊtbʊk", "t2l2-s4",
      note="**Falso cognato:** *notebook* é **caderno**. O computador portátil é *laptop*."),
    V("v-laptop", "laptop", "notebook (computador portátil)", "substantivo", "ˈlæptɑːp", "t2l2-s10"),
    V("v-desk", "desk", "mesa de trabalho, escrivaninha", "substantivo", "desk", "t2l2-s9",
      note="Mesa de trabalho ou de estudo. Mesa de jantar é *table*."),
    V("v-chair", "chair", "cadeira", "substantivo", "tʃer", "t2l2-s9", note="Soa \"tchér\"."),
    V("v-door", "door", "porta", "substantivo", "dɔːr", "t2l2-s11"),
    V("v-come-in", "come in", "entrar (no lugar onde está quem fala)", "phrasal verb", "ˌkʌm ˈɪn", "t2l2-s1",
      note="*Come* = vir; *in* = para dentro. *Come in!* é a resposta-padrão para quem bate na porta.", tags=PV),
    V("v-sit-down", "sit down", "sentar-se", "phrasal verb", "ˌsɪt ˈdaʊn", "t2l2-s2",
      note="*Sit* = sentar; *down* = para baixo. Com *please*, é um convite educado.", tags=PV),
    V("v-stand-up", "stand up", "levantar-se, ficar de pé", "phrasal verb", "ˌstænd ˈʌp", "t2l2-s3",
      note="*Stand* = estar de pé; *up* = para cima. Para \"levantar da cama\", o phrasal verb é outro (*get up*, no Tópico 4).", tags=PV),
    V("v-look-at", "look at", "olhar para", "phrasal verb", "ˈlʊk æt", "t2l2-s4",
      note="*Look* = olhar; o que se olha vem depois de *at*: ✗ *Look this.* → ✓ *Look at this.* (Tecnicamente, verbo + preposição; no A1, aprenda como bloco.)", tags=PV),
    V("v-listen-to", "listen to", "escutar, ouvir (com atenção)", "phrasal verb", "ˈlɪsən tuː", "t2l2-s5",
      note="O *t* de *listen* é mudo: \"LÍ-sən\". O que se escuta vem depois de *to*: ✗ *Listen Tom.* → ✓ *Listen to Tom.*", tags=PV),
    V("v-write-down", "write down", "anotar", "phrasal verb", "ˌraɪt ˈdaʊn", "t2l2-s6",
      note="*Write* = escrever (o *w* é mudo: \"ráit\"); *down* = no papel. Anotar algo para não esquecer.", tags=PV),
]

GRAMMAR = [
    G("g-imperativo", "Instruções: o imperativo", 6, [
        T("Para dar uma instrução, use o verbo **sem sujeito**: *Sit down.* / *Listen to Tom.* Para proibir, coloque **Don't** antes: *Don't stand up.*\n\n"
          "O imperativo é igual para \"você\" e \"vocês\"."),
        PAT("Afirmativo", "<verbo>", "<resto>", "please."),
        PAT("Negativo", "Don't", "<verbo>", "<resto>."),
        EX("t2l2-s2"), EX("t2l2-s5"), EX("t2l2-s7"), EX("t2l2-s13"),
        TIP("Com **please** (no início ou no fim), a ordem vira um pedido educado: *Please come in.* / *Sit down here, please.*"),
        T("**Phrasal verbs.** Repare que muitas instruções têm **duas partes**: um verbo + uma partícula (*in*, *down*, *up*, *at*, *to*). Juntas, elas formam um sentido próprio, e por isso entram no vocabulário como um bloco só: *come in*, *sit down*, *stand up*, *look at*, *listen to*, *write down*. Eles vão aparecer em todos os Níveis."),
    ], practice=["e3", "e4", "e5"]),
    G("g-this-that", "This e that", 5, [
        T("**This** aponta para algo **perto** de quem fala (este, esta, isto). **That** aponta para algo **longe** (aquele, aquela, aquilo, e muitas vezes \"esse/isso\")."),
        EX("t2l2-s8"), EX("t2l2-s9"), EX("t2l2-s11"),
        PAT("Perguntar o que é", "What's", "this / that", "?"),
        WARN("O *th* de *this* e *that* é /ð/, com a voz vibrando: \"dhis\", \"dhét\". Não é \"dis\" nem \"zis\"."),
    ], practice=["e7", "e8"]),
    G("g-this-is", "Apresentar alguém: This is…", 3, [
        T("Para apresentar uma pessoa, o inglês usa **This is** (e não *He is* / *She is*): *This is Emma.* Depois, continue com *she* ou *he*."),
        EX("t2l2-s12"),
        CULT("Numa apresentação, a pessoa apresentada costuma responder *Nice to meet you*, e quem ouve responde *Nice to meet you, too*."),
    ], practice=["e9"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "O que significa *notebook* em inglês?", "notebook", ["caderno", "computador portátil", "mesa"], 0,
       "Falso cognato: *notebook* = caderno; computador portátil = *laptop*."),
    MC("e2", "vocabulary", "Alguém bate na porta da sua sala. O que você diz?", "Escolha a resposta.",
       ["Come in!", "Stand up!", "Write down!"], 0),
    FB("e3", "grammar", "Complete: \"Sente-se aqui, por favor.\"", "[[1]] down here, please.", [["Sit"]]),
    FB("e4", "grammar", "Complete: \"Escute o Tom, por favor.\"", "Listen [[1]] Tom, please.", [["to"]],
       "*Listen* sempre pede *to* antes do que se escuta."),
    FB("e5", "grammar", "Complete: \"Não se levante, Emma.\"", "[[1]] stand up, Emma.", [["Don't", "Do not"]]),
    ORD("e6", "Monte a frase: \"Anote o seu e-mail, por favor.\"", sentence="t2l2-s6"),
    MC("e7", "grammar", "A caneta está na sua mão. Como você pergunta o que ela é?", "Escolha a pergunta.",
       ["What's this?", "What's that?", "Who is this?"], 0, "Perto de quem fala → **this**."),
    MC("e8", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Look at this notebook.", "Look this notebook.", "Look to this notebook."], 0,
       "*Look* pede *at* antes do que se olha."),
    MC("e9", "grammar", "Como apresentar a Emma para o Sam?", "Sam, ___ Emma.", ["this is", "she is", "it's"], 0,
       "Para apresentar alguém: *This is…*"),
    LS("e10", "Qual frase você ouviu?", "t2l2-s13", "choose_text",
       ["Don't look at the laptop. Listen to Emma.", "Look at the laptop. Listen to Emma.", "Don't look at the notebook. Listen to Emma."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l2-s9", "choose_translation",
       ["Aquela é a minha mesa, e esta é a sua cadeira.", "Esta é a minha mesa, e aquela é a sua cadeira.", "Aquela é a sua mesa, e esta é a minha cadeira."], 0),
    MC("e12", "vocabulary", "Qual phrasal verb significa \"anotar\"?", "anotar", ["write down", "sit down", "look at"], 0),
    LS("e13", "Escreva a frase que você ouviu.", "t2l2-s1", "dictation", accept=["Please come in."], use=P),
    ORD("e14", "Monte a frase: \"Fique de pé, por favor.\"", sentence="t2l2-s3", distractors=["down"], use=P),
]

LESSON = lesson(
    "basico-t2-l2", TOPIC, "No escritório: objetos e instruções",
    "Objetos do escritório, os primeiros phrasal verbs (come in, sit down, stand up, look at, listen to, write down), o imperativo e this/that.",
    ["Dar e entender instruções com o imperativo", "Proibir com Don't", "Usar os 6 primeiros phrasal verbs como blocos",
     "Apontar coisas com this e that e apresentar alguém com This is…"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
