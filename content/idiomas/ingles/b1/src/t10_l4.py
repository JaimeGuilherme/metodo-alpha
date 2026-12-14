from alpha import *

TOPIC = "intermediario-t10"
LEX = []

ARTICLE = [
    ("t10l4-d1-1", "Do you like music? Then you have to visit the Green Mill, a small jazz club in Uptown.",
     "Você gosta de música? Então precisa visitar o Green Mill, um pequeno clube de jazz em Uptown.", None),
    ("t10l4-d1-2", "It's extremely old: it opened in 1907, and it still looks the same inside.",
     "Ele é extremamente antigo: abriu em 1907, e por dentro continua igual.", "It's extremely old: it opened in nineteen oh seven, and it still looks the same inside."),
    ("t10l4-d1-3", "The room is quite dark and pretty small, but I love it that way.",
     "O salão é bem escuro e bastante pequeno, mas eu adoro assim.", None),
    ("t10l4-d1-4", "There's live jazz every night, and tickets are rather cheap.",
     "Tem jazz ao vivo toda noite, e os ingressos são até que baratos.", None),
    ("t10l4-d1-5", "My advice? Go early, because it's extremely popular on weekends.",
     "O meu conselho? Vá cedo, porque é extremamente popular nos fins de semana.", None),
    ("t10l4-d1-6", "If you love music, this is the place for you.",
     "Se você ama música, este é o lugar para você.", None),
]
PASSAGE_ARTICLE = " ".join(t for _, t, _, _ in ARTICLE)

SENTENCES = [
    S("t10l4-s1", "The movie was quite good.", "O filme foi bem bom.", literal="O filme foi razoavelmente bom.", highlight=["quite"]),
    S("t10l4-s2", "The test was pretty easy.", "A prova foi bem fácil.", highlight=["pretty"]),
    S("t10l4-s3", "The weather was rather cold for September.", "O tempo estava meio frio para setembro.", highlight=["rather"]),
    S("t10l4-s4", "The concert was extremely loud.", "O show foi extremamente alto.", highlight=["extremely"]),
    S("t10l4-s5", "I read it in a magazine about music.", "Li isso numa revista de música."),
    S("t10l4-s6", "Emma writes a blog about Chicago.", "A Emma escreve um blog sobre Chicago."),
    S("t10l4-s7", "Her readers love her posts about music.", "Os leitores dela adoram os posts dela sobre música."),
    S("t10l4-s8", "Start a new paragraph for each idea.", "Comece um parágrafo novo para cada ideia."),
    S("t10l4-s9", "Every article needs a good title.", "Todo artigo precisa de um bom título."),
    S("t10l4-s10", "The editor wants the article by Friday.", "A editora quer o artigo até sexta."),
    S("t10l4-s11", "Thank you for your comment!", "Obrigada pelo seu comentário!"),
    S("t10l4-s12", "She's pretty good at writing.", "Ela é bem boa em escrever."),
    S("t10l4-s13", "The new post got a lot of comments.", "O post novo recebeu muitos comentários."),
    S("t10l4-s14", "It's quite a long article.", "É um artigo bem longo.", highlight=["quite a"]),
    S("t10l4-s15", "Write about one hundred words.", "Escreva umas cem palavras.", tts="Write about one hundred words."),
    S("t10l4-s16", "Ask your readers a question at the start.", "Faça uma pergunta aos seus leitores no começo."),
]

