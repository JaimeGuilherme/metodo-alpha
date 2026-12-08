from alpha import *

TOPIC = "basico-t8"

SENTENCES = [
    S("t8l2-s1", "Can I use your pen? Sure.", "Posso usar a sua caneta? Claro.", highlight=["Can I"]),
    S("t8l2-s2", "Can you help me, please?", "Você pode me ajudar, por favor?", highlight=["Can you"]),
    S("t8l2-s3", "Yes, of course.", "Sim, claro."),
    S("t8l2-s4", "Can you say that again, please?", "Você pode repetir, por favor?", literal="Você pode dizer isso de novo, por favor?"),
    S("t8l2-s5", "Can I ask a question?", "Posso fazer uma pergunta?"),
    S("t8l2-s6", "Can you wait a minute?", "Você pode esperar um minuto?"),
    S("t8l2-s7", "Can I take a photo? No problem.", "Posso tirar uma foto? Sem problema."),
    S("t8l2-s8", "Can you bring the menu, please?", "Você pode trazer o cardápio, por favor?"),
    S("t8l2-s9", "Thanks for your help!", "Obrigado pela ajuda!"),
    S("t8l2-s10", "Thank you, Linda. You're welcome.", "Obrigada, Linda. De nada."),
    S("t8l2-s11", "Sorry, I can't. I'm busy.", "Desculpa, não posso. Estou ocupado."),
    S("t8l2-s12", "Excuse me, can you help me?", "Com licença, você pode me ajudar?"),
]

SITUATIONS = [
    SIT("t8l2-d1", "Um pedido ao chefe",
        "Quinta de manhã, no escritório. A Bia quer trabalhar de casa na sexta.",
        [
            L("t8l2-d1-1", "bia", "Excuse me, Tom. Can I ask a question?", "Com licença, Tom. Posso fazer uma pergunta?"),
            L("t8l2-d1-2", "tom", "Sure.", "Claro."),
            L("t8l2-d1-3", "bia", "Can I work from home on Friday?", "Posso trabalhar de casa na sexta?"),
            L("t8l2-d1-4", "tom", "Yes, of course. No problem.", "Sim, claro. Sem problema."),
            L("t8l2-d1-5", "bia", "Thanks, Tom!", "Obrigada, Tom!"),
            L("t8l2-d1-6", "tom", "You're welcome. Bia, can you write the email to the team?", "De nada. Bia, você pode escrever o e-mail para a equipe?"),
            L("t8l2-d1-7", "bia", "Of course!", "Claro!"),
        ], 2),
    SIT("t8l2-d2", "No café, sem pressa",
        "Sábado de manhã. O Rafa chega ao café do Sam, cansado do futebol no parque.",
        [
            L("t8l2-d2-1", "rafa", "Sam, can I use the bathroom?", "Sam, posso usar o banheiro?",
              note="O Rafa quase disse *Can I to use the bathroom?*. Depois de *can*, o verbo vem sem *to*."),
            L("t8l2-d2-2", "sam", "Sure. It's on the left.", "Claro. Fica à esquerda."),
            L("t8l2-d2-3", "rafa", "Thanks! And can you bring me some water, please?", "Valeu! E você pode me trazer água, por favor?"),
            L("t8l2-d2-4", "sam", "No problem. Can you wait a minute?", "Sem problema. Você pode esperar um minuto?"),
            L("t8l2-d2-5", "rafa", "Sorry? Can you say that again, please?", "Desculpa? Você pode repetir, por favor?"),
            L("t8l2-d2-6", "sam", "Can you wait a minute? It's busy today!", "Você pode esperar um minuto? Hoje está cheio!"),
            L("t8l2-d2-7", "rafa", "Oh! Yes, of course.", "Ah! Sim, claro."),
        ], 2),
]

VOCAB = [
    V("v-sure", "sure", "claro, com certeza", "advérbio / adjetivo", "ʃʊr", "t8l2-s1", note="Resposta rápida e informal a um pedido. \"chur\"."),
    V("v-of-course", "of course", "claro, é claro", "expressão", "əv ˈkɔːrs", "t8l2-s3",
      note="Para aceitar um pedido. Cuidado: como resposta a uma pergunta de informação (*Do you speak English?*), *Of course!* pode soar como \"é óbvio\"."),
    V("v-no-problem", "no problem", "sem problema; de nada", "expressão", "ˌnoʊ ˈprɑːbləm", "t8l2-s7", note="Também responde a *Thanks!* de modo informal."),
    V("v-youre-welcome", "You're welcome.", "De nada.", "expressão", "jʊr ˈwelkəm", "t8l2-s10", note="A resposta padrão a *Thank you*. *Welcome* sozinho (T1) é \"bem-vindo\"."),
    V("v-say", "say", "dizer", "verbo", "seɪ", "t8l2-s4", note="*Say* + o que foi dito; *tell* (T7) + a pessoa: *say hello*, *tell her*."),
    V("v-again", "again", "de novo, outra vez", "advérbio", "əˈɡen", "t8l2-s4", note="\"ə-GUÉN\". *Can you say that again?* = pode repetir?"),
    V("v-take", "take", "pegar, levar; tirar (foto)", "verbo", "teɪk", "t8l2-s7", note="*Take a photo* = tirar uma foto (✗ *make a photo*). Você já viu *take a shower* (T4)."),
    V("v-bring", "bring", "trazer", "verbo", "brɪŋ", "t8l2-s8", note="*Bring* = trazer (para cá); *take* = levar (para lá)."),
    V("v-question", "question", "pergunta", "substantivo", "ˈkwestʃən", "t8l2-s5", note="*Ask a question* = fazer uma pergunta (✗ *make a question*)."),
    V("v-minute", "minute", "minuto", "substantivo", "ˈmɪnɪt", "t8l2-s6", note="\"MÍ-nit\". *Wait a minute* = espera um minuto."),
    V("v-thanks", "Thanks", "valeu, obrigado (informal)", "interjeição", "θæŋks", "t8l2-s9", note="Mais informal que *Thank you*. Começa com /θ/."),
]

