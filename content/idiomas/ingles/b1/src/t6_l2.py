from alpha import *

TOPIC = "intermediario-t6"
LEX = []

SENTENCES = [
    S("t6l2-s1", "If I were you, I'd talk to your manager.", "Se eu fosse você, eu falaria com a sua gerente.", highlight=["If I were you", "I'd talk"]),
    S("t6l2-s2", "If I were you, I wouldn't worry so much.", "Se eu fosse você, não me preocuparia tanto.", highlight=["wouldn't worry"]),
    S("t6l2-s3", "If I were you, I'd apologize to him.", "Se eu fosse você, eu pediria desculpas a ele.", highlight=["apologize"]),
    S("t6l2-s4", "Can I ask you for some advice?", "Posso te pedir um conselho?", highlight=["advice"]),
    S("t6l2-s5", "She gave me some good advice.", "Ela me deu um bom conselho."),
    S("t6l2-s6", "I've been really stressed at work lately.", "Eu ando muito estressado no trabalho."),
    S("t6l2-s7", "We had an argument about money.", "A gente teve uma discussão por causa de dinheiro."),
    S("t6l2-s8", "He's upset because nobody called him.", "Ele está chateado porque ninguém ligou para ele."),
    S("t6l2-s9", "Don't ignore the problem. Talk to her.", "Não ignore o problema. Fale com ela."),
    S("t6l2-s10", "There's always a solution.", "Sempre há uma solução."),
    S("t6l2-s11", "We need to solve this problem together.", "Precisamos resolver este problema juntos."),
    S("t6l2-s12", "My neighbor always complains about the noise.", "O meu vizinho sempre reclama do barulho."),
    S("t6l2-s13", "I'm confused. I don't know what to do.", "Estou confuso. Não sei o que fazer."),
    S("t6l2-s14", "Are you jealous of your cousin?", "Você está com ciúme do seu primo?"),
    S("t6l2-s15", "If I were in your place, I'd ask for help.", "Se eu estivesse no seu lugar, eu pediria ajuda."),
    S("t6l2-s16", "What would you do if you were me?", "O que você faria se fosse eu?"),
]

SITUATIONS = [
    SIT("t6l2-d1", "Um conselho do Tom",
        "Terça-feira, 18 de abril. O Rafa está no emprego novo há duas semanas e encontra o Tom para um café depois do trabalho.",
        [
            L("t6l2-d1-1", "rafa", "Tom, can I ask you for some advice?", "Tom, posso te pedir um conselho?"),
            L("t6l2-d1-2", "tom", "Of course. What's wrong?", "Claro. O que houve?"),
            L("t6l2-d1-3", "rafa", "I've been really stressed at work lately. I have too many projects.", "Eu ando muito estressado no trabalho. Tenho projetos demais."),
            L("t6l2-d1-4", "tom", "Does Ms. Reed know?", "A Ms. Reed sabe?"),
            L("t6l2-d1-5", "rafa", "No. I don't want her to think I can't do my job.", "Não. Eu não quero que ela ache que eu não dou conta do trabalho."),
            L("t6l2-d1-6", "tom", "If I were you, I'd talk to her. Managers like honest people.", "Se eu fosse você, eu falaria com ela. Gerentes gostam de gente honesta."),
            L("t6l2-d1-7", "rafa", "What would you say if you were me?", "O que você diria se fosse eu?"),
            L("t6l2-d1-8", "tom", "I'd say: \"I want to do a good job. Which project is the most important?\"", "Eu diria: \"Quero fazer um bom trabalho. Qual projeto é o mais importante?\""),
            L("t6l2-d1-9", "rafa", "That sounds good. Thanks, Tom. I feel better already.", "Parece bom. Obrigado, Tom. Já me sinto melhor."),
            L("t6l2-d1-10", "tom", "And if I were you, I wouldn't worry so much. You're doing great.", "E se eu fosse você, não me preocuparia tanto. Você está indo muito bem."),
        ], 3),
    SIT("t6l2-d2", "A discussão com o primo",
        "Quinta-feira, 20 de abril. O Sam passa na casa da Linda para ajudar com o livro, mas está chateado.",
        [
            L("t6l2-d2-1", "linda", "You're very quiet today, Sam. Are you upset?", "Você está muito quieto hoje, Sam. Está chateado?"),
            L("t6l2-d2-2", "sam", "A little. I had an argument with my cousin about the food truck.", "Um pouco. Tive uma discussão com o meu primo por causa do food truck."),
            L("t6l2-d2-3", "linda", "What happened?", "O que aconteceu?"),
            L("t6l2-d2-4", "sam", "He wants to drive it too. I said no, and I was a bit rude.", "Ele quer dirigir também. Eu disse que não e fui um pouco grosso."),
            L("t6l2-d2-5", "linda", "Well, if I were you, I'd apologize to him.", "Bom, se eu fosse você, eu pediria desculpas a ele."),
            L("t6l2-d2-6", "sam", "But the truck was my idea!", "Mas o caminhão foi ideia minha!"),
            L("t6l2-d2-7", "linda", "I know, dear. But don't ignore the problem. There's always a solution.", "Eu sei, querido. Mas não ignore o problema. Sempre há uma solução."),
            L("t6l2-d2-8", "sam", "Maybe he could drive it on weekends.", "Talvez ele pudesse dirigir nos fins de semana."),
            L("t6l2-d2-9", "linda", "See? You can solve it together.", "Viu? Vocês podem resolver juntos."),
        ], 3),
]

