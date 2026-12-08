from alpha import *

TOPIC = "pre-intermediario-t2"
LEX = []

STORY = [
    ("t2l6-d1-1", "Rafa and I met in Belo Horizonte in 2015.", "Eu e o Rafa nos conhecemos em Belo Horizonte em 2015.",
     "Rafa and I met in Belo Horizonte in two thousand fifteen."),
    ("t2l6-d1-2", "I was fifteen, and it was my first day at a new school.", "Eu tinha quinze anos, e era o meu primeiro dia numa escola nova.", None),
    ("t2l6-d1-3", "I was very nervous, and I didn't know the students.", "Eu estava muito nervosa e não conhecia os alunos.", None),
    ("t2l6-d1-4", "At first, I was alone at lunch.", "No começo, eu fiquei sozinha no almoço.", None),
    ("t2l6-d1-5", "Then a tall teenager came to my table with a guitar.", "Aí um adolescente alto veio até a minha mesa com um violão.", None),
    ("t2l6-d1-6", "He said, \"Hi! Are you new here?\" It was Rafa.", "Ele disse: \"Oi! Você é nova aqui?\" Era o Rafa.", None),
    ("t2l6-d1-7", "We talked for an hour, and we laughed a lot.", "Nós conversamos por uma hora e rimos muito.", None),
    ("t2l6-d1-8", "Later, he told me a secret: it was his first day too!", "Mais tarde, ele me contou um segredo: era o primeiro dia dele também!", None),
    ("t2l6-d1-9", "What a surprise! He didn't look nervous.", "Que surpresa! Ele não parecia nervoso.", None),
    ("t2l6-d1-10", "In the end, we became best friends.", "No fim das contas, nós viramos melhores amigos.", None),
    ("t2l6-d1-11", "Now we live in Chicago, and he's my best friend here too.", "Agora moramos em Chicago, e ele é o meu melhor amigo aqui também.", None),
]
PASSAGE_STORY = " ".join(t for _, t, _, _ in STORY)

SENTENCES = [
    S("t2l6-s1", "Rafa is my best friend.", "O Rafa é o meu melhor amigo."),
    S("t2l6-s2", "I was nervous on my first day at work.", "Eu estava nervosa no meu primeiro dia de trabalho."),
    S("t2l6-s3", "The party was a surprise for Emma.", "A festa foi uma surpresa para a Emma."),
    S("t2l6-s4", "At first, I didn't like Chicago. Now I love it!", "No começo, eu não gostava de Chicago. Agora eu adoro!", highlight=["At first"]),
    S("t2l6-s5", "We waited for the bus, but in the end we took a taxi.", "Nós esperamos o ônibus, mas no fim pegamos um táxi.",
      highlight=["in the end"]),
    S("t2l6-s6", "We left at the end of the movie.", "Nós saímos no final do filme.", highlight=["at the end of"]),
    S("t2l6-s7", "This is a secret. Don't tell Rafa!", "Isto é segredo. Não conta para o Rafa!"),
    S("t2l6-s8", "When I met Rafa, he was playing the guitar.", "Quando eu conheci o Rafa, ele estava tocando violão.",
      highlight=["met", "was playing"]),
]

