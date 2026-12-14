from alpha import *

TOPIC = "intermediario-t10"
LEX = []

SENTENCES = [
    S("t10l1-s1", "The movie was absolutely fantastic!", "O filme foi absolutamente fantástico!", highlight=["absolutely fantastic"]),
    S("t10l1-s2", "The ending was really awful.", "O final foi horrível mesmo.", highlight=["really awful"]),
    S("t10l1-s3", "I'm absolutely exhausted after that movie.", "Estou absolutamente exausto depois desse filme.", highlight=["absolutely exhausted"]),
    S("t10l1-s4", "The first episode was very good, but the second was brilliant.", "O primeiro episódio foi muito bom, mas o segundo foi genial.", highlight=["very good", "brilliant"]),
    S("t10l1-s5", "I'm starving. Let's eat after the movie.", "Estou morrendo de fome. Vamos comer depois do filme."),
    S("t10l1-s6", "He was furious when the show ended.", "Ele ficou furioso quando o seriado acabou."),
    S("t10l1-s7", "Did you read the review?", "Você leu a crítica?"),
    S("t10l1-s8", "The plot is a bit strange.", "O enredo é um pouco estranho."),
    S("t10l1-s9", "The main actor is from Chicago.", "O ator principal é de Chicago."),
    S("t10l1-s10", "It's a scary movie. Don't watch it alone.", "É um filme de terror. Não assista sozinho.", literal="É um filme assustador."),
    S("t10l1-s11", "The tickets sold out in one hour.", "Os ingressos esgotaram em uma hora.", highlight=["sold out"]),
    S("t10l1-s12", "The concert is sold out.", "O show está esgotado."),
    S("t10l1-s13", "The hotel room was tiny, but the view was amazing.", "O quarto do hotel era minúsculo, mas a vista era incrível."),
    S("t10l1-s14", "It was really good. I loved it.", "Foi muito bom mesmo. Adorei."),
    S("t10l1-s15", "The music in the movie is absolutely brilliant.", "A música do filme é absolutamente genial."),
    S("t10l1-s16", "Was it good or bad? Give it a number from one to ten.", "Foi bom ou ruim? Dê uma nota de um a dez.", tts="Was it good or bad? Give it a number from one to ten."),
]

SITUATIONS = [
    SIT("t10l1-d1", "Depois do cinema",
        "Sexta-feira, 1º de setembro, à noite. A Bia e o Rafa saem do cinema no centro.",
        [
            L("t10l1-d1-1", "bia", "So? What did you think? I thought it was absolutely fantastic!", "E aí? O que você achou? Eu achei absolutamente fantástico!"),
            L("t10l1-d1-2", "rafa", "Really? I thought the plot was a bit strange.", "Sério? Eu achei o enredo um pouco estranho."),
            L("t10l1-d1-3", "bia", "Strange? It was brilliant! And the main actor was amazing.", "Estranho? Foi genial! E o ator principal foi incrível."),
            L("t10l1-d1-4", "rafa", "He was good, I agree. But the ending was really awful.", "Ele foi bom, concordo. Mas o final foi horrível mesmo."),
            L("t10l1-d1-5", "bia", "You always hate the ending! Emma's review said it was the best movie of the year.", "Você sempre odeia o final! A crítica da Emma disse que é o melhor filme do ano."),
            L("t10l1-d1-6", "rafa", "Emma writes reviews now?", "A Emma escreve críticas agora?"),
            L("t10l1-d1-7", "bia", "Yes, for a small music and movie website. Anyway, I'm starving.", "Sim, para um site pequeno de música e cinema. Enfim, estou morrendo de fome."),
            L("t10l1-d1-8", "rafa", "Me too. And I'm absolutely exhausted. Two and a half hours!", "Eu também. E estou absolutamente exausto. Duas horas e meia!"),
            L("t10l1-d1-9", "bia", "OK. Tacos at Sam's, and you can tell me all the things you didn't like.", "Tá. Tacos no Sam, e você me conta tudo o que não gostou."),
        ], 3),
    SIT("t10l1-d2", "Ingressos esgotados",
        "Segunda-feira, 4 de setembro, feriado do Dia do Trabalho. A Emma liga para o Sam com uma notícia.",
        [
            L("t10l1-d2-1", "emma", "Sam, the tickets for the festival in Grant Park sold out in one hour!", "Sam, os ingressos do festival no Grant Park esgotaram em uma hora!"),
            L("t10l1-d2-2", "sam", "Oh no. Did you get any?", "Ah, não. Você conseguiu algum?"),
            L("t10l1-d2-3", "emma", "Yes! I got six. The website pays for my ticket, because I'm writing a review.", "Sim! Comprei seis. O site paga o meu ingresso, porque vou escrever uma crítica."),
            L("t10l1-d2-4", "sam", "That's absolutely brilliant! When is it?", "Que absolutamente genial! Quando é?"),
            L("t10l1-d2-5", "emma", "Saturday, September 23. My favorite band is playing.", "Sábado, 23 de setembro. A minha banda favorita vai tocar.", tts="Saturday, September twenty-third. My favorite band is playing."),
            L("t10l1-d2-6", "sam", "My cousin wanted tickets too. He'll be furious when he hears it's sold out.", "O meu primo também queria ingressos. Ele vai ficar furioso quando souber que esgotou."),
            L("t10l1-d2-7", "emma", "Sorry, these are for us. Bia, Rafa, Tom, Linda, you, and me.", "Desculpa, estes são para a gente. A Bia, o Rafa, o Tom, a Linda, você e eu."),
            L("t10l1-d2-8", "sam", "Linda at a rock festival? That will be really fantastic.", "A Linda num festival de rock? Isso vai ser fantástico mesmo."),
        ], 3),
]

