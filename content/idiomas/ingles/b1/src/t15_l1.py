from alpha import *

TOPIC = "intermediario-t15"
LEX = []

SENTENCES = [
    S("t15l1-s1", "It's been an eventful year.", "Foi um ano cheio de acontecimentos.", highlight=["It's been"]),
    S("t15l1-s2", "In March, Tom gave me a promotion, and I started leading the app team.", "Em março, o Tom me deu uma promoção, e eu comecei a liderar a equipe do app.", highlight=["gave", "started"]),
    S("t15l1-s3", "While I was working on the app, Emma was training for the triathlon.", "Enquanto eu trabalhava no app, a Emma treinava para o triatlo.", highlight=["was working", "was training"]),
    S("t15l1-s4", "By the time Linda retired, she had taught for thirty years.", "Quando a Linda se aposentou, ela já tinha ensinado por trinta anos.", highlight=["had taught"], tts="By the time Linda retired, she had taught for thirty years."),
    S("t15l1-s5", "I used to feel nervous in meetings, but not anymore.", "Eu costumava ficar nervosa em reuniões, mas não mais.", highlight=["used to"]),
    S("t15l1-s6", "This photo brings back so many memories.", "Esta foto traz de volta tantas lembranças.", highlight=["brings back"]),
    S("t15l1-s7", "The highlight of my year was the trip to Mexico.", "O ponto alto do meu ano foi a viagem ao México."),
    S("t15l1-s8", "Finishing the triathlon was a big achievement.", "Terminar o triatlo foi uma grande conquista."),
    S("t15l1-s9", "Overall, it was a great year.", "No geral, foi um ano ótimo."),
    S("t15l1-s10", "The first months at the new job were challenging.", "Os primeiros meses no emprego novo foram desafiadores."),
    S("t15l1-s11", "We met every Friday throughout the year.", "A gente se encontrou toda sexta durante o ano inteiro."),
    S("t15l1-s12", "The promotion was a turning point for me.", "A promoção foi um ponto de virada para mim."),
    S("t15l1-s13", "Every year has its ups and downs.", "Todo ano tem os seus altos e baixos."),
    S("t15l1-s14", "My confidence has grown a lot.", "A minha confiança cresceu muito."),
    S("t15l1-s15", "Can you bring back the old photo albums?", "Você pode trazer de volta os álbuns de fotos antigos?", highlight=["bring back"]),
    S("t15l1-s16", "I had never cooked dinner for friends before this year.", "Eu nunca tinha cozinhado um jantar para amigos antes deste ano.", highlight=["had never cooked"]),
]

