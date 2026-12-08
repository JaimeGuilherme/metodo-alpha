from alpha import *

TOPIC = "pre-intermediario-t1"
# o auxiliar do passado entra aqui; os dois aparecem na Gramática desta lição
LEX = ["did", "didn't"]

SENTENCES = [
    S("t1l4-s1", "Did you wait for the bus?", "Você esperou o ônibus?", highlight=["wait for"],
      note="*Wait for* + pessoa ou coisa: *wait for the bus*, *wait for Bia*. Sem objeto, só *wait*: *Please wait.*"),
    S("t1l4-s2", "I waited for you for an hour!", "Eu esperei você por uma hora!", highlight=["waited for"]),
    S("t1l4-s3", "Did you have a good time?", "Você se divertiu?", literal="Você teve um bom tempo?"),
    S("t1l4-s4", "I didn't watch the news last night.", "Eu não vi o jornal ontem à noite.", highlight=["didn't watch"]),
    S("t1l4-s5", "Bia didn't like the movie.", "A Bia não gostou do filme.", highlight=["didn't like"]),
    S("t1l4-s6", "We didn't stay at home on Saturday.", "Nós não ficamos em casa no sábado.", highlight=["didn't stay"]),
    S("t1l4-s7", "What did you do on the weekend?", "O que você fez no fim de semana?", highlight=["did", "do"]),
    S("t1l4-s8", "Where did you study English?", "Onde você estudou inglês?", highlight=["did", "study"]),
    S("t1l4-s9", "When did Linda move to Chicago?", "Quando a Linda se mudou para Chicago?", highlight=["did", "move"]),
    S("t1l4-s10", "Did you watch the video online?", "Você assistiu ao vídeo on-line?", highlight=["Did", "watch"]),
    S("t1l4-s11", "Emma texted me, but I didn't answer.", "A Emma me mandou mensagem, mas eu não respondi.",
      highlight=["texted", "didn't answer"]),
    S("t1l4-s12", "The internet didn't work yesterday.", "A internet não funcionou ontem.", highlight=["didn't work"]),
    S("t1l4-s13", "We chatted online for an hour.", "Nós conversamos on-line por uma hora.", highlight=["chatted"]),
    S("t1l4-s14", "I check the news on this website every day.", "Eu vejo as notícias neste site todo dia."),
    S("t1l4-s15", "Did Sam call you from Mexico? No, he didn't.", "O Sam te ligou do México? Não, não ligou.",
      highlight=["Did", "didn't"]),
]

SITUATIONS = [
    SIT("t1l4-d1", "Segunda-feira de manhã",
        "Na segunda-feira, o Tom encontra a Bia e quer saber como foi o fim de semana dela.",
        [
            L("t1l4-d1-1", "tom", "Hi, Bia! Did you have a good time on the weekend?", "Oi, Bia! Você se divertiu no fim de semana?"),
            L("t1l4-d1-2", "bia", "Yes, I did, thanks. We stayed in the city.", "Me diverti, sim, obrigada. Nós ficamos na cidade."),
            L("t1l4-d1-3", "tom", "Nice! What did you do?", "Legal! O que vocês fizeram?"),
            L("t1l4-d1-4", "bia", "On Saturday, we walked near the lake. The view was wonderful.", "No sábado, nós caminhamos perto do lago. A vista estava maravilhosa."),
            L("t1l4-d1-5", "tom", "Did you go to the movies on Sunday?", "Vocês foram ao cinema no domingo?"),
            L("t1l4-d1-6", "bia", "No, we didn't. Rafa wanted to stay at home.", "Não, não fomos. O Rafa quis ficar em casa."),
            L("t1l4-d1-7", "tom", "Did you watch the game?", "Vocês assistiram ao jogo?"),
            L("t1l4-d1-8", "bia", "No! The internet didn't work on Sunday.", "Não! A internet não funcionou no domingo."),
            L("t1l4-d1-9", "tom", "Oh no! What did you do?", "Ah, não! E o que vocês fizeram?"),
            L("t1l4-d1-10", "bia", "We played games and talked. It was nice!", "Nós jogamos e conversamos. Foi legal!"),
        ], 2),
    SIT("t1l4-d2", "A mensagem sem resposta",
        "Na academia, a Emma pergunta ao Rafa sobre uma mensagem que mandou na noite anterior.",
        [
            L("t1l4-d2-1", "emma", "Rafa, did you get my text?", "Rafa, você recebeu a minha mensagem?"),
            L("t1l4-d2-2", "rafa", "Your text? When did you send it?", "A sua mensagem? Quando você mandou?"),
            L("t1l4-d2-3", "emma", "Last night. I waited for your answer for a long time!", "Ontem à noite. Eu esperei a sua resposta por muito tempo!"),
            L("t1l4-d2-4", "rafa", "Sorry! I didn't check my phone. I was here at the gym.", "Desculpa! Eu não olhei o celular. Eu estava aqui na academia.",
              note="O Rafa quase disse *I didn't checked* (✗). Depois de *didn't*, o verbo volta para a forma base: *I didn't check*."),
            L("t1l4-d2-5", "emma", "No problem. Did you see the video?", "Sem problema. Você viu o vídeo?"),
            L("t1l4-d2-6", "rafa", "What video?", "Que vídeo?"),
            L("t1l4-d2-7", "emma", "The video on the gym's website. You're in it!", "O vídeo no site da academia. Você está nele!"),
            L("t1l4-d2-8", "rafa", "Really? I didn't know! Can you text it to me?", "Sério? Eu não sabia! Você pode me mandar por mensagem?"),
            L("t1l4-d2-9", "emma", "Sure. Check your phone!", "Claro. Olha o seu celular!"),
        ], 2),
]

