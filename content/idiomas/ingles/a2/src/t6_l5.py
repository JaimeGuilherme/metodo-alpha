from alpha import *

TOPIC = "pre-intermediario-t6"
LEX = []

DIARY = [
    ("t6l5-d1-1", "Sunday, May 16. I'm at O'Hare now. My visit was wonderful.", "Domingo, 16 de maio. Estou em O'Hare agora. A minha visita foi maravilhosa.",
     "Sunday, May sixteenth. I'm at O'Hare now. My visit was wonderful."),
    ("t6l5-d1-2", "On May 5, Bia turned 27. Rafa cooked dinner for us, and Emma brought a cake.", "No dia 5 de maio, a Bia fez 27 anos. O Rafa fez o jantar para nós, e a Emma trouxe um bolo.",
     "On May fifth, Bia turned twenty-seven. Rafa cooked dinner for us, and Emma brought a cake."),
    ("t6l5-d1-3", "Bia made a wish, and we stayed up all night.", "A Bia fez um pedido, e nós ficamos acordados a noite toda.", None),
    ("t6l5-d1-4", "On the weekend, we went to a small town in Michigan.", "No fim de semana, fomos a uma cidadezinha em Michigan.", None),
    ("t6l5-d1-5", "In two weeks, I've seen the river, the lake and the tallest tower in Chicago.", "Em duas semanas, eu vi o rio, o lago e a torre mais alta de Chicago.", None),
    ("t6l5-d1-6", "I've eaten Chicago pizza, and I've heard jazz in a club.", "Comi pizza de Chicago e ouvi jazz num clube.", None),
    ("t6l5-d1-7", "Bia has a lot of friends here. I've never seen her this happy.", "A Bia tem muitos amigos aqui. Nunca vi a minha filha tão feliz.", None),
    ("t6l5-d1-8", "Now I have amazing memories of Chicago.", "Agora eu tenho lembranças incríveis de Chicago.", None),
]
PASSAGE_DIARY = " ".join(t for _, t, _, _ in DIARY)

SENTENCES = [
    S("t6l5-s1", "It was an amazing visit!", "Foi uma visita incrível!"),
    S("t6l5-s2", "Give me a hug!", "Me dá um abraço!"),
    S("t6l5-s3", "A big kiss to everyone in Belo Horizonte!", "Um beijo grande para todo mundo em Belo Horizonte!"),
    S("t6l5-s4", "Make a wish!", "Faça um pedido!"),
    S("t6l5-s5", "I have wonderful memories of this trip.", "Eu tenho lembranças maravilhosas desta viagem."),
    S("t6l5-s6", "I saw the Cubs game yesterday.", "Eu vi o jogo dos Cubs ontem.", highlight=["saw", "yesterday"]),
    S("t6l5-s7", "Have you packed everything?", "Você já arrumou tudo?", highlight=["Have you packed"]),
    S("t6l5-s8", "I've had a wonderful time.", "Eu me diverti muito.", highlight=["I've had"]),
]

SITUATIONS = [
    SIT("t6l5-d1", "O diário da Helena",
        "Domingo, 16 de maio. No aeroporto, a Helena escreve em inglês no diário da viagem. Ouça a leitura.",
        [L(i, "helena", t, tr, tts=tts) for i, t, tr, tts in DIARY], 3),
    SIT("t6l5-d2", "Despedida em O'Hare",
        "Pouco antes, a Bia e o Rafa se despedem da Helena no aeroporto.",
        [
            L("t6l5-d2-1", "rafa", "Helena, have you packed everything?", "Helena, você já arrumou tudo?"),
            L("t6l5-d2-2", "helena", "Yes. I've already checked my bag.", "Já. Já despachei a mala."),
            L("t6l5-d2-3", "bia", "Did you enjoy your visit?", "Você gostou da visita?"),
            L("t6l5-d2-4", "helena", "It was amazing! I've had a wonderful time.", "Foi incrível! Eu me diverti muito."),
            L("t6l5-d2-5", "rafa", "And I saw the Cubs game with you yesterday!", "E eu vi o jogo dos Cubs com você ontem!",
              note="O Rafa quase disse *I've seen the Cubs game yesterday* (✗). Com *yesterday*, o passado simples: *I saw*."),
            L("t6l5-d2-6", "helena", "Yes! I have wonderful memories of this trip.", "É! Eu tenho lembranças maravilhosas desta viagem."),
            L("t6l5-d2-7", "bia", "When are you going to come back?", "Quando você vai voltar?"),
            L("t6l5-d2-8", "helena", "Maybe in December. Come here. Give me a hug!", "Talvez em dezembro. Vem cá. Me dá um abraço!"),
            L("t6l5-d2-9", "bia", "A big kiss to everyone in Belo Horizonte!", "Um beijo grande para todo mundo em Belo Horizonte!"),
            L("t6l5-d2-10", "helena", "I will. And Bia, remember your birthday wish!", "Pode deixar. E, Bia, lembre do seu pedido de aniversário!"),
            L("t6l5-d2-11", "rafa", "Have a good flight, Helena!", "Boa viagem, Helena!"),
        ], 2),
]

