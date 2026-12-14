from alpha import *

TOPIC = "intermediario-t6"
LEX = ["unless"]

SENTENCES = [
    S("t6l3-s1", "If the client likes the design, we'll go to New York.", "Se o cliente gostar do design, a gente vai para Nova York.", highlight=["If the client likes", "we'll go"]),
    S("t6l3-s2", "If I lived in New York, I'd go to a museum every weekend.", "Se eu morasse em Nova York, iria a um museu todo fim de semana.", highlight=["If I lived", "I'd go"]),
    S("t6l3-s3", "We'll go to the lake unless it rains.", "A gente vai ao lago, a não ser que chova.", highlight=["unless it rains"]),
    S("t6l3-s4", "I'll call you as soon as I arrive.", "Eu te ligo assim que chegar.", highlight=["as soon as I arrive"]),
    S("t6l3-s5", "You won't get the job unless you apply.", "Você não vai conseguir o emprego se não se candidatar.", highlight=["unless you apply"]),
    S("t6l3-s6", "We wanted to eat Mexican food, but we ended up at a Brazilian restaurant.", "A gente queria comer comida mexicana, mas acabou num restaurante brasileiro.", highlight=["ended up"]),
    S("t6l3-s7", "If you don't hurry, you'll end up missing the train.", "Se você não se apressar, vai acabar perdendo o trem.", highlight=["end up missing"]),
    S("t6l3-s8", "It was a difficult choice.", "Foi uma escolha difícil."),
    S("t6l3-s9", "We have two options.", "Temos duas opções."),
    S("t6l3-s10", "Is it possible to change the date?", "É possível mudar a data?"),
    S("t6l3-s11", "There's a chance of rain on Saturday.", "Há chance de chuva no sábado."),
    S("t6l3-s12", "It's likely to rain tomorrow.", "É provável que chova amanhã."),
    S("t6l3-s13", "She accepted the offer.", "Ela aceitou a oferta."),
    S("t6l3-s14", "He refused to answer.", "Ele se recusou a responder."),
    S("t6l3-s15", "I'm considering a change of career.", "Estou pensando numa mudança de carreira.", literal="Estou considerando uma mudança de carreira."),
    S("t6l3-s16", "Moving to Chicago was a risk, but I don't regret it.", "Mudar para Chicago foi um risco, mas eu não me arrependo."),
]

SITUATIONS = [
    SIT("t6l3-d1", "Nova York?",
        "Segunda-feira, 24 de abril. A Bia conta ao Rafa uma novidade do projeto do app.",
        [
            L("t6l3-d1-1", "bia", "Guess what! If the client likes the design, we'll go to New York in May.", "Adivinha! Se o cliente gostar do design, a gente vai para Nova York em maio."),
            L("t6l3-d1-2", "rafa", "That's amazing! When will you know?", "Que incrível! Quando você vai saber?"),
            L("t6l3-d1-3", "bia", "On Friday. I'll call you as soon as I hear from Mr. Clark.", "Na sexta. Eu te ligo assim que tiver notícia do Mr. Clark."),
            L("t6l3-d1-4", "rafa", "Is it likely?", "É provável?"),
            L("t6l3-d1-5", "bia", "I think so. Unless he hates the colors!", "Acho que sim. A não ser que ele odeie as cores!"),
            L("t6l3-d1-6", "rafa", "If I lived in New York, I'd go to a museum every weekend.", "Se eu morasse em Nova York, iria a um museu todo fim de semana."),
            L("t6l3-d1-7", "bia", "And if you had my salary, you'd eat in restaurants every night.", "E se você tivesse o meu salário, comeria em restaurante toda noite."),
            L("t6l3-d1-8", "rafa", "Very funny. Bring me something from New York if you go.", "Muito engraçado. Me traz alguma coisa de Nova York se você for."),
        ], 3),
    SIT("t6l3-d2", "Os planos do fim de semana",
        "Quarta-feira, 26 de abril. A Emma convida a Linda para um passeio no sábado.",
        [
            L("t6l3-d2-1", "emma", "Linda, Sam and I are going to the lake on Saturday. Do you want to come?", "Linda, o Sam e eu vamos ao lago no sábado. Quer vir?"),
            L("t6l3-d2-2", "linda", "I'd love to. But is there a chance of rain?", "Eu adoraria. Mas não tem chance de chuva?"),
            L("t6l3-d2-3", "emma", "Yes. We'll go unless it rains a lot.", "Tem. A gente vai, a não ser que chova muito."),
            L("t6l3-d2-4", "linda", "And if it rains?", "E se chover?"),
            L("t6l3-d2-5", "emma", "Then we'll probably end up at a café, like last time.", "Aí a gente provavelmente vai acabar numa cafeteria, como da outra vez."),
            L("t6l3-d2-6", "linda", "Are you going to run?", "Vocês vão correr?"),
            L("t6l3-d2-7", "emma", "Sam and I are. You could walk with us. It's your choice.", "O Sam e eu, sim. Você poderia caminhar com a gente. Você escolhe."),
            L("t6l3-d2-8", "linda", "If I were thirty years younger, I'd run with you!", "Se eu tivesse trinta anos a menos, eu correria com vocês!"),
            L("t6l3-d2-9", "emma", "I'll pick you up as soon as I leave home. About eight?", "Eu te pego assim que sair de casa. Lá pelas oito?"),
        ], 3),
]

