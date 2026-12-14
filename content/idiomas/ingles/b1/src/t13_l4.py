from alpha import *

TOPIC = "intermediario-t13"
LEX = ["pesos"]

SENTENCES = [
    S("t13l4-s1", "Sam will drop us off downtown.", "O Sam vai deixar a gente no centro.", highlight=["drop us off"]),
    S("t13l4-s2", "Could you tell me how to get to the cathedral?", "Você poderia me dizer como chegar à catedral?", highlight=["how to get to"]),
    S("t13l4-s3", "Go straight for two blocks and turn left.", "Siga reto por duas quadras e vire à esquerda.", highlight=["Go straight", "turn left"]),
    S("t13l4-s4", "Cross the street at the light.", "Atravesse a rua no semáforo.", highlight=["Cross the street"]),
    S("t13l4-s5", "The market is opposite the cathedral.", "O mercado fica em frente à catedral.", highlight=["opposite"]),
    S("t13l4-s6", "Take line three and get off at the fourth stop.", "Pegue a linha três e desça na quarta parada.", highlight=["Take line three", "get off"], tts="Take line three and get off at the fourth stop."),
    S("t13l4-s7", "It takes about twenty minutes by train.", "Leva uns vinte minutos de trem.", highlight=["It takes"], tts="It takes about twenty minutes by train."),
    S("t13l4-s8", "You need to transfer at the next station.", "Você precisa fazer baldeação na próxima estação."),
    S("t13l4-s9", "The fare is only ten pesos.", "A passagem custa só dez pesos.", tts="The fare is only ten pesos."),
    S("t13l4-s10", "We bought handmade cups at a small stall.", "Compramos canecas feitas à mão numa barraquinha."),
    S("t13l4-s11", "The vendor gave us a good price.", "O vendedor fez um bom preço para a gente."),
    S("t13l4-s12", "In the market, you can bargain a little.", "No mercado, dá para pechinchar um pouco."),
    S("t13l4-s13", "Tlaquepaque is famous for its crafts.", "Tlaquepaque é famosa pelo artesanato."),
    S("t13l4-s14", "Can you drop me off at the hotel?", "Você pode me deixar no hotel?", highlight=["drop me off"]),
    S("t13l4-s15", "The cathedral is huge and very old.", "A catedral é enorme e muito antiga."),
    S("t13l4-s16", "Excuse me, is this the right way to the market?", "Com licença, este é o caminho certo para o mercado?"),
]