VOCAB = [
    V("v3-sell-out", "sell out", "esgotar (ingressos, produtos)", "phrasal verb", "ˌsel ˈaʊt", "t10l1-s11",
      note="*The tickets sold out* = os ingressos esgotaram. *It's sold out* = está esgotado.", tags=["phrasal-verb"]),
    V("v3-absolutely", "absolutely", "absolutamente, totalmente", "advérbio", "ˌæbsəˈluːtli", "t10l1-s1", note="Sozinho, *Absolutely!* = Com certeza!"),
    V("v3-fantastic", "fantastic", "fantástico", "adjetivo", "fænˈtæstɪk", "t10l1-s1"),
    V("v3-awful", "awful", "horrível, péssimo", "adjetivo", "ˈɔːfəl", "t10l1-s2"),
    V("v3-brilliant", "brilliant", "genial, brilhante", "adjetivo", "ˈbrɪljənt", "t10l1-s4"),
    V("v3-starving", "starving", "morrendo de fome", "adjetivo", "ˈstɑːrvɪŋ", "t10l1-s5", note="Extremo de *hungry*."),
    V("v3-furious", "furious", "furioso", "adjetivo", "ˈfjʊriəs", "t10l1-s6", note="Extremo de *angry*."),
    V("v3-review", "review", "crítica, resenha", "substantivo", "rɪˈvjuː", "t10l1-s7", note="Também é avaliação de cliente: *online reviews*."),
    V("v3-plot", "plot", "enredo, trama", "substantivo", "plɑːt", "t10l1-s8"),
    V("v3-actor", "actor", "ator", "substantivo", "ˈæktɚ", "t10l1-s9", note="Feminino: *actress*, mas hoje muitas atrizes preferem *actor*."),
    V("v3-scary", "scary", "assustador", "adjetivo", "ˈskeri", "t10l1-s10", note="*A scary movie* = um filme de terror."),
    V("v3-episode", "episode", "episódio", "substantivo", "ˈepɪsoʊd", "t10l1-s4"),
]

