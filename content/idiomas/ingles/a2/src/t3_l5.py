from alpha import *

TOPIC = "pre-intermediario-t3"
# might entra aqui; o may modal (possibilidade) é liberado pelo validador a partir desta lição
LEX = ["might"]

SENTENCES = [
    S("t3l5-s1", "I think the Cubs will win this year.", "Eu acho que os Cubs vão ganhar este ano.", highlight=["I think", "will win"]),
    S("t3l5-s2", "I don't think it will rain tomorrow.", "Eu acho que não vai chover amanhã.", highlight=["I don't think", "will"]),
    S("t3l5-s3", "Tom will probably come to the game.", "O Tom provavelmente vai ao jogo.", highlight=["will probably"]),
    S("t3l5-s4", "Emma probably won't come. She's running.", "A Emma provavelmente não vem. Ela vai correr.", highlight=["probably won't"]),
    S("t3l5-s5", "It might snow in April.", "Pode ser que neve em abril.", highlight=["might"]),
    S("t3l5-s6", "I may be late tomorrow.", "Talvez eu me atrase amanhã.", highlight=["may"]),
    S("t3l5-s7", "Maybe I'll go to the game with Tom.", "Talvez eu vá ao jogo com o Tom.", highlight=["Maybe"]),
    S("t3l5-s8", "Perhaps it will be sunny on Saturday.", "Talvez faça sol no sábado.", highlight=["Perhaps"]),
    S("t3l5-s9", "I hope you win the prize!", "Espero que você ganhe o prêmio!", highlight=["hope"]),
    S("t3l5-s10", "One day, Bia will be a famous designer.", "Um dia, a Bia vai ser uma designer famosa."),
    S("t3l5-s11", "In the future, people will work from home.", "No futuro, as pessoas vão trabalhar de casa.", highlight=["will work"]),
    S("t3l5-s12", "Do you believe me?", "Você acredita em mim?"),
    S("t3l5-s13", "I don't want to be rich. I want to be happy.", "Eu não quero ser rico. Eu quero ser feliz."),
    S("t3l5-s14", "The world will be very different in 2050.", "O mundo vai ser muito diferente em 2050.",
      tts="The world will be very different in twenty fifty."),
    S("t3l5-s15", "Will you be at the office tomorrow?", "Você vai estar no escritório amanhã?", highlight=["Will you be"]),
]

SITUATIONS = [
    SIT("t3l5-d1", "A temporada de beisebol",
        "Sexta-feira, 26 de março. No escritório, o Tom só fala do primeiro jogo dos Cubs.",
        [
            L("t3l5-d1-1", "tom", "The first baseball game is next week. I think the Cubs will win this year!", "O primeiro jogo de beisebol é semana que vem. Acho que os Cubs vão ganhar este ano!"),
            L("t3l5-d1-2", "emma", "Tom, you say that every year!", "Tom, você diz isso todo ano!"),
            L("t3l5-d1-3", "tom", "I know. But I believe it! This year will be different.", "Eu sei. Mas eu acredito! Este ano vai ser diferente."),
            L("t3l5-d1-4", "bia", "Will you go to the first game?", "Você vai ao primeiro jogo?"),
            L("t3l5-d1-5", "tom", "Probably. I'll probably take Ben. He loves baseball.", "Provavelmente. Devo levar o Ben. Ele adora beisebol."),
            L("t3l5-d1-6", "emma", "I don't think it will be sunny. It might snow!", "Acho que não vai fazer sol. Pode até nevar!"),
            L("t3l5-d1-7", "tom", "Snow in April? Maybe. It's Chicago!", "Neve em abril? Talvez. É Chicago!"),
            L("t3l5-d1-8", "bia", "I hope the Cubs win. Then you'll be happy for a week!", "Espero que os Cubs ganhem. Aí você vai ficar feliz por uma semana!"),
        ], 2),
    SIT("t3l5-d2", "O prêmio do café",
        "No café, o Sam mostra uma caixa de sorteio no balcão.",
        [
            L("t3l5-d2-1", "sam", "Look, Rafa! There's a prize at the café: a trip to Mexico!", "Olha, Rafa! Tem um prêmio no café: uma viagem para o México!"),
            L("t3l5-d2-2", "rafa", "Really? I hope I win! Maybe I'll go with Bia.", "Sério? Espero ganhar! Talvez eu vá com a Bia."),
            L("t3l5-d2-3", "sam", "You might win. There are only fifty names in the box.", "Você pode ganhar. Só tem cinquenta nomes na caixa."),
            L("t3l5-d2-4", "rafa", "Then I'll probably win!", "Então eu provavelmente vou ganhar!",
              note="O Rafa quase disse *Probably I will win* (✗). *Probably* vem depois de *will*: *I'll probably win*."),
            L("t3l5-d2-5", "sam", "Ha! I don't think you'll win. Linda has twenty tickets!", "Rá! Acho que você não vai ganhar. A Linda tem vinte bilhetes!"),
            L("t3l5-d2-6", "rafa", "Twenty? OK. I won't be rich this year.", "Vinte? Tá. Não vou ficar rico este ano."),
        ], 2),
]