SITUATIONS = [
    SIT("t13l4-d1", "Como chegar ao centro",
        "Sexta-feira, 3 de novembro, de manhã. A Bia e o Rafa querem conhecer o centro de Guadalajara sozinhos. A Carmen explica o caminho.",
        [
            L("t13l4-d1-1", "bia", "Carmen, could you tell me how to get to the cathedral?", "Carmen, você poderia me dizer como chegar à catedral?"),
            L("t13l4-d1-2", "carmen", "It's easy. Walk to the station on the corner and take line three.", "É fácil. Andem até a estação da esquina e peguem a linha três.", tts="It's easy. Walk to the station on the corner and take line three."),
            L("t13l4-d1-3", "rafa", "Do we need to transfer?", "Precisamos fazer baldeação?"),
            L("t13l4-d1-4", "carmen", "No. Get off at the fourth stop. It takes about twenty minutes. The fare is only ten pesos.", "Não. Desçam na quarta parada. Leva uns vinte minutos. A passagem custa só dez pesos.", tts="No. Get off at the fourth stop. It takes about twenty minutes. The fare is only ten pesos."),
            L("t13l4-d1-5", "bia", "And from the station to the cathedral?", "E da estação até a catedral?"),
            L("t13l4-d1-6", "carmen", "Go straight for two blocks, cross the street at the light, and turn left. You can't miss it. It's huge!", "Sigam reto por duas quadras, atravessem a rua no semáforo e virem à esquerda. Não tem como errar. É enorme!"),
            L("t13l4-d1-7", "sam", "Or I can drop you off downtown. I'm going there anyway.", "Ou eu posso deixar vocês no centro. Vou para lá de qualquer jeito."),
            L("t13l4-d1-8", "rafa", "Thanks, Sam, but we want to try the train. It'll be fun!", "Valeu, Sam, mas a gente quer experimentar o trem. Vai ser divertido!"),
        ], 3),
    SIT("t13l4-d2", "No mercado",
        "À tarde, em Tlaquepaque, um bairro de artesanato perto do centro. A Bia e o Rafa encontram a Carmen numa feira.",
        [
            L("t13l4-d2-1", "bia", "Carmen! We found the cathedral, and now we're shopping. Look at these handmade cups!", "Carmen! Achamos a catedral, e agora estamos fazendo compras. Olha essas canecas feitas à mão!"),
            L("t13l4-d2-2", "carmen", "Tlaquepaque is famous for its crafts. How much is the vendor asking?", "Tlaquepaque é famosa pelo artesanato. Quanto o vendedor está pedindo?"),
            L("t13l4-d2-3", "rafa", "Three hundred pesos for two cups.", "Trezentos pesos por duas canecas.", tts="Three hundred pesos for two cups."),
            L("t13l4-d2-4", "carmen", "In the market, you can bargain a little. Let me talk to him.", "No mercado, dá para pechinchar um pouco. Deixa eu falar com ele."),
            L("t13l4-d2-5", "bia", "She's amazing. Look, he's smiling!", "Ela é incrível. Olha, ele está sorrindo!"),
            L("t13l4-d2-6", "carmen", "Two hundred and fifty. He gave us a good price because I'm from Guadalajara.", "Duzentos e cinquenta. Ele fez um bom preço porque eu sou de Guadalajara.", tts="Two hundred and fifty. He gave us a good price because I'm from Guadalajara."),
            L("t13l4-d2-7", "rafa", "Thanks! One cup is for Emma and one is for Linda.", "Valeu! Uma caneca é para a Emma e uma para a Linda."),
            L("t13l4-d2-8", "carmen", "Great. Now, Sam will pick us up at six and drop you off at the hotel to change for dinner.", "Ótimo. Agora, o Sam vai buscar a gente às seis e deixar vocês no hotel para trocar de roupa para o jantar.", tts="Great. Now, Sam will pick us up at six and drop you off at the hotel to change for dinner."),
        ], 3),
]

VOCAB = [
    V("v3-drop-off", "drop off", "deixar (alguém ou algo num lugar)", "phrasal verb", "ˌdrɑːp ˈɔːf", "t13l4-s1",
      note="Separável: *drop us off*, *drop the kids off*. O contrário é *pick up* (buscar).", tags=["phrasal-verb"]),
    V("v3-cathedral", "cathedral", "catedral", "substantivo", "kəˈθiːdrəl", "t13l4-s15"),
    V("v3-cross", "cross", "atravessar, cruzar", "verbo", "krɔːs", "t13l4-s4"),
    V("v3-opposite", "opposite", "em frente a, do outro lado de", "preposição", "ˈɑːpəzɪt", "t13l4-s5"),
    V("v3-transfer", "transfer", "fazer baldeação, trocar (de linha)", "verbo", "trænsˈfɝː", "t13l4-s8"),
    V("v3-fare", "fare", "preço da passagem, tarifa", "substantivo", "fer", "t13l4-s9"),
    V("v3-handmade", "handmade", "feito à mão", "adjetivo", "ˌhændˈmeɪd", "t13l4-s10"),
    V("v3-stall", "stall", "barraca, banca (de feira)", "substantivo", "stɔːl", "t13l4-s10"),
    V("v3-vendor", "vendor", "vendedor (de rua, de feira)", "substantivo", "ˈvendɚ", "t13l4-s11"),
    V("v3-bargain", "bargain", "pechinchar; pechincha", "verbo", "ˈbɑːrɡən", "t13l4-s12", note="Substantivo: *It's a bargain!* = Está barato!"),
    V("v3-crafts", "crafts", "artesanato", "substantivo", "kræfts", "t13l4-s13"),
]

