from alpha import *

TOPIC = "intermediario-t1"
LEX = []

SENTENCES = [
    S("t1l4-s1", "Linda doesn't smoke anymore. She quit in 1995.", "A Linda não fuma mais. Ela parou em 1995.",
      tts="Linda doesn't smoke anymore. She quit in nineteen ninety-five.", highlight=["anymore", "quit"]),
    S("t1l4-s2", "Do you still drink soda?", "Você ainda toma refrigerante?", highlight=["still"]),
    S("t1l4-s3", "Yes, I still drink soda, but only on weekends.", "Sim, ainda tomo refrigerante, mas só nos fins de semana."),
    S("t1l4-s4", "Sam no longer works at the café on weekdays.", "O Sam não trabalha mais no café durante a semana.", highlight=["no longer"],
      note="*No longer* já é negativo: o verbo fica na afirmativa (*works*), sem *doesn't*."),
    S("t1l4-s5", "Bia drinks four cups of coffee a day. That's a lot of caffeine!", "A Bia toma quatro xícaras de café por dia. É muita cafeína!"),
    S("t1l4-s6", "I'm addicted to my phone.", "Eu sou viciada no meu celular."),
    S("t1l4-s7", "My screen time is five hours a day!", "O meu tempo de tela é de cinco horas por dia!"),
    S("t1l4-s8", "Tom took up pottery in December.", "O Tom começou a fazer cerâmica em dezembro.", highlight=["took up"]),
    S("t1l4-s9", "Why don't you take up a new hobby?", "Por que você não começa um hobby novo?"),
    S("t1l4-s10", "Is it still snowing?", "Ainda está nevando?"),
    S("t1l4-s11", "I've already had lunch, thanks.", "Eu já almocei, obrigada.", highlight=["already"]),
    S("t1l4-s12", "I don't eat junk food anymore.", "Eu não como mais besteira."),
    S("t1l4-s13", "Are you still working at the hotel?", "Você ainda está trabalhando no hotel?"),
    S("t1l4-s14", "We no longer have a car.", "Nós não temos mais carro."),
    S("t1l4-s15", "Energy drinks are full of caffeine.", "Os energéticos são cheios de cafeína."),
    S("t1l4-s16", "Linda still lives on Clark Street.", "A Linda ainda mora na Clark Street."),
]

SITUATIONS = [
    SIT("t1l4-d1", "O quarto café",
        "Segunda-feira, 24 de janeiro. Na cozinha do escritório, a Emma vê a Bia na fila da máquina de café de novo.",
        [
            L("t1l4-d1-1", "emma", "One more coffee? That's your fourth today!", "Mais um café? É o seu quarto hoje!"),
            L("t1l4-d1-2", "bia", "I know. I think I'm addicted to caffeine.", "Eu sei. Acho que sou viciada em cafeína."),
            L("t1l4-d1-3", "emma", "I used to drink a lot of coffee, but I don't anymore.", "Eu tomava muito café, mas não tomo mais."),
            L("t1l4-d1-4", "bia", "Really? What do you drink now?", "Sério? O que você toma agora?"),
            L("t1l4-d1-5", "emma", "Green tea. And I no longer have headaches.", "Chá verde. E não tenho mais dor de cabeça."),
            L("t1l4-d1-6", "bia", "I still have headaches every afternoon.", "Eu ainda tenho dor de cabeça toda tarde."),
            L("t1l4-d1-7", "emma", "Why don't you take up yoga? It's very relaxing.", "Por que você não começa a fazer ioga? É muito relaxante."),
            L("t1l4-d1-8", "bia", "Good idea. But first, this coffee!", "Boa ideia. Mas antes, este café!"),
        ], 3),
    SIT("t1l4-d2", "No corredor",
        "Sábado, 29 de janeiro. O Rafa encontra o Sam e a Linda na entrada do prédio da Clark Street.",
        [
            L("t1l4-d2-1", "rafa", "Sam! Are you still working at the café?", "Sam! Você ainda está trabalhando no café?"),
            L("t1l4-d2-2", "sam", "Only on weekends. I no longer work there on weekdays.", "Só nos fins de semana. Eu não trabalho mais lá durante a semana."),
            L("t1l4-d2-3", "rafa", "Because of the hotel?", "Por causa do hotel?"),
            L("t1l4-d2-4", "sam", "Yes. I work there full time now.", "É. Agora eu trabalho lá em tempo integral."),
            L("t1l4-d2-5", "linda", "Hello! Rafa, do you still eat junk food every night?", "Olá! Rafa, você ainda come besteira toda noite?"),
            L("t1l4-d2-6", "rafa", "No, I don't eat junk food anymore, Ms. Park!", "Não, eu não como mais besteira, Ms. Park!",
              note="O Rafa quase disse *I don't eat junk food more* (✗). \"Não… mais\" é *not… anymore*, no fim da frase."),
            L("t1l4-d2-7", "linda", "Good for you! I used to smoke, you know. I quit in 1995.", "Muito bem! Eu fumava, sabia? Parei em 1995.",
              tts="Good for you! I used to smoke, you know. I quit in nineteen ninety-five."),
            L("t1l4-d2-8", "sam", "And you still have more energy than us!", "E a senhora ainda tem mais energia que a gente!"),
        ], 3),
]

