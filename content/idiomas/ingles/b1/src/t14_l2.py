from alpha import *

TOPIC = "intermediario-t14"
LEX = ["although", "however", "even", "though", "nothing"]

SENTENCES = [
    S("t14l2-s1", "Although the apartment is bigger, it's far from work.", "Embora o apartamento seja maior, fica longe do trabalho.", highlight=["Although"]),
    S("t14l2-s2", "I love my studio, although it's very small.", "Eu adoro o meu studio, embora seja bem pequeno.", highlight=["although"]),
    S("t14l2-s3", "Even though it was raining, we walked to the station.", "Mesmo estando chovendo, fomos a pé até a estação.", highlight=["Even though"]),
    S("t14l2-s4", "The suburbs are quiet. However, there's nothing to do at night.", "O subúrbio é tranquilo. No entanto, não tem nada para fazer à noite.", highlight=["However"]),
    S("t14l2-s5", "The rent is cheaper. On the other hand, I'd need a car.", "O aluguel é mais barato. Por outro lado, eu precisaria de um carro.", highlight=["On the other hand"]),
    S("t14l2-s6", "Let's make a list of the pros and cons.", "Vamos fazer uma lista dos prós e contras."),
    S("t14l2-s7", "The biggest advantage is the space.", "A maior vantagem é o espaço."),
    S("t14l2-s8", "The only disadvantage is the noise.", "A única desvantagem é o barulho."),
    S("t14l2-s9", "One benefit of the job is the free lunch.", "Um benefício do emprego é o almoço grátis."),
    S("t14l2-s10", "The main drawback is the long commute.", "O principal ponto fraco é o trajeto longo até o trabalho."),
    S("t14l2-s11", "My commute is only fifteen minutes.", "O meu trajeto até o trabalho leva só quinze minutos.", tts="My commute is only fifteen minutes."),
    S("t14l2-s12", "I like the freedom of living alone.", "Eu gosto da liberdade de morar sozinho."),
    S("t14l2-s13", "She wants a stable job.", "Ela quer um emprego estável."),
    S("t14l2-s14", "The downside is that I'd see my friends less.", "O lado ruim é que eu veria menos os meus amigos."),
    S("t14l2-s15", "Even though Sam was tired, he opened the truck.", "Mesmo cansado, o Sam abriu o food truck.", highlight=["Even though"]),
    S("t14l2-s16", "It's expensive. However, it's worth it.", "É caro. No entanto, vale a pena.", highlight=["However"]),
]

