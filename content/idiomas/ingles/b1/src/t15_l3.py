from alpha import *

TOPIC = "intermediario-t15"
LEX = ["thirtieth"]

EMAIL = [
    ("t15l3-d1-1", "Dear Carmen, thank you so much for your message!",
     "Querida Carmen, muito obrigada pela sua mensagem!", None),
    ("t15l3-d1-2", "I'm sorry I haven't written for a few weeks. Work has been busy, but things are calmer now.",
     "Desculpa não ter escrito por algumas semanas. O trabalho andou corrido, mas agora as coisas estão mais calmas.", None),
    ("t15l3-d1-3", "First of all, I loved the photos of your new kitchen. It looks amazing!",
     "Antes de tudo, adorei as fotos da sua cozinha nova. Está incrível!", None),
    ("t15l3-d1-4", "Nowadays, Rafa cooks almost every day, so he wants all your recipes.",
     "Hoje em dia, o Rafa cozinha quase todo dia, então ele quer todas as suas receitas.", None),
    ("t15l3-d1-5", "By the way, we're having a party for his thirtieth birthday on December twelfth.",
     "A propósito, vamos fazer uma festa de trinta anos para ele no dia doze de dezembro.", None),
    ("t15l3-d1-6", "In the meantime, I'm going to rest and read a lot.",
     "Enquanto isso, vou descansar e ler bastante.", None),
    ("t15l3-d1-7", "I'd love to catch up with you on a video call soon. Take care, Bia.",
     "Eu adoraria colocar o papo em dia com você numa chamada de vídeo em breve. Um abraço, Bia.", None),
]
PASSAGE_EMAIL = " ".join(t for _, t, _, _ in EMAIL)

SENTENCES = [
    S("t15l3-s1", "Let's catch up over coffee next week.", "Vamos colocar o papo em dia tomando um café semana que vem.", highlight=["catch up"]),
    S("t15l3-s2", "I need to catch up with my emails.", "Preciso colocar os meus e-mails em dia.", highlight=["catch up with"]),
    S("t15l3-s3", "First of all, thank you for your help.", "Antes de tudo, obrigado pela sua ajuda.", highlight=["First of all"]),
    S("t15l3-s4", "Nowadays, many people work from home.", "Hoje em dia, muita gente trabalha de casa.", highlight=["Nowadays"]),
    S("t15l3-s5", "In the meantime, I'll read your notes.", "Enquanto isso, vou ler as suas anotações.", highlight=["In the meantime"]),
    S("t15l3-s6", "In conclusion, practice is the most important thing.", "Concluindo, a prática é a coisa mais importante.", highlight=["In conclusion"]),
    S("t15l3-s7", "To sum up, home and abroad both have advantages.", "Resumindo, estudar em casa e fora têm vantagens.", highlight=["To sum up"]),
    S("t15l3-s8", "All in all, it was a good experience.", "No fim das contas, foi uma boa experiência.", highlight=["All in all"]),
    S("t15l3-s9", "Always proofread your text before you send it.", "Sempre revise o seu texto antes de enviar."),
    S("t15l3-s10", "On the whole, your email is very good.", "De modo geral, o seu e-mail está muito bom.", highlight=["On the whole"]),
    S("t15l3-s11", "Answer all three points in the email.", "Responda os três pontos do e-mail.", tts="Answer all three points in the email."),
    S("t15l3-s12", "Write about one hundred words.", "Escreva cerca de cem palavras."),
    S("t15l3-s13", "Start a new paragraph for each idea.", "Comece um parágrafo novo para cada ideia."),
    S("t15l3-s14", "Use linking words like however and although.", "Use conectores como however e although."),
    S("t15l3-s15", "The story has to start with the words they give you.", "A história tem que começar com as palavras que eles dão."),
    S("t15l3-s16", "I'm sorry I haven't written for a few weeks.", "Desculpa não ter escrito por algumas semanas."),
]

