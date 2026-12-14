from alpha import *

TOPIC = "intermediario-t10"
LEX = []

SENTENCES = [
    S("t10l5-s1", "This is the painting that I told you about.", "Este é o quadro de que eu te falei.", highlight=["that I told you about"]),
    S("t10l5-s2", "The man who painted it lived in France.", "O homem que pintou o quadro morava na França.", highlight=["who painted it"]),
    S("t10l5-s3", "It was painted more than a hundred years ago.", "Foi pintado há mais de cem anos.", highlight=["was painted"], tts="It was painted more than a hundred years ago."),
    S("t10l5-s4", "The museum was built for the World's Fair of 1893.", "O museu foi construído para a Feira Mundial de 1893.", highlight=["was built"], tts="The museum was built for the World's Fair of eighteen ninety-three."),
    S("t10l5-s5", "Photos can't be taken in this room.", "Não é permitido tirar fotos nesta sala.", literal="Fotos não podem ser tiradas nesta sala.", highlight=["can't be taken"]),
    S("t10l5-s6", "The artist whose work is in this room was only thirty.", "O artista cuja obra está nesta sala tinha só trinta anos.", highlight=["whose work"]),
    S("t10l5-s7", "Who was the painter?", "Quem era o pintor?"),
    S("t10l5-s8", "There's a famous sculpture in the garden.", "Tem uma escultura famosa no jardim."),
    S("t10l5-s9", "The new exhibition opens on Friday.", "A exposição nova abre na sexta."),
    S("t10l5-s10", "This gallery is full of modern art.", "Esta galeria está cheia de arte moderna."),
    S("t10l5-s11", "Many people say it's a masterpiece.", "Muita gente diz que é uma obra-prima."),
    S("t10l5-s12", "I prefer portraits to landscapes.", "Prefiro retratos a paisagens."),
    S("t10l5-s13", "The museum has an extremely big collection.", "O museu tem um acervo extremamente grande."),
    S("t10l5-s14", "It's an abstract painting. I don't understand it.", "É um quadro abstrato. Eu não entendo."),
    S("t10l5-s15", "This is the room where the famous painting is.", "Esta é a sala onde fica o quadro famoso.", highlight=["where"]),
    S("t10l5-s16", "Admission is free for kids.", "A entrada é grátis para crianças."),
]

SITUATIONS = [
    SIT("t10l5-d1", "No Art Institute",
        "Sábado, 16 de setembro. A Linda leva a Bia e o Rafa ao Art Institute of Chicago. Ela é sócia do museu.",
        [
            L("t10l5-d1-1", "linda", "Welcome to my favorite museum! It was built for the World's Fair of 1893.", "Bem-vindos ao meu museu favorito! Ele foi construído para a Feira Mundial de 1893.", tts="Welcome to my favorite museum! It was built for the World's Fair of eighteen ninety-three."),
            L("t10l5-d1-2", "bia", "It's huge! The collection must be extremely big.", "É enorme! O acervo deve ser extremamente grande."),
            L("t10l5-d1-3", "linda", "It is. Come, this is the painting that I told you about.", "É mesmo. Venham, este é o quadro de que eu falei."),
            L("t10l5-d1-4", "rafa", "Wow. Who was the painter?", "Nossa. Quem era o pintor?"),
            L("t10l5-d1-5", "linda", "A French man who painted it with thousands of small dots. It was painted in the 1880s.", "Um francês que pintou com milhares de pontinhos. Foi pintado nos anos 1880.", tts="A French man who painted it with thousands of small dots. It was painted in the eighteen eighties."),
            L("t10l5-d1-6", "bia", "It's a masterpiece. Can I take a photo?", "É uma obra-prima. Posso tirar uma foto?"),
            L("t10l5-d1-7", "linda", "Here, yes. But in the next room, photos can't be taken.", "Aqui, pode. Mas na próxima sala não é permitido tirar fotos."),
            L("t10l5-d1-8", "rafa", "What's in the next room?", "O que tem na próxima sala?"),
            L("t10l5-d1-9", "linda", "The new exhibition. It's by an artist whose work is quite abstract.", "A exposição nova. É de um artista cuja obra é bem abstrata."),
        ], 3),
    SIT("t10l5-d2", "Retratos ou paisagens?",
        "Logo depois, no café do museu.",
        [
            L("t10l5-d2-1", "rafa", "I didn't understand the abstract paintings at all.", "Eu não entendi nada dos quadros abstratos."),
            L("t10l5-d2-2", "bia", "Me neither. I prefer portraits to landscapes, and landscapes to abstract art!", "Nem eu. Prefiro retratos a paisagens, e paisagens a arte abstrata!"),
            L("t10l5-d2-3", "linda", "That's OK. Art is personal. What did you like most?", "Tudo bem. Arte é pessoal. Do que vocês mais gostaram?"),
            L("t10l5-d2-4", "rafa", "The sculpture in the garden. The one that looks like a big hand.", "A escultura do jardim. Aquela que parece uma mão gigante."),
            L("t10l5-d2-5", "bia", "And the room where the famous painting is. I could stay there all day.", "E a sala onde fica o quadro famoso. Eu ficaria lá o dia todo."),
            L("t10l5-d2-6", "linda", "Come back with Tom's kids. Admission is free for kids.", "Voltem com as crianças do Tom. A entrada é grátis para crianças."),
            L("t10l5-d2-7", "rafa", "Good idea. Ben is pretty keen on art.", "Boa ideia. O Ben curte bastante arte."),
        ], 3),
]

