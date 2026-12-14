from alpha import *

TOPIC = "intermediario-t11"
LEX = ["+ness", "+ful", "+less", "+ment", "+tion", "un+", "dis+", "re+"]

SENTENCES = [
    S("t11l3-s1", "Always back up your files.", "Sempre faça backup dos seus arquivos.", highlight=["back up"]),
    S("t11l3-s2", "I backed up all my data to the cloud.", "Fiz backup de todos os meus dados na nuvem."),
    S("t11l3-s3", "This old charger is useless, and my old laptop is hopeless.", "Este carregador velho não serve para nada, e o meu notebook velho não tem jeito.", highlight=["useless"]),
    S("t11l3-s4", "The new app is really helpful.", "O aplicativo novo é muito útil.", highlight=["helpful"]),
    S("t11l3-s5", "It was careless to leave your phone on the bus.", "Foi descuido deixar o celular no ônibus.", highlight=["careless"]),
    S("t11l3-s6", "The new version is a big improvement.", "A versão nova é uma grande melhoria.", highlight=["improvement"]),
    S("t11l3-s7", "Thank you for your kindness.", "Obrigado pela sua gentileza.", highlight=["kindness"]),
    S("t11l3-s8", "It's unfair to pay twice for the same thing.", "É injusto pagar duas vezes pela mesma coisa.", highlight=["unfair"]),
    S("t11l3-s9", "I disagree with you about this.", "Eu discordo de você sobre isso.", highlight=["disagree"]),
    S("t11l3-s10", "I dislike apps with too many notifications.", "Não gosto de aplicativos com notificações demais.", highlight=["dislike"]),
    S("t11l3-s11", "The store will reopen on Monday.", "A loja vai reabrir na segunda.", highlight=["reopen"]),
    S("t11l3-s12", "Did you get the invitation to the launch?", "Você recebeu o convite para o lançamento?", highlight=["invitation"]),
    S("t11l3-s13", "The payment didn't go through.", "O pagamento não foi aprovado.", highlight=["payment"]),
    S("t11l3-s14", "Can you rewrite this message? It's a bit unfriendly.", "Você pode reescrever esta mensagem? Está um pouco antipática."),
    S("t11l3-s15", "Her happiness is the most important thing.", "A felicidade dela é a coisa mais importante."),
    S("t11l3-s16", "The data is safe. Don't worry.", "Os dados estão seguros. Não se preocupe."),
]

