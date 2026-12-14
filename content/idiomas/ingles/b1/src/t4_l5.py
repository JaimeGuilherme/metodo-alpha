from alpha import *

TOPIC = "intermediario-t4"
LEX = ["cut"]

SENTENCES = [
    S("t4l5-s1", "It's a thing which you use to open cans.", "É uma coisa que você usa para abrir latas.", highlight=["a thing which you use to"]),
    S("t4l5-s2", "It's something that you use for cutting vegetables.", "É algo que você usa para cortar legumes.", highlight=["something that you use for"]),
    S("t4l5-s3", "It's a kind of big spoon.", "É um tipo de colher grande.", highlight=["a kind of"]),
    S("t4l5-s4", "It's similar to a knife, but smaller.", "É parecido com uma faca, mas menor.", highlight=["similar to"]),
    S("t4l5-s5", "What's the word for the thing you use to cut bread?", "Qual é a palavra para a coisa que você usa para cortar pão?"),
    S("t4l5-s6", "I don't know the word, but it's a place where you can buy bread.", "Não sei a palavra, mas é um lugar onde você compra pão."),
    S("t4l5-s7", "You need a hammer and a ladder for that job.", "Você precisa de um martelo e de uma escada para esse serviço."),
    S("t4l5-s8", "Do you have a can opener?", "Você tem um abridor de latas?"),
    S("t4l5-s9", "Be careful with that knife!", "Cuidado com essa faca!"),
    S("t4l5-s10", "Put the onions in the frying pan.", "Coloque as cebolas na frigideira."),
    S("t4l5-s11", "Cook the potatoes in a big pot.", "Cozinhe as batatas numa panela grande."),
    S("t4l5-s12", "Use the peeler for the potatoes.", "Use o descascador para as batatas."),
    S("t4l5-s13", "Cut the onion on the cutting board.", "Corte a cebola na tábua."),
    S("t4l5-s14", "Put the cake in the oven for forty minutes.", "Coloque o bolo no forno por quarenta minutos."),
    S("t4l5-s15", "There's a lot of stuff in my kitchen.", "Tem um monte de coisa na minha cozinha."),
    S("t4l5-s16", "What do you call a person who fixes cars?", "Como se chama uma pessoa que conserta carros?"),
    S("t4l5-s17", "A hammer is a tool.", "Um martelo é uma ferramenta."),
]

SITUATIONS = [
    SIT("t4l5-d1", "A coisa que descasca batata",
        "Sábado, 25 de março. O Rafa está aprendendo a cozinhar e vai fazer o jantar para a Bia. No meio da receita, liga para o Sam.",
        [
            L("t4l5-d1-1", "rafa", "Sam, help! I'm cooking dinner for Bia, and I need a… a thing.", "Sam, socorro! Estou fazendo o jantar para a Bia e preciso de uma… uma coisa."),
            L("t4l5-d1-2", "sam", "What thing? Describe it.", "Que coisa? Descreve."),
            L("t4l5-d1-3", "rafa", "It's a small kitchen tool. You use it for cleaning potatoes before you cook them.",
              "É uma ferramenta pequena de cozinha. Você usa para limpar as batatas antes de cozinhar."),
            L("t4l5-d1-4", "sam", "A peeler?", "Um descascador?"),
            L("t4l5-d1-5", "rafa", "Yes! A peeler. I don't have one. And what's the word for the wooden thing you cut onions on?",
              "Isso! Um descascador. Eu não tenho. E qual é a palavra para aquela coisa de madeira em que você corta cebola?"),
            L("t4l5-d1-6", "sam", "A cutting board! Rafa, you need some tools in that kitchen.", "Uma tábua! Rafa, você precisa de umas ferramentas nessa cozinha."),
            L("t4l5-d1-7", "rafa", "I know. I only have a pot, a knife and a frying pan.", "Eu sei. Eu só tenho uma panela, uma faca e uma frigideira."),
            L("t4l5-d1-8", "sam", "Come to the restaurant. My mother has a lot of kitchen stuff.", "Vem ao restaurante. A minha mãe tem um monte de coisa de cozinha."),
            L("t4l5-d1-9", "rafa", "Thanks! I'm on the way.", "Valeu! Estou indo."),
        ], 3),
    SIT("t4l5-d2", "A palavra que sumiu",
        "Domingo, 26 de março. A Emma visita a Linda, que quer pegar umas fotos antigas para o livro.",
        [
            L("t4l5-d2-1", "linda", "Emma, dear, can you help me? I need something tall that I can stand on.",
              "Emma, querida, você me ajuda? Eu preciso de uma coisa alta em que eu possa subir."),
            L("t4l5-d2-2", "emma", "A ladder?", "Uma escada?"),
            L("t4l5-d2-3", "linda", "Yes, a ladder! I can never remember that word.", "Isso, uma escada! Eu nunca lembro dessa palavra."),
            L("t4l5-d2-4", "emma", "Why do you need a ladder?", "Para que você precisa de uma escada?"),
            L("t4l5-d2-5", "linda", "My old photos are in a box on the top shelf.", "As minhas fotos antigas estão numa caixa na prateleira de cima."),
            L("t4l5-d2-6", "emma", "I'm tall. I can get the box for you. Don't stand on a chair!", "Eu sou alta. Eu pego a caixa para você. Não suba numa cadeira!"),
            L("t4l5-d2-7", "linda", "Thank you. When I can't remember a word, I describe it. It's my secret.", "Obrigada. Quando eu não lembro uma palavra, eu descrevo. É o meu segredo."),
            L("t4l5-d2-8", "emma", "That's a great idea for the exam, too. You say what the thing does.", "Essa é uma ótima ideia para a prova também. Você diz o que a coisa faz."),
            L("t4l5-d2-9", "linda", "That's right, dear.", "Isso mesmo, querida."),
        ], 3),
]

