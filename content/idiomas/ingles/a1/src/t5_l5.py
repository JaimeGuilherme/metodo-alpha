from alpha import *

TOPIC = "basico-t5"

SENTENCES = [
    S("t5l5-s1", "Emma is my friend.", "A Emma é minha amiga."),
    S("t5l5-s2", "Her favorite color is green.", "A cor favorita dela é verde.", highlight=["favorite color"]),
    S("t5l5-s3", "In her free time, she reads a lot.", "No tempo livre, ela lê muito.", highlight=["free time"]),
    S("t5l5-s4", "She's really nice.", "Ela é muito legal."),
    S("t5l5-s5", "Her life in Chicago is busy.", "A vida dela em Chicago é corrida."),
    S("t5l5-s6", "What's your favorite color?", "Qual é a sua cor favorita?"),
    S("t5l5-s7", "Does Emma have a lot of friends? Yes, she does.", "A Emma tem muitos amigos? Tem, sim.", note="*A lot of* = muitos, muitas (antes de substantivo)."),
]

PROFILE = [
    ("Emma Clark is my friend. She's twenty-nine, and she's an engineer.", "A Emma Clark é minha amiga. Ela tem vinte e nove anos e é engenheira."),
    ("She lives in a big house near the office.", "Ela mora numa casa grande perto do escritório."),
    ("She's tall, and she has long blond hair and blue eyes.", "Ela é alta e tem cabelo loiro comprido e olhos azuis."),
    ("She usually goes to work by bike, and she's always on time.", "Ela geralmente vai trabalhar de bicicleta e sempre chega na hora."),
    ("She works from Monday to Friday. She doesn't work on the weekend.", "Ela trabalha de segunda a sexta. Ela não trabalha no fim de semana."),
    ("In her free time, she reads a lot, and she goes out with friends on Friday night.", "No tempo livre, ela lê muito e sai com os amigos na sexta à noite."),
    ("She never watches TV.", "Ela nunca assiste TV."),
    ("Her favorite color is green. She's really nice!", "A cor favorita dela é verde. Ela é muito legal!"),
]

SITUATIONS = [
    SIT("t5l5-d1", "O perfil da Emma",
        "Texto narrado: a Bia escreve sobre a Emma para o mural de boas-vindas da equipe.",
        [L(f"t5l5-d1-{i + 1}", "bia", en, pt) for i, (en, pt) in enumerate(PROFILE)], 3),
    SIT("t5l5-d2", "O Rafa conhece a Emma",
        "Sexta à noite. O Rafa finalmente conhece a Emma, que o reconhece pela descrição da Bia.",
        [
            L("t5l5-d2-1", "emma", "Hi! You're Rafa! Bia's friend!", "Oi! Você é o Rafa! O amigo da Bia!"),
            L("t5l5-d2-2", "rafa", "Yes! Nice to meet you. You're Emma.", "Isso! Prazer. Você é a Emma."),
            L("t5l5-d2-3", "emma", "Nice to meet you, too. Rafa, what do you do?", "Prazer. Rafa, o que você faz?"),
            L("t5l5-d2-4", "rafa", "I'm an engineer. I work near the station.", "Sou engenheiro. Trabalho perto da estação."),
            L("t5l5-d2-5", "emma", "Oh, nice! I'm an engineer, too. How often do you go out?", "Ah, legal! Eu também sou engenheira. Com que frequência você sai?"),
            L("t5l5-d2-6", "rafa", "Not often. I'm always tired!", "Pouco. Estou sempre cansado!"),
            L("t5l5-d2-7", "rafa", "Does Bia work with you every day?", "A Bia trabalha com você todo dia?",
              note="O Rafa quase disse *Bia work with you?*. Pergunta sobre ela pede *Does*, com o verbo na forma básica."),
            L("t5l5-d2-8", "emma", "Yes, she does. She's always busy, and she's never late!", "Trabalha, sim. Ela está sempre ocupada e nunca se atrasa!"),
        ], 2),
]

