from alpha import *

TOPIC = "basico-t7"

SENTENCES = [
    S("t7l1-s1", "I like music.", "Eu gosto de música.", highlight=["like"]),
    S("t7l1-s2", "Emma loves books.", "A Emma adora livros.", highlight=["loves"]),
    S("t7l1-s3", "Rafa hates Mondays.", "O Rafa odeia segunda-feira.", highlight=["hates"]),
    S("t7l1-s4", "Do you like movies? Yes, I do.", "Você gosta de filmes? Gosto, sim."),
    S("t7l1-s5", "I love dancing.", "Eu adoro dançar.", highlight=["dancing"], literal="Eu adoro dançando."),
    S("t7l1-s6", "Bia likes drawing in her free time.", "A Bia gosta de desenhar no tempo livre.", highlight=["likes drawing"]),
    S("t7l1-s7", "Sam loves singing Mexican songs.", "O Sam adora cantar músicas mexicanas."),
    S("t7l1-s8", "Tom doesn't like traveling by plane.", "O Tom não gosta de viajar de avião."),
    S("t7l1-s9", "On Sunday, I relax at home.", "No domingo, eu descanso em casa."),
    S("t7l1-s10", "Do you like video games? No, I don't.", "Você gosta de videogame? Não, não gosto."),
    S("t7l1-s11", "I really like this song.", "Eu gosto muito desta música.", highlight=["really like"]),
    S("t7l1-s12", "I like it a lot.", "Eu gosto muito.", literal="Eu gosto disso muito."),
    S("t7l1-s13", "What do you like doing on the weekend?", "O que você gosta de fazer no fim de semana?"),
]

SITUATIONS = [
    SIT("t7l1-d1", "Do que você gosta?",
        "Sexta à noite, na sala da Bia. O Rafa quer saber o que a amiga faz no tempo livre.",
        [
            L("t7l1-d1-1", "rafa", "Bia, what do you like doing on the weekend?", "Bia, o que você gosta de fazer no fim de semana?"),
            L("t7l1-d1-2", "bia", "I love drawing, and I like dancing on Friday night.", "Eu adoro desenhar e gosto de dançar na sexta à noite."),
            L("t7l1-d1-3", "rafa", "Do you like movies?", "Você gosta de filmes?"),
            L("t7l1-d1-4", "bia", "Yes, I do. I really like movies.", "Gosto, sim. Gosto muito de filmes."),
            L("t7l1-d1-5", "bia", "And you, Rafa?", "E você, Rafa?"),
            L("t7l1-d1-6", "rafa", "I like music, and I love traveling. I hate Mondays!", "Eu gosto de música e adoro viajar. Odeio segunda-feira!",
              note="O Rafa quase disse *I like very much music*. Em inglês, *really* vem antes do verbo (*I really like music*) ou *a lot* vai no fim (*I like music a lot*)."),
        ], 2),
    SIT("t7l1-d2", "A música do café",
        "Sábado de manhã, no café. Toca uma música mexicana, e a Emma percebe que o Sam está cantando junto.",
        [
            L("t7l1-d2-1", "emma", "Sam, do you like this song?", "Sam, você gosta desta música?"),
            L("t7l1-d2-2", "sam", "I love it! It's a Mexican song.", "Eu adoro! É uma música mexicana."),
            L("t7l1-d2-3", "emma", "Do you like singing?", "Você gosta de cantar?"),
            L("t7l1-d2-4", "sam", "Yes, I do. I sing at home every day.", "Gosto, sim. Eu canto em casa todo dia."),
            L("t7l1-d2-5", "emma", "I don't sing. I like reading, and I relax in the park.", "Eu não canto. Eu gosto de ler e relaxo no parque."),
        ], 2),
]

VOCAB = [
    V("v-like", "like", "gostar (de)", "verbo", "laɪk", "t7l1-s1", note="Sem preposição: *I like music* (✗ *I like of music*). Não confunda com *I'd like* (eu queria, T6)."),
    V("v-love", "love", "amar; adorar", "verbo", "lʌv", "t7l1-s2", note="Para coisas e atividades, *love* = adorar: *I love pizza.* O *o* soa como \"â\": \"lâv\"."),
    V("v-hate", "hate", "odiar", "verbo", "heɪt", "t7l1-s3", note="O *h* é aspirado: \"hêit\". Mais leve: *I don't like…*"),
    V("v-dance", "dance", "dançar", "verbo", "dæns", "t7l1-s5", note="Com -ing, o *e* final sai: *dancing*."),
    V("v-sing", "sing", "cantar", "verbo", "sɪŋ", "t7l1-s7", note="O *ng* final é nasal, sem som de *g*: /sɪŋ/."),
    V("v-song", "song", "música (canção)", "substantivo", "sɑːŋ", "t7l1-s11", note="*Song* é uma canção; *music* é a música em geral (incontável)."),
    V("v-movie", "movie", "filme", "substantivo", "ˈmuːvi", "t7l1-s4", note="No Reino Unido, *film*. Ir ao cinema: *go to the movies*."),
    V("v-game", "game", "jogo", "substantivo", "ɡeɪm", "t7l1-s10", note="*Video game* = videogame (o jogo). O aparelho é *console*."),
    V("v-travel", "travel", "viajar", "verbo", "ˈtrævəl", "t7l1-s8", note="Com -ing: *traveling* no americano (*travelling* no britânico)."),
    V("v-relax", "relax", "relaxar, descansar", "verbo", "rɪˈlæks", "t7l1-s9", note="3ª pessoa com -es: *she relaxes*."),
    V("v-draw", "draw", "desenhar", "verbo", "drɑː", "t7l1-s6", note="Pintar é *paint*."),
]