VOCAB = [
    V("v3-tool", "tool", "ferramenta", "substantivo", "tuːl", "t4l5-s17", note="*Toolbox* = caixa de ferramentas."),
    V("v3-hammer", "hammer", "martelo", "substantivo", "ˈhæmɚ", "t4l5-s7"),
    V("v3-ladder", "ladder", "escada (portátil)", "substantivo", "ˈlædɚ", "t4l5-s7", note="A escada de um prédio, fixa, é *stairs* (A2)."),
    V("v3-knife", "knife", "faca", "substantivo", "naɪf", "t4l5-s9", note="O **k** é mudo: \"NAIF\". Plural: *knives*."),
    V("v3-frying-pan", "frying pan", "frigideira", "substantivo", "ˈfraɪɪŋ pæn", "t4l5-s10", note="Vem de *fry* (fritar)."),
    V("v3-pot", "pot", "panela", "substantivo", "pɑːt", "t4l5-s11"),
    V("v3-peeler", "peeler", "descascador", "substantivo", "ˈpiːlɚ", "t4l5-s12", note="Vem de *peel* (descascar)."),
    V("v3-cutting-board", "cutting board", "tábua de cortar", "substantivo", "ˈkʌt̬ɪŋ bɔːrd", "t4l5-s13"),
    V("v3-can-opener", "can opener", "abridor de latas", "substantivo", "ˈkæn ˌoʊpənɚ", "t4l5-s8"),
    V("v3-oven", "oven", "forno", "substantivo", "ˈʌvən", "t4l5-s14", note="Pronúncia: \"Â-ven\" (não \"ou-ven\")."),
    V("v3-stuff", "stuff", "coisas, troços (informal)", "substantivo", "stʌf", "t4l5-s15", note="Incontável: *a lot of stuff* (✗ *stuffs*)."),
    V("v3-similar", "similar (to)", "parecido (com)", "adjetivo", "ˈsɪmələr", "t4l5-s4", note="Com **to**: *similar to a knife*."),
]

