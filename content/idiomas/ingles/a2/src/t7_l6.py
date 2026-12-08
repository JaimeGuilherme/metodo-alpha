from alpha import *

TOPIC = "pre-intermediario-t7"
# integração: todos os modais do Tópico (have to, must, mustn't, should, could)
LEX = ["urgent", "care"]

FORM = [
    ("t7l6-f1", "Urgent care. Name: Rafael Costa.", "Urgent care. Nome: Rafael Costa.", None),
    ("t7l6-f2", "Problem: fever, cough and headache, since Wednesday.", "Problema: febre, tosse e dor de cabeça, desde quarta-feira.", None),
    ("t7l6-f3", "Doctor: It's the flu. It isn't serious.", "Médico: É gripe. Não é grave.", None),
    ("t7l6-f4", "You must rest for three days.", "Você deve descansar por três dias.", None),
    ("t7l6-f5", "Take one pill every eight hours.", "Tome um comprimido a cada oito horas.", None),
    ("t7l6-f6", "Drink a lot of water.", "Beba bastante água.", None),
    ("t7l6-f7", "You mustn't go to work this week.", "Você não deve ir trabalhar esta semana.", None),
]
PASSAGE_FORM = " ".join(t for _, t, _, _ in FORM)

MESSAGE = [
    ("t7l6-d2-1", "Hi, Tom! I'm sorry, but I can't come to Ben's baseball game tomorrow.", "Oi, Tom! Desculpa, mas não posso ir ao jogo de beisebol do Ben amanhã.", None),
    ("t7l6-d2-2", "I went to urgent care today. I have the flu.", "Fui ao urgent care hoje. Estou com gripe.", None),
    ("t7l6-d2-3", "It isn't serious, but the doctor says I must rest for three days.", "Não é grave, mas o médico diz que eu devo descansar por três dias.", None),
    ("t7l6-d2-4", "I have to take a pill every eight hours, and I shouldn't go out.", "Tenho que tomar um comprimido a cada oito horas, e não devia sair.", None),
    ("t7l6-d2-5", "Could you tell Ben I'm sorry? I really wanted to see him play!", "Você poderia dizer ao Ben que eu sinto muito? Eu queria muito vê-lo jogar!", None),
    ("t7l6-d2-6", "See you soon! Rafa.", "Até logo! Rafa.", None),
]
PASSAGE_MESSAGE = " ".join(t for _, t, _, _ in MESSAGE)

SENTENCES = [
    S("t7l6-s1", "The pharmacist gave me some pills.", "O farmacêutico me deu uns comprimidos."),
    S("t7l6-s2", "It isn't serious.", "Não é grave.", note="*Serious* é sério ou grave. Para doença, *It isn't serious* = não é grave."),
    S("t7l6-s3", "Rafa was ill for three days.", "O Rafa ficou doente por três dias.", highlight=["was ill"]),
    S("t7l6-s4", "Ask the pharmacist.", "Pergunte ao farmacêutico."),
    S("t7l6-s5", "You must rest for three days.", "Você deve descansar por três dias.", highlight=["must rest"]),
    S("t7l6-s6", "Rafa has a fever and a bad cough.", "O Rafa está com febre e uma tosse forte.", highlight=["has a fever"]),
    S("t7l6-s7", "How long have you been ill?", "Há quanto tempo você está doente?", highlight=["have you been"]),
    S("t7l6-s8", "You don't have to come back.", "Você não precisa voltar.", highlight=["don't have to"]),
    S("t7l6-s9", "Could you take me home, please?", "Você poderia me levar para casa, por favor?", highlight=["Could you"]),
    S("t7l6-s10", "You shouldn't go out this week.", "Você não devia sair esta semana."),
]

