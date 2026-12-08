from alpha import *

TOPIC = "basico-t1"

SENTENCES = [
    S("t1l1-s1", "Hello, I'm Bia.", "Olá, eu sou a Bia.", highlight=["I'm"]),
    S("t1l1-s2", "Hi, I'm Emma.", "Oi, eu sou a Emma.", highlight=["I'm"]),
    S("t1l1-s3", "I am Bia Martins.", "Eu sou a Bia Martins.", note="Forma cheia (*I am*): mais formal ou com ênfase. Na fala, o normal é *I'm*.", highlight=["I am"]),
    S("t1l1-s4", "You are Tom Wilson.", "Você é o Tom Wilson.", highlight=["You are"]),
    S("t1l1-s5", "You're Tom, and I'm Bia.", "Você é o Tom, e eu sou a Bia.", highlight=["You're", "I'm"]),
    S("t1l1-s6", "Good morning, Tom.", "Bom dia, Tom."),
    S("t1l1-s7", "Nice to meet you, Emma.", "Prazer em conhecer você, Emma.", literal="Bom conhecer você, Emma."),
    S("t1l1-s8", "How are you, Tom?", "Como vai, Tom?"),
    S("t1l1-s9", "I'm fine, thank you.", "Estou bem, obrigada.", note="*I'm* serve para \"eu sou\" e \"eu estou\": o verbo *to be* é os dois."),
    S("t1l1-s10", "Yes, I'm Bia.", "Sim, eu sou a Bia."),
    S("t1l1-s11", "No, I'm Emma.", "Não, eu sou a Emma."),
    S("t1l1-s12", "Goodbye, and thank you.", "Tchau, e obrigada."),
    S("t1l1-s13", "Yes, please. Thank you.", "Sim, por favor. Obrigada."),
]

SITUATIONS = [
    SIT("t1l1-d1", "Primeiro encontro no escritório",
        "Primeiro dia da Bia na empresa em Chicago. Ela encontra a Emma, colega de equipe, no corredor.",
        [
            L("t1l1-d1-1", "emma", "Hi! I'm Emma.", "Oi! Eu sou a Emma."),
            L("t1l1-d1-2", "bia", "Hello, Emma. I'm Bia.", "Olá, Emma. Eu sou a Bia."),
            L("t1l1-d1-3", "emma", "Nice to meet you, Bia.", "Prazer em conhecer você, Bia."),
            L("t1l1-d1-4", "bia", "Nice to meet you, Emma.", "Prazer em conhecer você, Emma."),
            L("t1l1-d1-5", "emma", "How are you?", "Como vai?"),
            L("t1l1-d1-6", "bia", "I'm fine, thank you. And you?", "Estou bem, obrigada. E você?"),
            L("t1l1-d1-7", "emma", "I'm fine.", "Estou bem."),
        ], 2),
    SIT("t1l1-d2", "Bom dia, Tom!",
        "Logo depois, o gerente da equipe passa pela mesa da Bia.",
        [
            L("t1l1-d2-1", "tom", "Good morning! You're Bia?", "Bom dia! Você é a Bia?",
              note="Na fala, uma afirmação com entonação de pergunta (*You're Bia?*) confirma uma informação. A pergunta completa você aprende na lição 4."),
            L("t1l1-d2-2", "bia", "Yes, I'm Bia. Good morning.", "Sim, sou a Bia. Bom dia."),
            L("t1l1-d2-3", "tom", "Hi, Bia. I'm Tom.", "Oi, Bia. Eu sou o Tom."),
            L("t1l1-d2-4", "bia", "Nice to meet you, Tom.", "Prazer em conhecer você, Tom."),
            L("t1l1-d2-5", "tom", "Goodbye, Bia!", "Tchau, Bia!"),
            L("t1l1-d2-6", "bia", "Goodbye!", "Tchau!"),
        ], 1),
]

