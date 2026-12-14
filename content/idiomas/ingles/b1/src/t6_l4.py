from alpha import *

TOPIC = "intermediario-t6"
LEX = []

SENTENCES = [
    S("t6l4-s1", "Would you mind watering my plants?", "Você se importaria de regar as minhas plantas?", highlight=["Would you mind watering"]),
    S("t6l4-s2", "Would you mind closing the window?", "Você se importaria de fechar a janela?", highlight=["closing"]),
    S("t6l4-s3", "Do you mind if I open the window?", "Você se importa se eu abrir a janela?", highlight=["Do you mind if I open"]),
    S("t6l4-s4", "Not at all. Go ahead.", "De jeito nenhum. Pode abrir.", literal="Nem um pouco. Vá em frente.", highlight=["Go ahead"]),
    S("t6l4-s5", "I'd rather stay home tonight.", "Prefiro ficar em casa hoje à noite.", highlight=["I'd rather stay"]),
    S("t6l4-s6", "I'd rather not talk about it.", "Prefiro não falar disso.", highlight=["I'd rather not"]),
    S("t6l4-s7", "Would you rather have chicken or fish?", "Você prefere frango ou peixe?", highlight=["Would you rather"]),
    S("t6l4-s8", "Can we have rice instead of beans?", "A gente pode pegar arroz em vez de feijão?", highlight=["instead of"]),
    S("t6l4-s9", "Sorry to bother you, but can I ask you something?", "Desculpe incomodar, mas posso te perguntar uma coisa?"),
    S("t6l4-s10", "I have a small request.", "Tenho um pequeno pedido."),
    S("t6l4-s11", "There's a spare key in the kitchen drawer.", "Tem uma chave reserva na gaveta da cozinha."),
    S("t6l4-s12", "Do you want to swap seats?", "Quer trocar de lugar?"),
    S("t6l4-s13", "Could you turn the volume down a little?", "Você poderia abaixar um pouco o volume?"),
    S("t6l4-s14", "Of course I don't mind.", "Claro que não me importo."),
    S("t6l4-s15", "Can I start? — Sure, go ahead.", "Posso começar? — Claro, pode começar."),
    S("t6l4-s16", "If you don't mind, I'd rather sit near the door.", "Se você não se importar, prefiro sentar perto da porta."),
]

SITUATIONS = [
    SIT("t6l4-d1", "Um favor para a Bia",
        "Sexta-feira, 28 de abril. O cliente aprovou o design, e a Bia vai a Nova York em maio. Ela liga para o Rafa.",
        [
            L("t6l4-d1-1", "bia", "Rafa, sorry to bother you. I have a small request.", "Rafa, desculpa incomodar. Tenho um pequeno pedido."),
            L("t6l4-d1-2", "rafa", "Sure. What is it?", "Claro. O que é?"),
            L("t6l4-d1-3", "bia", "The client loved the design, so I'm going to New York! Would you mind watering my plants while I'm away?", "O cliente adorou o design, então eu vou para Nova York! Você se importaria de regar as minhas plantas enquanto eu estiver fora?"),
            L("t6l4-d1-4", "rafa", "Congratulations! Not at all. When are you going?", "Parabéns! De jeito nenhum. Quando você vai?"),
            L("t6l4-d1-5", "bia", "In the second week of May, for three days. There's a spare key in the kitchen drawer.", "Na segunda semana de maio, por três dias. Tem uma chave reserva na gaveta da cozinha."),
            L("t6l4-d1-6", "rafa", "Do you mind if I use your TV? Mine isn't working.", "Você se importa se eu usar a sua TV? A minha não está funcionando."),
            L("t6l4-d1-7", "bia", "Go ahead. But please don't eat my cookies.", "Pode usar. Mas, por favor, não come os meus biscoitos."),
            L("t6l4-d1-8", "rafa", "I can't promise that.", "Isso eu não posso prometer."),
        ], 3),
    SIT("t6l4-d2", "Teste de cardápio",
        "Domingo, 30 de abril. O Sam testa o cardápio do food truck, e o Tom e a Emma são os primeiros a provar.",
        [
            L("t6l4-d2-1", "sam", "OK, my first customers! Would you rather have chicken or fish?", "Pronto, os meus primeiros clientes! Vocês preferem frango ou peixe?"),
            L("t6l4-d2-2", "tom", "I'd rather have fish, please.", "Prefiro peixe, por favor."),
            L("t6l4-d2-3", "emma", "Chicken for me. Can I have rice instead of beans?", "Frango para mim. Posso pegar arroz em vez de feijão?"),
            L("t6l4-d2-4", "sam", "Sure. Do you mind if I take some photos? They're for our website.", "Claro. Vocês se importam se eu tirar algumas fotos? São para o nosso site."),
            L("t6l4-d2-5", "emma", "Go ahead. But I'd rather not be in them. My hair looks terrible!", "Pode tirar. Mas prefiro não aparecer. O meu cabelo está horrível!"),
            L("t6l4-d2-6", "tom", "Sam, would you mind turning the music down a little? It's very loud.", "Sam, você se importaria de abaixar um pouco a música? Está muito alta."),
            L("t6l4-d2-7", "sam", "Of course I don't mind. Sorry!", "Claro que não me importo. Desculpa!"),
            L("t6l4-d2-8", "tom", "These tacos are amazing. Everybody will love your truck.", "Estes tacos estão incríveis. Todo mundo vai adorar o seu caminhão."),
        ], 3),
]

