from alpha import *

TOPIC = "intermediario-t4"
LEX = []

SENTENCES = [
    S("t4l3-s1", "This is the street where I lived as a kid.", "Esta é a rua onde eu morei quando criança.", highlight=["where I lived"]),
    S("t4l3-s2", "Pilsen is a neighborhood where many Mexican families live.", "Pilsen é um bairro onde moram muitas famílias mexicanas."),
    S("t4l3-s3", "That's the artist whose mural is on Eighteenth Street.", "Aquele é o artista cujo mural fica na Rua 18.", highlight=["whose mural"]),
    S("t4l3-s4", "Linda is the neighbor whose son lives in Orlando.", "A Linda é a vizinha cujo filho mora em Orlando.", highlight=["whose son"]),
    S("t4l3-s5", "I remember the day when we arrived in Chicago.", "Eu me lembro do dia em que a gente chegou a Chicago.", highlight=["the day when"]),
    S("t4l3-s6", "Who's the man in the photo?", "Quem é o homem da foto?", highlight=["Who's"]),
    S("t4l3-s7", "Is there a café where we can sit outside?", "Tem algum café onde a gente possa sentar do lado de fora?"),
    S("t4l3-s8", "There's a market in the square on Saturdays.", "Tem uma feira na praça aos sábados."),
    S("t4l3-s9", "The Water Tower is a famous Chicago landmark.", "A Water Tower é um ponto turístico famoso de Chicago."),
    S("t4l3-s10", "The skyline looks amazing at night.", "A silhueta dos prédios fica incrível à noite."),
    S("t4l3-s11", "There was a big crowd at the concert.", "Tinha uma multidão no show."),
    S("t4l3-s12", "Ask the locals. They know the best places.", "Pergunte aos moradores. Eles conhecem os melhores lugares."),
    S("t4l3-s13", "Let's meet at the fountain in Grant Park.", "Vamos nos encontrar no chafariz do Grant Park."),
    S("t4l3-s14", "The old church on the corner is beautiful.", "A igreja antiga da esquina é linda."),
    S("t4l3-s15", "Most residents of this building are students.", "A maioria dos moradores deste prédio é estudante."),
    S("t4l3-s16", "The bakery where I buy bread opens at six.", "A padaria onde eu compro pão abre às seis."),
]

