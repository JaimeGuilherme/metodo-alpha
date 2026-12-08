from alpha import *

TOPIC = "pre-intermediario-t6"
# for/since com o present perfect (só com be, live, know, work, have); known é o particípio de know
LEX = ["since", "known"]

SENTENCES = [
    S("t6l4-s1", "How long have you worked at the café?", "Há quanto tempo você trabalha no café?", highlight=["How long have you worked"]),
    S("t6l4-s2", "I've worked there for two years.", "Eu trabalho lá há dois anos.", highlight=["for two years"]),
    S("t6l4-s3", "I've lived in Pilsen since I was a kid.", "Eu moro em Pilsen desde criança.", highlight=["since I was a kid"]),
    S("t6l4-s4", "I've known Emma since January.", "Eu conheço a Emma desde janeiro.", highlight=["known", "since January"]),
    S("t6l4-s5", "My family has had the restaurant for twenty years.", "A minha família tem o restaurante há vinte anos.", highlight=["has had", "for twenty years"]),
    S("t6l4-s6", "I visited New York last year.", "Eu visitei Nova York no ano passado.", highlight=["visited", "last year"]),
    S("t6l4-s7", "I have a job interview tomorrow.", "Eu tenho uma entrevista de emprego amanhã."),
    S("t6l4-s8", "The hotel is a big company.", "O hotel é de uma empresa grande."),
    S("t6l4-s9", "Did you bring your résumé?", "Você trouxe o seu currículo?"),
    S("t6l4-s10", "My father worked in a factory in Mexico.", "O meu pai trabalhou numa fábrica no México."),
    S("t6l4-s11", "Receptionists wear a uniform at the hotel.", "Os recepcionistas usam uniforme no hotel."),
    S("t6l4-s12", "How much can I earn in a month?", "Quanto eu posso ganhar por mês?"),
    S("t6l4-s13", "I'm looking for a part-time job.", "Estou procurando um emprego de meio período."),
    S("t6l4-s14", "Bia has a full-time job.", "A Bia tem um emprego de tempo integral."),
    S("t6l4-s15", "Sam wants to be a receptionist.", "O Sam quer ser recepcionista."),
    S("t6l4-s16", "He's very hard-working.", "Ele é muito esforçado."),
]

SITUATIONS = [
    SIT("t6l4-d1", "Treinando a entrevista",
        "Terça-feira, 11 de maio. O Sam tem amanhã uma entrevista para recepcionista de meio período num hotel. A Bia faz o papel da gerente para ele treinar.",
        [
            L("t6l4-d1-1", "bia", "OK, Sam. I'm the manager now. Did you bring your résumé?", "Bom, Sam. Agora eu sou a gerente. Você trouxe o seu currículo?"),
            L("t6l4-d1-2", "sam", "Yes, here it is.", "Trouxe, aqui está."),
            L("t6l4-d1-3", "bia", "How long have you worked at the café?", "Há quanto tempo você trabalha no café?"),
            L("t6l4-d1-4", "sam", "I've worked there for two years.", "Trabalho lá há dois anos.",
              note="*For* + duração (*for two years*); *since* + ponto de partida (*since January*). ✗ *since two years*."),
            L("t6l4-d1-5", "bia", "Good. And how long have you lived in Chicago?", "Ótimo. E há quanto tempo você mora em Chicago?"),
            L("t6l4-d1-6", "sam", "I've lived in Pilsen since I was a kid. My family has had a restaurant there for twenty years.", "Moro em Pilsen desde criança. A minha família tem um restaurante lá há vinte anos.",
              note="Em português, \"moro aqui desde\" usa o presente. Em inglês, o present perfect: ✗ *I live here since…* → ✓ *I've lived here since…*"),
            L("t6l4-d1-7", "bia", "Have you ever worked in a hotel?", "Você já trabalhou em hotel?"),
            L("t6l4-d1-8", "sam", "No, I haven't. But I'm studying to work in hotels, and I'm very hard-working.", "Não. Mas eu estudo para trabalhar em hotel e sou muito esforçado."),
            L("t6l4-d1-9", "bia", "Perfect! You're ready, Sam.", "Perfeito! Você está pronto, Sam."),
        ], 3),
    SIT("t6l4-d2", "Depois da entrevista",
        "Quarta-feira, 12 de maio. O Sam encontra a Emma no café depois da entrevista.",
        [
            L("t6l4-d2-1", "emma", "Sam! How was the interview?", "Sam! Como foi a entrevista?"),
            L("t6l4-d2-2", "sam", "Good, I think! The hotel is a big company. Receptionists wear a uniform.", "Boa, eu acho! O hotel é de uma empresa grande. Os recepcionistas usam uniforme."),
            L("t6l4-d2-3", "emma", "Is it a full-time job?", "É de tempo integral?"),
            L("t6l4-d2-4", "sam", "No, it's part-time. I can work in the evenings and study in the morning.", "Não, é de meio período. Posso trabalhar à noite e estudar de manhã."),
            L("t6l4-d2-5", "emma", "Great! How much can you earn?", "Que ótimo! Quanto você pode ganhar?"),
            L("t6l4-d2-6", "sam", "More than at the café! And I've known the manager's son since school.", "Mais do que no café! E eu conheço o filho da gerente desde a escola."),
        ], 2),
]

