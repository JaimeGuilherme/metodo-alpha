from alpha import *

TOPIC = "basico-t4"

SENTENCES = [
    S("t4l3-s1", "I don't watch TV in the morning.", "Eu não assisto TV de manhã.", highlight=["don't"]),
    S("t4l3-s2", "We don't eat breakfast at home.", "Nós não tomamos café da manhã em casa.", highlight=["don't"]),
    S("t4l3-s3", "Do you study English?", "Você estuda inglês?", highlight=["Do you"]),
    S("t4l3-s4", "Yes, I do.", "Sim, estudo.", note="Resposta curta: *Yes, I do.* / *No, I don't.* Não se repete o verbo."),
    S("t4l3-s5", "Do they speak Portuguese? No, they don't.", "Eles falam português? Não, não falam."),
    S("t4l3-s6", "What time do you go to bed?", "A que horas você vai dormir?", highlight=["What time do you"]),
    S("t4l3-s7", "I go to bed at eleven.", "Eu vou dormir às onze."),
    S("t4l3-s8", "Where do you live?", "Onde você mora?", highlight=["Where do you"]),
    S("t4l3-s9", "I read a lot.", "Eu leio muito."),
    S("t4l3-s10", "I don't sleep a lot.", "Eu não durmo muito."),
    S("t4l3-s11", "Do you do your homework at night?", "Você faz a lição de casa à noite?",
      note="Aqui há dois *do*: o primeiro só forma a pergunta; o segundo é o verbo \"fazer\"."),
    S("t4l3-s12", "They listen to music at home.", "Eles escutam música em casa."),
    S("t4l3-s13", "I study English, and I don't study Spanish.", "Eu estudo inglês e não estudo espanhol."),
    S("t4l3-s14", "Do you eat at home? No, I don't.", "Você come em casa? Não, não como."),
]

SITUATIONS = [
    SIT("t4l3-d1", "Você estuda inglês?",
        "No café, o Sam conversa com a Bia sobre a rotina dela.",
        [
            L("t4l3-d1-1", "sam", "Bia, do you study English?", "Bia, você estuda inglês?"),
            L("t4l3-d1-2", "bia", "Yes, I do. I study English at night.", "Sim, estudo. Estudo inglês à noite."),
            L("t4l3-d1-3", "sam", "Do you watch TV in English?", "Você assiste TV em inglês?"),
            L("t4l3-d1-4", "bia", "No, I don't. I don't watch TV. I read a lot.", "Não. Eu não assisto TV. Eu leio muito."),
            L("t4l3-d1-5", "sam", "What time do you go to bed?", "A que horas você vai dormir?"),
            L("t4l3-d1-6", "bia", "I go to bed at eleven. I don't sleep a lot!", "Vou dormir às onze. Não durmo muito!"),
            L("t4l3-d1-7", "sam", "I study at night, too. I do my homework at the café.", "Eu também estudo à noite. Faço a lição de casa no café."),
        ], 2),
    SIT("t4l3-d2", "Onde vocês moram?",
        "O Rafa liga do Brasil. Ele quer saber como vivem os amigos americanos da Bia.",
        [
            L("t4l3-d2-1", "rafa", "Bia, where do Emma and Tom live?", "Bia, onde a Emma e o Tom moram?"),
            L("t4l3-d2-2", "bia", "They live in Chicago, near the office.", "Eles moram em Chicago, perto do escritório."),
            L("t4l3-d2-3", "rafa", "Do they speak Portuguese?", "Eles falam português?",
              note="O Rafa quase disse *They speak Portuguese?*, sem o *do*. Em inglês, a pergunta precisa do *do*."),
            L("t4l3-d2-4", "bia", "No, they don't. We speak English.", "Não, não falam. Nós falamos inglês."),
        ], 1),
]

VOCAB = [
    V("v-watch-tv", "watch TV", "assistir TV", "expressão", "ˌwɑːtʃ ˌtiːˈviː", "t4l3-s1",
      note="*Watch* = assistir, olhar com atenção (algo que se mexe). O substantivo *watch* (relógio) é do T2."),
    V("v-read", "read", "ler", "verbo", "riːd", "t4l3-s9", note="\"riid\", com \"i\" longo."),
    V("v-study", "study", "estudar", "verbo", "ˈstʌdi", "t4l3-s3", note="Começa direto no *s*: \"STÂ-di\", não \"istâdi\"."),
    V("v-eat", "eat", "comer", "verbo", "iːt", "t4l3-s14", note="\"iit\", longo. *Breakfast* também combina com *eat*: *eat breakfast*."),
    V("v-sleep", "sleep", "dormir", "verbo", "sliːp", "t4l3-s10", note="Dormir. \"Ir dormir\" é *go to bed*."),
    V("v-go-to-bed", "go to bed", "ir dormir, ir para a cama", "expressão", "ˌɡoʊ tə ˈbed", "t4l3-s7", note="Sem artigo: ✗ *go to the bed*."),
    V("v-music", "music", "música", "substantivo", "ˈmjuːzɪk", "t4l3-s12", note="\"MIÚ-zik\". *Listen to music* (o *to* do T2)."),
    V("v-english", "English", "inglês (a língua)", "substantivo", "ˈɪŋɡlɪʃ", "t4l3-s3", note="Línguas têm maiúscula: *English*, *Portuguese*."),
    V("v-portuguese", "Portuguese", "português (a língua)", "substantivo", "ˌpɔːrtʃəˈɡiːz", "t4l3-d2-3",
      note="Também é a nacionalidade portuguesa. Sílaba forte no fim: \"pór-tchə-GUIIZ\"."),
    V("v-speak", "speak", "falar (uma língua)", "verbo", "spiːk", "t4l3-s5",
      note="Para línguas: *speak English*. Começa direto no *s*: \"spiik\", não \"ispiik\"."),
    V("v-homework", "homework", "lição de casa, dever de casa", "substantivo", "ˈhoʊmwɝːk", "t4l3-s11",
      note="Incontável: *my homework*, ✗ *homeworks*. O verbo é *do*: *do my homework*."),
    V("v-a-lot", "a lot", "muito", "expressão", "ə ˈlɑːt", "t4l3-s9", note="No fim da frase: *I read a lot.*"),
]