SITUATIONS = [
    SIT("t4l3-d1", "Um passeio por Pilsen",
        "Sábado, 4 de março. O Sam leva a Bia, a Emma e o Rafa para conhecer os murais de Pilsen, o bairro onde ele cresceu.",
        [
            L("t4l3-d1-1", "sam", "Welcome to my neighborhood! This is the street where I lived as a kid.", "Bem-vindos ao meu bairro! Esta é a rua onde eu morei quando criança."),
            L("t4l3-d1-2", "bia", "Look at the walls! There's a mural on every corner.", "Olha as paredes! Tem um mural em cada esquina."),
            L("t4l3-d1-3", "sam", "Pilsen is famous for its murals. And look, there's Mr. Ruiz!", "Pilsen é famoso pelos murais. E olha, ali está o Sr. Ruiz!"),
            L("t4l3-d1-4", "emma", "Who's he?", "Quem é ele?"),
            L("t4l3-d1-5", "sam", "He's the artist whose mural is on our restaurant.", "É o artista cujo mural está no nosso restaurante."),
            L("t4l3-d1-6", "rafa", "And this is the bakery where I buy bread every morning!", "E esta é a padaria onde eu compro pão toda manhã!"),
            L("t4l3-d1-7", "sam", "Rafa is a local now!", "O Rafa agora é morador daqui!"),
            L("t4l3-d1-8", "bia", "Sam, do you remember the day when your family arrived here?", "Sam, você se lembra do dia em que a sua família chegou aqui?"),
            L("t4l3-d1-9", "sam", "Of course. It was a cold day, and I had never seen snow.", "Claro. Era um dia frio, e eu nunca tinha visto neve."),
            L("t4l3-d1-10", "emma", "Is there a place where we can eat now? I'm hungry!", "Tem algum lugar onde a gente possa comer agora? Estou com fome!"),
            L("t4l3-d1-11", "sam", "Sure. I know a restaurant where the tacos are amazing.", "Claro. Eu conheço um restaurante onde os tacos são incríveis."),
            L("t4l3-d1-12", "rafa", "Rivera's, right?", "O Rivera's, né?"),
            L("t4l3-d1-13", "sam", "Of course!", "Claro!"),
        ], 3),
    SIT("t4l3-d2", "Passeio de barco",
        "Domingo, 5 de março. O Tom leva a Linda para um passeio de barco pelo rio Chicago, no centro.",
        [
            L("t4l3-d2-1", "linda", "What a beautiful skyline!", "Que linda vista dos prédios!"),
            L("t4l3-d2-2", "tom", "This is the part of the tour when everybody takes photos.", "Esta é a parte do passeio em que todo mundo tira foto."),
            L("t4l3-d2-3", "linda", "What's that tall building?", "Que prédio alto é aquele?"),
            L("t4l3-d2-4", "tom", "That's the Willis Tower. It's the most famous landmark in Chicago.", "Aquela é a Willis Tower. É o ponto turístico mais famoso de Chicago."),
            L("t4l3-d2-5", "linda", "And whose idea was this boat tour? It's wonderful.", "E de quem foi a ideia deste passeio de barco? É maravilhoso."),
            L("t4l3-d2-6", "tom", "Kate's. She takes all our guests on this tour.", "Da Kate. Ela traz todos os nossos convidados neste passeio."),
            L("t4l3-d2-7", "linda", "I remember the day when I came to Chicago for the first time. There was a big crowd on every bridge.",
              "Eu me lembro do dia em que vim a Chicago pela primeira vez. Tinha uma multidão em cada ponte."),
            L("t4l3-d2-8", "tom", "Chicago is a city where you always find something new.", "Chicago é uma cidade onde você sempre encontra algo novo."),
            L("t4l3-d2-9", "linda", "That's true, dear.", "É verdade, querido."),
        ], 3),
]

VOCAB = [
    V("v3-mural", "mural", "mural (pintura na parede)", "substantivo", "ˈmjʊrəl", "t4l3-s3"),
    V("v3-artist", "artist", "artista (plástico)", "substantivo", "ˈɑːrt̬ɪst", "t4l3-s3", note="Pintor, escultor. Ator é *actor*; cantor é *singer*."),
    V("v3-landmark", "landmark", "ponto turístico, marco da cidade", "substantivo", "ˈlændmɑːrk", "t4l3-s9"),
    V("v3-skyline", "skyline", "silhueta dos prédios da cidade contra o céu", "substantivo", "ˈskaɪlaɪn", "t4l3-s10"),
    V("v3-crowd", "crowd", "multidão", "substantivo", "kraʊd", "t4l3-s11", note="*Crowded* (lotado) vem daqui."),
    V("v3-local", "local", "local; morador (da região)", "adjetivo", "ˈloʊkəl", "t4l3-s12", note="Como substantivo: *the locals* = os moradores do lugar."),
    V("v3-market", "market", "feira, mercado", "substantivo", "ˈmɑːrkɪt", "t4l3-s8", note="*Farmers' market* = feira de produtores. Supermercado é *grocery store*."),
    V("v3-fountain", "fountain", "chafariz, fonte", "substantivo", "ˈfaʊntən", "t4l3-s13"),
    V("v3-church", "church", "igreja", "substantivo", "tʃɝːtʃ", "t4l3-s14"),
    V("v3-resident", "resident", "morador, residente", "substantivo", "ˈrezɪdənt", "t4l3-s15"),
    V("v3-bakery", "bakery", "padaria", "substantivo", "ˈbeɪkəri", "t4l3-s16", note="Vem de *bake* (assar). Padeiro: *baker*."),
]

