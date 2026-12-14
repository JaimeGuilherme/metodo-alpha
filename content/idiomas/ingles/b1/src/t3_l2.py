from alpha import *

TOPIC = "intermediario-t3"
LEX = []

SENTENCES = [
    S("t3l2-s1", "Tom wants Bia to lead the new project.", "O Tom quer que a Bia lidere o projeto novo.", highlight=["wants Bia to lead"]),
    S("t3l2-s2", "I want you to come with me.", "Eu quero que você venha comigo.", highlight=["want you to"]),
    S("t3l2-s3", "The client asked us to change the colors.", "O cliente pediu para a gente mudar as cores.", highlight=["asked us to"]),
    S("t3l2-s4", "My boss told me to hand in the report by Friday.", "O meu chefe me mandou entregar o relatório até sexta.", highlight=["told me to"]),
    S("t3l2-s5", "They expect us to finish the app by June.", "Eles esperam que a gente termine o app até junho.", highlight=["expect us to"]),
    S("t3l2-s6", "Rafa's boss made him work late again.", "O chefe do Rafa fez ele trabalhar até tarde de novo.", highlight=["made him work"]),
    S("t3l2-s7", "My parents didn't let me play video games on weekdays.", "Os meus pais não me deixavam jogar videogame durante a semana.", highlight=["let me play"]),
    S("t3l2-s8", "The teacher made us read the text three times.", "A professora fez a gente ler o texto três vezes."),
    S("t3l2-s9", "Please hand in your forms at the front desk.", "Por favor, entreguem os formulários na recepção.", highlight=["hand in"]),
    S("t3l2-s10", "Rafa handed in his report two days early.", "O Rafa entregou o relatório dois dias antes."),
    S("t3l2-s11", "The company allows its employees to work from home on Fridays.", "A empresa permite que os funcionários trabalhem de casa às sextas."),
    S("t3l2-s12", "Can you remind me to call the client?", "Você pode me lembrar de ligar para o cliente?", highlight=["remind me to"]),
    S("t3l2-s13", "Who is responsible for the new app?", "Quem é o responsável pelo app novo?"),
    S("t3l2-s14", "Emma encouraged me to try again.", "A Emma me incentivou a tentar de novo."),
    S("t3l2-s15", "It was a hard decision.", "Foi uma decisão difícil."),
    S("t3l2-s16", "Bia is in charge of the team.", "A Bia está à frente da equipe."),
]

SITUATIONS = [
    SIT("t3l2-d1", "Uma conversa com o Tom",
        "Segunda-feira, 6 de março. O Tom chama a Bia para conversar na sala dele.",
        [
            L("t3l2-d1-1", "tom", "Bia, do you have a minute? I want to talk to you about the app.", "Bia, você tem um minuto? Eu quero falar com você sobre o app."),
            L("t3l2-d1-2", "bia", "Sure. Is there a problem?", "Claro. Tem algum problema?"),
            L("t3l2-d1-3", "tom", "No problem at all! The client wants a bigger app, and I want you to lead the project.",
              "Problema nenhum! O cliente quer um app maior, e eu quero que você lidere o projeto."),
            L("t3l2-d1-4", "bia", "Me? Really?", "Eu? Sério?"),
            L("t3l2-d1-5", "tom", "Yes. You'll be in charge of the team: Emma and two more designers.",
              "Sim. Você vai ficar à frente da equipe: a Emma e mais dois designers."),
            L("t3l2-d1-6", "bia", "That's a lot of work.", "É muito trabalho."),
            L("t3l2-d1-7", "tom", "I know. They expect us to hand in the first part of the app by April 28.", "Eu sei. Eles esperam que a gente entregue a primeira parte do app até 28 de abril.",
              tts="I know. They expect us to hand in the first part of the app by April twenty-eighth."),
            L("t3l2-d1-8", "bia", "Can you let me think about it until tomorrow?", "Você me deixa pensar até amanhã?"),
            L("t3l2-d1-9", "tom", "Of course. Take your time.", "Claro. Pense com calma."),
            L("t3l2-d1-10", "bia", "Thank you, Tom. I won't make you wait long!", "Obrigada, Tom. Não vou te fazer esperar muito!"),
        ], 3),
    SIT("t3l2-d2", "Uma segunda entrevista",
        "Terça-feira, 7 de março, à noite. A Bia chamou o Rafa para jantar no apartamento dela, e ele chega atrasado.",
        [
            L("t3l2-d2-1", "bia", "You're late again! Did your boss make you stay at the office?", "Atrasado de novo! O seu chefe te fez ficar no escritório?"),
            L("t3l2-d2-2", "rafa", "Yes. He asked me to fix a problem at six o'clock!", "Sim. Ele me pediu para resolver um problema às seis horas!"),
            L("t3l2-d2-3", "bia", "That's not OK!", "Isso não está certo!"),
            L("t3l2-d2-4", "rafa", "But guess what? The company from the interview called. They want me to come back for a second interview.",
              "Mas adivinha? A empresa da entrevista ligou. Eles querem que eu volte para uma segunda entrevista."),
            L("t3l2-d2-5", "bia", "No way! When?", "Não acredito! Quando?"),
            L("t3l2-d2-6", "rafa", "Tomorrow at ten. They asked me to hand in a short project before the interview.",
              "Amanhã às dez. Eles me pediram para entregar um projeto curto antes da entrevista."),
            L("t3l2-d2-7", "bia", "And did you finish it?", "E você terminou?"),
            L("t3l2-d2-8", "rafa", "Yes, I handed in the project this morning.", "Sim, eu entreguei o projeto hoje de manhã."),
            L("t3l2-d2-9", "bia", "Great! And I have news too. Tom wants me to lead the new project!", "Ótimo! E eu também tenho novidade. O Tom quer que eu lidere o projeto novo!"),
            L("t3l2-d2-10", "rafa", "That's amazing! Did you say yes?", "Que incrível! Você disse sim?"),
            L("t3l2-d2-11", "bia", "Not yet. It's a big decision.", "Ainda não. É uma decisão grande."),
            L("t3l2-d2-12", "rafa", "Say yes! You're the best designer in that office.", "Diz sim! Você é a melhor designer daquele escritório."),
        ], 3),
]

