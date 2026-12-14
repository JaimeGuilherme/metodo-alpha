from alpha import *

TOPIC = "intermediario-t15"
LEX = []

SENTENCES = [
    S("t15l2-s1", "Next year, I'm going to take an English exam.", "No ano que vem, vou fazer uma prova de inglês.", highlight=["I'm going to"]),
    S("t15l2-s2", "I'm having a party on the twelfth.", "Vou dar uma festa no dia doze.", highlight=["I'm having"], tts="I'm having a party on the twelfth."),
    S("t15l2-s3", "I think I'll travel more in 2029.", "Acho que vou viajar mais em 2029.", highlight=["I'll"], tts="I think I'll travel more in twenty twenty-nine."),
    S("t15l2-s4", "I might apply for a master's degree.", "Talvez eu me inscreva num mestrado.", highlight=["might"]),
    S("t15l2-s5", "If I had more time, I would learn Spanish.", "Se eu tivesse mais tempo, aprenderia espanhol.", highlight=["If I had", "would"]),
    S("t15l2-s6", "If you could live anywhere, where would you live?", "Se você pudesse morar em qualquer lugar, onde moraria?", highlight=["could", "would"]),
    S("t15l2-s7", "If I pass the exam, I'll get a certificate.", "Se eu passar na prova, vou ganhar um certificado.", highlight=["If I pass", "I'll"]),
    S("t15l2-s8", "My biggest ambition is to open my own studio.", "A minha maior ambição é abrir o meu próprio estúdio."),
    S("t15l2-s9", "Your goals should be realistic.", "As suas metas deveriam ser realistas."),
    S("t15l2-s10", "Health is my first priority next year.", "A saúde é a minha primeira prioridade no ano que vem."),
    S("t15l2-s11", "She's determined to run a marathon in under four hours.", "Ela está determinada a correr uma maratona em menos de quatro horas."),
    S("t15l2-s12", "I lose motivation in February.", "Eu perco a motivação em fevereiro."),
    S("t15l2-s13", "I want to improve my fluency.", "Quero melhorar a minha fluência."),
    S("t15l2-s14", "I'm not sure I can make it, but I'll try.", "Não sei se consigo, mas vou tentar."),
    S("t15l2-s15", "He's going to apply for a job in New York.", "Ele vai se candidatar a um emprego em Nova York."),
    S("t15l2-s16", "If I were you, I'd start with one small goal.", "Se eu fosse você, começaria com uma meta pequena.", highlight=["If I were you"]),
]