VOCAB = [
    V("v3-end-up", "end up", "acabar (indo parar, fazendo algo sem planejar)", "phrasal verb", "ˌend ˈʌp", "t6l3-s6",
      note="*End up* + lugar (*ended up at a café*) ou + -ing (*end up missing the train*).", tags=["phrasal-verb"]),
    V("v3-choice", "choice", "escolha", "substantivo", "tʃɔɪs", "t6l3-s8", note="Verbo: *choose* (A2). *It's your choice* = você escolhe."),
    V("v3-option", "option", "opção", "substantivo", "ˈɑːpʃən", "t6l3-s9"),
    V("v3-possible", "possible", "possível", "adjetivo", "ˈpɑːsəbəl", "t6l3-s10", note="O contrário é *impossible* (T3-l1)."),
    V("v3-chance", "chance", "chance, possibilidade", "substantivo", "tʃæns", "t6l3-s11"),
    V("v3-likely", "likely", "provável", "adjetivo", "ˈlaɪkli", "t6l3-s12", note="*It's likely to rain* = é provável que chova. Não é advérbio, apesar do *-ly*."),
    V("v3-accept", "accept", "aceitar", "verbo", "əkˈsept", "t6l3-s13"),
    V("v3-refuse", "refuse", "recusar(-se)", "verbo", "rɪˈfjuːz", "t6l3-s14", note="*Refuse to do something*."),
    V("v3-consider", "consider", "considerar, pensar em", "verbo", "kənˈsɪdɚ", "t6l3-s15"),
    V("v3-career", "career", "carreira", "substantivo", "kəˈrɪr", "t6l3-s15", note="Pronúncia: a força vai no fim, \"ca-RÍR\"."),
    V("v3-risk", "risk", "risco", "substantivo", "rɪsk", "t6l3-s16"),
    V("v3-regret", "regret", "arrepender-se de, lamentar", "verbo", "rɪˈɡret", "t6l3-s16", note="*I don't regret it* = não me arrependo."),
]

