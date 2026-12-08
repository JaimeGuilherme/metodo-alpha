from alpha import *

TOPIC = "basico-t4"

SENTENCES = [
    S("t4l6-s1", "When is your birthday?", "Quando é o seu aniversário?"),
    S("t4l6-s2", "My birthday is on May fifth.", "O meu aniversário é no dia 5 de maio.", highlight=["on May fifth"]),
    S("t4l6-s3", "Rafa's birthday is on December twelfth.", "O aniversário do Rafa é no dia 12 de dezembro."),
    S("t4l6-s4", "What's the date today? It's March ninth.", "Que dia é hoje? É 9 de março.", literal="Qual é a data hoje? É março nono."),
    S("t4l6-s5", "Tomorrow is the twentieth.", "Amanhã é dia 20."),
    S("t4l6-s6", "Christmas is on December twenty-fifth.", "O Natal é no dia 25 de dezembro."),
    S("t4l6-s7", "There are twelve months in a year.", "Há doze meses num ano."),
    S("t4l6-s8", "My birthday is in May, on the fifth.", "O meu aniversário é em maio, no dia 5."),
    S("t4l6-s9", "Happy birthday, Bia!", "Feliz aniversário, Bia!", note="*Happy* = feliz. É a frase-padrão (e o começo da música *Happy birthday to you*)."),
    S("t4l6-s10", "The year is 2026.", "O ano é 2026.", tts="The year is twenty twenty-six.",
      note="Anos se leem em dois blocos de dois: *2026* = *twenty twenty-six*."),
    S("t4l6-s11", "Sam's birthday is on the eighth.", "O aniversário do Sam é no dia 8."),
    S("t4l6-s12", "Thanksgiving is on the fourth Thursday in November.", "O Dia de Ação de Graças é na quarta quinta-feira de novembro."),
    S("t4l6-s13", "Today is a big day!", "Hoje é um grande dia!"),
]

SITUATIONS = [
    SIT("t4l6-d1", "Quando é o seu aniversário?",
        "A Emma está montando o calendário de aniversários da equipe.",
        [
            L("t4l6-d1-1", "emma", "Bia, when is your birthday?", "Bia, quando é o seu aniversário?"),
            L("t4l6-d1-2", "bia", "It's on May fifth. And your birthday?", "É no dia 5 de maio. E o seu aniversário?"),
            L("t4l6-d1-3", "emma", "My birthday is on October twenty-first.", "O meu aniversário é no dia 21 de outubro."),
            L("t4l6-d1-4", "bia", "October twenty-first. And Tom's birthday?", "21 de outubro. E o aniversário do Tom?"),
            L("t4l6-d1-5", "emma", "It's on April ninth.", "É no dia 9 de abril."),
            L("t4l6-d1-6", "bia", "And Sam's birthday is on the eighth of June.", "E o aniversário do Sam é no dia 8 de junho.",
              note="*The eighth of June* (dia, *of*, mês) também é comum, sobretudo na fala."),
        ], 2),
    SIT("t4l6-d2", "Que dia é hoje?",
        "O Rafa liga do Brasil, todo animado.",
        [
            L("t4l6-d2-1", "rafa", "Bia, what's the date today?", "Bia, que dia é hoje?"),
            L("t4l6-d2-2", "bia", "It's November twentieth. Tomorrow is the twenty-first.", "É 20 de novembro. Amanhã é dia 21."),
            L("t4l6-d2-3", "rafa", "And my birthday is on December twelfth!", "E o meu aniversário é no dia 12 de dezembro!"),
            L("t4l6-d2-4", "bia", "December twelfth! Happy birthday… in December, Rafa!", "Doze de dezembro! Feliz aniversário… em dezembro, Rafa!"),
        ], 1),
]

VOCAB = [
    V("v-birthday", "birthday", "aniversário (de nascimento)", "substantivo", "ˈbɝːθdeɪ", "t4l6-s2",
      note="Com /θ/ no meio: \"BÊRTH-dei\". *Happy birthday!* = Feliz aniversário!"),
    V("v-when-is-your-birthday", "When is your birthday?", "Quando é o seu aniversário?", "expressão", "ˌwen ɪz jʊr ˈbɝːθdeɪ", "t4l6-s1"),
    V("v-date", "date", "data", "substantivo", "deɪt", "t4l6-s4", note="*What's the date today?* = Que dia é hoje?"),
    V("v-day", "day", "dia", "substantivo", "deɪ", "t4l6-s13", note="*Every day* = todo dia (T4-l4)."),
    V("v-month", "month", "mês", "substantivo", "mʌnθ", "t4l6-s7", note="Termina em /θ/: \"mânth\". Plural *months* é difícil; treine devagar."),
    V("v-year", "year", "ano", "substantivo", "jɪr", "t4l6-s10", note="Começa com som de \"i\": \"iír\". Não confunda com *ear* (orelha)."),
    V("v-tomorrow", "tomorrow", "amanhã", "advérbio", "təˈmɑːroʊ", "t4l6-s5", note="*Today* (hoje) é do T1; *tomorrow* é amanhã."),
    V("v-fifth", "fifth", "quinto (5º)", "numeral ordinal", "fɪfθ", "t4l6-s2", note="Irregular: *five* → *fifth* (o *v* vira *f*)."),
    V("v-eighth", "eighth", "oitavo (8º)", "numeral ordinal", "eɪtθ", "t4l6-s11", note="Só um *t*: *eight* + *h*."),
    V("v-ninth", "ninth", "nono (9º)", "numeral ordinal", "naɪnθ", "t4l6-s4", note="Sem o *e*: *nine* → *ninth*."),
    V("v-twelfth", "twelfth", "décimo segundo (12º)", "numeral ordinal", "twelfθ", "t4l6-s3", note="*twelve* → *twelfth* (o *ve* vira *f*)."),
    V("v-twentieth", "twentieth", "vigésimo (20º)", "numeral ordinal", "ˈtwentiəθ", "t4l6-s5", note="Dezenas: *y* → *ieth*: *twenty* → *twentieth*, *thirty* → *thirtieth*."),
]

