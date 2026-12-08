from alpha import *

TOPIC = "pre-intermediario-t7"
# could / couldn't (habilidade no passado) e Could you…? / Could I…? (pedido educado)
LEX = ["could", "couldn't"]

SENTENCES = [
    S("t7l5-s1", "Could you help me, please?", "Você poderia me ajudar, por favor?", highlight=["Could you help"]),
    S("t7l5-s2", "Could I use your printer?", "Eu poderia usar a sua impressora?", highlight=["Could I use"]),
    S("t7l5-s3", "I couldn't open the file.", "Eu não consegui abrir o arquivo.", highlight=["couldn't open"]),
    S("t7l5-s4", "When I was a child, I could swim very well.", "Quando eu era criança, eu nadava muito bem.",
      literal="Quando eu era criança, eu conseguia nadar muito bem.", highlight=["could swim"]),
    S("t7l5-s5", "Could you print this for me?", "Você poderia imprimir isto para mim?"),
    S("t7l5-s6", "Could you make a copy for Tom?", "Você poderia fazer uma cópia para o Tom?"),
    S("t7l5-s7", "I forgot my password.", "Esqueci a minha senha."),
    S("t7l5-s8", "The screen is black.", "A tela está preta."),
    S("t7l5-s9", "My phone battery is low.", "A bateria do meu celular está fraca."),
    S("t7l5-s10", "This keyboard is old. Some keys don't work.", "Este teclado é velho. Algumas teclas não funcionam."),
    S("t7l5-s11", "Sam couldn't come to work yesterday.", "O Sam não pôde vir trabalhar ontem."),
    S("t7l5-s12", "Don't forget to save the file!", "Não esqueça de salvar o arquivo!"),
    S("t7l5-s13", "Sure. No problem.", "Claro. Sem problema."),
]

SITUATIONS = [
    SIT("t7l5-d1", "A senha esquecida",
        "Quarta-feira, 14 de julho. A Emma já está melhor e voltou ao escritório. A Bia está com problema no computador.",
        [
            L("t7l5-d1-1", "bia", "Emma, could you help me, please? I couldn't open the file for Tom's meeting.", "Emma, você poderia me ajudar, por favor? Não consegui abrir o arquivo para a reunião do Tom."),
            L("t7l5-d1-2", "emma", "Sure. What's the matter?", "Claro. O que foi?"),
            L("t7l5-d1-3", "bia", "I think I forgot my password. And now the screen is black!", "Acho que esqueci a minha senha. E agora a tela está preta!"),
            L("t7l5-d1-4", "emma", "Could I use your keyboard? … OK. Try your password again.", "Posso usar o seu teclado? … Pronto. Tente a sua senha de novo."),
            L("t7l5-d1-5", "bia", "It works! Thanks! Could you print the file for me? Our printer doesn't work.", "Funcionou! Obrigada! Você poderia imprimir o arquivo para mim? A nossa impressora não funciona."),
            L("t7l5-d1-6", "emma", "No problem. Do you need a copy for Tom?", "Sem problema. Você precisa de uma cópia para o Tom?"),
            L("t7l5-d1-7", "bia", "Yes, please. And could I use your computer this afternoon?", "Sim, por favor. E eu poderia usar o seu computador à tarde?"),
            L("t7l5-d1-8", "emma", "Of course. Don't forget to save the file!", "Claro. Não esqueça de salvar o arquivo!",
              note="*Save* = salvar (um arquivo). Também significa economizar: *save money*."),
        ], 2),
    SIT("t7l5-d2", "Bateria fraca",
        "No café, o celular do Rafa está quase sem bateria.",
        [
            L("t7l5-d2-1", "rafa", "Sam, could I use your phone? My battery is low, and I have to call Emma.", "Sam, posso usar o seu celular? A minha bateria está fraca, e eu tenho que ligar para a Emma."),
            L("t7l5-d2-2", "sam", "Sure. Here. Don't you know her number?", "Claro. Toma. Você não sabe o número dela?"),
            L("t7l5-d2-3", "rafa", "No! When I was a kid, I could remember my friends' numbers. Now I can't remember any!",
              "Não! Quando eu era criança, eu sabia de cor os números dos meus amigos. Agora não lembro nenhum!",
              note="*Could* para uma habilidade geral no passado: *When I was a kid, I could…*"),
            L("t7l5-d2-4", "sam", "When I was a kid, I could speak Spanish very well. Now I can't!", "Quando eu era criança, eu falava espanhol muito bem. Agora não falo!"),
            L("t7l5-d2-5", "rafa", "Really? Your family speaks Spanish at the restaurant!", "Sério? A sua família fala espanhol no restaurante!"),
            L("t7l5-d2-6", "sam", "Yes, and they always laugh at me!", "Sim, e eles sempre riem de mim!"),
        ], 2),
]