SITUATIONS = [
    SIT("t15l3-d1", "O e-mail da Bia para a Carmen",
        "Quinta-feira, 7 de dezembro. A Bia responde a uma mensagem da Carmen, a mãe do Sam. Ouça e leia.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in EMAIL], 4),
    SIT("t15l3-d2", "Revisando o texto",
        "No mesmo dia. A Bia pede para a Emma revisar o e-mail antes de enviar.",
        [
            L("t15l3-d2-1", "bia", "Emma, can you proofread my email? I want to practice for the Writing part of the exam.", "Emma, você pode revisar o meu e-mail? Quero treinar para a parte de Writing da prova."),
            L("t15l3-d2-2", "emma", "Sure. On the whole, your email is very good. Did you answer all three points?", "Claro. De modo geral, o seu e-mail está muito bom. Você respondeu os três pontos?", tts="Sure. On the whole, your email is very good. Did you answer all three points?"),
            L("t15l3-d2-3", "bia", "Yes: the photos, Rafa's cooking and the party. And it's about one hundred words.", "Sim: as fotos, a culinária do Rafa e a festa. E tem cerca de cem palavras."),
            L("t15l3-d2-4", "emma", "Great. You used linking words too: first of all, by the way, in the meantime. That's what the examiners want.", "Ótimo. Você usou conectores também: first of all, by the way, in the meantime. É isso que os examinadores querem."),
            L("t15l3-d2-5", "bia", "And for the story, it has to start with the words they give you, right?", "E na história, ela tem que começar com as palavras que eles dão, né?"),
            L("t15l3-d2-6", "emma", "Right. And for the article, finish with \"In conclusion\" or \"All in all\". Now send it! Then let's catch up over coffee.", "Isso. E no artigo, termine com \"In conclusion\" ou \"All in all\". Agora envia! Depois vamos colocar o papo em dia tomando um café."),
        ], 3),
]

VOCAB = [
    V("v3-catch-up", "catch up (with)", "colocar em dia; alcançar", "phrasal verb", "ˌkætʃ ˈʌp wɪð", "t15l3-s2",
      note="*catch up with someone* = colocar o papo em dia; *catch up with my emails* = pôr em dia.", tags=["phrasal-verb"]),
    V("v3-first-of-all", "first of all", "antes de tudo, em primeiro lugar", "expressão", "ˈfɝːst əv ɔːl", "t15l3-s3"),
    V("v3-nowadays", "nowadays", "hoje em dia", "advérbio", "ˈnaʊədeɪz", "t15l3-s4"),
    V("v3-in-the-meantime", "in the meantime", "enquanto isso", "expressão", "ɪn ðə ˈmiːntaɪm", "t15l3-s5"),
    V("v3-in-conclusion", "in conclusion", "concluindo, em conclusão", "expressão", "ɪn kənˈkluːʒən", "t15l3-s6"),
    V("v3-to-sum-up", "to sum up", "resumindo", "expressão", "tə ˌsʌm ˈʌp", "t15l3-s7"),
    V("v3-all-in-all", "all in all", "no fim das contas, no geral", "expressão", "ˌɔːl ɪn ˈɔːl", "t15l3-s8"),
    V("v3-proofread", "proofread", "revisar (um texto)", "verbo", "ˈpruːfriːd", "t15l3-s9"),
    V("v3-on-the-whole", "on the whole", "de modo geral", "expressão", "ɑːn ðə ˈhoʊl", "t15l3-s10"),
    V("v3-examiner", "examiner", "examinador", "substantivo", "ɪɡˈzæmɪnɚ", "t15l3-d2-4"),
]

GRAMMAR = [
    G("g-modelo-email", "Modelo de Writing, Parte 1: o e-mail (~100 palavras)", 9, [
        T("Na Parte 1 de Writing do B1 Preliminary, você responde a um e-mail com **três ou quatro pontos** marcados. O e-mail da Bia é o modelo (cerca de 100 palavras):\n\n"
          "> *Dear Carmen, thank you so much for your message! I'm sorry I haven't written for a few weeks. Work has been busy, but things are calmer now. First of all, I loved the photos of your new kitchen. It looks amazing! "
          "Nowadays, Rafa cooks almost every day, so he wants all your recipes. By the way, we're having a party for his thirtieth birthday on December twelfth. In the meantime, I'm going to rest and read a lot. "
          "I'd love to catch up with you on a video call soon. Take care, Bia.*"),
        T("**Checklist do e-mail:** (1) cumprimento e agradecimento; (2) responda **todos** os pontos; (3) um parágrafo por ideia; (4) conectores (*first of all, by the way, in the meantime*); (5) números por extenso quando for natural (*thirtieth* = trigésimo, *his thirtieth birthday*); (6) um tempo do B1 além do presente (*present perfect, going to*); (7) despedida (*Take care / Best wishes*); (8) cerca de 100 palavras."),
        EX("t15l3-s16"), EX("t15l3-s3"), EX("t15l3-s5"), EX("t15l3-s11"),
        WARN("✗ *Dear Carmen, how are you? I'm fine.* e mais nada → responda os pontos do e-mail dela.\n\n✗ Esquecer um ponto custa nota, mesmo com inglês perfeito.\n\n✗ *I'm sorry I don't write for a few weeks.* → ✓ *I'm sorry I haven't written for a few weeks.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-modelo-artigo", "Modelo de Writing, Parte 2: o artigo (~100 palavras)", 7, [
        T("Na Parte 2, você escolhe **artigo** ou **história**. A história começa com a frase dada (modelo no T13-l6). Modelo de artigo, tema *Is it better to learn a language at home or abroad?*:\n\n"
          "> *Nowadays, many people think you need to live abroad to learn a language. I don't agree. Of course, living abroad helps. You hear the language every day, and you have to use it. "
          "However, it's expensive, and not everybody can leave their job. In my opinion, the most important thing is practice. If you study a little every day, listen to music and talk to people online, you can learn a lot at home. "
          "All in all, abroad is great, but home works too.*"),
        T("**Checklist do artigo:** (1) abra com o tema (*Nowadays,…*); (2) dê a sua opinião; (3) mostre o outro lado (*However,…*); (4) um exemplo; (5) feche com *In conclusion / To sum up / All in all*; (6) revise (*proofread*) antes de entregar."),
        EX("t15l3-s4"), EX("t15l3-s6"), EX("t15l3-s7"), EX("t15l3-s8"), EX("t15l3-s9"), EX("t15l3-s1"),
        CULT("Os examinadores do B1 Preliminary avaliam quatro coisas no Writing: se você cumpriu a tarefa, como organizou o texto, a variedade do vocabulário e a gramática. Um texto curto e completo vale mais que um longo que esquece um ponto."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o e-mail da Bia e responda.", "Why does Bia say sorry?",
       ["She hasn't written for a few weeks.", "She forgot Carmen's birthday.", "She can't go to Mexico."], 0, passage=PASSAGE_EMAIL,
       expl="*I'm sorry I haven't written for a few weeks.*"),
    MC("e2", "reading", "Leia o e-mail da Bia e responda.", "Why does Rafa want Carmen's recipes?",
       ["He cooks almost every day now.", "He wants to open a restaurant.", "He's cooking for the party."], 0, passage=PASSAGE_EMAIL,
       expl="*Nowadays, Rafa cooks almost every day, so he wants all your recipes.*"),
    MC("e3", "reading", "Leia o e-mail da Bia e responda.", "What does Bia want to do soon?",
       ["Talk to Carmen on a video call.", "Visit Carmen's new kitchen.", "Send Carmen some photos."], 0, passage=PASSAGE_EMAIL,
       expl="*I'd love to catch up with you on a video call soon.*"),
    MC("e4", "grammar", "Qual conector fecha um artigo?", "___, practice is the most important thing.", ["In conclusion", "First of all", "In the meantime"], 0, "Para fechar: *In conclusion*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I'm sorry I haven't written for a few weeks.", "I'm sorry I don't write for a few weeks.", "I'm sorry I didn't wrote for a few weeks."], 0, "Período até agora: *present perfect*."),
    MC("e6", "vocabulary", "O que significa *catch up with* nesta frase?", "I need to catch up with my emails.", ["colocar em dia", "apagar", "esquecer"], 0, "*Catch up with* = pôr em dia."),
    MC("e7", "vocabulary", "O que significa *nowadays*?", "Nowadays, many people work from home.", ["hoje em dia", "às vezes", "antigamente"], 0, "*Nowadays* = hoje em dia."),
    FB("e8", "vocabulary", "Complete: \"Sempre revise o seu texto antes de enviar.\"", "Always [[1]] your text before you send it.", [["proofread"]], "*Proofread* = revisar."),
    ORD("e9", "Monte a frase: \"Vamos colocar o papo em dia tomando um café semana que vem.\"", sentence="t15l3-s1", distractors=["with"]),
    LS("e10", "Qual frase você ouviu?", "t15l3-s7", "choose_text",
       ["To sum up, home and abroad both have advantages.", "To sum up, home is better than abroad.", "First of all, home and abroad both have advantages."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t15l3-s13", "choose_translation",
       ["Comece um parágrafo novo para cada ideia.", "Escreva uma ideia em cada frase.", "Comece com a sua melhor ideia."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t15l3-s12", "dictation", accept=["Write about one hundred words.", "Write about 100 words."], use=P),
]

LESSON = lesson(
    "intermediario-t15-l3", TOPIC, "Modelos de Writing",
    "Modelos de Writing do B1 Preliminary: o e-mail da Parte 1 e o artigo da Parte 2, cada um com cerca de 100 palavras e checklist, conectores de texto e o phrasal verb catch up (with).",
    ["Responder a um e-mail cobrindo todos os pontos", "Escrever um artigo de opinião de cerca de 100 palavras",
     "Organizar o texto com conectores de abertura e conclusão", "Usar catch up (with)"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
