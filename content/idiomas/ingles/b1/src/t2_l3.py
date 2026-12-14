from alpha import *

TOPIC = "intermediario-t2"
LEX = ["during"]

SENTENCES = [
    S("t2l3-s1", "The power went out during the blizzard.", "A luz acabou durante a nevasca.", highlight=["during"],
      note="*During* + um evento ou período com nome (*the blizzard*, *the night*, *the movie*)."),
    S("t2l3-s2", "We had no power for six hours.", "Ficamos sem luz por seis horas.", highlight=["for"], note="*For* + duração (*six hours*)."),
    S("t2l3-s3", "While Rafa was looking for a flashlight, Bia found some candles.", "Enquanto o Rafa procurava uma lanterna, a Bia achou umas velas.",
      highlight=["While"]),
    S("t2l3-s4", "Meanwhile, Linda was making tea in her kitchen.", "Enquanto isso, a Linda fazia chá na cozinha dela.", highlight=["Meanwhile"]),
    S("t2l3-s5", "Eventually, the power came back at two in the morning.", "No fim, a luz voltou às duas da manhã.", highlight=["Eventually"],
      note="Falso amigo: *eventually* é \"no fim, depois de muito tempo\", nunca \"eventualmente\"."),
    S("t2l3-s6", "At last! The lights are on!", "Até que enfim! As luzes acenderam!", highlight=["At last"]),
    S("t2l3-s7", "At that moment, Sam called from the hotel.", "Naquele momento, o Sam ligou do hotel."),
    S("t2l3-s8", "Afterwards, we all went to bed.", "Depois, fomos todos dormir."),
    S("t2l3-s9", "It was freezing outside.", "Estava um frio congelante lá fora."),
    S("t2l3-s10", "I fell asleep during the movie.", "Eu peguei no sono durante o filme."),
    S("t2l3-s11", "Rafa cleaned the sidewalk with a shovel.", "O Rafa limpou a calçada com uma pá."),
    S("t2l3-s12", "The heater didn't work all night.", "O aquecedor não funcionou a noite toda."),
    S("t2l3-s13", "We waited for the bus for forty minutes.", "Esperamos o ônibus por quarenta minutos."),
    S("t2l3-s14", "While I was waiting, I read a book on my phone.", "Enquanto eu esperava, li um livro no celular."),
    S("t2l3-s15", "Eventually, we found the flashlight under the sofa.", "No fim, achamos a lanterna embaixo do sofá."),
    S("t2l3-s16", "The blizzard went on all night.", "A nevasca continuou a noite inteira."),
]

SITUATIONS = [
    SIT("t2l3-d1", "A noite sem luz",
        "Quinta-feira, 17 de fevereiro, nove da noite. Uma nevasca derruba a energia do prédio da Clark Street. A Linda bate na porta da Bia e do Rafa.",
        [
            L("t2l3-d1-1", "linda", "Are you two OK? It's dark everywhere!", "Vocês dois estão bem? Está tudo no escuro!"),
            L("t2l3-d1-2", "bia", "We're fine. Rafa is looking for a flashlight.", "Estamos bem. O Rafa está procurando uma lanterna."),
            L("t2l3-d1-3", "rafa", "I can't find it anywhere!", "Não acho em lugar nenhum!"),
            L("t2l3-d1-4", "linda", "Here, I have some candles. And the heater?", "Toma, eu tenho umas velas. E o aquecedor?"),
            L("t2l3-d1-5", "bia", "It isn't working. It's freezing in here.", "Não está funcionando. Está congelando aqui dentro."),
            L("t2l3-d1-6", "linda", "Come to my apartment. My kitchen is warm. I'll make tea.", "Venham para o meu apartamento. A minha cozinha está quentinha. Vou fazer chá."),
            L("t2l3-d1-7", "rafa", "At last! The flashlight! It was under the sofa.", "Até que enfim! A lanterna! Estava embaixo do sofá."),
            L("t2l3-d1-8", "bia", "Thanks, Linda. We'll be there in a minute.", "Obrigada, Linda. A gente já vai."),
        ], 3),
    SIT("t2l3-d2", "O dia seguinte",
        "Sexta-feira, 18 de fevereiro. No escritório, a Bia conta ao Tom e à Emma como foi a noite.",
        [
            L("t2l3-d2-1", "tom", "Bia, you look tired. Did you sleep during the blizzard?", "Bia, você parece cansada. Você dormiu durante a nevasca?"),
            L("t2l3-d2-2", "bia", "Not much. We had no power for five hours.", "Pouco. Ficamos sem luz por cinco horas."),
            L("t2l3-d2-3", "emma", "What did you do?", "O que vocês fizeram?"),
            L("t2l3-d2-4", "bia", "We played cards at Linda's place while the snow was falling.", "Jogamos cartas na casa da Linda enquanto a neve caía."),
            L("t2l3-d2-5", "bia", "Meanwhile, Sam was working at the hotel. He called us at midnight.", "Enquanto isso, o Sam estava trabalhando no hotel. Ele ligou para a gente à meia-noite."),
            L("t2l3-d2-6", "tom", "And when did the power come back?", "E quando a luz voltou?"),
            L("t2l3-d2-7", "bia", "Eventually, at two in the morning. Afterwards, we all went to bed.", "No fim, às duas da manhã. Depois, fomos todos dormir."),
            L("t2l3-d2-8", "emma", "And this morning Rafa cleaned the sidewalk with a shovel, right?", "E hoje de manhã o Rafa limpou a calçada com uma pá, né?"),
            L("t2l3-d2-9", "bia", "Yes! He didn't want to slip on the ice again.", "É! Ele não queria escorregar no gelo de novo."),
        ], 3),
]

