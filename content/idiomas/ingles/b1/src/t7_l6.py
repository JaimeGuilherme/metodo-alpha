from alpha import *

TOPIC = "intermediario-t7"
LEX = []

SPEECH = [
    ("t7l6-d1-1", "Good evening, everybody. My name is Tom, and I'm Linda's neighbor and friend.",
     "Boa noite a todos. Meu nome é Tom, e eu sou vizinho e amigo da Linda.", None),
    ("t7l6-d1-2", "When I moved to Chicago, Linda was the first person who helped me.",
     "Quando eu me mudei para Chicago, a Linda foi a primeira pessoa que me ajudou.", None),
    ("t7l6-d1-3", "She has taught at this school for thirty years, and her students love her.",
     "Ela ensina nesta escola há trinta anos, e os alunos a adoram.", None),
    ("t7l6-d1-4", "Yesterday, a former student called me. He said Linda had changed his life.",
     "Ontem, um ex-aluno me ligou. Ele disse que a Linda tinha mudado a vida dele.", None),
    ("t7l6-d1-5", "He told me she always asked her students what they wanted to be, and she listened to the answers.",
     "Ele me contou que ela sempre perguntava aos alunos o que eles queriam ser, e escutava as respostas.", None),
    ("t7l6-d1-6", "Linda, we're all very grateful. Your retirement is well deserved.",
     "Linda, somos todos muito gratos. A sua aposentadoria é muito merecida.", None),
    ("t7l6-d1-7", "Now you can finish your book, and we can't wait to read it.",
     "Agora você pode terminar o seu livro, e a gente mal pode esperar para ler.", None),
    ("t7l6-d1-8", "Please, everybody: to Linda!", "Por favor, todos: à Linda!", None),
]
PASSAGE_SPEECH = " ".join(t for _, t, _, _ in SPEECH)

SENTENCES = [
    S("t7l6-s1", "Tom gave a beautiful speech.", "O Tom fez um discurso lindo."),
    S("t7l6-s2", "Linda's retirement party was on Friday.", "A festa de aposentadoria da Linda foi na sexta."),
    S("t7l6-s3", "The principal said Linda had taught there for thirty years.", "A diretora disse que a Linda tinha ensinado lá por trinta anos."),
    S("t7l6-s4", "A former student came to the party.", "Um ex-aluno veio à festa."),
    S("t7l6-s5", "I'm very grateful for your help.", "Sou muito grato pela sua ajuda."),
    S("t7l6-s6", "Sam turned twenty-four on Thursday.", "O Sam fez vinte e quatro anos na quinta."),
]

SITUATIONS = [
    SIT("t7l6-d1", "O discurso do Tom",
        "Sexta-feira, 9 de junho. Festa de aposentadoria da Linda na escola. O Tom faz um discurso. Ouça.",
        [L(i, "tom", t, tr, tts=tts) for i, t, tr, tts in SPEECH], 4),
    SIT("t7l6-d2", "O que todo mundo disse",
        "Sábado, 10 de junho. O Rafa estava doente e perdeu a festa. No café, a turma conta tudo para ele.",
        [
            L("t7l6-d2-1", "rafa", "I'm so sorry I missed the party. How was it?", "Que pena que eu perdi a festa. Como foi?"),
            L("t7l6-d2-2", "bia", "Beautiful! Tom gave a speech. He said Linda was the first person who had helped him in Chicago.", "Linda! O Tom fez um discurso. Ele disse que a Linda tinha sido a primeira pessoa que o ajudou em Chicago."),
            L("t7l6-d2-3", "emma", "And the principal said Linda had taught there for thirty years.", "E a diretora disse que a Linda tinha ensinado lá por trinta anos."),
            L("t7l6-d2-4", "sam", "A former student was there too. He told everybody that Linda had changed his life.", "Um ex-aluno também estava lá. Ele contou para todo mundo que a Linda tinha mudado a vida dele."),
            L("t7l6-d2-5", "rafa", "Wow. What did Linda say?", "Nossa. E o que a Linda disse?"),
            L("t7l6-d2-6", "bia", "She said she would miss her students, but she was ready for a new chapter.", "Ela disse que ia sentir falta dos alunos, mas que estava pronta para um novo capítulo."),
            L("t7l6-d2-7", "emma", "Then she asked us if we wanted to help with her book!", "Aí ela perguntou se a gente queria ajudar com o livro dela!"),
            L("t7l6-d2-8", "rafa", "Really? What did she ask us to do?", "Sério? O que ela pediu para a gente fazer?"),
            L("t7l6-d2-9", "tom", "She asked us to read the chapters and give her our opinion.", "Ela pediu para a gente ler os capítulos e dar a nossa opinião."),
            L("t7l6-d2-10", "rafa", "And Sam, happy birthday! You turned twenty-four on Thursday!", "E, Sam, feliz aniversário! Você fez vinte e quatro na quinta!"),
            L("t7l6-d2-11", "sam", "Thanks! Linda told me I was her favorite young friend… after her son.", "Valeu! A Linda me disse que eu era o amigo jovem preferido dela… depois do filho."),
            L("t7l6-d2-12", "bia", "She told me I was her favorite neighbor. I think she says that to everybody!", "Ela me disse que eu era a vizinha preferida dela. Acho que ela fala isso para todo mundo!"),
        ], 4),
]