VOCAB = [
    V("v2-wait-for", "wait for", "esperar (por alguém ou algo)", "phrasal verb", "ˈweɪt fɔːr", "t1l4-s1",
      note="Item 21 da trilha. Com objeto, sempre *wait for*: ✗ *wait the bus* → ✓ *wait for the bus*. Passado regular: *waited for*.",
      tags=["phrasal-verb"]),
    V("v2-a-long-time", "a long time", "muito tempo", "expressão", "ə ˌlɔːŋ ˈtaɪm", "t1l4-d2-3",
      note="*For a long time* = por muito tempo. ✗ *much time* soa estranho na afirmativa."),
    V("v2-hour", "hour", "hora (60 minutos)", "substantivo", "ˈaʊər", "t1l4-s2",
      note="O *h* é mudo: *an hour* /ən ˈaʊər/, com *an*. Para \"que horas são\", use *time*."),
    V("v2-news", "news", "notícias; jornal (na TV)", "substantivo (incontável)", "nuːz", "t1l4-s4",
      note="Parece plural, mas é singular: *The news is good.* *Watch the news* = ver o jornal."),
    V("v2-online", "online", "on-line, na internet", "adjetivo / advérbio", "ˌɑːnˈlaɪn", "t1l4-s10"),
    V("v2-internet", "internet", "internet", "substantivo", "ˈɪntərnet", "t1l4-s12",
      note="Sempre com *the*: *the internet*. *On the internet* = na internet."),
    V("v2-video", "video", "vídeo", "substantivo", "ˈvɪdioʊ", "t1l4-s10",
      note="Tônica no começo: \"VÍ-di-ou\"."),
    V("v2-website", "website", "site", "substantivo", "ˈwebsaɪt", "t1l4-s14",
      note="*On a website* = num site. Em inglês, *site* sozinho é mais \"terreno, local\"."),
    V("v2-chat", "chat", "conversar, bater papo", "verbo / substantivo", "tʃæt", "t1l4-s13",
      note="Passado *chatted*: dobra o *t*. *Chat online* = conversar pela internet."),
    V("v2-text", "text", "mandar mensagem (de celular); mensagem", "verbo / substantivo", "tekst", "t1l4-s11",
      note="*Text me!* = me manda mensagem. Passado *texted* /ˈtekstɪd/."),
    V("v2-did-you-have-a-good-time", "Did you have a good time?", "Você se divertiu? / Foi bom?", "expressão",
      "dɪd ju ˈhæv ə ˌɡʊd ˈtaɪm", "t1l4-s3",
      note="Pergunta-padrão depois de festa, viagem ou fim de semana. Resposta: *Yes, I did, thanks!*"),
]

