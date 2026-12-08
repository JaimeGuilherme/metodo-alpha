from alpha import *

TOPIC = "basico-t3"

SENTENCES = [
    S("t3l3-s1", "Is there a bank near here?", "Tem um banco aqui perto?", highlight=["near here"]),
    S("t3l3-s2", "Yes, there is. It's on Clark Street.", "Sim, tem. Fica na Clark Street.", highlight=["on"]),
    S("t3l3-s3", "There's a supermarket next to the park.", "Tem um supermercado ao lado do parque."),
    S("t3l3-s4", "The pharmacy is between the bank and the café.", "A farmácia fica entre o banco e o café."),
    S("t3l3-s5", "The library is in front of the museum.", "A biblioteca fica na frente do museu."),
    S("t3l3-s6", "It's a bookstore, not a library.", "É uma livraria, não uma biblioteca."),
    S("t3l3-s7", "Are there any restaurants near here?", "Tem restaurantes aqui perto?"),
    S("t3l3-s8", "Yes, there are. There's a Mexican restaurant on Main Street.", "Sim, tem. Tem um restaurante mexicano na Main Street."),
    S("t3l3-s9", "The hospital is near the station.", "O hospital fica perto da estação."),
    S("t3l3-s10", "There isn't a station near here.", "Não tem estação aqui perto."),
    S("t3l3-s11", "There's a café and a bookstore on this street.", "Tem um café e uma livraria nesta rua."),
    S("t3l3-s12", "There's a park near here. The park is big.", "Tem um parque aqui perto. O parque é grande.", highlight=["a park", "The park"]),
    S("t3l3-s13", "The museum is new, and the library is old.", "O museu é novo, e a biblioteca é antiga."),
]

SITUATIONS = [
    SIT("t3l3-d1", "O bairro da Bia",
        "No café, a Bia pergunta ao Sam o que tem no bairro.",
        [
            L("t3l3-d1-1", "bia", "Sam, is there a supermarket near here?", "Sam, tem um supermercado aqui perto?"),
            L("t3l3-d1-2", "sam", "Yes, there is. It's on Clark Street, next to the bank.", "Tem, sim. Fica na Clark Street, ao lado do banco."),
            L("t3l3-d1-3", "bia", "And is there a pharmacy?", "E tem farmácia?"),
            L("t3l3-d1-4", "sam", "Yes. The pharmacy is between the supermarket and the bookstore.", "Tem. A farmácia fica entre o supermercado e a livraria."),
            L("t3l3-d1-5", "bia", "A bookstore! Is there a library, too?", "Uma livraria! Tem biblioteca também?"),
            L("t3l3-d1-6", "sam", "No, there isn't. The library is near the station.", "Não, não tem. A biblioteca fica perto da estação."),
            L("t3l3-d1-7", "bia", "Are there any Mexican restaurants?", "Tem restaurantes mexicanos?"),
            L("t3l3-d1-8", "sam", "Yes, there are! There's a Mexican restaurant on Main Street. It's my family's restaurant!",
              "Tem, sim! Tem um restaurante mexicano na Main Street. É o restaurante da minha família!"),
            L("t3l3-d1-9", "bia", "Oh, nice!", "Ah, que legal!"),
        ], 2),
    SIT("t3l3-d2", "Um café perto de casa",
        "No escritório, o Tom puxa conversa com a Bia.",
        [
            L("t3l3-d2-1", "tom", "Bia, is there a café near your apartment?", "Bia, tem um café perto do seu apartamento?"),
            L("t3l3-d2-2", "bia", "Yes, there is. It's Sam's café.", "Tem, sim. É o café do Sam."),
            L("t3l3-d2-3", "tom", "And is there a park?", "E tem parque?"),
            L("t3l3-d2-4", "bia", "Yes. There's a park near my apartment, too. The park is big.", "Tem. Tem um parque perto do meu apartamento também. O parque é grande."),
        ], 1),
]

VOCAB = [
    V("v-bank", "bank", "banco (instituição)", "substantivo", "bæŋk", "t3l3-s1", note="Banco de sentar é *bench*."),
    V("v-supermarket", "supermarket", "supermercado", "substantivo", "ˈsuːpɚˌmɑːrkɪt", "t3l3-s3", note="Sílaba forte na primeira: \"SUU-pər-már-kit\"."),
    V("v-pharmacy", "pharmacy", "farmácia", "substantivo", "ˈfɑːrməsi", "t3l3-s4",
      note="Nos EUA, também se diz *drugstore* (que vende remédios e outras coisas)."),
    V("v-library", "library", "biblioteca", "substantivo", "ˈlaɪbreri", "t3l3-s5",
      note="**Falso cognato:** *library* é **biblioteca**. Livraria é *bookstore*."),
    V("v-bookstore", "bookstore", "livraria", "substantivo", "ˈbʊkstɔːr", "t3l3-s6", note="*Book* (livro) + *store* (loja)."),
    V("v-park", "park", "parque", "substantivo", "pɑːrk", "t3l3-s12"),
    V("v-restaurant", "restaurant", "restaurante", "substantivo", "ˈrestərɑːnt", "t3l3-s7",
      note="Sílaba forte na primeira: \"RÉS-tə-ránt\". O *au* quase some."),
    V("v-hospital", "hospital", "hospital", "substantivo", "ˈhɑːspɪtəl", "t3l3-s9", note="*H* aspirado e força na primeira: \"HÁS-pi-təl\"."),
    V("v-station", "station", "estação", "substantivo", "ˈsteɪʃən", "t3l3-s10", note="Começa direto no *s*: \"STÊI-shən\", não \"istêishən\"."),
    V("v-street", "street", "rua", "substantivo", "striːt", "t3l3-s11",
      note="Com nome de rua, use **on**: *on Clark Street*. Nos nomes, vem depois e com maiúscula."),
    V("v-cafe", "café", "café (o lugar), cafeteria", "substantivo", "kæˈfeɪ", "t3l3-s4",
      note="O lugar. A bebida é *coffee* (Tópico 6)."),
    V("v-museum", "museum", "museu", "substantivo", "mjuːˈziːəm", "t3l3-s5", note="Sílaba forte no meio: \"miu-ZÍI-əm\"."),
]