GRAMMAR = [
    G("g-can-i", "Pedir permissão: Can I…?", 5, [
        T("Para pedir permissão (\"posso…?\"), use **Can I** + verbo base. Você já usava *Can I have…?* (T6) como fórmula: agora ela é só um caso de *Can I…?*.\n\n"
          "Respostas: **Sure.** / **Of course.** / **No problem.** Para negar com educação: **Sorry, you can't.** ou explique o motivo."),
        PAT("Permissão", "Can I", "<verbo base>", "<resto>?"),
        EX("t8l2-s1"), EX("t8l2-s5"), EX("t8l2-s7"),
        WARN("- ✗ *I can use your pen?* → ✓ *Can I use your pen?*\n- ✗ *Can I to use…?* → ✓ *Can I use…?*\n- ✗ *make a photo*, ✗ *make a question* → ✓ *take a photo*, *ask a question*"),
    ], practice=["e1", "e2", "e7"]),
    G("g-can-you", "Pedir um favor: Can you…?", 5, [
        T("Para pedir que **outra pessoa** faça algo, use **Can you** + verbo base, quase sempre com **please**: *Can you help me, please?*\n\n"
          "Para recusar: **Sorry, I can't.** + o motivo (*I'm busy*). Para agradecer: **Thank you** / **Thanks!** → **You're welcome.** / **No problem.**"),
        PAT("Pedido", "Can you", "<verbo base>", "<resto>,", "please?"),
        EX("t8l2-s2"), EX("t8l2-s4"), EX("t8l2-s8"), EX("t8l2-s11"),
        WARN("- ✗ *Repeat, please.* (soa como ordem) → ✓ *Can you say that again, please?*\n- *Could you…?* é ainda mais educado; ele chega no A2."),
        TIP("**Pronúncia:** em *Can you…?*, o *can* é fraco e se junta ao *you*: \"kən-iu\". E *Can I* vira \"kə-nai\": *kə-nai ask a question?*"),
    ], practice=["e3", "e4", "e5"]),
    G("g-cortesia", "Please, thank you, sorry e excuse me", 3, [
        T("As quatro palavras de cortesia têm momentos certos:\n\n- **Excuse me** antes de abordar ou interromper\n- **please** no pedido\n- **thank you / thanks** depois do favor\n- **sorry** para se desculpar ou pedir para repetir (*Sorry?*)"),
        EX("t8l2-s12"), EX("t8l2-s9"), EX("t8l2-s10"),
        CULT("Nos EUA, *please* e *thank you* aparecem em toda interação, até com o atendente do café. Pedidos diretos, sem *Can you…?* nem *please*, soam como ordem. E *You're welcome* muitas vezes vira *No problem* ou *Sure*."),
    ], practice=["e6", "e8", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Como se pede \"Posso usar a sua caneta?\"", "Escolha a pergunta certa.", ["Can I use your pen?", "I can use your pen?", "Can I to use your pen?"], 0),
    FB("e2", "grammar", "Complete: \"Posso fazer uma pergunta?\"", "Can I [[1]] a question?", [["ask"]], "*Ask a question* (✗ *make a question*)."),
    MC("e3", "grammar", "Você precisa de ajuda. O que diz?", "Escolha o pedido.", ["Can you help me, please?", "You help me?", "Help me now."], 0),
    MC("e4", "grammar", "Você não entendeu o que a pessoa disse. O que pede?", "Escolha o pedido.", ["Can you say that again, please?", "Repeat.", "Say again you."], 0),
    MC("e5", "grammar", "Recuse o pedido com educação.", "Can you help me today?", ["Sorry, I can't. I'm busy.", "No.", "I don't can."], 0),
    MC("e6", "vocabulary", "Alguém diz *Thank you!*. O que você responde?", "Thank you!", ["You're welcome.", "Welcome.", "Of course."], 0, "*Welcome* sozinho é \"bem-vindo\"."),
    FB("e7", "vocabulary", "Complete: \"Posso tirar uma foto?\"", "Can I [[1]] a photo?", [["take"]], "*Take a photo* (✗ *make a photo*)."),
    MC("e8", "vocabulary", "Qual é a diferença entre *bring* e *take*?", "bring × take", ["trazer × levar", "levar × trazer", "comprar × pegar"], 0),
    MC("e9", "vocabulary", "Você quer chamar a atenção de alguém para pedir ajuda. Como começa?", "___, can you help me?", ["Excuse me", "Sorry", "Thanks"], 0),
    LS("e10", "Qual frase você ouviu?", "t8l2-s6", "choose_text", ["Can you wait a minute?", "Can you wait a moment?", "Can I wait a minute?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t8l2-s8", "choose_translation",
       ["Você pode trazer o cardápio, por favor?", "Posso levar o cardápio, por favor?", "Você pode ler o cardápio, por favor?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l2-s2", "dictation", accept=["Can you help me, please?"]),
    ORD("e13", "Monte a frase: \"Com licença, você pode me ajudar?\"", sentence="t8l2-s12", use=P),
]

LESSON = lesson(
    "basico-t8-l2", TOPIC, "Pedidos e permissão",
    "Can I…? para pedir permissão, Can you…? para pedir favores, as respostas (Sure, Of course, No problem, Sorry, I can't) e as palavras de cortesia.",
    ["Pedir permissão com Can I…?", "Pedir favores com Can you…, please?", "Aceitar, recusar e agradecer com educação"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
