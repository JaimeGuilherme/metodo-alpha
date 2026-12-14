from alpha import *

TOPIC = "intermediario-t1"
LEX = []

MEMOIR = [
    ("t1l6-d1-1", "I grew up in Brooklyn in the 1970s and 1980s.", "Eu cresci no Brooklyn nos anos 1970 e 1980.",
     "I grew up in Brooklyn in the nineteen seventies and nineteen eighties."),
    ("t1l6-d1-2", "My family used to live in a small apartment near Coney Island.", "A minha família morava num apartamento pequeno perto de Coney Island.", None),
    ("t1l6-d1-3", "In the summer, we used to go to the beach every weekend.", "No verão, a gente ia à praia todo fim de semana.", None),
    ("t1l6-d1-4", "There used to be a record store on our street.", "Tinha uma loja de discos na nossa rua.", None),
    ("t1l6-d1-5", "When I was a teenager, I went there every Saturday.", "Quando eu era adolescente, eu ia lá todo sábado.", None),
    ("t1l6-d1-6", "We didn't use to send messages. We called our friends from a pay phone.",
     "A gente não mandava mensagens. A gente ligava para os amigos de um orelhão.", None),
    ("t1l6-d1-7", "My father had an old typewriter, and I used to write stories on it.",
     "O meu pai tinha uma máquina de escrever velha, e eu escrevia histórias nela.", None),
    ("t1l6-d1-8", "I've been writing since I was a teenager.", "Eu escrevo desde a adolescência.", None),
    ("t1l6-d1-9", "The neighborhood has changed a lot in four decades.", "O bairro mudou muito em quatro décadas.", None),
    ("t1l6-d1-10", "The record store isn't there anymore, and the pay phones have disappeared.",
     "A loja de discos não está mais lá, e os orelhões desapareceram.", None),
    ("t1l6-d1-11", "But some things are still the same: the sea, the noise and the pizza.",
     "Mas algumas coisas continuam iguais: o mar, o barulho e a pizza.", None),
]
PASSAGE_MEMOIR = " ".join(t for _, t, _, _ in MEMOIR)

SENTENCES = [
    S("t1l6-s1", "Linda is writing a memoir about Brooklyn.", "A Linda está escrevendo um livro de memórias sobre o Brooklyn."),
    S("t1l6-s2", "A lot has changed in the last decade.", "Muita coisa mudou na última década."),
    S("t1l6-s3", "My grandfather used to write letters on a typewriter.", "O meu avô escrevia cartas numa máquina de escrever."),
    S("t1l6-s4", "There used to be a pay phone on every corner.", "Tinha um orelhão em cada esquina."),
    S("t1l6-s5", "We used to buy records at the record store.", "A gente comprava discos na loja de discos."),
    S("t1l6-s6", "Some places have disappeared, but the sea is still the same.", "Alguns lugares desapareceram, mas o mar continua o mesmo."),
]

