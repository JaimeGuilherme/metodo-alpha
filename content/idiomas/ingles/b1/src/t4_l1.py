from alpha import *

TOPIC = "intermediario-t4"
LEX = ["taught"]

SENTENCES = [
    S("t4l1-s1", "Emma is the colleague who sits next to me.", "A Emma é a colega que senta do meu lado.", highlight=["who sits"]),
    S("t4l1-s2", "I have a friend who lives in Brooklyn.", "Eu tenho uma amiga que mora no Brooklyn.", highlight=["who lives"]),
    S("t4l1-s3", "The man that owned the record store was very kind.", "O homem que era dono da loja de discos era muito gentil.", highlight=["that owned"]),
    S("t4l1-s4", "I need someone who speaks Japanese.", "Eu preciso de alguém que fale japonês.", highlight=["someone who speaks"]),
    S("t4l1-s5", "A journalist is someone who writes news stories.", "Um jornalista é alguém que escreve notícias."),
    S("t4l1-s6", "Rafa gets along with everybody at work.", "O Rafa se dá bem com todo mundo no trabalho.", highlight=["gets along with"]),
    S("t4l1-s7", "I don't get along with my landlord.", "Eu não me dou bem com o meu senhorio."),
    S("t4l1-s8", "My roommate is a student who plays the guitar at night.", "O meu colega de apartamento é um estudante que toca violão à noite."),
    S("t4l1-s9", "Never open the door to a stranger.", "Nunca abra a porta para um estranho."),
    S("t4l1-s10", "The owner of the restaurant is Sam's father.", "O dono do restaurante é o pai do Sam."),
    S("t4l1-s11", "I trust the people who work with me.", "Eu confio nas pessoas que trabalham comigo."),
    S("t4l1-s12", "Ben and Lily argue about everything.", "O Ben e a Lily discutem por tudo."),
    S("t4l1-s13", "The woman who lived next door taught me to cook.", "A mulher que morava ao lado me ensinou a cozinhar."),
    S("t4l1-s14", "Bia and Emma get along really well.", "A Bia e a Emma se dão muito bem."),
    S("t4l1-s15", "An architect is a person who plans buildings.", "Um arquiteto é uma pessoa que projeta prédios."),
    S("t4l1-s16", "My cousin is a lawyer in Miami.", "O meu primo é advogado em Miami."),
]

SITUATIONS = [
    SIT("t4l1-d1", "A equipe nova",
        "Segunda-feira, 13 de março. Na hora do almoço, a Emma e o Tom perguntam à Bia como foi a primeira reunião com a equipe nova.",
        [
            L("t4l1-d1-1", "emma", "So, how was your first meeting with the new team?", "E aí, como foi a sua primeira reunião com a equipe nova?"),
            L("t4l1-d1-2", "bia", "Good! The two designers who started last week are really nice.", "Boa! Os dois designers que começaram semana passada são muito legais."),
            L("t4l1-d1-3", "emma", "I like the designer who sits next to the window. He's very funny.", "Eu gosto do designer que senta perto da janela. Ele é muito engraçado."),
            L("t4l1-d1-4", "bia", "And the woman that came from New York is very creative.", "E a mulher que veio de Nova York é muito criativa."),
            L("t4l1-d1-5", "tom", "Do you get along with everyone, Bia?", "Você se dá bem com todo mundo, Bia?"),
            L("t4l1-d1-6", "bia", "Yes, I think so. I trust the people who work with me.", "Sim, acho que sim. Eu confio nas pessoas que trabalham comigo."),
            L("t4l1-d1-7", "tom", "That's important. A good boss is someone who listens.", "Isso é importante. Um bom chefe é alguém que escuta."),
            L("t4l1-d1-8", "emma", "And a bad boss is someone who makes everybody work late!", "E um chefe ruim é alguém que faz todo mundo trabalhar até tarde!"),
            L("t4l1-d1-9", "tom", "Wait! That isn't me!", "Espera! Esse não sou eu!"),
            L("t4l1-d1-10", "bia", "No, Tom. You're the boss that everybody likes.", "Não, Tom. Você é o chefe de quem todo mundo gosta."),
        ], 3),
    SIT("t4l1-d2", "As fotos da Linda",
        "Domingo, 12 de março. A Linda mostra ao Sam fotos antigas do Brooklyn que vão entrar no livro de memórias dela.",
        [
            L("t4l1-d2-1", "sam", "Who's this, Linda?", "Quem é esse, Linda?"),
            L("t4l1-d2-2", "linda", "That's Mr. Rossi. He's the man who owned the record store on our street.", "Esse é o Sr. Rossi. É o homem que era dono da loja de discos da nossa rua."),
            L("t4l1-d2-3", "sam", "And the woman who's next to him?", "E a mulher que está do lado dele?"),
            L("t4l1-d2-4", "linda", "That's his wife, Maria. She's the woman who taught me to cook.", "Essa é a esposa dele, Maria. É a mulher que me ensinou a cozinhar."),
            L("t4l1-d2-5", "sam", "Did you get along with them?", "Vocês se davam bem com eles?"),
            L("t4l1-d2-6", "linda", "Very well. They were the neighbors that everybody loved.", "Muito bem. Eram os vizinhos que todo mundo adorava."),
            L("t4l1-d2-7", "sam", "And who's the kid with the guitar?", "E quem é a criança com o violão?"),
            L("t4l1-d2-8", "linda", "That's me! I was a kid who wanted to be a singer.", "Sou eu! Eu era uma criança que queria ser cantora."),
            L("t4l1-d2-9", "sam", "No way! I had no idea.", "Não acredito! Eu não fazia ideia."),
            L("t4l1-d2-10", "linda", "And this is my brother Joe. We argued about everything, but we get along really well now.",
              "E esse é o meu irmão Joe. A gente discutia por tudo, mas hoje a gente se dá muito bem."),
        ], 3),
]

