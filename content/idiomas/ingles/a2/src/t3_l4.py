from alpha import *

TOPIC = "pre-intermediario-t3"
# will / 'll / won't / shall entram aqui (decisão na hora, oferta, promessa)
LEX = ["will", "'ll", "won't", "shall"]

SENTENCES = [
    S("t3l4-s1", "I'll help you with that box.", "Eu te ajudo com essa caixa.", highlight=["I'll help"]),
    S("t3l4-s2", "This box is very heavy.", "Esta caixa está muito pesada."),
    S("t3l4-s3", "Shall I carry it upstairs?", "Quer que eu leve lá para cima?", highlight=["Shall I"]),
    S("t3l4-s4", "The elevator isn't working. Let's take the stairs.", "O elevador não está funcionando. Vamos de escada."),
    S("t3l4-s5", "I'll call you tonight. I promise!", "Eu te ligo hoje à noite. Prometo!", highlight=["I'll call", "promise"]),
    S("t3l4-s6", "Can I borrow your pen?", "Posso pegar a sua caneta emprestada?", highlight=["borrow"]),
    S("t3l4-s7", "Sure. I'll lend you my pen.", "Claro. Eu te empresto a minha caneta.", highlight=["lend"]),
    S("t3l4-s8", "Can you do me a favor?", "Você pode me fazer um favor?"),
    S("t3l4-s9", "I won't forget your birthday.", "Eu não vou esquecer o seu aniversário.", highlight=["won't forget"]),
    S("t3l4-s10", "Shall we go downstairs and wait for the taxi?", "Vamos descer e esperar o táxi?", highlight=["Shall we"]),
    S("t3l4-s11", "Are you ready? The taxi is here.", "Você está pronto? O táxi chegou."),
    S("t3l4-s12", "It's a secret? OK. I won't tell Rafa.", "É segredo? Tá. Eu não vou contar para o Rafa.", highlight=["won't tell"]),
    S("t3l4-s13", "It's cold in here. I'll close the window.", "Está frio aqui dentro. Vou fechar a janela.", highlight=["I'll close"]),
    S("t3l4-s14", "I'll have a coffee, please.", "Eu vou querer um café, por favor.", highlight=["I'll have"]),
    S("t3l4-s15", "Mr. Lee lives downstairs.", "O Sr. Lee mora no andar de baixo."),
]

SITUATIONS = [
    SIT("t3l4-d1", "A caixa pesada",
        "Sábado, 13 de março. A Linda chega ao prédio da Bia com uma caixa para o apartamento, e o Rafa está na porta.",
        [
            L("t3l4-d1-1", "linda", "Hi, Rafa! Can you do me a favor?", "Oi, Rafa! Você pode me fazer um favor?"),
            L("t3l4-d1-2", "rafa", "Of course! I'll help you.", "Claro! Eu te ajudo.",
              note="O Rafa quase disse *I help you* (✗). Para oferecer ajuda na hora, use *will*: *I'll help you*."),
            L("t3l4-d1-3", "linda", "This box is for Bia's apartment. It's very heavy.", "Esta caixa é para o apartamento da Bia. Está muito pesada."),
            L("t3l4-d1-4", "rafa", "Shall I carry it upstairs?", "Quer que eu leve lá para cima?"),
            L("t3l4-d1-5", "linda", "Yes, please. The elevator isn't working.", "Sim, por favor. O elevador não está funcionando."),
            L("t3l4-d1-6", "rafa", "No problem. I'll take the stairs.", "Sem problema. Eu vou pela escada."),
            L("t3l4-d1-7", "linda", "Thank you! I'll make you a cake.", "Obrigada! Vou fazer um bolo para você."),
            L("t3l4-d1-8", "rafa", "Really? Thank you!", "Sério? Obrigado!"),
            L("t3l4-d1-9", "linda", "I promise! It'll be ready on Sunday.", "Prometo! Vai estar pronto no domingo."),
        ], 2),
    SIT("t3l4-d2", "Chuva na hora do almoço",
        "No escritório, a Emma precisa sair, mas está chovendo.",
        [
            L("t3l4-d2-1", "emma", "Bia, it's raining, and I forgot my umbrella. Can I borrow your umbrella?", "Bia, está chovendo, e eu esqueci o guarda-chuva. Posso pegar o seu emprestado?"),
            L("t3l4-d2-2", "bia", "Sure! I'll get it for you.", "Claro! Vou pegar para você."),
            L("t3l4-d2-3", "emma", "Thanks! I'll give back your umbrella tomorrow.", "Obrigada! Eu devolvo o seu guarda-chuva amanhã."),
            L("t3l4-d2-4", "bia", "No problem. Shall we have lunch together?", "Sem problema. Vamos almoçar juntas?"),
            L("t3l4-d2-5", "emma", "Good idea! I'll have pizza today.", "Boa ideia! Hoje eu vou querer pizza."),
            L("t3l4-d2-6", "bia", "And I'll have a sandwich. I won't have cake this time!", "E eu vou querer um sanduíche. Desta vez não vou comer bolo!"),
        ], 2),
]