VOCAB = [
    V("v3-painter", "painter", "pintor(a)", "substantivo", "ˈpeɪntɚ", "t10l5-s7"),
    V("v3-sculpture", "sculpture", "escultura", "substantivo", "ˈskʌlptʃɚ", "t10l5-s8"),
    V("v3-exhibition", "exhibition", "exposição", "substantivo", "ˌeksɪˈbɪʃən", "t10l5-s9", note="O *h* é mudo: \"ek-si-BÍ-shon\"."),
    V("v3-gallery", "gallery", "galeria", "substantivo", "ˈɡæləri", "t10l5-s10"),
    V("v3-masterpiece", "masterpiece", "obra-prima", "substantivo", "ˈmæstɚpiːs", "t10l5-s11"),
    V("v3-portrait", "portrait", "retrato", "substantivo", "ˈpɔːrtrɪt", "t10l5-s12"),
    V("v3-landscape", "landscape", "paisagem", "substantivo", "ˈlændskeɪp", "t10l5-s12"),
    V("v3-collection", "collection", "coleção, acervo", "substantivo", "kəˈlekʃən", "t10l5-s13"),
    V("v3-abstract", "abstract", "abstrato", "adjetivo", "ˈæbstrækt", "t10l5-s14"),
    V("v3-admission", "admission", "entrada, ingresso (preço)", "substantivo", "ədˈmɪʃən", "t10l5-s16"),
]

GRAMMAR = [
    G("g-revisao-relativas-passiva", "Revisão: relativas e passiva no museu", 9, [
        T("Num museu, você usa **relativas** (T4) para identificar obras e pessoas, e a **passiva** (T5) para falar de quando e como algo foi feito."),
        TB(["Estrutura", "Uso", "Exemplo"],
           [["who", "pessoa", "The man who painted it lived in France."], ["that / which", "coisa", "This is the painting that I told you about."],
            ["whose", "de quem (posse)", "The artist whose work is in this room…"], ["where", "lugar", "This is the room where the famous painting is."],
            ["was/were + particípio", "passiva do passado", "It was painted in the 1880s."], ["modal + be + particípio", "regras e avisos", "Photos can't be taken in this room."]]),
        EX("t10l5-s1"), EX("t10l5-s2"), EX("t10l5-s3"), EX("t10l5-s5"), EX("t10l5-s6"),
        WARN("✗ *This is the painting that I told you about it.* → ✓ *This is the painting that I told you about.*\n\n"
             "✗ *The museum was build in 1893.* → ✓ *The museum was built in 1893.*\n\n✗ *The artist who his work…* → ✓ *The artist whose work…*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-arte", "Pintura e escultura", 4, [
        T("Na arte: *painter*, *portrait*, *landscape*, *abstract*, *sculpture*, *masterpiece*. No museu: *exhibition*, *gallery*, *collection*, *admission*."),
        EX("t10l5-s8"), EX("t10l5-s9"), EX("t10l5-s11"), EX("t10l5-s12"),
        CULT("O Art Institute of Chicago, de 1893, é um dos maiores museus de arte dos EUA. Os dois leões de bronze na entrada são símbolos da cidade, e moradores de Illinois pagam menos em alguns dias."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "The man ___ painted it lived in France.", ["who", "which", "where"], 0, "Pessoa: *who*."),
    MC("e2", "grammar", "Complete a frase.", "It ___ painted more than a hundred years ago.", ["was", "is", "has"], 0, "Passiva do passado: *was* + particípio."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["This is the painting that I told you about.", "This is the painting that I told you about it.", "This is the painting who I told you about."], 0, "O objeto não se repete."),
    FB("e4", "grammar", "Complete: \"O artista cuja obra está nesta sala tinha só trinta anos.\"", "The artist [[1]] work is in this room was only thirty.", [["whose"]], "Posse: *whose*."),
    MC("e5", "grammar", "Complete o aviso.", "Photos can't be ___ in this room.", ["taken", "take", "took"], 0, "Modal + *be* + particípio."),
    MC("e6", "vocabulary", "O que é *a masterpiece*?", "Many people say it's a masterpiece.", ["uma obra-prima", "uma moldura", "um museu"], 0, "*Masterpiece* = obra-prima."),
    MC("e7", "vocabulary", "O que é *a landscape*?", "I prefer portraits to landscapes.", ["uma paisagem", "um retrato", "uma escultura"], 0, "*Landscape* = paisagem."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "The new ___ opens on Friday.", ["exhibition", "painter", "admission"], 0, "*Exhibition* = exposição."),
    ORD("e9", "Monte a frase: \"Este é o quadro de que eu te falei.\"", sentence="t10l5-s1", distractors=["it"]),
    LS("e10", "Qual frase você ouviu?", "t10l5-s15", "choose_text",
       ["This is the room where the famous painting is.", "This is the room where the famous sculpture is.", "This is the museum where the famous painting is."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t10l5-s16", "choose_translation",
       ["A entrada é grátis para crianças.", "As crianças não podem entrar.", "A entrada fica perto das crianças."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l5-s8", "dictation", accept=["There's a famous sculpture in the garden.", "There is a famous sculpture in the garden."], use=P),
]

LESSON = lesson(
    "intermediario-t10-l5", TOPIC, "No museu",
    "Revisão das orações relativas (who, that, whose, where) e da passiva num passeio ao Art Institute of Chicago, com o vocabulário de pintura e escultura.",
    ["Identificar obras e pessoas com orações relativas", "Falar de quando e como algo foi feito com a passiva",
     "Entender avisos de museu com modal + be + particípio", "Falar de pintura, escultura e exposições"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
