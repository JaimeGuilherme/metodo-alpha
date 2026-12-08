from alpha import *

TOPIC = "basico-t5"

SENTENCES = [
    S("t5l4-s1", "Bia always gets up early.", "A Bia sempre se levanta cedo.", highlight=["always"]),
    S("t5l4-s2", "Emma usually goes to work by bike.", "A Emma geralmente vai trabalhar de bicicleta.", highlight=["usually"]),
    S("t5l4-s3", "Tom often comes back home late.", "O Tom volta para casa tarde com frequência.", highlight=["often"]),
    S("t5l4-s4", "Sam sometimes studies at the café.", "O Sam às vezes estuda no café.", highlight=["sometimes"]),
    S("t5l4-s5", "Linda never watches TV.", "A Linda nunca assiste TV.", highlight=["never"]),
    S("t5l4-s6", "Rafa is never on time!", "O Rafa nunca chega na hora!", literal="O Rafa nunca está na hora!", highlight=["is never"]),
    S("t5l4-s7", "How often do you go out? Once a week.", "Com que frequência você sai? Uma vez por semana.", highlight=["How often", "Once a week"]),
    S("t5l4-s8", "Emma goes to the park twice a week.", "A Emma vai ao parque duas vezes por semana.", highlight=["twice a week"]),
    S("t5l4-s9", "I'm always busy on Monday.", "Eu estou sempre ocupada na segunda.", highlight=["always"]),
    S("t5l4-s10", "Linda is usually happy.", "A Linda geralmente está feliz."),
    S("t5l4-s11", "Rafa is sometimes sad on Sunday.", "O Rafa às vezes fica triste no domingo."),
    S("t5l4-s12", "How often does Sam go back to Mexico? Once a year.", "Com que frequência o Sam volta para o México? Uma vez por ano."),
    S("t5l4-s13", "We study English three times a week.", "Nós estudamos inglês três vezes por semana.", note="De três vezes em diante: número + *times*: *three times*, *four times*."),
    S("t5l4-s14", "Tom is often busy, and he's always on time.", "O Tom está ocupado com frequência, e sempre chega na hora."),
]

SITUATIONS = [
    SIT("t5l4-d1", "Com que frequência?",
        "No café, o Sam e a Bia comparam os hábitos da semana.",
        [
            L("t5l4-d1-1", "sam", "Bia, how often do you go out?", "Bia, com que frequência você sai?"),
            L("t5l4-d1-2", "bia", "Once a week. We usually go out on Friday.", "Uma vez por semana. A gente geralmente sai na sexta."),
            L("t5l4-d1-3", "sam", "And how often does Rafa go out?", "E com que frequência o Rafa sai?"),
            L("t5l4-d1-4", "bia", "Rafa? He's always busy with his new job. And he's never on time!", "O Rafa? Ele está sempre ocupado com o emprego novo. E nunca chega na hora!"),
            L("t5l4-d1-5", "sam", "I'm sometimes late, too.", "Eu também às vezes me atraso."),
            L("t5l4-d1-6", "bia", "You? No! You always open the café at seven.", "Você? Não! Você sempre abre o café às sete."),
            L("t5l4-d1-7", "sam", "Yes! I'm always here at seven.", "Isso! Eu sempre estou aqui às sete."),
        ], 2),
    SIT("t5l4-d2", "A Linda está feliz",
        "Na escada do prédio, a Bia encontra a Linda sorrindo.",
        [
            L("t5l4-d2-1", "bia", "Linda, you're always happy!", "Linda, você está sempre feliz!"),
            L("t5l4-d2-2", "linda", "I'm usually happy. I'm sometimes sad, too.", "Eu geralmente estou feliz. Às vezes fico triste também."),
            L("t5l4-d2-3", "bia", "How often does your son come here?", "Com que frequência o seu filho vem aqui?"),
            L("t5l4-d2-4", "linda", "Twice a month. He comes on Sunday with his children.", "Duas vezes por mês. Ele vem no domingo com os filhos."),
        ], 1),
]

VOCAB = [
    V("v-always", "always", "sempre", "advérbio de frequência", "ˈɑːlweɪz", "t5l4-s1", note="100% das vezes."),
    V("v-usually", "usually", "geralmente, normalmente", "advérbio de frequência", "ˈjuːʒuəli", "t5l4-s2", note="Cerca de 80%. O *s* soa /ʒ/, como o \"j\" de \"já\": \"IÚU-jua-li\"."),
    V("v-often", "often", "com frequência, muitas vezes", "advérbio de frequência", "ˈɑːfən", "t5l4-s3",
      note="Cerca de 60%. O *t* costuma ser mudo: \"ÁA-fən\" (\"ÓF-tən\" também se ouve)."),
    V("v-sometimes", "sometimes", "às vezes", "advérbio de frequência", "ˈsʌmtaɪmz", "t5l4-s4", note="Cerca de 30%. Pode ir também no começo da frase: *Sometimes I study at the café.*"),
    V("v-never", "never", "nunca", "advérbio de frequência", "ˈnevɚ", "t5l4-s5",
      note="0%. Já é negativo: ✗ *She doesn't never watch TV.* → ✓ *She never watches TV.*"),
    V("v-how-often", "How often…?", "Com que frequência…?", "expressão", "ˌhaʊ ˈɑːfən", "t5l4-s7"),
    V("v-once-a-week", "once a week", "uma vez por semana", "expressão", "ˌwʌns ə ˈwiːk", "t5l4-s7",
      note="*Once* = uma vez. Também *once a month* (por mês), *once a year* (por ano)."),
    V("v-twice-a-week", "twice a week", "duas vezes por semana", "expressão", "ˌtwaɪs ə ˈwiːk", "t5l4-s8",
      note="*Twice* = duas vezes. De três em diante: *three times a week*."),
    V("v-busy", "busy", "ocupado, ocupada", "adjetivo", "ˈbɪzi", "t5l4-s9", note="Soa \"BÍ-zi\", apesar do *u*."),
    V("v-happy", "happy", "feliz", "adjetivo", "ˈhæpi", "t5l4-s10", note="O mesmo *happy* de *Happy birthday!*"),
    V("v-sad", "sad", "triste", "adjetivo", "sæd", "t5l4-s11", note="/æ/ aberto: \"séd\". Não confunda com *said*."),
    V("v-on-time", "on time", "na hora, pontual", "expressão", "ɑːn ˈtaɪm", "t5l4-s6", note="O contrário é *late* (T4)."),
]

