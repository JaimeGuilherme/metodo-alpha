from alpha import *

TOPIC = "basico-t9"

SENTENCES = [
    S("t9l5-s1", "Sam is on vacation in Mexico.", "O Sam está de férias no México.", highlight=["on vacation"]),
    S("t9l5-s2", "I'm sitting on the beach.", "Estou sentado na praia."),
    S("t9l5-s3", "We're at a small hotel near the beach.", "A gente está num hotel pequeno perto da praia."),
    S("t9l5-s4", "The sea is really blue.", "O mar está muito azul."),
    S("t9l5-s5", "Have a good trip!", "Boa viagem!", literal="Tenha uma boa viagem!"),
    S("t9l5-s6", "Thanks for the postcard!", "Obrigado pelo cartão-postal!"),
]

POSTCARD = [
    ("Hi, Bia and Rafa!", "Oi, Bia e Rafa!"),
    ("I'm on vacation in Mexico with my family.", "Estou de férias no México com a minha família."),
    ("We're at a small hotel near the beach.", "A gente está num hotel pequeno perto da praia."),
    ("It's sunny and hot, and the sea is beautiful.", "Faz sol e calor, e o mar está lindo."),
    ("Right now, I'm sitting on the beach, and my cousins are swimming in the sea.", "Agora mesmo, estou sentado na praia, e os meus primos estão nadando no mar."),
    ("I'm not wearing a coat!", "Não estou de casaco!"),
    ("Is it snowing in Chicago?", "Está nevando em Chicago?"),
    ("See you in January! Sam.", "Até janeiro! Sam."),
]

SITUATIONS = [
    SIT("t9l5-d1", "O cartão-postal do Sam",
        "Texto narrado: o cartão-postal que o Sam manda do México em dezembro, quando volta para lá de férias.",
        [L(f"t9l5-d1-{i + 1}", "sam", en, pt) for i, (en, pt) in enumerate(POSTCARD)], 3),
    SIT("t9l5-d2", "Uma ligação de vídeo",
        "Sábado à tarde. O Sam liga por vídeo da praia; a Bia e o Rafa atendem do sofá, em Chicago.",
        [
            L("t9l5-d2-1", "sam", "Hi! Can you hear me?", "Oi! Vocês estão me ouvindo?"),
            L("t9l5-d2-2", "bia", "Yes, we can! Where are you?", "Estamos, sim! Onde você está?"),
            L("t9l5-d2-3", "sam", "I'm on the beach! Look! It's sunny, and the sea is really blue.", "Estou na praia! Olha! Está sol, e o mar está muito azul."),
            L("t9l5-d2-4", "rafa", "Wow! Here in Chicago, it's snowing, and it's really cold.", "Uau! Aqui em Chicago, está nevando e está muito frio.",
              note="O Rafa quase disse *Here is snowing* (\"aqui está nevando\"). O sujeito do clima é sempre *it*: *Here, **it's** snowing.*"),
            L("t9l5-d2-5", "sam", "What are you doing?", "O que vocês estão fazendo?"),
            L("t9l5-d2-6", "bia", "We're drinking coffee at home. Rafa is wearing his coat on the sofa!", "A gente está tomando café em casa. O Rafa está de casaco no sofá!"),
            L("t9l5-d2-7", "rafa", "It's twenty degrees, Sam! Twenty degrees Fahrenheit!", "Está fazendo vinte graus, Sam! Vinte graus Fahrenheit!"),
            L("t9l5-d2-8", "sam", "Ha! Here, it's eighty-five degrees.", "Rá! Aqui, está fazendo oitenta e cinco graus."),
            L("t9l5-d2-9", "bia", "Do you swim every day?", "Você nada todo dia?"),
            L("t9l5-d2-10", "sam", "Yes, I do! I love my vacation.", "Nado, sim! Eu adoro as minhas férias."),
            L("t9l5-d2-11", "rafa", "We need you at the café, Sam!", "A gente precisa de você no café, Sam!"),
            L("t9l5-d2-12", "sam", "Ha! See you in January!", "Rá! Até janeiro!"),
        ], 3),
]

VOCAB = [
    V("v-vacation", "vacation", "férias", "substantivo", "veɪˈkeɪʃən", "t9l5-s1", note="*On vacation* = de férias. No Reino Unido, *holiday*. Singular em inglês: *my vacation*."),
    V("v-beach", "beach", "praia", "substantivo", "biːtʃ", "t9l5-s2", note="*I* longo: \"bítch\". Na praia: *on the beach*."),
    V("v-hotel", "hotel", "hotel", "substantivo", "hoʊˈtel", "t9l5-s3", note="Sílaba forte no fim e *h* aspirado: \"hou-TÉL\"."),
    V("v-sea", "sea", "mar", "substantivo", "siː", "t9l5-s4", note="Soa igual a *see* (ver): \"sí\"."),
    V("v-trip", "trip", "viagem", "substantivo", "trɪp", "t9l5-s5", note="*Have a good trip!* = boa viagem! *Travel* (T7) é o verbo."),
    V("v-postcard", "postcard", "cartão-postal", "substantivo", "ˈpoʊstkɑːrd", "t9l5-s6"),
]