VOCAB = [
    V("v2-probably", "probably", "provavelmente", "advérbio", "ˈprɑːbəbli", "t3l5-s3",
      note="Depois de *will* e antes de *won't*: *He'll probably come. He probably won't come.*"),
    V("v2-hope", "hope", "esperar (desejar), ter esperança", "verbo", "hoʊp", "t3l5-s9",
      note="*Hope* = desejar que aconteça. Esperar alguém é *wait for* (T1). *I hope so!* = espero que sim!"),
    V("v2-future", "future", "futuro", "substantivo", "ˈfjuːtʃər", "t3l5-s11", note="*In the future* = no futuro."),
    V("v2-world", "world", "mundo", "substantivo", "wɝːld", "t3l5-s14", note="O *r* e o *l* juntos: \"uârld\"."),
    V("v2-believe", "believe", "acreditar", "verbo", "bɪˈliːv", "t3l5-s12", note="*Believe someone* = acreditar em alguém, sem *in*: *Do you believe me?*"),
    V("v2-maybe", "maybe", "talvez", "advérbio", "ˈmeɪbi", "t3l5-s7", note="No começo da frase: *Maybe I'll go.* Mais comum que *perhaps* na conversa."),
    V("v2-perhaps", "perhaps", "talvez", "advérbio", "pərˈhæps", "t3l5-s8", note="Igual a *maybe*, um pouco mais formal."),
    V("v2-win", "win", "ganhar, vencer", "verbo", "wɪn", "t3l5-s1",
      note="Irregular: *win – won – won*. Ganhar um jogo ou prêmio é *win*; ganhar dinheiro trabalhando é *earn*."),
    V("v2-prize", "prize", "prêmio", "substantivo", "praɪz", "t3l5-s9", note="*Win a prize* = ganhar um prêmio. O preço é *price* /praɪs/."),
    V("v2-rich", "rich", "rico", "adjetivo", "rɪtʃ", "t3l5-s13", note="Contrário: *poor* (pobre)."),
]

