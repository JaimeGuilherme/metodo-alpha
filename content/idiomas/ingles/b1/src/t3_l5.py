from alpha import *

TOPIC = "intermediario-t3"
LEX = []

SENTENCES = [
    S("t3l5-s1", "I'm good at working with people.", "Eu sou bom em trabalhar com pessoas.", highlight=["good at working"]),
    S("t3l5-s2", "Rafa is good at fixing things.", "O Rafa é bom em consertar coisas.", highlight=["good at fixing"]),
    S("t3l5-s3", "I'm not very good at speaking in meetings.", "Eu não sou muito bom em falar em reuniões."),
    S("t3l5-s4", "What are your strengths?", "Quais são os seus pontos fortes?"),
    S("t3l5-s5", "My weakness is that I'm not very patient.", "O meu ponto fraco é que eu não sou muito paciente."),
    S("t3l5-s6", "She's very reliable. She always finishes her work on time.", "Ela é muito confiável. Ela sempre termina o trabalho no prazo."),
    S("t3l5-s7", "You need to be patient with new employees.", "Você precisa ter paciência com funcionários novos."),
    S("t3l5-s8", "Bia is creative and organized.", "A Bia é criativa e organizada."),
    S("t3l5-s9", "He's ambitious. He wants to be a manager one day.", "Ele é ambicioso. Ele quer ser gerente um dia."),
    S("t3l5-s10", "My hours are flexible, so I can start at seven.", "O meu horário é flexível, então eu posso começar às sete."),
    S("t3l5-s11", "Be honest in the interview.", "Seja sincero na entrevista."),
    S("t3l5-s12", "What skills do you need for this job?", "De que habilidades você precisa para este emprego?"),
    S("t3l5-s13", "Emma is a great team player.", "A Emma sabe mesmo trabalhar em equipe."),
    S("t3l5-s14", "Why do you want to work for us?", "Por que você quer trabalhar com a gente?"),
    S("t3l5-s15", "Tell me a little about you.", "Fale um pouco sobre você."),
    S("t3l5-s16", "In the US, a résumé doesn't have a photo.", "Nos EUA, o currículo não tem foto."),
]

SITUATIONS = [
    SIT("t3l5-d1", "Treino de entrevista",
        "Terça-feira, 7 de março, depois do jantar. A Bia faz o papel de gerente para o Rafa treinar para a entrevista de amanhã.",
        [
            L("t3l5-d1-1", "bia", "OK, I'm the manager now. Ready?", "Muito bem, agora eu sou a gerente. Pronto?"),
            L("t3l5-d1-2", "rafa", "Ready.", "Pronto."),
            L("t3l5-d1-3", "bia", "Good morning, Mr. Costa. Tell me a little about you.", "Bom dia, Sr. Costa. Fale um pouco sobre você."),
            L("t3l5-d1-4", "rafa", "I'm an engineer from Brazil. I'm good at fixing problems, and I love big projects.",
              "Eu sou engenheiro, do Brasil. Eu sou bom em resolver problemas e adoro projetos grandes."),
            L("t3l5-d1-5", "bia", "What are your strengths?", "Quais são os seus pontos fortes?"),
            L("t3l5-d1-6", "rafa", "I'm reliable and organized. And I'm a team player.", "Eu sou confiável e organizado. E sei mesmo trabalhar em equipe."),
            L("t3l5-d1-7", "bia", "And your weaknesses?", "E os seus pontos fracos?"),
            L("t3l5-d1-8", "rafa", "I'm not very patient. But I'm working on it.", "Eu não sou muito paciente. Mas estou trabalhando nisso."),
            L("t3l5-d1-9", "bia", "Good answer. Why do you want to work for us?", "Boa resposta. Por que você quer trabalhar com a gente?"),
            L("t3l5-d1-10", "rafa", "Your company is ambitious, and I want to grow with it.", "A sua empresa é ambiciosa, e eu quero crescer com ela."),
            L("t3l5-d1-11", "bia", "Great. Last question: are you married?", "Ótimo. Última pergunta: você é casado?"),
            L("t3l5-d1-12", "rafa", "Wait! They can't ask that in the US!", "Espera! Isso eles não podem perguntar nos EUA!"),
            L("t3l5-d1-13", "bia", "That's right! You're ready.", "Isso mesmo! Você está pronto."),
        ], 3),
    SIT("t3l5-d2", "Como foi?",
        "Quarta-feira, 8 de março, na hora do almoço. Depois da entrevista, o Rafa encontra a Emma e o Sam no café.",
        [
            L("t3l5-d2-1", "emma", "So? How did it go?", "E aí? Como foi?"),
            L("t3l5-d2-2", "rafa", "Really well, I think. Ms. Reed asked about my strengths and weaknesses.",
              "Muito bem, eu acho. A Sra. Reed perguntou sobre os meus pontos fortes e fracos."),
            L("t3l5-d2-3", "sam", "And what was your answer?", "E o que você respondeu?"),
            L("t3l5-d2-4", "rafa", "I told her about my last project. I wasn't shy.", "Eu falei sobre o meu último projeto. Não fiquei tímido."),
            L("t3l5-d2-5", "emma", "Did they ask for a photo?", "Eles pediram foto?"),
            L("t3l5-d2-6", "rafa", "No. No photo and no questions about my family. It's very different from Brazil.",
              "Não. Nada de foto e nada de perguntas sobre a minha família. É bem diferente do Brasil."),
            L("t3l5-d2-7", "sam", "Were you nervous?", "Você ficou nervoso?"),
            L("t3l5-d2-8", "rafa", "At first, yes. But Bia made me practice last night, so I was ready.",
              "No começo, sim. Mas a Bia me fez treinar ontem à noite, então eu estava pronto."),
            L("t3l5-d2-9", "emma", "Bia is the best!", "A Bia é demais!"),
            L("t3l5-d2-10", "rafa", "She is. Now I'm looking forward to their answer.", "É mesmo. Agora estou ansioso pela resposta deles."),
        ], 3),
]