GRAMMAR = [
    G("g-adjetivos-extremos", "Adjetivos extremos + absolutely / really", 9, [
        T("Alguns adjetivos já são **extremos**: *fantastic* (= muito bom), *awful* (= muito ruim), *exhausted* (= muito cansado). Eles não aceitam *very*.\n\n"
          "- adjetivo **comum** → *very* ou *really*: *very good*, *really tired*\n- adjetivo **extremo** → *absolutely* ou *really*: *absolutely fantastic*, *really awful*"),
        TB(["Comum (+ very)", "Extremo (+ absolutely)"],
           [["good", "fantastic, brilliant, amazing"], ["bad", "awful, terrible"], ["tired", "exhausted"], ["hungry", "starving"],
            ["angry", "furious"], ["small", "tiny"], ["big", "huge"], ["cold", "freezing"], ["scared", "terrified"]]),
        EX("t10l1-s1"), EX("t10l1-s2"), EX("t10l1-s3"), EX("t10l1-s4"),
        WARN("✗ *It was very fantastic.* → ✓ *It was absolutely fantastic.*\n\n✗ *I'm very exhausted.* → ✓ *I'm absolutely exhausted.*\n\n✗ *It was absolutely good.* → ✓ *It was very good.*"),
        TIP("*Really* combina com os dois tipos: *really good* e *really awful*. Na dúvida, use *really*."),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-resenhas", "Falar de filmes e seriados", 4, [
        T("Para dar opinião sobre um filme ou seriado: *The plot was…*, *The main actor was…*, *The ending was…*. E para ingressos: *It's sold out.*"),
        EX("t10l1-s8"), EX("t10l1-s9"), EX("t10l1-s11"), EX("t10l1-s12"),
        CULT("Nos EUA, a primeira segunda-feira de setembro é *Labor Day* (Dia do Trabalho), o fim não oficial do verão. Muitos festivais de música em Chicago acontecem até o fim de setembro."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "The movie was ___ fantastic!", ["absolutely", "very", "a bit"], 0, "Extremo: *absolutely*."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I'm absolutely exhausted.", "I'm very exhausted.", "I'm absolutely tired."], 0, "*Exhausted* é extremo."),
    MC("e3", "grammar", "Complete a frase.", "The first episode was ___ good.", ["very", "absolutely", "extremely fantastic"], 0, "Comum: *very good*."),
    FB("e4", "grammar", "Complete com o adjetivo extremo: \"Estou morrendo de fome.\"", "I'm [[1]].", [["starving"]], "Extremo de *hungry*."),
    MC("e5", "grammar", "Qual palavra combina com *good* e com *awful*?", "It was ___ good. / It was ___ awful.", ["really", "very", "absolutely"], 0, "*Really* serve para os dois."),
    MC("e6", "vocabulary", "O que significa *sold out*?", "The concert is sold out.", ["esgotado", "cancelado", "barato"], 0, "*Sold out* = esgotado."),
    MC("e7", "vocabulary", "O que é *the plot*?", "The plot is a bit strange.", ["o enredo", "o final", "o ator"], 0, "*Plot* = enredo."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "It's a ___ movie. Don't watch it alone.", ["scary", "starving", "furious"], 0, "*Scary* = assustador."),
    ORD("e9", "Monte a frase: \"Os ingressos esgotaram em uma hora.\"", sentence="t10l1-s11", distractors=["sell"]),
    LS("e10", "Qual frase você ouviu?", "t10l1-s2", "choose_text",
       ["The ending was really awful.", "The ending was really amazing.", "The beginning was really awful."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t10l1-s6", "choose_translation",
       ["Ele ficou furioso quando o seriado acabou.", "Ele ficou feliz quando o seriado acabou.", "Ele ficou cansado do seriado."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l1-s7", "dictation", accept=["Did you read the review?"], use=P),
]

LESSON = lesson(
    "intermediario-t10-l1", TOPIC, "Resenhas",
    "Adjetivos extremos (fantastic, awful, exhausted, starving) com absolutely e really, o vocabulário de filmes e seriados e o phrasal verb sell out.",
    ["Usar adjetivos extremos com absolutely e really", "Evitar very com adjetivos extremos",
     "Dar opinião sobre um filme ou um seriado", "Usar sell out"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