VOCAB = [
    V("v3-meanwhile", "meanwhile", "enquanto isso", "advérbio", "ˈmiːnwaɪl", "t2l3-s4", note="No começo da frase, com vírgula: *Meanwhile, Linda was making tea.*"),
    V("v3-eventually", "eventually", "no fim, finalmente (depois de muito tempo)", "advérbio", "ɪˈventʃuəli", "t2l3-s5",
      note="Falso amigo! \"Eventualmente\" (de vez em quando) é *occasionally* ou *sometimes*."),
    V("v3-at-last", "at last", "até que enfim, finalmente", "expressão", "ət ˈlæst", "t2l3-s6", note="Mostra alívio depois de uma longa espera: *At last!*"),
    V("v3-afterwards", "afterwards", "depois, em seguida", "advérbio", "ˈæftɚwɚdz", "t2l3-s8", note="Sem complemento: *Afterwards, we went to bed.* Com complemento, use *after*: *after the movie*."),
    V("v3-at-that-moment", "at that moment", "naquele momento", "expressão", "æt ˈðæt ˈmoʊmənt", "t2l3-s7"),
    V("v3-blizzard", "blizzard", "nevasca", "substantivo", "ˈblɪzɚd", "t2l3-s1"),
    V("v3-power", "power", "energia elétrica, luz", "substantivo", "ˈpaʊɚ", "t2l3-s2",
      note="*The power went out* = acabou a luz. *The power came back* = a luz voltou. Também é \"poder\"."),
    V("v3-flashlight", "flashlight", "lanterna", "substantivo", "ˈflæʃlaɪt", "t2l3-s3", note="Americano. No britânico, *torch*."),
    V("v3-heater", "heater", "aquecedor", "substantivo", "ˈhiːt̬ɚ", "t2l3-s12"),
    V("v3-shovel", "shovel", "pá", "substantivo", "ˈʃʌvəl", "t2l3-s11"),
    V("v3-freezing", "freezing", "congelante, muito frio", "adjetivo", "ˈfriːzɪŋ", "t2l3-s9",
      note="Adjetivo extremo: *It's freezing* (já é \"muito frio\"). Não use *very freezing*; diga *absolutely freezing*."),
    V("v3-fall-asleep", "fall asleep", "pegar no sono, adormecer", "expressão", "ˌfɔːl əˈsliːp", "t2l3-s10", note="Passado: *fell asleep*."),
]

