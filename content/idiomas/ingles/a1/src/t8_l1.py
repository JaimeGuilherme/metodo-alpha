from alpha import *

TOPIC = "basico-t8"

SENTENCES = [
    S("t8l1-s1", "I can swim.", "Eu sei nadar.", highlight=["can"], literal="Eu posso nadar."),
    S("t8l1-s2", "Bia can't drive.", "A Bia não sabe dirigir.", highlight=["can't"]),
    S("t8l1-s3", "Can you cook? Yes, I can.", "Você sabe cozinhar? Sei, sim."),
    S("t8l1-s4", "Sam can cook really well.", "O Sam cozinha muito bem.", highlight=["well"]),
    S("t8l1-s5", "Emma can ride a bike very well.", "A Emma anda muito bem de bicicleta."),
    S("t8l1-s6", "Rafa can run fast.", "O Rafa corre rápido.", literal="O Rafa consegue correr rápido."),
    S("t8l1-s7", "Linda can play the piano.", "A Linda sabe tocar piano."),
    S("t8l1-s8", "Can Tom ski? Yes, he can.", "O Tom sabe esquiar? Sabe, sim."),
    S("t8l1-s9", "I can speak English a little.", "Eu falo um pouco de inglês.", highlight=["a little"], literal="Eu consigo falar inglês um pouco."),
    S("t8l1-s10", "Sam speaks two languages.", "O Sam fala duas línguas."),
    S("t8l1-s11", "I can't paint, but I can draw.", "Eu não sei pintar, mas sei desenhar."),
    S("t8l1-s12", "Can you swim? No, I can't.", "Você sabe nadar? Não, não sei."),
]

SITUATIONS = [
    SIT("t8l1-d1", "Quem sabe cozinhar?",
        "Sábado de manhã, no café. A Emma e o Rafa conversam com o Sam no balcão.",
        [
            L("t8l1-d1-1", "emma", "Rafa, can you drive?", "Rafa, você sabe dirigir?"),
            L("t8l1-d1-2", "rafa", "Yes, I can. But I don't have a car in Chicago.", "Sei, sim. Mas não tenho carro em Chicago.",
              note="O Rafa quase disse *Yes, I know drive* (\"sei dirigir\"). Para habilidades, o inglês usa *can*: *I can drive.*"),
            L("t8l1-d1-3", "emma", "I can't drive! I go to work by bike.", "Eu não sei dirigir! Vou trabalhar de bicicleta."),
            L("t8l1-d1-4", "rafa", "Can you cook, Emma?", "Você sabe cozinhar, Emma?"),
            L("t8l1-d1-5", "emma", "A little. But Sam can cook really well.", "Um pouco. Mas o Sam cozinha muito bem."),
            L("t8l1-d1-6", "sam", "Yes, I can. My family has a restaurant!", "Sei, sim. A minha família tem um restaurante!"),
            L("t8l1-d1-7", "rafa", "Can you teach me?", "Você me ensina?"),
            L("t8l1-d1-8", "sam", "Yes, I can! Come to the restaurant on Sunday.", "Ensino, sim! Vem ao restaurante no domingo."),
        ], 2),
    SIT("t8l1-d2", "O piano da Linda",
        "Segunda à noite. A Bia escuta um piano no prédio e encontra a Linda no corredor.",
        [
            L("t8l1-d2-1", "bia", "Linda, can you play the piano?", "Linda, você sabe tocar piano?"),
            L("t8l1-d2-2", "linda", "Yes, I can. I play every evening. Can you?", "Sei, sim. Eu toco toda noite. E você?"),
            L("t8l1-d2-3", "bia", "No, I can't. And I can't sing!", "Não, não sei. E não sei cantar!"),
            L("t8l1-d2-4", "linda", "Ha! Can you draw?", "Rá! Você sabe desenhar?"),
            L("t8l1-d2-5", "bia", "Yes, I can. I'm a designer!", "Sei, sim. Sou designer!"),
        ], 2),
]

