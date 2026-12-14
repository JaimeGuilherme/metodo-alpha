from alpha import *

TOPIC = "intermediario-t2"
LEX = []

STORY = [
    ("t2l6-d1-1", "My parents came to Chicago from Guadalajara in 2010, when I was six.",
     "Os meus pais vieram de Guadalajara para Chicago em 2010, quando eu tinha seis anos.",
     "My parents came to Chicago from Guadalajara in twenty ten, when I was six."),
    ("t2l6-d1-2", "My father had worked as a cook in a big restaurant for ten years, but he wanted a better opportunity.",
     "O meu pai tinha trabalhado como cozinheiro num restaurante grande por dez anos, mas queria uma oportunidade melhor.", None),
    ("t2l6-d1-3", "My mother, Carmen, had never seen snow before.", "A minha mãe, Carmen, nunca tinha visto neve antes.", None),
    ("t2l6-d1-4", "At first, life was hard. We lived in a small apartment in Pilsen, and my parents didn't speak much English.",
     "No começo, a vida foi difícil. A gente morava num apartamento pequeno em Pilsen, e os meus pais não falavam muito inglês.", None),
    ("t2l6-d1-5", "My father worked in a kitchen at night, and my mother cleaned houses during the day.",
     "O meu pai trabalhava numa cozinha à noite, e a minha mãe fazia faxina em casas durante o dia.", None),
    ("t2l6-d1-6", "Meanwhile, I learned English at school, and I helped my parents with forms and phone calls.",
     "Enquanto isso, eu aprendi inglês na escola e ajudava os meus pais com formulários e telefonemas.", None),
    ("t2l6-d1-7", "They saved money for eight years.", "Eles juntaram dinheiro por oito anos.", None),
    ("t2l6-d1-8", "Eventually, in 2018, they opened Rivera's on our street.", "Finalmente, em 2018, eles abriram o Rivera's na nossa rua.",
     "Eventually, in twenty eighteen, they opened Rivera's on our street."),
    ("t2l6-d1-9", "We were homesick for a long time, but Pilsen became our home.",
     "A gente sentiu saudade de casa por muito tempo, mas Pilsen virou o nosso lar.", None),
    ("t2l6-d1-10", "My grandmother still lives in Mexico, and I visit her once a year.",
     "A minha avó ainda mora no México, e eu a visito uma vez por ano.", None),
    ("t2l6-d1-11", "I'm very proud of my parents. They were so brave.", "Eu tenho muito orgulho dos meus pais. Eles foram tão corajosos.", None),
]
PASSAGE_STORY = " ".join(t for _, t, _, _ in STORY)

SENTENCES = [
    S("t2l6-s1", "Sam's parents were immigrants from Mexico.", "Os pais do Sam eram imigrantes do México."),
    S("t2l6-s2", "They came to Chicago for a better opportunity.", "Eles vieram para Chicago em busca de uma oportunidade melhor."),
    S("t2l6-s3", "The family settled in Pilsen in 2010.", "A família se estabeleceu em Pilsen em 2010.",
      tts="The family settled in Pilsen in twenty ten."),
    S("t2l6-s4", "I was homesick during my first winter in Chicago.", "Eu senti saudade de casa no meu primeiro inverno em Chicago."),
    S("t2l6-s5", "Three generations of my family live in this house.", "Três gerações da minha família moram nesta casa."),
    S("t2l6-s7", "I'm very proud of my parents.", "Eu tenho muito orgulho dos meus pais.", highlight=["proud of"]),
    S("t2l6-s6", "She was brave and moved to a new country alone.", "Ela foi corajosa e se mudou sozinha para um país novo."),
]