SITUATIONS = [
    SIT("t1l6-d1", "As memórias da Linda",
        "A Linda lê para os vizinhos o começo do livro de memórias que está escrevendo. Ouça a leitura.",
        [L(i, "linda", t, tr, tts=tts) for i, t, tr, tts in MEMOIR], 4),
    SIT("t1l6-d2", "Resoluções para 2028",
        "Sexta-feira, 28 de janeiro. A turma janta no apartamento da Bia. Cada um conta como estão indo as resoluções do ano.",
        [
            L("t1l6-d2-1", "bia", "OK, everyone! February starts next week. How are your resolutions going?",
              "Muito bem, gente! Fevereiro começa semana que vem. Como estão indo as resoluções de vocês?"),
            L("t1l6-d2-2", "rafa", "Great! I've given up candy, and I've been going to the gym every morning.",
              "Ótimas! Eu larguei os doces e ando indo à academia todas as manhãs."),
            L("t1l6-d2-3", "emma", "Rafa at the gym! Things have really changed.", "O Rafa na academia! As coisas mudaram mesmo."),
            L("t1l6-d2-4", "tom", "I took up pottery in December. I've made five cups so far.", "Eu comecei a fazer cerâmica em dezembro. Já fiz cinco canecas até agora."),
            L("t1l6-d2-5", "sam", "Are they still in one piece?", "Elas ainda estão inteiras?"),
            L("t1l6-d2-6", "tom", "Most of them!", "A maioria!"),
            L("t1l6-d2-7", "emma", "I've been training for the triathlon. I swim three times a week now.", "Eu ando treinando para o triatlo. Agora eu nado três vezes por semana."),
            L("t1l6-d2-8", "bia", "And you, Sam?", "E você, Sam?"),
            L("t1l6-d2-9", "sam", "I no longer work at the café on weekdays. I'm saving money for a big plan.",
              "Eu não trabalho mais no café durante a semana. Estou guardando dinheiro para um grande plano."),
            L("t1l6-d2-10", "rafa", "What plan? Go on!", "Que plano? Conta!"),
            L("t1l6-d2-11", "sam", "It's a secret. You'll see in March.", "É segredo. Vocês vão ver em março."),
            L("t1l6-d2-12", "linda", "My resolution was to write a book, and I've written three chapters.", "A minha resolução era escrever um livro, e já escrevi três capítulos."),
            L("t1l6-d2-13", "bia", "Linda read us the first page. It was beautiful.", "A Linda leu a primeira página para a gente. Ficou linda."),
            L("t1l6-d2-14", "linda", "Thank you, dear. We used to get together like this in Brooklyn. I've missed it.",
              "Obrigada, querida. A gente se reunia assim no Brooklyn. Eu senti falta disso."),
        ], 4),
]

VOCAB = [
    V("v3-memoir", "memoir", "livro de memórias", "substantivo", "ˈmemwɑːr", "t1l6-s1",
      note="Pronúncia: \"MÉM-uar\". *Write a memoir*. As lembranças em si são *memories* (A2)."),
    V("v3-decade", "decade", "década", "substantivo", "ˈdekeɪd", "t1l6-s2",
      note="*The 1980s* (lê-se *the nineteen eighties*) = os anos 1980."),
    V("v3-typewriter", "typewriter", "máquina de escrever", "substantivo", "ˈtaɪpraɪt̬ɚ", "t1l6-s3"),
    V("v3-pay-phone", "pay phone", "telefone público, orelhão", "substantivo", "ˈpeɪ foʊn", "t1l6-s4"),
    V("v3-record-store", "record store", "loja de discos", "substantivo", "ˈrekɚd stɔːr", "t1l6-s5",
      note="*Record* (A2) aqui é o disco de vinil. Pronúncia do substantivo: REC-ord."),
    V("v3-disappear", "disappear", "desaparecer, sumir", "verbo", "ˌdɪsəˈpɪr", "t1l6-s6", note="O contrário é *appear* (aparecer)."),
]

