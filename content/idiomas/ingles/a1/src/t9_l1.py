from alpha import *

TOPIC = "basico-t9"

SENTENCES = [
    S("t9l1-s1", "I'm talking on the phone.", "Estou falando ao telefone.", highlight=["I'm talking"]),
    S("t9l1-s2", "Bia is drawing now.", "A Bia está desenhando agora.", highlight=["is drawing", "now"]),
    S("t9l1-s3", "Rafa isn't sleeping. He's watching TV.", "O Rafa não está dormindo. Está vendo TV.", highlight=["isn't sleeping"]),
    S("t9l1-s4", "What are you doing? I'm making a cake.", "O que você está fazendo? Estou fazendo um bolo."),
    S("t9l1-s5", "Are you working now? No, I'm not.", "Você está trabalhando agora? Não, não estou."),
    S("t9l1-s6", "Emma is sitting in the park.", "A Emma está sentada no parque.", literal="A Emma está sentando no parque."),
    S("t9l1-s7", "Tom is standing next to the door.", "O Tom está em pé ao lado da porta."),
    S("t9l1-s8", "Sam is sending a message to his mother.", "O Sam está mandando uma mensagem para a mãe."),
    S("t9l1-s9", "Look! Linda is smiling.", "Olha! A Linda está sorrindo."),
    S("t9l1-s10", "We're going shopping now.", "A gente está indo fazer compras agora."),
    S("t9l1-s11", "Shh! The baby is sleeping.", "Psiu! O bebê está dormindo."),
    S("t9l1-s12", "They're studying English.", "Eles estão estudando inglês."),
]

SITUATIONS = [
    SIT("t9l1-d1", "O que você está fazendo?",
        "Sábado, sete da noite. A Bia está na casa da Emma e liga para o Rafa.",
        [
            L("t9l1-d1-1", "bia", "Hi, Rafa! What are you doing?", "Oi, Rafa! O que você está fazendo?"),
            L("t9l1-d1-2", "rafa", "I'm making dinner.", "Estou fazendo o jantar.",
              note="O Rafa quase disse *I making dinner*. O present continuous precisa do *be*: *I**'m** making*."),
            L("t9l1-d1-3", "bia", "You're cooking? Great!", "Você está cozinhando? Que ótimo!"),
            L("t9l1-d1-4", "rafa", "Sam is teaching me. He's here!", "O Sam está me ensinando. Ele está aqui!"),
            L("t9l1-d1-5", "bia", "Are you making tacos?", "Vocês estão fazendo tacos?"),
            L("t9l1-d1-6", "rafa", "Yes, we are! And Sam is singing.", "Estamos, sim! E o Sam está cantando."),
        ], 2),
    SIT("t9l1-d2", "Cadê a Bia?",
        "Segunda de manhã, no escritório. O Tom procura a Bia.",
        [
            L("t9l1-d2-1", "tom", "Emma, where's Bia?", "Emma, cadê a Bia?"),
            L("t9l1-d2-2", "emma", "She's talking on the phone. She's sitting in the kitchen.", "Ela está falando ao telefone. Está sentada na cozinha."),
            L("t9l1-d2-3", "tom", "And what are you doing?", "E você, está fazendo o quê?"),
            L("t9l1-d2-4", "emma", "I'm writing an email to the team.", "Estou escrevendo um e-mail para a equipe."),
            L("t9l1-d2-5", "tom", "OK. Thanks, Emma.", "Beleza. Obrigado, Emma."),
        ], 1),
]

VOCAB = [
    V("v-now", "now", "agora", "advérbio", "naʊ", "t9l1-s2", note="\"náu\". A palavra-sinal do present continuous."),
    V("v-talk", "talk", "conversar, falar", "verbo", "tɑːk", "t9l1-s1", note="O *l* é mudo: \"tók\". *Talk* = conversar; *speak* (T4) = falar uma língua."),
    V("v-on-the-phone", "on the phone", "ao telefone", "expressão", "ɑːn ðə ˈfoʊn", "t9l1-s1", note="*Talk on the phone* (✗ *talk in the phone*)."),
    V("v-make", "make", "fazer (produzir, preparar)", "verbo", "meɪk", "t9l1-s4",
      note="*Make* = produzir (*make a cake*, *make dinner*); *do* = atividade (*do yoga*, *do homework*). Com -ing: *making*."),
    V("v-cake", "cake", "bolo", "substantivo", "keɪk", "t9l1-s4", note="\"kêik\"."),
    V("v-sit", "sit", "sentar; estar sentado", "verbo", "sɪt", "t9l1-s6", note="Com -ing, dobra o *t*: *sitting*. *Sit down* (T2) é o movimento de sentar."),
    V("v-stand", "stand", "ficar de pé, estar em pé", "verbo", "stænd", "t9l1-s7", note="*Stand up* (T2) é o movimento de levantar."),
    V("v-send", "send", "mandar, enviar", "verbo", "send", "t9l1-s8", note="*Send a message*, *send an email*."),
    V("v-smile", "smile", "sorrir", "verbo", "smaɪl", "t9l1-s9", note="Com -ing, o *e* cai: *smiling*."),
    V("v-go-shopping", "go shopping", "fazer compras, ir às compras", "expressão", "ɡoʊ ˈʃɑːpɪŋ", "t9l1-s10", note="Como *go swimming* (T7). *Shop* dobra o *p*: *shopping*."),
    V("v-baby", "baby", "bebê", "substantivo", "ˈbeɪbi", "t9l1-s11", note="\"BÊI-bi\". Plural: *babies*."),
]