VOCAB = [
    V("v2-amazing", "amazing", "incrível, maravilhoso", "adjetivo", "əˈmeɪzɪŋ", "t6l5-s1", note="Mais forte que *good* e *nice*: *It was amazing!*"),
    V("v2-kiss", "kiss", "beijo; beijar", "substantivo / verbo", "kɪs", "t6l5-s3", note="No fim de mensagem, *Love* ou *xoxo* (beijos e abraços)."),
    V("v2-hug", "hug", "abraço; abraçar", "substantivo / verbo", "hʌɡ", "t6l5-s2", note="*Give me a hug!* = me dá um abraço!"),
    V("v2-wish", "wish", "desejo, pedido; desejar", "substantivo / verbo", "wɪʃ", "t6l5-s4",
      note="*Make a wish* = fazer um pedido (no aniversário). *Best wishes* = felicidades."),
    V("v2-memory", "memory", "lembrança; memória", "substantivo", "ˈmeməri", "t6l5-s5", note="Plural: *memories*. *Memories of Chicago* = lembranças de Chicago."),
]

GRAMMAR = [
    G("g-revisao-t6", "Revisão: o que eu fiz × quando eu fiz", 7, [
        T("O diário da Helena mistura os dois tempos do Tópico:\n\n"
          "- **present perfect** para o balanço da viagem, sem data: *I've seen the river.* *I've eaten Chicago pizza.* *I've never seen her this happy.*\n"
          "- **passado simples** para os fatos com data: *On May 5, Bia turned 27.* *On the weekend, we went to Michigan.*\n\n"
          "E as palavras do Tópico: *ever*, *never*, *just*, *already*, *yet*, *for*, *since*."),
        TB(["Tempo", "Exemplo", "Tem data?"],
           [["present perfect", "I've heard jazz in a club.", "não"], ["past simple", "On May 5, Bia turned 27.", "sim"],
            ["present perfect", "I've already checked my bag.", "não"], ["past simple", "I saw the Cubs game yesterday.", "sim"]]),
        EX("t6l5-s7"), EX("t6l5-s8"), EX("t6l5-s6"),
        WARN("✗ *I've seen it yesterday.* → ✓ *I saw it yesterday.*\n\n✗ *Bia has turned 27 on May 5.* → ✓ *Bia turned 27 on May 5.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-despedida", "Despedidas: hug, kiss, wish", 3, [
        T("Expressões de despedida e de aniversário:\n\n"
          "- *Give me a hug!* = me dá um abraço!\n"
          "- *A big kiss to everyone!* = um beijo para todo mundo!\n"
          "- *Make a wish!* = faça um pedido! (antes de soprar as velas)\n"
          "- *Have a good flight!* = boa viagem! (de avião)"),
        EX("t6l5-s2"), EX("t6l5-s3"), EX("t6l5-s4"),
        CULT("Nos EUA, abraço é comum entre amigos e família, mas beijo no rosto não: entre colegas, o normal é um aperto de mão ou um abraço rápido."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o diário da Helena e responda.", "How old did Bia turn on May 5?", ["27.", "26.", "28."], 0, passage=PASSAGE_DIARY,
       expl="*On May 5, Bia turned 27.*"),
    MC("e2", "reading", "Leia o diário da Helena e responda.", "Who brought a cake?", ["Emma.", "Rafa.", "Helena."], 0, passage=PASSAGE_DIARY,
       expl="*Rafa cooked dinner for us, and Emma brought a cake.*"),
    MC("e3", "reading", "Leia o diário da Helena e responda.", "Has Helena heard jazz in Chicago?", ["Yes, she has.", "No, she hasn't.", "Yes, she did."], 0,
       passage=PASSAGE_DIARY, expl="*I've heard jazz in a club.*"),
    MC("e4", "grammar", "Com *yesterday*, complete.", "I ___ the Cubs game yesterday.", ["saw", "have seen", "'ve saw"], 0, "Com data: passado simples."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I've already checked my bag.", "I already have checked my bag.", "I've checked already my bag."], 0,
       "*Already* entre *have* e o particípio."),
    FB("e6", "grammar", "Complete com o particípio de *have*.", "I've [[1]] a wonderful time.", [["had"]], "*Have – had – had*."),
    MC("e7", "vocabulary", "O que é *a hug*?", "Give me a hug!", ["um abraço", "um beijo", "um presente"], 0, "*Hug* = abraço."),
    MC("e8", "vocabulary", "Complete: \"Faça um pedido!\"", "Make a ___!", ["wish", "kiss", "memory"], 0, "*Make a wish*."),
    MC("e9", "vocabulary", "O que significa *amazing*?", "It was an amazing visit!", ["incrível", "rápida", "cansativa"], 0, "*Amazing* = incrível."),
    ORD("e10", "Monte a frase: \"Eu me diverti muito.\"", sentence="t6l5-s8", distractors=["have"]),
    LS("e11", "Qual frase você ouviu?", "t6l5-d1-7", "choose_text",
       ["Bia has a lot of friends here. I've never seen her this happy.", "Bia had a lot of friends here. I've never seen her this happy.",
        "Bia has a lot of friends here. I've always seen her this happy."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l5-s2", "dictation", accept=["Give me a hug!", "Give me a hug."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t6-l5", TOPIC, "Integração: a visita da Helena",
    "Revisão do Tópico com o diário da Helena e a despedida em O'Hare: present perfect para o balanço da viagem, passado simples para as datas, e as palavras de despedida.",
    ["Escolher entre present perfect e passado simples num texto", "Entender um diário de viagem",
     "Despedir-se com hug, kiss e wish", "Contar o aniversário da Bia"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
