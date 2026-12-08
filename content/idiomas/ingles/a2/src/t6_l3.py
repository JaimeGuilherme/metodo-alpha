from alpha import *

TOPIC = "pre-intermediario-t6"
# just, already e yet com o present perfect
LEX = ["just", "already", "yet"]

SENTENCES = [
    S("t6l3-s1", "I've just packed my bag.", "Acabei de arrumar a minha mala.", highlight=["I've just packed"]),
    S("t6l3-s2", "Have you done the dishes yet?", "Você já lavou a louça?", highlight=["yet"]),
    S("t6l3-s3", "I've already made the bed.", "Eu já arrumei a cama.", highlight=["I've already made"]),
    S("t6l3-s4", "I haven't ironed my shirt yet.", "Ainda não passei a minha camisa.", highlight=["haven't ironed", "yet"]),
    S("t6l3-s5", "Don't forget to feed the fish.", "Não esqueça de dar comida para o peixe."),
    S("t6l3-s6", "Here's the list for today.", "Aqui está a lista de hoje."),
    S("t6l3-s7", "Has Emma replied to your message yet?", "A Emma já respondeu a sua mensagem?", highlight=["yet"]),
    S("t6l3-s8", "The mail arrives at ten in the morning.", "O correio chega às dez da manhã."),
    S("t6l3-s9", "There's a package for you from Brazil!", "Tem um pacote do Brasil para você!"),
    S("t6l3-s10", "Rafa has just bought a fish for his studio.", "O Rafa acabou de comprar um peixe para o studio dele.", highlight=["has just bought"]),
    S("t6l3-s11", "We've already eaten breakfast.", "Nós já tomamos café da manhã.", highlight=["We've already eaten"]),
    S("t6l3-s12", "I can't do the dishes now. I'm packing.", "Não posso lavar a louça agora. Estou arrumando a mala."),
    S("t6l3-s13", "Can you iron my dress, please?", "Você pode passar o meu vestido, por favor?"),
]

SITUATIONS = [
    SIT("t6l3-d1", "A lista antes da viagem",
        "Sábado, 8 de maio. A Bia e a Helena vão passar o fim de semana numa cidadezinha em Michigan. A Helena fez uma lista.",
        [
            L("t6l3-d1-1", "helena", "Here's the list for today. Have you packed your bag yet?", "Aqui está a lista de hoje. Você já arrumou a sua mala?"),
            L("t6l3-d1-2", "bia", "Yes. I've just packed my bag.", "Já. Acabei de arrumar a mala."),
            L("t6l3-d1-3", "helena", "Good. Have you done the dishes yet?", "Ótimo. Você já lavou a louça?"),
            L("t6l3-d1-4", "bia", "Yes, I've already done the dishes. And I've already made the bed.", "Já, já lavei a louça. E já arrumei a cama.",
              note="*Already* fica **entre** *have* e o particípio: *I've already done*. ✗ *I already have done*."),
            L("t6l3-d1-5", "helena", "Wow! And your shirt?", "Nossa! E a sua camisa?"),
            L("t6l3-d1-6", "bia", "I haven't ironed my shirt yet. Can you iron it, please?", "Ainda não passei a camisa. Você pode passar, por favor?"),
            L("t6l3-d1-7", "helena", "Of course. Oh, and the mail is here. There's a package for you from Brazil!", "Claro. Ah, e o correio chegou. Tem um pacote do Brasil para você!"),
            L("t6l3-d1-8", "bia", "It's from my grandmother! It's a late birthday present!", "É da minha avó! É um presente de aniversário atrasado!"),
        ], 2),
    SIT("t6l3-d2", "O peixe do Rafa",
        "Antes de sair, a Bia liga para o Rafa.",
        [
            L("t6l3-d2-1", "bia", "Rafa, have you eaten breakfast yet?", "Rafa, você já tomou café da manhã?"),
            L("t6l3-d2-2", "rafa", "Yes, I've just eaten. And look! I've just bought a fish for my studio!", "Já, acabei de comer. E olha só! Acabei de comprar um peixe para o meu studio!",
              note="O Rafa quase disse *I've just bought it yesterday* (✗). Com tempo definido (*yesterday*), use o passado simples: *I bought it yesterday*."),
            L("t6l3-d2-3", "bia", "A fish? Don't forget to feed the fish!", "Um peixe? Não esquece de dar comida para o peixe!"),
            L("t6l3-d2-4", "rafa", "He has already eaten two times today!", "Ele já comeu duas vezes hoje!"),
            L("t6l3-d2-5", "bia", "Two times? That's too much food for a small fish!", "Duas vezes? É comida demais para um peixinho!"),
        ], 2),
]

VOCAB = [
    V("v2-pack", "pack", "arrumar a mala, empacotar", "verbo", "pæk", "t6l3-s1", note="*Pack your bag* = arrumar a mala. *Unpack* = desfazer a mala."),
    V("v2-do-the-dishes", "do the dishes", "lavar a louça", "expressão", "ˌduː ðə ˈdɪʃɪz", "t6l3-s12", note="Com *do*, não *wash*: *I've done the dishes*."),
    V("v2-iron", "iron", "passar (roupa); ferro de passar", "verbo / substantivo", "ˈaɪərn", "t6l3-s4", note="O *r* troca de lugar na fala: \"ÁI-ern\"."),
    V("v2-feed", "feed", "dar comida, alimentar", "verbo", "fiːd", "t6l3-s5", note="Irregular: *feed – fed – fed*. *Feed the fish* = dar comida ao peixe."),
    V("v2-make-the-bed", "make the bed", "arrumar a cama", "expressão", "ˌmeɪk ðə ˈbed", "t6l3-s3", note="Com *make*: *I've made the bed*."),
    V("v2-list", "list", "lista", "substantivo", "lɪst", "t6l3-s6", note="*A to-do list* = lista de tarefas. *A shopping list* = lista de compras."),
    V("v2-reply", "reply", "responder (mensagem)", "verbo", "rɪˈplaɪ", "t6l3-s7", note="*Reply to a message.* Passado e particípio: *replied*."),
    V("v2-mail", "mail", "correio, correspondência", "substantivo", "meɪl", "t6l3-s8", note="Americano. O britânico diz *post*. *Email* vem de *electronic mail*."),
    V("v2-package", "package", "pacote, encomenda", "substantivo", "ˈpækɪdʒ", "t6l3-s9", note="Termina em \"-idj\": \"PÉ-kidj\"."),
]

