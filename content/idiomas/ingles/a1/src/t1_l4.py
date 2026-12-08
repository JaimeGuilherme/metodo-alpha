from alpha import *

TOPIC = "basico-t1"

SENTENCES = [
    S("t1l4-s1", "Where are you from?", "De onde você é?", literal="Onde você é de?"),
    S("t1l4-s2", "I'm from Brazil.", "Eu sou do Brasil."),
    S("t1l4-s3", "Bia is Brazilian.", "A Bia é brasileira."),
    S("t1l4-s4", "We're from the United States.", "Nós somos dos Estados Unidos.", highlight=["We're"]),
    S("t1l4-s5", "Emma and Tom are American.", "A Emma e o Tom são americanos."),
    S("t1l4-s6", "Sam is from Mexico. He's Mexican.", "O Sam é do México. Ele é mexicano."),
    S("t1l4-s7", "I'm not Spanish.", "Eu não sou espanhol.", highlight=["not"]),
    S("t1l4-s8", "She isn't Japanese.", "Ela não é japonesa.", highlight=["isn't"]),
    S("t1l4-s9", "They aren't from Spain.", "Eles não são da Espanha.", highlight=["aren't"]),
    S("t1l4-s10", "Are you Brazilian?", "Você é brasileira?"),
    S("t1l4-s11", "Yes, I am.", "Sim, sou."),
    S("t1l4-s12", "Is he from Mexico?", "Ele é do México?"),
    S("t1l4-s13", "No, he isn't.", "Não, não é."),
    S("t1l4-s14", "Are they from Japan?", "Eles são do Japão?"),
    S("t1l4-s15", "No, they aren't. They're from Spain.", "Não, não são. Eles são da Espanha."),
    S("t1l4-s16", "Bia and Rafa are from Brazil.", "A Bia e o Rafa são do Brasil."),
    S("t1l4-s17", "They're American, and we're Brazilian.", "Eles são americanos, e nós somos brasileiros.", highlight=["They're", "we're"]),
]

SITUATIONS = [
    SIT("t1l4-d1", "De onde você é?",
        "Manhã no café. O Sam já conhece a Bia pelo nome no copo e puxa conversa.",
        [
            L("t1l4-d1-1", "sam", "Good morning, Bia! How are you?", "Bom dia, Bia! Como vai?"),
            L("t1l4-d1-2", "bia", "I'm fine, thank you. And you?", "Estou bem, obrigada. E você?"),
            L("t1l4-d1-3", "sam", "I'm OK. Bia, where are you from?", "Estou bem. Bia, de onde você é?"),
            L("t1l4-d1-4", "bia", "I'm from Brazil.", "Sou do Brasil."),
            L("t1l4-d1-5", "sam", "Brazil! Are you from Rio?", "Brasil! Você é do Rio?"),
            L("t1l4-d1-6", "bia", "No, I'm not. I'm from Belo Horizonte. And you? Are you American?",
              "Não, não sou. Sou de Belo Horizonte. E você? Você é americano?"),
            L("t1l4-d1-7", "sam", "No, I'm not. I'm Mexican. I'm from Mexico.", "Não, não sou. Sou mexicano. Sou do México."),
            L("t1l4-d1-8", "bia", "Oh, Mexico!", "Ah, do México!"),
            L("t1l4-d1-9", "sam", "Yes! Emma and Tom are American. They're from Chicago.",
              "Isso! A Emma e o Tom são americanos. Eles são de Chicago."),
        ], 2),
    SIT("t1l4-d2", "E a Linda?",
        "No escritório, a Bia conversa com a Emma sobre os vizinhos.",
        [
            L("t1l4-d2-1", "bia", "Emma, are you from Chicago?", "Emma, você é de Chicago?"),
            L("t1l4-d2-2", "emma", "Yes, I am. Tom and I are from Chicago.", "Sim, sou. O Tom e eu somos de Chicago."),
            L("t1l4-d2-3", "bia", "Is Linda from Chicago?", "A Linda é de Chicago?"),
            L("t1l4-d2-4", "emma", "No, she isn't. She's from New York.", "Não, não é. Ela é de Nova York."),
            L("t1l4-d2-5", "bia", "Is she American?", "Ela é americana?"),
            L("t1l4-d2-6", "emma", "Yes, she is.", "Sim, é."),
        ], 1),
]

