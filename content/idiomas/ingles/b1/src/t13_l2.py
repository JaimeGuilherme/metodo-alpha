from alpha import *

TOPIC = "intermediario-t13"
LEX = []

SENTENCES = [
    S("t13l2-s1", "Tom and Linda came to the airport to see us off.", "O Tom e a Linda foram ao aeroporto se despedir da gente.", highlight=["see us off"]),
    S("t13l2-s2", "We were waiting at the gate when they announced the delay.", "A gente estava esperando no portão quando anunciaram o atraso.", highlight=["were waiting", "announced"]),
    S("t13l2-s3", "When we got to the airport, the line had already started.", "Quando chegamos ao aeroporto, a fila já tinha começado.", highlight=["got", "had already started"]),
    S("t13l2-s4", "My suitcase didn't arrive. I had put my clothes for the whole week in it!", "A minha mala não chegou. Eu tinha colocado as roupas da semana inteira nela!", highlight=["didn't arrive", "had put"]),
    S("t13l2-s5", "While Sam was talking to the airline, I was looking for my bag.", "Enquanto o Sam falava com a companhia aérea, eu procurava a minha mala.", highlight=["was talking", "was looking"]),
    S("t13l2-s6", "My luggage is lost.", "A minha bagagem foi extraviada.", highlight=["luggage is"]),
    S("t13l2-s7", "We waited at the baggage claim for an hour.", "Esperamos na esteira de bagagem por uma hora."),
    S("t13l2-s8", "My bag never came out on the carousel.", "A minha mala nunca apareceu na esteira."),
    S("t13l2-s9", "The flight was overbooked.", "O voo estava com overbooking."),
    S("t13l2-s10", "Go to the airline counter.", "Vá até o balcão da companhia aérea."),
    S("t13l2-s11", "It took a long time to get through customs.", "Demorou muito para passar pela alfândega."),
    S("t13l2-s12", "The officer asked me some questions.", "O agente me fez algumas perguntas."),
    S("t13l2-s13", "Do you have anything to declare?", "Tem algo a declarar?"),
    S("t13l2-s14", "We were stuck at the airport for three hours.", "Ficamos presos no aeroporto por três horas.", tts="We were stuck at the airport for three hours."),
    S("t13l2-s15", "The check-in counter opens at four.", "O balcão de check-in abre às quatro.", tts="The check-in counter opens at four."),
    S("t13l2-s16", "They'll send the bag to the hotel tomorrow.", "Vão mandar a mala para o hotel amanhã."),
]

