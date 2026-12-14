from alpha import *

TOPIC = "intermediario-t8"
LEX = ["ought"]

SENTENCES = [
    S("t8l2-s1", "You ought to sleep more.", "Você deveria dormir mais.", highlight=["ought to"]),
    S("t8l2-s2", "You'd better go to bed early tonight.", "É melhor você ir para a cama cedo hoje.", highlight=["'d better"]),
    S("t8l2-s3", "You'd better not drink coffee after six.", "É melhor você não tomar café depois das seis.", highlight=["'d better not"]),
    S("t8l2-s4", "It's a good idea to take a short walk at lunch.", "É uma boa ideia fazer uma caminhada curta no almoço.", highlight=["It's a good idea to"]),
    S("t8l2-s5", "Calm down. Everything will be fine.", "Calma. Vai dar tudo certo.", highlight=["Calm down"]),
    S("t8l2-s6", "Breathe slowly and count to ten.", "Respire devagar e conte até dez."),
    S("t8l2-s7", "Take a deep breath.", "Respire fundo.", literal="Dê uma respiração profunda."),
    S("t8l2-s8", "Meditation helps me a lot.", "A meditação me ajuda muito."),
    S("t8l2-s9", "It's hard to find a balance between work and life.", "É difícil achar um equilíbrio entre o trabalho e a vida."),
    S("t8l2-s10", "I need a new morning routine.", "Preciso de uma rotina nova de manhã."),
    S("t8l2-s11", "A short nap after lunch is great.", "Um cochilo curto depois do almoço é ótimo."),
    S("t8l2-s12", "He's in a bad mood today.", "Ele está de mau humor hoje."),
    S("t8l2-s13", "You ought to eat less sugar.", "Você deveria comer menos açúcar."),
    S("t8l2-s14", "Do you take any vitamins?", "Você toma alguma vitamina?"),
    S("t8l2-s15", "You shouldn't look at your phone in bed.", "Você não deveria olhar o celular na cama."),
    S("t8l2-s16", "We'd better leave now, or we'll be late.", "É melhor a gente sair agora, senão vai se atrasar."),
]

SITUATIONS = [
    SIT("t8l2-d1", "A apresentação do Rafa",
        "Terça-feira, 20 de junho, à noite. O Rafa vai apresentar um projeto grande amanhã e está nervoso. Ele liga para a Bia.",
        [
            L("t8l2-d1-1", "rafa", "I can't sleep. The presentation is at nine, and I'm so nervous.", "Não consigo dormir. A apresentação é às nove, e eu estou tão nervoso."),
            L("t8l2-d1-2", "bia", "Calm down. You've practiced a lot. You know everything.", "Calma. Você treinou muito. Você sabe tudo."),
            L("t8l2-d1-3", "rafa", "I know, but I can't relax.", "Eu sei, mas não consigo relaxar."),
            L("t8l2-d1-4", "bia", "Take a deep breath. Breathe slowly and count to ten.", "Respira fundo. Respira devagar e conta até dez."),
            L("t8l2-d1-5", "rafa", "OK… That's a little better.", "Tá… Melhorou um pouco."),
            L("t8l2-d1-6", "bia", "And you'd better not look at your presentation again. Turn off your laptop.", "E é melhor você não olhar a apresentação de novo. Desliga o notebook."),
            L("t8l2-d1-7", "rafa", "You're right. What more should I do?", "Você tem razão. O que mais eu devo fazer?"),
            L("t8l2-d1-8", "bia", "You ought to eat a good breakfast. And it's a good idea to arrive early.", "Você deveria tomar um bom café da manhã. E é uma boa ideia chegar cedo."),
            L("t8l2-d1-9", "rafa", "Thanks, Bia. You're better than meditation.", "Valeu, Bia. Você é melhor que meditação."),
        ], 3),
    SIT("t8l2-d2", "Tempo para descansar",
        "Quinta-feira, 22 de junho. A Linda, já aposentada, encontra o Tom saindo do escritório às oito da noite.",
        [
            L("t8l2-d2-1", "linda", "Tom! You're leaving work at eight? You look very tired.", "Tom! Você está saindo do trabalho às oito? Você parece muito cansado."),
            L("t8l2-d2-2", "tom", "I am. And I'm in a bad mood. Too many meetings.", "Estou. E de mau humor. Reuniões demais."),
            L("t8l2-d2-3", "linda", "You ought to find a better balance between work and life.", "Você deveria achar um equilíbrio melhor entre o trabalho e a vida."),
            L("t8l2-d2-4", "tom", "I know. I don't have time for anything.", "Eu sei. Não tenho tempo para nada."),
            L("t8l2-d2-5", "linda", "It's a good idea to take a short walk at lunch. I do that every day now.", "É uma boa ideia fazer uma caminhada curta no almoço. Eu faço isso todo dia agora."),
            L("t8l2-d2-6", "tom", "You're retired, Linda! You can take a nap after lunch too.", "Você está aposentada, Linda! Pode até cochilar depois do almoço."),
            L("t8l2-d2-7", "linda", "And I do! But really, you'd better slow down, or you'll get sick.", "E eu cochilo! Mas, falando sério, é melhor você ir mais devagar, senão vai ficar doente."),
            L("t8l2-d2-8", "tom", "OK, OK. Starting tomorrow: a walk at lunch and no emails after six.", "Tá, tá. A partir de amanhã: caminhada no almoço e nada de e-mail depois das seis."),
        ], 3),
]