SITUATIONS = [
    SIT("t14l2-d1", "Prós e contras",
        "Quinta-feira, 9 de novembro. Um amigo ofereceu ao Rafa um apartamento grande no subúrbio. Ele pede ajuda à Bia.",
        [
            L("t14l2-d1-1", "rafa", "Bia, I don't know what to do. Let's make a list of the pros and cons.", "Bia, não sei o que fazer. Vamos fazer uma lista dos prós e contras."),
            L("t14l2-d1-2", "bia", "OK. What's the biggest advantage?", "Tá. Qual é a maior vantagem?"),
            L("t14l2-d1-3", "rafa", "The space. It has two bedrooms and a yard. And the rent is cheaper.", "O espaço. Tem dois quartos e um quintal. E o aluguel é mais barato."),
            L("t14l2-d1-4", "bia", "Nice. On the other hand, you'd need a car, right?", "Legal. Por outro lado, você precisaria de um carro, né?"),
            L("t14l2-d1-5", "rafa", "Yes. That's the main drawback. My commute would be an hour. Now it's only fifteen minutes.", "Sim. Esse é o principal ponto fraco. O meu trajeto seria de uma hora. Hoje é só quinze minutos.", tts="Yes. That's the main drawback. My commute would be an hour. Now it's only fifteen minutes."),
            L("t14l2-d1-6", "bia", "And the suburbs are quiet. However, there's nothing to do at night.", "E o subúrbio é tranquilo. No entanto, não tem nada para fazer à noite."),
            L("t14l2-d1-7", "rafa", "Exactly. And the downside is that I'd see you all less. I love my studio, although it's very small.", "Exatamente. E o lado ruim é que eu veria menos vocês. Eu adoro o meu studio, embora seja bem pequeno."),
            L("t14l2-d1-8", "bia", "So the answer is easy. Stay in Pilsen!", "Então a resposta é fácil. Fica em Pilsen!"),
        ], 3),
    SIT("t14l2-d2", "Um emprego estável",
        "Sexta-feira, 10 de novembro. A Emma conta ao Tom sobre uma oferta de emprego numa revista.",
        [
            L("t14l2-d2-1", "emma", "A magazine about music offered me a job. It's a stable job with a good salary.", "Uma revista de música me ofereceu um emprego. É um emprego estável com um bom salário."),
            L("t14l2-d2-2", "tom", "Congratulations! Are you going to take it?", "Parabéns! Você vai aceitar?"),
            L("t14l2-d2-3", "emma", "I don't know. Although the salary is better, I'd lose my freedom. Now I write from anywhere.", "Não sei. Embora o salário seja melhor, eu perderia a minha liberdade. Hoje eu escrevo de qualquer lugar."),
            L("t14l2-d2-4", "tom", "One benefit of the magazine is health insurance, right?", "Um benefício da revista é o plano de saúde, né?"),
            L("t14l2-d2-5", "emma", "Yes, that's a big advantage. The only disadvantage is the office. It's five days a week!", "Sim, é uma grande vantagem. A única desvantagem é o escritório. São cinco dias por semana!"),
            L("t14l2-d2-6", "tom", "Even though it's hard, you should think about the future.", "Mesmo sendo difícil, você deveria pensar no futuro."),
            L("t14l2-d2-7", "emma", "You're right. I'll ask them for two days at home. It's a risk. However, it's worth it.", "Você tem razão. Vou pedir dois dias em casa. É um risco. No entanto, vale a pena."),
        ], 3),
]

VOCAB = [
    V("v3-pros-and-cons", "pros and cons", "prós e contras", "expressão", "ˌproʊz ən ˈkɑːnz", "t14l2-s6"),
    V("v3-on-the-other-hand", "on the other hand", "por outro lado", "expressão", "ɑːn ði ˈʌðɚ hænd", "t14l2-s5"),
    V("v3-advantage", "advantage", "vantagem", "substantivo", "ədˈvæntɪdʒ", "t14l2-s7"),
    V("v3-disadvantage", "disadvantage", "desvantagem", "substantivo", "ˌdɪsədˈvæntɪdʒ", "t14l2-s8"),
    V("v3-benefit", "benefit", "benefício, vantagem", "substantivo", "ˈbenəfɪt", "t14l2-s9"),
    V("v3-drawback", "drawback", "ponto fraco, inconveniente", "substantivo", "ˈdrɔːbæk", "t14l2-s10"),
    V("v3-commute", "commute", "trajeto diário (casa–trabalho)", "substantivo", "kəˈmjuːt", "t14l2-s11", note="Também verbo: *I commute by train.*"),
    V("v3-freedom", "freedom", "liberdade", "substantivo", "ˈfriːdəm", "t14l2-s12"),
    V("v3-stable", "stable", "estável", "adjetivo", "ˈsteɪbəl", "t14l2-s13"),
    V("v3-downside", "downside", "lado ruim, desvantagem", "substantivo", "ˈdaʊnsaɪd", "t14l2-s14"),
]