VOCAB = [
    V("v2-printer", "printer", "impressora", "substantivo", "ˈprɪntər", "t7l5-s2", note="*Print* + *-er*: a máquina que imprime."),
    V("v2-print", "print", "imprimir", "verbo", "prɪnt", "t7l5-s5", note="Regular. *Print a file.*"),
    V("v2-copy", "copy", "cópia; copiar", "substantivo / verbo", "ˈkɑːpi", "t7l5-s6", note="*Make a copy* = fazer uma cópia. Plural: *copies*."),
    V("v2-password", "password", "senha", "substantivo", "ˈpæswɝːd", "t7l5-s7", note="O *w* é mudo: \"PÉS-uârd\"."),
    V("v2-screen", "screen", "tela", "substantivo", "skriːn", "t7l5-s8", note="Também a tela do cinema."),
    V("v2-battery", "battery", "bateria, pilha", "substantivo", "ˈbætəri", "t7l5-s9", note="*My battery is low* = a bateria está fraca."),
    V("v2-keyboard", "keyboard", "teclado", "substantivo", "ˈkiːbɔːrd", "t7l5-s10", note="*Key* (tecla) + *board*. *Key* também é chave."),
    V("v2-file", "file", "arquivo", "substantivo", "faɪl", "t7l5-s12", note="*Open / save / close a file.*"),
]

GRAMMAR = [
    G("g-could-passado", "Could e couldn't: habilidade no passado", 5, [
        T("**Could** é o passado de *can* para habilidades gerais:\n\n"
          "- *When I was a child, I **could** swim very well.*\n"
          "- *I **couldn't** open the file.* (não consegui)\n"
          "- *Sam **couldn't** come to work yesterday.* (não pôde)\n\n"
          "Como *can*, *could* é igual para todas as pessoas e vem com o verbo na base, sem *to*."),
        TB(["Presente", "Passado"],
           [["I can swim.", "I could swim."], ["I can't open it.", "I couldn't open it."], ["Can you speak Spanish?", "Could you speak Spanish?"]]),
        EX("t7l5-s3"), EX("t7l5-s4"), EX("t7l5-s11"),
        WARN("Para **uma vez só** que deu certo, use o passado simples, não *could*:\n\n"
             "✗ *I could open the file yesterday.* → ✓ *I opened the file yesterday.*\n\n"
             "Na negativa, *couldn't* serve para uma vez só: *I couldn't open the file.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-could-you", "Could you…? Could I…? Pedidos educados", 6, [
        T("Para pedir com educação, use **Could you…?** (você poderia…?) ou **Could I…?** (eu poderia…?):\n\n"
          "- *Could you help me, please?*\n"
          "- *Could I use your printer?*\n\n"
          "*Could* é mais educado que *can*. Para responder: *Sure.* / *Of course.* / *No problem.* / *Sorry, I can't.*"),
        PAT("Pedido educado", "Could", "you / I", "<verbo na base>", "<resto>?"),
        EX("t7l5-s1"), EX("t7l5-s2"), EX("t7l5-s5"), EX("t7l5-s13"),
        WARN("✗ *Could you to help me?* → ✓ *Could you help me?*\n\nDepois de *could*, nunca *to*."),
        TIP("No escritório: *open / save / close a file*, *print a file*, *make a copy*. *Save* também é economizar: *save money*."),
    ], practice=["e4", "e5", "e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete.", "When I was a child, I ___ swim very well.", ["could", "can", "could to"], 0, "Passado de *can*: **could**."),
    MC("e2", "grammar", "Complete.", "I ___ open the file. I forgot my password.", ["couldn't", "can't to", "didn't could"], 0, "Negativa: **couldn't**."),
    MC("e3", "grammar", "Qual frase está correta para uma vez só, ontem?", "Escolha a frase certa.",
       ["I opened the file yesterday.", "I could open the file yesterday.", "I could to open the file yesterday."], 0,
       "Uma vez só que deu certo: passado simples."),
    MC("e4", "grammar", "Faça o pedido educado.", "___ help me, please?", ["Could you", "Could you to", "You could"], 0, "*Could you* + verbo na base."),
    FB("e5", "grammar", "Complete o pedido.", "[[1]] I use your printer?", [["Could", "could"]], "Pedir permissão: *Could I…?*"),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Could you print this for me?", "Could you to print this for me?", "Could you printing this for me?"], 0, "Sem *to*."),
    MC("e7", "listening", "Responda ao pedido.", "Could you make a copy for Tom?", ["Sure. No problem.", "Yes, I could.", "No, thanks."], 0,
       "Para aceitar um pedido: *Sure. / Of course. / No problem.*"),
    MC("e8", "vocabulary", "O que é *password*?", "I forgot my password.", ["senha", "passaporte", "palavra"], 0, "*Password* = senha."),
    MC("e9", "vocabulary", "O que significa *save* aqui?", "Don't forget to save the file!", ["salvar", "economizar", "enviar"], 0,
       "Com arquivo, *save* = salvar."),
    ORD("e10", "Monte a frase: \"Você poderia me ajudar, por favor?\"", sentence="t7l5-s1", distractors=["to"]),
    LS("e11", "Qual frase você ouviu?", "t7l5-s9", "choose_text",
       ["My phone battery is low.", "My phone battery is new.", "My laptop battery is low."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l5-s7", "dictation", accept=["I forgot my password."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t7-l5", TOPIC, "Eu conseguia; você poderia…?",
    "Could e couldn't para habilidade no passado, Could you…? e Could I…? para pedidos educados, e a tecnologia do escritório.",
    ["Falar do que você conseguia fazer com could", "Pedir com educação com Could you…? e Could I…?",
     "Responder a pedidos", "Usar o vocabulário de computador e impressora"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