VOCAB = [
    V("v3-good-at", "good at", "bom em", "expressão", "ˈɡʊd æt", "t3l5-s1",
      note="Com **at**, e verbo com **-ing**: *good at fixing things*. O contrário: *bad at*. ✗ *good in*."),
    V("v3-strength", "strength", "ponto forte, força", "substantivo", "streŋkθ", "t3l5-s4", note="Pronúncia difícil: \"STRÉNGTH\". Vem de *strong*."),
    V("v3-weakness", "weakness", "ponto fraco, fraqueza", "substantivo", "ˈwiːknəs", "t3l5-s5", note="Vem de *weak* (fraco)."),
    V("v3-patient", "patient", "paciente (adjetivo)", "adjetivo", "ˈpeɪʃənt", "t3l5-s7",
      note="O contrário é *impatient*. Também é substantivo: o paciente de um médico."),
    V("v3-reliable", "reliable", "confiável", "adjetivo", "rɪˈlaɪəbəl", "t3l5-s6", note="Alguém que sempre faz o que promete."),
    V("v3-creative", "creative", "criativo", "adjetivo", "kriˈeɪt̬ɪv", "t3l5-s8"),
    V("v3-organized", "organized", "organizado", "adjetivo", "ˈɔːrɡənaɪzd", "t3l5-s8"),
    V("v3-ambitious", "ambitious", "ambicioso", "adjetivo", "æmˈbɪʃəs", "t3l5-s9", note="Em inglês, costuma ser elogio: quer crescer e tem metas."),
    V("v3-flexible", "flexible", "flexível", "adjetivo", "ˈfleksəbəl", "t3l5-s10"),
    V("v3-honest", "honest", "sincero, honesto", "adjetivo", "ˈɑːnɪst", "t3l5-s11", note="O **h** é mudo: \"Á-nest\"."),
    V("v3-skill", "skill", "habilidade, competência", "substantivo", "skɪl", "t3l5-s12", note="*Computer skills*, *people skills*."),
    V("v3-team-player", "team player", "pessoa que trabalha bem em equipe", "substantivo", "ˈtiːm ˌpleɪɚ", "t3l5-s13"),
]

