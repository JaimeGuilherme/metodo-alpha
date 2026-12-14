from alpha import *

TOPIC = "intermediario-t3"
LEX = []

AD = [
    ("t3l6-d1-1", "Engineer wanted!", "Procura-se engenheiro!", None),
    ("t3l6-d1-2", "We are a young company in downtown Chicago, and we are looking for an engineer for our new projects.",
     "Somos uma empresa jovem no centro de Chicago e procuramos um engenheiro para os nossos novos projetos.", None),
    ("t3l6-d1-3", "You need a degree and five years of experience on big projects.", "Você precisa ter diploma e cinco anos de experiência em projetos grandes.", None),
    ("t3l6-d1-4", "You need to be organized and reliable, and we want a team player.", "Você precisa ser organizado e confiável, e queremos alguém que saiba trabalhar em equipe.", None),
    ("t3l6-d1-5", "We offer a full-time position, a good salary and flexible hours.", "Oferecemos uma vaga de tempo integral, um bom salário e horário flexível.", None),
    ("t3l6-d1-6", "More benefits: three weeks of vacation and a free gym in the building.",
     "Mais benefícios: três semanas de férias e uma academia gratuita no prédio.", None),
    ("t3l6-d1-7", "To apply, send your résumé and a short email before February 15.", "Para se candidatar, mande o seu currículo e um e-mail curto até 15 de fevereiro.",
     "To apply, send your résumé and a short email before February fifteenth."),
]
PASSAGE_AD = " ".join(t for _, t, _, _ in AD)

SENTENCES = [
    S("t3l6-s1", "Tom gave Bia a promotion.", "O Tom deu uma promoção para a Bia."),
    S("t3l6-s2", "She's a senior designer now.", "Agora ela é designer sênior."),
    S("t3l6-s3", "The salary is good, and the hours are flexible.", "O salário é bom, e o horário é flexível."),
    S("t3l6-s4", "Rafa signed the contract on Friday.", "O Rafa assinou o contrato na sexta."),
    S("t3l6-s5", "The benefits include three weeks of vacation.", "Os benefícios incluem três semanas de férias."),
    S("t3l6-s6", "You worked hard. You deserve it!", "Você trabalhou muito. Você merece!"),
]

SITUATIONS = [
    SIT("t3l6-d1", "O anúncio da vaga",
        "Este é o anúncio da vaga que o Rafa viu em janeiro. Ouça e leia.",
        [L(i, "rafa", t, tr, tts=tts) for i, t, tr, tts in AD], 3),
    SIT("t3l6-d2", "Noite de comemoração",
        "Sexta-feira, 10 de março. A turma janta no Rivera's, o restaurante dos pais do Sam em Pilsen, perto do studio do Rafa.",
        [
            L("t3l6-d2-1", "sam", "Welcome to Rivera's! So, what are we celebrating tonight?", "Bem-vindos ao Rivera's! E aí, o que a gente está comemorando hoje?"),
            L("t3l6-d2-2", "emma", "Two big things! Bia, you first.", "Duas coisas grandes! Bia, você primeiro."),
            L("t3l6-d2-3", "bia", "Tom gave me a promotion today. I'm a senior designer now!", "O Tom me deu uma promoção hoje. Agora eu sou designer sênior!"),
            L("t3l6-d2-4", "sam", "Congratulations! You deserve it.", "Parabéns! Você merece."),
            L("t3l6-d2-5", "linda", "I'm so proud of you, dear. And Rafa?", "Tenho tanto orgulho de você, querida. E o Rafa?"),
            L("t3l6-d2-6", "rafa", "Ms. Reed called this morning. They offered me the job!", "A Sra. Reed ligou hoje de manhã. Eles me ofereceram a vaga!"),
            L("t3l6-d2-7", "tom", "That's great news, Rafa. When do you start?", "Que ótima notícia, Rafa. Quando você começa?"),
            L("t3l6-d2-8", "rafa", "On April 3. I talked to my boss this afternoon. He wasn't happy!", "No dia 3 de abril. Eu falei com o meu chefe hoje à tarde. Ele não ficou feliz!",
              tts="On April third. I talked to my boss this afternoon. He wasn't happy!"),
            L("t3l6-d2-9", "linda", "Did you manage to get a better salary?", "Você conseguiu um salário melhor?"),
            L("t3l6-d2-10", "rafa", "Yes. And the contract has flexible hours, so I'll be able to go to the gym every morning.",
              "Consegui. E o contrato tem horário flexível, então eu vou poder ir à academia todas as manhãs."),
            L("t3l6-d2-11", "tom", "Bia, I expect you to take a vacation before the big project starts.", "Bia, eu espero que você tire umas férias antes de o projeto grande começar."),
            L("t3l6-d2-12", "bia", "I'll try! I'm really looking forward to the project, but I'm a little nervous.",
              "Vou tentar! Eu estou muito animada com o projeto, mas um pouco nervosa."),
            L("t3l6-d2-13", "emma", "Don't be nervous. You're good at leading people.", "Não fique nervosa. Você é boa em liderar pessoas."),
            L("t3l6-d2-14", "sam", "OK, everybody! My parents want to pay for dinner tonight.", "Muito bem, pessoal! Os meus pais querem pagar o jantar hoje."),
            L("t3l6-d2-15", "linda", "That's so nice! Cheers to Bia and Rafa!", "Que gentileza! Um brinde à Bia e ao Rafa!"),
        ], 4),
]

