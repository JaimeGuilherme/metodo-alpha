from alpha import *

TOPIC = "intermediario-t12"
LEX = ["hit", "woke"]

SENTENCES = [
    S("t12l4-s1", "The game was canceled because of the storm.", "O jogo foi cancelado por causa da tempestade.", highlight=["because of the storm"]),
    S("t12l4-s2", "The flight was delayed due to bad weather.", "O voo atrasou devido ao mau tempo.", highlight=["due to bad weather"]),
    S("t12l4-s3", "It rained for three days. As a result, many streets flooded.", "Choveu por três dias. Como resultado, muitas ruas alagaram.", highlight=["As a result"], tts="It rained for three days. As a result, many streets flooded."),
    S("t12l4-s4", "The schools closed because it was too hot.", "As escolas fecharam porque estava quente demais.", highlight=["because it was"]),
    S("t12l4-s5", "There was a flood in the basement.", "Teve uma inundação no porão."),
    S("t12l4-s6", "A tornado hit a small town in Illinois.", "Um tornado atingiu uma cidade pequena em Illinois."),
    S("t12l4-s7", "The heat wave lasted a whole week.", "A onda de calor durou uma semana inteira."),
    S("t12l4-s8", "The farmers are worried about the drought.", "Os agricultores estão preocupados com a seca."),
    S("t12l4-s9", "The smoke from the wildfires came all the way to Chicago.", "A fumaça dos incêndios florestais chegou a Chicago."),
    S("t12l4-s10", "There are no earthquakes here.", "Não tem terremoto aqui."),
    S("t12l4-s11", "The hurricane hit Florida last week.", "O furacão atingiu a Flórida na semana passada."),
    S("t12l4-s12", "We got a tornado warning on our phones.", "Recebemos um alerta de tornado no celular."),
    S("t12l4-s13", "Go to a shelter or to the basement.", "Vá para um abrigo ou para o porão."),
    S("t12l4-s14", "The lightning was very close.", "O raio caiu bem perto."),
    S("t12l4-s15", "The thunder woke up the kids.", "O trovão acordou as crianças."),
    S("t12l4-s16", "Due to the storm, the power went out.", "Devido à tempestade, a luz acabou.", highlight=["Due to the storm"]),
]

