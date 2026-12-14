from alpha import *

TOPIC = "intermediario-t3"
LEX = []

SENTENCES = [
    S("t3l1-s1", "We were able to finish the project before the deadline.", "A gente conseguiu terminar o projeto antes do prazo.", highlight=["were able to"]),
    S("t3l1-s2", "Bia managed to finish the presentation at the last minute.", "A Bia conseguiu terminar a apresentação no último minuto.", highlight=["managed to"]),
    S("t3l1-s3", "I wasn't able to sleep last night.", "Eu não consegui dormir ontem à noite."),
    S("t3l1-s4", "Will you be able to come to the meeting on Friday?", "Você vai conseguir vir à reunião na sexta?", highlight=["Will you be able to"]),
    S("t3l1-s5", "I've never been able to swim fast.", "Eu nunca consegui nadar rápido.", highlight=["'ve never been able to"]),
    S("t3l1-s6", "Emma could swim when she was five.", "A Emma sabia nadar quando tinha cinco anos.", highlight=["could"]),
    S("t3l1-s7", "Yesterday, Emma managed to swim two miles.", "Ontem, a Emma conseguiu nadar três quilômetros.", literal="…duas milhas."),
    S("t3l1-s8", "Tom set up a meeting with the client.", "O Tom marcou uma reunião com o cliente.", highlight=["set up"]),
    S("t3l1-s9", "Rafa set up the new computer in ten minutes.", "O Rafa configurou o computador novo em dez minutos."),
    S("t3l1-s10", "My cousin set up a small restaurant last year.", "A minha prima abriu um pequeno restaurante no ano passado."),
    S("t3l1-s11", "Running a triathlon is a big challenge.", "Fazer um triatlo é um grande desafio."),
    S("t3l1-s12", "The client loved our presentation.", "O cliente adorou a nossa apresentação."),
    S("t3l1-s13", "Finishing the app in two weeks is impossible.", "Terminar o app em duas semanas é impossível."),
    S("t3l1-s14", "The team made a big effort, and we succeeded.", "A equipe se esforçou muito, e a gente conseguiu."),
    S("t3l1-s15", "Did you get to the airport in time?", "Você chegou ao aeroporto a tempo?", highlight=["in time"]),
    S("t3l1-s16", "I couldn't open the file, but Rafa managed to fix it.", "Eu não consegui abrir o arquivo, mas o Rafa conseguiu consertar."),
]

SITUATIONS = [
    SIT("t3l1-d1", "O cliente adorou",
        "Quinta-feira, 24 de fevereiro. No escritório, o Tom traz uma notícia para a Bia e a Emma, que trabalham no redesign de um app.",
        [
            L("t3l1-d1-1", "tom", "Bia, Emma, the client loved the presentation!", "Bia, Emma, o cliente adorou a apresentação!"),
            L("t3l1-d1-2", "bia", "Really? We managed to finish it at the last minute.", "Sério? A gente conseguiu terminar no último minuto."),
            L("t3l1-d1-3", "emma", "Bia worked until midnight. I wasn't able to stay so late.", "A Bia trabalhou até meia-noite. Eu não consegui ficar até tão tarde."),
            L("t3l1-d1-4", "tom", "Well, you both made a big effort, and we succeeded. Thank you.", "Bom, vocês duas se esforçaram muito, e a gente conseguiu. Obrigado."),
            L("t3l1-d1-5", "bia", "Will we be able to finish the app by June?", "A gente vai conseguir terminar o app até junho?"),
            L("t3l1-d1-6", "tom", "It's a big challenge, but it isn't impossible. I've set up a meeting with the client for Monday.",
              "É um grande desafio, mas não é impossível. Eu marquei uma reunião com o cliente para segunda."),
            L("t3l1-d1-7", "emma", "Can I come too?", "Eu posso ir também?"),
            L("t3l1-d1-8", "tom", "Of course. And Bia, can you set up the laptop and the screen before the meeting?",
              "Claro. E, Bia, você pode preparar o notebook e a tela antes da reunião?"),
            L("t3l1-d1-9", "bia", "Sure. Last time, my laptop didn't work, but Rafa managed to fix it.",
              "Claro. Da última vez, o meu notebook não funcionou, mas o Rafa conseguiu resolver."),
        ], 3),
    SIT("t3l1-d2", "Duas milhas na piscina",
        "Domingo, 27 de fevereiro. A Emma encontra o Rafa e o Sam no café depois do treino de natação.",
        [
            L("t3l1-d2-1", "rafa", "How was the pool, Emma?", "Como foi a piscina, Emma?"),
            L("t3l1-d2-2", "emma", "Great! I managed to swim two miles today!", "Ótima! Hoje eu consegui nadar duas milhas!"),
            L("t3l1-d2-3", "sam", "Two miles? I've never been able to swim for more than ten minutes.", "Duas milhas? Eu nunca consegui nadar mais de dez minutos."),
            L("t3l1-d2-4", "emma", "In January, I couldn't swim one mile. Now it's easy!", "Em janeiro, eu não conseguia nadar uma milha. Agora é fácil!"),
            L("t3l1-d2-5", "rafa", "And the triathlon is in August. Will you be ready?", "E o triatlo é em agosto. Você vai estar pronta?"),
            L("t3l1-d2-6", "emma", "I hope so. It's a big challenge, but I love it.", "Espero que sim. É um grande desafio, mas eu adoro."),
            L("t3l1-d2-7", "sam", "You can do it! Rafa, were you able to fix Bia's laptop?", "Você consegue! Rafa, você conseguiu consertar o notebook da Bia?"),
            L("t3l1-d2-8", "rafa", "Yes. I set up everything again. It took two hours!", "Sim. Eu configurei tudo de novo. Levou duas horas!"),
        ], 3),
]