GRAMMAR = [
    G("g-good-at", "Good at + -ing", 5, [
        T("Para falar do que você faz bem (ou mal), use **good at** / **bad at** + substantivo ou verbo com **-ing**. "
          "Depois de qualquer preposição (*at, in, about, for*), o verbo vai para **-ing**."),
        TB(["Estrutura", "Exemplo"],
           [["good at + substantivo", "I'm good at math."], ["good at + -ing", "Rafa is good at fixing things."],
            ["not very good at + -ing", "I'm not very good at speaking in meetings."], ["interested in + -ing", "I'm interested in working here."]]),
        EX("t3l5-s1"), EX("t3l5-s2"), EX("t3l5-s3"),
        WARN("✗ *I'm good in working with people.* → ✓ *I'm good at working with people.*\n\n✗ *Rafa is good at fix things.* → ✓ *Rafa is good at fixing things.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-entrevista", "As perguntas clássicas de entrevista", 6, [
        T("Entrevistas de emprego em inglês repetem quase sempre as mesmas perguntas. Prepare uma resposta curta para cada uma:"),
        TB(["Pergunta", "Como responder"],
           [["Tell me a little about you.", "quem você é, sua área e um ponto forte (30 segundos)"],
            ["What are your strengths?", "dois adjetivos + um exemplo: I'm reliable and organized."],
            ["What's your biggest weakness?", "um ponto fraco real + o que você faz para melhorar"],
            ["Why do you want to work for us?", "algo concreto da empresa + o seu objetivo"],
            ["Do you have any questions for us?", "tenha sempre uma pergunta pronta"]]),
        EX("t3l5-s15"), EX("t3l5-s4"), EX("t3l5-s5"), EX("t3l5-s14"),
        CULT("Nos EUA, o currículo (*résumé*) **não leva foto, idade nem estado civil**, e o entrevistador não pode perguntar sobre idade, casamento, filhos ou religião. "
             "Uma entrevista costuma terminar com *Do you have any questions for us?*: dizer \"não\" passa falta de interesse."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Rafa is good ___ fixing things.", ["at", "in", "on"], 0, "*Good at*."),
    MC("e2", "grammar", "Complete a frase.", "I'm not very good at ___ in meetings.", ["speaking", "speak", "to speak"], 0, "Depois de preposição: **-ing**."),
    FB("e3", "grammar", "Complete: \"Eu sou bom em trabalhar com pessoas.\"", "I'm good at [[1]] with people.", [["working"]], "*Good at* + -ing."),
    MC("e4", "vocabulary", "Na entrevista, perguntam: *What are your strengths?* Qual é a melhor resposta?", "Escolha a opção certa.",
       ["I'm reliable and organized. I always finish my work on time.", "I don't have any strengths.", "I'm twenty-nine and married."], 0,
       "Adjetivos positivos + um exemplo concreto."),
    MC("e5", "vocabulary", "E se perguntarem *What's your biggest weakness?*", "Escolha a opção certa.",
       ["I'm not very patient, but I'm working on it.", "I'm perfect.", "I'm lazy and I hate meetings."], 0,
       "Um ponto fraco real + o que você faz para melhorar."),
    MC("e6", "reading", "O que o currículo nos EUA normalmente NÃO tem?", "Escolha a opção certa.",
       ["Foto e idade.", "Experiência profissional.", "E-mail e telefone."], 0, "Sem foto, idade nem estado civil."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "She always finishes her work on time. She's very ___.", ["reliable", "flexible", "shy"], 0,
       "*Reliable* = confiável."),
    MC("e8", "vocabulary", "O que significa *honest*?", "Be honest in the interview.", ["sincero", "rápido", "elegante"], 0,
       "*Honest* = sincero, honesto (o **h** é mudo)."),
    ORD("e9", "Monte a frase: \"Por que você quer trabalhar com a gente?\"", sentence="t3l5-s14", distractors=["does"]),
    LS("e10", "Qual frase você ouviu?", "t3l5-s9", "choose_text",
       ["He's ambitious. He wants to be a manager one day.", "He's ambitious. He wants to be a manager today.", "He's patient. He wants to be a manager one day."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l5-s10", "choose_translation",
       ["O meu horário é flexível, então eu posso começar às sete.", "O meu horário é fixo: eu começo às sete.", "Eu só posso começar depois das sete."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l5-s8", "dictation", accept=["Bia is creative and organized."], use=P),
]

LESSON = lesson(
    "intermediario-t3-l5", TOPIC, "A entrevista",
    "As perguntas clássicas de uma entrevista de emprego, good at + -ing, adjetivos de personalidade e como funciona uma entrevista nos EUA.",
    ["Responder às perguntas clássicas de entrevista", "Dizer o que você faz bem com good at + -ing",
     "Descrever qualidades e pontos fracos", "Entender o que muda numa entrevista nos EUA"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
