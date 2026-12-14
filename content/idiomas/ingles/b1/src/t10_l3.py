from alpha import *

TOPIC = "intermediario-t10"
LEX = []

SENTENCES = [
    S("t10l3-s1", "I was too tired to go to the concert.", "Eu estava cansado demais para ir ao show.", highlight=["too tired to go"]),
    S("t10l3-s2", "The tickets were too expensive for us to buy.", "Os ingressos estavam caros demais para a gente comprar.", highlight=["too expensive for us to buy"]),
    S("t10l3-s3", "Ben isn't old enough to go to the festival alone.", "O Ben não tem idade suficiente para ir ao festival sozinho.", highlight=["old enough to go"]),
    S("t10l3-s4", "We don't have enough money to buy the front row seats.", "Não temos dinheiro suficiente para comprar os lugares da primeira fila.", highlight=["enough money to buy"]),
    S("t10l3-s5", "It was such a good show that I cried.", "Foi um show tão bom que eu chorei.", highlight=["such a good show that"]),
    S("t10l3-s6", "The music was so loud that we couldn't talk.", "A música estava tão alta que a gente não conseguia conversar.", highlight=["so loud that"]),
    S("t10l3-s7", "Do we need to dress up for the theater?", "Precisamos nos arrumar para o teatro?", highlight=["dress up"]),
    S("t10l3-s8", "The kids dressed up as superheroes.", "As crianças se fantasiaram de super-heróis."),
    S("t10l3-s9", "The band came back on stage for one more song.", "A banda voltou ao palco para mais uma música."),
    S("t10l3-s10", "The audience loved the singer.", "O público adorou a cantora."),
    S("t10l3-s11", "Our seats are in the front row.", "Os nossos lugares são na primeira fila."),
    S("t10l3-s12", "It was the best performance of the night.", "Foi a melhor apresentação da noite."),
    S("t10l3-s13", "Do you know the lyrics of this song?", "Você sabe a letra desta música?"),
    S("t10l3-s14", "She's a fantastic singer.", "Ela é uma cantora fantástica."),
    S("t10l3-s15", "I love your outfit!", "Adorei o seu look!"),
    S("t10l3-s16", "The stage was too far for me to see the band.", "O palco estava longe demais para eu ver a banda."),
]

SITUATIONS = [
    SIT("t10l3-d1", "Qual roupa?",
        "Quinta-feira, 14 de setembro. A Bia e a Emma vão a um show de jazz chique sábado. A Bia não sabe o que vestir.",
        [
            L("t10l3-d1-1", "bia", "Do we need to dress up for Saturday?", "A gente precisa se arrumar para sábado?"),
            L("t10l3-d1-2", "emma", "A little. It's at the Symphony Center. People usually dress up there.", "Um pouco. É no Symphony Center. As pessoas costumam se arrumar lá."),
            L("t10l3-d1-3", "bia", "My black dress is too short to wear there, isn't it?", "O meu vestido preto é curto demais para usar lá, né?"),
            L("t10l3-d1-4", "emma", "No, it's perfect. I love that outfit!", "Não, está perfeito. Adoro esse look!"),
            L("t10l3-d1-5", "bia", "And our seats? Are they good?", "E os nossos lugares? São bons?"),
            L("t10l3-d1-6", "emma", "Not the front row. Those tickets were too expensive for us to buy. But we're close enough to see the stage.", "Não é a primeira fila. Esses ingressos estavam caros demais para a gente comprar. Mas estamos perto o bastante para ver o palco."),
            L("t10l3-d1-7", "bia", "Great. Is the singer good?", "Ótimo. A cantora é boa?"),
            L("t10l3-d1-8", "emma", "She's fantastic. Her last performance was such a good show that I cried.", "Ela é fantástica. A última apresentação dela foi um show tão bom que eu chorei."),
        ], 3),
    SIT("t10l3-d2", "Velho demais? Novo demais?",
        "Domingo, 17 de setembro. O Tom conta para o Rafa os planos para o festival no Grant Park.",
        [
            L("t10l3-d2-1", "rafa", "Are Ben and Lily coming to the festival?", "O Ben e a Lily vão ao festival?"),
            L("t10l3-d2-2", "tom", "No. Lily is too young to stay there for five hours, and Ben isn't old enough to go alone.", "Não. A Lily é nova demais para ficar lá cinco horas, e o Ben não tem idade suficiente para ir sozinho."),
            L("t10l3-d2-3", "rafa", "So Kate is staying home with them?", "Então a Kate vai ficar em casa com eles?"),
            L("t10l3-d2-4", "tom", "Yes. She says she's too old for rock festivals!", "Vai. Ela diz que é velha demais para festival de rock!"),
            L("t10l3-d2-5", "rafa", "Ha! And you? Last year you were too tired to go to any concerts.", "Rá! E você? No ano passado você estava cansado demais para ir a qualquer show."),
            L("t10l3-d2-6", "tom", "I know. But this year I'm ready. I know the lyrics of every song.", "Eu sei. Mas este ano estou pronto. Sei a letra de todas as músicas."),
            L("t10l3-d2-7", "rafa", "Every song? Then you'll sing so loud that the audience will hear you!", "Todas? Então você vai cantar tão alto que o público vai te ouvir!"),
            L("t10l3-d2-8", "tom", "That's the plan. And the kids are dressing up as rock singers at home!", "Esse é o plano. E as crianças vão se fantasiar de cantores de rock em casa!"),
        ], 3),
]