GRAMMAR = [
    G("g-frequencia", "Advérbios de frequência", 7, [
        T("Os advérbios de frequência dizem **quantas vezes** algo acontece: **always** (sempre) → **usually** (geralmente) → **often** (com frequência) → **sometimes** (às vezes) → **never** (nunca)."),
        TB(["Posição", "Exemplo"],
           [["antes do verbo principal", "Bia always gets up early."], ["depois de be (am, is, are)", "Rafa is never on time."], ["com don't/doesn't: entre eles e o verbo", "I don't often go out."]]),
        EX("t5l4-s1"), EX("t5l4-s2"), EX("t5l4-s5"), EX("t5l4-s6"), EX("t5l4-s9"),
        WARN("- ✗ *I go always to work by bus.* → ✓ *I **always go** to work by bus.*\n- ✗ *Always I'm busy.* → ✓ *I'm **always** busy.*\n- *Never* já é negativo: ✗ *I don't never…*"),
    ], practice=["e1", "e2", "e3", "e4"], variations=[
        VAR("var-freq", "Do sempre ao nunca", "Frequência", [
            ("always", "t5l4-s1"), ("usually", "t5l4-s2"), ("often", "t5l4-s3"), ("sometimes", "t5l4-s4"), ("never", "t5l4-s5")]),
    ]),
    G("g-how-often", "How often…? e once / twice / three times", 4, [
        T("Para perguntar a frequência: **How often** + *do/does* + sujeito + verbo? A resposta pode usar um advérbio ou uma expressão: **once** (1 vez), **twice** (2 vezes), **three times** (3 vezes) + *a day / a week / a month / a year*. Também vale *every day*, do T4."),
        EX("t5l4-s7"), EX("t5l4-s8"), EX("t5l4-s12"), EX("t5l4-s13"),
        TIP("**Pronúncia:** *often* com o *t* mudo é o mais comum no americano: \"ÁA-fən\". E *usually* tem o som /ʒ/ de \"já\" no meio."),
        CULT("Pontualidade importa nos EUA: chegar na hora (*on time*) a uma reunião ou consulta é o esperado. Em festas entre amigos, uns 10 a 15 minutos de atraso são aceitos."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Onde vai o *always*?", "Bia ___ early.", ["always gets up", "gets always up", "gets up always"], 0, "Advérbio de frequência **antes** do verbo principal."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Rafa is never on time.", "Rafa never is on time.", "Rafa is on time never."], 0,
       "Com *be*, o advérbio vem **depois**: *is never*."),
    FB("e3", "grammar", "Complete com *usually*: \"A Emma geralmente vai trabalhar de bicicleta.\"", "Emma [[1]] goes to work by bike.", [["usually"]]),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Linda never watches TV.", "Linda doesn't never watch TV.", "Linda never watch TV."], 0,
       "*Never* já é negativo, e com *Linda* o verbo ganha -es: *watches*."),
    MC("e5", "vocabulary", "Qual advérbio indica a maior frequência?", "Escolha o advérbio.", ["always", "often", "sometimes"], 0),
    MC("e6", "vocabulary", "Como se diz \"duas vezes por semana\"?", "duas vezes por semana", ["twice a week", "two once a week", "two week"], 0),
    ORD("e7", "Monte a pergunta e a resposta: \"Com que frequência você sai? Uma vez por semana.\"", sentence="t5l4-s7"),
    LS("e8", "Qual frase você ouviu?", "t5l4-s3", "choose_text",
       ["Tom often comes back home late.", "Tom never comes back home late.", "Tom often comes back home early."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t5l4-s4", "choose_translation",
       ["O Sam às vezes estuda no café.", "O Sam sempre estuda no café.", "O Sam nunca estuda no café."], 0),
    MC("e10", "vocabulary", "O que significa *busy*?", "I'm always busy on Monday.", ["ocupado", "cansado", "feliz"], 0),
    LS("e11", "Escreva a frase que você ouviu.", "t5l4-s5", "dictation", accept=["Linda never watches TV."]),
    MC("e12", "vocabulary", "O contrário de *late* é…", "late ↔ ?", ["on time", "busy", "often"], 0),
    ORD("e13", "Monte a frase: \"Eu estou sempre ocupada na segunda.\"", sentence="t5l4-s9", use=P),
]

LESSON = lesson(
    "basico-t5-l4", TOPIC, "Com que frequência?",
    "Always, usually, often, sometimes e never na posição certa, How often…? e once, twice, three times.",
    ["Usar os advérbios de frequência antes do verbo e depois de be", "Perguntar com How often…?",
     "Responder com once, twice e three times a week"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