SITUATIONS = [
    SIT("t15l1-d1", "O álbum do ano",
        "Sábado, 2 de dezembro. A Bia e a Emma olham as fotos de 2028 no celular para montar um álbum.",
        [
            L("t15l1-d1-1", "emma", "Look at all these photos! It's been an eventful year.", "Olha todas essas fotos! Foi um ano cheio de acontecimentos."),
            L("t15l1-d1-2", "bia", "It really has. This one brings back so many memories. My first day as a senior designer!", "Foi mesmo. Esta traz de volta tantas lembranças. O meu primeiro dia como designer sênior!"),
            L("t15l1-d1-3", "emma", "In March, right? Tom gave you a promotion, and you started leading the app team.", "Em março, né? O Tom te deu uma promoção, e você começou a liderar a equipe do app."),
            L("t15l1-d1-4", "bia", "Yes. The first months were challenging. I used to feel nervous in meetings, but not anymore.", "Sim. Os primeiros meses foram desafiadores. Eu costumava ficar nervosa em reuniões, mas não mais."),
            L("t15l1-d1-5", "emma", "Your confidence has grown a lot. And while you were working on the app, I was training for the triathlon.", "A sua confiança cresceu muito. E enquanto você trabalhava no app, eu treinava para o triatlo."),
            L("t15l1-d1-6", "bia", "Finishing the triathlon was a big achievement. What was the highlight of your year?", "Terminar o triatlo foi uma grande conquista. Qual foi o ponto alto do seu ano?"),
            L("t15l1-d1-7", "emma", "The triathlon, of course. And yours?", "O triatlo, claro. E o seu?"),
            L("t15l1-d1-8", "bia", "The trip to Mexico. Overall, it was a great year.", "A viagem ao México. No geral, foi um ano ótimo."),
        ], 3),
    SIT("t15l1-d2", "Altos e baixos",
        "Segunda-feira, 4 de dezembro. O Rafa e a Linda tomam um café e lembram do ano.",
        [
            L("t15l1-d2-1", "linda", "So, Rafa, how was your year? Every year has its ups and downs.", "E aí, Rafa, como foi o seu ano? Todo ano tem os seus altos e baixos."),
            L("t15l1-d2-2", "rafa", "A lot of ups! The new job was a turning point for me. And I had never cooked dinner for friends before this year.", "Muitos altos! O emprego novo foi um ponto de virada para mim. E eu nunca tinha cozinhado um jantar para amigos antes deste ano."),
            L("t15l1-d2-3", "linda", "And now you make the best tacos in Pilsen. Sam taught you well. What about the downs?", "E agora você faz os melhores tacos de Pilsen. O Sam te ensinou bem. E os baixos?"),
            L("t15l1-d2-4", "rafa", "When I arrived at the new office, the first project had already started. I was lost for weeks.", "Quando eu cheguei no escritório novo, o primeiro projeto já tinha começado. Fiquei perdido por semanas."),
            L("t15l1-d2-5", "linda", "Well, my year was eventful too. By the time I retired, I had taught for thirty years.", "Bom, o meu ano também foi cheio de acontecimentos. Quando eu me aposentei, já tinha ensinado por trinta anos.", tts="Well, my year was eventful too. By the time I retired, I had taught for thirty years."),
            L("t15l1-d2-6", "rafa", "And we met every Friday throughout the year. Can you bring back the old photo albums next time? I want to see Brooklyn!", "E a gente se encontrou toda sexta durante o ano inteiro. Você pode trazer de volta os álbuns de fotos antigos da próxima vez? Quero ver o Brooklyn!"),
        ], 3),
]

VOCAB = [
    V("v3-bring-back", "bring back", "trazer de volta (lembranças, objetos)", "phrasal verb", "ˌbrɪŋ ˈbæk", "t15l1-s6",
      note="Separável: *bring the albums back* / *bring them back*.", tags=["phrasal-verb"]),
    V("v3-eventful", "eventful", "cheio de acontecimentos, agitado", "adjetivo", "ɪˈventfəl", "t15l1-s1"),
    V("v3-highlight", "highlight", "ponto alto, destaque", "substantivo", "ˈhaɪlaɪt", "t15l1-s7"),
    V("v3-achievement", "achievement", "conquista, realização", "substantivo", "əˈtʃiːvmənt", "t15l1-s8", note="De *achieve* (T1) + *-ment*."),
    V("v3-overall", "overall", "no geral, de modo geral", "advérbio", "ˌoʊvɚˈɔːl", "t15l1-s9"),
    V("v3-challenging", "challenging", "desafiador", "adjetivo", "ˈtʃælɪndʒɪŋ", "t15l1-s10"),
    V("v3-throughout", "throughout", "durante todo, do começo ao fim", "preposição", "θruːˈaʊt", "t15l1-s11"),
    V("v3-turning-point", "turning point", "ponto de virada", "substantivo", "ˈtɝːnɪŋ ˌpɔɪnt", "t15l1-s12"),
    V("v3-ups-and-downs", "ups and downs", "altos e baixos", "expressão", "ˌʌps ən ˈdaʊnz", "t15l1-s13"),
    V("v3-confidence", "confidence", "confiança", "substantivo", "ˈkɑːnfɪdəns", "t15l1-s14", note="Adjetivo: *confident* (T1)."),
]