VOCAB = [
    V("v3-calm-down", "calm down", "acalmar(-se)", "phrasal verb", "ˌkɑːm ˈdaʊn", "t8l2-s5",
      note="*Calm down!* sozinho pode soar rude numa discussão; com carinho, funciona: *Calm down, everything will be fine.*", tags=["phrasal-verb"]),
    V("v3-breathe", "breathe", "respirar", "verbo", "briːð", "t8l2-s6", note="Verbo com *e* final e som de *th* sonoro. O substantivo é *breath*."),
    V("v3-breath", "breath", "respiração, fôlego", "substantivo", "breθ", "t8l2-s7", note="*Take a deep breath* = respire fundo. *Out of breath* = sem fôlego."),
    V("v3-meditation", "meditation", "meditação", "substantivo", "ˌmedɪˈteɪʃən", "t8l2-s8"),
    V("v3-balance", "balance", "equilíbrio", "substantivo", "ˈbæləns", "t8l2-s9", note="*Work-life balance* = equilíbrio entre trabalho e vida pessoal."),
    V("v3-routine", "routine", "rotina", "substantivo", "ruːˈtiːn", "t8l2-s10", note="Pronúncia: \"ru-TÍN\"."),
    V("v3-nap", "nap", "cochilo", "substantivo", "næp", "t8l2-s11", note="*Take a nap* = tirar um cochilo."),
    V("v3-mood", "mood", "humor (estado de espírito)", "substantivo", "muːd", "t8l2-s12", note="*In a good/bad mood* = de bom/mau humor."),
    V("v3-count", "count", "contar (números)", "verbo", "kaʊnt", "t8l2-s6", note="Contar uma história é *tell*. *Count to ten* = contar até dez."),
    V("v3-vitamin", "vitamin", "vitamina", "substantivo", "ˈvaɪtəmɪn", "t8l2-s14", note="No inglês americano: \"VÁI-ta-min\"."),
]