SITUATIONS = [
    SIT("t10l4-d1", "O artigo da Emma",
        "Segunda-feira, 18 de setembro. A Emma escreveu um artigo curto para uma revista de estudantes de inglês, com o título *My Favorite Place in Chicago*. Leia e ouça.",
        [L(i, "emma", t, tr, tts=tts) for i, t, tr, tts in ARTICLE], 4),
    SIT("t10l4-d2", "Como escrever um artigo",
        "Terça-feira, 19 de setembro. A Bia quer escrever um artigo para o mesmo concurso e pede ajuda à Emma.",
        [
            L("t10l4-d2-1", "bia", "Emma, your article is pretty good! How do you write like that?", "Emma, o seu artigo está bem bom! Como você escreve assim?"),
            L("t10l4-d2-2", "emma", "Thanks! First, every article needs a good title.", "Valeu! Primeiro, todo artigo precisa de um bom título."),
            L("t10l4-d2-3", "bia", "OK. And how do you start?", "Tá. E como você começa?"),
            L("t10l4-d2-4", "emma", "Ask your readers a question at the start. \"Do you like music?\" They feel you're talking to them.", "Faz uma pergunta aos seus leitores no começo. \"Você gosta de música?\" Eles sentem que você está falando com eles."),
            L("t10l4-d2-5", "bia", "Smart. And how long is it?", "Esperto. E qual o tamanho?"),
            L("t10l4-d2-6", "emma", "About one hundred words. Start a new paragraph for each idea, and use words like quite, pretty, and extremely.", "Umas cem palavras. Começa um parágrafo novo para cada ideia, e usa palavras como quite, pretty e extremely.", tts="About one hundred words. Start a new paragraph for each idea, and use words like quite, pretty, and extremely."),
            L("t10l4-d2-7", "bia", "Why those?", "Por que essas?"),
            L("t10l4-d2-8", "emma", "Because \"the room is small\" is boring. \"The room is pretty small, but I love it that way\" is much better.", "Porque \"o salão é pequeno\" é sem graça. \"O salão é bem pequeno, mas eu adoro assim\" é muito melhor."),
            L("t10l4-d2-9", "bia", "Got it. The editor wants it by Friday, right? I'd better start tonight.", "Entendi. A editora quer até sexta, né? É melhor eu começar hoje à noite."),
        ], 3),
]

VOCAB = [
    V("v3-quite", "quite", "bem, bastante (moderado)", "advérbio", "kwaɪt", "t10l4-s1", note="Com substantivo, vem antes do *a*: *quite a long article*."),
    V("v3-pretty", "pretty", "bem, bastante (informal)", "advérbio", "ˈprɪti", "t10l4-s2", note="Antes de adjetivo, *pretty* não é \"bonito\": *pretty easy* = bem fácil."),
    V("v3-extremely", "extremely", "extremamente", "advérbio", "ɪkˈstriːmli", "t10l4-s4"),
    V("v3-magazine", "magazine", "revista", "substantivo", "ˈmæɡəziːn", "t10l4-s5", note="Falso amigo: loja de departamentos é *department store*."),
    V("v3-blog", "blog", "blog", "substantivo", "blɑːɡ", "t10l4-s6"),
    V("v3-reader", "reader", "leitor(a)", "substantivo", "ˈriːdɚ", "t10l4-s7"),
    V("v3-post", "post", "post, publicação", "substantivo", "poʊst", "t10l4-s7", note="Também é verbo: *post a photo*."),
    V("v3-paragraph", "paragraph", "parágrafo", "substantivo", "ˈpærəɡræf", "t10l4-s8"),
    V("v3-title", "title", "título", "substantivo", "ˈtaɪtəl", "t10l4-s9"),
    V("v3-editor", "editor", "editor(a)", "substantivo", "ˈedɪtɚ", "t10l4-s10"),
    V("v3-comment", "comment", "comentário", "substantivo", "ˈkɑːment", "t10l4-s11"),
]