SITUATIONS = [
    SIT("t11l3-d1", "O notebook que parou",
        "Quinta-feira, 28 de setembro. Um dia antes do lançamento, o notebook do Rafa para de funcionar no meio do trabalho.",
        [
            L("t11l3-d1-1", "rafa", "Bia, my laptop stopped working! All my work for the client is on it.", "Bia, o meu notebook parou de funcionar! Todo o meu trabalho para o cliente está nele."),
            L("t11l3-d1-2", "bia", "Calm down. Did you back up your files?", "Calma. Você fez backup dos seus arquivos?"),
            L("t11l3-d1-3", "rafa", "Well… no. I know, it was careless.", "Bom… não. Eu sei, foi descuido."),
            L("t11l3-d1-4", "bia", "Rafa! Always back up your data. I back up everything to the cloud every night.", "Rafa! Sempre faz backup dos seus dados. Eu faço backup de tudo na nuvem toda noite."),
            L("t11l3-d1-5", "rafa", "OK, OK. Is there a solution, or is it hopeless?", "Tá, tá. Tem solução, ou não tem jeito?"),
            L("t11l3-d1-6", "bia", "Try the place that repairs laptops on Eighteenth Street. They're really helpful.", "Tenta o lugar que conserta notebook na Eighteenth Street. Eles ajudam muito."),
            L("t11l3-d1-7", "rafa", "Thanks. And sorry, I'm a bit unfriendly today. I'm so stressed.", "Valeu. E desculpa, estou meio antipático hoje. Estou tão estressado."),
            L("t11l3-d1-8", "bia", "It's OK. Your happiness is more important than a laptop!", "Tudo bem. A sua felicidade é mais importante que um notebook!"),
        ], 3),
    SIT("t11l3-d2", "Discordando",
        "No mesmo dia, à tarde. O Tom e a Bia revisam o texto que vai para os usuários.",
        [
            L("t11l3-d2-1", "tom", "Here's the message for the users. What do you think?", "Aqui está a mensagem para os usuários. O que você acha?"),
            L("t11l3-d2-2", "bia", "Honestly, I disagree with the first part. It's a bit unfriendly.", "Sinceramente, discordo da primeira parte. Está um pouco antipática."),
            L("t11l3-d2-3", "tom", "Can you rewrite it?", "Você pode reescrever?"),
            L("t11l3-d2-4", "bia", "Sure. We should say the new version is a big improvement, and thank them for their kindness.", "Claro. A gente deveria dizer que a versão nova é uma grande melhoria e agradecer a gentileza deles."),
            L("t11l3-d2-5", "tom", "Good. And the part about the payment?", "Bom. E a parte do pagamento?"),
            L("t11l3-d2-6", "bia", "Users dislike long text. One line: \"Your payment information is safe.\"", "Os usuários não gostam de texto longo. Uma linha: \"As suas informações de pagamento estão seguras.\""),
            L("t11l3-d2-7", "tom", "Perfect. And did everybody get the invitation to the launch next Friday?", "Perfeito. E todo mundo recebeu o convite para o lançamento na sexta que vem?"),
            L("t11l3-d2-8", "bia", "Yes. Forty people. Mr. Clark is coming too!", "Sim. Quarenta pessoas. O Sr. Clark também vem!", tts="Yes. Forty people. Mr. Clark is coming too!"),
        ], 3),
]

VOCAB = [
    V("v3-back-up", "back up", "fazer backup, salvar uma cópia", "phrasal verb", "ˌbæk ˈʌp", "t11l3-s1",
      note="Separável: *back up your files* / *back them up*. O substantivo é *a backup*.", tags=["phrasal-verb"]),
    V("v3-data", "data", "dados", "substantivo", "ˈdeɪtə", "t11l3-s2", note="Incontável no uso comum: *The data is safe.*"),
    V("v3-hopeless", "hopeless", "sem esperança, sem jeito", "adjetivo", "ˈhoʊpləs", "t11l3-s3"),
    V("v3-helpful", "helpful", "útil, prestativo", "adjetivo", "ˈhelpfəl", "t11l3-s4"),
    V("v3-careless", "careless", "descuidado", "adjetivo", "ˈkerləs", "t11l3-s5"),
    V("v3-improvement", "improvement", "melhoria", "substantivo", "ɪmˈpruːvmənt", "t11l3-s6"),
    V("v3-kindness", "kindness", "gentileza, bondade", "substantivo", "ˈkaɪndnəs", "t11l3-s7"),
    V("v3-unfair", "unfair", "injusto", "adjetivo", "ˌʌnˈfer", "t11l3-s8"),
    V("v3-disagree", "disagree", "discordar", "verbo", "ˌdɪsəˈɡriː", "t11l3-s9", note="*Disagree with* + pessoa."),
    V("v3-dislike", "dislike", "não gostar de", "verbo", "dɪsˈlaɪk", "t11l3-s10"),
    V("v3-reopen", "reopen", "reabrir", "verbo", "ˌriːˈoʊpən", "t11l3-s11"),
    V("v3-payment", "payment", "pagamento", "substantivo", "ˈpeɪmənt", "t11l3-s13"),
]

