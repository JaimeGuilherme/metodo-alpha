from alpha import *

TOPIC = "pre-intermediario-t7"
# should / shouldn't para conselhos
LEX = ["should", "shouldn't"]

SENTENCES = [
    S("t7l4-s1", "You should lie down and rest.", "Você devia deitar e descansar.", highlight=["should lie down"]),
    S("t7l4-s2", "You should work out three times a week.", "Você devia malhar três vezes por semana.", highlight=["should work out"]),
    S("t7l4-s3", "What's the matter?", "O que foi?", literal="Qual é o problema?"),
    S("t7l4-s4", "I have a headache.", "Estou com dor de cabeça.", highlight=["have a headache"]),
    S("t7l4-s5", "Sam has a stomachache.", "O Sam está com dor de barriga."),
    S("t7l4-s6", "I have a toothache. I should call the dentist.", "Estou com dor de dente. Eu devia ligar para o dentista."),
    S("t7l4-s7", "She has a fever.", "Ela está com febre.", highlight=["has a fever"]),
    S("t7l4-s8", "You shouldn't drink coffee with that cough.", "Você não devia tomar café com essa tosse.", highlight=["shouldn't drink"]),
    S("t7l4-s9", "I think I have the flu.", "Acho que estou com gripe."),
    S("t7l4-s10", "Did you take any medicine?", "Você tomou algum remédio?"),
    S("t7l4-s11", "I don't feel well today.", "Não estou me sentindo bem hoje.", highlight=["feel well"]),
    S("t7l4-s12", "Get better soon!", "Melhoras!"),
    S("t7l4-s13", "Should I go to the doctor?", "Eu devia ir ao médico?", highlight=["Should I"]),
]

SITUATIONS = [
    SIT("t7l4-d1", "Dor de cabeça no escritório",
        "Terça-feira, 6 de julho. A Emma chega ao escritório com cara de cansada.",
        [
            L("t7l4-d1-1", "bia", "Emma, what's the matter?", "Emma, o que foi?"),
            L("t7l4-d1-2", "emma", "I don't feel well today. I have a headache.", "Não estou me sentindo bem hoje. Estou com dor de cabeça.",
              note="Em inglês, \"estou com dor\" é **I have** + o problema: *I have a headache*. ✗ *I'm with headache*."),
            L("t7l4-d1-3", "bia", "Do you have a fever?", "Você está com febre?"),
            L("t7l4-d1-4", "emma", "No. But I have a cough. Maybe I have the flu.", "Não. Mas estou com tosse. Talvez seja gripe."),
            L("t7l4-d1-5", "bia", "You shouldn't drink coffee with that cough. And you should go home.", "Você não devia tomar café com essa tosse. E devia ir para casa."),
            L("t7l4-d1-6", "emma", "Should I go to the doctor?", "Eu devia ir ao médico?"),
            L("t7l4-d1-7", "bia", "Maybe tomorrow. Now take some medicine and lie down.", "Talvez amanhã. Agora toma um remédio e deita."),
            L("t7l4-d1-8", "emma", "OK. Thanks, Bia.", "Tá. Obrigada, Bia."),
            L("t7l4-d1-9", "bia", "Get better soon!", "Melhoras!"),
        ], 2),
    SIT("t7l4-d2", "Conselhos do Rafa",
        "No café, o Sam está com dor de barriga, e o Rafa dá conselhos.",
        [
            L("t7l4-d2-1", "rafa", "Sam, what's the matter?", "Sam, o que foi?"),
            L("t7l4-d2-2", "sam", "I have a stomachache. I ate three pieces of cake.", "Estou com dor de barriga. Comi três pedaços de bolo."),
            L("t7l4-d2-3", "rafa", "You should lie down and rest.", "Você devia deitar e descansar.",
              note="O Rafa quase disse *You should to lie down* (✗). Depois de *should*, o verbo vem sem *to*."),
            L("t7l4-d2-4", "sam", "I can't. I'm working. And you? You look tired.", "Não dá. Estou trabalhando. E você? Parece cansado."),
            L("t7l4-d2-5", "rafa", "My back hurts. Emma says I should work out three times a week.", "Estou com dor nas costas. A Emma diz que eu devia malhar três vezes por semana."),
            L("t7l4-d2-6", "sam", "She's right. And you shouldn't eat cake every day!", "Ela tem razão. E você não devia comer bolo todo dia!"),
        ], 2),
]

