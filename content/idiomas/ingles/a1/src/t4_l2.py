from alpha import *

TOPIC = "basico-t4"
PV = ["phrasal-verb"]

SENTENCES = [
    S("t4l2-s1", "I wake up at seven.", "Eu acordo às sete.", highlight=["wake up"]),
    S("t4l2-s2", "I get up at seven thirty.", "Eu me levanto às sete e meia.", highlight=["get up"]),
    S("t4l2-s3", "I take a shower in the morning.", "Eu tomo banho de manhã.", highlight=["take a shower"]),
    S("t4l2-s4", "We have breakfast at eight.", "Nós tomamos café da manhã às oito.", highlight=["have breakfast"]),
    S("t4l2-s5", "I go to work by bus.", "Eu vou para o trabalho de ônibus.", highlight=["go to work"]),
    S("t4l2-s6", "You work in an office.", "Você trabalha num escritório."),
    S("t4l2-s7", "We live in Chicago.", "Nós moramos em Chicago."),
    S("t4l2-s8", "They start work at nine.", "Eles começam a trabalhar às nove."),
    S("t4l2-s9", "We finish work at five.", "Nós terminamos o trabalho às cinco."),
    S("t4l2-s10", "I go home at six.", "Eu vou para casa às seis.", highlight=["go home"]),
    S("t4l2-s11", "You get up early.", "Você se levanta cedo."),
    S("t4l2-s12", "They go home late.", "Eles vão para casa tarde."),
    S("t4l2-s13", "I wake up early, and I get up late.", "Eu acordo cedo e me levanto tarde."),
    S("t4l2-s14", "We live in an apartment, and they live in a house.", "Nós moramos num apartamento, e eles moram numa casa."),
]

SITUATIONS = [
    SIT("t4l2-d1", "A manhã da Bia",
        "Texto narrado: a Bia conta como é a manhã dela num dia de trabalho.",
        [
            L("t4l2-d1-1", "bia", "I wake up at six thirty.", "Eu acordo às seis e meia."),
            L("t4l2-d1-2", "bia", "I get up at quarter to seven.", "Eu me levanto quinze para as sete."),
            L("t4l2-d1-3", "bia", "I take a shower, and I have breakfast at seven fifteen.", "Eu tomo banho e tomo café da manhã às sete e quinze."),
            L("t4l2-d1-4", "bia", "I go to work by bus.", "Eu vou para o trabalho de ônibus."),
            L("t4l2-d1-5", "bia", "I start work at nine, and I finish work at five thirty.", "Eu começo a trabalhar às nove e termino às cinco e meia."),
            L("t4l2-d1-6", "bia", "I go home at six.", "Eu vou para casa às seis."),
        ], 2),
    SIT("t4l2-d2", "Cedo ou tarde?",
        "No café, a Bia e a Emma comparam as manhãs delas.",
        [
            L("t4l2-d2-1", "emma", "Bia, you get up early!", "Bia, você se levanta cedo!"),
            L("t4l2-d2-2", "bia", "Yes. I wake up at six thirty. And you?", "É. Eu acordo às seis e meia. E você?"),
            L("t4l2-d2-3", "emma", "I wake up at seven, and I get up at seven thirty.", "Eu acordo às sete e me levanto às sete e meia."),
            L("t4l2-d2-4", "bia", "Seven thirty! And you start work at nine?", "Sete e meia! E você começa a trabalhar às nove?",
              note="Uma afirmação com entonação de pergunta. A pergunta completa, com *do*, vem na próxima lição."),
            L("t4l2-d2-5", "emma", "Yes. I live near the office.", "Isso. Eu moro perto do escritório."),
        ], 1),
]

VOCAB = [
    V("v-wake-up", "wake up", "acordar", "phrasal verb", "ˌweɪk ˈʌp", "t4l2-s1",
      note="*Wake* = acordar; *up* = para cima, desperto. É abrir os olhos (ainda na cama).", tags=PV),
    V("v-get-up", "get up", "levantar-se (da cama)", "phrasal verb", "ˌɡet ˈʌp", "t4l2-s2",
      note="Sair da cama. Primeiro você *wakes up* (acorda), depois *gets up* (levanta). Ficar de pé numa reunião é *stand up* (T2).", tags=PV),
    V("v-take-a-shower", "take a shower", "tomar banho (de chuveiro)", "expressão", "ˌteɪk ə ˈʃaʊɚ", "t4l2-s3",
      note="Com *take*, não *make*: ✗ *make a shower*."),
    V("v-have-breakfast", "have breakfast", "tomar café da manhã", "expressão", "ˌhæv ˈbrekfəst", "t4l2-s4",
      note="Com *have*, não *take*: ✗ *take breakfast*. *Breakfast* soa \"BRÉK-fəst\"."),
    V("v-go-to-work", "go to work", "ir para o trabalho", "expressão", "ˌɡoʊ tə ˈwɝːk", "t4l2-s5", note="Sem artigo: ✗ *go to the work*."),
    V("v-work", "work", "trabalhar; trabalho", "verbo / substantivo", "wɝːk", "t4l2-s6",
      note="Com *r*: \"wêrk\". Não confunda com *walk* /wɑːk/ (andar, T3)."),
    V("v-live", "live", "morar, viver", "verbo", "lɪv", "t4l2-s7", note="/ɪ/ curto: \"lív\". *Leave* /liːv/, com \"i\" longo, é \"sair, partir\"."),
    V("v-start", "start", "começar", "verbo", "stɑːrt", "t4l2-s8", note="Começa direto no *s*: \"stárt\"."),
    V("v-finish", "finish", "terminar", "verbo", "ˈfɪnɪʃ", "t4l2-s9"),
    V("v-home", "home", "casa (o lar)", "substantivo / advérbio", "hoʊm", "t4l2-s10",
      note="*Go home* e *come home*, **sem** *to*: ✗ *go to home*. *House* é o prédio; *home* é o lar."),
    V("v-early", "early", "cedo", "advérbio", "ˈɝːli", "t4l2-s11"),
    V("v-late", "late", "tarde; atrasado", "advérbio / adjetivo", "leɪt", "t4l2-s12", note="\"Tarde\" no sentido de horário. A parte do dia (\"à tarde\") é *in the afternoon*."),
]

