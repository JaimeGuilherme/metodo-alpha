from alpha import *

TOPIC = "intermediario-t9"
LEX = ["repaired", "installed"]

SENTENCES = [
    S("t9l4-s1", "I had my hair cut yesterday.", "Cortei o cabelo ontem (no salão).", literal="Eu tive o meu cabelo cortado ontem.", highlight=["had my hair cut"]),
    S("t9l4-s2", "We're having the kitchen painted next week.", "Vamos mandar pintar a cozinha semana que vem.", highlight=["having the kitchen painted"]),
    S("t9l4-s3", "She gets her car checked every year.", "Ela leva o carro para revisão todo ano.", highlight=["gets her car checked"]),
    S("t9l4-s4", "Where did you get your bike fixed?", "Onde você mandou consertar a bicicleta?", highlight=["get your bike fixed"]),
    S("t9l4-s5", "I need to have my laptop repaired.", "Preciso mandar consertar o meu notebook.", highlight=["have my laptop repaired"]),
    S("t9l4-s6", "They had a new door installed.", "Eles mandaram instalar uma porta nova.", highlight=["had a new door installed"]),
    S("t9l4-s7", "I love your haircut!", "Adorei o seu corte de cabelo!"),
    S("t9l4-s8", "My hairdresser is on vacation.", "O meu cabeleireiro está de férias."),
    S("t9l4-s9", "The mechanic says the brakes are old.", "O mecânico diz que os freios estão velhos."),
    S("t9l4-s10", "We have a flat tire.", "Estamos com um pneu furado."),
    S("t9l4-s11", "There's a leak under the sink.", "Tem um vazamento embaixo da pia."),
    S("t9l4-s12", "Call a plumber!", "Chama um encanador!"),
    S("t9l4-s13", "I took my suit to the dry cleaner.", "Levei o meu terno à lavanderia."),
    S("t9l4-s14", "How much does it cost to repair it?", "Quanto custa para consertar?"),
    S("t9l4-s15", "Can you install the app for me?", "Você pode instalar o aplicativo para mim?"),
    S("t9l4-s16", "I cut my hair myself last year. Never again!", "Eu mesmo cortei o meu cabelo no ano passado. Nunca mais!"),
]

SITUATIONS = [
    SIT("t9l4-d1", "Cabelo novo",
        "Segunda-feira, 7 de agosto. A Bia chega ao café com um corte de cabelo novo.",
        [
            L("t9l4-d1-1", "emma", "Bia! I love your haircut!", "Bia! Adorei o seu corte de cabelo!"),
            L("t9l4-d1-2", "bia", "Thanks! I had my hair cut on Saturday. It's much shorter, isn't it?", "Valeu! Cortei o cabelo no sábado. Está bem mais curto, né?"),
            L("t9l4-d1-3", "emma", "Yes, and it looks great. Where did you have it done?", "Sim, e ficou ótimo. Onde você fez?"),
            L("t9l4-d1-4", "bia", "At a small place in Pilsen. My hairdresser is on vacation.", "Num lugar pequeno em Pilsen. O meu cabeleireiro está de férias."),
            L("t9l4-d1-5", "emma", "I need to get my hair cut too. Last year I cut my hair myself. Never again!", "Também preciso cortar o cabelo. No ano passado eu mesma cortei o meu. Nunca mais!"),
            L("t9l4-d1-6", "bia", "Ha! And what about your bike? Did you get it fixed after the race?", "Rá! E a sua bicicleta? Você mandou consertar depois da prova?"),
            L("t9l4-d1-7", "emma", "Yes, I had the brakes changed. The mechanic said they were very old.", "Sim, mandei trocar os freios. O mecânico disse que estavam muito velhos."),
        ], 3),
    SIT("t9l4-d2", "Vazamento no studio",
        "Quinta-feira, 10 de agosto, à noite. O Rafa encontra água no chão do banheiro e liga para o Tom.",
        [
            L("t9l4-d2-1", "rafa", "Tom, there's water on the bathroom floor. I think there's a leak under the sink.", "Tom, tem água no chão do banheiro. Acho que tem um vazamento embaixo da pia."),
            L("t9l4-d2-2", "tom", "Did you call your landlord?", "Você ligou para o seu senhorio?"),
            L("t9l4-d2-3", "rafa", "Yes, but he didn't answer. Should I call a plumber?", "Liguei, mas ele não atendeu. Devo chamar um encanador?"),
            L("t9l4-d2-4", "tom", "First, close the water under the sink. Then call a plumber. The landlord has to pay for it.", "Primeiro, fecha o registro embaixo da pia. Depois chama um encanador. O senhorio tem que pagar."),
            L("t9l4-d2-5", "rafa", "OK. We had the kitchen painted in May, and now this!", "Tá. A gente mandou pintar a cozinha em maio, e agora isso!"),
            L("t9l4-d2-6", "tom", "Last year we had a new door installed, and it was so bad that we had it repaired twice.", "No ano passado a gente mandou instalar uma porta nova, e ficou tão ruim que mandamos consertar duas vezes."),
            L("t9l4-d2-7", "rafa", "That's not helping, Tom!", "Isso não está ajudando, Tom!"),
            L("t9l4-d2-8", "tom", "Sorry! Calm down. Send me the plumber's number, and I'll come over.", "Desculpa! Calma. Me manda o número do encanador, que eu vou aí."),
        ], 3),
]