VOCAB = [
    V("v3-take-up", "take up", "começar (um hobby, um esporte)", "phrasal verb", "ˌteɪk ˈʌp", "t1l4-s8",
      note="*Take up yoga*, *take up the guitar*. Também é \"ocupar\" espaço ou tempo: *It takes up a lot of time*.",
      tags=["phrasal-verb"]),
    V("v3-still", "still", "ainda", "advérbio", "stɪl", "t1l4-s2",
      note="Algo continua igual: vai antes do verbo principal (*I still drink soda*) e depois de *be* (*It's still snowing*)."),
    V("v3-anymore", "anymore", "não… mais (no fim de frase negativa)", "advérbio", "ˌeniˈmɔːr", "t1l4-s12",
      note="Só em frase negativa ou pergunta, no fim: *I don't smoke anymore*. Americano em uma palavra; no britânico, *any more*."),
    V("v3-no-longer", "no longer", "não… mais (mais formal)", "expressão", "ˌnoʊ ˈlɔːŋɡɚ", "t1l4-s4",
      note="Vai antes do verbo, que fica na afirmativa: *We no longer have a car*. Nunca com *don't*."),
    V("v3-quit", "quit", "parar (de vez), largar; pedir demissão", "verbo", "kwɪt", "t1l4-s1",
      note="Irregular sem mudança: *quit, quit, quit*. Com verbo, -ing: *quit smoking*. *Quit my job* = pedir demissão."),
    V("v3-soda", "soda", "refrigerante", "substantivo", "ˈsoʊdə", "t1l4-s2", note="Americano. Em partes do Meio-Oeste, também *pop*."),
    V("v3-caffeine", "caffeine", "cafeína", "substantivo", "kæˈfiːn", "t1l4-s5", note="Incontável: *a lot of caffeine*."),
    V("v3-junk-food", "junk food", "besteira, porcaria (comida)", "substantivo", "ˈdʒʌŋk fuːd", "t1l4-s12",
      note="Incontável: *eat junk food*, sem artigo e sem plural."),
    V("v3-screen-time", "screen time", "tempo de tela", "substantivo", "ˈskriːn taɪm", "t1l4-s7"),
    V("v3-addicted", "addicted", "viciado", "adjetivo", "əˈdɪktɪd", "t1l4-s6", note="Com *to*: *addicted to my phone*, *addicted to caffeine*."),
    V("v3-pottery", "pottery", "cerâmica (artesanato)", "substantivo", "ˈpɑːt̬ɚi", "t1l4-s8"),
    V("v3-energy-drink", "energy drink", "energético (bebida)", "substantivo", "ˈenɚdʒi drɪŋk", "t1l4-s15"),
]

