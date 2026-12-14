from alpha import *

TOPIC = "intermediario-t7"
LEX = ["spoke"]

SENTENCES = [
    S("t7l3-s1", "She asked me if the truck was ready.", "Ela me perguntou se o caminhão estava pronto.", highlight=["asked me if"]),
    S("t7l3-s2", "He asked whether I spoke Spanish.", "Ele perguntou se eu falava espanhol.", highlight=["asked whether"]),
    S("t7l3-s3", "She asked me where I lived.", "Ela me perguntou onde eu morava.", highlight=["where I lived"]),
    S("t7l3-s4", "The reporter asked when we had opened the restaurant.", "A repórter perguntou quando a gente tinha aberto o restaurante.", highlight=["when we had opened"]),
    S("t7l3-s5", "\"Where do you live?\" she asked.", "\"Onde você mora?\", ela perguntou."),
    S("t7l3-s6", "\"Is the truck ready?\" she asked.", "\"O caminhão está pronto?\", ela perguntou."),
    S("t7l3-s7", "They asked us how often we worked from home.", "Eles perguntaram com que frequência a gente trabalhava de casa."),
    S("t7l3-s8", "The survey asked what we thought about the office.", "A pesquisa perguntava o que a gente achava do escritório."),
    S("t7l3-s9", "Are you satisfied with the food?", "Você está satisfeito com a comida?"),
    S("t7l3-s10", "We need your feedback.", "Precisamos da sua opinião.", literal="Precisamos do seu retorno."),
    S("t7l3-s11", "Some questions were too personal.", "Algumas perguntas eram pessoais demais."),
    S("t7l3-s12", "My salary is private.", "O meu salário é coisa particular.", literal="O meu salário é privado."),
    S("t7l3-s13", "The interviewer was very friendly.", "A entrevistadora era muito simpática."),
    S("t7l3-s14", "I was curious about the answers.", "Eu estava curioso sobre as respostas."),
    S("t7l3-s15", "They didn't ask my age.", "Eles não perguntaram a minha idade."),
    S("t7l3-s16", "A reporter from a newspaper in Pilsen called me.", "Uma repórter de um jornal de Pilsen me ligou."),
]

SITUATIONS = [
    SIT("t7l3-d1", "A entrevista do Sam",
        "Segunda-feira, 22 de maio. Uma repórter de um jornal de Pilsen entrevistou o Sam sobre o food truck. Ele conta tudo para a Linda.",
        [
            L("t7l3-d1-1", "linda", "So, how was the interview? What did the reporter ask?", "E aí, como foi a entrevista? O que a repórter perguntou?"),
            L("t7l3-d1-2", "sam", "First, she asked when we had opened the restaurant.", "Primeiro, ela perguntou quando a gente tinha aberto o restaurante."),
            L("t7l3-d1-3", "linda", "In 2018, right?", "Em 2018, né?", tts="In twenty eighteen, right?"),
            L("t7l3-d1-4", "sam", "Right. Then she asked me if the truck was ready.", "Isso. Depois ela me perguntou se o caminhão estava pronto."),
            L("t7l3-d1-5", "linda", "And is it?", "E está?"),
            L("t7l3-d1-6", "sam", "Not yet! She also asked where we would park it on weekdays.", "Ainda não! Ela também perguntou onde a gente ia estacionar durante a semana."),
            L("t7l3-d1-7", "linda", "Did she ask any personal questions?", "Ela fez alguma pergunta pessoal?"),
            L("t7l3-d1-8", "sam", "Yes. She asked whether I had a wife! I said that was private.", "Fez. Perguntou se eu era casado! Eu disse que isso era particular."),
            L("t7l3-d1-9", "linda", "Good answer, dear.", "Boa resposta, querido."),
        ], 3),
    SIT("t7l3-d2", "A pesquisa do escritório",
        "Quarta-feira, 24 de maio. A empresa da Emma e do Tom mandou uma pesquisa para os funcionários.",
        [
            L("t7l3-d2-1", "tom", "Did you fill in the survey?", "Você preencheu a pesquisa?"),
            L("t7l3-d2-2", "emma", "Yes. It asked how often we worked from home.", "Preenchi. Perguntava com que frequência a gente trabalhava de casa."),
            L("t7l3-d2-3", "tom", "It asked me if I was satisfied with my desk. Who cares about desks?", "Me perguntou se eu estava satisfeito com a minha mesa. Quem liga para mesa?"),
            L("t7l3-d2-4", "emma", "I was curious about one question. It asked what we thought about the coffee!", "Uma pergunta me deixou curiosa. Perguntava o que a gente achava do café!"),
            L("t7l3-d2-5", "tom", "Finally! The coffee here is terrible.", "Até que enfim! O café daqui é péssimo."),
            L("t7l3-d2-6", "emma", "Some questions were too personal. It asked our age!", "Algumas perguntas eram pessoais demais. Perguntava a nossa idade!"),
            L("t7l3-d2-7", "tom", "Well, they said they needed our feedback.", "Bom, eles disseram que precisavam da nossa opinião."),
            L("t7l3-d2-8", "emma", "Then here's my feedback: better coffee, please!", "Então aqui vai a minha opinião: café melhor, por favor!"),
        ], 3),
]