SITUATIONS = [
    SIT("t2l6-d1", "Como tudo começou",
        "A Bia escreve para o blog da empresa a história de como conheceu o melhor amigo. Ouça a leitura.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in STORY], 3),
    SIT("t2l6-d2", "A história no café",
        "Sábado, 20 de fevereiro. No café do Sam, a Emma finalmente ouve a história. O Rafa chega no fim.",
        [
            L("t2l6-d2-1", "emma", "Bia, how did you and Rafa meet?", "Bia, como você e o Rafa se conheceram?"),
            L("t2l6-d2-2", "bia", "We met at school in Belo Horizonte, in 2015.", "A gente se conheceu na escola, em Belo Horizonte, em 2015.",
              tts="We met at school in Belo Horizonte, in two thousand fifteen."),
            L("t2l6-d2-3", "emma", "Were you friends at first?", "Vocês eram amigos no começo?"),
            L("t2l6-d2-4", "bia", "No! At first, I thought he was very loud.", "Não! No começo, eu achava que ele era muito barulhento."),
            L("t2l6-d2-5", "emma", "Ha! He is loud!", "Rá! Ele é barulhento!"),
            L("t2l6-d2-6", "bia", "But he was really nice to me. I was new, and I was very nervous.", "Mas ele foi muito legal comigo. Eu era nova e estava muito nervosa."),
            L("t2l6-d2-7", "emma", "And then?", "E aí?"),
            L("t2l6-d2-8", "bia", "Then he told me a secret. It was his first day too!", "Aí ele me contou um segredo. Era o primeiro dia dele também!"),
            L("t2l6-d2-9", "emma", "What a surprise! And in the end?", "Que surpresa! E no fim?"),
            L("t2l6-d2-10", "bia", "In the end, we became best friends. And now he sleeps on my sofa!", "No fim, viramos melhores amigos. E agora ele dorme no meu sofá!"),
            L("t2l6-d2-11", "rafa", "Hi! Are you telling my secret?", "Oi! Vocês estão contando o meu segredo?"),
            L("t2l6-d2-12", "rafa", "At the end of that day, I gave Bia my sandwich!", "No final daquele dia, eu dei o meu sanduíche para a Bia!",
              note="O Rafa quase disse *in the end of that day* (✗). No final de algo é *at the end of*."),
            L("t2l6-d2-13", "bia", "It was a terrible sandwich!", "Era um sanduíche horrível!"),
        ], 3),
]

VOCAB = [
    V("v2-best-friend", "best friend", "melhor amigo, melhor amiga", "substantivo", "ˌbest ˈfrend", "t2l6-s1",
      note="Com possessivo: *my best friend*. O plural é *best friends*."),
    V("v2-nervous", "nervous", "nervoso (ansioso)", "adjetivo", "ˈnɝːvəs", "t2l6-s2",
      note="Em inglês, *nervous* é ansioso, apreensivo, não bravo. Bravo é *angry*."),
    V("v2-surprise", "surprise", "surpresa", "substantivo", "sərˈpraɪz", "t2l6-s3",
      note="*What a surprise!* = que surpresa! *A surprise party* = festa surpresa."),
    V("v2-at-first", "at first", "no começo, a princípio", "expressão", "ət ˈfɝːst", "t2l6-s4",
      note="Mostra que algo mudou depois: *At first, I didn't like it. Now I love it.* Para a ordem de uma lista, use só *first*."),
    V("v2-in-the-end", "in the end", "no fim das contas, no final", "expressão", "ɪn ði ˈend", "t2l6-s5",
      note="É o resultado da história. O final de algo concreto é *at the end of*: *at the end of the movie*."),
    V("v2-secret", "secret", "segredo", "substantivo", "ˈsiːkrət", "t2l6-s7", note="*Keep a secret* = guardar um segredo."),
]

GRAMMAR = [
    G("g-dois-passados", "Revisão: os dois passados numa história", 6, [
        T("Uma boa história mistura os dois passados do Tópico:\n\n"
          "- **past simple** para os fatos, em sequência: *We met. We talked. We laughed.*\n"
          "- **past continuous** para o cenário, o que estava acontecendo: *He was playing the guitar.*\n\n"
          "Os sequenciadores (*first, then, later, in the end*) dão a ordem, e *when/while* ligam o cenário aos fatos."),
        TB(["Parte da história", "Tempo", "Exemplo"],
           [["cenário", "past continuous", "He was playing the guitar."], ["fato", "past simple", "He came to my table."],
            ["ordem", "sequenciador", "Later, he told me a secret."]]),
        EX("t2l6-s8"), EX("t2l6-s4"),
        WARN("✗ *When I met Rafa, he played the guitar.* (quando o sentido é \"estava tocando\") → ✓ *When I met Rafa, he was playing the guitar.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-at-first-in-the-end", "At first × first, in the end × at the end of", 5, [
        T("Dois pares fáceis de confundir:\n\n"
          "- **first** dá a ordem (*First, we had breakfast*); **at first** mostra que algo **mudou** depois (*At first, I didn't like Chicago*).\n"
          "- **in the end** é o desfecho, \"no fim das contas\"; **at the end of** + algo é o momento final dele (*at the end of the movie*)."),
        TB(["Expressão", "Sentido", "Exemplo"],
           [["first", "primeiro (ordem)", "First, we had breakfast."], ["at first", "no começo (depois mudou)", "At first, I didn't like Chicago."],
            ["in the end", "no fim das contas", "In the end, we took a taxi."], ["at the end of", "no final de", "at the end of the movie"]]),
        EX("t2l6-s5"), EX("t2l6-s6"),
        WARN("✗ *in the end of the movie* → ✓ *at the end of the movie*"),
        CULT("Contar *how we met* (como nos conhecemos) é um clássico das conversas americanas, de festas a entrevistas. Uma história curta, com um detalhe engraçado, funciona melhor que uma longa."),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "When I met Rafa, he ___ the guitar.", ["was playing", "were playing", "is playing"], 0,
       "Cenário em andamento: *was playing*."),
    MC("e2", "grammar", "Complete a frase.", "Then a tall teenager ___ to my table with a guitar.", ["came", "was come", "comed"], 0,
       "Fato da sequência: past simple, *came*."),
    MC("e3", "vocabulary", "Revisão dos phrasal verbs: complete.", "I ___ up in Belo Horizonte.", ["grew", "gave", "got"], 0,
       "*Grow up* (crescer) → *grew up*."),
    MC("e4", "vocabulary", "Complete com a expressão certa.", "___, I didn't like Chicago. Now I love it!", ["At first", "First", "In the end"], 0,
       "Algo mudou depois: **At first**."),
    MC("e5", "vocabulary", "Complete com a expressão certa.", "We left ___ the movie.", ["at the end of", "in the end of", "in the end"], 0,
       "O final de algo concreto: **at the end of**."),
    FB("e6", "vocabulary", "Complete: \"No fim das contas, nós viramos melhores amigos.\"", "In the [[1]], we became best friends.", [["end"]],
       "*In the end* = no fim das contas."),
    MC("e7", "reading", "Leia a história da Bia e responda.", "How did Bia feel on her first day?",
       ["She was very nervous.", "She was very happy.", "She was angry."], 0, passage=PASSAGE_STORY,
       expl="*I was very nervous, and I didn't know the students.*"),
    MC("e8", "reading", "Leia a história da Bia e responda.", "What was Rafa's secret?",
       ["It was his first day too.", "He was fifteen.", "He didn't like the school."], 0, passage=PASSAGE_STORY,
       expl="*Later, he told me a secret: it was his first day too!*"),
    ORD("e9", "Monte a frase: \"Isto é segredo. Não conta para o Rafa!\"", sentence="t2l6-s7", distractors=["says"]),
    LS("e10", "Qual frase você ouviu?", "t2l6-s5", "choose_text",
       ["We waited for the bus, but in the end we took a taxi.", "We waited for the bus, and at the end we took a taxi.",
        "We wait for the bus, but in the end we take a taxi."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l6-s3", "choose_translation",
       ["A festa foi uma surpresa para a Emma.", "A Emma fez uma festa surpresa.", "A festa da Emma foi um segredo."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l6-s1", "dictation", accept=["Rafa is my best friend."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t2-l6", TOPIC, "Integração: como a Bia e o Rafa se conheceram",
    "Revisão do Tópico com a história da Bia e do Rafa: os dois passados numa narrativa, at first × first e in the end × at the end of.",
    ["Contar uma história com o past simple e o past continuous", "Usar at first e in the end",
     "Entender uma narrativa curta", "Contar como conheceu alguém"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