GRAMMAR = [
    G("g-contraste", "Contraste: although, even though, however, on the other hand", 10, [
        T("Para mostrar **contraste** (uma ideia contra a outra):"),
        TB(["Conector", "Como usar", "Exemplo"],
           [["although", "+ frase, no começo ou no meio", "Although the apartment is bigger, it's far from work."],
            ["even though", "como although, mais forte", "Even though it was raining, we walked."],
            ["However,", "começa uma nova frase", "The suburbs are quiet. However, there's nothing to do."],
            ["On the other hand,", "nova frase, compara dois lados", "The rent is cheaper. On the other hand, I'd need a car."]]),
        EX("t14l2-s1"), EX("t14l2-s2"), EX("t14l2-s3"), EX("t14l2-s4"), EX("t14l2-s5"), EX("t14l2-s15"),
        WARN("✗ *Although it's small, but I love it.* → ✓ *Although it's small, I love it.* (sem *but*)\n\n"
             "✗ *The rent is cheap, however I'd need a car.* → ✓ *The rent is cheap. However, I'd need a car.*\n\n"
             "Lembre: *nothing* = nada (*there's nothing to do*).\n\n*In spite of* e *despite* ficam para o B2: no B1, use *although* e *even though*."),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-pros-contras", "Prós e contras", 4, [
        T("Para pesar uma decisão: *pros and cons*, *advantage / disadvantage*, *benefit*, *drawback*, *downside*. *The main drawback is…* / *The biggest advantage is…*"),
        EX("t14l2-s6"), EX("t14l2-s7"), EX("t14l2-s10"), EX("t14l2-s16"),
        CULT("Nos EUA, muita gente troca a cidade pelo subúrbio por espaço e aluguel mais barato, mas paga com o *commute* longo de carro. Em Chicago, o trem (Metra e o L) ajuda quem mora longe."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Although it's small, I love it.", "Although it's small, but I love it.", "Although small, but I love it."], 0, "*Although* sem *but*."),
    MC("e2", "grammar", "Complete a frase.", "The suburbs are quiet. ___, there's nothing to do at night.", ["However", "Although", "Even though"], 0, "Nova frase: *However,*."),
    MC("e3", "grammar", "Complete a frase.", "___ it was raining, we walked to the station.", ["Even though", "However", "But"], 0, "*Even though* + frase."),
    FB("e4", "grammar", "Complete: \"Por outro lado, eu precisaria de um carro.\"", "On the other [[1]], I'd need a car.", [["hand"]], "*On the other hand*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["It's expensive. However, it's worth it.", "It's expensive, however it's worth it.", "However it's expensive, it's worth it."], 0, "*However,* começa nova frase."),
    MC("e6", "vocabulary", "O que significa *drawback*?", "The main drawback is the long commute.", ["ponto fraco", "vantagem", "desconto"], 0, "*Drawback* = ponto fraco."),
    MC("e7", "vocabulary", "O que é *a commute*?", "My commute is only fifteen minutes.", ["o trajeto até o trabalho", "o almoço", "o aluguel"], 0, "*Commute* = trajeto diário."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "She wants a ___ job.", ["stable", "downside", "freedom"], 0, "*Stable* = estável."),
    ORD("e9", "Monte a frase: \"Eu adoro o meu studio, embora seja bem pequeno.\"", sentence="t14l2-s2", distractors=["but"]),
    LS("e10", "Qual frase você ouviu?", "t14l2-s5", "choose_text",
       ["The rent is cheaper. On the other hand, I'd need a car.", "The rent is cheaper, and I have a car.", "The rent is more expensive. On the other hand, I have a car."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t14l2-s12", "choose_translation",
       ["Eu gosto da liberdade de morar sozinho.", "Eu não gosto de morar sozinho.", "Eu gosto de morar com amigos."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t14l2-s6", "dictation", accept=["Let's make a list of the pros and cons.", "Let us make a list of the pros and cons."], use=P),
]

LESSON = lesson(
    "intermediario-t14-l2", TOPIC, "Apesar disso",
    "Contraste com although, even though, however e on the other hand, e o vocabulário de prós e contras para pesar decisões.",
    ["Usar although e even though sem but", "Usar However e On the other hand em nova frase",
     "Pesar prós e contras", "Falar de vantagens e desvantagens"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