GRAMMAR = [
    G("g-just-already-yet", "Just, already e yet", 8, [
        T("Três palavras muito usadas com o present perfect:\n\n"
          "- **just** = acabou de (há pouquinho): *I've **just** packed my bag.*\n"
          "- **already** = já (antes do esperado), na afirmativa: *I've **already** made the bed.*\n"
          "- **yet** = já? (na pergunta) e ainda não (na negativa), sempre no **fim** da frase: *Have you done the dishes **yet**?* / *I haven't ironed my shirt **yet**.*\n\n"
          "*Just* e *already* ficam **entre** *have* e o particípio."),
        TB(["Palavra", "Onde", "Exemplo"],
           [["just", "entre have e o particípio", "I've just eaten."], ["already", "entre have e o particípio", "I've already made the bed."],
            ["yet (pergunta)", "fim da frase", "Have you packed yet?"], ["yet (negativa)", "fim da frase", "I haven't ironed it yet."]]),
        PAT("Afirmativa", "<sujeito>", "have / has", "just / already", "<particípio>"),
        EX("t6l3-s1"), EX("t6l3-s3"), EX("t6l3-s2"), EX("t6l3-s4"),
        WARN("✗ *I already have eaten.* → ✓ *I've already eaten.*\n\n✗ *Have you yet packed?* → ✓ *Have you packed yet?*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-just-tempo", "Just × tempo definido; Did you eat yet?", 4, [
        T("O present perfect **não** combina com tempo definido (*yesterday*, *last week*, *at ten*). Com tempo definido, use o passado simples:\n\n"
          "- *I've just bought a fish.* (agora há pouco)\n"
          "- *I bought a fish yesterday.* (ontem)\n\n"
          "No americano falado, você também vai ouvir *Did you eat yet?* e *I already ate.* Entenda, mas na escrita e nas provas prefira o present perfect."),
        EX("t6l3-s10"), EX("t6l3-s11"),
        WARN("✗ *I've just arrived yesterday.* → ✓ *I arrived yesterday.* / *I've just arrived.*"),
        CULT("Nos EUA, os correios (*USPS*) entregam a correspondência de segunda a sábado, e os pacotes costumam ficar na porta ou na portaria do prédio."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete: \"Acabei de arrumar a mala.\"", "I've ___ packed my bag.", ["just", "yet", "ever"], 0, "Acabou de: **just**."),
    MC("e2", "grammar", "Complete a pergunta.", "Have you done the dishes ___?", ["yet", "already", "just"], 0, "Pergunta, no fim: **yet**."),
    FB("e3", "grammar", "Complete a negativa: \"Ainda não passei a camisa.\"", "I haven't ironed my shirt [[1]].", [["yet"]], "Negativa, no fim: **yet**."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I've already made the bed.", "I already have made the bed.", "I've made already the bed."], 0,
       "*Already* entre *have* e o particípio."),
    MC("e5", "grammar", "Complete.", "Rafa has ___ bought a fish for his studio.", ["just", "yet", "ago"], 0, "*Has just bought* = acabou de comprar."),
    MC("e6", "grammar", "Com *yesterday*, qual frase está certa?", "Escolha a frase certa.", ["I bought a fish yesterday.", "I've just bought a fish yesterday.", "I've bought a fish yesterday."], 0,
       "Tempo definido: passado simples."),
    MC("e7", "grammar", "Complete.", "We've already ___ breakfast.", ["eaten", "ate", "eat"], 0, "Particípio: **eaten**."),
    MC("e8", "vocabulary", "Como se diz \"lavar a louça\"?", "Have you ___ yet?", ["done the dishes", "made the dishes", "washed the bed"], 0, "*Do the dishes*."),
    MC("e9", "vocabulary", "Complete: \"arrumar a cama\".", "I've already ___ the bed.", ["made", "done", "packed"], 0, "*Make the bed*."),
    ORD("e10", "Monte a frase: \"Ainda não passei a minha camisa.\"", sentence="t6l3-s4", distractors=["already"]),
    LS("e11", "O que significa a frase que você ouviu?", "t6l3-s9", "choose_translation",
       ["Tem um pacote do Brasil para você!", "Eu mandei um pacote para o Brasil!", "O correio do Brasil chegou!"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l3-s1", "dictation", accept=["I've just packed my bag.", "I have just packed my bag."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t6-l3", TOPIC, "Já fez? Ainda não",
    "Just, already e yet com o present perfect, a posição de cada um, o choque com tempo definido e as tarefas de casa.",
    ["Usar just, already e yet no lugar certo", "Perguntar se alguém já fez algo",
     "Dizer que ainda não fez", "Falar de tarefas de casa e de correspondência"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