VOCAB = [
    V("v3-promotion", "promotion", "promoção (no trabalho)", "substantivo", "prəˈmoʊʃən", "t3l6-s1",
      note="*Get a promotion* = ser promovido. Promoção de loja é *sale* (A2)."),
    V("v3-senior", "senior", "sênior (cargo mais alto)", "adjetivo", "ˈsiːnjɚ", "t3l6-s2", note="O contrário é *junior*. *Senior citizens* = idosos."),
    V("v3-salary", "salary", "salário", "substantivo", "ˈsæləri", "t3l6-s3", note="Salário mensal ou anual fixo. Pagamento por hora é *wage*."),
    V("v3-contract", "contract", "contrato", "substantivo", "ˈkɑːntrækt", "t3l6-s4", note="*Sign a contract* = assinar um contrato."),
    V("v3-benefits", "benefits", "benefícios", "substantivo", "ˈbenəfɪts", "t3l6-s5", note="No trabalho: férias, plano de saúde, academia etc."),
    V("v3-deserve", "deserve", "merecer", "verbo", "dɪˈzɝːv", "t3l6-s6", note="*You deserve it!* = Você merece!"),
]

GRAMMAR = [
    G("g-revisao-t3", "Revisão: carreira e desafios", 6, [
        T("O Tópico juntou as estruturas para falar de **trabalho e conquistas**. Na comemoração do Rivera's, elas aparecem juntas:"),
        TB(["Ideia", "Forma", "Exemplo da conversa"],
           [["conseguir (uma vez, com esforço)", "manage to / was able to", "Did you manage to get a better salary?"],
            ["conseguir no futuro", "will be able to", "I'll be able to go to the gym every morning."],
            ["esperar que alguém faça", "verbo + objeto + to", "I expect you to take a vacation."],
            ["o que você faz bem", "good at + -ing", "You're good at leading people."],
            ["estar ansioso por", "look forward to + substantivo/-ing", "I'm really looking forward to the project."]]),
        EX("t3l6-s1"), EX("t3l6-s4"), EX("t3l6-s6"),
        WARN("✗ *I could get a better salary yesterday.* → ✓ *I managed to get a better salary.*\n\n✗ *Tom wants that I lead the project.* → ✓ *Tom wants me to lead the project.*\n\n"
             "✗ *Can you tell me when does he start?* → ✓ *Can you tell me when he starts?*\n\n✗ *I look forward to start.* → ✓ *I look forward to starting.*"),
        CULT("Nos EUA, quem sai de um emprego costuma avisar com **duas semanas** de antecedência (*two weeks' notice*). Por isso o Rafa só começa no novo emprego em abril."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o anúncio e responda.", "How much experience do you need for the job?",
       ["Five years.", "Three weeks.", "No experience."], 0, passage=PASSAGE_AD, expl="*You need a degree and five years of experience on big projects.*"),
    MC("e2", "reading", "Leia o anúncio e responda.", "What is one of the benefits?",
       ["A free gym in the building.", "A free car.", "Free lunch every day."], 0, passage=PASSAGE_AD,
       expl="*More benefits: three weeks of vacation and a free gym in the building.*"),
    MC("e3", "reading", "Leia o anúncio e responda.", "How do you apply?",
       ["Send a résumé and a short email.", "Call the company.", "Go to the office."], 0, passage=PASSAGE_AD,
       expl="*To apply, send your résumé and a short email.*"),
    MC("e4", "grammar", "Complete a frase.", "Did you ___ get a better salary?", ["manage to", "could", "able to"], 0, "Pergunta no passado: *Did you manage to…?*"),
    MC("e5", "grammar", "Complete a frase.", "I expect ___ a vacation.", ["you to take", "that you take", "you take"], 0, "*Expect* + pessoa + *to* + verbo."),
    MC("e6", "grammar", "Complete a frase.", "You're good at ___ people.", ["leading", "lead", "to lead"], 0, "*Good at* + -ing."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Tom gave Bia a ___. She's a senior designer now.", ["promotion", "contract", "salary"], 0,
       "*Promotion* = promoção no trabalho."),
    FB("e8", "vocabulary", "Complete: \"Você trabalhou muito. Você merece!\"", "You worked hard. You [[1]] it!", [["deserve"]], "*Deserve* = merecer."),
    ORD("e9", "Monte a frase: \"O Rafa assinou o contrato na sexta.\"", sentence="t3l6-s4", distractors=["sign"]),
    LS("e10", "Qual frase você ouviu?", "t3l6-s3", "choose_text",
       ["The salary is good, and the hours are flexible.", "The salary is low, but the hours are flexible.", "The salary is good, but the hours are long."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l6-s5", "choose_translation",
       ["Os benefícios incluem três semanas de férias.", "Os benefícios não incluem férias.", "As férias são de três dias."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l6-s2", "dictation", accept=["She's a senior designer now.", "She is a senior designer now."], use=P),
]

LESSON = lesson(
    "intermediario-t3-l6", TOPIC, "Integração: a promoção da Bia e o novo emprego do Rafa",
    "Revisão do Tópico com o anúncio da vaga do Rafa e a comemoração no Rivera's pela promoção da Bia e pelo emprego novo do Rafa.",
    ["Entender um anúncio de emprego", "Falar de promoção, salário, contrato e benefícios",
     "Acompanhar uma conversa longa com os seis personagens", "Revisar be able to, manage to, objeto + to e good at"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