GRAMMAR = [
    G("g-continuous", "Present continuous: am/is/are + -ing", 6, [
        T("O **present continuous** fala do que está acontecendo **agora**, neste momento. É o \"estou fazendo\" do português: o verbo *be* (*am/is/are*) + o verbo com **-ing**.\n\n"
          "Na fala, o *be* quase sempre vem contraído: *I'm*, *she's*, *they're*. Para a negativa, *not* depois do *be*: *He isn't sleeping.*"),
        TB(["Sujeito", "Afirmativa", "Negativa"], [["I", "I'm working.", "I'm not working."], ["you / we / they", "You're working.", "You aren't working."],
                                                    ["he / she / it", "She's working.", "She isn't working."]]),
        EX("t9l1-s1"), EX("t9l1-s2"), EX("t9l1-s3"), EX("t9l1-s12"),
        WARN("- ✗ *I working.* → ✓ *I'm working.* (o *be* não pode faltar)\n- ✗ *I'm work.* → ✓ *I'm work**ing**.*\n- ✗ *She are working.* → ✓ *She's working.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-continuous-perguntas", "What are you doing? Are you…?", 5, [
        T("Na pergunta, o *be* vai antes do sujeito: **Are you working?** A resposta curta repete o *be*: **Yes, I am.** / **No, I'm not.**\n\n"
          "Com palavra de pergunta: **What are you doing?** (o que você está fazendo?) — o *doing* vem do verbo *do*."),
        PAT("Pergunta", "<Am / Is / Are>", "<sujeito>", "<verbo + ing>", "<resto>?"),
        EX("t9l1-s4"), EX("t9l1-s5"),
        WARN("- ✗ *You are working?* → ✓ *Are you working?*\n- ✗ *Yes, I'm.* → ✓ *Yes, I am.* (no fim da frase, sem contração, como no T1)"),
        CULT("Ao telefone, *What are you doing?* é o \"tá fazendo o quê?\" do dia a dia. Entre amigos, você também vai ouvir *What are you up to?*, que quer dizer a mesma coisa."),
    ], practice=["e4", "e5", "e9"]),
    G("g-ing-grafia", "Grafia do -ing", 4, [
        T("As regras do T7 valem aqui:\n\n- regra geral: *talk → talking*, *send → sending*\n- *e* final cai: *make → making*, *smile → smiling*, *write → writing*\n"
          "- consoante + vogal + consoante dobra: *sit → sitting*, *run → running*, *shop → shopping*\n- *study → studying* (o *y* fica)"),
        EX("t9l1-s6"), EX("t9l1-s10"), EX("t9l1-s9"),
        TIP("**Pronúncia:** o *-ing* é nasal, sem *g* no fim: *making* \"MÊI-kin\". E na fala rápida, o *be* contraído quase some: *she's talking* soa \"chis-TÓ-kin\"."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I ___ talking on the phone.", ["'m", "is", "are"], 0),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Rafa is watching TV.", "Rafa watching TV.", "Rafa is watch TV."], 0),
    FB("e3", "grammar", "Complete com *sleep*: \"O Rafa não está dormindo.\"", "Rafa isn't [[1]].", [["sleeping"]]),
    MC("e4", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.", ["Are you working now?", "You are working now?", "Do you working now?"], 0),
    MC("e5", "grammar", "Alguém pergunta: *Are you working now?* Você não está. Responda.", "Are you working now?", ["No, I'm not.", "No, I don't.", "No, I amn't."], 0),
    FB("e6", "grammar", "Complete com *make*: \"Estou fazendo um bolo.\"", "I'm [[1]] a cake.", [["making"]], "*Make* perde o *e*: *making*."),
    FB("e7", "grammar", "Complete com *sit*: \"A Emma está sentada no parque.\"", "Emma is [[1]] in the park.", [["sitting"]], "*Sit* dobra o *t*: *sitting*."),
    MC("e8", "vocabulary", "Qual verbo usar? \"Estou fazendo o jantar.\"", "I'm ___ dinner.", ["making", "doing", "taking"], 0, "*Make* = preparar, produzir."),
    MC("e9", "grammar", "Complete a pergunta.", "What are you ___?", ["doing", "do", "does"], 0),
    LS("e10", "Qual frase você ouviu?", "t9l1-s3", "choose_text",
       ["Rafa isn't sleeping. He's watching TV.", "Rafa is sleeping. He isn't watching TV.", "Rafa isn't sleeping. He's watching a movie."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l1-s8", "choose_translation",
       ["O Sam está mandando uma mensagem para a mãe.", "O Sam está lendo uma mensagem da mãe.", "O Sam manda mensagens para a mãe todo dia."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l1-s11", "dictation", accept=["Shh! The baby is sleeping.", "The baby is sleeping."]),
    ORD("e13", "Monte a pergunta e a resposta: \"O que você está fazendo? Estou fazendo um bolo.\"", sentence="t9l1-s4", use=P),
]

LESSON = lesson(
    "basico-t9-l1", TOPIC, "O que você está fazendo?",
    "O present continuous (am/is/are + -ing) para o que está acontecendo agora: afirmativa, negativa, perguntas e a grafia do -ing.",
    ["Dizer o que está acontecendo agora com am/is/are + -ing", "Perguntar What are you doing? e Are you…?", "Escrever o -ing (making, sitting, studying)"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