VOCAB = [
    V("v3-set-up", "set up", "montar, organizar, configurar, abrir (empresa)", "phrasal verb", "ˌset ˈʌp", "t3l1-s8",
      note="Vários sentidos: *set up a meeting* (marcar), *set up a computer* (configurar), *set up a business* (abrir). *Set* não muda no passado.",
      tags=["phrasal-verb"]),
    V("v3-be-able-to", "be able to", "conseguir, ser capaz de", "expressão", "bi ˈeɪbəl tə", "t3l1-s4",
      note="Funciona em todos os tempos: *was able to*, *will be able to*, *have been able to*. *Can* só tem *can* e *could*."),
    V("v3-manage-to", "manage to", "conseguir (com esforço)", "verbo", "ˈmænɪdʒ tə", "t3l1-s2",
      note="Sempre com **to** + verbo: *I managed to finish*. Destaca a dificuldade. *Manage a team* = gerenciar uma equipe."),
    V("v3-challenge", "challenge", "desafio", "substantivo", "ˈtʃæləndʒ", "t3l1-s11", note="Pronúncia: \"TCHÉ-lendj\"."),
    V("v3-client", "client", "cliente (de um serviço)", "substantivo", "ˈklaɪənt", "t3l1-s12",
      note="*Client* é de serviço profissional (agência, advogado). Quem compra numa loja é *customer*."),
    V("v3-presentation", "presentation", "apresentação", "substantivo", "ˌprezənˈteɪʃən", "t3l1-s12", note="*Give a presentation* = fazer uma apresentação."),
    V("v3-impossible", "impossible", "impossível", "adjetivo", "ɪmˈpɑːsəbəl", "t3l1-s13", note="O contrário é *possible*."),
    V("v3-effort", "effort", "esforço", "substantivo", "ˈefɚt", "t3l1-s14", note="*Make an effort* = esforçar-se (com *make*, não *do*)."),
    V("v3-succeed", "succeed", "ter sucesso, conseguir", "verbo", "səkˈsiːd", "t3l1-s14", note="O substantivo é *success*. *Succeed in* + -ing: *succeed in finding*."),
    V("v3-in-time", "in time", "a tempo", "expressão", "ɪn ˈtaɪm", "t3l1-s15",
      note="*In time* = a tempo, antes de ser tarde. *On time* (A1) = no horário combinado."),
    V("v3-last-minute", "at the last minute", "no último minuto, em cima da hora", "expressão", "æt ðə ˌlæst ˈmɪnɪt", "t3l1-s2"),
]

