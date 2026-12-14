from alpha import *

TOPIC = "intermediario-t10"
LEX = ["keen", "fond"]

SENTENCES = [
    S("t10l2-s1", "I prefer comedies to dramas.", "Prefiro comédias a dramas.", highlight=["prefer", "to"]),
    S("t10l2-s2", "She prefers jazz to pop music.", "Ela prefere jazz a música pop.", highlight=["prefers", "to"]),
    S("t10l2-s3", "I'd rather watch a documentary than a horror movie.", "Prefiro ver um documentário a um filme de terror.", highlight=["'d rather", "than"]),
    S("t10l2-s4", "I'm not very keen on thrillers.", "Não sou muito fã de filmes de suspense.", highlight=["keen on"]),
    S("t10l2-s5", "Linda is very fond of classical music.", "A Linda gosta muito de música clássica.", highlight=["fond of"]),
    S("t10l2-s6", "Are you keen on jazz?", "Você curte jazz?"),
    S("t10l2-s7", "What's your favorite genre?", "Qual é o seu gênero favorito?"),
    S("t10l2-s8", "Animated movies aren't only for kids.", "Filmes de animação não são só para crianças."),
    S("t10l2-s9", "It's a romantic comedy about two teachers.", "É uma comédia romântica sobre dois professores."),
    S("t10l2-s10", "Horror movies give me bad dreams.", "Filmes de terror me dão pesadelos."),
    S("t10l2-s11", "Pop music is great for parties.", "Música pop é ótima para festas."),
    S("t10l2-s12", "The drama won three prizes.", "O drama ganhou três prêmios."),
    S("t10l2-s13", "Would you rather go to a concert or to the movies?", "Você prefere ir a um show ou ao cinema?"),
    S("t10l2-s14", "I prefer staying home on Sundays.", "Prefiro ficar em casa aos domingos."),
    S("t10l2-s15", "He's fond of old movies.", "Ele gosta muito de filmes antigos."),
    S("t10l2-s16", "Thrillers keep me awake at night.", "Filmes de suspense me deixam acordado à noite."),
]

SITUATIONS = [
    SIT("t10l2-d1", "Que filme a gente vê?",
        "Sexta-feira, 8 de setembro. Noite de cinema na casa do Tom. A turma tenta escolher um filme.",
        [
            L("t10l2-d1-1", "tom", "OK, everybody. What's your favorite genre? Comedy, drama, thriller?", "Tá, pessoal. Qual é o gênero favorito de vocês? Comédia, drama, suspense?"),
            L("t10l2-d1-2", "emma", "I prefer comedies to dramas. I want to laugh tonight.", "Prefiro comédias a dramas. Quero rir hoje."),
            L("t10l2-d1-3", "rafa", "I'd rather watch a thriller than a comedy.", "Prefiro ver um filme de suspense a uma comédia."),
            L("t10l2-d1-4", "bia", "I'm not very keen on thrillers. They keep me awake at night.", "Não sou muito fã de suspense. Eles me deixam acordada à noite."),
            L("t10l2-d1-5", "linda", "And I'm fond of old movies. The ones with beautiful music.", "E eu gosto muito de filmes antigos. Aqueles com música bonita."),
            L("t10l2-d1-6", "sam", "What about an animated movie? Ben and Lily can watch too.", "E um filme de animação? O Ben e a Lily também podem assistir."),
            L("t10l2-d1-7", "tom", "Good idea. The kids prefer animated movies to everything.", "Boa ideia. As crianças preferem animação a qualquer coisa."),
            L("t10l2-d1-8", "rafa", "Fine. But next week, a horror movie!", "Tá bom. Mas semana que vem, filme de terror!"),
            L("t10l2-d1-9", "bia", "Then I'd rather stay home!", "Então eu prefiro ficar em casa!"),
        ], 3),
    SIT("t10l2-d2", "Gosto musical",
        "Domingo, 10 de setembro. A Emma entrevista a Linda para um texto sobre gosto musical por idade.",
        [
            L("t10l2-d2-1", "emma", "Linda, would you rather go to a concert or to the movies?", "Linda, você prefere ir a um show ou ao cinema?"),
            L("t10l2-d2-2", "linda", "A concert, always. I'm very fond of classical music.", "Um show, sempre. Eu gosto muito de música clássica."),
            L("t10l2-d2-3", "emma", "Are you keen on jazz too?", "Você curte jazz também?"),
            L("t10l2-d2-4", "linda", "Yes. My husband and I went to jazz clubs every Friday when we were young.", "Sim. O meu marido e eu íamos a clubes de jazz toda sexta quando éramos jovens."),
            L("t10l2-d2-5", "emma", "And what about pop music?", "E música pop?"),
            L("t10l2-d2-6", "linda", "Honestly, I prefer jazz to pop. But pop music is great for parties!", "Sinceramente, prefiro jazz a pop. Mas música pop é ótima para festas!"),
            L("t10l2-d2-7", "emma", "So you'll enjoy the festival in Grant Park, won't you?", "Então você vai curtir o festival no Grant Park, não vai?"),
            L("t10l2-d2-8", "linda", "I'd rather sit than stand for five hours. But yes, I'll be there!", "Prefiro ficar sentada a ficar de pé por cinco horas. Mas sim, vou estar lá!"),
        ], 3),
]

