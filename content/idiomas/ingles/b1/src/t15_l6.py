from alpha import *

TOPIC = "intermediario-t15"
LEX = []

SPEECH = [
    ("t15l6-d2-1", "A year ago, I had never given a presentation in English. This year, I gave five.",
     "Um ano atrás, eu nunca tinha feito uma apresentação em inglês. Este ano, fiz cinco.", None),
    ("t15l6-d2-2", "In March, Tom gave me a promotion, and I was so nervous that I couldn't sleep.",
     "Em março, o Tom me deu uma promoção, e eu fiquei tão nervosa que não conseguia dormir.", None),
    ("t15l6-d2-3", "While I was learning to lead a team, my friends were changing their lives too.",
     "Enquanto eu aprendia a liderar uma equipe, os meus amigos também estavam mudando de vida.", None),
    ("t15l6-d2-4", "Rafa found a new job, Linda retired, Emma finished a triathlon, and Sam opened a food truck with his family.",
     "O Rafa achou um emprego novo, a Linda se aposentou, a Emma terminou um triatlo, e o Sam abriu um food truck com a família.", None),
    ("t15l6-d2-5", "In the spring, I wondered what I would do if I went back to Brazil. In the end, I decided to stay.",
     "Na primavera, eu me perguntei o que faria se voltasse para o Brasil. No fim, decidi ficar.", None),
    ("t15l6-d2-6", "Chicago used to feel like a strange city. Now it feels like home, because you are here.",
     "Chicago costumava parecer uma cidade estranha. Agora parece a minha casa, porque vocês estão aqui.", None),
    ("t15l6-d2-7", "Next year, I'm going to take an English exam, and I'm sure we'll have many more stories to tell.",
     "No ano que vem, vou fazer uma prova de inglês, e tenho certeza de que vamos ter muito mais histórias para contar.", None),
]
PASSAGE_SPEECH = " ".join(t for _, t, _, _ in SPEECH)

SENTENCES = [
    S("t15l6-s1", "Happy birthday, Rafa! Welcome to your thirties!", "Feliz aniversário, Rafa! Bem-vindo aos trinta!"),
    S("t15l6-s2", "Make a wish before the candles go out.", "Faça um pedido antes de as velas apagarem."),
    S("t15l6-s3", "Here's to Rafa and to an amazing year!", "Um brinde ao Rafa e a um ano incrível!"),
    S("t15l6-s4", "This party is also a farewell to 2028.", "Esta festa também é uma despedida de 2028.", tts="This party is also a farewell to twenty twenty-eight."),
    S("t15l6-s5", "A year ago, I had never given a presentation in English.", "Um ano atrás, eu nunca tinha feito uma apresentação em inglês."),
    S("t15l6-s6", "Chicago used to feel like a strange city.", "Chicago costumava parecer uma cidade estranha."),
]