GRAMMAR = [
    G("g-be-able-to", "Be able to em todos os tempos", 6, [
        T("**Can** só tem duas formas: *can* e *could*. Para os outros tempos, use **be able to** (ser capaz de, conseguir):"),
        TB(["Tempo", "Forma", "Exemplo"],
           [["passado", "was / were able to", "We were able to finish the project."],
            ["futuro", "will be able to", "Will you be able to come on Friday?"],
            ["present perfect", "have / has been able to", "I've never been able to swim fast."],
            ["depois de outro verbo", "want to / hope to + be able to", "I hope to be able to help you."]]),
        T("**Manage to** + verbo também é \"conseguir\", mas destaca o **esforço** ou a dificuldade: *Bia managed to finish the presentation at the last minute.*"),
        EX("t3l1-s1"), EX("t3l1-s4"), EX("t3l1-s5"), EX("t3l1-s2"),
        WARN("✗ *I will can come.* → ✓ *I will be able to come.*\n\n✗ *I've never could swim fast.* → ✓ *I've never been able to swim fast.*\n\n✗ *She managed finish it.* → ✓ *She managed to finish it.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-could-able", "Could × was able to / managed to", 6, [
        T("No passado, a escolha depende do tipo de \"conseguir\":\n\n"
          "- **habilidade geral** (sabia fazer, em qualquer momento): **could** → *Emma could swim when she was five.*\n"
          "- **uma vez só**, numa situação específica (e com sucesso): **was able to** ou **managed to** → *Yesterday, Emma managed to swim two miles.*\n"
          "- **na negativa**, *couldn't* serve para os dois casos: *I couldn't open the file.*"),
        TB(["Situação", "Use", "Exemplo"],
           [["habilidade geral", "could", "Emma could swim when she was five."],
            ["sucesso numa ocasião", "was able to / managed to", "We were able to finish it yesterday."],
            ["não conseguiu (qualquer caso)", "couldn't / wasn't able to", "I wasn't able to sleep last night."]]),
        EX("t3l1-s6"), EX("t3l1-s7"), EX("t3l1-s3"), EX("t3l1-s16"),
        WARN("✗ *I could finish the project yesterday.* (uma vez só) → ✓ *I managed to finish the project yesterday.* / ✓ *I was able to finish…*"),
        TIP("**In time** × **on time**: *in time* = a tempo, antes de ser tarde demais (*Did you get to the airport in time?*); *on time* = pontual, no horário (*The train left on time.*)."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "___ you be able to come to the meeting on Friday?", ["Will", "Can", "Are"], 0, "Futuro: *will be able to*."),
    MC("e2", "grammar", "Complete a frase.", "I've never ___ swim fast.", ["been able to", "could", "can"], 0, "*Can* não tem present perfect: *have been able to*."),
    FB("e3", "grammar", "Complete: \"A Bia conseguiu terminar a apresentação.\"", "Bia [[1]] to finish the presentation.", [["managed"]],
       "*Manage to* + verbo, no passado: *managed to*."),
    MC("e4", "grammar", "Complete a frase (uma vez só, ontem).", "Yesterday, Emma ___ swim two miles.", ["managed to", "could", "can"], 0,
       "Sucesso numa ocasião específica: *managed to* (ou *was able to*), não *could*."),
    MC("e5", "grammar", "Complete a frase (habilidade geral).", "Emma ___ swim when she was five.", ["could", "managed to", "will be able to"], 0,
       "Habilidade geral no passado: *could*."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["We were able to finish the project yesterday.", "We could finish the project yesterday.", "We can finished the project yesterday."], 0,
       "Uma vez só, com sucesso: *were able to*."),
    MC("e7", "vocabulary", "O que significa *set up* nesta frase?", "Tom set up a meeting with the client.", ["marcou", "cancelou", "atrasou"], 0,
       "*Set up a meeting* = marcar uma reunião."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Did you get to the airport ___?", ["in time", "at last", "by mistake"], 0,
       "*In time* = a tempo."),
    ORD("e9", "Monte a frase: \"Eu não consegui dormir ontem à noite.\"", sentence="t3l1-s3", distractors=["could"]),
    LS("e10", "Qual frase você ouviu?", "t3l1-s14", "choose_text",
       ["The team made a big effort, and we succeeded.", "The team made a big effort, but we didn't succeed.", "The team did a big effort, and we succeeded."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l1-s13", "choose_translation",
       ["Terminar o app em duas semanas é impossível.", "Terminar o app em duas semanas é fácil.", "O app vai ficar pronto em duas semanas."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l1-s8", "dictation", accept=["Tom set up a meeting with the client."], use=P),
]

LESSON = lesson(
    "intermediario-t3-l1", TOPIC, "Consegui!",
    "Be able to em todos os tempos, manage to, a diferença entre could e was able to no passado, e o phrasal verb set up.",
    ["Dizer o que você conseguiu, consegue e vai conseguir fazer", "Escolher entre could e was able to / managed to",
     "Falar de metas, prazos e desafios no trabalho", "Usar set up para marcar, configurar e abrir"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