SITUATIONS = [
    SIT("t13l2-d1", "Na alfândega",
        "Sábado, 28 de outubro, em Guadalajara. Depois de três horas de atraso em Chicago, o grupo finalmente chega. A Carmen está na fila da alfândega.",
        [
            L("t13l2-d1-1", "carmen", "Sam, the officer is asking if we have anything to declare.", "Sam, o agente está perguntando se a gente tem algo a declarar."),
            L("t13l2-d1-2", "sam", "Mother, did you put the gifts for my grandmother on the form?", "Mãe, você colocou os presentes da minha avó no formulário?"),
            L("t13l2-d1-3", "carmen", "Of course. Gifts are not a problem. Next!", "Claro. Presente não é problema. Próximo!"),
            L("t13l2-d1-4", "rafa", "Bia, why are you still at the baggage claim?", "Bia, por que você ainda está na esteira de bagagem?"),
            L("t13l2-d1-5", "bia", "My bag never came out on the carousel! I had put my clothes for the whole week in it!", "A minha mala nunca apareceu na esteira! Eu tinha colocado as roupas da semana inteira nela!"),
            L("t13l2-d1-6", "sam", "Don't worry. Go to the airline counter. They usually find bags in a day or two.", "Calma. Vai ao balcão da companhia aérea. Eles costumam achar as malas em um ou dois dias."),
            L("t13l2-d1-7", "bia", "\"Excuse me, my luggage is lost.\" Is that right?", "\"Com licença, a minha bagagem foi extraviada.\" Está certo?"),
            L("t13l2-d1-8", "carmen", "Perfect English, dear. And you can wear my clothes tonight!", "Inglês perfeito, querida. E hoje você pode usar as minhas roupas!"),
        ], 3),
    SIT("t13l2-d2", "Deu tudo errado",
        "Domingo, 29 de outubro. A Bia liga para a Emma e conta como foi a viagem.",
        [
            L("t13l2-d2-1", "emma", "So, how was the trip?", "E aí, como foi a viagem?"),
            L("t13l2-d2-2", "bia", "Everything went wrong! Tom and Linda drove us to the airport at four to see us off. When we got there, the line had already started.", "Deu tudo errado! O Tom e a Linda levaram a gente ao aeroporto às quatro para se despedir. Quando chegamos, a fila já tinha começado.", tts="Everything went wrong! Tom and Linda drove us to the airport at four to see us off. When we got there, the line had already started."),
            L("t13l2-d2-3", "emma", "Oh no. And then?", "Ah, não. E aí?"),
            L("t13l2-d2-4", "bia", "We were waiting at the gate when they announced a three-hour delay. And the flight was overbooked!", "A gente estava esperando no portão quando anunciaram um atraso de três horas. E o voo estava com overbooking!", tts="We were waiting at the gate when they announced a three hour delay. And the flight was overbooked!"),
            L("t13l2-d2-5", "emma", "So you were stuck at the airport for three hours?", "Então vocês ficaram presos no aeroporto por três horas?", tts="So you were stuck at the airport for three hours?"),
            L("t13l2-d2-6", "bia", "Yes. And in Guadalajara, my suitcase didn't arrive. While Sam was talking to the airline, I was almost crying.", "Sim. E em Guadalajara, a minha mala não chegou. Enquanto o Sam falava com a companhia aérea, eu estava quase chorando."),
            L("t13l2-d2-7", "emma", "Poor you! Did they find it?", "Coitada! Eles acharam?"),
            L("t13l2-d2-8", "bia", "Yes, they sent it to the house this morning. And Sam's grandmother made me the best breakfast of my life. So now everything is great!", "Sim, mandaram para a casa hoje de manhã. E a avó do Sam fez o melhor café da manhã da minha vida. Então agora está tudo ótimo!"),
        ], 3),
]

VOCAB = [
    V("v3-see-off", "see off", "despedir-se de (quem viaja)", "phrasal verb", "ˌsiː ˈɔːf", "t13l2-s1",
      note="Separável, com o pronome no meio: *see us off*, *see her off*.", tags=["phrasal-verb"]),
    V("v3-baggage-claim", "baggage claim", "esteira / área de restituição de bagagem", "substantivo", "ˈbæɡɪdʒ kleɪm", "t13l2-s7", note="*Baggage* = *luggage*, também incontável."),
    V("v3-carousel", "carousel", "esteira (de bagagem)", "substantivo", "ˌkerəˈsel", "t13l2-s8"),
    V("v3-overbooked", "overbooked", "com overbooking, lotado demais", "adjetivo", "ˌoʊvɚˈbʊkt", "t13l2-s9"),
    V("v3-counter", "counter", "balcão", "substantivo", "ˈkaʊntɚ", "t13l2-s10"),
    V("v3-customs", "customs", "alfândega", "substantivo", "ˈkʌstəmz", "t13l2-s11", note="Sempre com *s*: *go through customs*."),
    V("v3-officer", "officer", "agente, oficial", "substantivo", "ˈɑːfɪsɚ", "t13l2-s12"),
    V("v3-declare", "declare", "declarar", "verbo", "dɪˈkler", "t13l2-s13"),
    V("v3-stuck", "stuck", "preso, empacado", "adjetivo", "stʌk", "t13l2-s14"),
    V("v3-check-in", "check-in", "check-in", "substantivo", "ˈtʃek ɪn", "t13l2-s15", note="Substantivo com hífen. O verbo é *check in* (sem hífen)."),
]

