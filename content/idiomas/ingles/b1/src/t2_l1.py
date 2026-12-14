from alpha import *

TOPIC = "intermediario-t2"
LEX = ["hadn't", "forgotten"]

SENTENCES = [
    S("t2l1-s1", "When I got to the station, the train had already left.", "Quando eu cheguei à estação, o trem já tinha saído.",
      highlight=["had already left"], note="Primeiro o trem saiu; depois eu cheguei. O que aconteceu **antes** vai para o *past perfect*."),
    S("t2l1-s2", "By the time Rafa got to the office, the manager had gone to lunch.", "Quando o Rafa chegou ao escritório, o gerente já tinha saído para almoçar.",
      highlight=["By the time", "had gone"]),
    S("t2l1-s3", "I hadn't seen snow before I moved to Chicago.", "Eu nunca tinha visto neve antes de me mudar para Chicago.", highlight=["hadn't seen"]),
    S("t2l1-s4", "Had you ever been to Chicago before 2026?", "Você já tinha estado em Chicago antes de 2026?",
      tts="Had you ever been to Chicago before twenty twenty-six?", highlight=["Had", "been"]),
    S("t2l1-s5", "The bus broke down in the snow.", "O ônibus quebrou na neve.", highlight=["broke down"]),
    S("t2l1-s6", "Tom's car broke down, so he called a tow truck.", "O carro do Tom quebrou, então ele chamou um guincho."),
    S("t2l1-s7", "The mechanic fixed the battery in ten minutes.", "O mecânico consertou a bateria em dez minutos."),
    S("t2l1-s8", "We had a flat tire on the way to the airport.", "O nosso pneu furou no caminho para o aeroporto.", literal="Nós tivemos um pneu furado…"),
    S("t2l1-s9", "There was a long delay because of the snow.", "Houve um atraso longo por causa da neve."),
    S("t2l1-s10", "They canceled the meeting because of the storm.", "Eles cancelaram a reunião por causa da tempestade.",
      note="No americano, *canceled* com um *l*; no britânico, *cancelled*."),
    S("t2l1-s11", "I was in a rush, and I forgot my résumé.", "Eu estava com pressa e esqueci o meu currículo."),
    S("t2l1-s12", "Don't panic! We still have time.", "Não entre em pânico! Ainda temos tempo."),
    S("t2l1-s13", "It was an unexpected problem.", "Foi um problema inesperado."),
    S("t2l1-s14", "When we got to the theater, the movie had already started.", "Quando chegamos ao cinema, o filme já tinha começado."),
    S("t2l1-s15", "Had she left when you called?", "Ela já tinha saído quando você ligou?"),
    S("t2l1-s16", "Rafa had never been so nervous before an interview.", "O Rafa nunca tinha ficado tão nervoso antes de uma entrevista."),
]

SITUATIONS = [
    SIT("t2l1-d1", "A entrevista do Rafa",
        "Terça-feira, 18 de janeiro de 2028. O Rafa liga para a Bia depois da entrevista de emprego.",
        [
            L("t2l1-d1-1", "bia", "So? How was the interview?", "E aí? Como foi a entrevista?"),
            L("t2l1-d1-2", "rafa", "A nightmare! The bus broke down in the snow.", "Um pesadelo! O ônibus quebrou na neve.",
              note="*Nightmare* é pesadelo; aqui, no sentido de \"foi horrível\"."),
            L("t2l1-d1-3", "bia", "Oh, no! Were you late?", "Ah, não! Você se atrasou?"),
            L("t2l1-d1-4", "rafa", "Yes. By the time I got to the office, the manager had gone to lunch.", "Sim. Quando eu cheguei ao escritório, o gerente já tinha saído para almoçar."),
            L("t2l1-d1-5", "bia", "Did you wait?", "Você esperou?"),
            L("t2l1-d1-6", "rafa", "For an hour. And then I saw that I had forgotten my résumé!", "Por uma hora. E aí eu vi que tinha esquecido o meu currículo!"),
            L("t2l1-d1-7", "bia", "Don't panic. What happened in the end?", "Calma. O que aconteceu no fim?"),
            L("t2l1-d1-8", "rafa", "She came back, and the interview went well. She had read my résumé online!", "Ela voltou, e a entrevista foi bem. Ela já tinha lido o meu currículo pela internet!"),
        ], 3),
    SIT("t2l1-d2", "Um fim de semana de azar",
        "Segunda-feira, 7 de fevereiro. No escritório, a Emma pergunta ao Tom sobre o fim de semana.",
        [
            L("t2l1-d2-1", "emma", "How was your weekend, Tom?", "Como foi o seu fim de semana, Tom?"),
            L("t2l1-d2-2", "tom", "Terrible. We had a flat tire on the way to my parents' house.", "Horrível. O pneu furou no caminho para a casa dos meus pais."),
            L("t2l1-d2-3", "emma", "In the snow? With the kids?", "Na neve? Com as crianças?"),
            L("t2l1-d2-4", "tom", "Yes. And then the car broke down too.", "É. E depois o carro quebrou também."),
            L("t2l1-d2-5", "emma", "What did you do?", "O que vocês fizeram?"),
            L("t2l1-d2-6", "tom", "I called a tow truck, but there was a long delay.", "Eu chamei um guincho, mas houve um atraso longo."),
            L("t2l1-d2-7", "emma", "Had you checked the car before the trip?", "Você tinha revisado o carro antes da viagem?"),
            L("t2l1-d2-8", "tom", "No, I hadn't. Next time, I'll take it to the mechanic first.", "Não. Da próxima vez, vou levar o carro ao mecânico antes."),
        ], 3),
]