GRAMMAR = [
    G("g-didnt", "A negativa: didn't + verbo na base", 5, [
        T("Para negar no past simple, use **didn't** (*did not*) antes do verbo. O verbo **volta para a forma base**, sem -ed, "
          "porque o passado já está no *didn't*. Vale para todas as pessoas."),
        PAT("Negativa", "<sujeito>", "didn't", "<verbo na base>", "<resto>"),
        TB(["Afirmativa", "Negativa"],
           [["I watched the news.", "I didn't watch the news."], ["Bia liked the movie.", "Bia didn't like the movie."],
            ["The internet worked.", "The internet didn't work."]]),
        EX("t1l4-s4"), EX("t1l4-s5"), EX("t1l4-s12"),
        WARN("✗ *I didn't watched the news.* → ✓ *I didn't watch the news.* (o passado fica só no *didn't*)\n\n"
             "✗ *I not watched.* → ✓ *I didn't watch.*"),
    ], practice=["e1", "e2"]),
    G("g-did-perguntas", "Perguntas: Did you…? e as respostas curtas", 5, [
        T("Para perguntar, **did** vai para o começo, e o verbo também fica **na base**. "
          "As respostas curtas usam *did / didn't*, sem repetir o verbo."),
        PAT("Pergunta", "Did", "<sujeito>", "<verbo na base>", "<resto>?"),
        TB(["Pergunta", "Sim", "Não"],
           [["Did you wait for the bus?", "Yes, I did.", "No, I didn't."], ["Did Sam call you?", "Yes, he did.", "No, he didn't."]]),
        EX("t1l4-s1"), EX("t1l4-s10"), EX("t1l4-s15"),
        TIP("Para responder *Did you have a good time?*, não diga só *Yes*: *Yes, I did, thanks!* soa natural e educado.\n\n"
            "Na fala rápida, *did you* se junta: /ˈdɪdʒə/, algo como \"díja\"."),
        WARN("✗ *Did you waited?* → ✓ *Did you wait?* (vale também para os irregulares do T2: ✗ *Did you went?* → ✓ *Did you go?*)\n\n"
             "✗ *You liked the movie?* (sem *did*) → ✓ *Did you like the movie?*\n\n"
             "✗ *Yes, I waited.* como resposta curta → ✓ *Yes, I did.*"),
    ], practice=["e3", "e4", "e7"]),
    G("g-wh-did", "What, Where, When + did", 5, [
        T("Com palavra interrogativa, a ordem é **palavra + did + sujeito + verbo na base**. "
          "Em *What did you do?*, o *did* é o auxiliar e o *do* é o verbo principal (fazer): os dois aparecem."),
        PAT("Wh-", "<What / Where / When>", "did", "<sujeito>", "<verbo na base>?"),
        EX("t1l4-s7"), EX("t1l4-s8"), EX("t1l4-s9"),
        WARN("✗ *What you did on the weekend?* → ✓ *What did you do on the weekend?*\n\n"
             "✗ *When Linda moved to Chicago?* → ✓ *When did Linda move to Chicago?*"),
        CULT("Na segunda-feira, *What did you do on the weekend?* é a pergunta mais comum no trabalho. "
             "Uma resposta curta com um detalhe resolve: *We stayed in the city. We walked near the lake.*"),
    ], practice=["e5", "e6", "e8"]),
]

EXERCISES = [
    FB("e1", "grammar", "Complete a negativa.", "I [[1]] watch the news last night.", [["didn't", "did not"]],
       "Negativa do passado: **didn't** + verbo na base."),
    MC("e2", "grammar", "Complete a frase.", "Bia didn't ___ the movie.", ["like", "liked", "likes"], 0,
       "Depois de *didn't*, o verbo fica na base: **like**."),
    MC("e3", "grammar", "Escolha a resposta curta.", "Did you have a good time? Yes, I ___.", ["did", "had", "was"], 0,
       "A resposta curta repete o auxiliar: *Yes, I **did***."),
    FB("e4", "grammar", "Complete a pergunta sobre o ônibus.", "[[1]] you wait for the bus?", [["Did"]],
       "Pergunta no passado: **Did** + sujeito + verbo na base."),
    MC("e5", "grammar", "Complete a pergunta.", "What ___ you do on the weekend?", ["did", "do", "were"], 0,
       "Falando do fim de semana que passou: **did** é o auxiliar, *do* é o verbo."),
    MC("e6", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.",
       ["When did Linda move to Chicago?", "When did Linda moved to Chicago?", "When Linda moved to Chicago?"], 0,
       "Wh- + **did** + sujeito + verbo na **base**."),
    MC("e7", "vocabulary", "O que significa *wait for*?", "I waited for you for an hour!",
       ["esperar (por alguém ou algo)", "pedir alguma coisa", "olhar para alguém"], 0,
       "*Wait for* = esperar por. Com objeto, o *for* é obrigatório."),
    ORD("e8", "Monte a pergunta: \"O que você fez no fim de semana?\"", sentence="t1l4-s7", distractors=["does"]),
    LS("e9", "Qual frase você ouviu?", "t1l4-s12", "choose_text",
       ["The internet didn't work yesterday.", "The internet doesn't work today.", "The internet worked yesterday."], 0),
    MC("e10", "vocabulary", "O que a Emma fez?", "Emma texted me, but I didn't answer.",
       ["mandou uma mensagem de celular", "escreveu um livro", "ligou para a minha casa"], 0,
       "*Text* = mandar mensagem pelo celular."),
    LS("e11", "O que significa a frase que você ouviu?", "t1l4-s13", "choose_translation",
       ["Nós conversamos on-line por uma hora.", "Nós esperamos on-line por uma hora.", "Nós conversamos ao telefone por uma hora."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t1l4-s3", "dictation", accept=["Did you have a good time?"], use=P),
]

LESSON = lesson(
    "pre-intermediario-t1-l4", TOPIC, "Você ligou? Não, não liguei",
    "Negativas e perguntas no past simple com did/didn't, as respostas curtas e as perguntas com What, Where e When.",
    ["Negar ações no passado com didn't + verbo na base", "Perguntar com Did you…? e responder Yes, I did / No, I didn't",
     "Perguntar What did you do?, Where did…? e When did…?"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
