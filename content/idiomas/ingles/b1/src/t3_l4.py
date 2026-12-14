from alpha import *

TOPIC = "intermediario-t3"
LEX = ["informal"]

SENTENCES = [
    S("t3l4-s1", "I am writing to thank you for the interview.", "Escrevo para agradecer a entrevista.", highlight=["I am writing to"]),
    S("t3l4-s2", "I look forward to hearing from you.", "Aguardo o seu retorno.", literal="Eu espero ansiosamente ouvir de você.", highlight=["look forward to hearing"]),
    S("t3l4-s3", "We're looking forward to seeing you in June.", "A gente está ansioso para ver você em junho.", highlight=["looking forward to seeing"]),
    S("t3l4-s4", "I'm really looking forward to the weekend.", "Eu estou muito ansioso pelo fim de semana."),
    S("t3l4-s5", "Rafa applied for a position at a big company.", "O Rafa se candidatou a uma vaga numa empresa grande.", highlight=["applied for"]),
    S("t3l4-s6", "I have attached my résumé to this email.", "Anexei o meu currículo a este e-mail.", highlight=["attached"]),
    S("t3l4-s7", "I sent my application on Monday.", "Eu enviei a minha candidatura na segunda."),
    S("t3l4-s8", "I have five years of experience on big projects.", "Eu tenho cinco anos de experiência em projetos grandes."),
    S("t3l4-s9", "If you have any questions, please contact me.", "Se tiver alguma dúvida, por favor entre em contato comigo."),
    S("t3l4-s10", "Could you confirm the time of the meeting, please?", "Você poderia confirmar o horário da reunião, por favor?"),
    S("t3l4-s11", "I usually end my emails with Best regards.", "Eu costumo terminar os meus e-mails com Best regards."),
    S("t3l4-s12", "Dear Ms. Reed, thank you for your email.", "Prezada Sra. Reed, obrigado pelo seu e-mail."),
    S("t3l4-s13", "Is this email formal or informal?", "Este e-mail é formal ou informal?"),
    S("t3l4-s14", "I am available for a call on Thursday.", "Estou disponível para uma ligação na quinta."),
    S("t3l4-s15", "I'm sorry for the delay in my reply.", "Peço desculpas pela demora na resposta."),
    S("t3l4-s16", "Formal emails often end with Sincerely.", "E-mails formais costumam terminar com Sincerely."),
]

