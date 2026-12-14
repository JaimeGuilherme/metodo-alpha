from alpha import *

TOPIC = "intermediario-t11"
LEX = []

PRESENTATION = [
    ("t11l6-d1-1", "Good evening, everybody, and thank you for coming.",
     "Boa noite a todos, e obrigada por virem.", None),
    ("t11l6-d1-2", "One week ago, we launched the new version of our app, and the first results are fantastic.",
     "Uma semana atrás, lançamos a versão nova do nosso aplicativo, e os primeiros resultados são fantásticos.", None),
    ("t11l6-d1-3", "More than twenty thousand people have downloaded it, and the rating in the stores is four point eight.",
     "Mais de vinte mil pessoas baixaram, e a nota nas lojas é quatro vírgula oito.", None),
    ("t11l6-d1-4", "Users love the new map feature. You can find local stores without leaving the app.",
     "Os usuários adoram o novo recurso de mapa. Dá para encontrar lojas do bairro sem sair do aplicativo.", None),
    ("t11l6-d1-5", "Of course, there were some bugs in the first days, but the team fixed them very quickly.",
     "Claro, houve alguns bugs nos primeiros dias, mas a equipe consertou muito rápido.", None),
    ("t11l6-d1-6", "Our next step is to work with more stores in order to help small businesses.",
     "O nosso próximo passo é trabalhar com mais lojas para ajudar pequenos negócios.", None),
    ("t11l6-d1-7", "I'll never forget working with this team. Thank you!",
     "Nunca vou esquecer de ter trabalhado com esta equipe. Obrigada!", None),
]
PASSAGE_PRESENTATION = " ".join(t for _, t, _, _ in PRESENTATION)

SENTENCES = [
    S("t11l6-s1", "Users love the new map feature.", "Os usuários adoram o novo recurso de mapa."),
    S("t11l6-s2", "The app has a rating of four point eight.", "O aplicativo tem nota quatro vírgula oito.", tts="The app has a rating of four point eight."),
    S("t11l6-s3", "There was a bug in the first version.", "Havia um bug na primeira versão."),
    S("t11l6-s4", "The launch was very successful.", "O lançamento foi um grande sucesso.", literal="O lançamento foi muito bem-sucedido."),
    S("t11l6-s5", "The company's growth this year was huge.", "O crescimento da empresa este ano foi enorme."),
    S("t11l6-s7", "I almost forgot to thank the team.", "Quase esqueci de agradecer a equipe."),
    S("t11l6-s6", "I'll never forget working with this team.", "Nunca vou esquecer de ter trabalhado com esta equipe."),
]