GRAMMAR = [
    G("g-tempos-narrativos", "Tempos narrativos (revisão)", 10, [
        T("Para contar uma história no passado, combine três tempos:"),
        TB(["Tempo", "Uso na história", "Exemplo"],
           [["past simple", "os fatos principais, em ordem", "My suitcase didn't arrive."],
            ["past continuous", "o cenário, a ação em andamento", "We were waiting at the gate when they announced the delay."],
            ["past perfect", "o que aconteceu antes", "When we got there, the line had already started."]]),
        EX("t13l2-s2"), EX("t13l2-s3"), EX("t13l2-s4"), EX("t13l2-s5"),
        T("*Luggage* e *baggage* são **incontáveis**: *my luggage is lost*, *a piece of luggage*, *two bags*. Lembre também: *drive – drove*."),
        EX("t13l2-s6"),
        WARN("✗ *My luggages are lost.* → ✓ *My luggage is lost.*\n\n✗ *We waited at the gate when they announced the delay.* (fica estranho) → ✓ *We were waiting at the gate when…*\n\n"
             "✗ *When we got there, the line already started.* → ✓ *the line had already started*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-aeroporto", "No aeroporto e see off", 4, [
        T("*See off* = ir se despedir de quem viaja: *They came to see us off.* No desembarque: *baggage claim*, *carousel*, *customs*."),
        EX("t13l2-s1"), EX("t13l2-s11"), EX("t13l2-s13"), EX("t13l2-s14"),
        CULT("Na alfândega mexicana, o viajante aperta um botão no fim da fila: verde, passa direto; vermelho, a bagagem é revistada. Presentes e doces costumam passar sem problema, mas frutas e carnes, não."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "We ___ at the gate when they announced the delay.", ["were waiting", "waited", "had waited"], 0, "Ação em andamento: *past continuous*."),
    MC("e2", "grammar", "Complete a frase.", "When we got to the airport, the line ___ already started.", ["had", "has", "was"], 0, "Antes de outra ação: *past perfect*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["My luggage is lost.", "My luggages are lost.", "My luggages is lost."], 0, "*Luggage* é incontável."),
    FB("e4", "grammar", "Complete: \"Enquanto o Sam falava com a companhia aérea…\"", "While Sam [[1]] talking to the airline, I was looking for my bag.", [["was"]], "*Past continuous*."),
    MC("e5", "grammar", "Complete a frase.", "I ___ my clothes for the whole week in that suitcase.", ["had put", "have put", "was put"], 0, "Antes de a mala sumir: *past perfect*."),
    MC("e6", "vocabulary", "O que significa *see off*?", "Tom and Linda came to the airport to see us off.", ["despedir-se", "buscar", "esperar"], 0, "*See off* = despedir-se de quem viaja."),
    MC("e7", "vocabulary", "O que é *customs*?", "It took a long time to get through customs.", ["a alfândega", "o portão", "a esteira"], 0, "*Customs* = alfândega."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Do you have anything to ___?", ["declare", "claim", "counter"], 0, "*Declare* = declarar."),
    ORD("e9", "Monte a frase: \"O Tom e a Linda foram ao aeroporto se despedir da gente.\"", sentence="t13l2-s1", distractors=["out"]),
    LS("e10", "Qual frase você ouviu?", "t13l2-s14", "choose_text",
       ["We were stuck at the airport for three hours.", "We were stuck in traffic for three hours.", "We arrived at the airport three hours early."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t13l2-s8", "choose_translation",
       ["A minha mala nunca apareceu na esteira.", "A minha mala chegou primeiro.", "Eu nunca levo mala."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t13l2-s9", "dictation", accept=["The flight was overbooked."], use=P),
]

LESSON = lesson(
    "intermediario-t13-l2", TOPIC, "Deu tudo errado",
    "Tempos narrativos (past simple, past continuous e past perfect) para contar uma viagem complicada, luggage como incontável, o vocabulário de aeroporto e alfândega e o phrasal verb see off.",
    ["Contar uma história com os três tempos do passado", "Usar luggage como incontável",
     "Resolver problemas no aeroporto e na alfândega", "Usar see off"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