GRAMMAR = [
    G("g-rel-where-when", "Onde e quando: where / when", 6, [
        T("Para lugares, a oração relativa usa **where**; para momentos, **when**:"),
        TB(["Palavra", "Depois de", "Exemplo"],
           [["where", "lugares (street, city, café, bakery…)", "This is the street where I lived as a kid."],
            ["when", "tempo (day, year, time, summer…)", "I remember the day when we arrived in Chicago."]]),
        EX("t4l3-s1"), EX("t4l3-s2"), EX("t4l3-s16"), EX("t4l3-s5"),
        WARN("✗ *This is the street which I lived.* → ✓ *This is the street where I lived.*\n\n✗ *Pilsen is a neighborhood where many families live there.* → ✓ *…where many families live.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-rel-whose", "De quem: whose (e o cuidado com who's)", 6, [
        T("**Whose** liga uma pessoa ao que é dela (\"cujo\", \"de quem\"). Depois de *whose* vem sempre um **substantivo**:\n\n"
          "- *That's the artist **whose mural** is on Eighteenth Street.* (o mural dele)\n"
          "- *Linda is the neighbor **whose son** lives in Orlando.* (o filho dela)\n\n"
          "*Whose* também é pergunta: *Whose idea was this?* = De quem foi a ideia?"),
        TB(["Forma", "Significa", "Exemplo"],
           [["whose", "de quem / cujo", "Whose idea was this tour?"], ["who's", "who is / who has", "Who's the man in the photo?"]]),
        EX("t4l3-s3"), EX("t4l3-s4"), EX("t4l3-s6"),
        WARN("✗ *That's the artist who's mural is on Eighteenth Street.* → ✓ *…whose mural…*\n\n*Whose* e *who's* têm o mesmo som. Na escrita, *who's* é sempre *who is* ou *who has*."),
        CULT("Pilsen, no lado sul de Chicago, é conhecido pelos murais de artistas mexicanos e mexicano-americanos. A Rua 18 (*Eighteenth Street*) é o coração do bairro."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "This is the street ___ I lived as a kid.", ["where", "which", "when"], 0, "Lugar: *where*."),
    MC("e2", "grammar", "Complete a frase.", "I remember the day ___ we arrived in Chicago.", ["when", "where", "whose"], 0, "Tempo: *when*."),
    FB("e3", "grammar", "Complete: \"A padaria onde eu compro pão abre às seis.\"", "The bakery [[1]] I buy bread opens at six.", [["where"]], "Lugar: *where*."),
    MC("e4", "grammar", "Complete a frase.", "That's the artist ___ mural is on Eighteenth Street.", ["whose", "who's", "who"], 0, "\"Cujo\" = *whose* + substantivo."),
    MC("e5", "grammar", "Complete a frase.", "___ the man in the photo?", ["Who's", "Whose", "Where"], 0, "*Who's* = *who is*."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Linda is the neighbor whose son lives in Orlando.", "Linda is the neighbor who's son lives in Orlando.", "Linda is the neighbor which son lives in Orlando."], 0,
       "*Whose son* = cujo filho."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "The Water Tower is a famous Chicago ___.", ["landmark", "crowd", "resident"], 0,
       "*Landmark* = ponto turístico, marco."),
    MC("e8", "vocabulary", "O que é uma *bakery*?", "The bakery where I buy bread opens at six.", ["padaria", "biblioteca", "banca de jornal"], 0, "*Bakery* = padaria."),
    ORD("e9", "Monte a frase: \"Quem é o homem da foto?\"", sentence="t4l3-s6", distractors=["Whose"]),
    LS("e10", "Qual frase você ouviu?", "t4l3-s10", "choose_text",
       ["The skyline looks amazing at night.", "The skyline looks amazing tonight.", "The sky looks amazing at night."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t4l3-s12", "choose_translation",
       ["Pergunte aos moradores. Eles conhecem os melhores lugares.", "Pergunte aos turistas. Eles conhecem os melhores lugares.", "Os moradores não conhecem os melhores lugares."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l3-s14", "dictation", accept=["The old church on the corner is beautiful."], use=P),
]

LESSON = lesson(
    "intermediario-t4-l3", TOPIC, "Onde, de quem, quando",
    "Orações relativas com where, when e whose, a diferença entre whose e who's e o vocabulário de lugares da cidade e bairros.",
    ["Descrever lugares com where e momentos com when", "Usar whose para dizer de quem é algo",
     "Não confundir whose com who's", "Falar de bairros, pontos turísticos e lugares da cidade"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