VOCAB = [
    V("v2-promise", "promise", "prometer; promessa", "verbo / substantivo", "ˈprɑːmɪs", "t3l4-s5",
      note="*I promise!* = prometo! *Promise* + *will*: *I promise I'll call you.*"),
    V("v2-heavy", "heavy", "pesado", "adjetivo", "ˈhevi", "t3l4-s2", note="Contrário: *light* (leve)."),
    V("v2-borrow", "borrow", "pegar emprestado", "verbo", "ˈbɑːroʊ", "t3l4-s6",
      note="Quem **recebe** usa *borrow*: *Can I borrow your pen?* (posso pegar a sua caneta emprestada?)."),
    V("v2-lend", "lend", "emprestar (para alguém)", "verbo", "lend", "t3l4-s7",
      note="Quem **dá** usa *lend*: *I'll lend you my pen.* Irregular: *lend – lent – lent*."),
    V("v2-favor", "favor", "favor", "substantivo", "ˈfeɪvər", "t3l4-s8",
      note="*Do someone a favor* = fazer um favor a alguém. Grafia britânica: *favour*."),
    V("v2-upstairs", "upstairs", "no andar de cima, lá em cima", "advérbio", "ˌʌpˈsterz", "t3l4-s3",
      note="Sem *to*: *carry it upstairs*, *go upstairs*."),
    V("v2-downstairs", "downstairs", "no andar de baixo, lá embaixo", "advérbio", "ˌdaʊnˈsterz", "t3l4-s15", note="*Go downstairs* = descer."),
    V("v2-elevator", "elevator", "elevador", "substantivo", "ˈeləveɪtər", "t3l4-s4", note="Americano. O britânico diz *lift*."),
    V("v2-stairs", "stairs", "escada (de prédio)", "substantivo (plural)", "sterz", "t3l4-s4",
      note="Sempre no plural: *take the stairs* = ir de escada. A escada de mão é *ladder*."),
    V("v2-ready", "ready", "pronto", "adjetivo", "ˈredi", "t3l4-s11", note="*Are you ready?* = você está pronto? *Dinner is ready!*"),
]

