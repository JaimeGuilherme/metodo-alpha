from alpha import *

TOPIC = "basico-t4"
PV = ["phrasal-verb"]

SENTENCES = [
    S("t4l4-s1", "We go out on Friday night.", "Nós saímos na sexta à noite.", highlight=["go out", "on Friday"]),
    S("t4l4-s2", "I come back home at six.", "Eu volto para casa às seis.", highlight=["come back"]),
    S("t4l4-s3", "I work from Monday to Friday.", "Eu trabalho de segunda a sexta.", highlight=["Monday", "Friday"]),
    S("t4l4-s4", "I don't work on Saturday and Sunday.", "Eu não trabalho no sábado e no domingo."),
    S("t4l4-s5", "We study English on Tuesday and Thursday.", "Nós estudamos inglês na terça e na quinta."),
    S("t4l4-s6", "Do you go out on Wednesday?", "Você sai na quarta?"),
    S("t4l4-s7", "I read a lot on the weekend.", "Eu leio muito no fim de semana.", highlight=["on the weekend"]),
    S("t4l4-s8", "We have breakfast at home every day.", "Nós tomamos café da manhã em casa todo dia.", highlight=["every day"]),
    S("t4l4-s9", "They go to the park every Sunday.", "Eles vão ao parque todo domingo.", highlight=["every Sunday"]),
    S("t4l4-s10", "There are seven days in a week.", "Há sete dias numa semana."),
    S("t4l4-s11", "We don't go out on Monday.", "Nós não saímos na segunda."),
    S("t4l4-s12", "I come back from work late on Thursday.", "Eu volto do trabalho tarde na quinta."),
]

SITUATIONS = [
    SIT("t4l4-d1", "Vamos sair na sexta?",
        "Quarta-feira no escritório. A Emma combina um programa com a Bia.",
        [
            L("t4l4-d1-1", "emma", "Bia, do you go out on Friday night?", "Bia, você sai na sexta à noite?"),
            L("t4l4-d1-2", "bia", "Yes, I do. And you?", "Saio, sim. E você?"),
            L("t4l4-d1-3", "emma", "We go out every Friday. Tom and Sam go out, too.", "Nós saímos toda sexta. O Tom e o Sam também saem."),
            L("t4l4-d1-4", "bia", "Every Friday? Nice!", "Toda sexta? Que legal!"),
            L("t4l4-d1-5", "emma", "And on the weekend? Do you work on Saturday?", "E no fim de semana? Você trabalha no sábado?"),
            L("t4l4-d1-6", "bia", "No, I don't. I don't work on Saturday and Sunday.", "Não. Eu não trabalho no sábado e no domingo."),
            L("t4l4-d1-7", "emma", "OK! The park is nice on Sunday.", "Beleza! O parque é legal no domingo."),
        ], 2),
    SIT("t4l4-d2", "A que horas você volta?",
        "À noite, a Linda encontra a Bia no corredor do prédio.",
        [
            L("t4l4-d2-1", "linda", "Bia, what time do you come back home?", "Bia, a que horas você volta para casa?"),
            L("t4l4-d2-2", "bia", "I come back home at six, from Monday to Friday.", "Eu volto para casa às seis, de segunda a sexta."),
            L("t4l4-d2-3", "linda", "And on Thursday?", "E na quinta?"),
            L("t4l4-d2-4", "bia", "On Thursday, I come back late. I study English.", "Na quinta, eu volto tarde. Estudo inglês."),
        ], 1),
]

VOCAB = [
    V("v-monday", "Monday", "segunda-feira", "substantivo", "ˈmʌndeɪ", "t4l4-s3", note="Dias da semana sempre com **maiúscula** em inglês."),
    V("v-tuesday", "Tuesday", "terça-feira", "substantivo", "ˈtuːzdeɪ", "t4l4-s5", note="O *s* soa /z/: \"TÚUZ-dei\"."),
    V("v-wednesday", "Wednesday", "quarta-feira", "substantivo", "ˈwenzdeɪ", "t4l4-s6",
      note="O primeiro *d* e o segundo *e* são mudos: \"UÉNZ-dei\". A escrita assusta; a fala é simples."),
    V("v-thursday", "Thursday", "quinta-feira", "substantivo", "ˈθɝːzdeɪ", "t4l4-s5", note="/θ/ no começo: \"THÊRZ-dei\". Não confunda com *Tuesday*."),
    V("v-friday", "Friday", "sexta-feira", "substantivo", "ˈfraɪdeɪ", "t4l4-s1"),
    V("v-saturday", "Saturday", "sábado", "substantivo", "ˈsætɚdeɪ", "t4l4-s4", note="O *t* do meio vira um \"r\" rápido: \"SÉ-rər-dei\"."),
    V("v-sunday", "Sunday", "domingo", "substantivo", "ˈsʌndeɪ", "t4l4-s4", note="Nos calendários americanos, a semana costuma começar no **domingo**."),
    V("v-weekend", "weekend", "fim de semana", "substantivo", "ˈwiːkend", "t4l4-s7",
      note="Nos EUA, *on the weekend*; no Reino Unido, *at the weekend*."),
    V("v-week", "week", "semana", "substantivo", "wiːk", "t4l4-s10"),
    V("v-every", "every", "todo, toda, cada", "determinante", "ˈevri", "t4l4-s8",
      note="Com singular e **sem preposição**: *every day*, *every Friday*. ✗ *on every Friday*."),
    V("v-go-out", "go out", "sair (para se divertir)", "phrasal verb", "ˌɡoʊ ˈaʊt", "t4l4-s1",
      note="*Go* = ir; *out* = para fora. Sair de casa para se divertir: barzinho, cinema, jantar.", tags=PV),
    V("v-come-back", "come back", "voltar (para onde está quem fala)", "phrasal verb", "ˌkʌm ˈbæk", "t4l4-s2",
      note="*Come* = vir; *back* = de volta. *Come back home*, sem *to* antes de *home*.", tags=PV),
]