VOCAB = [
    V("v-from", "from", "de (origem)", "preposição", "frʌm", "t1l4-s2",
      note="Origem: *I'm from Brazil.* Na fala rápida, fica fraco: /frəm/."),
    V("v-where-are-you-from", "Where are you from?", "De onde você é?", "expressão", "ˌwer ɚ jə ˈfrʌm", "t1l4-s1",
      note="O *from* fica no **fim** da pergunta. ✗ *From where are you?*"),
    V("v-brazil", "Brazil", "Brasil", "substantivo (país)", "brəˈzɪl", "t1l4-s2",
      note="Escreve-se com **z**. A sílaba forte é a última: \"brəZIL\"."),
    V("v-brazilian", "Brazilian", "brasileiro, brasileira", "adjetivo (nacionalidade)", "brəˈzɪliən", "t1l4-s3",
      note="Nacionalidades têm letra **maiúscula** em inglês, e não variam em gênero nem número."),
    V("v-united-states", "the United States", "os Estados Unidos", "substantivo (país)", "ðə juːˌnaɪtɪd ˈsteɪts", "t1l4-s4",
      note="Sempre com *the*. Também se diz *the US* /ðə ˌjuː ˈes/."),
    V("v-american", "American", "americano, americana (dos EUA)", "adjetivo (nacionalidade)", "əˈmerɪkən", "t1l4-s5",
      note="Em inglês, *American* é quem é dos Estados Unidos."),
    V("v-japan", "Japan", "Japão", "substantivo (país)", "dʒəˈpæn", "t1l4-s14", note="Sílaba forte no fim: \"djəPAN\"."),
    V("v-japanese", "Japanese", "japonês, japonesa; a língua japonesa", "adjetivo (nacionalidade)", "ˌdʒæpəˈniːz", "t1l4-s8",
      note="A sílaba forte muda de lugar: JaPAN → JapaNESE."),
    V("v-spain", "Spain", "Espanha", "substantivo (país)", "speɪn", "t1l4-s9",
      note="Começa direto no *s*: \"spein\". Não diga \"Ispein\"."),
    V("v-spanish", "Spanish", "espanhol, espanhola; a língua espanhola", "adjetivo (nacionalidade)", "ˈspænɪʃ", "t1l4-s7",
      note="Mesmo cuidado: \"SPAnish\", sem \"i\" no começo."),
    V("v-mexico", "Mexico", "México", "substantivo (país)", "ˈmeksɪkoʊ", "t1l4-s6", note="O *x* soa /ks/: \"MÉK-si-kou\"."),
    V("v-mexican", "Mexican", "mexicano, mexicana", "adjetivo (nacionalidade)", "ˈmeksɪkən", "t1l4-s6"),
]