VOCAB = [
    V("v2-headache", "headache", "dor de cabeça", "substantivo", "ˈhedeɪk", "t7l4-s4", note="*Head* + *ache* (dor). O *ch* soa como *k*: \"HÉD-eik\"."),
    V("v2-stomachache", "stomachache", "dor de barriga, dor de estômago", "substantivo", "ˈstʌməkeɪk", "t7l4-s5", note="\"STÂ-mak-eik\". Com *a*: *a stomachache*."),
    V("v2-toothache", "toothache", "dor de dente", "substantivo", "ˈtuːθeɪk", "t7l4-s6", note="*Tooth* + *ache*."),
    V("v2-fever", "fever", "febre", "substantivo", "ˈfiːvər", "t7l4-s7", note="*Have a fever* = estar com febre. Nos EUA, a temperatura é em Fahrenheit: febre é acima de 100 °F."),
    V("v2-cough", "cough", "tosse; tossir", "substantivo / verbo", "kɔːf", "t7l4-s8", note="O *gh* soa *f*: \"cóf\". Resfriado é *a cold* (com *a*)."),
    V("v2-flu", "flu", "gripe", "substantivo", "fluː", "t7l4-s9", note="Com *the*: *I have the flu*. Resfriado (mais leve) é *a cold*."),
    V("v2-medicine", "medicine", "remédio", "substantivo", "ˈmedɪsən", "t7l4-s10", note="*Take medicine* = tomar remédio (com *take*)."),
    V("v2-feel", "feel", "sentir(-se)", "verbo", "fiːl", "t7l4-s11", note="Irregular: *feel – felt – felt*. *I feel tired* = estou cansado."),
    V("v2-get-better", "get better", "melhorar", "expressão", "ˌɡet ˈbetər", "t7l4-s12", note="*Get better soon!* = melhoras! Também *Feel better!*"),
    V("v2-lie-down", "lie down", "deitar-se", "phrasal verb", "ˌlaɪ ˈdaʊn", "t7l4-s1",
      note="Item 38 da trilha. *Lie – lay – lain*. Não confunda com *lie* (mentir, regular: *lied*).", tags=["phrasal-verb"]),
    V("v2-work-out", "work out", "malhar, fazer exercício", "phrasal verb", "ˌwɝːk ˈaʊt", "t7l4-s2",
      note="Item 39 da trilha. *Work out at the gym.* O substantivo é *workout* (treino).", tags=["phrasal-verb"]),
    V("v2-whats-the-matter", "What's the matter?", "O que foi? / O que você tem?", "expressão", "ˌwʌts ðə ˈmætər", "t7l4-s3",
      note="Para perguntar o que a pessoa tem. Também *What's wrong?*"),
]

