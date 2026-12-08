from alpha import *

TOPIC = "pre-intermediario-t8"
# integração: sentimentos, advérbios, possessivos, verbo + to/-ing, too/either
LEX = ["ran", "proud"]

POSTER = [
    "Chicago Marathon: Sunday, October 10.",
    "The race starts in Grant Park at 7:30 in the morning.",
    "Every runner must be at the start by 7:00.",
    "Family and friends: you mustn't walk in the street. The street is for the race.",
    "Bring a sign for your runner and help them finish!",
    "Every runner gets a medal at the end.",
]
PASSAGE_POSTER = " ".join(POSTER)

MESSAGE = [
    ("t8l6-d3-1", "Hi, everybody! Today I'm thirty years old.", "Oi, pessoal! Hoje faço trinta anos.", None),
    ("t8l6-d3-2", "Eleven days ago, I ran my first marathon.", "Onze dias atrás, eu corri a minha primeira maratona.", None),
    ("t8l6-d3-3", "I was scared at first, but I decided to enjoy every mile.", "No começo eu estava com medo, mas decidi curtir cada milha.", None),
    ("t8l6-d3-4", "In Pilsen, I saw your sign, and I was very happy.", "Em Pilsen, eu vi o cartaz de vocês e fiquei muito feliz.", None),
    ("t8l6-d3-5", "I wasn't the winner, but I got my medal!", "Não ganhei, mas peguei a minha medalha!", None),
    ("t8l6-d3-6", "Thank you for everything. You're the best friends!", "Obrigada por tudo. Vocês são os melhores amigos!", None),
    ("t8l6-d3-7", "Now I want to sleep for a week! Love, Emma.", "Agora quero dormir por uma semana! Beijos, Emma.", None),
]
PASSAGE_MESSAGE = " ".join(t for _, t, _, _ in MESSAGE)

SENTENCES = [
    S("t8l6-s1", "Congratulations! Well done!", "Parabéns! Muito bem!", highlight=["Congratulations"]),
    S("t8l6-s2", "We're very proud of you.", "Estamos muito orgulhosos de você.", highlight=["proud of"]),
    S("t8l6-s3", "The winner ran the marathon in about two hours.", "O vencedor correu a maratona em cerca de duas horas.", highlight=["winner"]),
    S("t8l6-s4", "It's a new record!", "É um recorde novo!"),
    S("t8l6-s5", "Emma ran her first marathon.", "A Emma correu a primeira maratona dela.", highlight=["ran"]),
    S("t8l6-s6", "She finished the race in four hours.", "Ela terminou a corrida em quatro horas."),
    S("t8l6-s7", "Ben and Lily made a sign for Emma.", "O Ben e a Lily fizeram um cartaz para a Emma."),
    S("t8l6-s8", "The race was very exciting. We were excited!", "A corrida foi muito empolgante. A gente estava animado!", highlight=["exciting", "excited"]),
    S("t8l6-s9", "She's running really well.", "Ela está correndo muito bem."),
    S("t8l6-s10", "Whose medal is this? It's hers!", "De quem é esta medalha? É dela!", highlight=["hers"]),
]

SITUATIONS = [
    SIT("t8l6-d1", "Em Pilsen, na milha 20",
        "Domingo, 10 de outubro, dia da Maratona de Chicago. A maratona passa por Pilsen, e a turma espera a Emma na rua do restaurante da família do Sam.",
        [
            L("t8l6-d1-1", "sam", "The marathon comes through Pilsen! My family's restaurant is on this street.", "A maratona passa por Pilsen! O restaurante da minha família fica nesta rua."),
            L("t8l6-d1-2", "tom", "Ben and Lily made a sign for Emma. Look: \"Go, Emma!\"", "O Ben e a Lily fizeram um cartaz para a Emma. Olha: \"Vai, Emma!\""),
            L("t8l6-d1-3", "bia", "There she is! Emma! Go, Emma!", "Lá está ela! Emma! Vai, Emma!"),
            L("t8l6-d1-4", "rafa", "She's running really well!", "Ela está correndo muito bem!"),
            L("t8l6-d1-5", "tom", "She looks tired, but she's smiling.", "Ela parece cansada, mas está sorrindo."),
            L("t8l6-d1-6", "bia", "Emma, you can do it! Only six miles!", "Emma, você consegue! Só mais seis milhas!"),
        ], 2),
    SIT("t8l6-d2", "Na chegada",
        "Uma hora depois, no Grant Park, a Emma encontra os amigos com a medalha no pescoço.",
        [
            L("t8l6-d2-1", "emma", "I did it! I finished the marathon in four hours!", "Consegui! Terminei a maratona em quatro horas!"),
            L("t8l6-d2-2", "rafa", "Congratulations! Well done!", "Parabéns! Muito bem!",
              note="O Rafa quase disse *Congratulation!* (✗). Em inglês, é sempre no plural: **Congratulations!**"),
            L("t8l6-d2-3", "tom", "We're very proud of you.", "Estamos muito orgulhosos de você.",
              note="*Proud* com **of**. ✗ *proud for you*."),
            L("t8l6-d2-4", "emma", "Thank you! I'm very tired, but I'm very happy.", "Obrigada! Estou muito cansada, mas muito feliz."),
            L("t8l6-d2-5", "bia", "Who was the winner?", "Quem ganhou?"),
            L("t8l6-d2-6", "emma", "A runner from Kenya. He ran the marathon in about two hours. It's a new record!", "Um corredor do Quênia. Ele correu a maratona em cerca de duas horas. É um recorde novo!"),
            L("t8l6-d2-7", "sam", "Two hours? I can't run for two minutes!", "Duas horas? Eu não consigo correr nem dois minutos!"),
            L("t8l6-d2-8", "rafa", "I can't either! But I want to learn. Next year, I'm going to run, too!", "Nem eu! Mas quero aprender. No ano que vem, eu também vou correr!"),
        ], 3),
    SIT("t8l6-d3", "A mensagem da Emma",
        "Quinta-feira, 21 de outubro. No dia em que faz 30 anos, a Emma manda uma mensagem para o grupo dos amigos. Ouça a leitura.",
        [L(i, "emma", t, tr, tts=tts) for i, t, tr, tts in MESSAGE], 2),
]

