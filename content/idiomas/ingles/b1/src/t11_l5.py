from alpha import *

TOPIC = "intermediario-t11"
LEX = ["hey"]

SENTENCES = [
    S("t11l5-s1", "Dear Mr. Clark, thank you for your email.", "Prezado Sr. Clark, obrigada pelo seu e-mail."),
    S("t11l5-s2", "I am writing to ask about the meeting on Friday.", "Escrevo para perguntar sobre a reunião de sexta."),
    S("t11l5-s3", "We apologize for the inconvenience.", "Pedimos desculpas pelo transtorno."),
    S("t11l5-s4", "Please find the file attached.", "Segue o arquivo em anexo."),
    S("t11l5-s5", "Best regards, Bia Souza.", "Atenciosamente, Bia Souza.", literal="Melhores cumprimentos, Bia Souza."),
    S("t11l5-s6", "Hey! Are you free tonight?", "Oi! Está livre hoje à noite?"),
    S("t11l5-s7", "Thanks! See you later.", "Valeu! Até mais."),
    S("t11l5-s8", "Can you send it ASAP?", "Você pode mandar o quanto antes?"),
    S("t11l5-s9", "This message is too informal for a client.", "Esta mensagem está informal demais para um cliente."),
    S("t11l5-s10", "Don't use abbreviations in a formal email.", "Não use abreviações num e-mail formal."),
    S("t11l5-s11", "She ended the message with a yellow emoji.", "Ela terminou a mensagem com um emoji amarelo."),
    S("t11l5-s12", "Start with a greeting like \"Hi\" or \"Dear\".", "Comece com uma saudação como \"Hi\" ou \"Dear\"."),
    S("t11l5-s13", "The tone of your email is a bit cold.", "O tom do seu e-mail está um pouco frio."),
    S("t11l5-s14", "There's a typo in the first line.", "Tem um erro de digitação na primeira linha."),
    S("t11l5-s15", "I look forward to meeting you.", "Fico no aguardo de conhecer você."),
    S("t11l5-s16", "Could you please call me back?", "Você poderia, por favor, me ligar de volta?"),
]

SITUATIONS = [
    SIT("t11l5-d1", "Formal demais? Informal demais?",
        "Quarta-feira, 4 de outubro. A Bia ajuda o Sam a escrever um e-mail para uma empresa que quer contratar o food truck para uma festa.",
        [
            L("t11l5-d1-1", "sam", "Here's my email: \"Hey! Thanks for the message. Yes, we can do the party. Send me the information ASAP!\"", "Aqui está o meu e-mail: \"Oi! Valeu pela mensagem. Sim, a gente faz a festa. Me manda as informações o quanto antes!\""),
            L("t11l5-d1-2", "bia", "Sam, this is too informal for a client. Start with a greeting like \"Dear\".", "Sam, isso está informal demais para um cliente. Começa com uma saudação como \"Dear\"."),
            L("t11l5-d1-3", "sam", "\"Dear Ms. Park, thank you for your email.\" Better?", "\"Prezada Sra. Park, obrigado pelo seu e-mail.\" Melhor?"),
            L("t11l5-d1-4", "bia", "Much better. And don't use abbreviations like ASAP in a formal email.", "Muito melhor. E não usa abreviações como ASAP num e-mail formal."),
            L("t11l5-d1-5", "sam", "OK. \"Could you please send me the information?\" And the end?", "Tá. \"Você poderia me mandar as informações, por favor?\" E o final?"),
            L("t11l5-d1-6", "bia", "\"I look forward to hearing from you. Best regards, Sam Rivera.\"", "\"Fico no aguardo do seu retorno. Atenciosamente, Sam Rivera.\""),
            L("t11l5-d1-7", "sam", "Wait, there's a typo in the first line. \"Thank\" without the \"you\"!", "Espera, tem um erro de digitação na primeira linha. \"Obrigado\" sem o \"você\"!"),
            L("t11l5-d1-8", "bia", "Good eyes! Now the tone is perfect.", "Bom olho! Agora o tom está perfeito."),
        ], 3),
    SIT("t11l5-d2", "Mensagens no grupo",
        "Quinta-feira, 5 de outubro, à noite. A turma conversa no grupo de mensagens sobre o lançamento de amanhã.",
        [
            L("t11l5-d2-1", "emma", "Hey everybody! Bia's launch is tomorrow. Who's going?", "Oi, gente! O lançamento da Bia é amanhã. Quem vai?"),
            L("t11l5-d2-2", "rafa", "Me! I'm leaving work early.", "Eu! Vou sair mais cedo do trabalho."),
            L("t11l5-d2-3", "linda", "Dear all, I will be there at six o'clock. Best regards, Linda.", "Prezados, estarei lá às seis horas. Atenciosamente, Linda."),
            L("t11l5-d2-4", "sam", "Linda, this is a chat, not an email! Ha!", "Linda, isto é um chat, não um e-mail! Rá!"),
            L("t11l5-d2-5", "linda", "I know, but I like to be polite. What's that little yellow face?", "Eu sei, mas gosto de ser educada. O que é essa carinha amarela?", note="*Yellow* = amarelo."),
            L("t11l5-d2-6", "emma", "It's an emoji. It means you're happy.", "É um emoji. Quer dizer que você está feliz."),
            L("t11l5-d2-7", "tom", "Thanks, everybody! See you tomorrow. Bia is a bit nervous, so bring lots of energy!", "Valeu, pessoal! Até amanhã. A Bia está meio nervosa, então tragam muita energia!"),
        ], 3),
]