VOCAB = [
    V("v3-keen-on", "keen on", "fã de, interessado em", "expressão", "ˈkiːn ɑːn", "t10l2-s4", note="Mais comum na negativa: *I'm not very keen on…*"),
    V("v3-fond-of", "fond of", "que gosta muito de (com carinho)", "expressão", "ˈfɑːnd əv", "t10l2-s5"),
    V("v3-genre", "genre", "gênero (de filme, música, livro)", "substantivo", "ˈʒɑːnrə", "t10l2-s7", note="Pronúncia: \"JÁN-ra\", com o som de *j* do português."),
    V("v3-comedy", "comedy", "comédia", "substantivo", "ˈkɑːmədi", "t10l2-s1"),
    V("v3-drama", "drama", "drama", "substantivo", "ˈdrɑːmə", "t10l2-s12"),
    V("v3-documentary", "documentary", "documentário", "substantivo", "ˌdɑːkjəˈmentəri", "t10l2-s3"),
    V("v3-thriller", "thriller", "filme de suspense", "substantivo", "ˈθrɪlɚ", "t10l2-s4"),
    V("v3-horror", "horror", "terror (gênero)", "substantivo", "ˈhɔːrɚ", "t10l2-s10", note="*A horror movie* = um filme de terror."),
    V("v3-animated", "animated", "de animação", "adjetivo", "ˈænɪmeɪtɪd", "t10l2-s8"),
    V("v3-romantic", "romantic", "romântico", "adjetivo", "roʊˈmæntɪk", "t10l2-s9"),
    V("v3-classical", "classical", "clássico (música)", "adjetivo", "ˈklæsɪkəl", "t10l2-s5", note="*Classical music* = música erudita. *A classic* = um clássico (filme, livro)."),
    V("v3-pop", "pop", "pop (música)", "adjetivo", "pɑːp", "t10l2-s11"),
]

GRAMMAR = [
    G("g-preferencias", "prefer… to, would rather… than, keen on, fond of", 9, [
        T("Quatro jeitos de falar de **preferências e gostos**:\n\n"
          "- **prefer** A **to** B (gosto em geral) → *I prefer comedies to dramas.*\n"
          "- **would rather** + verbo **than** + verbo (escolha agora) → *I'd rather watch a documentary than a horror movie.*\n"
          "- **be keen on** + coisa (fã de; comum na negativa) → *I'm not very keen on thrillers.*\n"
          "- **be fond of** + coisa ou pessoa (gostar com carinho) → *Linda is very fond of classical music.*"),
        TB(["Estrutura", "Comparação com", "Exemplo"],
           [["prefer A to B", "to", "She prefers jazz to pop music."], ["would rather A than B", "than", "I'd rather sit than stand."],
            ["be keen on", "—", "Are you keen on jazz?"], ["be fond of", "—", "He's fond of old movies."]]),
        EX("t10l2-s1"), EX("t10l2-s3"), EX("t10l2-s4"), EX("t10l2-s5"),
        WARN("✗ *I prefer more comedies.* → ✓ *I prefer comedies.* (*prefer* já compara)\n\n✗ *I prefer comedies than dramas.* → ✓ *I prefer comedies to dramas.*\n\n"
             "✗ *I'd rather to stay home.* → ✓ *I'd rather stay home.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-generos", "Gêneros e estilos", 4, [
        T("Gêneros de filme: *comedy, drama, thriller, horror, documentary, animated movie, romantic comedy*. De música: *pop, rock, jazz, classical*."),
        EX("t10l2-s7"), EX("t10l2-s8"), EX("t10l2-s9"), EX("t10l2-s16"),
        CULT("Chicago é uma das capitais do jazz e do blues nos EUA. Clubes como o Green Mill, aberto desde 1907, ainda têm música ao vivo toda noite."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I prefer comedies ___ dramas.", ["to", "than", "of"], 0, "*Prefer A to B*."),
    MC("e2", "grammar", "Complete a frase.", "I'd rather watch a documentary ___ a horror movie.", ["than", "to", "that"], 0, "*Would rather A than B*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I prefer comedies.", "I prefer more comedies.", "I prefer comedies than dramas."], 0, "*Prefer* já compara."),
    FB("e4", "grammar", "Complete: \"A Linda gosta muito de música clássica.\"", "Linda is very fond [[1]] classical music.", [["of"]], "*Fond of*."),
    MC("e5", "grammar", "Complete: \"Não sou muito fã de filmes de suspense.\"", "I'm not very ___ on thrillers.", ["keen", "fond", "prefer"], 0, "*Keen on*."),
    MC("e6", "vocabulary", "O que é *a thriller*?", "Thrillers keep me awake at night.", ["um filme de suspense", "uma comédia", "um desenho animado"], 0, "*Thriller* = suspense."),
    MC("e7", "vocabulary", "Como se pronuncia *genre*?", "What's your favorite genre?", ["\"JÁN-ra\"", "\"GÊ-ner\"", "\"GUÊN-re\""], 0, "Começa com o som de *j*."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Linda is fond of ___ music. She listens to it every morning.", ["classical", "pop", "animated"], 0, "*Classical music*."),
    ORD("e9", "Monte a frase: \"Prefiro comédias a dramas.\"", sentence="t10l2-s1", distractors=["than"]),
    LS("e10", "Qual frase você ouviu?", "t10l2-s13", "choose_text",
       ["Would you rather go to a concert or to the movies?", "Would you like to go to a concert or to the movies?", "Did you go to a concert or to the movies?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t10l2-s8", "choose_translation",
       ["Filmes de animação não são só para crianças.", "Filmes de animação são só para crianças.", "As crianças não gostam de animação."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l2-s7", "dictation", accept=["What's your favorite genre?", "What is your favorite genre?"], use=P),
]

LESSON = lesson(
    "intermediario-t10-l2", TOPIC, "Prefiro…",
    "Preferências com prefer… to, would rather… than, be keen on e be fond of e o vocabulário de gêneros de filme e estilos de música.",
    ["Comparar gostos com prefer A to B", "Escolher na hora com would rather… than",
     "Falar de gostos com keen on e fond of", "Nomear gêneros de filme e de música"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