VOCAB = [
    V("v3-break-down", "break down", "quebrar, enguiçar (máquina, carro)", "phrasal verb", "ˌbreɪk ˈdaʊn", "t2l1-s5",
      note="Intransitivo: *The car broke down*. Para objetos que quebram em pedaços, use *break* (A2). *Break down* também é \"desabar\" (chorar)."
      , tags=["phrasal-verb"]),
    V("v3-mechanic", "mechanic", "mecânico", "substantivo", "məˈkænɪk", "t2l1-s7"),
    V("v3-flat-tire", "flat tire", "pneu furado", "substantivo", "ˌflæt ˈtaɪɚ", "t2l1-s8", note="*Have a flat tire* = furar o pneu. Britânico: *flat tyre*."),
    V("v3-tow-truck", "tow truck", "guincho", "substantivo", "ˈtoʊ trʌk", "t2l1-s6"),
    V("v3-delay", "delay", "atraso", "substantivo", "dɪˈleɪ", "t2l1-s9", note="Também é verbo: *The flight was delayed* (estrutura que você verá no T5)."),
    V("v3-cancel", "cancel", "cancelar", "verbo", "ˈkænsəl", "t2l1-s10"),
    V("v3-rush", "rush", "pressa, correria", "substantivo", "rʌʃ", "t2l1-s11", note="*Be in a rush* = estar com pressa. *Rush hour* = horário de pico."),
    V("v3-panic", "panic", "entrar em pânico; pânico", "verbo", "ˈpænɪk", "t2l1-s12", note="*Don't panic!* No passado e no -ing, ganha um *k*: *panicked*, *panicking*."),
    V("v3-unexpected", "unexpected", "inesperado", "adjetivo", "ˌʌnɪkˈspektɪd", "t2l1-s13"),
    V("v3-nightmare", "nightmare", "pesadelo", "substantivo", "ˈnaɪtmer", "t2l1-d1-2"),
    V("v3-on-the-way", "on the way (to)", "no caminho (para)", "expressão", "ɑːn ðə ˈweɪ", "t2l1-s8",
      note="*On the way to the airport* = a caminho do aeroporto. *On my way!* = estou a caminho!"),
    V("v3-by-the-time", "by the time", "quando (até o momento em que)", "expressão", "baɪ ðə ˈtaɪm", "t2l1-s2",
      note="Mostra que algo já tinha acontecido **antes** de outro momento: *By the time I arrived, she had left*."),
]