GRAMMAR = [
    G("g-direcoes", "Pedir e dar direções; transporte", 10, [
        T("**Pedir:** *Could you tell me how to get to…?* / *Excuse me, is this the right way to…?*\n\n**Dar** (imperativo): *Go straight*, *turn left/right*, *cross the street*, *take line three*, *get off at the fourth stop*, *transfer at…*\n\n**Lugar:** *opposite* (em frente a), *next to*, *on the corner*, *behind*.\n\n**Dinheiro:** no México, a moeda é o *peso* (plural *pesos*).\n\n**Tempo de viagem:** *It takes* + tempo: *It takes about twenty minutes by train.*"),
        EX("t13l4-s2"), EX("t13l4-s3"), EX("t13l4-s4"), EX("t13l4-s5"), EX("t13l4-s6"), EX("t13l4-s7"),
        WARN("✗ *It spends twenty minutes.* → ✓ *It takes twenty minutes.*\n\n✗ *Go straight two blocks and turn to left.* → ✓ *turn left*\n\n✗ *Get out at the fourth stop.* (de trem/ônibus) → ✓ *Get off at the fourth stop.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-mercado", "No mercado e drop off", 4, [
        T("*Drop off* = deixar alguém num lugar (de carro). *Pick up* = buscar. No mercado: *stall* (barraca), *vendor* (vendedor), *bargain* (pechinchar), *handmade* (feito à mão)."),
        EX("t13l4-s1"), EX("t13l4-s14"), EX("t13l4-s10"), EX("t13l4-s12"),
        CULT("Guadalajara tem linhas de trem urbano e de ônibus rápido, com passagem barata. Tlaquepaque, colada à cidade, é famosa por cerâmica, vidro soprado e artesanato. Nos mercados mexicanos, pechinchar com educação é normal."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Como pedir o caminho com educação?", "Escolha a opção certa.",
       ["Could you tell me how to get to the cathedral?", "Could you tell me how do I get to the cathedral?", "Where is cathedral, tell me?"], 0, "*how to get to*."),
    MC("e2", "grammar", "Complete a frase.", "It ___ about twenty minutes by train.", ["takes", "spends", "does"], 0, "Duração: *It takes*."),
    MC("e3", "grammar", "Complete a frase.", "Take line three and get ___ at the fourth stop.", ["off", "out", "down"], 0, "Descer do trem: *get off*."),
    FB("e4", "grammar", "Complete: \"Siga reto por duas quadras e vire à esquerda.\"", "Go [[1]] for two blocks and turn left.", [["straight"]], "*Go straight* = siga reto."),
    MC("e5", "grammar", "Complete a frase.", "The market is ___ the cathedral.", ["opposite", "across of", "front"], 0, "*Opposite* = em frente a."),
    MC("e6", "vocabulary", "O que significa *drop off*?", "Sam will drop us off downtown.", ["deixar alguém num lugar", "buscar alguém", "cair"], 0, "*Drop off* = deixar."),
    MC("e7", "vocabulary", "O que é *the fare*?", "The fare is only ten pesos.", ["o preço da passagem", "a parada", "a feira"], 0, "*Fare* = tarifa."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "In the market, you can ___ a little.", ["bargain", "transfer", "cross"], 0, "*Bargain* = pechinchar."),
    ORD("e9", "Monte a frase: \"O Sam vai deixar a gente no centro.\"", sentence="t13l4-s1", distractors=["out"]),
    LS("e10", "Qual frase você ouviu?", "t13l4-s16", "choose_text",
       ["Excuse me, is this the right way to the market?", "Excuse me, is the market open today?", "Excuse me, where is the train station?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t13l4-s8", "choose_translation",
       ["Você precisa fazer baldeação na próxima estação.", "Você precisa descer na próxima estação.", "A próxima estação está fechada."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t13l4-s4", "dictation", accept=["Cross the street at the light."], use=P),
]

LESSON = lesson(
    "intermediario-t13-l4", TOPIC, "Andando pela cidade",
    "Pedir e dar direções, usar o transporte público e fazer compras num mercado de artesanato, com o phrasal verb drop off.",
    ["Pedir direções com educação", "Dar direções com o imperativo e preposições de lugar",
     "Usar trem e ônibus numa cidade nova", "Comprar e pechinchar num mercado e usar drop off"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