VOCAB = [
    V("v3-hand-in", "hand in", "entregar (trabalho, documento, formulário)", "phrasal verb", "ˌhænd ˈɪn", "t3l2-s9",
      note="Entregar a quem vai receber, conferir ou corrigir: *hand in the report*, *hand in your homework*. *Hand in your notice* = pedir demissão.",
      tags=["phrasal-verb"]),
    V("v3-expect", "expect", "esperar (que aconteça), contar com", "verbo", "ɪkˈspekt", "t3l2-s5",
      note="*Expect* é esperar que algo aconteça. Esperar alguém chegar é *wait for* (A2). *Expect someone to* + verbo."),
    V("v3-allow", "allow", "permitir", "verbo", "əˈlaʊ", "t3l2-s11", note="*Allow someone to* + verbo. Pronúncia: rima com *how*."),
    V("v3-remind", "remind", "lembrar (alguém de algo)", "verbo", "rɪˈmaɪnd", "t3l2-s12",
      note="*Remind* = fazer **outra pessoa** lembrar: *Remind me to call*. Lembrar sozinho é *remember* (A1)."),
    V("v3-encourage", "encourage", "incentivar, encorajar", "verbo", "ɪnˈkɝːɪdʒ", "t3l2-s14"),
    V("v3-lead", "lead", "liderar, conduzir", "verbo", "liːd", "t3l2-s1", note="Passado: *led*. *Leader* = líder."),
    V("v3-report", "report", "relatório", "substantivo", "rɪˈpɔːrt", "t3l2-s4", note="Também é verbo: *report a problem* = relatar um problema."),
    V("v3-employee", "employee", "funcionário, empregado", "substantivo", "ɪmˈplɔɪiː", "t3l2-s11",
      note="A força está no fim: em-ploy-EE. Quem contrata é o *employer*."),
    V("v3-responsible", "responsible (for)", "responsável (por)", "adjetivo", "rɪˈspɑːnsəbəl", "t3l2-s13", note="Com **for**: *responsible for the app*."),
    V("v3-in-charge", "in charge (of)", "à frente (de), no comando (de)", "expressão", "ɪn ˈtʃɑːrdʒ", "t3l2-s16", note="*Who's in charge here?* = Quem é o responsável aqui?"),
    V("v3-decision", "decision", "decisão", "substantivo", "dɪˈsɪʒən", "t3l2-s15", note="*Make a decision* = tomar uma decisão (com *make*)."),
]

