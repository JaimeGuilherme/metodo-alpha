from alpha import *

TOPIC = "pre-intermediario-t1"
LEX = []

DIARY = [
    ("t1l5-d2-1", "January 10. I'm on the plane to Chicago now.", "10 de janeiro. Estou no avião para Chicago agora.",
     "January tenth. I'm on the plane to Chicago now."),
    ("t1l5-d2-2", "My holidays in Mexico were wonderful.", "As minhas festas no México foram maravilhosas.", None),
    ("t1l5-d2-3", "I stayed with my uncle and aunt in Guadalajara for a month.", "Eu fiquei com os meus tios em Guadalajara por um mês.", None),
    ("t1l5-d2-4", "We cooked together every day, and in the evening we played cards.", "Nós cozinhamos juntos todo dia e, à noite, jogávamos cartas.", None),
    ("t1l5-d2-5", "On New Year's Eve, we stayed at a hotel near the beach.", "No Réveillon, nós ficamos num hotel perto da praia.", None),
    ("t1l5-d2-6", "We watched the fireworks there, and we laughed a lot.", "Nós vimos os fogos lá e rimos muito.", None),
    ("t1l5-d2-7", "My aunt cried at the airport. I didn't want to leave!", "A minha tia chorou no aeroporto. Eu não queria ir embora!", None),
    ("t1l5-d2-8", "Now my suitcase is full of gifts, and my passport is in my bag.", "Agora a minha mala está cheia de presentes, e o meu passaporte está na bolsa.", None),
]
PASSAGE_DIARY = " ".join(t for _, t, _, _ in DIARY)

SENTENCES = [
    S("t1l5-s1", "Welcome back, Sam!", "Bem-vindo de volta, Sam!"),
    S("t1l5-s2", "When did you get back from Mexico?", "Quando você voltou do México?", highlight=["get back"]),
    S("t1l5-s3", "My flight arrived in Chicago at midnight.", "O meu voo chegou a Chicago à meia-noite.", highlight=["arrived in"],
      note="*Arrive in* + cidade ou país; *arrive at* + lugar menor (aeroporto, hotel). Nunca *arrive to*."),
    S("t1l5-s4", "The flight was long, and I was very tired.", "O voo foi longo, e eu estava muito cansado."),
    S("t1l5-s5", "My suitcase was very big.", "A minha mala estava enorme."),
    S("t1l5-s6", "There were many gifts in my suitcase.", "Tinha muitos presentes na minha mala."),
    S("t1l5-s7", "This gift is for you, Bia!", "Este presente é para você, Bia!"),
    S("t1l5-s8", "I need my passport for the flight.", "Eu preciso do passaporte para o voo."),
    S("t1l5-s9", "I stayed with my uncle and aunt in Guadalajara.", "Eu fiquei com os meus tios em Guadalajara."),
    S("t1l5-s10", "How were your holidays?", "Como foram as suas festas?",
      note="*Holidays* no plural = o período de festas (Natal e Ano-Novo). *Were*, porque *holidays* é plural."),
    S("t1l5-s11", "My aunt cooked every day, and I helped her.", "A minha tia cozinhou todo dia, e eu ajudei."),
    S("t1l5-s12", "I didn't want to come back!", "Eu não queria voltar!"),
]