VOCAB = [
    V("v3-get-along", "get along (with)", "dar-se bem (com)", "phrasal verb", "ˌɡet əˈlɔːŋ", "t4l1-s6",
      note="*Get along with someone* = ter uma boa relação. Sem objeto: *Bia and Emma get along really well.* No Reino Unido: *get on (with)*.",
      tags=["phrasal-verb"]),
    V("v3-colleague", "colleague", "colega de trabalho", "substantivo", "ˈkɑːliːɡ", "t4l1-s1", note="Mais informal e comum nos EUA: *coworker*."),
    V("v3-roommate", "roommate", "colega de apartamento", "substantivo", "ˈruːmmeɪt", "t4l1-s8"),
    V("v3-landlord", "landlord", "senhorio, proprietário (do imóvel alugado)", "substantivo", "ˈlændlɔːrd", "t4l1-s7", note="Se for mulher: *landlady*."),
    V("v3-stranger", "stranger", "estranho, desconhecido", "substantivo", "ˈstreɪndʒɚ", "t4l1-s9",
      note="Falso amigo! *Stranger* é pessoa desconhecida. Estrangeiro é *foreigner*."),
    V("v3-owner", "owner", "dono, proprietário", "substantivo", "ˈoʊnɚ", "t4l1-s10", note="Vem de *own* (A2): *own a store* = ser dono de uma loja."),
    V("v3-journalist", "journalist", "jornalista", "substantivo", "ˈdʒɝːnəlɪst", "t4l1-s5"),
    V("v3-architect", "architect", "arquiteto", "substantivo", "ˈɑːrkɪtekt", "t4l1-s15", note="O **ch** soa como **k**: \"ÁR-ki-tect\"."),
    V("v3-lawyer", "lawyer", "advogado", "substantivo", "ˈlɔːjɚ", "t4l1-s16"),
    V("v3-trust", "trust", "confiar (em)", "verbo", "trʌst", "t4l1-s11", note="Sem preposição: *I trust you* (✗ *trust in you* no dia a dia)."),
    V("v3-argue", "argue", "discutir, brigar (com palavras)", "verbo", "ˈɑːrɡjuː", "t4l1-s12",
      note="*Argue about something* / *argue with someone*. O substantivo é *argument* (discussão, não \"argumento\" só)."),
]