SITUATIONS = [
    SIT("t11l6-d1", "A apresentação da Bia",
        "Sexta-feira, 6 de outubro, 18h. Uma semana depois de o aplicativo chegar às lojas, a empresa faz uma festa de lançamento. A Bia apresenta os resultados. Ouça.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in PRESENTATION], 4),
    SIT("t11l6-d2", "Depois da apresentação",
        "No mesmo dia, depois da apresentação. A turma encontra a Bia perto da mesa de comida.",
        [
            L("t11l6-d2-1", "tom", "Bia, that was brilliant. Mr. Clark wants to talk to you about the next app!", "Bia, foi genial. O Sr. Clark quer falar com você sobre o próximo aplicativo!"),
            L("t11l6-d2-2", "bia", "Really? I was so nervous. I almost forgot to thank the team.", "Sério? Eu estava tão nervosa. Quase esqueci de agradecer a equipe."),
            L("t11l6-d2-3", "emma", "You didn't forget. And the part about the bugs was very honest.", "Você não esqueceu. E a parte dos bugs foi muito sincera."),
            L("t11l6-d2-4", "rafa", "I remember seeing the first design on your laptop in March. Look at it now!", "Eu me lembro de ter visto o primeiro design no seu notebook em março. Olha ele agora!"),
            L("t11l6-d2-5", "linda", "I signed up yesterday. The map feature is so helpful. I found a new bakery!", "Me cadastrei ontem. O recurso de mapa é tão útil. Achei uma padaria nova!"),
            L("t11l6-d2-6", "sam", "Can I add the food truck to the app? I'd like more customers.", "Posso colocar o food truck no aplicativo? Eu queria mais clientes."),
            L("t11l6-d2-7", "bia", "Of course. Sign up on the website, and make sure you add a nice photo.", "Claro. Cadastra no site, e não deixa de pôr uma foto bonita."),
            L("t11l6-d2-8", "tom", "The launch was very successful. You should stop working now and enjoy the party!", "O lançamento foi um grande sucesso. Você devia parar de trabalhar agora e curtir a festa!"),
            L("t11l6-d2-9", "bia", "You're right. I'll try to relax. Where's the cake?", "Você tem razão. Vou tentar relaxar. Cadê o bolo?"),
        ], 4),
]

VOCAB = [
    V("v3-feature", "feature", "recurso, função", "substantivo", "ˈfiːtʃɚ", "t11l6-s1"),
    V("v3-rating", "rating", "avaliação, nota", "substantivo", "ˈreɪtɪŋ", "t11l6-s2"),
    V("v3-bug", "bug", "bug, defeito no programa", "substantivo", "bʌɡ", "t11l6-s3", note="Também é inseto."),
    V("v3-successful", "successful", "bem-sucedido", "adjetivo", "səkˈsesfəl", "t11l6-s4", note="*Success* (sucesso) + *-ful*."),
    V("v3-growth", "growth", "crescimento", "substantivo", "ɡroʊθ", "t11l6-s5", note="Verbo: *grow*."),
    V("v3-almost", "almost", "quase", "advérbio", "ˈɔːlmoʊst", "t11l6-s7"),
]

GRAMMAR = [
    G("g-revisao-t11", "Revisão: tecnologia e vida digital", 8, [
        T("O Tópico juntou **to × -ing**, **preposição + -ing**, **formação de palavras**, **finalidade** e **registro**. Na festa de lançamento, tudo aparece:"),
        TB(["Forma", "Uso", "Exemplo do Tópico"],
           [["forget / remember + -ing", "ação do passado", "I'll never forget working with this team."],
            ["forget + to / stop + -ing", "ação seguinte / parar de", "I almost forgot to thank the team. / Stop working now."],
            ["without + -ing", "sem fazer", "without leaving the app"], ["in order to", "finalidade", "in order to help small businesses"],
            ["-ful / -ment / -tion", "palavras derivadas", "helpful, improvement, presentation"], ["log in, sign up, back up", "phrasal verbs do Tópico", "I signed up yesterday."]]),
        EX("t11l6-s6"), EX("t11l6-s1"), EX("t11l6-s4"),
        WARN("✗ *I'll never forget to work with this team.* (= vou lembrar de trabalhar) → ✓ *I'll never forget working with this team.*\n\n"
             "✗ *without leave the app* → ✓ *without leaving the app*\n\n✗ *for to help* → ✓ *to help / in order to help*\n\n"
             "O passado de *almost forget*: *I almost forgot*."),
        CULT("Nos EUA, empresas de tecnologia comemoram lançamentos com festas e apresentações curtas de resultados: número de *downloads*, *rating* nas lojas e *feedback* dos usuários."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia a apresentação da Bia e responda.", "How many people have downloaded the app?",
       ["More than twenty thousand.", "More than two thousand.", "About two hundred."], 0, passage=PASSAGE_PRESENTATION, expl="*More than twenty thousand people have downloaded it.*"),
    MC("e2", "reading", "Leia a apresentação da Bia e responda.", "What do users love?",
       ["The new map feature.", "The new price.", "The bugs."], 0, passage=PASSAGE_PRESENTATION, expl="*Users love the new map feature.*"),
    MC("e3", "reading", "Leia a apresentação da Bia e responda.", "What is the team's next step?",
       ["To work with more stores.", "To fix more bugs.", "To make a new app for kids."], 0, passage=PASSAGE_PRESENTATION,
       expl="*Our next step is to work with more stores in order to help small businesses.*"),
    MC("e4", "grammar", "Complete a frase.", "I'll never forget ___ with this team.", ["working", "to work", "work"], 0, "Lembrança do passado: -ing."),
    MC("e5", "grammar", "Complete a frase.", "You can find stores without ___ the app.", ["leaving", "leave", "to leave"], 0, "Preposição + -ing."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["We work with more stores in order to help small businesses.", "We work with more stores for to help small businesses.", "We work with more stores for help small businesses."], 0, "*In order to* + verbo."),
    MC("e7", "vocabulary", "O que é *a feature*?", "Users love the new map feature.", ["um recurso", "um erro", "uma nota"], 0, "*Feature* = recurso."),
    FB("e8", "vocabulary", "Complete: \"O lançamento foi um grande sucesso.\"", "The launch was very [[1]].", [["successful"]], "*Successful* = bem-sucedido."),
    ORD("e9", "Monte a frase: \"Nunca vou esquecer de ter trabalhado com esta equipe.\"", sentence="t11l6-s6", distractors=["to"]),
    LS("e10", "Qual frase você ouviu?", "t11l6-s3", "choose_text",
       ["There was a bug in the first version.", "There were no bugs in the first version.", "There was a bug in the new version."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t11l6-s5", "choose_translation",
       ["O crescimento da empresa este ano foi enorme.", "A empresa cresceu pouco este ano.", "A empresa é enorme."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t11l6-s1", "dictation", accept=["Users love the new map feature."], use=P),
]

LESSON = lesson(
    "intermediario-t11-l6", TOPIC, "Integração: o lançamento do app da Bia",
    "Revisão do Tópico com a apresentação da Bia na festa de lançamento do aplicativo e a conversa da turma depois, com to × -ing, preposição + -ing, finalidade e palavras derivadas.",
    ["Entender uma apresentação curta de resultados", "Revisar to × -ing, preposição + -ing e finalidade",
     "Acompanhar uma conversa longa com os seis personagens", "Falar de produtos digitais e usuários"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
