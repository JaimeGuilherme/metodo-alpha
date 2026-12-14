from alpha import *

TOPIC = "intermediario-t9"
LEX = ["lent"]

SENTENCES = [
    S("t9l3-s1", "It's hot today, isn't it?", "Está quente hoje, né?", highlight=["isn't it?"]),
    S("t9l3-s2", "You're from Brazil, aren't you?", "Você é do Brasil, não é?", highlight=["aren't you?"]),
    S("t9l3-s3", "You paid the bill, didn't you?", "Você pagou a conta, não pagou?", highlight=["didn't you?"]),
    S("t9l3-s4", "She doesn't eat meat, does she?", "Ela não come carne, né?", highlight=["does she?"]),
    S("t9l3-s5", "They haven't arrived yet, have they?", "Eles ainda não chegaram, chegaram?", highlight=["have they?"]),
    S("t9l3-s6", "You can come on Saturday, can't you?", "Você pode vir no sábado, não pode?", highlight=["can't you?"]),
    S("t9l3-s7", "I'm late, aren't I?", "Estou atrasado, né?", highlight=["aren't I?"]),
    S("t9l3-s8", "I'll pay you back next month.", "Te pago de volta no mês que vem.", highlight=["pay you back"]),
    S("t9l3-s9", "How much do I owe you?", "Quanto eu te devo?"),
    S("t9l3-s10", "He got a loan from the bank.", "Ele conseguiu um empréstimo no banco."),
    S("t9l3-s11", "Let's split the bill.", "Vamos dividir a conta."),
    S("t9l3-s12", "That's exactly what I said.", "Foi exatamente o que eu disse."),
    S("t9l3-s13", "Is this the correct amount?", "Este é o valor correto?"),
    S("t9l3-s14", "I guess you're right.", "Acho que você tem razão.", literal="Eu acho/suponho que você está certo."),
    S("t9l3-s15", "Are you certain? I'm not.", "Você tem certeza? Eu não tenho."),
    S("t9l3-s16", "By the way, I'll definitely be there on Sunday.", "Aliás, eu com certeza vou estar lá no domingo."),
]

SITUATIONS = [
    SIT("t9l3-d1", "O empréstimo do Sam",
        "Terça-feira, 1º de agosto. O food truck do Sam abre no fim do mês. Ele e o primo precisaram de dinheiro para a licença, e o Tom ajudou.",
        [
            L("t9l3-d1-1", "sam", "Tom, you lent me five hundred dollars in July, didn't you?", "Tom, você me emprestou quinhentos dólares em julho, não foi?", tts="Tom, you lent me five hundred dollars in July, didn't you?"),
            L("t9l3-d1-2", "tom", "Yes, for the truck. Why?", "Sim, para o food truck. Por quê?"),
            L("t9l3-d1-3", "sam", "I want to pay you back. Here are two hundred now.", "Quero te pagar de volta. Aqui estão duzentos agora.", tts="I want to pay you back. Here are two hundred now."),
            L("t9l3-d1-4", "tom", "There's no hurry, Sam. You haven't opened the truck yet, have you?", "Não tem pressa, Sam. Você ainda não abriu o food truck, abriu?"),
            L("t9l3-d1-5", "sam", "No, but my cousin and I split everything. And we got a small loan from the bank.", "Não, mas o meu primo e eu dividimos tudo. E conseguimos um empréstimo pequeno no banco."),
            L("t9l3-d1-6", "tom", "OK. So now you owe me three hundred, don't you?", "Tá. Então agora você me deve trezentos, não é?", tts="OK. So now you owe me three hundred, don't you?"),
            L("t9l3-d1-7", "sam", "Exactly. I'll pay you back the rest in September.", "Exatamente. Te pago o resto em setembro."),
            L("t9l3-d1-8", "tom", "Perfect. By the way, you'll give me free tacos, won't you?", "Perfeito. Aliás, você vai me dar tacos de graça, não vai?"),
            L("t9l3-d1-9", "sam", "Ha! I guess I owe you that too.", "Rá! Acho que isso eu também te devo."),
        ], 3),
    SIT("t9l3-d2", "Dividindo a conta",
        "Sexta-feira, 4 de agosto. A Bia, a Emma e a Linda jantam num restaurante em Pilsen.",
        [
            L("t9l3-d2-1", "linda", "This place is lovely, isn't it?", "Este lugar é uma graça, né?"),
            L("t9l3-d2-2", "bia", "It is. Emma, you don't eat meat, do you?", "É mesmo. Emma, você não come carne, né?"),
            L("t9l3-d2-3", "emma", "No, I don't. But the fish here is amazing.", "Não como. Mas o peixe daqui é incrível."),
            L("t9l3-d2-4", "linda", "Here's the check. Let's split it.", "Chegou a conta. Vamos dividir."),
            L("t9l3-d2-5", "bia", "It's ninety dollars, so we each owe thirty. That's the correct amount, isn't it?", "São noventa dólares, então cada uma deve trinta. É o valor correto, né?", tts="It's ninety dollars, so we each owe thirty. That's the correct amount, isn't it?"),
            L("t9l3-d2-6", "emma", "We have to add the tip too, don't we?", "Temos que pôr a gorjeta também, né?"),
            L("t9l3-d2-7", "linda", "Yes. The tip is eighteen dollars. So it's thirty-six each. Are you certain about the numbers, Bia?", "Sim. A gorjeta dá dezoito dólares. Então são trinta e seis cada uma. Você tem certeza das contas, Bia?", tts="Yes. The tip is eighteen dollars. So it's thirty-six each. Are you certain about the numbers, Bia?"),
            L("t9l3-d2-8", "bia", "Definitely. I'm a designer, but I can count!", "Com certeza. Sou designer, mas sei contar!"),
        ], 3),
]