SITUATIONS = [
    SIT("t15l2-d1", "Metas para 2029",
        "Quarta-feira, 6 de dezembro. No café da esquina, o grupo escreve as metas para 2029 num guardanapo.",
        [
            L("t15l2-d1-1", "bia", "OK, goals for 2029. Next year, I'm going to take an English exam. If I pass the exam, I'll get a certificate.", "Bom, metas para 2029. No ano que vem, vou fazer uma prova de inglês. Se eu passar na prova, vou ganhar um certificado.", tts="OK, goals for twenty twenty-nine. Next year, I'm going to take an English exam. If I pass the exam, I'll get a certificate."),
            L("t15l2-d1-2", "emma", "Great idea. I want to run a marathon in under four hours. I'm determined to do it.", "Ótima ideia. Eu quero correr uma maratona em menos de quatro horas. Estou determinada a conseguir."),
            L("t15l2-d1-3", "sam", "I might study business at night. My biggest ambition is to open my own restaurant.", "Talvez eu estude negócios à noite. A minha maior ambição é abrir o meu próprio restaurante."),
            L("t15l2-d1-4", "rafa", "Health is my first priority next year. I'm going to cook at home five days a week.", "A saúde é a minha primeira prioridade no ano que vem. Vou cozinhar em casa cinco dias por semana."),
            L("t15l2-d1-5", "emma", "Five days? Your goals should be realistic, Rafa. Everybody loses motivation in February.", "Cinco dias? As suas metas deveriam ser realistas, Rafa. Todo mundo perde a motivação em fevereiro."),
            L("t15l2-d1-6", "rafa", "I'm not sure I can make it, but I'll try. And don't forget: I'm having a party on the twelfth!", "Não sei se consigo, mas vou tentar. E não esqueçam: vou dar uma festa no dia doze!", tts="I'm not sure I can make it, but I'll try. And don't forget: I'm having a party on the twelfth!"),
        ], 3),
    SIT("t15l2-d2", "E se…?",
        "No mesmo café. A Linda chega e entra no jogo do \"e se\".",
        [
            L("t15l2-d2-1", "linda", "What are you doing? Making lists?", "O que vocês estão fazendo? Listas?"),
            L("t15l2-d2-2", "bia", "Goals for next year. Linda, if you could live anywhere, where would you live?", "Metas para o ano que vem. Linda, se você pudesse morar em qualquer lugar, onde moraria?"),
            L("t15l2-d2-3", "linda", "Chicago, of course. But if I had more time, I would learn Spanish. Sam's mother speaks so fast!", "Chicago, claro. Mas se eu tivesse mais tempo, aprenderia espanhol. A mãe do Sam fala tão rápido!"),
            L("t15l2-d2-4", "sam", "If I were you, I'd start with one small goal. Ten minutes a day.", "Se eu fosse você, começaria com uma meta pequena. Dez minutos por dia."),
            L("t15l2-d2-5", "linda", "Good advice. And you, Bia? I want to improve my fluency too, you know. In Spanish!", "Bom conselho. E você, Bia? Eu também quero melhorar a minha fluência, sabe. Em espanhol!"),
            L("t15l2-d2-6", "bia", "I think I'll travel more in 2029. Maybe Japan. And Tom says Rafa's friend is going to apply for a job in New York.", "Acho que vou viajar mais em 2029. Talvez o Japão. E o Tom diz que um amigo do Rafa vai se candidatar a um emprego em Nova York.", tts="I think I'll travel more in twenty twenty-nine. Maybe Japan. And Tom says Rafa's friend is going to apply for a job in New York."),
        ], 3),
]

VOCAB = [
    V("v3-ambition", "ambition", "ambição, grande objetivo", "substantivo", "æmˈbɪʃən", "t15l2-s8", note="Adjetivo: *ambitious* (T3)."),
    V("v3-realistic", "realistic", "realista", "adjetivo", "ˌriːəˈlɪstɪk", "t15l2-s9"),
    V("v3-priority", "priority", "prioridade", "substantivo", "praɪˈɔːrəti", "t15l2-s10"),
    V("v3-determined", "determined", "determinado, decidido", "adjetivo", "dɪˈtɝːmɪnd", "t15l2-s11", note="*determined to* + verbo."),
    V("v3-motivation", "motivation", "motivação", "substantivo", "ˌmoʊtəˈveɪʃən", "t15l2-s12"),
    V("v3-fluency", "fluency", "fluência", "substantivo", "ˈfluːənsi", "t15l2-s13", note="Adjetivo: *fluent* (T1)."),
    V("v3-make-it", "make it", "conseguir (chegar a tempo, alcançar)", "expressão", "ˈmeɪk ɪt", "t15l2-s14"),
    V("v3-business", "business", "negócios, empresa", "substantivo", "ˈbɪznəs", "t15l2-d1-3"),
    V("v3-certificate", "certificate", "certificado", "substantivo", "sɚˈtɪfɪkət", "t15l2-s7"),
    V("v3-masters-degree", "master's degree", "mestrado", "substantivo", "ˈmæstɚz dɪˌɡriː", "t15l2-s4"),
]

