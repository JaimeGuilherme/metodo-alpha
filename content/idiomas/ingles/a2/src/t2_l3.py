from alpha import *

TOPIC = "pre-intermediario-t2"
LEX = ["began", "broke", "fell"]

SENTENCES = [
    S("t2l3-s1", "What happened to Ben?", "O que aconteceu com o Ben?", highlight=["happened"]),
    S("t2l3-s2", "Who called you this morning?", "Quem te ligou hoje de manhã?", highlight=["Who called"]),
    S("t2l3-s3", "Ben had an accident in the park.", "O Ben sofreu um acidente no parque."),
    S("t2l3-s4", "It hurt a lot, but he's OK now.", "Doeu muito, mas ele está bem agora.", highlight=["hurt"]),
    S("t2l3-s5", "First, we had breakfast. Then we went to the park.", "Primeiro, tomamos café da manhã. Depois, fomos ao parque.",
      highlight=["First", "Then"]),
    S("t2l3-s6", "After that, we walked to the lake.", "Depois disso, caminhamos até o lago.", highlight=["After that"]),
    S("t2l3-s7", "Later, it began to snow.", "Mais tarde, começou a nevar.", highlight=["Later", "began"]),
    S("t2l3-s8", "Suddenly, Ben stopped and cried.", "De repente, o Ben parou e chorou.", highlight=["Suddenly"]),
    S("t2l3-s9", "Finally, we got home at six.", "Finalmente, chegamos em casa às seis.", highlight=["Finally"]),
    S("t2l3-s10", "Tom told us the story at lunch.", "O Tom contou a história para a gente no almoço.", highlight=["story"]),
    S("t2l3-s11", "The movie began at eight.", "O filme começou às oito.", highlight=["began"]),
    S("t2l3-s12", "Rafa broke a glass in the kitchen.", "O Rafa quebrou um copo na cozinha.", highlight=["broke"]),
    S("t2l3-s13", "What happened at the end of the movie?", "O que aconteceu no final do filme?", highlight=["end"]),
    S("t2l3-s14", "Who made this cake?", "Quem fez este bolo?", highlight=["Who made"]),
    S("t2l3-s15", "The accident happened on Clark Street.", "O acidente aconteceu na Clark Street.", highlight=["accident", "happened"]),
]

SITUATIONS = [
    SIT("t2l3-d1", "O Tom chegou atrasado",
        "Sexta-feira, 29 de janeiro. O Tom chega ao escritório às dez, e a Emma e a Bia querem saber por quê.",
        [
            L("t2l3-d1-1", "emma", "Tom! You're late. What happened?", "Tom! Você está atrasado. O que aconteceu?"),
            L("t2l3-d1-2", "tom", "Ben had an accident in the snow yesterday.", "O Ben sofreu um acidente na neve ontem."),
            L("t2l3-d1-3", "bia", "Oh no! Is he OK?", "Ah, não! Ele está bem?"),
            L("t2l3-d1-4", "tom", "He's fine. It hurt a lot, but the doctor said it's OK.", "Está bem. Doeu muito, mas a médica disse que está tudo certo."),
            L("t2l3-d1-5", "emma", "How did it happen?", "Como foi que aconteceu?"),
            L("t2l3-d1-6", "tom", "First, we went to the park with Ben and Lily. Then they played in the snow.", "Primeiro, fomos ao parque com o Ben e a Lily. Depois, eles brincaram na neve."),
            L("t2l3-d1-7", "tom", "Suddenly, Ben fell on the ice and cried.", "De repente, o Ben caiu no gelo e chorou."),
            L("t2l3-d1-8", "bia", "Who took him to the doctor?", "Quem levou ele ao médico?"),
            L("t2l3-d1-9", "tom", "Kate did. She's a doctor, remember? Finally, we got home at nine.", "A Kate. Ela é médica, lembra? Finalmente, chegamos em casa às nove."),
        ], 2),
    SIT("t2l3-d2", "A notícia corre",
        "No café, o Sam conta a história para o Rafa.",
        [
            L("t2l3-d2-1", "sam", "Rafa, did you hear? Tom's son had an accident.", "Rafa, você soube? O filho do Tom sofreu um acidente."),
            L("t2l3-d2-2", "rafa", "No! What happened?", "Não! O que aconteceu?",
              note="O Rafa quase disse *What did happen?* (✗). Quando *what* é o sujeito, não há *did*: *What happened?*"),
            L("t2l3-d2-3", "sam", "He fell on the ice in the park. It hurt a lot.", "Ele caiu no gelo no parque. Doeu muito."),
            L("t2l3-d2-4", "rafa", "Who told you?", "Quem te contou?"),
            L("t2l3-d2-5", "sam", "Bia told me this morning.", "A Bia me contou hoje de manhã."),
            L("t2l3-d2-6", "rafa", "Is he OK now?", "Ele está bem agora?"),
            L("t2l3-d2-7", "sam", "Yes. Later, he ate a big pizza at home!", "Está. Mais tarde, ele comeu uma pizza enorme em casa!"),
        ], 2),
]

