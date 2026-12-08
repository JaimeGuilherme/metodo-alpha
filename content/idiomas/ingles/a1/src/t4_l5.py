from alpha import *

TOPIC = "basico-t4"

SENTENCES = [
    S("t4l5-s1", "Christmas is in December.", "O Natal é em dezembro.", highlight=["in December"]),
    S("t4l5-s2", "Thanksgiving is in November.", "O Dia de Ação de Graças é em novembro."),
    S("t4l5-s3", "Carnival is in February this year.", "O Carnaval é em fevereiro este ano."),
    S("t4l5-s4", "When is Halloween? It's in October.", "Quando é o Halloween? É em outubro.", highlight=["When"]),
    S("t4l5-s5", "I go to Brazil every December.", "Eu vou ao Brasil todo dezembro."),
    S("t4l5-s6", "We start work in January.", "Nós começamos a trabalhar em janeiro."),
    S("t4l5-s7", "The museum is closed in August.", "O museu fica fechado em agosto."),
    S("t4l5-s8", "We study English from February to June.", "Nós estudamos inglês de fevereiro a junho."),
    S("t4l5-s9", "We go out a lot in July.", "Nós saímos muito em julho."),
    S("t4l5-s10", "Do you go to Brazil in March? No, I don't.", "Você vai ao Brasil em março? Não, não vou."),
    S("t4l5-s11", "I don't work in April and May.", "Eu não trabalho em abril e maio."),
    S("t4l5-s12", "The museum is open in September.", "O museu fica aberto em setembro."),
]

SITUATIONS = [
    SIT("t4l5-d1", "Feriados dos dois países",
        "No café, a Bia e o Sam conversam sobre as datas importantes do Brasil e dos EUA.",
        [
            L("t4l5-d1-1", "sam", "Bia, do you go to Brazil in December?", "Bia, você vai ao Brasil em dezembro?"),
            L("t4l5-d1-2", "bia", "Yes, I do. Christmas is in December, and my family is in Belo Horizonte.", "Vou, sim. O Natal é em dezembro, e a minha família está em Belo Horizonte."),
            L("t4l5-d1-3", "sam", "And Carnival? Is it in February?", "E o Carnaval? É em fevereiro?"),
            L("t4l5-d1-4", "bia", "Yes. Carnival is in February this year.", "É. O Carnaval é em fevereiro este ano."),
            L("t4l5-d1-5", "sam", "Here in the United States, Thanksgiving is in November.", "Aqui nos Estados Unidos, o Dia de Ação de Graças é em novembro."),
            L("t4l5-d1-6", "bia", "And when is Halloween?", "E quando é o Halloween?"),
            L("t4l5-d1-7", "sam", "It's in October.", "É em outubro."),
        ], 2),
    SIT("t4l5-d2", "O museu fecha em agosto",
        "A Linda avisa a Bia sobre o museu do bairro.",
        [
            L("t4l5-d2-1", "linda", "Bia, the museum is closed in August.", "Bia, o museu fica fechado em agosto."),
            L("t4l5-d2-2", "bia", "In August? And in September?", "Em agosto? E em setembro?"),
            L("t4l5-d2-3", "linda", "The museum is open in September.", "Em setembro, o museu fica aberto."),
            L("t4l5-d2-4", "bia", "OK. Thank you, Linda.", "Certo. Obrigada, Linda."),
        ], 1),
]

VOCAB = [
    V("v-january", "January", "janeiro", "substantivo", "ˈdʒænjueri", "t4l5-s6", note="Meses sempre com **maiúscula** em inglês."),
    V("v-february", "February", "fevereiro", "substantivo", "ˈfebrueri", "t4l5-s3", note="Muita gente pula o primeiro *r*: \"FÉB-iu-é-ri\". Os dois jeitos estão certos."),
    V("v-march", "March", "março", "substantivo", "mɑːrtʃ", "t4l5-s10"),
    V("v-april", "April", "abril", "substantivo", "ˈeɪprəl", "t4l5-s11", note="Começa com \"ei\": \"ÊI-prəl\"."),
    V("v-may", "May", "maio", "substantivo", "meɪ", "t4l5-s11"),
    V("v-june", "June", "junho", "substantivo", "dʒuːn", "t4l5-s8", note="\"djuun\"."),
    V("v-july", "July", "julho", "substantivo", "dʒʊˈlaɪ", "t4l5-s9", note="Sílaba forte na **última**: \"dju-LÁI\". Não confunda com *June*."),
    V("v-august", "August", "agosto", "substantivo", "ˈɑːɡəst", "t4l5-s7"),
    V("v-september", "September", "setembro", "substantivo", "sepˈtembɚ", "t4l5-s12", note="Com *p*: *Sep-tem-ber*."),
    V("v-october", "October", "outubro", "substantivo", "ɑːkˈtoʊbɚ", "t4l5-s4"),
    V("v-november", "November", "novembro", "substantivo", "noʊˈvembɚ", "t4l5-s2"),
    V("v-december", "December", "dezembro", "substantivo", "dɪˈsembɚ", "t4l5-s1", note="Com *c*, que soa /s/: \"di-SÉM-bər\"."),
]