GRAMMAR = [
    G("g-rel-who", "A pessoa que…: who / that", 7, [
        T("Para dizer **qual pessoa** é, use uma oração relativa com **who** ou **that** logo depois do substantivo. Sem vírgulas: a informação é essencial para saber de quem se fala."),
        PAT("Estrutura", "<pessoa>", "who / that", "<verbo…>"),
        TB(["Frase", "Tradução"],
           [["Emma is the colleague who sits next to me.", "A Emma é a colega que senta do meu lado."],
            ["The man that owned the record store was kind.", "O homem que era dono da loja de discos era gentil."],
            ["I trust the people who work with me.", "Confio nas pessoas que trabalham comigo."],
            ["You're the boss that everybody likes.", "Você é o chefe de quem todo mundo gosta."]]),
        T("Para pessoas, **who** é o mais comum; **that** também é correto e um pouco mais informal. Para coisas, você vai ver *which* e *that* na próxima lição."),
        TIP("Verbo irregular útil nas histórias: **teach → taught** (ensinar). *The woman who lived next door taught me to cook.*"),
        EX("t4l1-s1"), EX("t4l1-s2"), EX("t4l1-s3"), EX("t4l1-s13"),
        WARN("✗ *The man which owned the store…* → ✓ *The man who owned the store…*\n\n✗ *I have a friend who he lives in Brooklyn.* → ✓ *I have a friend who lives in Brooklyn.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-definir-pessoas", "Definir pessoas: someone who / a person who", 5, [
        T("Quando você não sabe uma palavra (ou quer explicar uma profissão), descreva a pessoa com **someone who…** ou **a person who…**:\n\n"
          "- *A journalist is someone who writes news stories.*\n- *An architect is a person who plans buildings.*\n- *I need someone who speaks Japanese.*\n\n"
          "Essa estratégia vale ouro no Speaking do B1 Preliminary e volta na lição 5 do Tópico."),
        EX("t4l1-s4"), EX("t4l1-s5"), EX("t4l1-s15"),
        TIP("*Get along with* é ótimo para falar de relações: *I get along with my landlord* (me dou bem), *We don't get along* (a gente não se dá bem)."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Emma is the colleague ___ sits next to me.", ["who", "which", "she"], 0, "Para pessoas: *who* (ou *that*)."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I have a friend who lives in Brooklyn.", "I have a friend who she lives in Brooklyn.", "I have a friend which lives in Brooklyn."], 0,
       "*Who* já é o sujeito: não repita *she*."),
    FB("e3", "grammar", "Complete: \"A mulher que morava ao lado me ensinou a cozinhar.\"", "The woman [[1]] lived next door taught me to cook.", [["who", "that"]],
       "Para pessoas: *who* ou *that*."),
    MC("e4", "grammar", "Complete a frase.", "The man ___ owned the record store was very kind.", ["that", "which", "he"], 0, "*That* também serve para pessoas."),
    MC("e5", "vocabulary", "Complete a definição.", "A journalist is someone ___ writes news stories.", ["who", "what", "where"], 0, "*Someone who* + verbo."),
    MC("e6", "vocabulary", "O que significa *stranger*?", "Never open the door to a stranger.", ["desconhecido", "estrangeiro", "vizinho"], 0,
       "Falso amigo: *stranger* = desconhecido. Estrangeiro é *foreigner*."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Rafa gets ___ with everybody at work.", ["along", "up", "out"], 0, "*Get along with* = dar-se bem com."),
    MC("e8", "vocabulary", "Quem é o *landlord*?", "I don't get along with my landlord.", ["o dono do imóvel alugado", "o vizinho de cima", "o colega de apartamento"], 0,
       "*Landlord* = senhorio, dono do imóvel alugado."),
    ORD("e9", "Monte a frase: \"Eu confio nas pessoas que trabalham comigo.\"", sentence="t4l1-s11", distractors=["which"]),
    LS("e10", "Qual frase você ouviu?", "t4l1-s14", "choose_text",
       ["Bia and Emma get along really well.", "Bia and Emma don't get along very well.", "Bia and Emma go along really well."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t4l1-s8", "choose_translation",
       ["O meu colega de apartamento é um estudante que toca violão à noite.", "O meu vizinho é um estudante que toca violão à noite.",
        "O meu colega de trabalho toca violão à noite."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l1-s10", "dictation", accept=["The owner of the restaurant is Sam's father."], use=P),
]

LESSON = lesson(
    "intermediario-t4-l1", TOPIC, "A pessoa que…",
    "Orações relativas com who e that para pessoas, definir alguém com someone who…, vocabulário de relações e profissões e o phrasal verb get along (with).",
    ["Dizer de qual pessoa você fala com who e that", "Definir profissões e pessoas com someone who…",
     "Falar de colegas, vizinhos e relações", "Usar get along (with) para relações"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