GRAMMAR = [
    G("g-still-anymore", "Still, anymore e no longer: o que continua e o que parou", 7, [
        T("Três palavras para falar de **mudança e continuidade**:\n\n"
          "- **still** = ainda (algo **continua**): *I still drink soda.*\n"
          "- **not… anymore** = não… mais (algo **parou**), no fim da frase negativa: *I don't smoke anymore.*\n"
          "- **no longer** = não… mais, mais formal, **antes do verbo** e sem *don't*: *We no longer have a car.*"),
        TB(["Palavra", "Posição", "Exemplo"],
           [["still", "antes do verbo; depois de be", "I still drink soda. / It's still snowing."],
            ["not… anymore", "fim da frase negativa", "I don't eat junk food anymore."],
            ["no longer", "antes do verbo (afirmativo)", "Sam no longer works at the café."]]),
        EX("t1l4-s2"), EX("t1l4-s10"), EX("t1l4-s12"), EX("t1l4-s4"),
        WARN("✗ *I don't smoke more.* → ✓ *I don't smoke anymore.*\n\n✗ *Sam doesn't no longer work there.* → ✓ *Sam no longer works there.*\n\n"
             "\"Não… mais\" com *more* é o erro clássico de brasileiro: *more* é \"mais\" de quantidade."),
        TIP("**Já, ainda e mais:** *already* (já, antes do esperado) e *yet* (já? / ainda não) vieram no A2. Agora o quadro fecha: "
            "*I've already had lunch* · *Is it still snowing?* · *I don't drink soda anymore*."),
    ], practice=["e1", "e2", "e3", "e4", "e9"], variations=[
        VAR("var-still-anymore", "Continua ou parou?", "Palavra", [
            ("still (pergunta)", "t1l4-s2"), ("still (be)", "t1l4-s10"), ("not… anymore", "t1l4-s12"), ("no longer", "t1l4-s14")]),
    ]),
    G("g-habitos-saude", "Mudar hábitos: quit, give up e take up", 5, [
        T("Para falar de hábitos que você **largou** ou **começou**:\n\n"
          "- **quit** e **give up** = parar, largar: *She quit in 1995.* · *Rafa has given up candy.* Com verbo, -ing: *quit smoking*.\n"
          "- **take up** = começar um hobby ou esporte: *Tom took up pottery.*"),
        EX("t1l4-s1"), EX("t1l4-s8"), EX("t1l4-s9"),
        WARN("✗ *She quit to smoke.* → ✓ *She quit smoking.*\n\n*Quit* é irregular e não muda: *quit, quit, quit*. ✗ *quitted*."),
        CULT("*Dry January* (janeiro sem álcool) e *Veganuary* (janeiro vegano) são desafios comuns nos EUA e no Reino Unido logo depois das festas."),
    ], practice=["e5", "e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Linda doesn't smoke ___.", ["anymore", "more", "no longer"], 0,
       "\"Não… mais\" no fim da negativa: **anymore**."),
    MC("e2", "grammar", "Complete a frase.", "Do you ___ drink soda?", ["still", "anymore", "yet"], 0,
       "Algo que continua: **still**, antes do verbo."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Sam no longer works at the café.", "Sam doesn't no longer work at the café.", "Sam no longer doesn't work at the café."], 0,
       "*No longer* já é negativo: o verbo fica na afirmativa."),
    FB("e4", "grammar", "Complete: \"Ainda está nevando?\"", "Is it [[1]] snowing?", [["still"]], "Com *be*, *still* vem depois do verbo: *Is it still…?*"),
    MC("e5", "grammar", "Complete a frase.", "My father quit ___ ten years ago.", ["smoking", "to smoke", "smoke"], 0,
       "*Quit* + verbo com -ing."),
    MC("e6", "vocabulary", "O que significa *take up* na frase?", "Tom took up pottery in December.",
       ["começou a fazer", "largou", "comprou"], 0, "*Take up* = começar um hobby ou esporte."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "I'm ___ to my phone.", ["addicted", "exhausted", "fluent"], 0,
       "*Addicted to* = viciado em."),
    MC("e8", "vocabulary", "Complete com a expressão certa.", "I don't eat ___ anymore.", ["junk food", "screen time", "pottery"], 0,
       "*Junk food* = besteira, comida pouco saudável."),
    ORD("e9", "Monte a frase: \"Nós não temos mais carro.\"", sentence="t1l4-s14", distractors=["don't"]),
    LS("e10", "Qual frase você ouviu?", "t1l4-s12", "choose_text",
       ["I don't eat junk food anymore.", "I still eat junk food.", "I didn't eat junk food yesterday."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t1l4-s16", "choose_translation",
       ["A Linda ainda mora na Clark Street.", "A Linda não mora mais na Clark Street.", "A Linda morava na Clark Street."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t1l4-s2", "dictation", accept=["Do you still drink soda?"], use=P),
]

LESSON = lesson(
    "intermediario-t1-l4", TOPIC, "Não mais",
    "Still, not… anymore e no longer (com already na revisão) e os verbos para mudar hábitos: quit, give up e take up.",
    ["Dizer o que continua com still", "Dizer o que parou com not… anymore e no longer",
     "Falar de saúde, cafeína, telas e besteiras", "Contar um hábito que você largou ou começou"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
