from alpha import *

TOPIC = "intermediario-t7"
LEX = []

SENTENCES = [
    S("t7l2-s1", "Ms. Reed said she had finished the report.", "A Ms. Reed disse que tinha terminado o relatório.", highlight=["had finished"]),
    S("t7l2-s2", "He said he had booked the flights.", "Ele disse que tinha reservado os voos.", highlight=["had booked"]),
    S("t7l2-s3", "She said the meeting would be the next day.", "Ela disse que a reunião seria no dia seguinte.", highlight=["the next day"]),
    S("t7l2-s4", "He said he had seen Linda the day before.", "Ele disse que tinha visto a Linda no dia anterior.", highlight=["the day before"]),
    S("t7l2-s5", "She said she would call the following week.", "Ela disse que ia ligar na semana seguinte.", highlight=["the following week"]),
    S("t7l2-s6", "Hold on a second. Let me check my calendar.", "Espera um segundo. Deixa eu ver a minha agenda.", highlight=["Hold on"]),
    S("t7l2-s7", "Can you hold on? I'll get Ms. Reed.", "Pode aguardar na linha? Vou chamar a Ms. Reed."),
    S("t7l2-s8", "They postponed the meeting until Monday.", "Eles adiaram a reunião para segunda."),
    S("t7l2-s9", "The previous manager was very different.", "O gerente anterior era muito diferente."),
    S("t7l2-s10", "Can we meet earlier? I have a doctor's appointment at five.", "Podemos nos encontrar mais cedo? Tenho médico às cinco."),
    S("t7l2-s11", "Our plane landed at midnight.", "O nosso avião pousou à meia-noite."),
    S("t7l2-s12", "I'll send you an update tomorrow.", "Te mando uma atualização amanhã."),
    S("t7l2-s13", "\"I've finished the report,\" she said.", "\"Terminei o relatório\", ela disse."),
    S("t7l2-s14", "\"I'll call you tomorrow,\" he said.", "\"Te ligo amanhã\", ele disse."),
    S("t7l2-s15", "He said he would call me the next day.", "Ele disse que ia me ligar no dia seguinte."),
    S("t7l2-s16", "She said she was working there that week.", "Ela disse que estava trabalhando lá naquela semana."),
]

SITUATIONS = [
    SIT("t7l2-d1", "O recado da chefe",
        "Quarta-feira, 17 de maio. O Rafa conta à Bia o que a Ms. Reed disse numa ligação de manhã.",
        [
            L("t7l2-d1-1", "bia", "So, what did Ms. Reed say this morning?", "E aí, o que a Ms. Reed disse hoje de manhã?"),
            L("t7l2-d1-2", "rafa", "She said she had read my report and she loved it.", "Ela disse que tinha lido o meu relatório e que tinha adorado."),
            L("t7l2-d1-3", "bia", "Great! Anything more?", "Ótimo! Mais alguma coisa?"),
            L("t7l2-d1-4", "rafa", "She said the meeting with the client would be the next day.", "Ela disse que a reunião com o cliente seria no dia seguinte."),
            L("t7l2-d1-5", "bia", "Tomorrow? That's fast!", "Amanhã? Que rápido!"),
            L("t7l2-d1-6", "rafa", "No, wait. Then she called again and said they had postponed it until Monday.", "Não, espera. Depois ela ligou de novo e disse que tinham adiado para segunda."),
            L("t7l2-d1-7", "bia", "Oh, hold on. My phone is ringing. It's Mr. Clark.", "Ah, espera. O meu celular está tocando. É o Mr. Clark."),
            L("t7l2-d1-8", "rafa", "Go ahead. I'll wait.", "Pode atender. Eu espero."),
        ], 3),
    SIT("t7l2-d2", "A visita do filho da Linda",
        "Sexta-feira, 19 de maio. A Emma encontra o Tom no escritório e conta o que a Linda disse sobre o filho.",
        [
            L("t7l2-d2-1", "tom", "Did you talk to Linda yesterday?", "Você falou com a Linda ontem?"),
            L("t7l2-d2-2", "emma", "Yes. She said that her son had called the day before.", "Falei. Ela disse que o filho tinha ligado para ela no dia anterior."),
            L("t7l2-d2-3", "tom", "Is he coming to Chicago?", "Ele vem para Chicago?"),
            L("t7l2-d2-4", "emma", "Yes. She said he had booked the flights for June 16.", "Vem. Ela disse que ele tinha reservado os voos para 16 de junho.",
              tts="Yes. She said he had booked the flights for June sixteenth."),
            L("t7l2-d2-5", "tom", "So he won't be at her party on the ninth?", "Então ele não vai estar na festa dela no dia nove?"),
            L("t7l2-d2-6", "emma", "No. Linda said he couldn't come earlier because of work.", "Não. A Linda disse que ele não podia vir antes por causa do trabalho."),
            L("t7l2-d2-7", "tom", "That's too bad. Is he staying at Sam's hotel?", "Que pena. Ele vai ficar no hotel do Sam?"),
            L("t7l2-d2-8", "emma", "She said Sam had found them a room there. He'll send her an update next week.", "Ela disse que o Sam tinha arrumado um quarto para eles lá. Ele vai mandar uma atualização para ela semana que vem."),
        ], 3),
]