GRAMMAR = [
    G("g-near-here", "Is there a… near here?", 5, [
        T("Para saber se algo existe perto de você, junte o *there is* da lição 1 com **near here** (aqui perto)."),
        PAT("Pergunta", "Is there a", "<lugar>", "near here?"),
        PAT("Resposta", "Yes, there is. It's", "on / next to / near", "<lugar>."),
        EX("t3l3-s1"), EX("t3l3-s2"), EX("t3l3-s7"), EX("t3l3-s8"), EX("t3l3-s10"),
        T("Rua com nome leva **on**: *on Clark Street*, *on Main Street*."),
    ], practice=["e2", "e3"]),
    G("g-a-the", "A e the: primeira vez × já conhecido", 4, [
        T("**A/an** apresenta algo pela primeira vez (um entre muitos). **The** fala de algo que os dois já sabem qual é: porque já foi citado ou porque só existe um ali."),
        EX("t3l3-s12"),
        T("- *There's **a** park near here. **The** park is big.* (citado antes)\n- *The hospital is near **the** station.* (a estação do bairro: só tem uma)"),
        EX("t3l3-s9"),
    ], practice=["e6"]),
    G("g-placas", "Placas e falsos cognatos da cidade", 3, [
        WARN("**Falsos cognatos que confundem na rua:**\n\n"
             "- *library* = **biblioteca** (livraria é *bookstore*);\n"
             "- **PUSH** na porta = **empurre** (puxe é **PULL**);\n"
             "- **EXIT** = **saída** (não tem nada a ver com \"êxito\")."),
        EX("t3l3-s6"),
        CULT("Placas que você vai ver todo dia: **OPEN** (aberto), **CLOSED** (fechado), **PUSH** (empurre), **PULL** (puxe), **EXIT** (saída) e **RESTROOMS** (banheiros)."),
    ], practice=["e4", "e5"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Qual é o lugar onde se compram remédios?", "Escolha o lugar.", ["pharmacy", "library", "bank"], 0),
    MC("e2", "grammar", "Complete a pergunta.", "Is there a bank ___ here?", ["near", "next", "between"], 0),
    FB("e3", "grammar", "Complete: \"Fica na Clark Street.\"", "It's [[1]] Clark Street.", [["on"]], "Rua com nome → **on**."),
    MC("e4", "vocabulary", "O que significa *library*?", "library", ["biblioteca", "livraria", "loja"], 0,
       "Falso cognato: *library* = biblioteca; livraria = *bookstore*."),
    MC("e5", "reading", "Na porta do museu está escrito **PUSH**. O que você faz?", "PUSH", ["Empurro a porta.", "Puxo a porta.", "Saio pela porta."], 0,
       "*Push* = empurre. *Pull* = puxe."),
    MC("e6", "grammar", "Complete com o artigo certo.", "There's a park near here. ___ park is big.", ["The", "A", "An"], 0,
       "O parque já foi citado → **the**."),
    ORD("e7", "Monte a pergunta: \"Tem um banco aqui perto?\"", sentence="t3l3-s1"),
    LS("e8", "Qual frase você ouviu?", "t3l3-s4", "choose_text",
       ["The pharmacy is between the bank and the café.", "The pharmacy is next to the bank and the café.",
        "The library is between the bank and the café."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t3l3-s9", "choose_translation",
       ["O hospital fica perto da estação.", "O hospital fica na frente da estação.", "A estação fica perto do museu."], 0),
    MC("e10", "phonetic", "Em *restaurant*, qual sílaba é a forte?", "restaurant", ["a primeira (RES-)", "a do meio (-tau-)", "a última (-rant)"], 0),
    LS("e11", "Escreva a frase que você ouviu.", "t3l3-s10", "dictation", accept=["There isn't a station near here.", "There is not a station near here."]),
    MC("e12", "vocabulary", "Qual palavra é \"livraria\"?", "livraria", ["bookstore", "library", "book"], 0),
    ORD("e13", "Monte a frase: \"Tem um café e uma livraria nesta rua.\"", sentence="t3l3-s11", use=P),
]

LESSON = lesson(
    "basico-t3-l3", TOPIC, "Na cidade",
    "Os lugares da cidade, Is there a… near here?, a diferença entre a e the e os falsos cognatos das placas.",
    ["Perguntar se há um lugar por perto", "Dizer onde fica um lugar (on + rua, next to, between, near)",
     "Usar a para algo novo e the para algo já conhecido", "Entender placas como PUSH, PULL e EXIT"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