VOCAB = [
    V("v3-advice", "advice", "conselho(s)", "substantivo", "ədˈvaɪs", "t6l2-s4",
      note="Incontável: *some advice*, *a piece of advice*. ✗ *an advice*, ✗ *advices*. O verbo é *advise* (com som de z)."),
    V("v3-stressed", "stressed", "estressado", "adjetivo", "strest", "t6l2-s6"),
    V("v3-argument", "argument", "discussão, briga (de palavras)", "substantivo", "ˈɑːrɡjəmənt", "t6l2-s7", note="Falso amigo: argumento de debate também é *argument*, mas no dia a dia é discussão."),
    V("v3-apologize", "apologize", "pedir desculpas", "verbo", "əˈpɑːlədʒaɪz", "t6l2-s3", note="*Apologize to someone for something*."),
    V("v3-upset", "upset", "chateado", "adjetivo", "ʌpˈset", "t6l2-s8"),
    V("v3-ignore", "ignore", "ignorar, não dar atenção", "verbo", "ɪɡˈnɔːr", "t6l2-s9", note="Falso amigo: não é \"não saber\"; é fingir que não vê."),
    V("v3-solution", "solution", "solução", "substantivo", "səˈluːʃən", "t6l2-s10"),
    V("v3-solve", "solve", "resolver (um problema)", "verbo", "sɑːlv", "t6l2-s11"),
    V("v3-complain", "complain", "reclamar", "verbo", "kəmˈpleɪn", "t6l2-s12", note="*Complain about something*."),
    V("v3-confused", "confused", "confuso", "adjetivo", "kənˈfjuːzd", "t6l2-s13"),
    V("v3-jealous", "jealous", "com ciúme; com inveja", "adjetivo", "ˈdʒeləs", "t6l2-s14", note="*Jealous of someone*. Pronúncia: \"DJÉ-los\"."),
    V("v3-worry", "worry", "preocupar-se", "verbo", "ˈwɝːi", "t6l2-s2", note="*Worry about something*. *Don't worry!* = Não se preocupe!"),
]

