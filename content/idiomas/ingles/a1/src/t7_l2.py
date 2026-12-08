from alpha import *

TOPIC = "basico-t7"

SENTENCES = [
    S("t7l2-s1", "Rafa plays soccer on Saturday.", "O Rafa joga futebol no sábado.", highlight=["plays soccer"]),
    S("t7l2-s2", "Do you play tennis? No, I don't.", "Você joga tênis? Não, não jogo."),
    S("t7l2-s3", "Ben plays baseball with his team.", "O Ben joga beisebol com o time dele."),
    S("t7l2-s4", "Emma goes running in the park.", "A Emma corre no parque.", highlight=["goes running"], literal="A Emma vai correndo no parque."),
    S("t7l2-s5", "Linda does yoga every morning.", "A Linda faz ioga toda manhã.", highlight=["does yoga"]),
    S("t7l2-s6", "Sam plays the guitar.", "O Sam toca violão.", highlight=["plays the guitar"]),
    S("t7l2-s7", "Bia goes swimming on Saturday.", "A Bia nada no sábado.", highlight=["goes swimming"], literal="A Bia vai nadar no sábado."),
    S("t7l2-s8", "What's your favorite sport?", "Qual é o seu esporte favorito?"),
    S("t7l2-s9", "My favorite sport is soccer.", "O meu esporte favorito é o futebol."),
    S("t7l2-s10", "I go to the gym three times a week.", "Eu vou à academia três vezes por semana."),
    S("t7l2-s11", "Drawing is my hobby.", "Desenhar é o meu hobby."),
    S("t7l2-s12", "Do you have a hobby? Yes, I do.", "Você tem um hobby? Tenho, sim."),
    S("t7l2-s13", "Tom watches basketball on TV.", "O Tom assiste basquete na TV."),
]

SITUATIONS = [
    SIT("t7l2-d1", "Soccer ou football?",
        "Sábado à tarde, no café do Sam. O Rafa chega com uma bola debaixo do braço.",
        [
            L("t7l2-d1-1", "sam", "Rafa, what's your favorite sport?", "Rafa, qual é o seu esporte favorito?"),
            L("t7l2-d1-2", "rafa", "Soccer! I play soccer every Saturday in the park.", "Futebol! Eu jogo futebol todo sábado no parque.",
              note="O Rafa quase disse *I play football*. Nos EUA, *football* é o futebol americano; o nosso futebol é *soccer*."),
            L("t7l2-d1-3", "sam", "Nice! Here, football is American football.", "Legal! Aqui, football é o futebol americano."),
            L("t7l2-d1-4", "rafa", "Do you play soccer, Sam?", "Você joga futebol, Sam?"),
            L("t7l2-d1-5", "sam", "No, I don't. I play the guitar, and I go running on Monday.", "Não, não jogo. Eu toco violão e corro na segunda."),
            L("t7l2-d1-6", "rafa", "Do you play basketball?", "Você joga basquete?"),
            L("t7l2-d1-7", "sam", "No! You're tall. You play basketball!", "Não! Você é que é alto. Você que joga basquete!"),
        ], 2),
    SIT("t7l2-d2", "Ioga e natação",
        "Segunda de manhã, no escritório. A Emma e a Bia comparam os fins de semana.",
        [
            L("t7l2-d2-1", "emma", "Bia, do you play any sports?", "Bia, você pratica algum esporte?"),
            L("t7l2-d2-2", "bia", "I go swimming on Saturday. And you?", "Eu nado no sábado. E você?"),
            L("t7l2-d2-3", "emma", "I go running in the park, and I do yoga at home.", "Eu corro no parque e faço ioga em casa."),
            L("t7l2-d2-4", "bia", "Yoga? Linda does yoga every morning!", "Ioga? A Linda faz ioga toda manhã!"),
            L("t7l2-d2-5", "emma", "Does she? Nice!", "É mesmo? Que legal!", note="*Does she?* aqui é surpresa: \"é mesmo?\". A pergunta curta repete o auxiliar."),
        ], 2),
]

VOCAB = [
    V("v-play", "play", "jogar; tocar (instrumento); brincar", "verbo", "pleɪ", "t7l2-s1", note="3ª pessoa: *plays* (vogal antes do *y*, então só -s)."),
    V("v-sport", "sport", "esporte", "substantivo", "spɔːrt", "t7l2-s8", note="Começa com /s/ direto, sem \"e\": \"spórt\", não \"esport\"."),
    V("v-soccer", "soccer", "futebol", "substantivo", "ˈsɑːkɚ", "t7l2-s1", note="Nos EUA, *football* é o futebol americano. No Reino Unido, *football* é o nosso futebol."),
    V("v-basketball", "basketball", "basquete", "substantivo", "ˈbæskɪtbɑːl", "t7l2-s13"),
    V("v-baseball", "baseball", "beisebol", "substantivo", "ˈbeɪsbɑːl", "t7l2-s3", note="O esporte mais tradicional dos EUA. Chicago tem dois times: os Cubs e os White Sox."),
    V("v-tennis", "tennis", "tênis (o esporte)", "substantivo", "ˈtenɪs", "t7l2-s2", note="O calçado é *sneakers*."),
    V("v-go-swimming", "go swimming", "nadar, ir nadar", "expressão", "ɡoʊ ˈswɪmɪŋ", "t7l2-s7", note="*Swim* dobra o *m* no -ing: *swimming*."),
    V("v-go-running", "go running", "correr, ir correr", "expressão", "ɡoʊ ˈrʌnɪŋ", "t7l2-s4", note="*Run* dobra o *n* no -ing: *running*."),
    V("v-yoga", "yoga", "ioga", "substantivo", "ˈjoʊɡə", "t7l2-s5", note="Com *do*: *do yoga*."),
    V("v-gym", "gym", "academia (de ginástica)", "substantivo", "dʒɪm", "t7l2-s10", note="\"djím\". *Go to the gym* = ir à academia. *Academy* não tem esse sentido."),
    V("v-hobby", "hobby", "hobby, passatempo", "substantivo", "ˈhɑːbi", "t7l2-s12", note="Plural: *hobbies*. O *h* é aspirado."),
    V("v-guitar", "guitar", "violão; guitarra", "substantivo", "ɡɪˈtɑːr", "t7l2-s6", note="Sílaba forte no fim: \"gui-TÁR\". Instrumento leva *the*: *play the guitar*."),
]