GRAMMAR = [
    G("g-passados-b1", "Os passados do B1 juntos", 10, [
        T("Para contar um ano inteiro, você usa todos os passados do Nível. Cada um tem a sua função:"),
        TB(["Tempo", "Função", "Exemplo"],
           [["past simple", "fatos e sequência", "In March, Tom gave me a promotion, and I started leading the app team."],
            ["past continuous", "ação em andamento, cenário", "While I was working on the app, Emma was training."],
            ["past perfect", "o que veio antes de outro passado", "By the time Linda retired, she had taught for thirty years."],
            ["used to", "hábito antigo que acabou", "I used to feel nervous in meetings."],
            ["present perfect", "período que ainda não terminou", "It's been an eventful year."]]),
        EX("t15l1-s1"), EX("t15l1-s2"), EX("t15l1-s3"), EX("t15l1-s4"), EX("t15l1-s5"), EX("t15l1-s16"),
        WARN("✗ *When I arrived, the project started.* (sentido de \"já tinha começado\") → ✓ *When I arrived, the project had already started.*\n\n"
             "✗ *I use to feel nervous last year.* → ✓ *I used to feel nervous.*\n\n✗ *This year was eventful* (em 2 de dezembro, o ano ainda não acabou) → ✓ *It's been an eventful year.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-balanco", "Balanço do ano e bring back", 4, [
        T("*Bring back* = trazer de volta (objetos ou lembranças): *This photo brings back so many memories.* Para avaliar o ano: *highlight*, *achievement*, *turning point*, *ups and downs*, *overall*."),
        EX("t15l1-s6"), EX("t15l1-s7"), EX("t15l1-s12"), EX("t15l1-s9"),
        CULT("Em dezembro, é comum nos EUA fazer um *year in review*: as redes sociais mostram as fotos do ano, e muitas famílias mandam uma carta de fim de ano (*holiday letter*) contando as novidades para parentes e amigos."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "While I ___ on the app, Emma was training for the triathlon.", ["was working", "worked", "had worked"], 0, "Ação em andamento: *past continuous*."),
    MC("e2", "grammar", "Complete a frase.", "By the time Linda retired, she ___ for thirty years.", ["had taught", "has taught", "teaches"], 0, "Antes de outro passado: *past perfect*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I used to feel nervous in meetings.", "I use to feel nervous last year.", "I was used to feel nervous in meetings."], 0, "Hábito antigo: *used to*."),
    FB("e4", "grammar", "Complete: \"Eu nunca tinha cozinhado um jantar para amigos antes deste ano.\"", "I had never [[1]] dinner for friends before this year.", [["cooked"]], "*Had* + particípio."),
    MC("e5", "grammar", "Em 2 de dezembro, qual frase é melhor?", "Escolha a opção certa.", ["It's been an eventful year.", "It was an eventful year last year.", "It is being an eventful year."], 0, "Período não terminado: *present perfect*."),
    MC("e6", "vocabulary", "O que significa *bring back*?", "This photo brings back so many memories.", ["trazer de volta", "levar embora", "esquecer"], 0, "*Bring back* = trazer de volta."),
    MC("e7", "vocabulary", "O que é *a turning point*?", "The promotion was a turning point for me.", ["um ponto de virada", "uma volta ao mundo", "um problema"], 0, "*Turning point* = ponto de virada."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Every year has its ___.", ["ups and downs", "highlight", "throughout"], 0, "*Ups and downs* = altos e baixos."),
    ORD("e9", "Monte a frase: \"Esta foto traz de volta tantas lembranças.\"", sentence="t15l1-s6", distractors=["takes"]),
    LS("e10", "Qual frase você ouviu?", "t15l1-s7", "choose_text",
       ["The highlight of my year was the trip to Mexico.", "The highlight of my year was the triathlon.", "The worst part of my year was the trip to Mexico."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t15l1-s14", "choose_translation",
       ["A minha confiança cresceu muito.", "A minha família cresceu muito.", "Eu não tenho muita confiança."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t15l1-s9", "dictation", accept=["Overall, it was a great year.", "Overall it was a great year."], use=P),
]

LESSON = lesson(
    "intermediario-t15-l1", TOPIC, "Retrospectiva",
    "Os passados do B1 juntos (past simple, past continuous, past perfect, used to e present perfect) para fazer o balanço do ano, e o phrasal verb bring back.",
    ["Escolher o passado certo para cada função", "Contar o ano com sequência, cenário e o que veio antes",
     "Avaliar o ano com highlight, achievement e turning point", "Usar bring back"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