VOCAB = [
    V("v3-hold-on", "hold on", "esperar (um pouco); aguardar na linha", "phrasal verb", "ˌhoʊld ˈɑːn", "t7l2-s6",
      note="Muito usado ao telefone: *Can you hold on?* = pode aguardar? Também: *Hold on a second* = espera um pouco.", tags=["phrasal-verb"]),
    V("v3-the-day-before", "the day before", "o dia anterior, na véspera", "expressão", "ðə ˈdeɪ bɪˌfɔːr", "t7l2-s4",
      note="No discurso indireto, *yesterday* vira *the day before*; *tomorrow* vira *the next day*."),
    V("v3-following", "following", "seguinte", "adjetivo", "ˈfɑːloʊɪŋ", "t7l2-s5", note="*The following week* = a semana seguinte. Mais formal que *the next week*."),
    V("v3-previous", "previous", "anterior", "adjetivo", "ˈpriːviəs", "t7l2-s9"),
    V("v3-earlier", "earlier", "mais cedo, antes", "advérbio", "ˈɝːliɚ", "t7l2-s10", note="Comparativo de *early*."),
    V("v3-postpone", "postpone", "adiar", "verbo", "poʊstˈpoʊn", "t7l2-s8", note="Cancelar de vez é *cancel* (T2-l1)."),
    V("v3-land", "land", "pousar, aterrissar", "verbo", "lænd", "t7l2-s11", note="O contrário é *take off* (decolar)."),
    V("v3-update", "update", "atualização; atualizar", "substantivo", "ˈʌpdeɪt", "t7l2-s12"),
]

GRAMMAR = [
    G("g-recuo-perfeito", "Mais recuo: present perfect e passado viram past perfect", 7, [
        T("No T7-l1, *is* virou *was* e *will* virou *would*. Agora, mais dois recuos:\n\n"
          "- **present perfect** → **past perfect**: *\"I've finished the report.\"* → *She said she **had finished** the report.*\n"
          "- **past simple** → **past perfect**: *\"I booked the flights.\"* → *He said he **had booked** the flights.*\n\n"
          "O *past perfect* (T2-l1) é *had* + particípio."),
        TB(["A pessoa disse", "Você conta"],
           [["\"I've finished the report.\"", "She said she had finished the report."],
            ["\"I booked the flights.\"", "He said he had booked the flights."],
            ["\"I'm working here this week.\"", "She said she was working there that week."]]),
        EX("t7l2-s13"), EX("t7l2-s1"), EX("t7l2-s2"), EX("t7l2-s16"),
    ], practice=["e1", "e2", "e3"]),
    G("g-tempo-lugar", "Palavras de tempo e lugar no discurso indireto", 6, [
        T("Quando você conta a história **depois**, palavras como *tomorrow* e *here* também mudam, porque o momento e o lugar já são outros:"),
        TB(["Disse", "Você conta"],
           [["today", "that day"], ["tomorrow", "the next day / the following day"], ["yesterday", "the day before"],
            ["next week", "the following week"], ["here", "there"], ["this", "that"]]),
        EX("t7l2-s14"), EX("t7l2-s15"), EX("t7l2-s4"), EX("t7l2-s5"),
        TIP("Se você conta no mesmo dia e no mesmo lugar, não precisa mudar: *She said the meeting is tomorrow* também é aceitável quando a reunião ainda vai acontecer."),
        WARN("✗ *He said he will call me tomorrow.* (contando uma semana depois) → ✓ *He said he would call me the next day.*"),
    ], practice=["e4", "e5", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Ela disse: \"I've finished the report.\" Complete.", "She said she ___ the report.", ["had finished", "has finished", "finished"], 0,
       "*Present perfect* vira *past perfect*."),
    MC("e2", "grammar", "Ele disse: \"I booked the flights.\" Complete.", "He said he ___ the flights.", ["had booked", "has booked", "books"], 0, "Passado vira *past perfect*."),
    FB("e3", "grammar", "Ele disse: \"I saw Linda yesterday.\" Complete.", "He said he had [[1]] Linda the day before.", [["seen"]], "*had* + particípio (*seen*)."),
    MC("e4", "grammar", "Ele disse \"I'll call you tomorrow\" há uma semana. Como você conta hoje?", "He said he would call me ___.", ["the next day", "tomorrow", "yesterday"], 0,
       "*Tomorrow* vira *the next day*."),
    MC("e5", "grammar", "Complete a frase.", "She said she would call the ___ week.", ["following", "previous", "earlier"], 0, "*Next week* vira *the following week*."),
    MC("e6", "vocabulary", "O que significa *hold on* ao telefone?", "Can you hold on? I'll get Ms. Reed.", ["aguardar na linha", "desligar", "ligar de volta"], 0,
       "*Hold on* = esperar."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "They ___ the meeting until Monday.", ["postponed", "landed", "updated"], 0, "*Postpone* = adiar."),
    MC("e8", "vocabulary", "O que significa *previous*?", "The previous manager was very different.", ["anterior", "seguinte", "atual"], 0, "*Previous* = anterior."),
    ORD("e9", "Monte a frase: \"Ele disse que tinha reservado os voos.\"", sentence="t7l2-s2", distractors=["has"]),
    LS("e10", "Qual frase você ouviu?", "t7l2-s11", "choose_text",
       ["Our plane landed at midnight.", "Our plane left at midnight.", "Our plane landed at noon."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l2-s10", "choose_translation",
       ["Podemos nos encontrar mais cedo? Tenho médico às cinco.", "Podemos nos encontrar mais tarde? Tenho médico às cinco.", "Fui ao médico mais cedo, às cinco."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l2-s12", "dictation", accept=["I'll send you an update tomorrow.", "I will send you an update tomorrow."], use=P),
]

LESSON = lesson(
    "intermediario-t7-l2", TOPIC, "Recuo dos tempos",
    "Mais recuo no discurso indireto (present perfect e passado → past perfect), as mudanças de tempo e lugar (tomorrow → the next day, here → there) e o phrasal verb hold on.",
    ["Recuar o present perfect e o passado para o past perfect", "Trocar tomorrow, yesterday, here e this ao contar depois",
     "Usar hold on ao telefone", "Falar de agendas: postpone, earlier, previous, following"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
