from alpha import *

TOPIC = "intermediario-t11"
LEX = []

SENTENCES = [
    S("t11l4-s1", "Use a strong password in order to protect your account.", "Use uma senha forte para proteger a sua conta.", highlight=["in order to protect"]),
    S("t11l4-s2", "I changed my password so that nobody could use my account.", "Mudei a senha para que ninguém pudesse usar a minha conta.", highlight=["so that nobody could"]),
    S("t11l4-s3", "Make sure the website is secure before you pay.", "Confira se o site é seguro antes de pagar.", highlight=["Make sure"]),
    S("t11l4-s4", "I write my passwords in an app so that I won't forget them.", "Anoto as senhas num aplicativo para não esquecer.", highlight=["so that I won't"]),
    S("t11l4-s5", "She called the bank to ask about the message.", "Ela ligou para o banco para perguntar sobre a mensagem.", highlight=["to ask"]),
    S("t11l4-s6", "Don't click on links in strange emails.", "Não clique em links de e-mails estranhos."),
    S("t11l4-s7", "That message is a scam.", "Essa mensagem é um golpe."),
    S("t11l4-s8", "A hacker tried to get into my account.", "Um hacker tentou entrar na minha conta."),
    S("t11l4-s9", "The email looked suspicious.", "O e-mail parecia suspeito."),
    S("t11l4-s10", "It was a fake website.", "Era um site falso."),
    S("t11l4-s11", "Never open an attachment from someone you don't know.", "Nunca abra um anexo de alguém que você não conhece."),
    S("t11l4-s12", "My computer has a virus.", "O meu computador está com vírus."),
    S("t11l4-s13", "Online security is everyone's job.", "A segurança on-line é responsabilidade de todos."),
    S("t11l4-s14", "Make sure you log out on your friends' computers.", "Não deixe de sair da conta no computador dos amigos."),
    S("t11l4-s15", "Your password is too short. Use a stronger one.", "A sua senha é curta demais. Use uma mais forte."),
    S("t11l4-s16", "Banks never ask for your password by email.", "Bancos nunca pedem a sua senha por e-mail."),
]

SITUATIONS = [
    SIT("t11l4-d1", "Um e-mail estranho",
        "Segunda-feira, 2 de outubro. A Linda recebe um e-mail do \"banco\" e liga para a Bia.",
        [
            L("t11l4-d1-1", "linda", "Bia, I got an email from my bank. They want my password in order to protect my account.", "Bia, recebi um e-mail do meu banco. Eles querem a minha senha para proteger a minha conta."),
            L("t11l4-d1-2", "bia", "Stop! Don't click on anything. That's a scam.", "Para! Não clica em nada. Isso é golpe."),
            L("t11l4-d1-3", "linda", "Are you sure? It has the bank's name.", "Tem certeza? Tem o nome do banco."),
            L("t11l4-d1-4", "bia", "Banks never ask for your password by email. Look at the address. Does it look suspicious?", "Bancos nunca pedem senha por e-mail. Olha o endereço. Parece suspeito?"),
            L("t11l4-d1-5", "linda", "Oh, yes. It's a strange address. And there's an attachment.", "É, sim. É um endereço estranho. E tem um anexo."),
            L("t11l4-d1-6", "bia", "Never open it. It might have a virus. Delete the email, and call the bank to ask about it.", "Nunca abre. Pode ter vírus. Apaga o e-mail e liga para o banco para perguntar."),
            L("t11l4-d1-7", "linda", "I will. Thank you, dear. These hackers are so smart!", "Vou ligar. Obrigada, querida. Esses hackers são tão espertos!"),
        ], 3),
    SIT("t11l4-d2", "Senhas fortes",
        "Terça-feira, 3 de outubro. A empresa da Bia faz um treinamento de segurança on-line, e o Tom conversa com ela depois.",
        [
            L("t11l4-d2-1", "tom", "That training was useful. I changed all my passwords so that nobody could use my accounts.", "Esse treinamento foi útil. Mudei todas as minhas senhas para que ninguém pudesse usar as minhas contas."),
            L("t11l4-d2-2", "bia", "Great. Are they strong?", "Ótimo. Elas são fortes?"),
            L("t11l4-d2-3", "tom", "Well, the first one was \"Ben2018\". The app said it was too short.", "Bom, a primeira era \"Ben2018\". O aplicativo disse que era curta demais.", tts="Well, the first one was Ben twenty eighteen. The app said it was too short."),
            L("t11l4-d2-4", "bia", "Of course! Use long passwords, and write them in an app so that you won't forget them.", "Claro! Usa senhas longas e anota num aplicativo para não esquecer."),
            L("t11l4-d2-5", "tom", "I won't write passwords on notes again, I promise.", "Não escrevo mais senha em papelzinho, prometo."),
            L("t11l4-d2-6", "bia", "And make sure the website is secure before you pay online.", "E confere se o site é seguro antes de pagar on-line."),
            L("t11l4-d2-7", "tom", "Security is everyone's job, as the training said!", "Segurança é responsabilidade de todos, como disse o treinamento!"),
        ], 3),
]