VOCAB = [
    V("v3-pay-back", "pay back", "pagar de volta, devolver (dinheiro)", "phrasal verb", "ˌpeɪ ˈbæk", "t9l3-s8",
      note="Separável: *pay Tom back*, *pay you back*.", tags=["phrasal-verb"]),
    V("v3-owe", "owe", "dever (dinheiro, favor)", "verbo", "oʊ", "t9l3-s9", note="Pronúncia: \"ÔU\"."),
    V("v3-loan", "loan", "empréstimo", "substantivo", "loʊn", "t9l3-s10"),
    V("v3-split", "split", "dividir", "verbo", "splɪt", "t9l3-s11", note="Passado: *split*."),
    V("v3-exactly", "exactly", "exatamente", "advérbio", "ɪɡˈzæktli", "t9l3-s12"),
    V("v3-correct", "correct", "correto", "adjetivo", "kəˈrekt", "t9l3-s13"),
    V("v3-amount", "amount", "quantia, valor", "substantivo", "əˈmaʊnt", "t9l3-s13"),
    V("v3-guess", "guess", "achar, supor; adivinhar", "verbo", "ɡes", "t9l3-s14", note="*I guess* = acho que (bem informal, muito americano)."),
    V("v3-certain", "certain", "certo, com certeza", "adjetivo", "ˈsɝːtən", "t9l3-s15", note="*Are you certain?* = *Are you sure?*"),
    V("v3-definitely", "definitely", "com certeza, sem dúvida", "advérbio", "ˈdefɪnətli", "t9l3-s16"),
    V("v3-by-the-way", "by the way", "aliás, a propósito", "expressão", "baɪ ðə ˈweɪ", "t9l3-s16", note="Em mensagens: *BTW*."),
]