VOCAB = [
    V("v-friend", "friend", "amigo, amiga", "substantivo", "frend", "t5l5-s1", note="Serve para homem e mulher. O *i* é mudo: \"frénd\"."),
    V("v-favorite", "favorite", "favorito, preferido", "adjetivo", "ˈfeɪvərɪt", "t5l5-s2", note="No Reino Unido, *favourite*. Sílaba forte na primeira: \"FÊI-və-rit\"."),
    V("v-free-time", "free time", "tempo livre", "expressão", "ˌfriː ˈtaɪm", "t5l5-s3", note="*Free* = livre; também \"grátis\"."),
    V("v-color", "color", "cor", "substantivo", "ˈkʌlɚ", "t5l5-s6", note="No Reino Unido, *colour*. As cores do T5-l3: *blue*, *green*, *red*…"),
    V("v-life", "life", "vida", "substantivo", "laɪf", "t5l5-s5", note="Plural irregular: *lives* /laɪvz/."),
    V("v-nice", "nice", "legal, simpático, agradável", "adjetivo", "naɪs", "t5l5-s4", note="O mesmo *nice* de *Nice to meet you* e de *Oh, nice!*"),
]

GRAMMAR = [
    G("g-perfil", "Escrever um perfil na 3ª pessoa", 5, [
        T("Um perfil junta tudo do Tópico 5 e do Tópico 4: quem a pessoa é (*She's an engineer*), onde mora, como é (*She has long blond hair*), a rotina na 3ª pessoa (*She works from Monday to Friday*) e a frequência (*She never watches TV*)."),
        EX("t5l5-s1"), EX("t5l5-s2"), EX("t5l5-s3"), EX("t5l5-s4"),
        WARN("Num texto sobre outra pessoa, o -s vai em **todos** os verbos: *she reads, she goes, she works*. E a negativa é *she doesn't work*, sem -s no verbo."),
    ], practice=["e1", "e2", "e3"]),
    G("g-favorite", "Qual é o seu favorito?", 3, [
        T("Para perguntar preferências: **What's your favorite…?** → *My favorite color is green.*"),
        EX("t5l5-s6"),
        CULT("Perfis curtos (*bio*) são comuns no trabalho nos EUA: no site da empresa, no crachá de boas-vindas ou no LinkedIn. O formato é este: profissão, cidade, rotina, um hobby e uma preferência."),
    ], practice=["e5"]),
]

PASSAGE = " ".join(en for en, _ in PROFILE)

EXERCISES = [
    FB("e1", "grammar", "Complete com *go*: \"Ela geralmente vai trabalhar de bicicleta.\"", "She usually [[1]] to work by bike.", [["goes"]]),
    FB("e2", "grammar", "Complete com *read*: \"No tempo livre, ela lê muito.\"", "In her free time, she [[1]] a lot.", [["reads"]]),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["She doesn't work on the weekend.", "She doesn't works on the weekend.", "She don't work on the weekend."], 0),
    MC("e4", "vocabulary", "O que significa *free time*?", "In her free time…", ["tempo livre", "tempo grátis", "hora certa"], 0),
    FB("e5", "vocabulary", "Complete: \"Qual é a sua cor favorita?\"", "What's your favorite [[1]]?", [["color", "colour"]]),
    MC("e6", "reading", "Leia o perfil e responda.", "How does Emma go to work?", ["She usually goes by bike.", "She always goes by car.", "She never goes to work."], 0, passage=PASSAGE),
    MC("e7", "reading", "Leia o perfil e responda.", "Does Emma watch TV?", ["No, she doesn't.", "Yes, she does.", "Yes, she watches."], 0, passage=PASSAGE,
       expl="*She never watches TV.* → *No, she doesn't.*"),
    MC("e8", "reading", "Leia o perfil e responda.", "What does Emma do in her free time?",
       ["She reads, and she goes out with friends.", "She watches TV.", "She works on the weekend."], 0, passage=PASSAGE),
    MC("e9", "reading", "Leia o perfil e responda.", "What's Emma's favorite color?", ["Green.", "Blue.", "Black."], 0, passage=PASSAGE),
    LS("e10", "Qual frase você ouviu?", "t5l5-d2-8", "choose_text",
       ["Yes, she does. She's always busy, and she's never late!", "Yes, she does. She's never busy, and she's always late!",
        "No, she doesn't. She's always busy, and she's never late!"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t5l5-s5", "choose_translation",
       ["A vida dela em Chicago é corrida.", "A vida dela em Chicago é feliz.", "A família dela mora em Chicago."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l5-s4", "dictation", accept=["She's really nice.", "She is really nice."], use=P),
]

LESSON = lesson(
    "basico-t5-l5", TOPIC, "Integração: o perfil da Emma",
    "O perfil da Emma escrito pela Bia e o primeiro encontro do Rafa com ela: tudo do Tópico 5 num texto e numa conversa.",
    ["Ler e escrever um perfil curto na 3ª pessoa", "Perguntar e dizer o favorito com What's your favorite…?",
     "Usar a 3ª pessoa, does/doesn't, a aparência e a frequência juntos"],
    25, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