SITUATIONS = [
    SIT("t7l6-d1", "O Rafa no urgent care",
        "Sábado, 24 de julho. O Rafa está doente desde quarta-feira, e a Emma o leva ao urgent care do bairro.",
        [
            L("t7l6-d1-1", "emma", "Rafa, you look terrible. What's the matter?", "Rafa, você está com uma cara péssima. O que foi?"),
            L("t7l6-d1-2", "rafa", "I have a fever and a bad cough. And my head hurts.", "Estou com febre e uma tosse forte. E a minha cabeça dói.",
              note="O Rafa quase disse *I'm with fever* (✗). \"Estou com febre\" é **I have a fever**."),
            L("t7l6-d1-3", "emma", "How long have you been ill?", "Há quanto tempo você está doente?"),
            L("t7l6-d1-4", "rafa", "Since Wednesday. I couldn't sleep last night.", "Desde quarta. Não consegui dormir ontem à noite."),
            L("t7l6-d1-5", "emma", "You should see a doctor. Come on, I can drive you to urgent care.", "Você devia ver um médico. Vamos, eu te levo de carro ao urgent care."),
            L("t7l6-d1-6", "emma", "Well? What did the doctor say? Is it serious?", "E aí? O que o médico disse? É grave?"),
            L("t7l6-d1-7", "rafa", "No, it isn't serious. It's the flu. I must rest for three days, and I mustn't go to work.",
              "Não, não é grave. É gripe. Eu devo descansar por três dias e não posso ir trabalhar.",
              note="O Rafa quase disse *I must to rest* (✗). Depois de *must*, o verbo vem sem *to*."),
            L("t7l6-d1-8", "emma", "Do you have to take medicine?", "Você tem que tomar remédio?"),
            L("t7l6-d1-9", "rafa", "Yes. The pharmacist gave me some pills. I have to take one pill every eight hours.", "Sim. O farmacêutico me deu uns comprimidos. Tenho que tomar um a cada oito horas."),
            L("t7l6-d1-10", "emma", "And you should drink a lot of water. Do you have to come back?", "E você devia beber bastante água. Você tem que voltar?"),
            L("t7l6-d1-11", "rafa", "No, I don't have to come back. Could you take me home, please? I want to lie down.", "Não, não preciso voltar. Você poderia me levar para casa, por favor? Quero deitar."),
            L("t7l6-d1-12", "emma", "Of course. Get better soon!", "Claro. Melhoras!"),
        ], 3),
    SIT("t7l6-d2", "Mensagem para o Tom",
        "O Rafa ia ver o jogo de beisebol do Ben com o Tom no domingo. À noite, ele escreve para o Tom. Ouça a leitura.",
        [L(i, "rafa", t, tr, tts=tts) for i, t, tr, tts in MESSAGE], 2),
]

VOCAB = [
    V("v2-pill", "pill", "comprimido", "substantivo", "pɪl", "t7l6-s1", note="*Take a pill* = tomar um comprimido."),
    V("v2-serious", "serious", "sério, grave", "adjetivo", "ˈsɪriəs", "t7l6-s2", note="\"SÍ-ri-âs\". *Are you serious?* = você está falando sério?"),
    V("v2-ill", "ill", "doente", "adjetivo", "ɪl", "t7l6-s3", note="No americano, *sick* é mais comum na conversa: *I'm sick*. *Ill* é um pouco mais formal."),
    V("v2-pharmacist", "pharmacist", "farmacêutico", "substantivo", "ˈfɑːrməsɪst", "t7l6-s4", note="O *ph* soa *f*. A farmácia é *pharmacy* ou *drugstore*."),
]