GRAMMAR = [
    G("g-to-be-completo", "To be completo: we e they", 5, [
        T("Faltavam duas pessoas: **we** (nós) e **they** (eles, elas). As duas usam **are**, como *you*. E *you* serve para \"você\" e para \"vocês\"."),
        TB(["Pessoa", "Forma cheia", "Contração"],
           [["eu", "I am", "I'm"], ["você / vocês", "you are", "you're"], ["ele / ela / coisa", "he / she / it is", "he's / she's / it's"],
            ["nós", "we are", "we're"], ["eles, elas", "they are", "they're"]]),
        EX("t1l4-s4"), EX("t1l4-s5"), EX("t1l4-s17"),
        TIP("**Pronúncia:** *we're* /wɪr/ e *they're* /ðer/ têm uma sílaba só. O *th* de *they* é /ð/: língua entre os dentes, com a voz vibrando."),
    ], practice=["e10"]),
    G("g-negativa", "Negativa: not", 4, [
        T("Para negar, coloque **not** depois do verbo. Na fala, use as contrações:"),
        TB(["Forma cheia", "Contração"],
           [["I am not", "I'm not"], ["you / we / they are not", "you / we / they aren't"], ["he / she / it is not", "he / she / it isn't"]]),
        EX("t1l4-s7"), EX("t1l4-s8"), EX("t1l4-s9"),
        WARN("- ✗ *I amn't* → ✓ *I'm not* (com *I*, só existe *I'm not*).\n"
             "- ✗ *I no am Spanish.* → ✓ *I'm not Spanish.* O \"não\" do português vira *not*, depois do verbo."),
    ], practice=["e3", "e4", "e12"]),
    G("g-perguntas-to-be", "Perguntas e respostas curtas", 6, [
        T("Para perguntar, **inverta** o sujeito e o verbo: *You are Brazilian.* → **Are you** Brazilian?"),
        PAT("Pergunta com to be", "Are / Is", "<sujeito>", "<resto>?"),
        EX("t1l4-s10"), EX("t1l4-s12"), EX("t1l4-s14"),
        T("Responda com **Yes** ou **No** + sujeito + verbo. Não repita a frase toda:\n\n"
          "- *Are you Brazilian?* → **Yes, I am.** / **No, I'm not.**\n"
          "- *Is he from Mexico?* → **Yes, he is.** / **No, he isn't.**\n"
          "- *Are they from Japan?* → **Yes, they are.** / **No, they aren't.**"),
        EX("t1l4-s11"), EX("t1l4-s13"), EX("t1l4-s15"),
        WARN("Na resposta curta **afirmativa**, não se contrai: ✗ *Yes, I'm.* → ✓ *Yes, I am.*"),
        T("Para perguntar a origem: **Where are you from?** → *I'm from Brazil.*"),
        EX("t1l4-s1"), EX("t1l4-s2"),
        CULT("Nacionalidades e línguas têm letra maiúscula: *Brazilian*, *Japanese*, *Spanish*. E várias nacionalidades são também o nome da língua: *Japanese* = japonês (a pessoa e a língua)."),
    ], practice=["e5", "e6", "e14"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Quem é do Japão é…", "Japan → ?", ["Japanese", "Japan", "Japonese"], 0,
       "*Japan* (país) → *Japanese* (nacionalidade e língua)."),
    FB("e2", "grammar", "Complete: \"Eu sou do Brasil.\"", "I'm [[1]] Brazil.", [["from"]]),
    FB("e3", "grammar", "Complete com a negativa: \"Eles não são da Espanha.\"", "They [[1]] from Spain.", [["aren't", "are not"]]),
    FB("e4", "grammar", "Complete com a negativa: \"Ela não é japonesa.\"", "She [[1]] Japanese.", [["isn't", "is not"]]),
    MC("e5", "grammar", "Alguém pergunta: *Are you Brazilian?* Qual resposta está correta?", "Are you Brazilian?",
       ["Yes, I am.", "Yes, I'm.", "Yes, I'm am."], 0,
       "Na resposta curta afirmativa, o verbo fica sem contração: *Yes, I am.*"),
    ORD("e6", "Monte a pergunta: \"Ele é do México?\"", sentence="t1l4-s12"),
    ORD("e7", "Monte a pergunta: \"Eles são do Japão?\"", sentence="t1l4-s14", use=P),
    LS("e8", "Qual frase você ouviu?", "t1l4-s15", "choose_text",
       ["No, they aren't. They're from Spain.", "No, they are. They're from Spain.", "No, they aren't. They're from Japan."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t1l4-s4", "choose_translation",
       ["Nós somos dos Estados Unidos.", "Eles são dos Estados Unidos.", "Nós não somos dos Estados Unidos."], 0),
    MC("e10", "grammar", "Complete a frase.", "Emma and Tom ___ American.", ["are", "is", "am"], 0,
       "Duas pessoas = *they* → **are**."),
    MC("e11", "phonetic", "Em qual palavra a sílaba forte é a **última**?", "Escolha a palavra.", ["Japanese", "Mexico", "Spanish"], 0,
       "*JapaNESE* tem a força no fim; *MEXico* e *SPAnish*, no começo."),
    MC("e12", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I'm not Spanish.", "I amn't Spanish.", "I no am Spanish."], 0,
       "Com *I*, a negativa é sempre *I'm not*."),
    LS("e13", "Escreva a pergunta que você ouviu.", "t1l4-s1", "dictation", accept=["Where are you from?"], use=P),
    MC("e14", "grammar", "Como perguntar de onde a pessoa é?", "Escolha a pergunta certa.",
       ["Where are you from?", "From where are you?", "Where you are from?"], 0,
       "O *from* vai para o fim, e o verbo vem antes do sujeito: *Where **are you** from?*"),
]

LESSON = lesson(
    "basico-t1-l4", TOPIC, "Países e nacionalidades",
    "Where are you from?, o to be completo (we, they), a negativa com not e as respostas curtas.",
    ["Perguntar e dizer de onde você é", "Usar we are e they are", "Negar com not (isn't, aren't, I'm not)",
     "Fazer perguntas com to be e dar respostas curtas"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