GRAMMAR = [
    G("g-if-i-were-you", "If I were you: dando conselhos", 7, [
        T("Um jeito muito comum de dar conselho em inglês é se imaginar no lugar da pessoa: ***If I were you, I'd…*** (Se eu fosse você, eu…).\n\n"
          "É o 2º condicional da lição anterior, com uma particularidade: com o verbo *be*, usa-se **were** para todas as pessoas: *If I were*, *if he were*, *if she were*."),
        PAT("Estrutura", "If I were you,", "I'd / I wouldn't", "<verbo>"),
        TB(["Conselho", "Sentido"],
           [["If I were you, I'd talk to your manager.", "fale com a sua gerente"],
            ["If I were you, I wouldn't worry so much.", "não se preocupe tanto"],
            ["If I were in your place, I'd ask for help.", "peça ajuda"]]),
        EX("t6l2-s1"), EX("t6l2-s2"), EX("t6l2-s3"), EX("t6l2-s15"),
        TIP("No inglês do dia a dia, muita gente diz *If I was you*. É coloquial e aparece em conversas e músicas; na prova e na escrita, prefira *If I were you*."),
        WARN("✗ *If I would be you, I'd talk to her.* → ✓ *If I were you, I'd talk to her.*\n\n✗ *She gave me an advice.* → ✓ *She gave me some advice.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-pedir-conselho", "Pedindo conselho", 5, [
        T("Para pedir ajuda:\n\n- *Can I ask you for some advice?*\n- *What would you do if you were me?*\n- *What should I do?*\n\n"
          "Para descrever o problema, o vocabulário da lição: *I'm stressed / upset / confused*, *We had an argument*, *He always complains*."),
        EX("t6l2-s4"), EX("t6l2-s16"), EX("t6l2-s7"), EX("t6l2-s13"),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete o conselho.", "If I ___ you, I'd talk to your manager.", ["were", "would be", "am"], 0, "*If I were you* (sempre *were*)."),
    MC("e2", "grammar", "Complete o conselho.", "If I were you, I ___ worry so much.", ["wouldn't", "won't", "didn't"], 0, "Conselho negativo: *I wouldn't*."),
    FB("e3", "grammar", "Complete: \"Se eu fosse você, eu pediria desculpas a ele.\"", "If I were you, I'd [[1]] to him.", [["apologize"]], "Pedir desculpas: *apologize*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["She gave me some good advice.", "She gave me a good advice.", "She gave me some good advices."], 0, "*Advice* é incontável."),
    MC("e5", "grammar", "Complete a pergunta.", "What would you do if you ___ me?", ["were", "are", "will be"], 0, "Situação imaginária: *were*."),
    MC("e6", "vocabulary", "Complete com a palavra certa.", "We had an ___ about money.", ["argument", "advice", "solution"], 0, "*Argument* = discussão."),
    MC("e7", "vocabulary", "O que significa *upset*?", "He's upset because nobody called him.", ["chateado", "confuso", "ocupado"], 0, "*Upset* = chateado."),
    MC("e8", "vocabulary", "O que significa *ignore* nesta frase?", "Don't ignore the problem.", ["finja que não vê", "esqueça", "não saiba"], 0,
       "*Ignore* é não dar atenção, não \"não saber\"."),
    ORD("e9", "Monte a frase: \"Se eu fosse você, eu falaria com a sua gerente.\"", sentence="t6l2-s1", distractors=["was"]),
    LS("e10", "Qual frase você ouviu?", "t6l2-s12", "choose_text",
       ["My neighbor always complains about the noise.", "My neighbor never complains about the noise.", "My neighbor always explains the noise."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l2-s6", "choose_translation",
       ["Eu ando muito estressado no trabalho.", "Eu ando muito cansado em casa.", "Eu estava muito estressado no trabalho ontem."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l2-s10", "dictation", accept=["There's always a solution.", "There is always a solution."], use=P),
]

LESSON = lesson(
    "intermediario-t6-l2", TOPIC, "Se eu fosse você",
    "Dar e pedir conselhos com If I were you, I'd…, o were para todas as pessoas, a nota sobre o coloquial If I was, e o vocabulário de problemas pessoais.",
    ["Dar conselhos com If I were you, I'd…", "Pedir conselho (Can I ask you for some advice?)",
     "Descrever problemas pessoais (stressed, upset, an argument)", "Usar advice como incontável"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
