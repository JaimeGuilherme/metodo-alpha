from alpha import *

TOPIC = "basico-t2"

SENTENCES = [
    S("t2l5-s1", "This is my family.", "Esta é a minha família."),
    S("t2l5-s2", "My mother is a teacher, and my father is a doctor.", "A minha mãe é professora, e o meu pai é médico."),
    S("t2l5-s3", "My parents are from Belo Horizonte.", "Os meus pais são de Belo Horizonte.", highlight=["parents"]),
    S("t2l5-s4", "Davi is my brother. He's a student.", "O Davi é o meu irmão. Ele é estudante."),
    S("t2l5-s5", "Carol is my sister. She's a nurse.", "A Carol é a minha irmã. Ela é enfermeira."),
    S("t2l5-s6", "Carol's husband is Marcos.", "O marido da Carol é o Marcos."),
    S("t2l5-s7", "Tom's wife is Kate.", "A esposa do Tom é a Kate."),
    S("t2l5-s8", "Their children are Ben and Lily.", "Os filhos deles são o Ben e a Lily.", note="*Children* = filhos (meninos e meninas juntos) ou crianças."),
    S("t2l5-s9", "Ben is Tom's son, and Lily is his daughter.", "O Ben é o filho do Tom, e a Lily é a filha dele."),
    S("t2l5-s10", "My grandparents are from Brazil, too.", "Os meus avós também são do Brasil."),
    S("t2l5-s11", "Is she your sister? No, she's my mother!", "Ela é a sua irmã? Não, ela é a minha mãe!"),
    S("t2l5-s12", "Who is he? He's my brother.", "Quem é ele? Ele é o meu irmão."),
    S("t2l5-s13", "My family is Brazilian.", "A minha família é brasileira."),
    S("t2l5-s14", "Lily is a child. She's five.", "A Lily é uma criança. Ela tem cinco anos."),
]

SITUATIONS = [
    SIT("t2l5-d1", "A família da Bia",
        "No intervalo, a Bia mostra à Emma, no celular, uma foto da família dela.",
        [
            L("t2l5-d1-1", "emma", "Bia, who is she?", "Bia, quem é ela?"),
            L("t2l5-d1-2", "bia", "She's my mother, Helena. She's a teacher.", "É a minha mãe, a Helena. Ela é professora."),
            L("t2l5-d1-3", "emma", "And who is he?", "E quem é ele?"),
            L("t2l5-d1-4", "bia", "He's my father, Paulo. He's a doctor.", "É o meu pai, o Paulo. Ele é médico."),
            L("t2l5-d1-5", "emma", "Is she your sister?", "Ela é a sua irmã?"),
            L("t2l5-d1-6", "bia", "Yes, she is. Her name is Carol. She's a nurse.", "Sim, é. O nome dela é Carol. Ela é enfermeira."),
            L("t2l5-d1-7", "emma", "And who is he? Your brother?", "E quem é ele? O seu irmão?"),
            L("t2l5-d1-8", "bia", "No, he isn't. He's Carol's husband, Marcos. My brother is Davi. He's nineteen.",
              "Não, não é. É o marido da Carol, o Marcos. O meu irmão é o Davi. Ele tem dezenove anos."),
            L("t2l5-d1-9", "emma", "Nineteen! Is he a student?", "Dezenove! Ele é estudante?"),
            L("t2l5-d1-10", "bia", "Yes, he is.", "Sim, é."),
        ], 2),
    SIT("t2l5-d2", "A família do Tom",
        "Na mesa do Tom há um porta-retratos. A Bia pergunta sobre ele.",
        [
            L("t2l5-d2-1", "tom", "Bia, this is my family.", "Bia, esta é a minha família."),
            L("t2l5-d2-2", "tom", "This is my wife, Kate. She's a doctor.", "Esta é a minha esposa, a Kate. Ela é médica."),
            L("t2l5-d2-3", "bia", "And these children?", "E estas crianças?"),
            L("t2l5-d2-4", "tom", "They're our children, Ben and Lily. Ben is eight, and Lily is five.",
              "São os nossos filhos, o Ben e a Lily. O Ben tem oito anos, e a Lily tem cinco."),
            L("t2l5-d2-5", "bia", "Oh, nice!", "Ah, que legal!"),
        ], 1),
]