VOCAB = [
    V("v3-go-ahead", "go ahead", "pode (fazer), vá em frente", "phrasal verb", "ˌɡoʊ əˈhed", "t6l4-s4",
      note="Resposta para quem pede permissão: *Do you mind if I…? — Go ahead.* Também: *The project will go ahead* (vai seguir adiante).", tags=["phrasal-verb"]),
    V("v3-mind", "mind", "importar-se, incomodar-se", "verbo", "maɪnd", "t6l4-s14", note="*Would you mind + -ing?* e *Do you mind if I…?* Respondendo \"pode\": *Not at all* / *No, go ahead*."),
    V("v3-rather", "rather", "preferivelmente (em I'd rather)", "advérbio", "ˈræðɚ", "t6l4-s5", note="*I'd rather* + verbo sem *to* = prefiro."),
    V("v3-instead-of", "instead of", "em vez de", "expressão", "ɪnˈsted əv", "t6l4-s8"),
    V("v3-bother", "bother", "incomodar", "verbo", "ˈbɑːðɚ", "t6l4-s9", note="*Sorry to bother you* = desculpe incomodar."),
    V("v3-request", "request", "pedido, solicitação", "substantivo", "rɪˈkwest", "t6l4-s10"),
    V("v3-spare", "spare", "reserva, extra", "adjetivo", "sper", "t6l4-s11", note="*A spare key* = chave reserva. *Spare time* = tempo livre."),
    V("v3-swap", "swap", "trocar", "verbo", "swɑːp", "t6l4-s12", note="Informal: *swap seats*, *swap phone numbers*."),
    V("v3-volume", "volume", "volume (de som)", "substantivo", "ˈvɑːljuːm", "t6l4-s13"),
    V("v3-not-at-all", "not at all", "de jeito nenhum; nem um pouco", "expressão", "ˌnɑːt ət ˈɔːl", "t6l4-s4", note="Resposta educada a *Would you mind…?*: significa \"não me importo\"."),
]