GRAMMAR = [
    G("g-futuros-cond", "Futuros e condicionais juntos", 10, [
        T("Para falar do ano que vem, escolha o futuro pela **certeza** e pelo **tipo de plano**, e o condicional pela **chance real**:"),
        TB(["Forma", "Uso", "Exemplo"],
           [["going to", "plano já decidido", "Next year, I'm going to take an English exam."],
            ["present continuous", "compromisso marcado", "I'm having a party on the twelfth."],
            ["will", "decisão na hora, previsão", "I think I'll travel more in 2029."],
            ["might", "possibilidade", "I might apply for a master's degree."],
            ["1º condicional", "chance real", "If I pass the exam, I'll get a certificate."],
            ["2º condicional", "hipótese, sonho", "If I had more time, I would learn Spanish."]]),
        EX("t15l2-s1"), EX("t15l2-s2"), EX("t15l2-s4"), EX("t15l2-s7"), EX("t15l2-s5"), EX("t15l2-s16"),
        WARN("✗ *If I will pass the exam…* → ✓ *If I pass the exam, I'll…*\n\n✗ *If I would have more time…* → ✓ *If I had more time, I would…*\n\n"
             "O 3º condicional (*If I had known…*) fica para o B2: no B1, use o 1º e o 2º."),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-metas", "Metas e ambições", 4, [
        T("Para falar de metas: *ambition*, *priority*, *realistic*, *determined to*, *motivation*, *apply for*, *make it*."),
        EX("t15l2-s8"), EX("t15l2-s9"), EX("t15l2-s11"), EX("t15l2-s14"),
        CULT("Nos EUA, as *New Year's resolutions* são uma tradição, e muita gente desiste delas em fevereiro. Uma dica comum é escrever metas pequenas e realistas, com prazo, em vez de uma lista enorme."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "If I pass the exam, I ___ a certificate.", ["will get", "would get", "got"], 0, "1º condicional: *If* + presente, *will*."),
    MC("e2", "grammar", "Complete a frase.", "If I ___ more time, I would learn Spanish.", ["had", "have", "would have"], 0, "2º condicional: *If* + passado, *would*."),
    MC("e3", "grammar", "Compromisso marcado: qual frase é melhor?", "Escolha a opção certa.", ["I'm having a party on the twelfth.", "I have a party on the twelfth tomorrow.", "I would have a party on the twelfth."], 0, "Compromisso marcado: *present continuous*."),
    FB("e4", "grammar", "Complete: \"Se eu fosse você, começaria com uma meta pequena.\"", "If I [[1]] you, I'd start with one small goal.", [["were", "was"]], "*If I were you*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["If I pass the exam, I'll get a certificate.", "If I will pass the exam, I'll get a certificate.", "If I would pass the exam, I get a certificate."], 0, "Sem *will* depois de *if*."),
    MC("e6", "vocabulary", "O que significa *make it*?", "I'm not sure I can make it, but I'll try.", ["conseguir", "fazer isso", "desistir"], 0, "*Make it* = conseguir."),
    MC("e7", "vocabulary", "O que significa *apply for*?", "He's going to apply for a job in New York.", ["candidatar-se a", "desistir de", "pedir desculpas por"], 0, "*Apply for* = candidatar-se."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Your goals should be ___.", ["realistic", "priority", "motivation"], 0, "*Realistic* = realista."),
    ORD("e9", "Monte a frase: \"Não sei se consigo, mas vou tentar.\"", sentence="t15l2-s14", distractors=["do"]),
    LS("e10", "Qual frase você ouviu?", "t15l2-s6", "choose_text",
       ["If you could live anywhere, where would you live?", "If you can live anywhere, where will you live?", "Where do you live now?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t15l2-s10", "choose_translation",
       ["A saúde é a minha primeira prioridade no ano que vem.", "A saúde foi a minha prioridade este ano.", "O trabalho é a minha prioridade no ano que vem."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t15l2-s13", "dictation", accept=["I want to improve my fluency."], use=P),
]

LESSON = lesson(
    "intermediario-t15-l2", TOPIC, "Planos para 2029",
    "Os futuros do B1 (going to, present continuous, will, might) com o 1º e o 2º condicional para falar de metas e sonhos para o ano que vem.",
    ["Escolher o futuro pela certeza e pelo tipo de plano", "Usar o 1º condicional para chances reais",
     "Usar o 2º condicional para hipóteses", "Falar de metas e ambições"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