VOCAB = [
    V("v2-interview", "interview", "entrevista", "substantivo", "ˈɪntərvjuː", "t6l4-s7", note="*A job interview* = uma entrevista de emprego."),
    V("v2-company", "company", "empresa", "substantivo", "ˈkʌmpəni", "t6l4-s8", note="Também \"companhia\" (de alguém). Na empresa, *work for a company*."),
    V("v2-resume", "résumé", "currículo", "substantivo", "ˈrezəmeɪ", "t6l4-s9",
      note="Americano, também escrito *resume*. O britânico diz *CV*. Nos EUA, o currículo não leva foto nem idade."),
    V("v2-factory", "factory", "fábrica", "substantivo", "ˈfæktəri", "t6l4-s10", note="Plural: *factories*."),
    V("v2-uniform", "uniform", "uniforme", "substantivo", "ˈjuːnɪfɔːrm", "t6l4-s11", note="Começa com som de *iu*: \"IÚ-ni-form\"."),
    V("v2-earn", "earn", "ganhar (dinheiro, trabalhando)", "verbo", "ɝːn", "t6l4-s12",
      note="*Earn* é ganhar com trabalho; *win* é ganhar prêmio ou jogo."),
    V("v2-part-time", "part-time", "de meio período", "adjetivo / advérbio", "ˌpɑːrt ˈtaɪm", "t6l4-s13", note="*A part-time job* = emprego de meio período."),
    V("v2-full-time", "full-time", "de tempo integral", "adjetivo / advérbio", "ˌfʊl ˈtaɪm", "t6l4-s14", note="Nos EUA, cerca de 40 horas por semana."),
    V("v2-receptionist", "receptionist", "recepcionista", "substantivo", "rɪˈsepʃənɪst", "t6l4-s15", note="Acento no *cep*: \"ri-CÉP-xa-nist\"."),
    V("v2-hard-working", "hard-working", "esforçado, trabalhador", "adjetivo", "ˌhɑːrd ˈwɝːkɪŋ", "t6l4-s16", note="Elogio comum em entrevista: *I'm hard-working.*"),
]