VOCAB = [
    V("v3-make-sure", "make sure", "ter certeza, conferir, não deixar de", "expressão", "ˌmeɪk ˈʃʊr", "t11l4-s3"),
    V("v3-protect", "protect", "proteger", "verbo", "prəˈtekt", "t11l4-s1"),
    V("v3-strong", "strong", "forte", "adjetivo", "strɔːŋ", "t11l4-s1", note="O contrário é *weak* (fraco). Comparativo: *stronger*."),
    V("v3-secure", "secure", "seguro (protegido)", "adjetivo", "sɪˈkjʊr", "t11l4-s3", note="*Safe* = sem perigo; *secure* = protegido (site, porta, conta)."),
    V("v3-click", "click", "clicar", "verbo", "klɪk", "t11l4-s6", note="*Click on a link*."),
    V("v3-scam", "scam", "golpe", "substantivo", "skæm", "t11l4-s7"),
    V("v3-hacker", "hacker", "hacker", "substantivo", "ˈhækɚ", "t11l4-s8"),
    V("v3-suspicious", "suspicious", "suspeito", "adjetivo", "səˈspɪʃəs", "t11l4-s9"),
    V("v3-fake", "fake", "falso", "adjetivo", "feɪk", "t11l4-s10"),
    V("v3-attachment", "attachment", "anexo", "substantivo", "əˈtætʃmənt", "t11l4-s11"),
    V("v3-virus", "virus", "vírus", "substantivo", "ˈvaɪrəs", "t11l4-s12", note="Pronúncia: \"VÁI-rus\"."),
    V("v3-security", "security", "segurança", "substantivo", "sɪˈkjʊrəti", "t11l4-s13"),
]

GRAMMAR = [
    G("g-finalidade", "Finalidade: to, in order to, so that", 9, [
        T("Para dizer **para quê** você faz algo:\n\n"
          "- **to** + verbo (o mais comum) → *She called the bank to ask about it.*\n"
          "- **in order to** + verbo (mais formal) → *Use a strong password in order to protect your account.*\n"
          "- **so that** + sujeito + **can/could/will/would** → *I changed my password so that nobody could use my account.*"),
        TB(["Forma", "Depois vem", "Exemplo"],
           [["to", "verbo", "I called to ask."], ["in order to", "verbo", "in order to protect your account"],
            ["so that", "sujeito + can / will (presente)", "so that I won't forget them"], ["so that", "sujeito + could / would (passado)", "so that nobody could use it"]]),
        EX("t11l4-s1"), EX("t11l4-s2"), EX("t11l4-s4"), EX("t11l4-s5"),
        T("**make sure** + frase = garantir, conferir → *Make sure the website is secure.*"),
        WARN("✗ *I called the bank for to ask.* → ✓ *I called the bank to ask.*\n\n✗ *I called for ask.* → ✓ *I called to ask.*\n\n✗ *so that nobody can use it* (num relato no passado) → ✓ *so that nobody could use it*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-seguranca", "Segurança on-line", 4, [
        T("Sinais de golpe: *a suspicious email*, *a fake website*, *an attachment* de desconhecido, pedido de senha. Regra de ouro: *Don't click on links in strange emails.*"),
        EX("t11l4-s6"), EX("t11l4-s7"), EX("t11l4-s9"), EX("t11l4-s16"),
        CULT("Golpes por e-mail e SMS (*phishing*) são muito comuns nos EUA, e os idosos são o alvo preferido. Bancos e a Receita (IRS) avisam: eles nunca pedem senha nem pagamento por e-mail."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Use a strong password ___ protect your account.", ["in order to", "for to", "so that"], 0, "*In order to* + verbo."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["She called the bank to ask.", "She called the bank for to ask.", "She called the bank for ask."], 0, "Finalidade: *to* + verbo."),
    MC("e3", "grammar", "Complete a frase.", "I changed my password so that nobody ___ use my account.", ["could", "can to", "for"], 0, "Passado: *so that… could*."),
    FB("e4", "grammar", "Complete: \"Confira se o site é seguro.\"", "Make [[1]] the website is secure.", [["sure"]], "*Make sure*."),
    MC("e5", "grammar", "Complete a frase.", "I write my passwords in an app so that I ___ forget them.", ["won't", "don't to", "not"], 0, "Futuro: *so that… won't*."),
    MC("e6", "vocabulary", "O que é *a scam*?", "That message is a scam.", ["um golpe", "um anexo", "uma senha"], 0, "*Scam* = golpe."),
    MC("e7", "vocabulary", "O que é *an attachment*?", "Never open an attachment from someone you don't know.", ["um anexo", "um link", "um vírus"], 0, "*Attachment* = anexo."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "It was a ___ website.", ["fake", "strong", "secure"], 0, "*Fake* = falso."),
    ORD("e9", "Monte a frase: \"Use uma senha forte para proteger a sua conta.\"", sentence="t11l4-s1", distractors=["for"]),
    LS("e10", "Qual frase você ouviu?", "t11l4-s16", "choose_text",
       ["Banks never ask for your password by email.", "Banks always ask for your password by email.", "Banks never send emails."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t11l4-s14", "choose_translation",
       ["Não deixe de sair da conta no computador dos amigos.", "Não use computadores públicos.", "Entre na sua conta em computadores públicos."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t11l4-s12", "dictation", accept=["My computer has a virus."], use=P),
]

LESSON = lesson(
    "intermediario-t11-l4", TOPIC, "Segurança on-line",
    "Finalidade com to, in order to e so that, make sure e o vocabulário de senhas e golpes on-line.",
    ["Dizer a finalidade com to e in order to", "Usar so that com can/could/will/would",
     "Dar conselhos com make sure", "Reconhecer golpes on-line"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
