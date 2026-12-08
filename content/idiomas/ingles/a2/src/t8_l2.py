from alpha import *

TOPIC = "pre-intermediario-t8"
# advérbios de modo: -ly, irregulares (well, fast, hard, late) e posição
LEX = ["+ly"]

SENTENCES = [
    S("t8l2-s1", "Slow down! You're driving too fast.", "Mais devagar! Você está dirigindo rápido demais.", highlight=["Slow down"]),
    S("t8l2-s2", "Emma runs very well.", "A Emma corre muito bem.", highlight=["very well"]),
    S("t8l2-s3", "Rafa speaks English well now.", "O Rafa fala inglês bem agora.", highlight=["speaks English well"]),
    S("t8l2-s4", "Please drive carefully.", "Por favor, dirija com cuidado.", highlight=["carefully"]),
    S("t8l2-s5", "I'm a slow runner. I run slowly.", "Sou um corredor lento. Eu corro devagar.", highlight=["slow", "slowly"]),
    S("t8l2-s6", "Sam answered the question quickly.", "O Sam respondeu à pergunta rapidinho.", highlight=["quickly"]),
    S("t8l2-s7", "You can find the park easily.", "Você encontra o parque com facilidade."),
    S("t8l2-s8", "I started the race badly.", "Eu comecei mal a corrida.", highlight=["badly"]),
    S("t8l2-s9", "Emma trains hard.", "A Emma treina pesado.", highlight=["hard"]),
    S("t8l2-s10", "I got up late, and I missed the bus.", "Acordei tarde e perdi o ônibus.", highlight=["late"]),
    S("t8l2-s11", "This race is good practice for the marathon.", "Esta corrida é um bom treino para a maratona."),
    S("t8l2-s12", "It's a quick race. You can finish it in thirty minutes.", "É uma corrida rápida. Dá para terminar em trinta minutos.", highlight=["quick"]),
]

SITUATIONS = [
    SIT("t8l2-d1", "Mais devagar!",
        "Sábado, 28 de agosto. A Emma vai correr uma prova curta no Lincoln Park, como treino para a maratona. A Bia e o Rafa vão junto no carro dela.",
        [
            L("t8l2-d1-1", "bia", "Emma, slow down! You're driving too fast.", "Emma, mais devagar! Você está dirigindo rápido demais."),
            L("t8l2-d1-2", "emma", "Sorry! The race starts at eight, and we're late.", "Desculpa! A corrida começa às oito, e a gente está atrasado."),
            L("t8l2-d1-3", "rafa", "Drive carefully, please. I want to see the race!", "Dirige com cuidado, por favor. Eu quero ver a corrida!"),
            L("t8l2-d1-4", "emma", "OK, OK. I'm driving slowly now.", "Tá, tá. Estou dirigindo devagar agora."),
            L("t8l2-d1-5", "bia", "Is this race hard?", "Esta corrida é difícil?"),
            L("t8l2-d1-6", "emma", "No, it's a quick race. It's good practice for the marathon.", "Não, é uma corrida rápida. É um bom treino para a maratona."),
            L("t8l2-d1-7", "rafa", "Do you run fast?", "Você corre rápido?"),
            L("t8l2-d1-8", "emma", "Not very fast. But I train hard. I run every morning.", "Não muito. Mas eu treino pesado. Corro todas as manhãs.",
              note="*Train* também é treinar. *Hard* aqui é advérbio (com esforço), igual ao adjetivo."),
        ], 2),
    SIT("t8l2-d2", "Depois da corrida",
        "Uma hora depois, a Emma cruza a linha de chegada.",
        [
            L("t8l2-d2-1", "rafa", "Emma runs very well!", "A Emma corre muito bem!",
              note="O Rafa quase disse *Emma runs very good* (✗). Para o verbo, o advérbio: **well**."),
            L("t8l2-d2-2", "bia", "Yes! She finished the race quickly.", "É! Ela terminou a corrida rapidinho."),
            L("t8l2-d2-3", "emma", "Thanks! But I started the race badly. I was too fast at first, and I got tired.", "Obrigada! Mas comecei mal. Fui rápido demais no começo e cansei."),
            L("t8l2-d2-4", "rafa", "Can you teach me? I'm a slow runner. I run slowly.", "Você pode me ensinar? Sou um corredor lento. Eu corro devagar."),
            L("t8l2-d2-5", "emma", "Sure. Start slowly, and then go a little faster.", "Claro. Comece devagar, e depois vá um pouco mais rápido."),
            L("t8l2-d2-6", "bia", "And Rafa speaks English well now. He's a hard worker!", "E o Rafa fala inglês bem agora. Ele se esforça muito!"),
            L("t8l2-d2-7", "rafa", "Thanks! I practice every day.", "Valeu! Eu pratico todo dia."),
        ], 2),
]