VOCAB = [
    V("v2-happen", "happen", "acontecer", "verbo", "ˈhæpən", "t2l3-s1",
      note="Regular: *happened*. *What happened?* = o que aconteceu? *What happened to Ben?* = o que aconteceu com o Ben?"),
    V("v2-after-that", "after that", "depois disso", "expressão", "ˌæftər ˈðæt", "t2l3-s6",
      note="Liga duas partes de uma história, no começo da frase e com vírgula."),
    V("v2-later", "later", "mais tarde, depois", "advérbio", "ˈleɪtər", "t2l3-s7", note="*See you later!* = até mais!"),
    V("v2-finally", "finally", "finalmente, por fim", "advérbio", "ˈfaɪnəli", "t2l3-s9",
      note="Fecha a sequência de uma história, ou mostra alívio: *Finally!*"),
    V("v2-suddenly", "suddenly", "de repente", "advérbio", "ˈsʌdənli", "t2l3-s8", note="Anuncia uma surpresa na história."),
    V("v2-story", "story", "história (narrativa)", "substantivo", "ˈstɔːri", "t2l3-s10",
      note="*Tell a story* = contar uma história. A matéria escolar \"história\" é *history*."),
    V("v2-end", "end", "fim, final", "substantivo", "end", "t2l3-s13",
      note="*At the end of the movie* = no final do filme. *In the end* (no fim das contas) vem no T2-l6."),
    V("v2-begin", "begin", "começar", "verbo", "bɪˈɡɪn", "t2l3-s11", note="Irregular: *begin – began – begun*. Sinônimo de *start* (A1)."),
    V("v2-accident", "accident", "acidente", "substantivo", "ˈæksɪdənt", "t2l3-s3",
      note="*Have an accident* = sofrer um acidente. *By accident* = sem querer."),
    V("v2-hurt", "hurt", "machucar, machucar-se; doer", "verbo", "hɝːt", "t2l3-s4",
      note="Irregular sem mudança: *hurt – hurt – hurt*. *It hurt a lot* = doeu muito. *Hurt* + parte do corpo (*I hurt my arm*) chega no T7."),
    V("v2-break", "break", "quebrar", "verbo", "breɪk", "t2l3-s12",
      note="Irregular: *break – broke – broken*. Também é \"intervalo\": *a coffee break*."),
]