GRAMMAR = [
    G("g-in-mes", "Os meses: in January", 5, [
        T("Os meses levam **in** e sempre **maiúscula**: *in January*, *in December*. Para um período: *from February to June*."),
        PAT("Mês", "in", "<mês>"),
        EX("t4l5-s1"), EX("t4l5-s6"), EX("t4l5-s8"), EX("t4l5-s11"),
        WARN("- ✗ *on May* → ✓ ***in** May* (o *on* é só com a data completa, na próxima lição: *on May 5th*).\n- ✗ *january* → ✓ *January*."),
        TIP("**Pronúncia:** *June* /dʒuːn/ e *July* /dʒʊˈlaɪ/ se confundem. Em *July*, a força está no \"LÁI\"."),
    ], practice=["e1", "e2", "e3"]),
    G("g-when", "Quando é? When is…?", 4, [
        T("Para perguntar quando algo acontece, use **When**: *When is Halloween?* → *It's in October.*"),
        EX("t4l5-s4"), EX("t4l5-s10"),
        TB(["Data", "Mês", "O que é"],
           [["Halloween", "October", "Dia das Bruxas (31/10)"], ["Thanksgiving", "November", "Dia de Ação de Graças (4ª quinta de novembro)"],
            ["Christmas", "December", "Natal (25/12)"], ["Carnival", "February / March", "Carnaval (no Brasil)"]]),
        CULT("O **Thanksgiving** é o feriado familiar mais importante dos EUA: jantar com peru, na 4ª quinta-feira de novembro. O **Halloween** (31/10) tem fantasias e o famoso *trick or treat*."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Christmas is ___ December.", ["in", "on", "at"], 0, "Meses → **in**."),
    MC("e2", "vocabulary", "Qual mês é *July*?", "July", ["julho", "junho", "janeiro"], 0),
    FB("e3", "vocabulary", "Complete: \"Nós começamos a trabalhar em janeiro.\"", "We start work in [[1]].", [["January"]]),
    MC("e4", "vocabulary", "Qual mês vem depois de *September*?", "September → ?", ["October", "November", "August"], 0),
    MC("e5", "grammar", "Como perguntar \"Quando é o Halloween?\"", "Escolha a pergunta.",
       ["When is Halloween?", "What is Halloween?", "Where is Halloween?"], 0),
    MC("e6", "reading", "Em que mês é o Thanksgiving nos EUA?", "Thanksgiving is in…", ["November", "October", "December"], 0),
    ORD("e7", "Monte a frase: \"Nós estudamos inglês de fevereiro a junho.\"", sentence="t4l5-s8"),
    LS("e8", "Qual frase você ouviu?", "t4l5-s7", "choose_text",
       ["The museum is closed in August.", "The museum is open in August.", "The museum is closed in April."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t4l5-s5", "choose_translation",
       ["Eu vou ao Brasil todo dezembro.", "Eu moro no Brasil em dezembro.", "Eu não vou ao Brasil em dezembro."], 0),
    MC("e10", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I don't work in April.", "I don't work on April.", "I don't work in april."], 0, "*In* + mês, e o mês com maiúscula."),
    LS("e11", "Escreva a frase que você ouviu.", "t4l5-s2", "dictation", accept=["Thanksgiving is in November."]),
    MC("e12", "phonetic", "Em *July*, qual sílaba é a forte?", "July", ["a última (-LY)", "a primeira (JU-)"], 0),
    ORD("e13", "Monte a frase: \"O Natal é em dezembro.\"", sentence="t4l5-s1", use=P),
]

LESSON = lesson(
    "basico-t4-l5", TOPIC, "Meses",
    "Os 12 meses com in, When is…? e as datas que importam nos EUA e no Brasil.",
    ["Dizer os 12 meses (com maiúscula e in)", "Perguntar e responder com When is…?", "Reconhecer as datas comemorativas americanas"],
    20, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