GRAMMAR = [
    G("g-question-tags", "Question tags", 9, [
        T("A **question tag** é a perguntinha do final, como o \"né?\" ou o \"não é?\" do português. Em inglês, ela **repete o auxiliar** da frase e **inverte** o sinal:\n\n"
          "- frase **afirmativa** → tag **negativa**: *It's hot, isn't it?*\n- frase **negativa** → tag **afirmativa**: *She doesn't eat meat, does she?*"),
        TB(["Frase", "Auxiliar", "Tag"],
           [["You're from Brazil,", "are", "aren't you?"], ["You paid the bill,", "did (passado simples)", "didn't you?"],
            ["She doesn't eat meat,", "does", "does she?"], ["They haven't arrived,", "have", "have they?"],
            ["You can come,", "can", "can't you?"], ["You'll give me tacos,", "will", "won't you?"], ["I'm late,", "am", "aren't I? (forma especial)"]]),
        EX("t9l3-s1"), EX("t9l3-s3"), EX("t9l3-s4"), EX("t9l3-s7"),
        T("**Entonação:** caindo (↘) quando você tem certeza e só quer confirmar; subindo (↗) quando é uma pergunta de verdade."),
        WARN("✗ *You're Brazilian, isn't it?* → ✓ *You're Brazilian, aren't you?* (a tag acompanha o sujeito e o verbo)\n\n"
             "✗ *You paid the bill, don't you?* → ✓ *You paid the bill, didn't you?*\n\n✗ *She doesn't eat meat, doesn't she?* → ✓ *…, does she?*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-pay-back", "Dinheiro entre amigos e pay back", 4, [
        T("*Lend* (emprestar a alguém; passado *lent*) e *borrow* (pegar emprestado) você já conhece. Para devolver o dinheiro: *pay back* (*I'll pay you back*). Para quanto você deve: *How much do I owe you?*"),
        EX("t9l3-s8"), EX("t9l3-s9"), EX("t9l3-s11"), EX("t9l3-s16"),
        CULT("Nos EUA, é comum dividir a conta (*split the check*) e cada um pagar com o próprio cartão. A gorjeta (*tip*) em restaurante fica entre 18% e 20% e não vem incluída."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a tag.", "It's hot today, ___?", ["isn't it", "is it", "doesn't it"], 0, "Afirmativa com *is* → *isn't it?*"),
    MC("e2", "grammar", "Complete a tag.", "She doesn't eat meat, ___?", ["does she", "doesn't she", "is she"], 0, "Negativa → tag afirmativa."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["You paid the bill, didn't you?", "You paid the bill, don't you?", "You paid the bill, isn't it?"], 0, "Passado simples → *didn't*."),
    FB("e4", "grammar", "Complete a tag: \"Você é do Brasil, não é?\"", "You're from Brazil, [[1]] you?", [["aren't"]], "*Are* → *aren't you?*"),
    MC("e5", "grammar", "Complete a tag.", "I'm late, ___?", ["aren't I", "am not I", "isn't it"], 0, "Forma especial: *aren't I?*"),
    MC("e6", "vocabulary", "O que significa *pay you back*?", "I'll pay you back next month.", ["te pagar de volta", "te pagar adiantado", "te emprestar"], 0, "*Pay back* = devolver dinheiro."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "How much do I ___ you?", ["owe", "lend", "split"], 0, "*Owe* = dever."),
    MC("e8", "vocabulary", "O que significa *by the way*?", "By the way, I'll definitely be there.", ["aliás", "de jeito nenhum", "pelo caminho"], 0, "*By the way* = aliás."),
    ORD("e9", "Monte a frase: \"Te pago de volta no mês que vem.\"", sentence="t9l3-s8", distractors=["back"]),
    LS("e10", "Qual frase você ouviu?", "t9l3-s6", "choose_text",
       ["You can come on Saturday, can't you?", "You can't come on Saturday, can you?", "You came on Saturday, didn't you?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l3-s11", "choose_translation",
       ["Vamos dividir a conta.", "Vamos pagar a conta toda.", "Vamos pedir a conta."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l3-s10", "dictation", accept=["He got a loan from the bank."], use=P),
]

LESSON = lesson(
    "intermediario-t9-l3", TOPIC, "Não é?",
    "Question tags (isn't it?, didn't you?, does she?), a entonação de confirmação, o vocabulário de dinheiro entre amigos e o phrasal verb pay back.",
    ["Formar question tags com o auxiliar certo", "Inverter afirmativa e negativa na tag",
     "Usar a entonação para confirmar ou perguntar", "Falar de dívidas e usar pay back"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