SITUATIONS = [
    SIT("t1l5-d1", "De volta ao café",
        "Segunda-feira, 11 de janeiro. A Bia e o Rafa passam no café da Clark Street, e o Sam está de volta ao balcão.",
        [
            L("t1l5-d1-1", "sam", "Bia! Rafa! Hi!", "Bia! Rafa! Oi!"),
            L("t1l5-d1-2", "bia", "Sam! Welcome back! How were your holidays?", "Sam! Bem-vindo de volta! Como foram as suas festas?"),
            L("t1l5-d1-3", "sam", "They were wonderful, thanks!", "Foram maravilhosas, obrigado!"),
            L("t1l5-d1-4", "rafa", "When did you arrive in Chicago?", "Quando você chegou a Chicago?",
              note="O Rafa quase disse *arrive to Chicago* (✗). Com cidade, é *arrive in*: *arrive in Chicago*."),
            L("t1l5-d1-5", "sam", "On Sunday night. My flight arrived at midnight.", "No domingo à noite. O meu voo chegou à meia-noite."),
            L("t1l5-d1-6", "bia", "Midnight? Were you tired?", "Meia-noite? Você estava cansado?"),
            L("t1l5-d1-7", "sam", "Yes, I was! And my suitcase was very big.", "Estava, sim! E a minha mala estava enorme."),
            L("t1l5-d1-8", "rafa", "Big? Why?", "Enorme? Por quê?"),
            L("t1l5-d1-9", "sam", "Because it's full of gifts. This one is for you, Bia!", "Porque está cheia de presentes. Este aqui é para você, Bia!"),
            L("t1l5-d1-10", "bia", "For me? Thank you, Sam! It's beautiful!", "Para mim? Obrigada, Sam! É lindo!"),
            L("t1l5-d1-11", "rafa", "Is it nice to come back home?", "É bom voltar para casa?"),
            L("t1l5-d1-12", "sam", "Yes, it is. I love Mexico, but Chicago is my home too!", "É, sim. Eu amo o México, mas Chicago também é a minha casa!"),
        ], 3),
    SIT("t1l5-d2", "O diário de viagem do Sam",
        "No avião de volta, o Sam escreve no celular um diário das férias. Ouça a leitura.",
        [L(i, "sam", t, tr, tts=tts) for i, t, tr, tts in DIARY], 2),
]

VOCAB = [
    V("v2-get-back", "get back", "voltar (para casa, para a cidade)", "phrasal verb", "ˌɡet ˈbæk", "t1l5-s2",
      note="Item 22 da trilha. *Get back from* + lugar de onde você vem: *When did you get back from Mexico?* "
           "Parecido com *come back* (A1). O passado *got back* chega no T2.",
      tags=["phrasal-verb"]),
    V("v2-flight", "flight", "voo", "substantivo", "flaɪt", "t1l5-s3",
      note="O *gh* é mudo: \"fláit\". *A long flight* = um voo longo."),
    V("v2-suitcase", "suitcase", "mala de viagem", "substantivo", "ˈsuːtkeɪs", "t1l5-s5",
      note="Não confunda com *suit* (terno). *Bag* é qualquer bolsa ou sacola."),
    V("v2-gift", "gift", "presente", "substantivo", "ɡɪft", "t1l5-s7",
      note="Sinônimo de *present* (T1-l1). *Gift* é comum em lojas: *gift shop*, *gift card*."),
    V("v2-passport", "passport", "passaporte", "substantivo", "ˈpæspɔːrt", "t1l5-s8"),
]