GRAMMAR = [
    G("g-dias-on", "Os dias da semana: on Monday", 6, [
        T("Os dias da semana levam **on** e sempre **maiúscula**: *on Monday*, *on Friday night*. Para um intervalo: *from Monday to Friday*."),
        PAT("Dia", "on", "<dia>"),
        EX("t4l4-s3"), EX("t4l4-s4"), EX("t4l4-s5"),
        WARN("- ✗ *in Monday* → ✓ ***on** Monday*.\n- ✗ *monday* → ✓ *Monday* (maiúscula).\n- Fim de semana nos EUA: *on the weekend*."),
        TIP("**Pronúncia:** *Tuesday* /ˈtuːzdeɪ/ e *Thursday* /ˈθɝːzdeɪ/ são o par mais confundido; *Wednesday* soa só \"UÉNZ-dei\"."),
    ], practice=["e1", "e2", "e3"]),
    G("g-every", "Every day: hábitos sem preposição", 3, [
        T("**Every** + singular indica repetição: *every day* (todo dia), *every Sunday* (todo domingo). Com *every*, **não** se usa *on*."),
        EX("t4l4-s8"), EX("t4l4-s9"),
        WARN("✗ *on every Sunday* → ✓ *every Sunday*. ✗ *every days* → ✓ *every day*."),
    ], practice=["e5"]),
    G("g-go-out-come-back", "Go out e come back", 3, [
        T("Dois phrasal verbs da semana: **go out** (sair para se divertir) e **come back** (voltar). Com *home*, sem *to*: *come back home*."),
        EX("t4l4-s1"), EX("t4l4-s2"), EX("t4l4-s12"),
        CULT("Nos EUA, *going out on Friday night* é quase um ritual: o fim da semana de trabalho começa na sexta à noite."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I don't work ___ Sunday.", ["on", "in", "at"], 0, "Dias da semana → **on**."),
    MC("e2", "vocabulary", "Qual é *Thursday*?", "Thursday", ["quinta-feira", "terça-feira", "sábado"], 0),
    FB("e3", "grammar", "Complete: \"Eu trabalho de segunda a sexta.\"", "I work from [[1]] to Friday.", [["Monday"]]),
    MC("e4", "vocabulary", "Como se escreve \"quarta-feira\"?", "quarta-feira", ["Wednesday", "Wensday", "wednesday"], 0,
       "*Wednesday*, com maiúscula e com o *d* que não se pronuncia."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["They go to the park every Sunday.", "They go to the park on every Sunday.", "They go to the park every Sundays."], 0),
    FB("e6", "vocabulary", "Complete: \"Nós saímos na sexta à noite.\"", "We go [[1]] on Friday night.", [["out"]]),
    MC("e7", "vocabulary", "O que significa *come back*?", "I come back home at six.", ["voltar", "sair", "acordar"], 0),
    ORD("e8", "Monte a frase: \"Eu leio muito no fim de semana.\"", sentence="t4l4-s7"),
    LS("e9", "Qual frase você ouviu?", "t4l4-s5", "choose_text",
       ["We study English on Tuesday and Thursday.", "We study English on Tuesday and Friday.", "We study English on Monday and Thursday."], 0),
    LS("e10", "O que significa a frase que você ouviu?", "t4l4-s11", "choose_translation",
       ["Nós não saímos na segunda.", "Nós saímos toda segunda.", "Nós não voltamos na segunda."], 0),
    LS("e11", "Escreva a frase que você ouviu.", "t4l4-s1", "dictation", accept=["We go out on Friday night."]),
    MC("e12", "vocabulary", "Quantos dias tem uma semana?", "There are ___ days in a week.", ["seven", "five", "eight"], 0),
    ORD("e13", "Monte a frase: \"Eu volto para casa às seis.\"", sentence="t4l4-s2", use=P),
]

LESSON = lesson(
    "basico-t4-l4", TOPIC, "Dias da semana",
    "Os dias da semana com on, every day, o fim de semana e os phrasal verbs go out e come back.",
    ["Dizer os dias da semana (com maiúscula e on)", "Falar de hábitos com every", "Usar go out e come back"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