GRAMMAR = [
    G("g-play-go-do", "Play, go ou do?", 6, [
        T("O português usa \"jogar\", \"praticar\" ou \"fazer\". O inglês escolhe o verbo pelo tipo de esporte:\n\n"
          "- **play** + jogos com bola ou adversário: *play soccer*, *play tennis*, *play video games*\n"
          "- **go** + atividade em -ing: *go swimming*, *go running*\n"
          "- **do** + atividades sem bola nem time: *do yoga*\n\n"
          "Para perguntar de modo geral: *Do you play any sports?*"),
        TB(["play", "go", "do"], [["soccer, tennis", "swimming", "yoga"], ["basketball, baseball", "running", "(exercícios em geral)"]]),
        EX("t7l2-s1"), EX("t7l2-s4"), EX("t7l2-s5"), EX("t7l2-s7"),
        WARN("- ✗ *I practice soccer.* (soa como \"treinar\") → ✓ *I play soccer.*\n- ✗ *I make yoga.* → ✓ *I do yoga.*\n- ✗ *I go to swimming.* → ✓ *I go swimming.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-play-the", "Play soccer × play the guitar", 4, [
        T("Esporte vem **sem** artigo: *play soccer*, *play tennis*. Instrumento musical vem **com the**: *play **the** guitar*. O mesmo verbo *play* serve para jogar e para tocar."),
        EX("t7l2-s6"), EX("t7l2-s9"),
        WARN("- ✗ *I play the soccer.* → ✓ *I play soccer.*\n- ✗ *I touch the guitar.* (\"tocar\" com a mão) → ✓ *I play the guitar.*"),
        CULT("Nos EUA, *football* é o futebol americano, e o nosso futebol é *soccer*. Em Chicago, os esportes da TV são o basquete (os Bulls), o beisebol (os Cubs e os White Sox) e o futebol americano (os Bears)."),
    ], practice=["e4", "e5", "e7"]),
    G("g-ing-dobra", "Grafia do -ing: swimming, running", 3, [
        T("Verbo curto que termina em **consoante + vogal + consoante** dobra a última letra antes do -ing: *swim → swi**mm**ing*, *run → ru**nn**ing*. "
          "Os outros seguem as regras da lição 1: *play → playing*, *dance → dancing*.\n\nO -ing também transforma o verbo em nome de atividade: ***Drawing** is my hobby.* (Desenhar é o meu hobby.)"),
        EX("t7l2-s11"), EX("t7l2-s10"),
        TIP("**Pronúncia:** *sport* e *Spanish* começam com /s/ seco, sem \"e\" antes: \"spórt\", não \"ispórt\". E *gym* começa com o som de *j* de *job*: \"djím\"."),
    ], practice=["e6", "e8"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Rafa ___ soccer on Saturday.", ["plays", "goes", "does"], 0),
    MC("e2", "grammar", "Complete a frase.", "Emma ___ running in the park.", ["goes", "plays", "does"], 0),
    MC("e3", "grammar", "Complete a frase.", "Linda ___ yoga every morning.", ["does", "plays", "goes"], 0),
    FB("e4", "grammar", "Complete: \"O Sam toca violão.\"", "Sam plays [[1]] guitar.", [["the"]], "Instrumento leva *the*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I play soccer.", "I play the soccer.", "I practice soccer."], 0),
    FB("e6", "grammar", "Complete com *swim*: \"A Bia nada no sábado.\"", "Bia goes [[1]] on Saturday.", [["swimming"]], "*Swim* dobra o *m*: *swimming*."),
    MC("e7", "vocabulary", "Nos EUA, como se chama o futebol que se joga no Brasil?", "the sport of Brazil", ["soccer", "football", "basketball"], 0),
    MC("e8", "vocabulary", "O que significa *gym*?", "I go to the gym.", ["academia", "piscina", "parque"], 0),
    ORD("e9", "Monte a pergunta: \"Qual é o seu esporte favorito?\"", sentence="t7l2-s8"),
    LS("e10", "Qual frase você ouviu?", "t7l2-s5", "choose_text",
       ["Linda does yoga every morning.", "Linda does yoga every evening.", "Linda goes running every morning."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l2-s10", "choose_translation",
       ["Eu vou à academia três vezes por semana.", "Eu vou à academia uma vez por semana.", "Eu jogo tênis três vezes por semana."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l2-s1", "dictation", accept=["Rafa plays soccer on Saturday."]),
    ORD("e13", "Monte a pergunta: \"Você tem um hobby? Tenho, sim.\"", sentence="t7l2-s12", use=P),
]

LESSON = lesson(
    "basico-t7-l2", TOPIC, "Esportes e hobbies",
    "Play, go ou do com cada esporte, play the guitar, soccer × football e a grafia do -ing que dobra a consoante.",
    ["Escolher entre play, go e do para esportes", "Falar de instrumentos com play the…", "Escrever swimming e running"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