GRAMMAR = [
    G("g-postal", "Um cartão-postal: os dois presentes juntos", 6, [
        T("O cartão-postal e a ligação juntam o Tópico 9 inteiro:\n\n"
          "- **present continuous** para o que está acontecendo **agora**, na foto ou na tela: *I'm sitting on the beach.* *My cousins are swimming.*\n"
          "- **present simple** para o costume das férias: *Do you swim every day? Yes, I do.*\n"
          "- **it** no clima: *It's sunny and hot.* *Here, it's snowing.*\n- **verbos de estado** sem -ing: *I love my vacation.* *We need you!*"),
        EX("t9l5-s1"), EX("t9l5-s2"), EX("t9l5-s3"), EX("t9l5-s4"),
        WARN("- ✗ *I'm in vacations.* → ✓ *I'm on vacation.* (singular, com *on*)\n- ✗ *Here is snowing.* (o Rafa quase diz) → ✓ *Here, it's snowing.*\n- ✗ *I'm loving my vacation.* → ✓ *I love my vacation.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-video", "Na ligação de vídeo", 4, [
        T("Frases de toda ligação: **Can you hear me?** (vocês estão me ouvindo?) → *Yes, we can.* **Where are you?** **What are you doing?** "
          "E para despedir: **See you in January!** (até janeiro!) ou só *See you!*"),
        EX("t9l5-s5"), EX("t9l5-s6"),
        TIP("**Pronúncia:** *beach* tem *i* longo (\"bítch\"); com *i* curto, vira um palavrão. Estique a vogal com segurança."),
        CULT("Nos EUA, o fim de dezembro é época de viagem para a família: muita gente volta para a cidade dos pais no Natal. Quem tem família no México, como o Sam, costuma passar dezembro inteiro lá."),
    ], practice=["e9", "e10"]),
]

PASSAGE = " ".join(en for en, _ in POSTCARD)

EXERCISES = [
    MC("e1", "grammar", "Como se diz \"Estou de férias\"?", "Escolha a frase certa.", ["I'm on vacation.", "I'm in vacations.", "I'm on vacations."], 0),
    FB("e2", "grammar", "Complete com *sit*: \"Agora mesmo, estou sentado na praia.\"", "Right now, I'm [[1]] on the beach.", [["sitting"]]),
    MC("e3", "grammar", "Complete a frase.", "Here, ___ snowing.", ["it's", "is", "it"], 0),
    MC("e4", "reading", "Leia o cartão-postal do Sam e responda.", "Where is Sam?", ["In Mexico, near the beach.", "In Chicago, at the café.", "At a hotel in Chicago."], 0, passage=PASSAGE),
    MC("e5", "reading", "Leia o cartão-postal do Sam e responda.", "What's the weather like in Mexico?", ["It's sunny and hot.", "It's snowing.", "It's cold and windy."], 0, passage=PASSAGE),
    MC("e6", "reading", "Leia o cartão-postal do Sam e responda.", "What are Sam's cousins doing?", ["They're swimming in the sea.", "They're sitting on the beach.", "They're working at the hotel."], 0, passage=PASSAGE),
    MC("e7", "reading", "Leia o cartão-postal do Sam e responda.", "Is Sam wearing a coat?", ["No, he isn't.", "Yes, he is.", "No, he doesn't."], 0, passage=PASSAGE),
    MC("e8", "vocabulary", "O que significa *sea*?", "The sea is really blue.", ["mar", "céu", "praia"], 0),
    MC("e9", "vocabulary", "Um amigo vai viajar. O que você diz?", "Escolha a frase.", ["Have a good trip!", "Have a good travel!", "Good vacations!"], 0),
    LS("e10", "Qual frase você ouviu?", "t9l5-d2-4", "choose_text",
       ["Wow! Here in Chicago, it's snowing, and it's really cold.", "Wow! Here in Chicago, it's raining, and it's really cold.",
        "Wow! Here in Chicago, it snows, and it's really cold."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l5-d2-6", "choose_translation",
       ["A gente está tomando café em casa. O Rafa está de casaco no sofá!", "A gente toma café em casa todo dia. O Rafa dorme no sofá!",
        "A gente está no café. O Rafa está tirando o casaco!"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l5-s4", "dictation", accept=["The sea is really blue."]),
    ORD("e13", "Monte a frase: \"A gente está num hotel pequeno perto da praia.\"", sentence="t9l5-s3", use=P),
]

LESSON = lesson(
    "basico-t9-l5", TOPIC, "Integração: um cartão-postal das férias",
    "O cartão-postal do Sam, de férias no México, e a ligação de vídeo com a Bia e o Rafa em Chicago: present continuous, present simple, clima e roupas juntos.",
    ["Ler um cartão-postal com o present continuous", "Comparar o clima de dois lugares", "Usar as frases de uma ligação de vídeo"],
    25, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