SITUATIONS = [
    SIT("t3l4-d1", "Um e-mail de agradecimento",
        "Quarta-feira, 8 de março, à noite. Depois da segunda entrevista, o Rafa quer mandar um e-mail para a gerente, a Sra. Reed. A Bia ajuda.",
        [
            L("t3l4-d1-1", "rafa", "Bia, can you help me? I want to send Ms. Reed a short email to say thank you.",
              "Bia, você me ajuda? Eu quero mandar um e-mail curto para a Sra. Reed para agradecer."),
            L("t3l4-d1-2", "bia", "Good idea. In the US, people often do that after an interview.", "Boa ideia. Nos EUA, as pessoas fazem muito isso depois de uma entrevista."),
            L("t3l4-d1-3", "rafa", "How do I start? \"Hi, Ms. Reed\"?", "Como eu começo? \"Oi, Sra. Reed\"?"),
            L("t3l4-d1-4", "bia", "No, it's a formal email. Start with \"Dear Ms. Reed\".", "Não, é um e-mail formal. Comece com \"Dear Ms. Reed\"."),
            L("t3l4-d1-5", "rafa", "OK. \"Dear Ms. Reed, I'm writing to say thanks…\"", "Tá. \"Prezada Sra. Reed, estou escrevendo para dizer valeu…\""),
            L("t3l4-d1-6", "bia", "Better: \"I am writing to thank you for the interview.\" It's more formal.", "Melhor: \"Escrevo para agradecer a entrevista.\" É mais formal."),
            L("t3l4-d1-7", "rafa", "And at the end? \"See you soon\"?", "E no final? \"Até logo\"?"),
            L("t3l4-d1-8", "bia", "No! \"I look forward to hearing from you.\"", "Não! \"Aguardo o seu retorno.\""),
            L("t3l4-d1-9", "rafa", "And then \"Big hug, Rafa\"?", "E aí \"Grande abraço, Rafa\"?"),
            L("t3l4-d1-10", "bia", "Rafa! \"Best regards, Rafael Costa.\"", "Rafa! \"Atenciosamente, Rafael Costa.\""),
            L("t3l4-d1-11", "rafa", "OK, OK. Sent! Now I'm looking forward to her answer.", "Tá bom, tá bom. Enviado! Agora estou ansioso pela resposta dela."),
        ], 3),
    SIT("t3l4-d2", "Confirmando a reunião",
        "Quinta-feira, 9 de março. A Bia aceitou liderar o projeto novo e escreve para o cliente. A Emma lê por cima do ombro dela.",
        [
            L("t3l4-d2-1", "emma", "What are you writing?", "O que você está escrevendo?"),
            L("t3l4-d2-2", "bia", "An email to the client. I need to confirm our meeting on Monday.", "Um e-mail para o cliente. Eu preciso confirmar a nossa reunião de segunda."),
            L("t3l4-d2-3", "emma", "Is it formal?", "É formal?"),
            L("t3l4-d2-4", "bia", "Yes. \"Dear Mr. Clark, I am writing to confirm our meeting on Monday, March 13, at 10 a.m.\"",
              "Sim. \"Prezado Sr. Clark, escrevo para confirmar a nossa reunião na segunda-feira, 13 de março, às 10h.\"",
              tts="Yes. Dear Mister Clark, I am writing to confirm our meeting on Monday, March thirteenth, at ten a.m."),
            L("t3l4-d2-5", "emma", "Good. And don't forget: \"I look forward to seeing you.\"", "Bom. E não esqueça: \"Aguardo o nosso encontro.\""),
            L("t3l4-d2-6", "bia", "Done! And I have attached the first pages of the app.", "Pronto! E eu anexei as primeiras telas do app."),
            L("t3l4-d2-7", "emma", "So, you said yes to Tom. Are you nervous?", "Então você disse sim para o Tom. Está nervosa?"),
            L("t3l4-d2-8", "bia", "A little. But I'm really looking forward to this project.", "Um pouco. Mas eu estou muito animada com este projeto."),
            L("t3l4-d2-9", "emma", "Me too. We're a great team!", "Eu também. A gente forma uma ótima equipe!"),
        ], 3),
]

VOCAB = [
    V("v3-look-forward-to", "look forward to", "aguardar com expectativa, estar ansioso por", "phrasal verb", "ˌlʊk ˈfɔːrwɚd tə", "t3l4-s3",
      note="O *to* é preposição: depois vem substantivo ou verbo com **-ing** (*look forward to seeing you*). No e-mail formal: *I look forward to hearing from you.*",
      tags=["phrasal-verb"]),
    V("v3-apply", "apply (for)", "candidatar-se (a)", "verbo", "əˈplaɪ", "t3l4-s5", note="*Apply for a job / a position*. Passado: *applied*."),
    V("v3-position", "position", "vaga, cargo", "substantivo", "pəˈzɪʃən", "t3l4-s5", note="Mais formal que *job*: *the position of senior designer*."),
    V("v3-application", "application", "candidatura, inscrição", "substantivo", "ˌæplɪˈkeɪʃən", "t3l4-s7",
      note="*App* (A2) vem de *application* (programa). No contexto de vaga, é a candidatura."),
    V("v3-attach", "attach", "anexar", "verbo", "əˈtætʃ", "t3l4-s6", note="*I have attached…* = Segue em anexo… *An attachment* = um anexo."),
    V("v3-experience", "experience", "experiência", "substantivo", "ɪkˈspɪriəns", "t3l4-s8",
      note="No trabalho, é incontável: *five years of experience*. Uma vivência marcante é contável: *an amazing experience*."),
    V("v3-contact", "contact", "entrar em contato com", "verbo", "ˈkɑːntækt", "t3l4-s9", note="Sem preposição: *contact me* (✗ *contact with me*)."),
    V("v3-confirm", "confirm", "confirmar", "verbo", "kənˈfɝːm", "t3l4-s10"),
    V("v3-best-regards", "Best regards", "Atenciosamente, Abraços (fecho de e-mail)", "expressão", "ˌbest rɪˈɡɑːrdz", "t3l4-s11",
      note="O fecho mais comum em e-mails de trabalho. Mais formal: *Sincerely*. Informal: *Best* ou *Thanks*."),
    V("v3-sincerely", "Sincerely", "Atenciosamente (fecho formal)", "advérbio", "sɪnˈsɪrli", "t3l4-s16",
      note="Nos EUA, *Sincerely* fecha cartas e e-mails formais, sempre seguido de vírgula e do nome completo."),
    V("v3-formal", "formal", "formal", "adjetivo", "ˈfɔːrməl", "t3l4-s13", note="O contrário é *informal*."),
]