VOCAB = [
    V("v3-survey", "survey", "pesquisa (de opinião), questionário", "substantivo", "ˈsɝːveɪ", "t7l3-s8"),
    V("v3-reporter", "reporter", "repórter", "substantivo", "rɪˈpɔːrtɚ", "t7l3-s16"),
    V("v3-interviewer", "interviewer", "entrevistador", "substantivo", "ˈɪntɚvjuːɚ", "t7l3-s13", note="Quem é entrevistado: *interviewee*."),
    V("v3-satisfied", "satisfied", "satisfeito", "adjetivo", "ˈsætɪsfaɪd", "t7l3-s9", note="*Satisfied with something*."),
    V("v3-feedback", "feedback", "retorno, opinião, avaliação", "substantivo", "ˈfiːdbæk", "t7l3-s10", note="Incontável: *some feedback*, nunca ✗ *a feedback*."),
    V("v3-personal", "personal", "pessoal", "adjetivo", "ˈpɝːsənəl", "t7l3-s11"),
    V("v3-private", "private", "particular, privado", "adjetivo", "ˈpraɪvət", "t7l3-s12", note="Pronúncia: \"PRÁI-vit\"."),
    V("v3-curious", "curious", "curioso", "adjetivo", "ˈkjʊriəs", "t7l3-s14"),
    V("v3-age", "age", "idade", "substantivo", "eɪdʒ", "t7l3-s15"),
    V("v3-newspaper", "newspaper", "jornal", "substantivo", "ˈnuːzpeɪpɚ", "t7l3-s16"),
]