GRAMMAR = [
    G("g-past-perfect", "Past perfect: o que já tinha acontecido", 7, [
        T("Quando você conta uma história no passado e precisa voltar **mais um passo** no tempo, use o *past perfect*: "
          "**had** + particípio (o mesmo do *present perfect*). Em português, é o \"tinha + particípio\": *tinha saído*, *tinha visto*.\n\n"
          "*Had* é igual para todas as pessoas e quase sempre vira **'d** na fala: *I'd left*, *she'd gone*."),
        TB(["Forma", "Exemplo"],
           [["afirmativa", "The train had left."], ["negativa", "I hadn't seen snow before."],
            ["pergunta", "Had you ever been to Chicago?"], ["resposta curta", "Yes, I had. / No, I hadn't."]]),
        PAT("Afirmativa", "<sujeito>", "had", "<particípio>"),
        EX("t2l1-s1"), EX("t2l1-s3"), EX("t2l1-s4"), EX("t2l1-s15"),
        WARN("✗ *When I got to the station, the train left.* (se o trem saiu **antes**) → ✓ *the train had left.*\n\n"
             "Com o *past simple* nas duas partes, a frase diz que as duas coisas aconteceram em sequência: você chegou e **então** o trem saiu."),
        TIP("*Already*, *never*, *ever* e *just* ficam entre *had* e o particípio, como no *present perfect*: *the train had already left*, *I had never seen snow*. "
            "Particípios irregulares novos: *forget → forgotten* (*I had forgotten my résumé*)."),
    ], practice=["e1", "e2", "e3", "e9"], variations=[
        VAR("var-past-perfect", "Past perfect em todas as formas", "Forma", [
            ("afirmativa", "t2l1-s1"), ("negativa", "t2l1-s3"), ("pergunta", "t2l1-s4"), ("pergunta curta", "t2l1-s15")]),
    ]),
    G("g-by-the-time", "By the time e o past perfect com when", 5, [
        T("**By the time** + *past simple* marca o momento; a outra parte, no *past perfect*, conta o que **já tinha acontecido** até ali:\n\n"
          "*By the time Rafa got to the office, the manager had gone to lunch.*\n\n"
          "Com **when**, o tempo do verbo muda o sentido:\n\n"
          "- *When we got there, the movie **had started**.* (perdemos o começo)\n- *When we got there, the movie **started**.* (chegamos e logo começou)"),
        EX("t2l1-s2"), EX("t2l1-s14"), EX("t2l1-s16"),
        WARN("Não use o *past perfect* para tudo no passado. Ele só aparece quando você precisa mostrar que algo veio **antes** de outro fato do passado."),
        CULT("Nos EUA, quase toda seguradora de carro oferece *roadside assistance*: um número para chamar guincho (*tow truck*) ou troca de pneu (*flat tire*) no inverno."),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "When I got to the station, the train ___. I missed it.",
       ["had already left", "already left", "has already left"], 0, "O trem saiu **antes** da chegada: *past perfect*."),
    FB("e2", "grammar", "Complete: \"Eu nunca tinha visto neve antes de me mudar.\"", "I [[1]] seen snow before I moved to Chicago.", [["hadn't", "had not", "had never"]],
       "Negativa do *past perfect*: **hadn't** + particípio."),
    MC("e3", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.",
       ["Had you ever been to Chicago before 2026?", "Did you had ever been to Chicago before 2026?", "Have you ever been to Chicago before 2026?"], 0,
       "A pergunta do *past perfect* começa com *Had*."),
    MC("e4", "grammar", "Complete a frase.", "___ Rafa got to the office, the manager had gone to lunch.", ["By the time", "During", "Until"], 0,
       "*By the time* + *past simple*, com a outra parte no *past perfect*."),
    MC("e5", "grammar", "Você chegou atrasado e perdeu o começo do filme. Qual frase diz isso?", "Escolha a frase certa.",
       ["When we got to the theater, the movie had already started.", "When we got to the theater, the movie starts.",
        "When we got to the theater, the movie was start."], 0, "O filme começou **antes**: *had already started*."),
    MC("e6", "vocabulary", "O que significa *break down* na frase?", "The bus broke down in the snow.", ["quebrou, enguiçou", "derrubou", "voltou"], 0,
       "*Break down* = parar de funcionar (carro, máquina)."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Tom's car broke down, so he called a ___.", ["tow truck", "flat tire", "delay"], 0,
       "*Tow truck* = guincho."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "I was in a ___, and I forgot my résumé.", ["rush", "panic", "nightmare"], 0,
       "*Be in a rush* = estar com pressa."),
    ORD("e9", "Monte a frase: \"Quando o Rafa chegou ao escritório, o gerente já tinha saído para almoçar.\"", sentence="t2l1-s2", distractors=["has"]),
    LS("e10", "Qual frase você ouviu?", "t2l1-s14", "choose_text",
       ["When we got to the theater, the movie had already started.", "When we got to the theater, the movie has already started.",
        "When we got to the theater, the movie was starting."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l1-s3", "choose_translation",
       ["Eu nunca tinha visto neve antes de me mudar para Chicago.", "Eu nunca vi neve em Chicago.", "Eu vi neve antes de me mudar para Chicago."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l1-s5", "dictation", accept=["The bus broke down in the snow."], use=P),
]

LESSON = lesson(
    "intermediario-t2-l1", TOPIC, "Já tinha acontecido",
    "Past perfect (had + particípio) em todas as formas, by the time, when com past perfect × past simple e o vocabulário de atrasos e imprevistos.",
    ["Contar o que já tinha acontecido com o past perfect", "Usar by the time e already/never no passado",
     "Diferenciar when + past perfect de when + past simple", "Falar de atrasos, carro quebrado e imprevistos"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