VOCAB = [
    V("v-swim", "swim", "nadar", "verbo", "swɪm", "t8l1-s1", note="*Go swimming* (T7) = ir nadar; *I can swim* = eu sei nadar."),
    V("v-drive", "drive", "dirigir", "verbo", "draɪv", "t8l1-s2", note="*Driver* (T2) = motorista. Nos EUA, muita gente tira a carteira aos 16 anos."),
    V("v-cook", "cook", "cozinhar", "verbo", "kʊk", "t8l1-s3", note="\"kuk\", com *oo* curto. Cozinheiro também é *cook*."),
    V("v-ride", "ride", "andar de (bicicleta, cavalo)", "verbo", "raɪd", "t8l1-s5", note="*Ride a bike* = andar de bicicleta. Para carro, *drive*."),
    V("v-run", "run", "correr", "verbo", "rʌn", "t8l1-s6", note="\"rân\". Com -ing: *running* (T7)."),
    V("v-paint", "paint", "pintar", "verbo", "peɪnt", "t8l1-s11", note="*Paint* = pintar (com tinta); *draw* = desenhar (T7)."),
    V("v-ski", "ski", "esquiar", "verbo", "skiː", "t8l1-s8", note="Começa com /s/ seco: \"skí\", não \"esquí\"."),
    V("v-piano", "piano", "piano", "substantivo", "piˈænoʊ", "t8l1-s7", note="Instrumento com *the*: *play the piano*. Sílaba forte no meio: \"pi-É-nou\"."),
    V("v-well", "well", "bem (o modo de fazer)", "advérbio", "wel", "t8l1-s4", note="*She cooks well* = ela cozinha bem. O *l* final soa como \"u\": \"uéu\"."),
    V("v-a-little", "a little", "um pouco", "expressão", "ə ˈlɪɾəl", "t8l1-s9", note="Vai no fim: *I can speak English a little.*"),
    V("v-fast", "fast", "rápido; rapidamente", "adjetivo / advérbio", "fæst", "t8l1-s6", note="Serve para os dois: *a fast car*, *run fast*."),
    V("v-language", "language", "língua, idioma", "substantivo", "ˈlæŋɡwɪdʒ", "t8l1-s10", note="\"LÉN-guidj\". *Tongue* é a língua do corpo."),
]