VOCAB = [
    V("v-hello", "hello", "olá", "interjeição", "heˈloʊ", "t1l1-s1",
      note="Neutro: serve para qualquer pessoa. O *h* é aspirado, como um sopro leve; não é o \"r\" de \"rato\"."),
    V("v-hi", "hi", "oi", "interjeição", "haɪ", "t1l1-s2", note="Informal, mas usado até no trabalho."),
    V("v-good-morning", "good morning", "bom dia", "expressão", "ˌɡʊd ˈmɔːrnɪŋ", "t1l1-s6",
      note="Só para cumprimentar (até o meio-dia). Para se despedir de manhã, use *goodbye*."),
    V("v-goodbye", "goodbye", "tchau; até logo", "interjeição", "ɡʊdˈbaɪ", "t1l1-s12",
      note="Na conversa do dia a dia, muita gente diz só *bye*."),
    V("v-yes", "yes", "sim", "advérbio", "jes", "t1l1-s10"),
    V("v-no", "no", "não", "advérbio", "noʊ", "t1l1-s11", note="Soa \"nou\", com o ditongo /oʊ/."),
    V("v-and", "and", "e", "conjunção", "ænd", "t1l1-s5", note="Na fala rápida, fica fraco: /ənd/ ou só /ən/."),
    V("v-please", "please", "por favor", "advérbio", "pliːz", "t1l1-s13",
      note="O som final é /z/, vibrado: \"plíiz\", não \"plís\"."),
    V("v-thank-you", "thank you", "obrigado; obrigada", "expressão", "ˈθæŋk juː", "t1l1-s9",
      note="Não varia: homens e mulheres dizem *thank you*. O *th* é /θ/: ponta da língua entre os dentes, soprando o ar."),
    V("v-fine", "fine", "bem (de saúde, de ânimo)", "adjetivo", "faɪn", "t1l1-s9"),
    V("v-nice-to-meet-you", "Nice to meet you.", "Prazer em conhecer você.", "expressão", "ˌnaɪs tə ˈmiːt juː", "t1l1-s7",
      note="Só no **primeiro** encontro. Em encontros seguintes, o normal é *How are you?*."),
    V("v-how-are-you", "How are you?", "Como vai?; Tudo bem?", "expressão", "ˌhaʊ ɚ ˈjuː", "t1l1-s8",
      note="O *are* fica fraco: /ɚ/. Resposta mais comum: *I'm fine, thank you.*"),
]