GRAMMAR = [
    G("g-while-during-for", "While, during e for", 7, [
        T("Três jeitos de falar do tempo que algo durou, cada um com uma estrutura:\n\n"
          "- **while** + oração (sujeito + verbo): *while Rafa was looking for a flashlight*;\n"
          "- **during** + substantivo (um evento ou período com nome): *during the blizzard*, *during the night*;\n"
          "- **for** + duração (quanto tempo): *for six hours*, *for forty minutes*."),
        TB(["Palavra", "Vem com", "Exemplo"],
           [["while", "sujeito + verbo", "while I was waiting"], ["during", "evento ou período", "during the blizzard"],
            ["for", "duração", "for six hours"]]),
        EX("t2l3-s1"), EX("t2l3-s2"), EX("t2l3-s3"), EX("t2l3-s10"),
        WARN("✗ *We had no power during six hours.* → ✓ *for six hours*\n\n✗ *during I was waiting* → ✓ *while I was waiting*\n\n"
             "Em português, \"durante\" serve para tudo; em inglês, *during* não vem com número de horas nem com oração."),
    ], practice=["e1", "e2", "e3", "e9"], variations=[
        VAR("var-while-during-for", "Três formas de falar da duração", "Palavra", [
            ("during + evento", "t2l3-s1"), ("for + duração", "t2l3-s2"), ("while + oração", "t2l3-s3"), ("during + evento (2)", "t2l3-s10")]),
    ]),
    G("g-conectores-historia", "Conectores de história: meanwhile, eventually, at last", 6, [
        T("Para costurar uma narrativa:\n\n"
          "- **meanwhile** = enquanto isso (outra cena ao mesmo tempo);\n"
          "- **at that moment** = naquele momento (algo interrompe);\n"
          "- **eventually** = no fim, depois de muito tempo ou esforço;\n"
          "- **at last** = até que enfim (com alívio);\n"
          "- **afterwards** = depois (sozinho, sem complemento)."),
        EX("t2l3-s4"), EX("t2l3-s7"), EX("t2l3-s5"), EX("t2l3-s6"), EX("t2l3-s8"),
        WARN("**Falso amigo:** ✗ *I eventually go to the gym* (\"eventualmente vou à academia\") → ✓ *I sometimes go to the gym.*\n\n*Eventually* é sempre \"no fim\": *Eventually, the power came back.*"),
        CULT("Em Chicago, a regra da cidade manda limpar a neve da calçada em frente ao prédio. Por isso, depois de uma nevasca, todo mundo aparece com uma pá (*shovel*) logo cedo."),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "We had no power ___ six hours.", ["for", "during", "while"], 0, "Duração (*six hours*): **for**."),
    MC("e2", "grammar", "Complete a frase.", "The power went out ___ the blizzard.", ["during", "for", "while"], 0, "Evento com nome (*the blizzard*): **during**."),
    MC("e3", "grammar", "Complete a frase.", "___ Rafa was looking for a flashlight, Bia found some candles.", ["While", "During", "For"], 0,
       "Oração com sujeito e verbo: **While**."),
    MC("e4", "vocabulary", "O que significa *eventually* na frase?", "Eventually, the power came back at two in the morning.",
       ["no fim", "de vez em quando", "imediatamente"], 0, "Falso amigo: *eventually* = no fim, depois de muito tempo."),
    MC("e5", "vocabulary", "Complete com a expressão certa.", "___! The lights are on!", ["At last", "Meanwhile", "Afterwards"], 0,
       "Alívio depois de esperar: **At last!**"),
    MC("e6", "vocabulary", "Complete com a palavra certa.", "Bia was at home. ___, Sam was working at the hotel.", ["Meanwhile", "Eventually", "At last"], 0,
       "Outra cena ao mesmo tempo: **Meanwhile**."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Rafa was looking for a ___ in the dark.", ["flashlight", "shovel", "heater"], 0, "*Flashlight* = lanterna."),
    FB("e8", "vocabulary", "Complete: \"Eu peguei no sono durante o filme.\"", "I fell [[1]] during the movie.", [["asleep"]], "*Fall asleep* = pegar no sono."),
    ORD("e9", "Monte a frase: \"Esperamos o ônibus por quarenta minutos.\"", sentence="t2l3-s13", distractors=["during"]),
    LS("e10", "Qual frase você ouviu?", "t2l3-s5", "choose_text",
       ["Eventually, the power came back at two in the morning.", "Eventually, the power went out at two in the morning.",
        "At last, the power came back at ten in the morning."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l3-s9", "choose_translation",
       ["Estava um frio congelante lá fora.", "Estava calor lá fora.", "A geladeira estava lá fora."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l3-s8", "dictation", accept=["Afterwards, we all went to bed.", "Afterwards we all went to bed."], use=P),
]

LESSON = lesson(
    "intermediario-t2-l3", TOPIC, "Conectores de história",
    "While × during × for, os conectores meanwhile, at that moment, eventually (falso amigo), at last e afterwards, e a noite da nevasca.",
    ["Escolher entre while, during e for", "Costurar uma história com meanwhile, eventually e at last",
     "Evitar o falso amigo eventually", "Contar uma noite de nevasca e falta de luz"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