GRAMMAR = [
    G("g-would-you-mind", "Would you mind…? e Do you mind if…?", 7, [
        T("Dois jeitos bem educados de pedir algo:\n\n"
          "- pedir que **a outra pessoa** faça algo: ***Would you mind* + -ing?** → *Would you mind closing the window?*\n"
          "- pedir **permissão** para você fazer algo: ***Do you mind if I* + presente?** → *Do you mind if I open the window?*\n\n"
          "Atenção à resposta: *mind* = importar-se. Para dizer **sim, pode**, responda **não**: *Not at all.* / *No, go ahead.* / *Of course I don't mind.*"),
        PAT("Pedido", "Would you mind", "<verbo + -ing>", "?"),
        PAT("Permissão", "Do you mind if", "I", "<presente>", "?"),
        EX("t6l4-s1"), EX("t6l4-s2"), EX("t6l4-s3"), EX("t6l4-s4"),
        WARN("✗ *Would you mind to open the window?* → ✓ *Would you mind opening the window?*\n\n"
             "✗ *Would you mind? — Yes, of course!* → isso significa \"sim, me importo\". ✓ *Not at all.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-id-rather", "I'd rather: preferências", 6, [
        T("***I'd rather*** (*I would rather*) = prefiro. Depois dele, verbo **sem *to***:\n\n"
          "- *I'd rather stay home tonight.*\n- negativa: *I'd rather **not** talk about it.*\n- pergunta: *Would you rather have chicken or fish?*\n\n"
          "Compare: *I prefer **to** stay* × *I'd rather stay*. Para trocar uma coisa por outra: ***instead of***: *rice instead of beans*."),
        EX("t6l4-s5"), EX("t6l4-s6"), EX("t6l4-s7"), EX("t6l4-s8"),
        WARN("✗ *I'd rather to stay home.* → ✓ *I'd rather stay home.*"),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete o pedido.", "Would you mind ___ the window?", ["closing", "to close", "close"], 0, "*Would you mind* + -ing."),
    MC("e2", "grammar", "Complete o pedido de permissão.", "Do you mind if I ___ the window?", ["open", "opening", "will open"], 0, "*Do you mind if I* + presente."),
    MC("e3", "grammar", "Alguém pergunta \"Would you mind watering my plants?\" e você topa. O que você responde?", "Would you mind watering my plants?",
       ["Not at all.", "Yes, I would.", "Yes, I mind."], 0, "Para dizer \"pode\", responda que não se importa."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Would you mind opening the door?", "Would you mind to open the door?", "Would you mind open the door?"], 0, "*Mind* + -ing."),
    MC("e5", "grammar", "Complete a frase.", "I'd rather ___ home tonight.", ["stay", "to stay", "staying"], 0, "*I'd rather* + verbo sem *to*."),
    FB("e6", "grammar", "Complete: \"Prefiro não falar disso.\"", "I'd rather [[1]] talk about it.", [["not"]], "Negativa: *I'd rather not*."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "There's a ___ key in the kitchen drawer.", ["spare", "swap", "request"], 0, "*Spare key* = chave reserva."),
    MC("e8", "vocabulary", "O que significa *Go ahead* nesta conversa?", "Do you mind if I take some photos? — Go ahead.", ["Pode tirar.", "Vá embora.", "Siga reto."], 0,
       "*Go ahead* = pode, fique à vontade."),
    ORD("e9", "Monte a frase: \"Você prefere frango ou peixe?\"", sentence="t6l4-s7", distractors=["to"]),
    LS("e10", "Qual frase você ouviu?", "t6l4-s9", "choose_text",
       ["Sorry to bother you, but can I ask you something?", "Sorry to bother you, but can you ask me something?", "Sorry, but can I borrow something?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l4-s16", "choose_translation",
       ["Se você não se importar, prefiro sentar perto da porta.", "Se você quiser, pode sentar perto da porta.", "Prefiro que você sente perto da porta."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l4-s12", "dictation", accept=["Do you want to swap seats?"], use=P),
]

LESSON = lesson(
    "intermediario-t6-l4", TOPIC, "Você se importaria…?",
    "Pedidos e permissões educados com Would you mind + -ing? e Do you mind if I…?, preferências com I'd rather, instead of, e o phrasal verb go ahead.",
    ["Pedir favores com Would you mind + -ing?", "Pedir permissão com Do you mind if I…?",
     "Responder corretamente (Not at all / Go ahead)", "Falar de preferências com I'd rather e instead of"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