GRAMMAR = [
    G("g-like-love-hate", "Like, love e hate + substantivo", 5, [
        T("**Like** (gostar), **love** (adorar) e **hate** (odiar) vêm direto antes da coisa, sem preposição. Funcionam como qualquer verbo do present simple: *Do you like…?*, *She likes…*, *He doesn't like…*\n\n"
          "Quando a coisa já foi dita, troque por **it**: *Do you like this song? I love **it**!* (Para várias coisas, o pronome é *them*, que chega na lição 3 deste Tópico.)"),
        TB(["Muito", "Bem", "Mais ou menos", "Nada"], [["I love it.", "I like it.", "I don't like it.", "I hate it."]]),
        EX("t7l1-s1"), EX("t7l1-s2"), EX("t7l1-s3"), EX("t7l1-s4"),
        WARN("- ✗ *I like of music.* → ✓ *I like music.*\n- ✗ *Do you like?* (falta a coisa) → ✓ *Do you like **it**?*\n- ✗ *Yes, I like.* → ✓ *Yes, I do.* ou *Yes, I like it.*"),
    ], practice=["e1", "e2", "e9"]),
    G("g-like-ing", "Like + -ing: gostar de fazer", 6, [
        T("Para falar de **atividades**, use o verbo com **-ing** depois de *like*, *love* e *hate*: *I love danc**ing***, *She likes draw**ing***. "
          "É o \"gostar de **fazer**\" do português.\n\nGrafia do -ing:\n\n- regra geral: *sing → singing*, *draw → drawing*, *read → reading*\n- *e* final sai: *dance → dancing*, *relax* não tem *e* → *relaxing*\n"
          "- *travel → traveling* no americano"),
        PAT("Atividade", "<I / She…>", "<like / love / hate>", "<verbo + ing>"),
        EX("t7l1-s5"), EX("t7l1-s6"), EX("t7l1-s7"), EX("t7l1-s13"),
        TIP("**Pronúncia:** o *-ing* é nasal, sem som de *g* no fim: *singing* /ˈsɪŋɪŋ/, \"SÍN-in\". Não diga \"singuingui\"."),
    ], practice=["e3", "e4", "e5"]),
    G("g-really-a-lot", "Gostar muito: really e a lot", 4, [
        T("Para \"gostar muito\", o inglês usa **really** antes do verbo ou **a lot** no fim da frase:\n\n- *I **really** like this song.*\n- *I like it **a lot**.*\n\n"
          "E lembre a diferença do T6: *I like coffee* = eu gosto de café; *I'd like a coffee* = eu queria um café."),
        EX("t7l1-s11"), EX("t7l1-s12"),
        WARN("- ✗ *I like very much this song.* → ✓ *I really like this song.* / *I like this song a lot.*\n- ✗ *I like a lot of this song.* (*a lot of* = muitos, antes de substantivo)"),
        CULT("Nos EUA, falar de gostos (*What do you like doing?*) é o assunto mais comum para conhecer alguém, logo depois de *What do you do?*. Uma resposta só com *Yes* soa fria: complete com um detalhe."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I ___ music.", ["like", "like of", "am like"], 0, "*Like* vem direto antes da coisa."),
    MC("e2", "grammar", "Complete com o verbo na 3ª pessoa.", "Emma ___ books.", ["loves", "love", "is love"], 0),
    FB("e3", "grammar", "Complete com *dance*: \"Eu adoro dançar.\"", "I love [[1]].", [["dancing"]], "*Dance* perde o *e*: *dancing*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Bia likes drawing.", "Bia likes draw.", "Bia like drawing."], 0),
    FB("e5", "grammar", "Complete com *sing*: \"O Sam adora cantar.\"", "Sam loves [[1]].", [["singing"]]),
    MC("e6", "grammar", "Como se diz \"Eu gosto muito desta música\"?", "Escolha a frase certa.",
       ["I really like this song.", "I like very much this song.", "I very like this song."], 0),
    MC("e7", "vocabulary", "Qual é a diferença?", "I like coffee. × I'd like a coffee.",
       ["Eu gosto de café. × Eu queria um café.", "Eu queria um café. × Eu gosto de café.", "As duas querem dizer a mesma coisa."], 0),
    MC("e8", "vocabulary", "O que significa *movie*?", "I like movies.", ["filme", "música", "jogo"], 0),
    MC("e9", "grammar", "Alguém pergunta: *Do you like video games?* Você não gosta. Responda.", "Do you like video games?",
       ["No, I don't.", "No, I not like.", "No, I don't like."], 0),
    LS("e10", "Qual frase você ouviu?", "t7l1-s8", "choose_text",
       ["Tom doesn't like traveling by plane.", "Tom doesn't like traveling by train.", "Tom likes traveling by plane."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l1-s9", "choose_translation",
       ["No domingo, eu descanso em casa.", "No domingo, eu trabalho em casa.", "No domingo, eu viajo."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l1-s5", "dictation", accept=["I love dancing."]),
    ORD("e13", "Monte a pergunta: \"O que você gosta de fazer no fim de semana?\"", sentence="t7l1-s13", use=P),
]

LESSON = lesson(
    "basico-t7-l1", TOPIC, "Do que você gosta?",
    "Like, love e hate com substantivo ou com -ing, a grafia do -ing e como dizer que gosta muito.",
    ["Falar de gostos com like, love e hate", "Usar like + -ing para atividades", "Dizer \"gostar muito\" com really e a lot"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