GRAMMAR = [
    G("g-definir-coisas", "Quando falta a palavra: descreva", 7, [
        T("Ninguém sabe todas as palavras, nem em português. Quando faltar uma, **descreva** usando as orações relativas do Tópico:"),
        TB(["Para", "Estrutura", "Exemplo"],
           [["objetos", "a thing which/that you use to + verbo", "It's a thing which you use to open cans."],
            ["objetos", "something you use for + -ing", "It's something that you use for cutting vegetables."],
            ["pessoas", "a person who…", "It's a person who fixes cars."],
            ["lugares", "a place where…", "It's a place where you can buy bread."],
            ["comparar", "a kind of… / similar to…", "It's a kind of big spoon. It's similar to a knife."]]),
        T("Repare: **use to** + verbo (*use to open*) ou **use for** + -ing (*use for cutting*). E para pedir a palavra: *What's the word for…?* / *What do you call…?*. "
          "O verbo *cut* (cortar) é irregular sem mudança: *cut, cut, cut*."),
        EX("t4l5-s1"), EX("t4l5-s2"), EX("t4l5-s3"), EX("t4l5-s4"),
        WARN("✗ *It's a thing for open cans.* → ✓ *It's a thing for opening cans.* / ✓ *…which you use to open cans.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-speaking-p3", "Estratégia de Speaking: não pare, descreva", 5, [
        T("Na Parte 3 de Speaking do B1 Preliminary, você conversa com outro candidato sobre figuras de opções (lugares, objetos, atividades). "
          "Se não souber o nome de alguma coisa, **não pare e não mude para o português**: descreva.\n\n"
          "- *I don't know the word, but it's a place where…*\n- *It's a kind of…*\n- *It's similar to…, but bigger.*\n- *What do you call the thing which…?*\n\n"
          "O examinador avalia se você **mantém a conversa**, não se sabe cada palavra."),
        EX("t4l5-s5"), EX("t4l5-s6"), EX("t4l5-s16"),
        TIP("Treine em casa: escolha cinco objetos da cozinha e descreva cada um em inglês sem dizer o nome. Se alguém conseguir adivinhar, funcionou."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a definição.", "It's a thing which you use ___ cans.", ["to open", "for open", "opening"], 0, "*Use to* + verbo."),
    MC("e2", "grammar", "Complete a definição.", "It's something that you use for ___ vegetables.", ["cutting", "cut", "to cut"], 0, "*Use for* + -ing."),
    MC("e3", "grammar", "Complete a definição.", "It's a place ___ you can buy bread.", ["where", "which", "who"], 0, "Lugar: *where*."),
    FB("e4", "grammar", "Complete: \"É parecido com uma faca, mas menor.\"", "It's similar [[1]] a knife, but smaller.", [["to"]], "*Similar to*."),
    MC("e5", "vocabulary", "Adivinhe a palavra.", "It's a thing which you use to open cans.", ["a can opener", "a peeler", "a ladder"], 0, "*Can opener* = abridor de latas."),
    MC("e6", "vocabulary", "Adivinhe a palavra.", "It's a person who fixes cars.", ["a mechanic", "a lawyer", "an artist"], 0, "*Mechanic* = mecânico."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Put the cake in the ___ for forty minutes.", ["oven", "pot", "frying pan"], 0, "*Oven* = forno."),
    MC("e8", "vocabulary", "O que é uma *ladder*?", "You need a hammer and a ladder for that job.", ["escada portátil", "escada do prédio", "martelo"], 0,
       "*Ladder* = escada portátil; a escada do prédio é *stairs*."),
    ORD("e9", "Monte a frase: \"É um tipo de colher grande.\"", sentence="t4l5-s3", distractors=["for"]),
    LS("e10", "Qual frase você ouviu?", "t4l5-s13", "choose_text",
       ["Cut the onion on the cutting board.", "Cut the onions on the cutting board.", "Put the onion on the cutting board."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t4l5-s15", "choose_translation",
       ["Tem um monte de coisa na minha cozinha.", "A minha cozinha está vazia.", "Tem muita gente na minha cozinha."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l5-s8", "dictation", accept=["Do you have a can opener?"], use=P),
]

LESSON = lesson(
    "intermediario-t4-l5", TOPIC, "É uma coisa que se usa para…",
    "Definir palavras que você não sabe (a thing which you use to…, a person who…, a place where…), a estratégia do Speaking Parte 3 e o vocabulário de ferramentas e utensílios.",
    ["Descrever um objeto quando falta a palavra", "Usar use to + verbo e use for + -ing",
     "Nomear ferramentas e utensílios de cozinha", "Manter a conversa no Speaking sem parar por causa de uma palavra"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
