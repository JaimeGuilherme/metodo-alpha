from alpha import *

TOPIC = "pre-intermediario-t9"
# sugestões e convites: Why don't we…? / How about + -ing? / What about…? · aceitar e recusar
LEX = []

SENTENCES = [
    S("t9l1-s1", "Why don't we have lunch together?", "Por que a gente não almoça junto?", highlight=["Why don't we"]),
    S("t9l1-s2", "How about going bowling?", "Que tal jogar boliche?", highlight=["How about going"]),
    S("t9l1-s3", "What about Friday night?", "E sexta à noite?", highlight=["What about"]),
    S("t9l1-s4", "I'd love to, but I'm busy.", "Eu adoraria, mas estou ocupada.", highlight=["I'd love to"]),
    S("t9l1-s5", "That sounds great!", "Parece ótimo!"),
    S("t9l1-s6", "This is your invitation.", "Este é o seu convite."),
    S("t9l1-s7", "How about having a picnic in the park?", "Que tal fazer um piquenique no parque?", highlight=["How about having"]),
    S("t9l1-s8", "Why don't we have a barbecue?", "Por que a gente não faz um churrasco?"),
    S("t9l1-s9", "You're my guests.", "Vocês são meus convidados."),
    S("t9l1-s10", "Thanks for the invitation, but I can't come.", "Obrigada pelo convite, mas não posso ir."),
    S("t9l1-s11", "Let's go bowling on Friday.", "Vamos jogar boliche na sexta."),
]

SITUATIONS = [
    SIT("t9l1-d1", "O convite do Tom",
        "Sexta-feira, 22 de outubro. O Tom chega ao escritório com convites para a festa de Halloween da família dele.",
        [
            L("t9l1-d1-1", "tom", "Kate and I are having a Halloween party on Saturday. This is your invitation!", "A Kate e eu vamos dar uma festa de Halloween no sábado. Este é o seu convite!"),
            L("t9l1-d1-2", "bia", "Thanks, Tom! I'd love to come.", "Obrigada, Tom! Eu adoraria ir."),
            L("t9l1-d1-3", "emma", "Thanks for the invitation, Tom. I'd love to, but I'm visiting my parents this weekend.", "Obrigada pelo convite, Tom. Eu adoraria, mas vou visitar os meus pais neste fim de semana.",
              note="Para recusar, os americanos agradecem e dão um motivo: *I'd love to, but…* Só *No* soa grosseiro."),
            L("t9l1-d1-4", "tom", "That's OK. Why don't we have lunch together next week?", "Tudo bem. Por que a gente não almoça junto semana que vem?"),
            L("t9l1-d1-5", "emma", "That sounds great!", "Parece ótimo!"),
            L("t9l1-d1-6", "bia", "And how about going bowling after lunch?", "E que tal jogar boliche depois do almoço?",
              note="Depois de *How about*, o verbo vai para **-ing**: *How about going…?* ✗ *How about go…?*"),
            L("t9l1-d1-7", "tom", "Bowling on a weekday? We have to work!", "Boliche num dia de semana? A gente tem que trabalhar!"),
            L("t9l1-d1-8", "bia", "OK. What about Friday night?", "Tá. E sexta à noite?"),
            L("t9l1-d1-9", "tom", "Friday is perfect. Let's go bowling on Friday.", "Sexta é perfeito. Vamos jogar boliche na sexta."),
        ], 2),
    SIT("t9l1-d2", "Um piquenique em outubro?",
        "No prédio da Bia, a Linda encontra a Bia e o Rafa na entrada.",
        [
            L("t9l1-d2-1", "linda", "The weather is beautiful this Sunday. How about having a picnic in the park?", "O tempo vai estar lindo neste domingo. Que tal fazer um piquenique no parque?"),
            L("t9l1-d2-2", "rafa", "A picnic? In October? It's too cold! Why don't we go bowling?", "Um piquenique? Em outubro? Está frio demais! Por que a gente não vai jogar boliche?",
              note="O Rafa quase perguntou *Why we don't go…?* (✗). Na sugestão, o *don't* vem antes: **Why don't we…?**"),
            L("t9l1-d2-3", "linda", "Bowling? Not for me! Why don't we have a barbecue at my place? Leo and Mia are coming.", "Boliche? Não é para mim! Por que a gente não faz um churrasco lá em casa? O Leo e a Mia vão vir."),
            L("t9l1-d2-4", "bia", "That sounds great! Can we bring something?", "Parece ótimo! A gente pode levar alguma coisa?"),
            L("t9l1-d2-5", "linda", "No, you're my guests. Just bring a funny hat. Halloween is next week!", "Não, vocês são meus convidados. Só tragam um chapéu engraçado. O Halloween é semana que vem!"),
            L("t9l1-d2-6", "rafa", "A funny hat? How about wearing my Cubs cap?", "Um chapéu engraçado? Que tal o meu boné dos Cubs?"),
        ], 2),
]