VOCAB = [
    V("v2-slow-down", "slow down", "ir mais devagar, desacelerar", "phrasal verb", "ˌsloʊ ˈdaʊn", "t8l2-s1",
      note="Item 40 da trilha. Também para a vida: *You work too much. Slow down!*", tags=["phrasal-verb"]),
    V("v2-slow", "slow", "lento, devagar", "adjetivo", "sloʊ", "t8l2-s5", note="Adjetivo: *a slow runner*. Advérbio: *run slowly*."),
    V("v2-slowly", "slowly", "devagar, lentamente", "advérbio", "ˈsloʊli", "t8l2-s5", note="*Slow* + *-ly*. Na fala, o americano também diz *Drive slow*."),
    V("v2-quick", "quick", "rápido", "adjetivo", "kwɪk", "t8l2-s12", note="*A quick question* = uma perguntinha. *Fast* é mais para velocidade."),
    V("v2-quickly", "quickly", "rapidamente, rapidinho", "advérbio", "ˈkwɪkli", "t8l2-s6", note="*Quick* + *-ly*."),
    V("v2-carefully", "carefully", "com cuidado", "advérbio", "ˈkerfəli", "t8l2-s4", note="*Careful* + *-ly*: dois *l*."),
    V("v2-easily", "easily", "facilmente, com facilidade", "advérbio", "ˈiːzəli", "t8l2-s7", note="*Easy* → *easily* (o *y* vira *i*)."),
    V("v2-badly", "badly", "mal", "advérbio", "ˈbædli", "t8l2-s8", note="*Bad* (adjetivo) × *badly* (advérbio): *a bad start* / *I started badly*."),
    V("v2-hard", "hard", "pesado, com esforço (advérbio)", "advérbio", "hɑːrd", "t8l2-s9",
      note="Igual ao adjetivo: *She trains hard*. Cuidado: *hardly* = quase não (outro sentido)."),
    V("v2-race", "race", "corrida (prova)", "substantivo", "reɪs", "t8l2-s8", note="*Run a race* = correr uma prova."),
    V("v2-practice", "practice", "treino, prática; praticar", "substantivo / verbo", "ˈpræktɪs", "t8l2-s11", note="Com *c* no americano, também como verbo: *I practice every day*."),
]

GRAMMAR = [
    G("g-adverbios", "Advérbios de modo: slowly, well, fast", 6, [
        T("O **adjetivo** descreve a pessoa ou a coisa; o **advérbio** descreve a ação (como?).\n\n"
          "- *I'm a **slow** runner.* (adjetivo) → *I run **slowly**.* (advérbio)\n\n"
          "A maioria se forma com **-ly**: *slow → slowly*, *quick → quickly*, *careful → carefully*, *bad → badly*. "
          "Com *y*, vira *-ily*: *easy → easily*."),
        TB(["Adjetivo", "Advérbio"],
           [["slow", "slowly"], ["quick", "quickly"], ["careful", "carefully"], ["easy", "easily"], ["bad", "badly"],
            ["good", "well"], ["fast", "fast"], ["hard", "hard"], ["late", "late"]]),
        EX("t8l2-s2"), EX("t8l2-s4"), EX("t8l2-s5"), EX("t8l2-s9"), EX("t8l2-s10"),
        WARN("Irregulares: *good → **well***; *fast*, *hard* e *late* não mudam.\n\n"
             "✗ *She runs very good.* → ✓ *She runs very well.*\n\n✗ *fastly* → ✓ *fast*"),
        TIP("*Hardly* não é o advérbio de *hard*: significa \"quase não\" (*I hardly sleep*). E *lately* = ultimamente."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-posicao-adverbio", "Onde vai o advérbio", 4, [
        T("O advérbio de modo vai **depois do verbo** ou **depois do objeto**, nunca entre o verbo e o objeto:\n\n"
          "- *Emma runs **well**.*\n"
          "- *Rafa speaks English **well**.* (verbo + objeto + advérbio)\n"
          "- *Sam answered the question **quickly**.*"),
        PAT("Advérbio no fim", "<sujeito>", "<verbo>", "<objeto>", "<advérbio>"),
        EX("t8l2-s3"), EX("t8l2-s6"),
        WARN("✗ *Rafa speaks very well English.* → ✓ *Rafa speaks English very well.*"),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete.", "I'm a slow runner. I run ___.", ["slowly", "slow", "slowlly"], 0, "Para a ação: advérbio, **slowly**."),
    MC("e2", "grammar", "Complete.", "Emma runs very ___.", ["well", "good", "goodly"], 0, "*Good* → **well**."),
    MC("e3", "grammar", "Complete.", "Please drive ___.", ["carefully", "careful", "carefuly"], 0, "*Careful* + *-ly* = **carefully** (dois *l*)."),
    FB("e4", "grammar", "Complete com o advérbio de *fast*.", "Emma runs very [[1]].", [["fast"]], "*Fast* não muda: ✗ *fastly*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Rafa speaks English well.", "Rafa speaks well English.", "Rafa well speaks English."], 0, "O objeto (*English*) vem antes do advérbio."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Sam answered the question quickly.", "Sam answered quickly the question.", "Sam quick answered the question."], 0, "Verbo + objeto + advérbio."),
    MC("e7", "vocabulary", "O que significa *slow down*?", "Slow down! You're driving too fast.", ["mais devagar", "abaixe", "pare"], 0,
       "*Slow down* = desacelerar."),
    MC("e8", "vocabulary", "O que significa *She trains hard*?", "Escolha o sentido.", ["Ela treina pesado.", "Ela quase não treina.", "Ela treina com dificuldade."], 0,
       "*Hard* = com esforço. *Hardly* = quase não."),
    MC("e9", "vocabulary", "O que é *a race*?", "I started the race badly.", ["uma corrida", "uma raça", "uma rua"], 0, "*Race* = prova de corrida."),
    ORD("e10", "Monte a frase: \"O Rafa fala inglês bem agora.\"", sentence="t8l2-s3", distractors=["good"]),
    LS("e11", "Qual frase você ouviu?", "t8l2-s1", "choose_text",
       ["Slow down! You're driving too fast.", "Slow down! You're driving very fast.", "Sit down! You're driving too fast."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l2-s9", "dictation", accept=["Emma trains hard."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t8-l2", TOPIC, "Devagar e com cuidado",
    "Advérbios de modo com -ly, os irregulares well, fast, hard e late, a posição do advérbio e o phrasal verb slow down.",
    ["Formar advérbios com -ly", "Usar well, fast, hard e late",
     "Colocar o advérbio depois do objeto", "Usar slow down"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