GRAMMAR = [
    G("g-pp-x-past", "Present perfect × passado simples", 6, [
        T("A pergunta é: **diz quando?**\n\n"
          "- **sem quando**, experiência ou situação que continua: present perfect: *Have you ever worked in a hotel?*\n"
          "- **com quando** (*yesterday*, *last year*, *in 2020*, *when I was a kid*): passado simples: *I visited New York last year.*"),
        TB(["Tempo", "Exemplo", "Quando?"],
           [["present perfect", "I've been to New York.", "não diz"], ["past simple", "I visited New York last year.", "last year"]]),
        EX("t6l4-s6"), EX("t6l4-s10"),
        WARN("✗ *I have visited New York last year.* → ✓ *I visited New York last year.*"),
    ], practice=["e1", "e2"]),
    G("g-for-since", "How long…? for e since", 8, [
        T("Para algo que **começou no passado e continua**, o inglês usa o present perfect (o português usa o presente):\n\n"
          "- *How long **have you lived** here?* = Há quanto tempo você mora aqui?\n\n"
          "- **for** + duração: *for two years*, *for twenty years*, *for a long time*;\n"
          "- **since** + ponto de partida: *since January*, *since 2020*, *since I was a kid*.\n\n"
          "No A2, use essa estrutura com **be, live, know, work, have**: *I've known Emma since January.*"),
        TB(["for (duração)", "since (ponto de partida)"],
           [["for two years", "since January"], ["for a long time", "since I was a kid"], ["for twenty years", "since school"]]),
        PAT("Pergunta", "How long", "have / has", "<sujeito>", "<particípio>", "<resto>"),
        EX("t6l4-s1"), EX("t6l4-s2"), EX("t6l4-s3"), EX("t6l4-s4"), EX("t6l4-s5"),
        WARN("✗ *I live here since January.* → ✓ *I've lived here since January.*\n\n✗ *since three years* → ✓ *for three years*\n\n✗ *How long time…?* → ✓ *How long…?*"),
        CULT("Nas entrevistas de emprego nos EUA, o currículo não leva foto, idade nem estado civil, e é comum o entrevistador perguntar *Why do you want this job?* e *What are your strengths?*"),
    ], practice=["e3", "e4", "e5", "e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Com *last year*, complete.", "I ___ New York last year.", ["visited", "have visited", "have visit"], 0, "Tempo definido: passado simples."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Have you ever worked in a hotel?", "Did you ever worked in a hotel?", "Have you ever work in a hotel?"], 0,
       "Experiência sem quando: present perfect."),
    MC("e3", "grammar", "Complete com *for* ou *since*.", "I've worked there ___ two years.", ["for", "since", "during"], 0, "Duração: **for**."),
    MC("e4", "grammar", "Complete com *for* ou *since*.", "I've known Emma ___ January.", ["since", "for", "from"], 0, "Ponto de partida: **since**."),
    FB("e5", "grammar", "Complete com o present perfect de *live*.", "I [[1]] in Pilsen since I was a kid.", [["have lived"]],
       "Começou no passado e continua: *have lived*."),
    MC("e6", "grammar", "Como se pergunta \"Há quanto tempo você mora em Chicago?\"", "Escolha a pergunta certa.",
       ["How long have you lived in Chicago?", "How long do you live in Chicago?", "How long time you live in Chicago?"], 0, "*How long have you lived…?*"),
    FB("e7", "grammar", "Escreva o particípio de *know*.", "I've [[1]] the manager's son since school.", [["known"]], "*Know – knew – known*."),
    MC("e8", "vocabulary", "O que é *résumé*?", "Did you bring your résumé?", ["currículo", "resumo", "uniforme"], 0, "*Résumé* = currículo (americano)."),
    MC("e9", "vocabulary", "Complete: \"emprego de meio período\".", "I'm looking for a ___ job.", ["part-time", "full-time", "hard-working"], 0, "*Part-time* = meio período."),
    ORD("e10", "Monte a frase: \"Eu conheço a Emma desde janeiro.\"", sentence="t6l4-s4", distractors=["for"]),
    LS("e11", "Qual frase você ouviu?", "t6l4-s2", "choose_text", ["I've worked there for two years.", "I worked there two years ago.", "I've worked there since two years."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l4-s1", "dictation", accept=["How long have you worked at the café?", "How long have you worked at the cafe?"], use=P),
]

LESSON = lesson(
    "pre-intermediario-t6-l4", TOPIC, "Já fui × fui ontem",
    "Present perfect sem quando × passado simples com quando; How long…? com for e since (be, live, know, work, have); vocabulário de entrevista de emprego.",
    ["Escolher entre present perfect e passado simples", "Perguntar há quanto tempo com How long…?",
     "Usar for e since", "Falar de trabalho e de uma entrevista"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