VOCAB = [
    V("v2-winner", "winner", "vencedor", "substantivo", "ˈwɪnər", "t8l6-s3", note="*Win* + *-er* (dobra o *n*)."),
    V("v2-record", "record", "recorde; registro", "substantivo", "ˈrekərd", "t8l6-s4", note="Substantivo com acento no começo: \"RÉ-kard\". O verbo (gravar) é \"ri-KÓRD\"."),
    V("v2-congratulations", "congratulations", "parabéns (por uma conquista)", "interjeição", "kənˌɡrætʃəˈleɪʃənz", "t8l6-s1",
      note="Sempre no plural. Para aniversário, *Happy birthday!*; *Congratulations* é para conquista."),
    V("v2-well-done", "Well done!", "Muito bem! Mandou bem!", "expressão", "ˌwel ˈdʌn", "t8l6-s1", note="Para elogiar um trabalho ou uma conquista."),
]

GRAMMAR = [
    G("g-revisao-t8", "Revisão do Tópico: sentimentos e jeitos de fazer", 7, [
        T("No dia da maratona, tudo do Tópico aparece junto. Lembre também do passado de *run*: **run – ran – run** (*Emma ran her first marathon*)."),
        TB(["Ponto", "Exemplo"],
           [["-ed × -ing", "The race was exciting. We were excited!"], ["advérbio", "She's running really well."],
            ["possessivo", "Whose medal is this? It's hers!"], ["verbo + to / -ing", "I decided to enjoy every mile."],
            ["too / either", "I can't run either."], ["proud of", "We're very proud of you."]]),
        EX("t8l6-s2"), EX("t8l6-s5"), EX("t8l6-s8"), EX("t8l6-s9"), EX("t8l6-s10"),
        WARN("✗ *Congratulation!* → ✓ *Congratulations!*\n\n✗ *I'm very proud for you.* → ✓ *I'm very proud of you.*"),
        CULT("Na Maratona de Chicago, mais de um milhão de pessoas vão para a rua torcer. A tradição é fazer cartazes (*signs*) com o nome do corredor e frases engraçadas. O percurso passa por 29 bairros, entre eles Pilsen."),
    ], practice=["e4", "e5", "e6", "e7", "e8"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o cartaz da maratona e responda.", "What time does the race start?", ["At 7:30.", "At 7:00.", "At 10:00."], 0,
       passage=PASSAGE_POSTER, expl="*The race starts in Grant Park at 7:30 in the morning.*"),
    MC("e2", "reading", "Leia o cartaz da maratona e responda.", "What mustn't family and friends do?", ["Walk in the street.", "Bring a sign.", "Stay in the park."], 0,
       passage=PASSAGE_POSTER, expl="*Family and friends: you mustn't walk in the street.*"),
    MC("e3", "reading", "Leia a mensagem da Emma e responda.", "How did Emma feel at first?", ["Scared.", "Bored.", "Angry."], 0,
       passage=PASSAGE_MESSAGE, expl="*I was scared at first, but I decided to enjoy every mile.*"),
    MC("e4", "grammar", "Complete.", "___! You finished the marathon!", ["Congratulations", "Congratulation", "Happy birthday"], 0, "Sempre no plural."),
    FB("e5", "grammar", "Complete com a preposição.", "We're very proud [[1]] you.", [["of"]], "*Proud* **of**."),
    MC("e6", "grammar", "Complete.", "The race was very ___.", ["exciting", "excited", "excite"], 0, "O que causa a emoção: **-ing**."),
    MC("e7", "grammar", "Complete.", "Whose medal is this? It's ___!", ["hers", "her", "the hers"], 0, "Pronome possessivo: **hers**."),
    MC("e8", "grammar", "Responda: \"I can't run for two minutes!\"", "Escolha a resposta.", ["I can't either!", "I can't too!", "Me too!"], 0,
       "Negativa: *either* ou *Me neither*."),
    MC("e9", "vocabulary", "O que significa *Well done!*?", "Congratulations! Well done!", ["Muito bem!", "Bem passado!", "Tudo bem?"], 0,
       "Para elogiar uma conquista."),
    MC("e10", "vocabulary", "O que é *the winner*?", "Who was the winner?", ["o vencedor", "o corredor", "o inverno"], 0, "*Winner* = vencedor."),
    LS("e11", "Qual frase você ouviu?", "t8l6-s2", "choose_text",
       ["We're very proud of you.", "We're very proud for you.", "We're very happy for you."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l6-s5", "dictation", accept=["Emma ran her first marathon."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t8-l6", TOPIC, "Integração: a Maratona de Chicago",
    "Revisão do Tópico no dia da maratona da Emma: a torcida em Pilsen, a chegada, o cartaz da prova e a mensagem dela nos 30 anos.",
    ["Usar sentimentos, advérbios e possessivos juntos", "Ler o cartaz de um evento",
     "Dar parabéns por uma conquista", "Entender uma mensagem narrada"],
    30, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