GRAMMAR = [
    G("g-formacao", "Formação de palavras: prefixos e sufixos", 10, [
        T("Com alguns **prefixos** e **sufixos**, uma palavra que você já conhece vira outra. Saber o pedaço ajuda a entender palavras novas sem dicionário."),
        TB(["Pedaço", "Sentido", "Exemplos"],
           [["un- / dis-", "o contrário", "fair → unfair, friendly → unfriendly, agree → disagree, like → dislike"],
            ["re-", "de novo", "open → reopen, write → rewrite"],
            ["-ful", "cheio de (adjetivo)", "help → helpful, care → careful"],
            ["-less", "sem (adjetivo)", "use → useless, care → careless, hope → hopeless"],
            ["-ness", "qualidade (substantivo)", "kind → kindness, happy → happiness"],
            ["-ment", "ação ou resultado (substantivo)", "improve → improvement, pay → payment"],
            ["-tion", "ação ou resultado (substantivo)", "invite → invitation, inform → information"]]),
        EX("t11l3-s3"), EX("t11l3-s4"), EX("t11l3-s6"), EX("t11l3-s7"), EX("t11l3-s8"), EX("t11l3-s11"),
        WARN("✗ *It's unpossible.* → ✓ *It's impossible.* (*possible* usa *im-*)\n\n✗ *unagree* → ✓ *disagree*\n\n"
             "✗ *happyness* → ✓ *happiness* (o *y* vira *i*)"),
        TIP("*Careful* × *careless*: os dois vêm de *care*, mas têm sentidos opostos. Com *-ful* e *-less*, muitas vezes existe o par: *useful/useless*, *helpful/helpless*."),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-back-up", "Back up e os seus dados", 4, [
        T("*Back up* = fazer uma cópia de segurança. *Back up your files* ou *back them up*. Os seus *data* (dados) podem ficar na *cloud* (nuvem)."),
        EX("t11l3-s1"), EX("t11l3-s2"), EX("t11l3-s16"),
        CULT("Nas empresas americanas, perder dados por não fazer backup pode custar caro. Muitas fazem backup automático na nuvem todas as noites."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual é o contrário de *fair*?", "It's ___ to pay twice for the same thing.", ["unfair", "disfair", "fairless"], 0, "*un-* + *fair*."),
    MC("e2", "grammar", "Qual é o contrário de *agree*?", "I ___ with you about this.", ["disagree", "unagree", "reagree"], 0, "*dis-* + *agree*."),
    MC("e3", "grammar", "Complete com o substantivo de *improve*.", "The new version is a big ___.", ["improvement", "improveness", "improvetion"], 0, "*improve* + *-ment*."),
    FB("e4", "grammar", "Complete com o adjetivo: \"sem uso, inútil\".", "This old charger is [[1]].", [["useless"]], "*use* + *-less*."),
    MC("e5", "grammar", "Qual palavra está correta?", "Escolha a opção certa.", ["impossible", "unpossible", "dispossible"], 0, "*Possible* usa *im-*."),
    MC("e6", "vocabulary", "O que significa *back up*?", "Always back up your files.", ["fazer backup", "voltar atrás", "apagar"], 0, "*Back up* = fazer backup."),
    MC("e7", "vocabulary", "O que significa *reopen*?", "The store will reopen on Monday.", ["reabrir", "fechar", "abrir pela primeira vez"], 0, "*re-* = de novo."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Thank you for your ___.", ["kindness", "kindful", "kindment"], 0, "*kind* + *-ness*."),
    ORD("e9", "Monte a frase: \"Sempre faça backup dos seus arquivos.\"", sentence="t11l3-s1", distractors=["down"]),
    LS("e10", "Qual frase você ouviu?", "t11l3-s5", "choose_text",
       ["It was careless to leave your phone on the bus.", "It was careful to leave your phone on the bus.", "It was useless to look for your phone on the bus."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t11l3-s13", "choose_translation",
       ["O pagamento não foi aprovado.", "O pagamento foi feito duas vezes.", "Não preciso pagar."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t11l3-s16", "dictation", accept=["The data is safe. Don't worry.", "The data is safe. Do not worry."], use=P),
]

LESSON = lesson(
    "intermediario-t11-l3", TOPIC, "Formação de palavras",
    "Prefixos e sufixos do B1 (un-, dis-, re-, -ful, -less, -ness, -ment, -tion) para entender e formar palavras novas, o vocabulário de dados e o phrasal verb back up.",
    ["Formar o contrário com un- e dis-", "Formar adjetivos com -ful e -less",
     "Formar substantivos com -ness, -ment e -tion", "Usar back up"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