GRAMMAR = [
    G("g-email-formal", "O e-mail formal", 7, [
        T("Um e-mail formal (para uma empresa, um cliente ou alguém que você não conhece) segue um roteiro fixo. "
          "Nada de contrações (*I'm*, *don't*): use **I am**, **do not**."),
        TB(["Parte", "Formal", "Informal"],
           [["abertura", "Dear Ms. Reed, / Dear Mr. Clark,", "Hi Emma, / Hey Sam,"],
            ["motivo", "I am writing to thank you for… / to confirm…", "Just a quick message to…"],
            ["pedido", "Could you confirm…, please?", "Can you…?"],
            ["fechamento", "I look forward to hearing from you.", "See you soon! / Talk soon!"],
            ["assinatura", "Sincerely, / Best regards, + nome completo", "Thanks, / Love, + primeiro nome"]]),
        EX("t3l4-s1"), EX("t3l4-s12"), EX("t3l4-s9"), EX("t3l4-s15"),
        TIP("*Mr.* (senhor) e *Ms.* (senhora, sem indicar estado civil) vão com o **sobrenome**: *Dear Ms. Reed*, nunca *Dear Ms. Grace*."),
    ], practice=["e1", "e2", "e7"]),
    G("g-look-forward", "Look forward to + -ing", 5, [
        T("Em **look forward to**, o *to* é **preposição**, não parte do infinitivo. Depois dele vem um **substantivo** ou um verbo com **-ing**:\n\n"
          "- *I'm really looking forward to the weekend.* (substantivo)\n"
          "- *We're looking forward to seeing you in June.* (verbo + -ing)\n"
          "- *I look forward to hearing from you.* (fecho formal)"),
        EX("t3l4-s2"), EX("t3l4-s3"), EX("t3l4-s4"),
        WARN("✗ *I look forward to hear from you.* → ✓ *I look forward to hearing from you.*\n\n✗ *We're looking forward to see you.* → ✓ *We're looking forward to seeing you.*"),
    ], practice=["e3", "e4", "e9"]),
    G("g-escrita-email", "Modelo de escrita: e-mail (~100 palavras)", 7, [
        T("Na Parte 1 de Writing do B1 Preliminary, você responde a um e-mail em cerca de **100 palavras**, cobrindo **quatro pontos** indicados na prova. "
          "Modelo: o e-mail que o Rafa mandou depois da entrevista.\n\n"
          "> *Dear Ms. Reed,*\n>\n"
          "> *I am writing to thank you for the interview this morning. I really enjoyed meeting you and your team, and I learned a lot about the company.*\n>\n"
          "> *I am very interested in the position. I have five years of experience on big projects, and I believe I can help your team with the new projects.*\n>\n"
          "> *As you asked, I have attached a copy of my short project. If you have any questions, please contact me at any time.*\n>\n"
          "> *I look forward to hearing from you.*\n>\n"
          "> *Best regards,*\n> *Rafael Costa*"),
        T("**Checklist do seu e-mail:** (1) abertura certa (*Dear* + sobrenome, ou *Hi* + nome, conforme o e-mail recebido); (2) o motivo logo na primeira frase (*I am writing to…*); "
          "(3) os quatro pontos pedidos, um por parágrafo ou frase; (4) fecho e assinatura no mesmo registro; (5) entre 90 e 110 palavras. "
          "O app não corrige a escrita: releia em voz alta e confira o checklist."),
        CULT("Nos EUA, mandar um e-mail curto de agradecimento (*thank-you email*) no mesmo dia da entrevista é quase uma regra. Quem não manda pode parecer desinteressado."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Como começar um e-mail formal para a gerente Grace Reed?", "Escolha a opção certa.",
       ["Dear Ms. Reed,", "Hi Grace!", "Dear Ms. Grace,"], 0, "Formal: *Dear* + *Ms.* + sobrenome."),
    MC("e2", "grammar", "Qual é a frase mais formal para explicar o motivo do e-mail?", "Escolha a opção certa.",
       ["I am writing to confirm our meeting.", "Just a quick message about our meeting.", "Hey, what about our meeting?"], 0,
       "*I am writing to…* abre o e-mail formal."),
    MC("e3", "grammar", "Complete a frase.", "I look forward to ___ from you.", ["hearing", "hear", "heard"], 0, "*Look forward to* + **-ing**."),
    FB("e4", "grammar", "Complete: \"A gente está ansioso para ver você em junho.\"", "We're looking forward to [[1]] you in June.", [["seeing"]],
       "*To* é preposição: *seeing*."),
    MC("e5", "writing", "No Writing Parte 1 do B1 Preliminary, quantas palavras deve ter o e-mail?", "Escolha a opção certa.",
       ["Cerca de 100.", "Cerca de 30.", "Mais de 250."], 0, "A Parte 1 pede cerca de 100 palavras."),
    MC("e6", "reading", "Leia o modelo de e-mail do Rafa. O que ele mandou em anexo?", "As you asked, I have attached a copy of my short project.",
       ["Uma cópia do projeto curto.", "O currículo.", "Uma foto."], 0, "*I have attached a copy of my short project.*"),
    MC("e7", "vocabulary", "Qual fecho é o mais formal?", "Escolha a opção certa.", ["Sincerely,", "Love,", "See you!"], 0,
       "*Sincerely* é o fecho mais formal."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Rafa ___ for a position at a big company.", ["applied", "attached", "confirmed"], 0,
       "*Apply for* = candidatar-se a."),
    ORD("e9", "Monte a frase: \"Aguardo o seu retorno.\"", sentence="t3l4-s2", distractors=["hear"]),
    LS("e10", "Qual frase você ouviu?", "t3l4-s15", "choose_text",
       ["I'm sorry for the delay in my reply.", "I'm sorry for the mistake in my reply.", "I'm sorry for the delay in my report."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l4-s9", "choose_translation",
       ["Se tiver alguma dúvida, por favor entre em contato comigo.", "Se tiver alguma dúvida, pergunte ao seu chefe.", "Por favor, não entre em contato comigo."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l4-s10", "dictation", accept=["Could you confirm the time of the meeting, please?"], use=P),
]

LESSON = lesson(
    "intermediario-t3-l4", TOPIC, "E-mail formal",
    "O roteiro do e-mail formal (Dear…, I am writing to…, I look forward to hearing from you, Best regards), look forward to + -ing e um modelo para o Writing Parte 1.",
    ["Abrir e fechar um e-mail formal", "Explicar o motivo do e-mail com I am writing to…",
     "Usar look forward to com substantivo ou -ing", "Escrever um e-mail de ~100 palavras no formato do B1 Preliminary"],
    26, 45, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