GRAMMAR = [
    G("g-pergunta-sujeito", "Who called? What happened? Perguntas sobre o sujeito", 6, [
        T("Quando **who** ou **what** é o **sujeito** (quem fez, o que aconteceu), a pergunta **não usa did**: "
          "o verbo vai direto no passado, como numa afirmativa.\n\n"
          "Compare: *Who called you?* (quem ligou? *who* é o sujeito) × *Who did you call?* (para quem você ligou? *you* é o sujeito)."),
        TB(["Pergunta", "Quem fez a ação", "Resposta"],
           [["Who called you?", "who", "Emma called me."], ["Who did you call?", "you", "I called Emma."],
            ["What happened?", "what", "Ben had an accident."]]),
        EX("t2l3-s1"), EX("t2l3-s2"), EX("t2l3-s14"),
        WARN("✗ *What did happen?* → ✓ *What happened?*\n\n✗ *Who did call you?* → ✓ *Who called you?*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-sequenciadores", "Contar em ordem: first, then, after that, later, finally", 5, [
        T("Para contar uma história, marque a ordem dos fatos:\n\n"
          "**First** (primeiro) → **Then** (depois) → **After that** (depois disso) → **Later** (mais tarde) → **Finally** (por fim).\n\n"
          "**Suddenly** (de repente) entra quando algo inesperado acontece. Todos costumam abrir a frase, seguidos de vírgula."),
        EX("t2l3-s5"), EX("t2l3-s6"), EX("t2l3-s8"), EX("t2l3-s9"),
        TIP("*Then* é a palavra mais usada na fala: *Then we went home. Then we had dinner.* Varie com *after that* e *later*."),
    ], practice=["e4", "e5"]),
    G("g-irregulares-3", "Mais irregulares: began, broke, hurt, fell", 4, [
        T("Quatro verbos de acidentes e histórias:"),
        TB(["Base", "Passado", "Exemplo"],
           [["begin", "began", "The movie began at eight."], ["break", "broke", "Rafa broke a glass."], ["hurt", "hurt", "It hurt a lot."],
            ["fall", "fell", "Ben fell on the ice."]]),
        EX("t2l3-s11"), EX("t2l3-s12"),
        WARN("✗ *It hurted a lot.* → ✓ *It hurt a lot.*\n\n✗ *Rafa breaked a glass.* → ✓ *Rafa broke a glass.*"),
        CULT("Na segunda-feira, no trabalho, *What did you do last weekend?* puxa conversa; quando alguém chega atrasado ou machucado, a pergunta é *What happened?*"),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a pergunta.", "What ___ to Ben?", ["happened", "did happen", "did happened"], 0,
       "*What* é o sujeito: sem *did*. **What happened?**"),
    MC("e2", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.",
       ["Who called you this morning?", "Who did call you this morning?", "Who did called you this morning?"], 0,
       "*Who* é o sujeito: **Who called you?**"),
    MC("e3", "grammar", "Escolha a resposta para *Who made this cake?*", "Who made this cake?",
       ["Sam made it.", "Sam did make.", "I made Sam."], 0, "Quem fez? *Sam made it.*"),
    MC("e4", "vocabulary", "Complete a história.", "First, we had breakfast. ___, we went to the park.",
       ["Then", "Finally", "Suddenly"], 0, "A sequência natural: *First… Then…*"),
    FB("e5", "vocabulary", "Complete: \"Finalmente, chegamos em casa às seis.\"", "[[1]], we got home at six.", [["Finally"]],
       "*Finally* fecha a história."),
    FB("e6", "grammar", "Complete com o passado de *break*.", "Rafa [[1]] a glass in the kitchen.", [["broke"]], "*Break → broke*."),
    MC("e7", "grammar", "Complete a frase sobre ontem.", "Yesterday it ___ a lot, but now Ben is OK.", ["hurt", "hurted", "hurting"], 0,
       "*Hurt* não muda no passado."),
    MC("e8", "vocabulary", "O que significa *suddenly*?", "Suddenly, Ben stopped and cried.", ["de repente", "finalmente", "devagar"], 0),
    ORD("e9", "Monte a frase: \"Mais tarde, começou a nevar.\"", sentence="t2l3-s7", distractors=["begin"]),
    LS("e10", "Qual frase você ouviu?", "t2l3-s15", "choose_text",
       ["The accident happened on Clark Street.", "The accident happens on Clark Street.", "The accident happened on Main Street."], 0),
    LS("e11", "O que significa a pergunta que você ouviu?", "t2l3-s13", "choose_translation",
       ["O que aconteceu no final do filme?", "O que acontece no começo do filme?", "Quando o filme terminou?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l3-s6", "dictation", accept=["After that, we walked to the lake."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t2-l3", TOPIC, "O que aconteceu?",
    "Perguntas sobre o sujeito sem did (What happened? Who called?), os sequenciadores de uma história e os passados began, broke, hurt e fell.",
    ["Perguntar What happened? e Who called? sem did", "Contar uma história em ordem com first, then, after that, later e finally",
     "Falar de pequenos acidentes"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