GRAMMAR = [
    G("g-modais-revisao", "Os modais do Tópico juntos", 7, [
        T("Neste Tópico você aprendeu a dar regras, conselhos e pedidos. Todos estes vêm com o **verbo na base**, sem *to* (menos *have to*, que já tem o *to*):"),
        TB(["Modal", "Uso", "Exemplo"],
           [["have to / has to", "obrigação (de fora)", "I have to take a pill every eight hours."],
            ["don't have to", "não precisa", "You don't have to come back."],
            ["must", "obrigação (regra escrita, ordem)", "You must rest for three days."],
            ["mustn't", "proibido", "You mustn't go to work this week."],
            ["should / shouldn't", "conselho", "You shouldn't go out this week."],
            ["could / couldn't", "conseguia; pedido educado", "Could you take me home, please?"]]),
        EX("t7l6-s5"), EX("t7l6-s8"), EX("t7l6-s9"), EX("t7l6-s10"),
        WARN("✗ *You must to rest.* → ✓ *You must rest.*\n\n✗ *I'm with fever.* → ✓ *I have a fever.*\n\n"
             "*Mustn't* (proibido) ≠ *don't have to* (não precisa)."),
        CULT("No **urgent care** dos EUA você é atendido sem consulta marcada, para problemas que não são graves. Na recepção, você preenche uma ficha com o nome, o problema e desde quando. Remédios com receita ficam com o farmacêutico, no fundo da farmácia."),
    ], practice=["e4", "e5", "e6", "e7", "e8"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia a ficha do urgent care e responda.", "What's the matter with Rafa?", ["He has the flu.", "He hurt his back.", "He has a toothache."], 0,
       passage=PASSAGE_FORM, expl="*Doctor: It's the flu.*"),
    MC("e2", "reading", "Leia a ficha do urgent care e responda.", "How often does Rafa have to take a pill?", ["Every eight hours.", "Every three days.", "Once a week."], 0,
       passage=PASSAGE_FORM, expl="*Take one pill every eight hours.*"),
    MC("e3", "reading", "Leia a mensagem do Rafa e responda.", "Why is Rafa writing to Tom?", ["He can't go to Ben's baseball game.", "He has to work tomorrow.", "He wants to see a doctor."], 0,
       passage=PASSAGE_MESSAGE, expl="*I'm sorry, but I can't come to Ben's baseball game tomorrow.*"),
    MC("e4", "grammar", "Complete.", "You ___ rest for three days.", ["must", "must to", "musts"], 0, "*Must* + verbo na base."),
    MC("e5", "grammar", "Qual é o sentido?", "You don't have to come back.", ["Você não precisa voltar.", "Você não pode voltar.", "Você não devia voltar."], 0,
       "*Don't have to* = não precisa."),
    MC("e6", "grammar", "Como se diz \"Estou com febre\"?", "Escolha a frase certa.", ["I have a fever.", "I'm with fever.", "I'm fever."], 0, "\"Estou com\" = *I have*."),
    FB("e7", "grammar", "Complete o pedido educado.", "[[1]] you take me home, please?", [["Could", "could"]], "Pedido educado: *Could you…?*"),
    MC("e8", "grammar", "Complete o conselho.", "You ___ go out this week.", ["shouldn't", "don't should", "shouldn't to"], 0, "Conselho negativo: **shouldn't**."),
    MC("e9", "vocabulary", "O que é *a pharmacist*?", "Ask the pharmacist.", ["farmacêutico", "farmácia", "remédio"], 0, "A pessoa: *pharmacist*. O lugar: *pharmacy* ou *drugstore*."),
    MC("e10", "vocabulary", "O que significa *It isn't serious*?", "It's the flu. It isn't serious.", ["Não é grave.", "Não é sério que você está doente.", "Não é rápido."], 0,
       "Para doença, *serious* = grave."),
    LS("e11", "Qual frase você ouviu?", "t7l6-d1-4", "choose_text",
       ["Since Wednesday. I couldn't sleep last night.", "Since Wednesday. I could sleep last night.", "Since Tuesday. I couldn't sleep last night."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l6-s3", "dictation", accept=["Rafa was ill for three days."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t7-l6", TOPIC, "Integração: o Rafa no urgent care",
    "Revisão dos modais do Tópico com o Rafa doente: a consulta no urgent care, a ficha de atendimento e a mensagem dele para o Tom.",
    ["Usar have to, must, should e could juntos", "Ler uma ficha de atendimento",
     "Entender uma mensagem narrada", "Falar de doença sem o \"estou com\""],
    30, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