VOCAB = [
    V("v3-dress-up", "dress up", "arrumar-se (roupa formal); fantasiar-se", "phrasal verb", "ˌdres ˈʌp", "t10l3-s7",
      note="*Dress up as* = fantasiar-se de: *dress up as superheroes*.", tags=["phrasal-verb"]),
    V("v3-stage", "stage", "palco", "substantivo", "steɪdʒ", "t10l3-s9"),
    V("v3-audience", "audience", "público, plateia", "substantivo", "ˈɔːdiəns", "t10l3-s10"),
    V("v3-singer", "singer", "cantor(a)", "substantivo", "ˈsɪŋɚ", "t10l3-s10"),
    V("v3-row", "row", "fila (de assentos)", "substantivo", "roʊ", "t10l3-s11", note="Fila de pessoas esperando é *line*."),
    V("v3-performance", "performance", "apresentação, desempenho", "substantivo", "pɚˈfɔːrməns", "t10l3-s12"),
    V("v3-lyrics", "lyrics", "letra (de música)", "substantivo", "ˈlɪrɪks", "t10l3-s13", note="Sempre no plural."),
    V("v3-outfit", "outfit", "roupa, look", "substantivo", "ˈaʊtfɪt", "t10l3-s15"),
    V("v3-superhero", "superhero", "super-herói", "substantivo", "ˈsuːpɚˌhɪroʊ", "t10l3-s8"),
]

GRAMMAR = [
    G("g-too-enough", "too / enough + infinitivo", 9, [
        T("**too** + adjetivo + **to** + verbo = demais para (é um problema):\n\n- *I was too tired to go.*\n- *The tickets were too expensive **for us** to buy.* (com *for* + pessoa)\n\n"
          "**enough** = suficiente:\n\n- adjetivo + **enough** + to → *Ben isn't old enough to go alone.*\n- **enough** + substantivo + to → *We don't have enough money to buy them.*"),
        TB(["Estrutura", "Exemplo"],
           [["too + adjetivo + to", "Lily is too young to stay there."], ["too + adjetivo + for + pessoa + to", "The stage was too far for me to see the band."],
            ["adjetivo + enough + to", "We're close enough to see the stage."], ["enough + substantivo + to", "We don't have enough money to buy them."]]),
        EX("t10l3-s1"), EX("t10l3-s2"), EX("t10l3-s3"), EX("t10l3-s4"),
        WARN("✗ *I was too tired for go.* → ✓ *I was too tired to go.*\n\n✗ *He isn't enough old.* → ✓ *He isn't old enough.*\n\n✗ *It's too much expensive.* → ✓ *It's too expensive.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-so-such-producao", "so × such (produção) e dress up", 5, [
        T("Revisão do T9: **so** + adjetivo, **such a** + adjetivo + substantivo. Agora use os dois para contar um show:\n\n"
          "*It was such a good show that I cried.* / *The music was so loud that we couldn't talk.*"),
        EX("t10l3-s5"), EX("t10l3-s6"), EX("t10l3-s7"), EX("t10l3-s8"),
        CULT("No Symphony Center de Chicago, muita gente se arruma (*dresses up*) para concertos à noite, mas não existe regra. Em festivais ao ar livre, o look é bem informal."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I was too tired ___ to the concert.", ["to go", "for go", "go"], 0, "*Too* + adjetivo + *to*."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Ben isn't old enough to go alone.", "Ben isn't enough old to go alone.", "Ben isn't too old to go alone."], 0, "Adjetivo + *enough*."),
    FB("e3", "grammar", "Complete: \"Não temos dinheiro suficiente para comprar os ingressos.\"", "We don't have [[1]] money to buy the tickets.", [["enough"]], "*Enough* + substantivo."),
    MC("e4", "grammar", "Complete a frase.", "The tickets were too expensive ___ us to buy.", ["for", "to", "that"], 0, "*for* + pessoa + *to*."),
    MC("e5", "grammar", "Complete a frase.", "It was ___ good show that I cried.", ["such a", "so", "too"], 0, "*such a* + adjetivo + substantivo."),
    MC("e6", "vocabulary", "O que significa *dress up* aqui?", "Do we need to dress up for the theater?", ["arrumar-se", "trocar de roupa", "tirar a roupa"], 0, "*Dress up* = arrumar-se."),
    MC("e7", "vocabulary", "O que são *the lyrics*?", "Do you know the lyrics of this song?", ["a letra", "a melodia", "a banda"], 0, "*Lyrics* = letra."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Our seats are in the front ___.", ["row", "line", "stage"], 0, "Fila de assentos: *row*."),
    ORD("e9", "Monte a frase: \"Eu estava cansado demais para ir ao show.\"", sentence="t10l3-s1", distractors=["for"]),
    LS("e10", "Qual frase você ouviu?", "t10l3-s6", "choose_text",
       ["The music was so loud that we couldn't talk.", "The music was so good that we couldn't talk.", "The music was too loud to dance."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t10l3-s9", "choose_translation",
       ["A banda voltou ao palco para mais uma música.", "A banda saiu do palco antes da última música.", "A banda tocou uma música nova."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l3-s15", "dictation", accept=["I love your outfit!", "I love your outfit."], use=P),
]

LESSON = lesson(
    "intermediario-t10-l3", TOPIC, "Cansado demais para…",
    "too/enough + infinitivo (too tired to go, old enough to go), a produção de so × such, o vocabulário de shows e ingressos e o phrasal verb dress up.",
    ["Usar too + adjetivo + to", "Usar enough antes do substantivo e depois do adjetivo",
     "Contar um show com so e such", "Usar dress up"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