SITUATIONS = [
    SIT("t2l6-d1", "A história dos Rivera",
        "O Sam escreveu a história da família para o site do Rivera's, o restaurante dos pais dele em Pilsen. Ouça o texto.",
        [L(i, "sam", t, tr, tts=tts) for i, t, tr, tts in STORY], 4),
    SIT("t2l6-d2", "No café, no dia 29",
        "Terça-feira, 29 de fevereiro (2028 é bissexto). No fim da tarde, a turma se encontra no café, e todo mundo já leu o texto do Sam.",
        [
            L("t2l6-d2-1", "bia", "Sam, I read your story on the Rivera's website. It's beautiful!", "Sam, eu li a sua história no site do Rivera's. Ficou linda!"),
            L("t2l6-d2-2", "sam", "Thanks! My mother cried when she read it.", "Obrigado! A minha mãe chorou quando leu."),
            L("t2l6-d2-3", "rafa", "Your parents were so brave. When I came to Chicago, I already had a job.",
              "Os seus pais foram tão corajosos. Quando eu vim para Chicago, eu já tinha um emprego."),
            L("t2l6-d2-4", "sam", "They had never left Mexico before. Everything was new for them.", "Eles nunca tinham saído do México antes. Tudo era novo para eles."),
            L("t2l6-d2-5", "linda", "My grandparents had a story like that. They came from Ireland in 1921.",
              "Os meus avós tiveram uma história assim. Eles vieram da Irlanda em 1921.",
              tts="My grandparents had a story like that. They came from Ireland in nineteen twenty-one."),
            L("t2l6-d2-6", "emma", "No way! What happened next?", "Não acredito! E o que aconteceu depois?"),
            L("t2l6-d2-7", "linda", "They settled in Brooklyn, and my grandfather opened a small store.", "Eles se estabeleceram no Brooklyn, e o meu avô abriu uma lojinha."),
            L("t2l6-d2-8", "emma", "And now you're writing a memoir. That's three generations of stories!", "E agora você está escrevendo um livro de memórias. São três gerações de histórias!"),
            L("t2l6-d2-9", "tom", "Were you ever homesick, Sam?", "Você já sentiu saudade de casa, Sam?"),
            L("t2l6-d2-10", "sam", "At first, yes. I missed my grandmother so much. But I had such good friends at school.",
              "No começo, sim. Eu sentia tanta falta da minha avó. Mas eu tinha amigos tão bons na escola."),
            L("t2l6-d2-11", "bia", "I still get homesick sometimes, on Sunday afternoons.", "Eu ainda sinto saudade de casa às vezes, nas tardes de domingo."),
            L("t2l6-d2-12", "linda", "That's OK, dear. Home is where your people are.", "Tudo bem, querida. Lar é onde a sua gente está."),
            L("t2l6-d2-13", "sam", "That's right. And you're my people now!", "Isso mesmo. E vocês agora são a minha gente!"),
        ], 4),
]

VOCAB = [
    V("v3-immigrant", "immigrant", "imigrante", "substantivo", "ˈɪməɡrənt", "t2l6-s1",
      note="Quem **chega** a um país é *immigrant*; quem **sai** é *emigrant*. O fato em si: *immigration*."),
    V("v3-opportunity", "opportunity", "oportunidade", "substantivo", "ˌɑːpɚˈtuːnət̬i", "t2l6-s2", note="*A better opportunity* = uma oportunidade melhor."),
    V("v3-settle", "settle", "estabelecer-se, fixar residência", "verbo", "ˈset̬əl", "t2l6-s3", note="*Settle in* + lugar: *They settled in Brooklyn.*"),
    V("v3-proud", "proud (of)", "orgulhoso (de)", "adjetivo", "praʊd", "t2l6-s7",
      note="Com **of**: *I'm proud of you* = tenho orgulho de você. O substantivo é *pride*."),
    V("v3-generation", "generation", "geração", "substantivo", "ˌdʒenəˈreɪʃən", "t2l6-s5"),
    V("v3-brave", "brave", "corajoso", "adjetivo", "breɪv", "t2l6-s6"),
]