GRAMMAR = [
    G("g-primeiro-segundo", "Real ou imaginário? 1º × 2º condicional", 7, [
        T("A diferença entre os dois condicionais está em **quanto você acredita** que aquilo vai acontecer:\n\n"
          "- **1º condicional** (A2): algo **real e possível** → *If* + presente, *will* + verbo\n"
          "- **2º condicional** (T6-l1): algo **imaginário ou improvável** → *If* + passado, *would* + verbo"),
        TB(["Real (1º)", "Imaginário (2º)"],
           [["If the client likes the design, we'll go to New York.", "If I lived in New York, I'd go to a museum every weekend."],
            ["If it rains, we'll go to a café.", "If I were thirty years younger, I'd run with you."]]),
        EX("t6l3-s1"), EX("t6l3-s2"),
        T("A Bia acredita que o cliente vai gostar (real). O Rafa sabe que não mora em Nova York (imaginário)."),
    ], practice=["e1", "e2", "e5"]),
    G("g-unless-as-soon-as", "Unless e as soon as", 6, [
        T("Duas conjunções que funcionam como o *if* do 1º condicional:\n\n"
          "- **unless** = *if… not* (a não ser que, se não): *We'll go **unless** it rains.* = *We'll go if it doesn't rain.*\n"
          "- **as soon as** = assim que: *I'll call you **as soon as** I arrive.*\n\n"
          "Depois das duas, use o **presente**, mesmo falando do futuro."),
        PAT("Estrutura", "<resultado com will>", "unless / as soon as", "<sujeito>", "<presente>"),
        EX("t6l3-s3"), EX("t6l3-s4"), EX("t6l3-s5"), EX("t6l3-s7"),
        WARN("✗ *We'll go unless it doesn't rain.* → ✓ *We'll go unless it rains.* (*unless* já é negativo)\n\n"
             "✗ *I'll call you as soon as I will arrive.* → ✓ *I'll call you as soon as I arrive.*"),
    ], practice=["e3", "e4", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Situação real e possível. Complete.", "If the client likes the design, we ___ to New York.", ["will go", "would go", "went"], 0, "Real: 1º condicional, *will*."),
    MC("e2", "grammar", "Situação imaginária. Complete.", "If I lived in New York, I ___ to a museum every weekend.", ["would go", "will go", "go"], 0, "Imaginário: *would*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["We'll go to the lake unless it rains.", "We'll go to the lake unless it doesn't rain.", "We'll go to the lake unless it will rain."], 0, "*Unless* já é negativo e vem com presente."),
    FB("e4", "grammar", "Complete: \"Eu te ligo assim que chegar.\"", "I'll call you as soon as I [[1]].", [["arrive"]], "Depois de *as soon as*: presente."),
    MC("e5", "grammar", "Qual frase fala de algo imaginário?", "Escolha a frase no 2º condicional.",
       ["If I were thirty years younger, I'd run with you.", "If it rains, we'll go to a café.", "I'll call you as soon as I arrive."], 0, "Passado + *would*: imaginário."),
    MC("e6", "vocabulary", "O que significa *end up* nesta frase?", "We ended up at a Brazilian restaurant.", ["acabamos indo parar", "terminamos de comer", "saímos cedo"], 0,
       "*End up* = acabar (sem ter planejado)."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "It's ___ to rain tomorrow.", ["likely", "possible", "chance"], 0, "*It's likely to* = é provável que."),
    MC("e8", "vocabulary", "O que significa *regret*?", "Moving to Chicago was a risk, but I don't regret it.", ["arrepender-se", "lembrar", "recusar"], 0, "*Regret* = arrepender-se."),
    ORD("e9", "Monte a frase: \"Você não vai conseguir o emprego se não se candidatar.\"", sentence="t6l3-s5", distractors=["don't"]),
    LS("e10", "Qual frase você ouviu?", "t6l3-s13", "choose_text",
       ["She accepted the offer.", "She refused the offer.", "She expected the offer."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l3-s15", "choose_translation",
       ["Estou pensando numa mudança de carreira.", "Estou pensando numa mudança de casa.", "Mudei de carreira no ano passado."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l3-s9", "dictation", accept=["We have two options."], use=P),
]

LESSON = lesson(
    "intermediario-t6-l3", TOPIC, "Real ou imaginário?",
    "A diferença entre o 1º e o 2º condicional, as conjunções unless e as soon as com o presente, o vocabulário de decisões e escolhas, e o phrasal verb end up.",
    ["Escolher entre o 1º e o 2º condicional", "Usar unless e as soon as com o presente",
     "Falar de escolhas, chances e riscos", "Usar end up para resultados não planejados"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