VOCAB = [
    V("v3-speech", "speech", "discurso", "substantivo", "spiːtʃ", "t7l6-s1", note="*Give a speech* = fazer um discurso (não ✗ *make a speech* no inglês americano do dia a dia; os dois existem)."),
    V("v3-retirement", "retirement", "aposentadoria", "substantivo", "rɪˈtaɪɚmənt", "t7l6-s2", note="Verbo: *retire* (T7-l1)."),
    V("v3-principal", "principal", "diretor(a) de escola", "substantivo", "ˈprɪnsəpəl", "t7l6-s3", note="Nos EUA, *the principal* é quem dirige a escola."),
    V("v3-former", "former", "ex-, antigo", "adjetivo", "ˈfɔːrmɚ", "t7l6-s4", note="*A former student* = um ex-aluno. *My former boss* = o meu ex-chefe."),
    V("v3-grateful", "grateful", "grato", "adjetivo", "ˈɡreɪtfəl", "t7l6-s5", note="*Grateful for something*."),
]

GRAMMAR = [
    G("g-revisao-t7", "Revisão: o discurso indireto", 7, [
        T("O Tópico mostrou como contar **o que as pessoas disseram, perguntaram e pediram**. Na festa da Linda, todas as formas aparecem:"),
        TB(["Forma", "Estrutura", "Exemplo do Tópico"],
           [["afirmação", "said / told someone + recuo", "She said she would miss her students."],
            ["perfect e passado", "had + particípio", "He said Linda had changed his life."],
            ["pergunta sim/não", "asked if / whether", "She asked us if we wanted to help."],
            ["pergunta com wh-", "asked + wh- + sujeito + verbo", "She always asked her students what they wanted to be."],
            ["ordem ou pedido", "told / asked someone (not) to", "She asked us to read the chapters."]]),
        EX("t7l6-s3"), EX("t7l6-s1"), EX("t7l6-s6"),
        WARN("✗ *She said us she was ready.* → ✓ *She told us she was ready.*\n\n✗ *She asked us what did we want.* → ✓ *She asked us what we wanted.*\n\n"
             "✗ *She asked us read the chapters.* → ✓ *She asked us to read the chapters.*"),
        CULT("Nos EUA, a aposentadoria de professores costuma ser celebrada na escola, no fim do ano letivo (junho), com discursos de colegas, da direção e de ex-alunos. É comum dar um livro de recados assinado pelos alunos."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o discurso do Tom e responda.", "How long has Linda taught at the school?",
       ["For thirty years.", "For ten years.", "Since last year."], 0, passage=PASSAGE_SPEECH, expl="*She has taught at this school for thirty years.*"),
    MC("e2", "reading", "Leia o discurso do Tom e responda.", "What did the former student say?",
       ["That Linda had changed his life.", "That Linda was his neighbor.", "That he wanted to be a teacher."], 0, passage=PASSAGE_SPEECH,
       expl="*He said Linda had changed his life.*"),
    MC("e3", "reading", "Leia o discurso do Tom e responda.", "What can Linda do now?",
       ["Finish her book.", "Move to Brooklyn.", "Teach at a new school."], 0, passage=PASSAGE_SPEECH, expl="*Now you can finish your book.*"),
    MC("e4", "grammar", "A Linda disse: \"I will miss my students.\" Complete.", "She said she ___ her students.", ["would miss", "will miss", "misses"], 0, "*Will* vira *would*."),
    MC("e5", "grammar", "A Linda perguntou: \"Do you want to help?\" Complete.", "She asked us ___ we wanted to help.", ["if", "that", "to"], 0, "Pergunta sim/não: *if*."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["She asked us to read the chapters.", "She asked us read the chapters.", "She said us to read the chapters."], 0, "*asked* + pessoa + *to*."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Tom gave a beautiful ___.", ["speech", "principal", "retirement"], 0, "*Give a speech* = fazer um discurso."),
    FB("e8", "vocabulary", "Complete: \"Um ex-aluno veio à festa.\"", "A [[1]] student came to the party.", [["former"]], "*Former* = ex-."),
    ORD("e9", "Monte a frase: \"A diretora disse que a Linda tinha ensinado lá por trinta anos.\"", sentence="t7l6-s3", distractors=["has"]),
    LS("e10", "Qual frase você ouviu?", "t7l6-s5", "choose_text",
       ["I'm very grateful for your help.", "I'm very happy with your help.", "I was very grateful for your help."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l6-s6", "choose_translation",
       ["O Sam fez vinte e quatro anos na quinta.", "O Sam vai fazer vinte e quatro anos na quinta.", "O Sam tem vinte e cinco anos."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l6-s2", "dictation", accept=["Linda's retirement party was on Friday."], use=P),
]

LESSON = lesson(
    "intermediario-t7-l6", TOPIC, "Integração: a aposentadoria da Linda",
    "Revisão do Tópico com o discurso do Tom na festa de aposentadoria da Linda e a conversa do dia seguinte, em que todos contam o que cada um disse, perguntou e pediu.",
    ["Entender um discurso de homenagem", "Revisar say, tell e ask no discurso indireto",
     "Acompanhar uma conversa longa com os seis personagens", "Falar de despedidas, escola e aposentadoria"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