VOCAB = [
    V("v3-haircut", "haircut", "corte de cabelo", "substantivo", "ˈherkʌt", "t9l4-s7"),
    V("v3-hairdresser", "hairdresser", "cabeleireiro(a)", "substantivo", "ˈherdresɚ", "t9l4-s8", note="Barbeiro: *barber*."),
    V("v3-repair", "repair", "consertar; conserto", "verbo", "rɪˈper", "t9l4-s14", note="Mais formal que *fix*."),
    V("v3-install", "install", "instalar", "verbo", "ɪnˈstɔːl", "t9l4-s15"),
    V("v3-brakes", "brakes", "freios", "substantivo", "breɪks", "t9l4-s9"),
    V("v3-tire", "tire", "pneu", "substantivo", "taɪɚ", "t9l4-s10", note="*A flat tire* = um pneu furado. No inglês britânico: *tyre*."),
    V("v3-leak", "leak", "vazamento; vazar", "substantivo", "liːk", "t9l4-s11"),
    V("v3-sink", "sink", "pia", "substantivo", "sɪŋk", "t9l4-s11"),
    V("v3-plumber", "plumber", "encanador", "substantivo", "ˈplʌmɚ", "t9l4-s12", note="O *b* é mudo: \"PLÂ-mer\"."),
    V("v3-dry-cleaner", "dry cleaner", "lavanderia (a seco)", "substantivo", "ˌdraɪ ˈkliːnɚ", "t9l4-s13", note="Lavanderia de autoatendimento: *laundromat*."),
]

GRAMMAR = [
    G("g-have-done", "have / get something done", 9, [
        T("Quando **outra pessoa** faz o serviço para você (e normalmente você paga), use:\n\n"
          "**have / get** + objeto + **particípio**\n\n"
          "- *I had my hair cut.* (o cabeleireiro cortou)\n- *She gets her car checked every year.*\n- *We're having the kitchen painted.*\n\n"
          "*Get* é um pouco mais informal. O verbo *have/get* muda de tempo; o particípio fica igual. "
          "Particípios comuns: *cut, fixed, repaired, installed, painted, checked, done*."),
        PAT("Estrutura", "have / get", "<objeto>", "<particípio>"),
        TB(["Tempo", "Exemplo"],
           [["presente", "She gets her car checked every year."], ["passado", "I had my hair cut yesterday."],
            ["contínuo (plano)", "We're having the kitchen painted next week."], ["com need to", "I need to have my laptop repaired."],
            ["pergunta", "Where did you get your bike fixed?"]]),
        EX("t9l4-s1"), EX("t9l4-s2"), EX("t9l4-s3"), EX("t9l4-s4"),
        WARN("✗ *I cut my hair yesterday.* (no salão) → ✓ *I had my hair cut yesterday.* (*I cut my hair* = eu mesmo cortei)\n\n"
             "✗ *I had cut my hair.* → ✓ *I had my hair cut.* (o objeto vem antes do particípio)"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-consertos", "Consertos, cabelo e carro", 4, [
        T("Serviços do dia a dia: *hairdresser* (cabelo), *mechanic* (carro, *brakes*, *tire*), *plumber* (*leak*), *dry cleaner* (roupa)."),
        EX("t9l4-s9"), EX("t9l4-s10"), EX("t9l4-s11"), EX("t9l4-s16"),
        CULT("Nos EUA, quem aluga apartamento chama o *landlord* (ou o síndico do prédio, *super*) para vazamentos e consertos. Em geral, o inquilino não paga o encanador."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Você foi ao salão. O que diz?", "Escolha a frase certa.",
       ["I had my hair cut.", "I cut my hair.", "I had cut my hair."], 0, "Outra pessoa cortou: *have + objeto + particípio*."),
    MC("e2", "grammar", "Complete a frase.", "She gets her car ___ every year.", ["checked", "check", "checking"], 0, "Particípio: *checked*."),
    MC("e3", "grammar", "Complete a frase.", "We're having the kitchen ___ next week.", ["painted", "paint", "to paint"], 0, "Particípio: *painted*."),
    FB("e4", "grammar", "Complete: \"Preciso mandar consertar o meu notebook.\"", "I need to have my laptop [[1]].", [["repaired", "fixed"]], "*have* + objeto + particípio."),
    MC("e5", "grammar", "Qual pergunta está correta?", "Escolha a opção certa.",
       ["Where did you get your bike fixed?", "Where did you get fixed your bike?", "Where did you fixed your bike?"], 0, "Objeto antes do particípio."),
    MC("e6", "vocabulary", "Quem você chama para um vazamento?", "There's a leak under the sink.", ["a plumber", "a hairdresser", "a mechanic"], 0, "*Plumber* = encanador."),
    MC("e7", "vocabulary", "O que é *a flat tire*?", "We have a flat tire.", ["um pneu furado", "um freio velho", "um carro parado"], 0, "*Flat tire* = pneu furado."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "I love your ___!", ["haircut", "hairdresser", "brakes"], 0, "*Haircut* = corte de cabelo."),
    ORD("e9", "Monte a frase: \"Cortei o cabelo ontem (no salão).\"", sentence="t9l4-s1", distractors=["have"]),
    LS("e10", "Qual frase você ouviu?", "t9l4-s6", "choose_text",
       ["They had a new door installed.", "They installed a new door.", "They had a new window installed."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l4-s13", "choose_translation",
       ["Levei o meu terno à lavanderia.", "Lavei o meu terno em casa.", "Comprei um terno novo."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l4-s12", "dictation", accept=["Call a plumber!", "Call a plumber."], use=P),
]

LESSON = lesson(
    "intermediario-t9-l4", TOPIC, "Mandei consertar",
    "have/get something done para serviços feitos por outra pessoa (cabelo, carro, consertos), a diferença entre I cut my hair e I had my hair cut e o vocabulário de serviços.",
    ["Usar have/get + objeto + particípio", "Diferenciar I cut my hair e I had my hair cut",
     "Falar de consertos, cabelo e carro", "Pedir e contratar serviços"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