GRAMMAR = [
    G("g-perguntas-relatadas", "Perguntas relatadas", 8, [
        T("Para contar uma pergunta que alguém fez, use **asked** e transforme a pergunta em frase normal:\n\n"
          "- pergunta de **sim/não** → ***asked if / whether***: *\"Is the truck ready?\"* → *She asked me **if** the truck **was** ready.*\n"
          "- pergunta com **where, when, what, how…** → ***asked* + a mesma palavra**: *\"Where do you live?\"* → *She asked me **where I lived**.*\n\n"
          "Atenção ao passado de *speak*: *spoke*. Três mudanças: o verbo recua (como no T7-l1 e no T7-l2), o *do/does/did* some e a ordem vira **sujeito + verbo**, sem ponto de interrogação."),
        TB(["A pessoa perguntou", "Você conta"],
           [["\"Is the truck ready?\"", "She asked me if the truck was ready."],
            ["\"Do you speak Spanish?\"", "He asked whether I spoke Spanish."],
            ["\"Where do you live?\"", "She asked me where I lived."],
            ["\"When did you open the restaurant?\"", "She asked when we had opened the restaurant."]]),
        EX("t7l3-s5"), EX("t7l3-s3"), EX("t7l3-s6"), EX("t7l3-s1"),
        WARN("✗ *He asked me where was the bank.* → ✓ *He asked me where the bank was.*\n\n✗ *She asked me where did I live.* → ✓ *She asked me where I lived.*\n\n"
             "✗ *She asked me that if I was happy.* → ✓ *She asked me if I was happy.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-pesquisas", "Pesquisas e entrevistas", 4, [
        T("O vocabulário de pesquisas e entrevistas aparece muito em textos e áudios do B1 Preliminary:\n\n"
          "- *a survey*, *an interviewer*, *a reporter from a local newspaper*\n- *Are you satisfied with…?*\n- *We need your feedback.* (incontável)\n"
          "- *personal* × *private*: uma pergunta **pessoal** é sobre você; uma informação **privada** você não quer dividir."),
        EX("t7l3-s7"), EX("t7l3-s8"), EX("t7l3-s9"), EX("t7l3-s10"),
        CULT("Nos EUA, é comum receber pesquisas de satisfação depois de quase tudo: uma compra, uma consulta, uma corrida de aplicativo. Perguntas sobre idade e salário costumam ser opcionais, porque são vistas como privadas."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Ela perguntou: \"Is the truck ready?\" Complete.", "She asked me ___ the truck was ready.", ["if", "that", "what"], 0, "Pergunta de sim/não: *if* ou *whether*."),
    MC("e2", "grammar", "Ela perguntou: \"Where do you live?\" Complete.", "She asked me where ___.", ["I lived", "did I live", "do I live"], 0, "Ordem de frase: sujeito + verbo, sem *did*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["He asked me where the bank was.", "He asked me where was the bank.", "He asked me where is the bank."], 0, "Sujeito antes do verbo."),
    FB("e4", "grammar", "Ele perguntou: \"Do you speak Spanish?\" Complete.", "He asked whether I [[1]] Spanish.", [["spoke"]], "Recuo: *speak* → *spoke*."),
    MC("e5", "grammar", "Ela perguntou: \"When did you open the restaurant?\" Complete.", "She asked when we ___ the restaurant.", ["had opened", "did open", "opened did"], 0,
       "Passado vira *past perfect*."),
    MC("e6", "vocabulary", "Complete com a palavra certa.", "Are you ___ with the food?", ["satisfied", "curious", "private"], 0, "*Satisfied with* = satisfeito com."),
    MC("e7", "vocabulary", "O que é um *survey*?", "The survey asked what we thought about the office.", ["uma pesquisa de opinião", "uma reunião", "um relatório financeiro"], 0,
       "*Survey* = pesquisa."),
    MC("e8", "vocabulary", "Qual palavra é incontável?", "We need your ___.", ["feedback", "survey", "question"], 0, "*Feedback* não tem plural."),
    ORD("e9", "Monte a frase: \"Ela me perguntou onde eu morava.\"", sentence="t7l3-s3", distractors=["did"]),
    LS("e10", "Qual frase você ouviu?", "t7l3-s7", "choose_text",
       ["They asked us how often we worked from home.", "They asked us how often do we work from home.", "They told us we worked from home."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l3-s2", "choose_translation",
       ["Ele perguntou se eu falava espanhol.", "Ele disse que eu falava espanhol.", "Ele perguntou se eu queria aprender espanhol."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l3-s15", "dictation", accept=["They didn't ask my age.", "They did not ask my age."], use=P),
]

LESSON = lesson(
    "intermediario-t7-l3", TOPIC, "Ela perguntou se…",
    "Perguntas relatadas com asked if/whether e asked where/when/what, a ordem de frase sem do/did, e o vocabulário de pesquisas e entrevistas.",
    ["Relatar perguntas de sim/não com if/whether", "Relatar perguntas com where, when, what e how",
     "Usar a ordem sujeito + verbo depois de asked", "Falar de pesquisas, entrevistas e feedback"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