GRAMMAR = [
    G("g-will-decisao", "Will: decidir na hora, oferecer e prometer", 6, [
        T("**Will** + verbo na base serve para o futuro **decidido na hora** da fala:\n\n"
          "- **decisão na hora**: *It's cold in here. I'll close the window.* (decidi agora)\n"
          "- **oferta**: *I'll help you with that box.*\n"
          "- **promessa**: *I'll call you tonight. I promise!*\n\n"
          "Na fala, *will* quase sempre vira **'ll** (*I'll* /aɪl/, *you'll*, *it'll*). A negativa é **won't** (*will not*). "
          "Compare com *going to*: o plano já existia antes (*I'm going to rent an apartment*)."),
        TB(["", "Exemplo"],
           [["Decisão na hora", "I'll have a coffee, please."], ["Oferta", "I'll help you."], ["Promessa", "I won't forget your birthday."]]),
        PAT("Afirmativa", "<sujeito>", "'ll / will", "<verbo na base>", "<resto>"),
        EX("t3l4-s1"), EX("t3l4-s13"), EX("t3l4-s14"),
        WARN("✗ *I help you.* (oferta) → ✓ *I'll help you.*\n\n✗ *I will to call you.* → ✓ *I'll call you.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-shall-wont", "Shall I…? Shall we…? e won't", 5, [
        T("**Shall** só aparece em perguntas com **I** e **we**:\n\n"
          "- *Shall I…?* = quer que eu…? (oferta): *Shall I carry it upstairs?*\n"
          "- *Shall we…?* = vamos…? (sugestão): *Shall we have lunch together?*\n\n"
          "**Won't** /woʊnt/ é a negativa de *will* e serve para promessas e recusas: *I won't tell Rafa.*"),
        EX("t3l4-s3"), EX("t3l4-s10"), EX("t3l4-s9"), EX("t3l4-s12"),
        WARN("✗ *Shall you help me?* → ✓ *Will you help me?* ou *Can you help me?*"),
        TIP("*Won't* /woʊnt/ (\"uônt\") × *want* /wɑːnt/ (\"uónt\"): a vogal muda o sentido. E *I'll* /aɪl/ não é *all* /ɔːl/."),
    ], practice=["e4", "e5", "e6"]),
    G("g-borrow-lend", "Borrow × lend: os dois \"emprestar\"", 4, [
        T("O português usa \"emprestar\" para os dois lados; o inglês, não:\n\n"
          "- **borrow** = pegar emprestado (quem recebe): *Can I borrow your pen?*\n"
          "- **lend** = emprestar a alguém (quem dá): *I'll lend you my pen.*"),
        TB(["Quem fala", "Verbo", "Exemplo"], [["quem recebe", "borrow", "Can I borrow your umbrella?"], ["quem dá", "lend", "I'll lend you my pen."]]),
        EX("t3l4-s6"), EX("t3l4-s7"),
        WARN("✗ *Can you borrow me your pen?* → ✓ *Can you lend me your pen?* ou *Can I borrow your pen?*"),
        CULT("Pedir um favor nos EUA costuma vir com uma introdução: *Can you do me a favor?* E agradecer com uma oferta é comum: *Thanks! I'll buy you a coffee.*"),
    ], practice=["e7", "e8"]),
]

EXERCISES = [
    MC("e1", "grammar", "Ofereça ajuda.", "This box is very heavy. ___", ["I'll help you.", "I help you.", "I'm helping you tomorrow."], 0,
       "Oferta na hora: *I'll help you*."),
    MC("e2", "grammar", "Decisão na hora: complete.", "It's cold in here. ___ close the window.", ["I'll", "I'm going", "I do"], 0,
       "Decidiu agora: *I'll close the window*."),
    FB("e3", "grammar", "Complete a promessa com a negativa de *will*.", "I [[1]] forget your birthday.", [["won't", "will not"]],
       "Negativa de *will*: **won't**."),
    MC("e4", "grammar", "Ofereça carregar a caixa.", "___ I carry it upstairs?", ["Shall", "Will", "Do"], 0, "Oferta com *I*: *Shall I…?*"),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Shall we have lunch together?", "Shall you have lunch together?", "Shall we to have lunch together?"], 0, "*Shall* só com *I* e *we*."),
    MC("e6", "phonetic", "Qual palavra soa /woʊnt/?", "I won't tell Rafa.", ["won't", "want", "went"], 0, "*Won't* = \"uônt\"."),
    MC("e7", "vocabulary", "Complete: \"Posso pegar a sua caneta emprestada?\"", "Can I ___ your pen?", ["borrow", "lend", "give"], 0,
       "Quem recebe: **borrow**."),
    MC("e8", "vocabulary", "Complete: \"Eu te empresto a minha caneta.\"", "Sure. I'll ___ you my pen.", ["lend", "borrow", "take"], 0,
       "Quem dá: **lend**."),
    ORD("e9", "Monte a frase: \"O elevador não está funcionando. Vamos de escada.\"", sentence="t3l4-s4", distractors=["stair"]),
    LS("e10", "Qual frase você ouviu?", "t3l4-s5", "choose_text",
       ["I'll call you tonight. I promise!", "I called you last night. I promise!", "I'll call you tomorrow. I promise!"], 0),
    LS("e11", "O que significa a pergunta que você ouviu?", "t3l4-s8", "choose_translation",
       ["Você pode me fazer um favor?", "Você quer que eu faça um favor?", "Você fez um favor para mim?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l4-s1", "dictation", accept=["I'll help you with that box.", "I will help you with that box."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t3-l4", TOPIC, "Eu te ajudo!",
    "Will para decisões na hora, ofertas e promessas; Shall I/we…?; won't; e borrow × lend.",
    ["Oferecer ajuda e prometer com will", "Fazer ofertas e sugestões com Shall I…? e Shall we…?",
     "Diferenciar borrow e lend", "Pedir um favor"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