GRAMMAR = [
    G("g-i-am-you-are", "I am e you are: o verbo to be", 6, [
        T("O verbo **to be** é \"ser\" **e** \"estar\" ao mesmo tempo. Nesta lição, só duas pessoas:\n\n"
          "- **I am** = eu sou / eu estou\n"
          "- **You are** = você é / você está (também \"vocês\")\n\n"
          "Na fala, quase sempre se usa a **contração**: o apóstrofo (') ocupa o lugar da letra que saiu."),
        TB(["Forma cheia", "Contração", "Sentido"],
           [["I am", "I'm", "eu sou / eu estou"], ["You are", "You're", "você é / você está"]]),
        PAT("Apresentar-se", "I'm", "<seu nome>"),
        EX("t1l1-s1"), EX("t1l1-s4"),
        WARN("**I** é sempre maiúsculo, até no meio da frase: ✓ *Yes, I'm Bia.* ✗ *yes, i'm Bia.*\n\n"
             "E não junte *I'm* com *is*: ✗ *I'm is Bia.* O *'m* já é o verbo."),
        TIP("**Pronúncia:** *I'm* soa /aɪm/ (\"áim\"), e *you're* soa /jʊr/, quase igual a *your*. A contração é uma sílaba só."),
    ], practice=["e2", "e3", "e4"], variations=[
        VAR("var-to-be", "A mesma estrutura, pessoas diferentes", "Forma", [
            ("I'm", "t1l1-s1"), ("I am", "t1l1-s3"), ("You are", "t1l1-s4"), ("You're / I'm", "t1l1-s5")]),
    ]),
    G("g-cumprimentos", "Cumprimentar, apresentar-se e despedir-se", 5, [
        T("Uma conversa curta em inglês costuma ter quatro momentos:\n\n"
          "1. **Cumprimento:** *Hello.* / *Hi.* / *Good morning.*\n"
          "2. **Nome:** *I'm Bia.*\n"
          "3. **Primeiro encontro:** *Nice to meet you.*\n"
          "4. **Despedida:** *Goodbye.*"),
        EX("t1l1-s6"), EX("t1l1-s7"), EX("t1l1-s12"),
        PAT("Responder a How are you?", "I'm fine,", "thank you.", "And you?"),
        EX("t1l1-s8"), EX("t1l1-s9"),
        CULT("*How are you?* é parte do cumprimento, não uma pergunta sobre a sua vida. A resposta esperada é curta e positiva (*I'm fine, thank you.*), de preferência devolvendo a pergunta: *And you?*"),
    ], practice=["e1", "e9"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Como dizer \"Prazer em conhecer você\" num primeiro encontro?", "Prazer em conhecer você.",
       ["Nice to meet you.", "How are you?", "Goodbye.", "Thank you."], 0,
       "*Nice to meet you* é só para o primeiro encontro. *How are you?* é \"como vai?\"."),
    MC("e2", "grammar", "Complete a apresentação.", "Hi, ___ Bia.",
       ["I'm", "I", "I is"], 0,
       "**I'm** = *I am*. Sem o verbo (✗ *I Bia*) a frase fica incompleta, e *is* não combina com *I*."),
    FB("e3", "grammar", "Complete: \"Estou bem, obrigada.\"", "[[1]] fine, thank you.", [["I'm", "I am"]],
       "*I'm fine* = estou bem. *To be* também é \"estar\"."),
    FB("e4", "grammar", "Complete: \"Você é o Tom.\"", "[[1]] Tom.", [["You're", "You are"]],
       "*You are* / *You're* = você é."),
    ORD("e5", "Monte a frase: \"Prazer em conhecer você, Emma.\"", sentence="t1l1-s7"),
    ORD("e6", "Monte a frase: \"Estou bem, obrigada.\"", sentence="t1l1-s9", distractors=["is"]),
    LS("e7", "Qual frase você ouviu?", "t1l1-s1", "choose_text",
       ["Hello, I'm Bia.", "Hello, I'm Emma.", "Hi, you're Bia."], 0),
    LS("e8", "O que significa a frase que você ouviu?", "t1l1-s8", "choose_translation",
       ["Como vai, Tom?", "Bom dia, Tom.", "Tchau, Tom."], 0),
    MC("e9", "grammar", "Emma pergunta: *How are you?* Qual é a resposta natural?", "How are you?",
       ["I'm fine, thank you. And you?", "I'm Bia.", "Goodbye."], 0,
       "*How are you?* pede uma resposta curta sobre como você está, e o educado é devolver: *And you?*"),
    MC("e10", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Yes, I'm Bia.", "yes, i'm Bia.", "Yes, I'm is Bia."], 0,
       "*I* é sempre maiúsculo, e *I'm* já contém o verbo."),
    LS("e11", "Escreva a frase que você ouviu.", "t1l1-s2", "dictation",
       accept=["Hi, I'm Emma.", "Hi, I am Emma."], use=P),
    MC("e12", "vocabulary", "Você está saindo do escritório às 9h da manhã. Como se despede?", "Escolha a despedida.",
       ["Goodbye!", "Good morning!", "Nice to meet you!"], 0,
       "*Good morning* só cumprimenta. Para ir embora, a qualquer hora: *Goodbye*."),
]

LESSON = lesson(
    "basico-t1-l1", TOPIC, "Hello! Eu sou…",
    "Cumprimentar, dizer o nome e responder a How are you? com I'm e You're.",
    ["Cumprimentar e se despedir em inglês", "Apresentar-se com I'm", "Usar I am / you are e as contrações",
     "Responder a How are you? de forma natural"],
    20, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