VOCAB = [
    V("v3-informal", "informal", "informal", "adjetivo", "ɪnˈfɔːrməl", "t11l5-s9", note="*Formal* você conheceu no T3."),
    V("v3-abbreviation", "abbreviation", "abreviação, sigla", "substantivo", "əˌbriːviˈeɪʃən", "t11l5-s10"),
    V("v3-asap", "ASAP", "o quanto antes (as soon as possible)", "expressão", "ˌeɪ es eɪ ˈpiː", "t11l5-s8", note="Lê-se letra por letra ou \"ÊI-sap\". Só em mensagens informais."),
    V("v3-regards", "regards", "cumprimentos (no fim de um e-mail)", "substantivo", "rɪˈɡɑːrdz", "t11l5-s5", note="*Best regards* / *Kind regards* = Atenciosamente."),
    V("v3-emoji", "emoji", "emoji", "substantivo", "ɪˈmoʊdʒi", "t11l5-s11"),
    V("v3-greeting", "greeting", "saudação, cumprimento", "substantivo", "ˈɡriːtɪŋ", "t11l5-s12"),
    V("v3-inconvenience", "inconvenience", "transtorno, incômodo", "substantivo", "ˌɪnkənˈviːniəns", "t11l5-s3"),
    V("v3-tone", "tone", "tom (de voz, de um texto)", "substantivo", "toʊn", "t11l5-s13"),
    V("v3-typo", "typo", "erro de digitação", "substantivo", "ˈtaɪpoʊ", "t11l5-s14"),
    V("v3-yellow", "yellow", "amarelo", "adjetivo", "ˈjeloʊ", "t11l5-s11"),
]