GRAMMAR = [
    G("g-present-simple", "Present simple: a rotina (I, you, we, they)", 6, [
        T("O **present simple** fala de **hábitos e rotina**: o que você faz todo dia. Com **I, you, we** e **they**, o verbo fica na forma básica, sem mudança nenhuma."),
        PAT("Afirmativa", "I / You / We / They", "<verbo>", "<resto>."),
        EX("t4l2-s6"), EX("t4l2-s7"), EX("t4l2-s8"), EX("t4l2-s9"),
        TB(["Sujeito", "work", "live"], [["I", "I work", "I live"], ["you", "you work", "you live"], ["we", "we work", "we live"], ["they", "they work", "they live"]]),
        T("Com *he*, *she* e *it*, o verbo muda (*works*): isso é o Tópico 5."),
        WARN("O \"tomar\" do português muda em inglês: ✗ *take breakfast* → ✓ ***have** breakfast*; ✗ *make a shower* → ✓ ***take** a shower*."),
    ], practice=["e3", "e4", "e5"], variations=[
        VAR("var-ps", "Mesma forma do verbo para I, you, we, they", "Sujeito", [
            ("I", "t4l2-s10"), ("You", "t4l2-s6"), ("We", "t4l2-s7"), ("They", "t4l2-s8")]),
    ]),
    G("g-wake-get-up", "Wake up × get up", 3, [
        T("Dois phrasal verbs da manhã, em ordem: **wake up** (acordar, abrir os olhos) e **get up** (levantar, sair da cama)."),
        EX("t4l2-s1"), EX("t4l2-s2"), EX("t4l2-s13"),
    ], practice=["e1", "e2"]),
    G("g-go-home", "Go to work × go home", 3, [
        T("Para lugares, *go* pede **to**: *go **to** work*, *go **to** the bank*. Mas **home** é exceção: *go home*, sem *to*."),
        EX("t4l2-s5"), EX("t4l2-s10"),
        WARN("✗ *I go to home.* → ✓ *I go home.*"),
        TIP("**Pronúncia:** *work* /wɝːk/ tem o *r* americano; *walk* /wɑːk/ tem a boca aberta e o *l* mudo. Treine o par: *I walk to work.*"),
    ], practice=["e6"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "O que vem primeiro de manhã?", "Escolha a ordem.", ["wake up → get up", "get up → wake up", "go home → wake up"], 0,
       "Primeiro você acorda (*wake up*), depois se levanta (*get up*)."),
    FB("e2", "vocabulary", "Complete: \"Eu me levanto às sete e meia.\"", "I get [[1]] at seven thirty.", [["up"]]),
    MC("e3", "grammar", "Como dizer \"Eu tomo café da manhã às oito\"?", "Escolha a frase.",
       ["I have breakfast at eight.", "I take breakfast at eight.", "I make breakfast at eight."], 0,
       "\"Tomar café da manhã\" é *have breakfast*."),
    FB("e4", "grammar", "Complete: \"Nós moramos em Chicago.\"", "We [[1]] in Chicago.", [["live"]]),
    MC("e5", "grammar", "Complete a frase.", "They ___ work at nine.", ["start", "starts", "are start"], 0,
       "Com *they*, o verbo fica na forma básica."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I go home at six.", "I go to home at six.", "I go at home six."], 0,
       "*Home* não leva *to*: *go home*."),
    ORD("e7", "Monte a frase: \"Eu tomo banho de manhã.\"", sentence="t4l2-s3"),
    LS("e8", "Qual frase você ouviu?", "t4l2-s9", "choose_text", ["We finish work at five.", "We start work at five.", "We finish work at nine."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t4l2-s11", "choose_translation",
       ["Você se levanta cedo.", "Você acorda tarde.", "Você vai para casa cedo."], 0),
    MC("e10", "phonetic", "Qual palavra significa \"trabalhar\"?", "Escolha a palavra.", ["work /wɝːk/", "walk /wɑːk/", "wake /weɪk/"], 0),
    LS("e11", "Escreva a frase que você ouviu.", "t4l2-s1", "dictation", accept=["I wake up at seven.", "I wake up at 7."]),
    MC("e12", "vocabulary", "O que significa *late*?", "They go home late.", ["tarde (horário)", "cedo", "à tarde"], 0),
    ORD("e13", "Monte a frase: \"Eu vou para o trabalho de ônibus.\"", sentence="t4l2-s5", use=P),
]

LESSON = lesson(
    "basico-t4-l2", TOPIC, "Minha manhã",
    "O present simple para a rotina (I, you, we, they), os phrasal verbs wake up e get up e as expressões take a shower, have breakfast e go home.",
    ["Descrever a sua rotina com o present simple", "Diferenciar wake up (acordar) e get up (levantar)",
     "Usar have breakfast, take a shower, go to work e go home"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