GRAMMAR = [
    G("g-will-previsao", "Will para previsões e opiniões", 6, [
        T("**Will** também faz previsões baseadas em **opinião ou crença** (sem evidência na sua frente): "
          "*I think the Cubs will win this year. In the future, people will work from home.*\n\n"
          "Com *think*, a negativa vai no **think**, não no *will*: *I don't think it will rain* (acho que não vai chover)."),
        TB(["Opinião", "Exemplo"],
           [["I think… will", "I think the Cubs will win."], ["I don't think… will", "I don't think it will rain."], ["Pergunta", "Will you be at the office tomorrow?"]]),
        EX("t3l5-s1"), EX("t3l5-s2"), EX("t3l5-s11"), EX("t3l5-s15"),
        WARN("✗ *I think it won't rain.* → ✓ *I don't think it will rain.*"),
        TIP("Evidência agora (nuvens escuras) → *going to*. Opinião ou crença → *will*."),
    ], practice=["e1", "e2", "e3"]),
    G("g-probably", "Onde vai o probably", 4, [
        T("**Probably** vai **depois de will** e **antes de won't**: *Tom will probably come. Emma probably won't come.* "
          "Com *'ll*: *I'll probably win.*"),
        TB(["Afirmativa", "Negativa"], [["He'll probably come.", "He probably won't come."]]),
        EX("t3l5-s3"), EX("t3l5-s4"),
        WARN("✗ *Probably he will come.* → ✓ *He'll probably come.*\n\n✗ *He won't probably come.* → ✓ *He probably won't come.*"),
    ], practice=["e4", "e5"]),
    G("g-might-may", "Might e may: pode ser que…", 5, [
        T("**Might** e **may** + verbo na base indicam **possibilidade** (talvez aconteça, talvez não). *May* é um pouco mais formal.\n\n"
          "*It might snow in April.* = pode ser que neve em abril.\n\n"
          "**Maybe** e **perhaps** (talvez) vão no começo da frase, com *will*: *Maybe I'll go.*"),
        TB(["Certeza", "Exemplo"], [["quase certo", "Tom will probably come."], ["possível", "It might snow. I may be late."], ["talvez", "Maybe I'll go."]]),
        EX("t3l5-s5"), EX("t3l5-s6"), EX("t3l5-s7"),
        WARN("✗ *It might to snow.* → ✓ *It might snow.*\n\n✗ *Maybe I go to the game.* (para o futuro) → ✓ *Maybe I'll go to the game.*"),
        CULT("Em Chicago, o *Opening Day* dos Cubs, no começo de abril, é quase um feriado: muita gente sai mais cedo do trabalho para ir ao Wrigley Field, mesmo com frio."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a opinião.", "I think the Cubs ___ this year.", ["will win", "win", "are winning"], 0, "Opinião sobre o futuro: *will win*."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I don't think it will rain tomorrow.", "I think it won't rain tomorrow.", "I don't think it rains tomorrow."], 0,
       "A negativa vai no *think*."),
    FB("e3", "grammar", "Complete a pergunta.", "[[1]] you be at the office tomorrow?", [["Will"]], "Pergunta com *will*: *Will you be…?*"),
    MC("e4", "grammar", "Onde vai o *probably*?", "Escolha a frase certa.",
       ["Tom will probably come to the game.", "Probably Tom will come to the game.", "Tom will come probably to the game."], 0,
       "Depois de *will*."),
    MC("e5", "grammar", "Complete a frase.", "Emma ___ come. She's running.", ["probably won't", "won't probably", "probably not will"], 0,
       "Antes de *won't*: *probably won't*."),
    MC("e6", "grammar", "Complete a frase.", "It might ___ in April.", ["snow", "to snow", "snows"], 0, "Depois de *might*, verbo na base, sem *to*."),
    MC("e7", "vocabulary", "O que significa *might* aqui?", "You might win. There are only fifty names in the box.",
       ["pode ser que", "com certeza", "nunca"], 0, "*Might* = possibilidade."),
    MC("e8", "vocabulary", "Qual palavra completa?", "I hope you win the ___!", ["prize", "price", "present"], 0,
       "Prêmio = *prize*. Preço = *price*."),
    ORD("e9", "Monte a frase: \"Talvez eu vá ao jogo com o Tom.\"", sentence="t3l5-s7", distractors=["went"]),
    LS("e10", "Qual frase você ouviu?", "t3l5-s5", "choose_text",
       ["It might snow in April.", "It snowed in April.", "It might rain in April."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l5-s13", "choose_translation",
       ["Eu não quero ser rico. Eu quero ser feliz.", "Eu não sou rico, mas sou feliz.", "Eu quero ser rico e feliz."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l5-s2", "dictation", accept=["I don't think it will rain tomorrow.", "I do not think it will rain tomorrow."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t3-l5", TOPIC, "O que vai acontecer?",
    "Will e won't para previsões e opiniões, I don't think… will, a posição de probably e a possibilidade com might, may, maybe e perhaps.",
    ["Dar opiniões sobre o futuro com will", "Usar I don't think… will e probably no lugar certo",
     "Falar de possibilidades com might e may"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