GRAMMAR = [
    G("g-registro", "Registro: formal × informal", 10, [
        T("O mesmo recado muda conforme **para quem** você escreve. No e-mail formal (cliente, chefe, empresa): frases completas, sem abreviações, sem emoji, com *could you please…*. Na mensagem informal (amigos): frases curtas, *hey*, contrações e emoji."),
        TB(["Função", "Formal (e-mail)", "Informal (mensagem)"],
           [["abrir", "Dear Mr. Clark,", "Hey! / Hi!"], ["agradecer", "Thank you for your email.", "Thanks!"],
            ["dizer o motivo", "I am writing to ask about…", "Quick question:"], ["pedir", "Could you please send me…?", "Can you send it ASAP?"],
            ["pedir desculpas", "We apologize for the inconvenience.", "Sorry!"], ["anexar", "Please find the file attached.", "Here's the file."],
            ["fechar", "I look forward to hearing from you. Best regards,", "See you later!"]]),
        EX("t11l5-s1"), EX("t11l5-s2"), EX("t11l5-s3"), EX("t11l5-s6"), EX("t11l5-s7"),
        WARN("✗ *Hey Mr. Clark! Send me the file ASAP.* (para um cliente) → ✓ *Dear Mr. Clark, could you please send me the file?*\n\n"
             "✗ *Dear Rafa, I am writing to ask if you are free tonight.* (para um amigo) → ✓ *Hey! Are you free tonight?*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-mensagens", "E-mail, chat e abreviações", 4, [
        T("Abreviações comuns em mensagens informais: **ASAP** (o quanto antes), **BTW** (*by the way*), **LOL** (rindo), **FYI** (para a sua informação). Em e-mail formal, escreva por extenso."),
        EX("t11l5-s8"), EX("t11l5-s10"), EX("t11l5-s13"), EX("t11l5-s14"),
        TIP("Releia antes de enviar: confira o *tone* (tom) e os *typos*. No trabalho, um e-mail curto e educado vale mais que um longo."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Como começar um e-mail para um cliente?", "Escolha a opção formal.", ["Dear Mr. Clark,", "Hey Mr. Clark!", "Hi buddy!"], 0, "Formal: *Dear* + nome."),
    MC("e2", "grammar", "Qual pedido é formal?", "Escolha a opção certa.",
       ["Could you please send me the file?", "Send me the file ASAP!", "File pls!"], 0, "*Could you please…?*"),
    MC("e3", "grammar", "Como terminar um e-mail formal?", "Escolha a opção certa.",
       ["Best regards,", "See ya!", "Bye!!!"], 0, "*Best regards* = Atenciosamente."),
    FB("e4", "grammar", "Complete: \"Pedimos desculpas pelo transtorno.\"", "We apologize for the [[1]].", [["inconvenience"]], "*Inconvenience* = transtorno."),
    MC("e5", "grammar", "Qual mensagem é informal?", "Escolha a opção certa.",
       ["Hey! Are you free tonight?", "I am writing to ask if you are available.", "Please find the file attached."], 0, "Informal: *Hey!* e frase curta."),
    MC("e6", "vocabulary", "O que significa *ASAP*?", "Can you send it ASAP?", ["o quanto antes", "por favor", "amanhã"], 0, "*As soon as possible*."),
    MC("e7", "vocabulary", "O que é *a typo*?", "There's a typo in the first line.", ["um erro de digitação", "um anexo", "uma saudação"], 0, "*Typo* = erro de digitação."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Start with a ___ like \"Dear\".", ["greeting", "regards", "tone"], 0, "*Greeting* = saudação."),
    ORD("e9", "Monte a frase: \"Segue o arquivo em anexo.\"", sentence="t11l5-s4", distractors=["attach"]),
    LS("e10", "Qual frase você ouviu?", "t11l5-s15", "choose_text",
       ["I look forward to meeting you.", "I look forward to hearing from you.", "I'm looking at you."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t11l5-s9", "choose_translation",
       ["Esta mensagem está informal demais para um cliente.", "Esta mensagem está formal demais para um amigo.", "O cliente mandou uma mensagem."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t11l5-s16", "dictation", accept=["Could you please call me back?"], use=P),
]

LESSON = lesson(
    "intermediario-t11-l5", TOPIC, "Mensagens formais e informais",
    "Registro formal e informal em e-mails e mensagens: como abrir, pedir, pedir desculpas e fechar, abreviações e o vocabulário de e-mail e chat.",
    ["Escrever um e-mail formal curto", "Escrever uma mensagem informal",
     "Trocar o registro conforme o destinatário", "Entender abreviações comuns"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