GRAMMAR = [
    G("g-should", "Should e shouldn't: conselhos", 6, [
        T("**Should** + verbo na base = deveria, devia (conselho, opinião):\n\n"
          "- *You **should** lie down and rest.*\n"
          "- *You **shouldn't** drink coffee with that cough.*\n"
          "- *Should I go to the doctor?*\n\n"
          "Como *must* e *can*, *should* é igual para todas as pessoas, não usa *do* e não leva *to*."),
        TB(["Forma", "Exemplo"],
           [["afirmativa", "You should rest."], ["negativa", "You shouldn't eat cake every day."], ["pergunta", "Should I call the doctor?"]]),
        PAT("Conselho", "<sujeito>", "should / shouldn't", "<verbo na base>", "<resto>"),
        EX("t7l4-s1"), EX("t7l4-s2"), EX("t7l4-s8"), EX("t7l4-s13"),
        WARN("✗ *You should to rest.* → ✓ *You should rest.*\n\n✗ *You don't should…* → ✓ *You shouldn't…*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-estou-com", "Estou com dor: I have a headache", 5, [
        T("O \"estou com\" do português vira **I have** em inglês:\n\n"
          "- *I have a headache / a stomachache / a toothache.*\n"
          "- *She has a fever / a cough / a cold.*\n"
          "- *I have the flu.* (com *the*)\n\n"
          "Para perguntar: **What's the matter?** E para desejar melhoras: **Get better soon!**"),
        TB(["Português", "Inglês"],
           [["Estou com dor de cabeça.", "I have a headache."], ["Ela está com febre.", "She has a fever."], ["Estou com gripe.", "I have the flu."]]),
        EX("t7l4-s3"), EX("t7l4-s4"), EX("t7l4-s7"), EX("t7l4-s9"),
        WARN("✗ *I'm with headache.* → ✓ *I have a headache.*\n\n✗ *I'm with fever.* → ✓ *I have a fever.*"),
        CULT("Nos EUA, remédios simples (para dor de cabeça e gripe) ficam nas prateleiras da farmácia (*drugstore*), sem balcão. Para problemas leves sem marcar consulta, existe o *urgent care*, mais barato que o pronto-socorro."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Dê um conselho.", "You ___ lie down and rest.", ["should", "should to", "shoulds"], 0, "*Should* + verbo na base."),
    MC("e2", "grammar", "Complete o conselho negativo.", "You ___ drink coffee with that cough.", ["shouldn't", "don't should", "not should"], 0, "Negativa: **shouldn't**."),
    FB("e3", "grammar", "Complete a pergunta.", "[[1]] I go to the doctor?", [["Should", "should"]], "Pedir conselho: *Should I…?*"),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["You should work out three times a week.", "You should to work out three times a week.", "You should working out three times a week."], 0, "Sem *to*."),
    MC("e5", "grammar", "Como se diz \"Estou com dor de cabeça\"?", "Escolha a frase certa.", ["I have a headache.", "I'm with headache.", "I am headache."], 0,
       "\"Estou com\" = *I have*."),
    MC("e6", "grammar", "Complete.", "She ___ a fever.", ["has", "is with", "is"], 0, "*She has a fever*."),
    MC("e7", "vocabulary", "O que significa *What's the matter?*", "Emma, what's the matter?", ["O que foi?", "O que importa?", "Que horas são?"], 0,
       "Para perguntar o que a pessoa tem."),
    MC("e8", "vocabulary", "O que significa *work out*?", "You should work out three times a week.", ["malhar", "trabalhar fora", "sair"], 0, "*Work out* = malhar."),
    MC("e9", "vocabulary", "Como se diz \"Melhoras!\"?", "Escolha a expressão.", ["Get better soon!", "Be better soon!", "Good health soon!"], 0, "*Get better soon!*"),
    ORD("e10", "Monte a frase: \"Você devia deitar e descansar.\"", sentence="t7l4-s1", distractors=["to"]),
    LS("e11", "Qual frase você ouviu?", "t7l4-s8", "choose_text",
       ["You shouldn't drink coffee with that cough.", "You should drink coffee with that cough.", "You shouldn't drink coffee with that cold."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l4-s4", "dictation", accept=["I have a headache."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t7-l4", TOPIC, "Não estou bem",
    "Should e shouldn't para conselhos, What's the matter?, I have a headache/a fever/the flu, e os phrasal verbs lie down e work out.",
    ["Dar e pedir conselhos com should", "Dizer o que você tem com I have",
     "Perguntar What's the matter?", "Usar lie down e work out"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