GRAMMAR = [
    G("g-revisao-t2", "Revisão: os tempos de uma história", 6, [
        T("O Tópico juntou as ferramentas para **contar uma história** em inglês. No texto do Sam, elas aparecem juntas:\n\n"
          "- **past simple**: a sequência principal dos fatos (*They came… They opened…*);\n"
          "- **past continuous**: o cenário, o que estava acontecendo;\n"
          "- **past perfect** (*had* + particípio): o que tinha acontecido **antes** do momento da história (*My father had worked as a cook…*);\n"
          "- **conectores**: *at first, meanwhile, eventually, at last, afterwards*;\n"
          "- **so / such**: ênfase no final (*They were so brave.*)."),
        TB(["Ideia", "Forma", "Exemplo do texto do Sam"],
           [["sequência dos fatos", "past simple", "Eventually, they opened Rivera's on our street."],
            ["algo anterior à história", "past perfect", "My mother had never seen snow before."],
            ["o começo", "at first", "At first, life was hard."],
            ["ao mesmo tempo", "meanwhile", "Meanwhile, I learned English at school."],
            ["ênfase", "so + adjetivo", "They were so brave."]]),
        EX("t2l6-s1"), EX("t2l6-s3"), EX("t2l6-s4"),
        WARN("✗ *My mother never saw snow before 2010.* → ✓ *My mother had never seen snow before 2010.*\n\n✗ *When I arrived, the meeting already started.* → ✓ *When I arrived, the meeting had already started.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-escrita-historia", "Modelo de escrita: uma história (~100 palavras)", 7, [
        T("Na Parte 2 de Writing do B1 Preliminary, uma das opções é escrever uma **história** de cerca de 100 palavras que **começa com uma frase dada**. Exemplo de frase dada: *When I opened the door, I couldn't believe my eyes.* Modelo:\n\n"
          "> *When I opened the door, I couldn't believe my eyes. All my friends were in my living room, and they were singing \"Happy Birthday\"! I had worked for twelve hours that day, and I had forgotten my own birthday.*\n>\n"
          "> *My sister had planned everything. While I was at work, my friends had cooked dinner and made a big cake. At first, I didn't know what to say. Then I laughed and gave everybody a hug. We ate, danced and talked until two in the morning. It was such a wonderful night!*"),
        T("**Checklist do seu texto:** (1) comece **exatamente** com a frase dada; (2) use o *past simple* para a sequência e o *past perfect* pelo menos uma vez para o que aconteceu antes; "
          "(3) use dois ou mais conectores (*at first, then, meanwhile, eventually*); (4) termine com um sentimento ou uma reação (*so / such*); (5) entre 90 e 110 palavras. "
          "O app não corrige a escrita: releia em voz alta e confira o checklist."),
        CULT("Chicago é uma cidade de imigrantes: irlandeses, poloneses, italianos, alemães e, hoje, uma das maiores comunidades mexicanas dos EUA. Pilsen, o bairro do Sam, foi de imigrantes tchecos no século XIX e hoje é um centro da cultura mexicana, com murais nas paredes e o National Museum of Mexican Art."),
    ], practice=["e6"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia a história do Sam e responda.", "What was Sam's father's job in Guadalajara?",
       ["He was a cook.", "He cleaned houses.", "He had a small shop."], 0, passage=PASSAGE_STORY,
       expl="*My father had worked as a cook in a big restaurant for ten years.*"),
    MC("e2", "reading", "Leia a história do Sam e responda.", "How did Sam help his parents?",
       ["With forms and phone calls.", "In the kitchen at night.", "He cleaned houses with his mother."], 0, passage=PASSAGE_STORY,
       expl="*I helped my parents with forms and phone calls.*"),
    MC("e3", "reading", "Leia a história do Sam e responda.", "When did the Riveras open the restaurant?",
       ["In 2018, after eight years.", "In 2010, when they came to Chicago.", "Last year."], 0, passage=PASSAGE_STORY,
       expl="*They saved money for eight years. Eventually, in 2018, they opened Rivera's.*"),
    MC("e4", "grammar", "Complete a frase.", "My mother ___ snow before she came to Chicago.", ["had never seen", "has never seen", "never sees"], 0,
       "Antes de outro fato do passado: *past perfect*."),
    MC("e5", "grammar", "Complete a frase.", "At first, life was hard. ___, they opened a restaurant.", ["Eventually", "Meanwhile", "At that moment"], 0,
       "*Eventually* = no fim, depois de muito tempo."),
    MC("e6", "grammar", "Na história do Writing Parte 2, como você deve começar o texto?", "Escolha a opção certa.",
       ["Com a frase dada, exatamente como está.", "Com o seu nome e a data.", "Com uma pergunta para o leitor."], 0,
       "A história começa com a frase dada pela prova."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "I was ___ during my first winter in Chicago.", ["homesick", "brave", "proud"], 0,
       "*Homesick* = com saudade de casa."),
    FB("e8", "vocabulary", "Complete: \"Eles vieram em busca de uma oportunidade melhor.\"", "They came for a better [[1]].", [["opportunity"]],
       "*Opportunity* = oportunidade."),
    ORD("e9", "Monte a frase: \"A família se estabeleceu em Pilsen.\"", tokens=["The", "family", "settled", "in", "Pilsen."], distractors=["on"]),
    LS("e10", "Qual frase você ouviu?", "t2l6-s5", "choose_text",
       ["Three generations of my family live in this house.", "Three generations of my family lived in this house.", "Two generations of my family live in this house."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l6-s6", "choose_translation",
       ["Ela foi corajosa e se mudou sozinha para um país novo.", "Ela ficou com medo e não se mudou para um país novo.", "Ela foi corajosa e voltou para o país dela."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l6-s1", "dictation", accept=["Sam's parents were immigrants from Mexico."], use=P),
]

LESSON = lesson(
    "intermediario-t2-l6", TOPIC, "Integração: como os Rivera chegaram a Chicago",
    "Revisão do Tópico com a história da família do Sam, de Guadalajara a Pilsen, e uma conversa longa no café, com um modelo de história para o Writing Parte 2.",
    ["Entender uma história narrada com past simple, past perfect e conectores", "Reagir à história de alguém e contar a da sua família",
     "Acompanhar uma conversa longa com os seis personagens", "Escrever uma história de ~100 palavras a partir de uma frase dada"],
    28, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