GRAMMAR = [
    G("g-revisao-passado", "Revisão: was/were ou did?", 6, [
        T("O Tópico trouxe dois tipos de passado. A pergunta-chave é: **o verbo principal é *be*?**\n\n"
          "- Se é *be* (estar, ser, ficar cansado…), use **was/were**: *Were you tired?* *I wasn't tired.*\n"
          "- Se é outro verbo, use **did/didn't** + verbo na base, e **-ed** na afirmativa: *Did you stay?* *I stayed.* *I didn't stay.*"),
        TB(["", "Com be", "Com outros verbos"],
           [["Afirmativa", "I was tired.", "I stayed with my aunt."], ["Negativa", "I wasn't tired.", "I didn't stay at home."],
            ["Pergunta", "Were you tired?", "Did you stay at a hotel?"]]),
        EX("t1l5-s4"), EX("t1l5-s9"), EX("t1l5-s12"),
        WARN("✗ *Did you were tired?* → ✓ *Were you tired?*\n\n✗ *Were you stay at a hotel?* → ✓ *Did you stay at a hotel?*"),
    ], practice=["e1", "e2", "e4"]),
    G("g-perguntas-viagem", "Perguntas de volta de viagem", 5, [
        T("Quatro perguntas resolvem a conversa com quem voltou de viagem:\n\n"
          "- *How were your holidays?* (como foram as festas?)\n"
          "- *When did you get back?* (quando você voltou?)\n"
          "- *Did you have a good time?* (você se divertiu?)\n"
          "- *Where did you stay?* (onde você ficou?)\n\n"
          "Para dizer onde você chegou, **arrive in** + cidade ou país, **arrive at** + lugar menor."),
        TB(["Chegar", "Exemplo"], [["arrive in + cidade, país", "My flight arrived in Chicago."], ["arrive at + aeroporto, hotel", "We arrived at the hotel."]]),
        EX("t1l5-s2"), EX("t1l5-s3"), EX("t1l5-s10"),
        WARN("✗ *I arrived to Chicago.* → ✓ *I arrived in Chicago.* (o *to* é de *go to*, não de *arrive*)"),
        CULT("*Welcome back!* é o jeito simpático de receber alguém que voltou de viagem ou de férias, no trabalho ou entre amigos."),
    ], practice=["e3", "e5"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a pergunta.", "___ you tired on Sunday night?", ["Were", "Did", "Was"], 0,
       "*Tired* vem com *be*: **Were** you tired?"),
    MC("e2", "grammar", "Complete a pergunta.", "When ___ you get back from Mexico?", ["did", "were", "was"], 0,
       "*Get back* não é *be*: **did** + verbo na base."),
    FB("e3", "grammar", "Complete com a preposição certa.", "My flight arrived [[1]] Chicago at midnight.", [["in"]],
       "*Arrive in* + cidade. Nunca *arrive to*."),
    MC("e4", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.",
       ["How were your holidays?", "How was your holidays?", "How did your holidays?"], 0,
       "*Holidays* é plural e o verbo é *be*: **were**."),
    MC("e5", "vocabulary", "O que significa *get back*?", "When did you get back from Mexico?",
       ["voltar (para casa, para a cidade)", "sair de casa", "esperar alguém"], 0, "*Get back* = voltar."),
    MC("e6", "vocabulary", "O que é *suitcase*?", "My suitcase was very big.", ["mala de viagem", "terno", "caixa de papelão"], 0,
       "*Suitcase* = mala. *Suit* sozinho é terno."),
    ORD("e7", "Monte a frase: \"Eu fiquei com os meus tios em Guadalajara.\"", sentence="t1l5-s9", distractors=["stay"]),
    MC("e8", "reading", "Leia o diário do Sam e responda.", "Where did Sam stay in Guadalajara?",
       ["With his uncle and aunt.", "At a hotel near the beach.", "With Bia and Rafa."], 0, passage=PASSAGE_DIARY,
       expl="*I stayed with my uncle and aunt in Guadalajara for a month.* O hotel foi só no Réveillon."),
    MC("e9", "reading", "Leia o diário do Sam e responda.", "Who cried at the airport?",
       ["His aunt.", "Sam.", "His uncle."], 0, passage=PASSAGE_DIARY, expl="*My aunt cried at the airport.*"),
    LS("e10", "Qual frase você ouviu?", "t1l5-s3", "choose_text",
       ["My flight arrived in Chicago at midnight.", "My flight arrives in Chicago at midnight.", "My flight arrived in Chicago at night."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t1l5-s7", "choose_translation",
       ["Este presente é para você, Bia!", "Este passaporte é seu, Bia!", "Esta mala é para você, Bia!"], 0),
    LS("e12", "Escreva a pergunta que você ouviu.", "t1l5-s2", "dictation", accept=["When did you get back from Mexico?"], use=P),
]

LESSON = lesson(
    "pre-intermediario-t1-l5", TOPIC, "Integração: o Sam volta do México",
    "Revisão do Tópico com a volta do Sam: was/were, -ed e did juntos, perguntas de viagem e o phrasal verb get back.",
    ["Escolher entre was/were e did nas perguntas e negativas", "Conversar com quem voltou de viagem",
     "Usar arrive in/at e get back", "Entender um diário de viagem curto"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