GRAMMAR = [
    G("g-ordinais", "Os ordinais: fourth, fifth… thirty-first", 6, [
        T("Você já conhece *first*, *second* e *third* (T3). A partir do 4, a regra é **número + th**: *fourth*, *sixth*, *seventh*, *tenth*, *eleventh*, *thirteenth*. Poucos mudam a grafia."),
        TB(["Número", "Ordinal", "Abreviado"],
           [["4", "fourth", "4th"], ["5", "fifth", "5th"], ["8", "eighth", "8th"], ["9", "ninth", "9th"], ["12", "twelfth", "12th"],
            ["20", "twentieth", "20th"], ["21", "twenty-first", "21st"], ["22", "twenty-second", "22nd"], ["23", "twenty-third", "23rd"],
            ["30", "thirtieth", "30th"], ["31", "thirty-first", "31st"]]),
        T("Nos compostos, só o **último** número vira ordinal: *twenty-**first***, *thirty-**first***."),
        TIP("**Pronúncia:** o *th* final é /θ/ (língua entre os dentes): *fifth* \"fifth\", *month* \"mânth\". Não troque por \"f\" nem por \"t\"."),
    ], practice=["e1", "e2", "e3"]),
    G("g-datas", "Datas: on May fifth", 6, [
        T("Com a data completa, a preposição é **on**: *on May fifth*. Só o mês continua com **in**: *in May*.\n\n"
          "Nos EUA, a data se diz e se escreve **mês primeiro**: *May 5th* (falado: *May fifth*), *5/5*."),
        PAT("Data", "on", "<mês>", "<ordinal>"),
        EX("t4l6-s2"), EX("t4l6-s6"), EX("t4l6-s4"), EX("t4l6-s8"),
        WARN("- ✗ *in May 5th* → ✓ ***on** May 5th*.\n- Nos EUA, **03/04 = 4 de março** (mês/dia). Cuidado ao ler datas em documentos e passagens."),
        CULT("Anos são lidos em dois blocos: *2026* = *twenty twenty-six*; *1998* = *nineteen ninety-eight*."),
    ], practice=["e4", "e5", "e6"]),
    G("g-aniversario", "When is your birthday?", 3, [
        T("Para perguntar o aniversário: **When is your birthday?** → *It's on May fifth.* / *It's in May.*"),
        EX("t4l6-s1"), EX("t4l6-s9"),
    ], practice=["e7"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Como se escreve o ordinal de 5?", "5 → ?", ["fifth", "fiveth", "fivth"], 0),
    MC("e2", "vocabulary", "Qual é o ordinal de 12?", "12 → ?", ["twelfth", "twelveth", "twelvth"], 0),
    FB("e3", "grammar", "Complete: \"21º\" por extenso.", "twenty-[[1]]", [["first"]], "Só o último número vira ordinal: *twenty-first*."),
    MC("e4", "grammar", "Complete a frase.", "My birthday is ___ May fifth.", ["on", "in", "at"], 0, "Data completa → **on**."),
    MC("e5", "reading", "Num documento americano está escrito **03/04**. Que data é?", "03/04", ["4 de março", "3 de abril", "3 de março"], 0,
       "Nos EUA, o mês vem primeiro: 03/04 = *March 4th*."),
    MC("e6", "grammar", "Como se lê *Christmas is on December 25th*?", "December 25th", ["December twenty-fifth", "December twenty-five", "December the twenty"], 0),
    ORD("e7", "Monte a pergunta: \"Quando é o seu aniversário?\"", sentence="t4l6-s1"),
    LS("e8", "Qual frase você ouviu?", "t4l6-s3", "choose_text",
       ["Rafa's birthday is on December twelfth.", "Rafa's birthday is on December twentieth.", "Rafa's birthday is on November twelfth."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t4l6-s5", "choose_translation", ["Amanhã é dia 20.", "Hoje é dia 20.", "Amanhã é dia 12."], 0),
    MC("e10", "vocabulary", "Como se lê o ano 2026?", "2026", ["twenty twenty-six", "two thousand twenty-six hundred", "twenty-six twenty"], 0),
    LS("e11", "Escreva a frase que você ouviu.", "t4l6-s2", "dictation", accept=["My birthday is on May fifth.", "My birthday is on May 5th.", "My birthday is on May 5."]),
    MC("e12", "vocabulary", "Quantos meses tem um ano?", "There are ___ months in a year.", ["twelve", "ten", "twenty"], 0),
    ORD("e13", "Monte a frase: \"Amanhã é dia 20.\"", sentence="t4l6-s5", use=P),
]

LESSON = lesson(
    "basico-t4-l6", TOPIC, "Datas e aniversários",
    "Os ordinais de fourth a thirty-first, as datas com on (May fifth), o formato americano mês/dia, os anos e When is your birthday?",
    ["Formar os ordinais até 31", "Dizer datas com on + mês + ordinal", "Ler datas no formato americano (mês/dia) e anos",
     "Perguntar e dizer o aniversário"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