GRAMMAR = [
    G("g-can", "Can e can't + verbo base", 6, [
        T("**Can** expressa habilidade (\"saber\", \"conseguir\") e é igual para todas as pessoas: *I can*, *she can*, *they can*. "
          "A negativa é **can't** (= *cannot*). Depois de *can*, o verbo vem na **forma básica**: sem *to* e sem -s.\n\n"
          "Para saber fazer algo, o português usa \"saber\"; o inglês usa *can*: *Eu sei nadar* = *I can swim*."),
        PAT("Afirmativa", "<sujeito>", "can", "<verbo base>", "<resto>."),
        PAT("Negativa", "<sujeito>", "can't", "<verbo base>", "<resto>."),
        EX("t8l1-s1"), EX("t8l1-s2"), EX("t8l1-s4"),
        WARN("- ✗ *I can to swim.* → ✓ *I can swim.*\n- ✗ *He can swims.* → ✓ *He can swim.* (sem -s)\n- ✗ *I know swim.* (\"sei nadar\") → ✓ *I can swim.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-can-perguntas", "Can you…? e well / a little", 5, [
        T("Na pergunta, *can* vai antes do sujeito. **Não** se usa *do/does*. A resposta curta repete o *can*: **Yes, I can.** / **No, I can't.**\n\n"
          "Para dizer **como** você faz, use **well** (bem), **really well** (muito bem) ou **a little** (um pouco), no fim da frase."),
        PAT("Pergunta", "Can", "<sujeito>", "<verbo base>", "<resto>?"),
        EX("t8l1-s3"), EX("t8l1-s8"), EX("t8l1-s12"), EX("t8l1-s9"),
        WARN("- ✗ *Do you can swim?* → ✓ *Can you swim?*\n- ✗ *Yes, I can swim well very.* → ✓ *Yes, I can swim really well.*\n- *Good* é adjetivo (*a good cook*); *well* é o modo (*cooks well*): ✗ *She cooks good.*"),
    ], practice=["e4", "e5", "e6"]),
    G("g-can-pronuncia", "Escuta: can × can't", 4, [
        T("Na frase afirmativa, **can** é fraco e quase some: /kən/, \"kən\". O verbo depois dele é que leva a força: *I kən SWIM*.\n\n"
          "Na negativa, **can't** é forte, com vogal aberta: /kænt/, \"KÉNT\". O *t* final às vezes some, então a pista é a **força** e a vogal: "
          "*I KÉN(T) swim*.\n\nNa resposta curta, *can* é forte: *Yes, I KÉN.*"),
        TB(["Frase", "Como soa"], [["I can swim.", "ai kən SWIM"], ["I can't swim.", "ai KÉNT swim"], ["Yes, I can.", "iés, ai KÉN"]]),
        TIP("**Truque de escuta:** se o *can* soa curto e o verbo é que se destaca, é afirmativa. Se o *can* vem forte e aberto, é negativa."),
        CULT("Nos EUA, quase todo mundo dirige: a carteira (*driver's license*) sai aos 16 anos em muitos estados e funciona como documento de identidade. Em Chicago, dá para viver sem carro, com o *L*, os ônibus e as bicicletas."),
    ], practice=["e10", "e11"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I can ___.", ["swim", "to swim", "swims"], 0, "Depois de *can*, verbo base."),
    MC("e2", "grammar", "Complete a frase.", "Sam can ___ really well.", ["cook", "cooks", "to cook"], 0, "*Can* é igual para todas as pessoas; o verbo não ganha -s."),
    MC("e3", "grammar", "Como se diz \"Eu sei dirigir\"?", "Escolha a frase certa.", ["I can drive.", "I know drive.", "I know to drive."], 0),
    MC("e4", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.", ["Can you swim?", "Do you can swim?", "You can swim?"], 0),
    MC("e5", "grammar", "Alguém pergunta: *Can you ski?* Você não sabe. Responda.", "Can you ski?", ["No, I can't.", "No, I don't.", "No, I can't ski not."], 0),
    FB("e6", "grammar", "Complete: \"Eu falo um pouco de inglês.\"", "I can speak English a [[1]].", [["little"]]),
    MC("e7", "vocabulary", "O que significa *ride* em *ride a bike*?", "Emma can ride a bike.", ["andar de", "dirigir", "correr"], 0),
    MC("e8", "vocabulary", "Qual é a palavra para \"idioma\"?", "Sam speaks two ___.", ["languages", "tongues", "words"], 0),
    FB("e9", "vocabulary", "Complete com *well* ou *good*: \"O Sam cozinha muito bem.\"", "Sam can cook really [[1]].", [["well"]]),
    LS("e10", "Qual frase você ouviu? Preste atenção no *can*.", "t8l1-s2", "choose_text", ["Bia can't drive.", "Bia can drive.", "Bia can't dance."], 0,
       "*Can't* soa forte e aberto: \"KÉNT\"."),
    LS("e11", "Qual frase você ouviu? Preste atenção no *can*.", "t8l1-s1", "choose_text", ["I can swim.", "I can't swim.", "I can ski."], 0,
       "Na afirmativa, o *can* é fraco, e o verbo leva a força."),
    LS("e12", "Escreva a frase que você ouviu.", "t8l1-s7", "dictation", accept=["Linda can play the piano."]),
    ORD("e13", "Monte a frase: \"Eu não sei pintar, mas sei desenhar.\"", sentence="t8l1-s11", use=P),
]

LESSON = lesson(
    "basico-t8-l1", TOPIC, "Eu sei, eu consigo: can",
    "Can e can't para habilidades, perguntas com Can you…?, well e a little, e como ouvir a diferença entre can e can't.",
    ["Falar de habilidades com can e can't + verbo base", "Perguntar com Can you…? e responder Yes, I can / No, I can't",
     "Diferenciar can /kən/ e can't /kænt/ de ouvido"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