SITUATIONS = [
    SIT("t12l4-d1", "Alerta de tornado",
        "Quarta-feira, 18 de outubro, 22h. Uma tempestade forte passa pelo Meio-Oeste. O Tom está em casa com a Kate e as crianças, e a Bia manda mensagem.",
        [
            L("t12l4-d1-1", "bia", "Tom, are you OK? We got a tornado warning on our phones!", "Tom, vocês estão bem? Recebemos um alerta de tornado no celular!"),
            L("t12l4-d1-2", "tom", "We're fine. We're in the basement. That's where you go when there's a warning.", "Estamos bem. Estamos no porão. É para lá que a gente vai quando tem alerta."),
            L("t12l4-d1-3", "bia", "I don't have a basement! Where do I go?", "Eu não tenho porão! Para onde eu vou?"),
            L("t12l4-d1-4", "tom", "Go to a small room with no windows, like the bathroom. Or to a shelter.", "Vai para um cômodo pequeno sem janela, tipo o banheiro. Ou para um abrigo."),
            L("t12l4-d1-5", "bia", "OK. The lightning is so close, and the thunder is so loud!", "Tá. Os raios estão tão perto, e o trovão está tão alto!"),
            L("t12l4-d1-6", "tom", "I know. The thunder woke up Ben and Lily. Lily is crying.", "Eu sei. O trovão acordou o Ben e a Lily. A Lily está chorando."),
            L("t12l4-d1-7", "bia", "Poor thing. In Brazil we have storms, but no tornadoes. And no earthquakes!", "Coitadinha. No Brasil tem tempestade, mas não tem tornado. Nem terremoto!"),
            L("t12l4-d1-8", "tom", "Stay inside until the warning ends. I'll text you as soon as it's over.", "Fica dentro de casa até o alerta acabar. Te mando mensagem assim que passar."),
        ], 3),
    SIT("t12l4-d2", "No dia seguinte",
        "Quinta-feira, 19 de outubro. No escritório, todo mundo fala da tempestade.",
        [
            L("t12l4-d2-1", "emma", "Did you see the news? A tornado hit a small town in Illinois.", "Você viu a notícia? Um tornado atingiu uma cidade pequena em Illinois."),
            L("t12l4-d2-2", "bia", "Yes, it's awful. And here in Chicago, many streets flooded.", "Vi, que horrível. E aqui em Chicago muitas ruas alagaram."),
            L("t12l4-d2-3", "tom", "Due to the storm, the power went out in our neighborhood. As a result, all the food in our fridge went bad.", "Devido à tempestade, a luz acabou no nosso bairro. Como resultado, toda a comida da geladeira estragou."),
            L("t12l4-d2-4", "emma", "And Kate's flight from Denver was delayed because of the weather, right?", "E o voo da Kate de Denver atrasou por causa do tempo, né?"),
            L("t12l4-d2-5", "tom", "Yes, five hours! Strange year. First the heat wave in July, then the smoke from the wildfires, and now this.", "Sim, cinco horas! Ano estranho. Primeiro a onda de calor em julho, depois a fumaça dos incêndios florestais, e agora isso.", tts="Yes, five hours! Strange year. First the heat wave in July, then the smoke from the wildfires, and now this."),
            L("t12l4-d2-6", "emma", "That's climate change. And the farmers in Texas are worried about the drought.", "Isso é mudança climática. E os agricultores do Texas estão preocupados com a seca."),
            L("t12l4-d2-7", "bia", "Well, the garden on Saturday is a small thing, but it's something.", "Bom, a horta no sábado é uma coisa pequena, mas já é alguma coisa."),
        ], 3),
]

VOCAB = [
    V("v3-due-to", "due to", "devido a", "expressão", "ˈduː tuː", "t12l4-s2", note="Mais formal que *because of*. Os dois vêm antes de um substantivo."),
    V("v3-flood", "flood", "enchente, inundação; alagar", "substantivo", "flʌd", "t12l4-s5", note="Também verbo: *The streets flooded*."),
    V("v3-tornado", "tornado", "tornado", "substantivo", "tɔːrˈneɪdoʊ", "t12l4-s6"),
    V("v3-heat-wave", "heat wave", "onda de calor", "substantivo", "ˈhiːt weɪv", "t12l4-s7"),
    V("v3-drought", "drought", "seca, estiagem", "substantivo", "draʊt", "t12l4-s8", note="Pronúncia: \"DRÁUT\"."),
    V("v3-wildfire", "wildfire", "incêndio florestal", "substantivo", "ˈwaɪldfaɪɚ", "t12l4-s9"),
    V("v3-earthquake", "earthquake", "terremoto", "substantivo", "ˈɝːθkweɪk", "t12l4-s10"),
    V("v3-hurricane", "hurricane", "furacão", "substantivo", "ˈhɝːəkeɪn", "t12l4-s11"),
    V("v3-warning", "warning", "alerta, aviso", "substantivo", "ˈwɔːrnɪŋ", "t12l4-s12"),
    V("v3-shelter", "shelter", "abrigo", "substantivo", "ˈʃeltɚ", "t12l4-s13"),
    V("v3-lightning", "lightning", "raio, relâmpago", "substantivo", "ˈlaɪtnɪŋ", "t12l4-s14", note="Incontável: *the lightning* (não *a lightning*)."),
    V("v3-thunder", "thunder", "trovão", "substantivo", "ˈθʌndɚ", "t12l4-s15"),
]