GRAMMAR = [
    G("g-revisao-t1", "Revisão: o passado que mudou e o presente que continua", 6, [
        T("O Tópico juntou as formas de falar de **hábitos e mudanças**. Numa narrativa de memórias, elas aparecem lado a lado:\n\n"
          "- **used to / didn't use to**: hábitos e estados do passado que acabaram;\n"
          "- **past simple**: fatos únicos, durações exatas e a sequência da história;\n"
          "- **present perfect** (simples e contínuo): o que mudou até hoje e o que continua;\n"
          "- **still / not… anymore / no longer**: o que continua e o que parou."),
        TB(["Ideia", "Forma", "Exemplo do texto da Linda"],
           [["hábito que acabou", "used to", "We used to go to the beach every weekend."],
            ["algo que existia", "there used to be", "There used to be a record store on our street."],
            ["mudança até hoje", "present perfect", "The neighborhood has changed a lot."],
            ["atividade que continua", "present perfect continuous", "I've been writing since I was a teenager."],
            ["o que parou / o que continua", "not… anymore / still", "It isn't there anymore. Some things are still the same."]]),
        EX("t1l6-s3"), EX("t1l6-s4"), EX("t1l6-s6"),
        WARN("✗ *I use to go to the beach when I was a kid.* → ✓ *I used to go…*\n\n✗ *The neighborhood changed a lot since 1985.* → ✓ *The neighborhood has changed a lot since 1985.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-escrita-then-now", "Modelo de escrita: antes e agora (artigo de ~100 palavras)", 6, [
        T("Na Parte 2 de Writing do B1 Preliminary, uma das opções é um **artigo** curto de cerca de 100 palavras. Um tema clássico é *My neighborhood: then and now*. Modelo:\n\n"
          "> *When I was a kid, I used to live in a quiet neighborhood in Belo Horizonte. There used to be a small playground on my street, and we played hide-and-seek there every afternoon. My grandmother lived next to us, and the whole family used to get together on Sundays.*\n>\n"
          "> *The neighborhood has changed a lot. The playground isn't there anymore, and the streets are crowded now. But some things are still the same: the bakery on the corner and our Sunday lunch. I've been living in Chicago for two years, but I still miss it.*"),
        T("**Checklist do seu texto:** (1) um parágrafo para **antes** (*used to*, *there used to be*) e outro para **agora** (*present perfect*, *still*, *anymore*); "
          "(2) pelo menos um exemplo concreto em cada parágrafo; (3) uma frase final pessoal; (4) entre 90 e 110 palavras. "
          "O app não corrige a escrita: releia em voz alta e confira o checklist."),
        CULT("Livros de memórias (*memoirs*) são um gênero muito popular nos EUA, inclusive escritos por pessoas comuns em oficinas de escrita de bibliotecas e centros comunitários."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia as memórias da Linda e responda.", "Where did Linda's family use to live?",
       ["In a small apartment near Coney Island.", "In a big house in Chicago.", "Above the record store."], 0, passage=PASSAGE_MEMOIR,
       expl="*My family used to live in a small apartment near Coney Island.*"),
    MC("e2", "reading", "Leia as memórias da Linda e responda.", "How did Linda call her friends?",
       ["From a pay phone.", "From her cell phone.", "She sent them messages."], 0, passage=PASSAGE_MEMOIR,
       expl="*We called our friends from a pay phone.*"),
    MC("e3", "reading", "Leia as memórias da Linda e responda.", "What is still the same in the neighborhood?",
       ["The sea, the noise and the pizza.", "The record store.", "The pay phones."], 0, passage=PASSAGE_MEMOIR,
       expl="*But some things are still the same: the sea, the noise and the pizza.*"),
    MC("e4", "grammar", "Complete a frase.", "The neighborhood ___ a lot in four decades.", ["has changed", "used to change", "is changing"], 0,
       "Mudança até hoje: *present perfect*."),
    MC("e5", "grammar", "Complete a frase.", "There ___ a record store on our street, but it isn't there anymore.", ["used to be", "use to be", "has been"], 0,
       "Algo que existia e não existe mais: *there used to be*."),
    MC("e6", "grammar", "Complete a frase.", "I've been writing ___ I was a teenager.", ["since", "for", "during"], 0,
       "Ponto de partida (*I was a teenager*): **since**."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "My grandfather used to write letters on a ___.", ["typewriter", "pay phone", "memoir"], 0,
       "*Typewriter* = máquina de escrever."),
    FB("e8", "vocabulary", "Complete: \"Alguns lugares desapareceram.\"", "Some places have [[1]].", [["disappeared"]],
       "*Disappear* = desaparecer; particípio regular, com -ed."),
    ORD("e9", "Monte a frase: \"Tinha um orelhão em cada esquina.\"", sentence="t1l6-s4", distractors=["use"]),
    LS("e10", "Qual frase você ouviu?", "t1l6-s2", "choose_text",
       ["A lot has changed in the last decade.", "A lot changed in the last decade.", "Not a lot has changed in the last decade."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t1l6-s5", "choose_translation",
       ["A gente comprava discos na loja de discos.", "A gente vendia discos na loja de discos.", "A gente vai comprar discos na loja de discos."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t1l6-s1", "dictation", accept=["Linda is writing a memoir about Brooklyn."], use=P),
]

LESSON = lesson(
    "intermediario-t1-l6", TOPIC, "Integração: as memórias da Linda",
    "Revisão do Tópico com o livro de memórias da Linda sobre o Brooklyn e o jantar de resoluções da turma, com um modelo de artigo antes e agora.",
    ["Entender uma narrativa de memórias com used to e o present perfect", "Contar o que mudou e o que continua igual",
     "Acompanhar uma conversa longa com os seis personagens", "Escrever um artigo curto sobre o seu bairro, antes e agora"],
    28, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