VOCAB = [
    V("v-family", "family", "família", "substantivo", "ˈfæməli", "t2l5-s1", note="Sílaba forte na primeira: \"FÉ-mə-li\"."),
    V("v-mother", "mother", "mãe", "substantivo", "ˈmʌðɚ", "t2l5-s2",
      note="No dia a dia: *mom* /mɑːm/ (EUA). Como nome, com maiúscula: *Hi, Mom!*"),
    V("v-father", "father", "pai", "substantivo", "ˈfɑːðɚ", "t2l5-s2", note="No dia a dia: *dad* /dæd/. *Hi, Dad!*"),
    V("v-parents", "parents", "pais (pai e mãe)", "substantivo (plural)", "ˈperənts", "t2l5-s3",
      note="**Falso cognato:** *parents* = pai e mãe. \"Parentes\" é *relatives*."),
    V("v-brother", "brother", "irmão", "substantivo", "ˈbrʌðɚ", "t2l5-s4"),
    V("v-sister", "sister", "irmã", "substantivo", "ˈsɪstɚ", "t2l5-s5"),
    V("v-son", "son", "filho", "substantivo", "sʌn", "t2l5-s9", note="Mesmo som de *sun* (sol)."),
    V("v-daughter", "daughter", "filha", "substantivo", "ˈdɑːtɚ", "t2l5-s9", note="O *gh* é mudo: \"DÁA-tər\"."),
    V("v-husband", "husband", "marido", "substantivo", "ˈhʌzbənd", "t2l5-s6", note="O *s* soa /z/: \"HÂZ-bənd\"."),
    V("v-wife", "wife", "esposa, mulher (casada)", "substantivo", "waɪf", "t2l5-s7", note="Plural irregular: *wives*."),
    V("v-child", "child", "criança; filho, filha", "substantivo", "tʃaɪld", "t2l5-s14",
      note="Plural irregular: *children* /ˈtʃɪldrən/. *Children* também é \"filhos\" (meninos e meninas)."),
    V("v-grandparents", "grandparents", "avós", "substantivo (plural)", "ˈɡrænperənts", "t2l5-s10",
      note="Avó = *grandmother* (*grandma*); avô = *grandfather* (*grandpa*)."),
]

GRAMMAR = [
    G("g-familia", "Falar da família", 6, [
        T("Para falar da família, junte o que você já sabe: **possessivo** + parente, ou **nome + 's** + parente."),
        PAT("Com possessivo", "my / his / her / their", "<parente>"),
        PAT("Com 's", "<nome>'s", "<parente>"),
        EX("t2l5-s2"), EX("t2l5-s6"), EX("t2l5-s9"), EX("t2l5-s8"),
        WARN("**Falso cognato:** *parents* são **pai e mãe**. Para \"parentes\" (tios, primos…), use *relatives*.\n\n"
             "- ✗ *My parents are my uncles and cousins.*\n- ✓ *My parents are Helena and Paulo.*"),
        TIP("**Pronúncia:** *mother*, *father* e *brother* têm /ð/ no meio (língua entre os dentes, com voz). E *daughter* tem o *gh* mudo."),
    ], practice=["e1", "e2", "e3"]),
    G("g-who-family", "Quem é? Who is he? / Who is she?", 4, [
        T("Para perguntar sobre alguém numa foto, use **Who is he?** / **Who is she?** A resposta normalmente traz o parentesco e mais um detalhe (profissão, idade, origem)."),
        EX("t2l5-s12"), EX("t2l5-s11"), EX("t2l5-s14"),
        CULT("Nos EUA, os filhos costumam chamar os pais de *Mom* e *Dad*, com letra maiúscula quando a palavra é usada como nome: *Thank you, Mom!*"),
    ], practice=["e8"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "O que significa *parents*?", "my parents", ["meus pais (pai e mãe)", "meus parentes", "meus avós"], 0,
       "Falso cognato: *parents* = pai e mãe; parentes = *relatives*."),
    FB("e2", "vocabulary", "Complete: \"O marido da Carol é o Marcos.\"", "Carol's [[1]] is Marcos.", [["husband"]]),
    MC("e3", "grammar", "O Ben é filho do Tom. Complete.", "Ben is Tom's ___.", ["son", "daughter", "wife"], 0),
    MC("e4", "vocabulary", "Qual é o plural de *child*?", "one child, two…", ["children", "childs", "childrens"], 0),
    FB("e5", "grammar", "Complete: \"A Lily é a filha dele.\"", "Lily is [[1]] daughter.", [["his"]],
       "A filha é do Tom (homem) → *his*."),
    ORD("e6", "Monte a frase: \"Os meus pais são de Belo Horizonte.\"", sentence="t2l5-s3"),
    LS("e7", "Qual frase você ouviu?", "t2l5-s5", "choose_text",
       ["Carol is my sister. She's a nurse.", "Carol is my sister. She's a teacher.", "Carol is my mother. She's a nurse."], 0),
    MC("e8", "grammar", "Você aponta para um homem numa foto. Como pergunta quem é?", "Escolha a pergunta.",
       ["Who is he?", "Who is she?", "What is he?"], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t2l5-s9", "choose_translation",
       ["O Ben é o filho do Tom, e a Lily é a filha dele.", "O Ben é o irmão do Tom, e a Lily é a irmã dele.",
        "O Ben é o filho da Kate, e a Lily é a filha dela."], 0),
    MC("e10", "phonetic", "Em qual palavra o *gh* é mudo?", "Escolha a palavra.", ["daughter", "brother", "mother"], 0),
    LS("e11", "Escreva a frase que você ouviu.", "t2l5-s1", "dictation", accept=["This is my family."]),
    MC("e12", "vocabulary", "Como se diz \"avós\"?", "avós", ["grandparents", "parents", "children"], 0),
    ORD("e13", "Monte a frase: \"O Davi é o meu irmão. Ele é estudante.\"", sentence="t2l5-s4", use=P),
]

LESSON = lesson(
    "basico-t2-l5", TOPIC, "Família",
    "Os parentes mais próximos, o 's com pessoas (Carol's husband), o falso cognato parents e Who is he?",
    ["Falar da própria família e da família dos outros", "Usar possessivos e 's com parentes",
     "Não confundir parents (pais) com relatives (parentes)"],
    20, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