GRAMMAR = [
    G("g-dont", "Negativa: don't", 5, [
        T("No present simple, a negativa usa **don't** (= *do not*) antes do verbo. O verbo continua na forma básica."),
        PAT("Negativa", "I / You / We / They", "don't", "<verbo>", "<resto>."),
        EX("t4l3-s1"), EX("t4l3-s2"), EX("t4l3-s10"), EX("t4l3-s13"),
        WARN("O \"não\" do português não vai direto antes do verbo:\n\n- ✗ *I no study Spanish.* → ✓ *I **don't** study Spanish.*\n- ✗ *I not watch TV.* → ✓ *I **don't** watch TV.*"),
    ], practice=["e1", "e2"]),
    G("g-do-you", "Perguntas: Do you…? e respostas curtas", 6, [
        T("Para perguntar, coloque **Do** antes do sujeito. A resposta curta repete só o *do*: **Yes, I do.** / **No, I don't.**"),
        PAT("Pergunta", "Do", "you / we / they", "<verbo>", "<resto>?"),
        EX("t4l3-s3"), EX("t4l3-s4"), EX("t4l3-s5"), EX("t4l3-s14"),
        T("Com palavra de pergunta, ela vem antes do *do*: **What time** do you…? **Where** do you…?"),
        EX("t4l3-s6"), EX("t4l3-s8"),
        WARN("- ✗ *You study English?* → ✓ ***Do** you study English?* (sem o *do*, só funciona como confirmação, com entonação).\n"
             "- ✗ *Yes, I study.* → ✓ *Yes, I do.*\n- ✗ *Where you live?* → ✓ *Where **do** you live?*"),
        TIP("**Pronúncia:** na fala rápida, *do you* encolhe para /dʊjə/ (\"dju\"): *Do you study?* = \"djə STÂ-di?\"."),
    ], practice=["e3", "e4", "e5", "e6"]),
]

EXERCISES = [
    FB("e1", "grammar", "Complete: \"Eu não assisto TV de manhã.\"", "I [[1]] watch TV in the morning.", [["don't", "do not"]]),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I don't study Spanish.", "I no study Spanish.", "I not study Spanish."], 0),
    MC("e3", "grammar", "Complete a pergunta.", "___ you study English?", ["Do", "Are", "Is"], 0, "Pergunta com verbo de ação → **Do**."),
    MC("e4", "grammar", "Alguém pergunta: *Do you read a lot?* Você lê. Responda.", "Do you read a lot?", ["Yes, I do.", "Yes, I read.", "Yes, I am."], 0),
    FB("e5", "grammar", "Complete: \"Onde você mora?\"", "Where [[1]] you live?", [["do"]]),
    ORD("e6", "Monte a pergunta: \"A que horas você vai dormir?\"", sentence="t4l3-s6"),
    MC("e7", "vocabulary", "O que significa *go to bed*?", "I go to bed at eleven.", ["ir dormir", "acordar", "arrumar a cama"], 0),
    LS("e8", "Qual frase você ouviu?", "t4l3-s12", "choose_text",
       ["They listen to music at home.", "They don't listen to music at home.", "They listen to music at work."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t4l3-s2", "choose_translation",
       ["Nós não tomamos café da manhã em casa.", "Nós tomamos café da manhã em casa.", "Nós não jantamos em casa."], 0),
    MC("e10", "vocabulary", "Como se diz \"lição de casa\"?", "lição de casa", ["homework", "housework", "home job"], 0),
    LS("e11", "Escreva a pergunta que você ouviu.", "t4l3-s3", "dictation", accept=["Do you study English?"]),
    MC("e12", "grammar", "Alguém pergunta: *Do they speak Portuguese?* Eles não falam. Responda.", "Do they speak Portuguese?",
       ["No, they don't.", "No, they aren't.", "No, they not."], 0),
    ORD("e13", "Monte a frase: \"Eu leio muito.\"", sentence="t4l3-s9", use=P),
]

LESSON = lesson(
    "basico-t4-l3", TOPIC, "Do you…? I don't…",
    "A negativa com don't, as perguntas com Do you…? e as respostas curtas Yes, I do / No, I don't.",
    ["Negar com don't", "Perguntar com Do you…? e com What time / Where do you…?", "Responder com Yes, I do / No, I don't"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