GRAMMAR = [
    G("g-causa-consequencia", "Causa e consequência: because of, due to, as a result", 10, [
        T("Para dizer a **causa**:\n\n"
          "- **because** + frase (sujeito + verbo) → *The schools closed because it was too hot.*\n"
          "- **because of** + substantivo → *The game was canceled because of the storm.*\n"
          "- **due to** + substantivo (mais formal) → *The flight was delayed due to bad weather.*\n\n"
          "Para dizer a **consequência**, comece uma nova frase com **As a result,** → *It rained for three days. As a result, many streets flooded.*"),
        TB(["Conector", "Depois vem", "Exemplo"],
           [["because", "frase", "because it was too hot"], ["because of", "substantivo", "because of the storm"],
            ["due to", "substantivo", "due to bad weather"], ["As a result,", "nova frase (consequência)", "As a result, many streets flooded."]]),
        EX("t12l4-s1"), EX("t12l4-s2"), EX("t12l4-s3"), EX("t12l4-s4"), EX("t12l4-s16"),
        WARN("✗ *The game was canceled because the storm.* → ✓ *because of the storm*\n\n✗ *The schools closed because of it was hot.* → ✓ *because it was hot*\n\n"
             "✗ *due to it rained* → ✓ *due to the rain*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-desastres", "Desastres naturais", 4, [
        T("Verbos úteis: *hit* (atingir; passado *hit*) e *wake up* (acordar; passado *woke up*): *A tornado hit a small town.* / *The thunder woke up the kids.*\n\nFenômenos: *flood* (enchente), *tornado*, *heat wave* (onda de calor), *drought* (seca), *wildfire* (incêndio florestal), *earthquake* (terremoto), *hurricane* (furacão)."),
        EX("t12l4-s6"), EX("t12l4-s12"), EX("t12l4-s13"), EX("t12l4-s9"),
        CULT("O Meio-Oeste americano fica no caminho dos tornados. Quando chega um *tornado warning*, as sirenes tocam e os celulares recebem alerta: as pessoas descem para o porão ou para um cômodo sem janelas. No Brasil, tornados são raros."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "The game was canceled ___ the storm.", ["because of", "because", "as a result"], 0, "Antes de substantivo: *because of*."),
    MC("e2", "grammar", "Complete a frase.", "The schools closed ___ it was too hot.", ["because", "because of", "due to"], 0, "Antes de frase: *because*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["The flight was delayed due to bad weather.", "The flight was delayed due to it rained.", "The flight was delayed due bad weather."], 0, "*Due to* + substantivo."),
    FB("e4", "grammar", "Complete: \"Como resultado, muitas ruas alagaram.\"", "As a [[1]], many streets flooded.", [["result"]], "*As a result*."),
    MC("e5", "grammar", "Qual conector mostra a consequência?", "It rained for three days. ___, many streets flooded.", ["As a result", "Because of", "Due to"], 0, "Consequência: *As a result*."),
    MC("e6", "vocabulary", "O que é *a drought*?", "The farmers are worried about the drought.", ["uma seca", "uma enchente", "um furacão"], 0, "*Drought* = seca."),
    MC("e7", "vocabulary", "O que é *a shelter*?", "Go to a shelter or to the basement.", ["um abrigo", "um alerta", "um hospital"], 0, "*Shelter* = abrigo."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "The ___ woke up the kids.", ["thunder", "drought", "shelter"], 0, "*Thunder* = trovão."),
    ORD("e9", "Monte a frase: \"O jogo foi cancelado por causa da tempestade.\"", sentence="t12l4-s1", distractors=["to"]),
    LS("e10", "Qual frase você ouviu?", "t12l4-s16", "choose_text",
       ["Due to the storm, the power went out.", "Due to the storm, the flight was delayed.", "After the storm, the power came back."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t12l4-s7", "choose_translation",
       ["A onda de calor durou uma semana inteira.", "A onda de frio durou uma semana inteira.", "O calor acabou numa semana."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t12l4-s12", "dictation", accept=["We got a tornado warning on our phones."], use=P),
]

LESSON = lesson(
    "intermediario-t12-l4", TOPIC, "Desastres naturais",
    "Causa e consequência com because, because of, due to e as a result, e o vocabulário de desastres naturais e alertas de tempo.",
    ["Diferenciar because e because of", "Usar due to e as a result",
     "Falar de desastres naturais", "Entender um alerta de tornado"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