GRAMMAR = [
    G("g-intensificadores", "quite, pretty, rather, extremely", 7, [
        T("Advérbios que mudam a **força** de um adjetivo, do mais fraco ao mais forte:"),
        TB(["Advérbio", "Força", "Exemplo"],
           [["quite", "moderado (bem, razoavelmente)", "The movie was quite good."], ["pretty", "moderado, informal", "The test was pretty easy."],
            ["rather", "moderado, muitas vezes com algo negativo", "It was rather cold for September."], ["extremely", "muito forte", "The concert was extremely loud."]]),
        T("*Quite* e *rather* vêm **antes** de *a/an*: *quite a long article*. *Pretty* é muito comum na fala americana."),
        EX("t10l4-s1"), EX("t10l4-s2"), EX("t10l4-s3"), EX("t10l4-s4"), EX("t10l4-s14"),
        WARN("✗ *It's a quite long article.* → ✓ *It's quite a long article.*\n\n✗ *extremely fantastic* → ✓ *absolutely fantastic* (adjetivo extremo pede *absolutely*)"),
    ], practice=["e4", "e5", "e6", "e9"]),
    G("g-artigo", "Modelo da Writing Parte 2: o artigo (~100 palavras)", 7, [
        T("Na **Writing Parte 2** do B1, você pode escolher escrever um **artigo** para uma revista ou um site (cerca de 100 palavras). O artigo da Emma mostra a estrutura:"),
        TB(["Parte", "O que fazer", "No artigo da Emma"],
           [["título", "curto e claro", "My Favorite Place in Chicago"], ["abertura", "uma pergunta ao leitor", "Do you like music?"],
            ["corpo", "2 ou 3 ideias com detalhes e quite/pretty/extremely", "It's extremely old… The room is quite dark…"],
            ["fecho", "conselho ou opinião", "If you love music, this is the place for you."]]),
        EX("t10l4-s9"), EX("t10l4-s8"), EX("t10l4-s16"), EX("t10l4-s15"),
        TIP("No exame, conte as palavras: entre 90 e 110 é o ideal. Escreva no presente, fale com o leitor (*you*) e termine com um conselho."),
    ], practice=["e1", "e2", "e3"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o artigo da Emma e responda.", "When did the Green Mill open?",
       ["In 1907.", "In 1970.", "Last year."], 0, passage=PASSAGE_ARTICLE, expl="*It opened in 1907.*"),
    MC("e2", "reading", "Leia o artigo da Emma e responda.", "Why should you go early?",
       ["Because it's extremely popular on weekends.", "Because the tickets are expensive.", "Because the music starts early."], 0, passage=PASSAGE_ARTICLE,
       expl="*Go early, because it's extremely popular on weekends.*"),
    MC("e3", "reading", "Leia o artigo da Emma e responda.", "How does Emma start the article?",
       ["With a question to the reader.", "With the price of the tickets.", "With the history of Chicago."], 0, passage=PASSAGE_ARTICLE, expl="*Do you like music?*"),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["It's quite a long article.", "It's a quite long article.", "It's quite long a article."], 0, "*quite a* + adjetivo + substantivo."),
    MC("e5", "grammar", "Qual advérbio é o mais forte?", "The concert was ___ loud.", ["extremely", "quite", "pretty"], 0, "*Extremely* = extremamente."),
    MC("e6", "grammar", "O que significa *pretty* nesta frase?", "The test was pretty easy.", ["bem (bastante)", "bonito", "pouco"], 0, "Antes de adjetivo, *pretty* = bem."),
    MC("e7", "vocabulary", "O que é *a magazine*?", "I read it in a magazine about music.", ["uma revista", "uma loja", "um jornal"], 0, "*Magazine* = revista."),
    FB("e8", "vocabulary", "Complete: \"Todo artigo precisa de um bom título.\"", "Every article needs a good [[1]].", [["title"]], "*Title* = título."),
    ORD("e9", "Monte a frase: \"A prova foi bem fácil.\"", sentence="t10l4-s2", distractors=["beautiful"]),
    LS("e10", "Qual frase você ouviu?", "t10l4-s7", "choose_text",
       ["Her readers love her posts about music.", "Her readers love her posts about movies.", "Her friends love her posts about music."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t10l4-s10", "choose_translation",
       ["A editora quer o artigo até sexta.", "A editora leu o artigo na sexta.", "O artigo saiu na sexta."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l4-s11", "dictation", accept=["Thank you for your comment!", "Thank you for your comment."], use=P),
]

LESSON = lesson(
    "intermediario-t10-l4", TOPIC, "Escrevendo um artigo",
    "Os advérbios quite, pretty, rather e extremely, o modelo de artigo da Writing Parte 2 (cerca de 100 palavras) e o vocabulário de revistas e blogs.",
    ["Graduar adjetivos com quite, pretty, rather e extremely", "Colocar quite e rather antes de a/an",
     "Escrever um artigo de cerca de 100 palavras no formato da Writing Parte 2", "Falar de revistas, blogs e leitores"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