VOCAB = [
    V("v2-invitation", "invitation", "convite", "substantivo", "ˌɪnvɪˈteɪʃən", "t9l1-s6", note="Do verbo *invite*. *Thanks for the invitation.*"),
    V("v2-barbecue", "barbecue", "churrasco", "substantivo", "ˈbɑːrbɪkjuː", "t9l1-s8", note="Também escrito *BBQ*. Nos EUA, é mais hambúrguer e salsicha do que picanha."),
    V("v2-picnic", "picnic", "piquenique", "substantivo", "ˈpɪknɪk", "t9l1-s7", note="*Have a picnic* = fazer um piquenique."),
    V("v2-bowling", "bowling", "boliche", "substantivo", "ˈboʊlɪŋ", "t9l1-s2", note="*Go bowling* = jogar boliche (como *go running*, *go shopping*)."),
    V("v2-guest", "guest", "convidado, hóspede", "substantivo", "ɡest", "t9l1-s9", note="O *u* é mudo: \"GUÉST\". Também hóspede de hotel."),
    V("v2-id-love-to", "I'd love to", "eu adoraria", "expressão", "aɪd ˈlʌv tə", "t9l1-s4", note="Para aceitar: *I'd love to!* Para recusar com educação: *I'd love to, but…*"),
    V("v2-how-about", "How about…?", "Que tal…?", "expressão", "ˌhaʊ əˈbaʊt", "t9l1-s2", note="Com substantivo (*How about Friday?*) ou **-ing** (*How about going…?*)."),
    V("v2-why-dont-we", "Why don't we…?", "Por que a gente não…?", "expressão", "ˌwaɪ doʊnt wi", "t9l1-s1", note="Sugestão, não pergunta de verdade. Verbo na base: *Why don't we have lunch?*"),
    V("v2-that-sounds-great", "That sounds great!", "Parece ótimo!", "expressão", "ðæt ˌsaʊndz ˈɡreɪt", "t9l1-s5", note="Também *That sounds good / fun!*"),
]

GRAMMAR = [
    G("g-sugestoes", "Why don't we…? How about…? What about…?", 6, [
        T("Três jeitos de sugerir:\n\n"
          "- **Why don't we** + verbo na base: *Why don't we have lunch together?*\n"
          "- **How about** + **-ing** (ou substantivo): *How about going bowling? / How about Friday?*\n"
          "- **What about** + substantivo (ou -ing): *What about Friday night?*\n\n"
          "E o já conhecido **Let's** + verbo: *Let's go bowling on Friday.*"),
        TB(["Sugestão", "Depois vem", "Exemplo"],
           [["Why don't we…?", "verbo na base", "Why don't we have a barbecue?"], ["How about…?", "-ing ou substantivo", "How about having a picnic?"],
            ["What about…?", "substantivo ou -ing", "What about Friday night?"], ["Let's…", "verbo na base", "Let's go bowling."]]),
        EX("t9l1-s1"), EX("t9l1-s2"), EX("t9l1-s3"), EX("t9l1-s7"),
        WARN("✗ *How about go bowling?* → ✓ *How about going bowling?*\n\n✗ *Why we don't have lunch?* → ✓ *Why don't we have lunch?*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-aceitar-recusar", "Aceitar e recusar um convite", 5, [
        T("**Aceitar:** *That sounds great! / I'd love to! / Sure, why not?*\n\n"
          "**Recusar com educação:** agradeça e dê um motivo:\n\n"
          "- *Thanks for the invitation, but I can't come.*\n"
          "- *I'd love to, but I'm busy.*"),
        EX("t9l1-s4"), EX("t9l1-s5"), EX("t9l1-s10"),
        CULT("No **Halloween** (31 de outubro), as crianças se fantasiam e passam de casa em casa pedindo doces (*trick or treat*). Muitos adultos também vão a festas fantasiados. Nos EUA, recusar um convite só com *No* soa grosseiro: sempre agradeça e dê um motivo."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete.", "How about ___ bowling?", ["going", "go", "to go"], 0, "*How about* + **-ing**."),
    MC("e2", "grammar", "Complete.", "___ have lunch together?", ["Why don't we", "Why we don't", "Why not we"], 0, "*Why don't we* + verbo na base."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["How about having a picnic?", "How about have a picnic?", "How about to have a picnic?"], 0, "*-ing* depois de *How about*."),
    FB("e4", "grammar", "Complete a sugestão.", "What [[1]] Friday night?", [["about"]], "*What about* + substantivo."),
    MC("e5", "grammar", "Recuse com educação.", "Tom: This is your invitation for the party on Saturday!",
       ["Thanks! I'd love to, but I'm visiting my parents.", "No.", "No, I don't want."], 0, "Agradeça e dê um motivo."),
    MC("e6", "grammar", "Aceite a sugestão.", "Why don't we have a barbecue?", ["That sounds great!", "I'd love, but…", "Yes, we don't."], 0,
       "*That sounds great!*"),
    MC("e7", "vocabulary", "O que é *an invitation*?", "This is your invitation.", ["um convite", "uma visita", "uma festa"], 0, "*Invitation* = convite."),
    MC("e8", "vocabulary", "O que significa *guests*?", "You're my guests.", ["convidados", "amigos", "vizinhos"], 0, "*Guest* = convidado ou hóspede."),
    MC("e9", "vocabulary", "O que significa *I'd love to*?", "I'd love to, but I'm busy.", ["Eu adoraria", "Eu amo", "Eu amava"], 0, "*I'd love to* = eu adoraria."),
    ORD("e10", "Monte a frase: \"Que tal jogar boliche?\"", sentence="t9l1-s2", distractors=["go"]),
    LS("e11", "Qual frase você ouviu?", "t9l1-s1", "choose_text",
       ["Why don't we have lunch together?", "Why don't we have lunch tomorrow?", "Why we don't have lunch together?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l1-s5", "dictation", accept=["That sounds great!", "That sounds great."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t9-l1", TOPIC, "Vamos…?",
    "Sugestões com Why don't we…?, How about + -ing e What about…?, e como aceitar e recusar convites com educação, no clima do Halloween.",
    ["Sugerir com Why don't we e How about", "Aceitar um convite", "Recusar com educação e um motivo",
     "Conhecer o Halloween nos EUA"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