SITUATIONS = [
    SIT("t15l6-d1", "Os 30 anos do Rafa",
        "Terça-feira, 12 de dezembro, 19h. A festa pequena do Rafa, no studio dele em Pilsen. Todos chegaram.",
        [
            L("t15l6-d1-1", "sam", "Happy birthday, Rafa! Welcome to your thirties!", "Feliz aniversário, Rafa! Bem-vindo aos trinta!"),
            L("t15l6-d1-2", "rafa", "Thanks, Sam. I'm thirty today. I can't believe it! Ten years ago, I was a student in Belo Horizonte.", "Valeu, Sam. Faço trinta hoje. Não acredito! Dez anos atrás, eu era estudante em Belo Horizonte."),
            L("t15l6-d1-3", "linda", "And now you speak English, you cook, and you have a great job. If the Rafa of ten years ago saw you now, he would be proud.", "E agora você fala inglês, cozinha e tem um ótimo emprego. Se o Rafa de dez anos atrás te visse agora, ficaria orgulhoso."),
            L("t15l6-d1-4", "emma", "OK, cake time! Make a wish before the candles go out.", "Bom, hora do bolo! Faça um pedido antes de as velas apagarem."),
            L("t15l6-d1-5", "rafa", "I've made my wish. But I won't tell you, or it won't come true!", "Já fiz o meu pedido. Mas não vou contar, senão não se realiza!"),
            L("t15l6-d1-6", "tom", "This party is also a farewell to 2028. Bia, didn't you write something?", "Esta festa também é uma despedida de 2028. Bia, você não escreveu alguma coisa?", tts="This party is also a farewell to twenty twenty-eight. Bia, didn't you write something?"),
            L("t15l6-d1-7", "bia", "I did. Let me read it. It's about our year.", "Escrevi. Deixa eu ler. É sobre o nosso ano."),
        ], 4),
    SIT("t15l6-d2", "A retrospectiva da Bia",
        "Na mesma noite. A Bia lê para o grupo o texto que escreveu sobre o ano. Ouça e leia.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in SPEECH], 4),
    SIT("t15l6-d3", "Um brinde ao ano",
        "Depois do texto da Bia. Todos levantam os copos.",
        [
            L("t15l6-d3-1", "emma", "That was beautiful, Bia. I'm not crying. You're crying!", "Que lindo, Bia. Eu não estou chorando. Você que está!"),
            L("t15l6-d3-2", "rafa", "Here's to Rafa and to an amazing year!", "Um brinde ao Rafa e a um ano incrível!"),
            L("t15l6-d3-3", "sam", "And here's to next year. Same people, more stories!", "E um brinde ao ano que vem. As mesmas pessoas, mais histórias!"),
            L("t15l6-d3-4", "bia", "Cheers, everybody. Thank you for this year.", "Saúde, pessoal. Obrigada por este ano."),
        ], 3),
]

VOCAB = [
    V("v3-thirties", "thirties", "os trinta (idade, de 30 a 39)", "substantivo", "ˈθɝːtiz", "t15l6-s1", note="*in your thirties* = na casa dos trinta."),
    V("v3-make-a-wish", "make a wish", "fazer um pedido", "expressão", "ˌmeɪk ə ˈwɪʃ", "t15l6-s2"),
    V("v3-heres-to", "here's to", "um brinde a", "expressão", "ˈhɪrz tuː", "t15l6-s3"),
    V("v3-farewell", "farewell", "despedida", "substantivo", "ferˈwel", "t15l6-s4"),
]

GRAMMAR = [
    G("g-revisao-nivel", "Revisão final: o Nível inteiro num texto", 8, [
        T("A retrospectiva da Bia usa quase tudo o que você aprendeu no B1, em um só texto:"),
        TB(["Ferramenta do B1", "Exemplo do texto"],
           [["past perfect", "A year ago, I had never given a presentation in English."],
            ["so… that", "I was so nervous that I couldn't sleep."],
            ["past continuous", "While I was learning to lead a team, my friends were changing their lives."],
            ["2º condicional no passado", "I wondered what I would do if I went back to Brazil."],
            ["used to", "Chicago used to feel like a strange city."],
            ["futuros", "Next year, I'm going to take an English exam, and I'm sure we'll have…"]]),
        EX("t15l6-s5"), EX("t15l6-s6"),
        WARN("✗ *A year ago, I never gave a presentation before.* → ✓ *A year ago, I had never given a presentation.*\n\n✗ *Chicago use to feel like…* → ✓ *Chicago used to feel like…*\n\n"
             "✗ *Welcome to your thirty!* → ✓ *Welcome to your thirties!*"),
    ], practice=["e4", "e5", "e6"]),
    G("g-festa", "Festa e despedida do ano", 4, [
        T("No aniversário: *Make a wish before the candles go out.* No brinde: *Here's to…! / Cheers!* No fim do ano: *a farewell to 2028*."),
        EX("t15l6-s1"), EX("t15l6-s2"), EX("t15l6-s3"), EX("t15l6-s4"),
        CULT("Nos EUA, completar 30 anos é um marco, e muitos amigos brincam com *Welcome to your thirties!*. Em dezembro, as festas de aniversário se misturam com as *holiday parties* de fim de ano, e os brindes costumam celebrar o ano inteiro."),
    ], practice=["e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o texto da Bia e responda.", "What had Bia never done a year ago?",
       ["Given a presentation in English.", "Lived in Chicago.", "Cooked for her friends."], 0, passage=PASSAGE_SPEECH,
       expl="*A year ago, I had never given a presentation in English.*"),
    MC("e2", "reading", "Leia o texto da Bia e responda.", "What did Bia decide in the spring?",
       ["To stay in Chicago.", "To go back to Brazil.", "To change jobs."], 0, passage=PASSAGE_SPEECH,
       expl="*In the end, I decided to stay.*"),
    MC("e3", "reading", "Leia o texto da Bia e responda.", "Why does Chicago feel like home now?",
       ["Because her friends are there.", "Because she bought an apartment.", "Because the winter is shorter."], 0, passage=PASSAGE_SPEECH,
       expl="*Now it feels like home, because you are here.*"),
    MC("e4", "grammar", "Complete a frase.", "A year ago, I ___ never given a presentation in English.", ["had", "have", "was"], 0, "*Past perfect*: *had* + particípio."),
    MC("e5", "grammar", "Complete a frase.", "I was so nervous ___ I couldn't sleep.", ["that", "than", "so"], 0, "*so* + adjetivo + *that*."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Chicago used to feel like a strange city.", "Chicago use to feel like a strange city.", "Chicago was used to feel like a strange city."], 0, "Hábito/estado antigo: *used to*."),
    MC("e7", "vocabulary", "O que significa *make a wish*?", "Make a wish before the candles go out.", ["fazer um pedido", "fazer um bolo", "fazer um brinde"], 0, "*Make a wish* = fazer um pedido."),
    FB("e8", "vocabulary", "Complete: \"Um brinde ao Rafa!\"", "Here's [[1]] Rafa!", [["to"]], "*Here's to…*"),
    ORD("e9", "Monte a frase: \"Chicago costumava parecer uma cidade estranha.\"", sentence="t15l6-s6", distractors=["use"]),
    LS("e10", "Qual frase você ouviu?", "t15l6-s1", "choose_text",
       ["Happy birthday, Rafa! Welcome to your thirties!", "Happy birthday, Rafa! Welcome to your twenties!", "Happy New Year, Rafa! Welcome home!"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t15l6-s3", "choose_translation",
       ["Um brinde ao Rafa e a um ano incrível!", "Obrigado, Rafa, por um ano incrível!", "O Rafa teve um ano difícil."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t15l6-s5", "dictation", accept=["A year ago, I had never given a presentation in English.", "A year ago I had never given a presentation in English."], use=P),
]

LESSON = lesson(
    "intermediario-t15-l6", TOPIC, "Integração final: os 30 anos do Rafa",
    "Integração final do Nível: a festa de 30 anos do Rafa em 12 de dezembro e a retrospectiva narrada da Bia, que junta as ferramentas do B1 num só texto.",
    ["Entender um texto longo com os tempos do B1", "Reconhecer past perfect, used to, condicionais e futuros juntos",
     "Brindar e se despedir do ano", "Acompanhar uma conversa longa com o grupo"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