GRAMMAR = [
    G("g-ought-better", "Conselhos: ought to, had better, It's a good idea to", 8, [
        T("Você já conhece *should* (A2). No B1, mais três jeitos de aconselhar:\n\n"
          "- **ought to** + verbo = *should*, um pouco mais formal → *You ought to sleep more.*\n"
          "- **had better** ('d better) + verbo **sem *to*** = é melhor (senão algo ruim acontece) → *You'd better go to bed early.*\n"
          "- **It's a good idea to** + verbo = sugestão suave → *It's a good idea to take a short walk.*"),
        TB(["Forma", "Negativa", "Força"],
           [["You ought to sleep more.", "You ought not to drink so much coffee.", "conselho"],
            ["You'd better go now.", "You'd better not be late.", "aviso (tem consequência)"],
            ["It's a good idea to rest.", "It isn't a good idea to work late.", "sugestão"]]),
        EX("t8l2-s1"), EX("t8l2-s2"), EX("t8l2-s3"), EX("t8l2-s4"),
        WARN("✗ *You had better to go to bed.* → ✓ *You had better go to bed.*\n\n✗ *You ought sleep more.* → ✓ *You ought to sleep more.*\n\n"
             "✗ *You'd better don't drink coffee.* → ✓ *You'd better not drink coffee.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-bem-estar", "Bem-estar e calm down", 4, [
        T("Para acalmar alguém: *Calm down. Take a deep breath. Breathe slowly.*\n\n"
          "Atenção à dupla **breathe** (verbo, \"BRÍDH\") × **breath** (substantivo, \"BRÉTH\")."),
        EX("t8l2-s5"), EX("t8l2-s6"), EX("t8l2-s7"), EX("t8l2-s9"),
        TIP("*'d better* soa mais forte que *should*: quase um aviso. Com um chefe ou desconhecido, prefira *It's a good idea to…* ou *You might want to…*."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete o conselho.", "You ___ sleep more.", ["ought to", "ought", "had better to"], 0, "*Ought to* + verbo."),
    MC("e2", "grammar", "Complete o aviso.", "You'd better ___ to bed early tonight.", ["go", "to go", "going"], 0, "*'d better* + verbo sem *to*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["You'd better not drink coffee after six.", "You'd better don't drink coffee after six.", "You had better to not drink coffee."], 0, "Negativa: *'d better not*."),
    FB("e4", "grammar", "Complete: \"É uma boa ideia fazer uma caminhada curta.\"", "It's a good idea [[1]] take a short walk.", [["to"]], "*It's a good idea to* + verbo."),
    MC("e5", "grammar", "Qual frase é um aviso com consequência?", "Escolha a opção certa.",
       ["We'd better leave now, or we'll be late.", "It's a good idea to rest.", "Meditation helps me a lot."], 0, "*'d better… or…* mostra a consequência."),
    MC("e6", "vocabulary", "Qual palavra é o verbo \"respirar\"?", "___ slowly and count to ten.", ["Breathe", "Breath", "Bread"], 0, "Verbo: *breathe*."),
    MC("e7", "vocabulary", "O que significa *in a bad mood*?", "He's in a bad mood today.", ["de mau humor", "doente", "com sono"], 0, "*Mood* = humor."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "A short ___ after lunch is great.", ["nap", "routine", "balance"], 0, "*Nap* = cochilo."),
    ORD("e9", "Monte a frase: \"É melhor você ir para a cama cedo hoje.\"", sentence="t8l2-s2", distractors=["to"]),
    LS("e10", "Qual frase você ouviu?", "t8l2-s16", "choose_text",
       ["We'd better leave now, or we'll be late.", "We'd rather leave now, or we'll be late.", "We left now, so we weren't late."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t8l2-s9", "choose_translation",
       ["É difícil achar um equilíbrio entre o trabalho e a vida.", "É fácil separar o trabalho da vida.", "O trabalho é mais difícil que a vida."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l2-s14", "dictation", accept=["Do you take any vitamins?"], use=P),
]

LESSON = lesson(
    "intermediario-t8-l2", TOPIC, "Melhor você…",
    "Conselhos com ought to, had better e It's a good idea to, o vocabulário de bem-estar (breathe, balance, routine, mood) e o phrasal verb calm down.",
    ["Aconselhar com ought to e It's a good idea to", "Avisar com had better (sem to)",
     "Fazer a negativa: ought not to, 'd better not", "Falar de bem-estar e usar calm down"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