GRAMMAR = [
    G("g-obj-to", "Querer que alguém faça: verbo + objeto + to", 7, [
        T("Em português, dizemos \"quero **que você** venha\". Em inglês, não existe esse *that*: use **verbo + objeto + to + verbo**."),
        PAT("Estrutura", "<sujeito>", "want / ask / tell / expect", "<pessoa>", "to", "<verbo>"),
        TB(["Verbo", "Exemplo", "Tradução"],
           [["want", "I want you to come with me.", "Quero que você venha comigo."],
            ["ask", "The client asked us to change the colors.", "O cliente pediu para a gente mudar as cores."],
            ["tell", "My boss told me to hand in the report.", "O meu chefe me mandou entregar o relatório."],
            ["expect", "They expect us to finish by June.", "Eles esperam que a gente termine até junho."],
            ["remind / allow / encourage", "Can you remind me to call him?", "Você pode me lembrar de ligar para ele?"]]),
        T("O objeto pode ser um nome (*Tom wants Bia to lead…*) ou um pronome **objeto**: *me, you, him, her, us, them*."),
        EX("t3l2-s1"), EX("t3l2-s2"), EX("t3l2-s3"), EX("t3l2-s5"),
        WARN("✗ *I want that you come with me.* → ✓ *I want you to come with me.*\n\n✗ *She wants I help her.* → ✓ *She wants me to help her.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-make-let", "Make e let + objeto + verbo (sem to)", 6, [
        T("Dois verbos fogem da regra e usam o verbo **sem to**:\n\n"
          "- **make** + pessoa + verbo = obrigar, fazer alguém fazer algo: *Rafa's boss made him work late.*\n"
          "- **let** + pessoa + verbo = deixar, permitir: *My parents didn't let me play video games.*\n\n"
          "*Let* não muda no passado (*let, let, let*). Com *allow*, volta o **to**: *They allow us to work from home.*"),
        TB(["Verbo", "Sentido", "Exemplo"],
           [["make + pessoa + verbo", "obrigar, fazer", "The teacher made us repeat the sentence."],
            ["let + pessoa + verbo", "deixar", "Can you let me think about it?"],
            ["allow + pessoa + to + verbo", "permitir", "The company allows its employees to work from home."]]),
        EX("t3l2-s6"), EX("t3l2-s7"), EX("t3l2-s8"), EX("t3l2-s11"),
        WARN("✗ *She made me to wait.* → ✓ *She made me wait.*\n\n✗ *My parents didn't let me to go.* → ✓ *My parents didn't let me go.*"),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I want ___ with me.", ["you to come", "that you come", "you come"], 0, "*Want* + pessoa + *to* + verbo."),
    MC("e2", "grammar", "Complete a frase.", "The client asked ___ the colors.", ["us to change", "that we change", "us change"], 0, "*Ask* + pessoa + *to* + verbo."),
    FB("e3", "grammar", "Complete: \"Eles esperam que a gente termine até junho.\"", "They expect [[1]] to finish by June.", [["us"]],
       "Pronome objeto: *us*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Tom wants Bia to lead the project.", "Tom wants that Bia leads the project.", "Tom wants Bia lead the project."], 0,
       "*Want* + pessoa + *to* + verbo."),
    MC("e5", "grammar", "Complete a frase.", "Rafa's boss made him ___ late again.", ["work", "to work", "working"], 0, "*Make* + pessoa + verbo **sem** *to*."),
    MC("e6", "grammar", "Complete a frase.", "My parents didn't let me ___ video games on weekdays.", ["play", "to play", "playing"], 0,
       "*Let* + pessoa + verbo **sem** *to*."),
    MC("e7", "vocabulary", "O que significa *hand in* nesta frase?", "Please hand in your forms at the front desk.", ["entregar", "preencher", "jogar fora"], 0,
       "*Hand in* = entregar (para quem vai receber ou conferir)."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Can you ___ me to call the client?", ["remind", "remember", "expect"], 0,
       "Fazer **outra pessoa** lembrar: *remind someone to*."),
    ORD("e9", "Monte a frase: \"O chefe do Rafa fez ele trabalhar até tarde de novo.\"", sentence="t3l2-s6", distractors=["to"]),
    LS("e10", "Qual frase você ouviu?", "t3l2-s10", "choose_text",
       ["Rafa handed in his report two days early.", "Rafa handed in his report two days late.", "Rafa hands in his report two days early."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l2-s16", "choose_translation",
       ["A Bia está à frente da equipe.", "A Bia saiu da equipe.", "A Bia está procurando uma equipe."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l2-s15", "dictation", accept=["It was a hard decision."], use=P),
]

LESSON = lesson(
    "intermediario-t3-l2", TOPIC, "Querem que eu…",
    "Pedir e esperar que alguém faça algo (want, ask, tell, expect + objeto + to), make e let sem to, e o phrasal verb hand in.",
    ["Dizer o que você quer, pede e espera que alguém faça", "Usar make e let sem to",
     "Falar de tarefas e responsabilidades no trabalho", "Usar hand in para entregar trabalhos e documentos"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
