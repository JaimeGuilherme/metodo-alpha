from alpha import *

TOPIC = "basico-t4"

SENTENCES = [
    S("t4l1-s1", "What time is it?", "Que horas são?", literal="Que hora é?"),
    S("t4l1-s2", "It's seven o'clock.", "São sete horas.", highlight=["o'clock"]),
    S("t4l1-s3", "It's half past eight.", "São oito e meia.", highlight=["half past"]),
    S("t4l1-s4", "It's quarter past nine.", "São nove e quinze.", highlight=["quarter past"]),
    S("t4l1-s5", "It's quarter to ten.", "São quinze para as dez.", highlight=["quarter to"]),
    S("t4l1-s6", "It's seven fifteen.", "São sete e quinze."),
    S("t4l1-s7", "It's twelve thirty.", "É meio-dia e meia.", note="*Twelve thirty* também pode ser meia-noite e meia; o contexto (ou *a.m./p.m.*) decide."),
    S("t4l1-s8", "It's eight forty-five.", "São oito e quarenta e cinco."),
    S("t4l1-s9", "The café is open at seven a.m.", "O café abre às sete da manhã.", literal="O café está aberto às sete da manhã.", highlight=["at", "a.m."]),
    S("t4l1-s10", "The bus is at 8:15.", "O ônibus é às 8:15.", tts="The bus is at eight fifteen."),
    S("t4l1-s11", "It's ten p.m. Good night!", "São dez da noite. Boa noite!", note="*Good night* é só para se despedir ou ir dormir. Para cumprimentar à noite: *Good evening.*"),
    S("t4l1-s12", "The museum is open in the morning and in the afternoon.", "O museu abre de manhã e à tarde."),
    S("t4l1-s13", "It's nine o'clock in the evening.", "São nove horas da noite."),
    S("t4l1-s14", "It's eleven fifty.", "São onze e cinquenta."),
]

SITUATIONS = [
    SIT("t4l1-d1", "O trem é às cinco!",
        "Fim da tarde de sexta no escritório. A Bia vai pegar o trem para o museu.",
        [
            L("t4l1-d1-1", "bia", "Emma, what time is it?", "Emma, que horas são?"),
            L("t4l1-d1-2", "emma", "It's quarter to five.", "São quinze para as cinco."),
            L("t4l1-d1-3", "bia", "Quarter to five? My train is at five o'clock!", "Quinze para as cinco? O meu trem é às cinco em ponto!"),
            L("t4l1-d1-4", "emma", "The station is near here. Go!", "A estação é aqui perto. Vai!"),
            L("t4l1-d1-5", "bia", "OK. Goodbye, Emma!", "Tá bom. Tchau, Emma!"),
            L("t4l1-d1-6", "emma", "Bye, Bia!", "Tchau, Bia!", note="*Bye* é a forma curta e informal de *goodbye*."),
        ], 1),
    SIT("t4l1-d2", "O café abre às sete",
        "À noite, a Bia passa na frente do café do Sam, que está fechando.",
        [
            L("t4l1-d2-1", "bia", "Hi, Sam! What time is it?", "Oi, Sam! Que horas são?"),
            L("t4l1-d2-2", "sam", "It's nine o'clock in the evening.", "São nove horas da noite."),
            L("t4l1-d2-3", "bia", "Is the café open in the morning?", "O café abre de manhã?"),
            L("t4l1-d2-4", "sam", "Yes, it is. The café is open at seven a.m.", "Abre, sim. O café abre às sete da manhã."),
            L("t4l1-d2-5", "bia", "Seven a.m. OK! Good night, Sam!", "Sete da manhã. Certo! Boa noite, Sam!"),
            L("t4l1-d2-6", "sam", "Good night, Bia!", "Boa noite, Bia!"),
        ], 1),
]

VOCAB = [
    V("v-what-time-is-it", "What time is it?", "Que horas são?", "expressão", "ˌwʌt ˈtaɪm ɪz ɪt", "t4l1-s1",
      note="Em inglês, a hora é \"uma\" só: *time* no singular. ✗ *What hours are they?*"),
    V("v-oclock", "o'clock", "em ponto (hora exata)", "advérbio", "əˈklɑːk", "t4l1-s2",
      note="Só para hora exata: *seven o'clock*. ✗ *seven thirty o'clock*."),
    V("v-half-past", "half past", "e meia", "expressão", "ˌhæf ˈpæst", "t4l1-s3", note="*Half past eight* = 8:30. No dia a dia americano, é comum dizer só *eight thirty*."),
    V("v-quarter", "quarter", "quarto (de hora: quinze minutos)", "substantivo", "ˈkwɔːrtɚ", "t4l1-s4",
      note="*Quarter past* = e quinze; *quarter to* = quinze para. Nos EUA, *quarter* também é a moeda de 25 centavos."),
    V("v-thirty", "thirty", "trinta", "numeral", "ˈθɝːti", "t4l1-s7", note="/θ/ no começo e sílaba forte na **primeira**: \"THÊR-ri\". Compare com *thirTEEN*."),
    V("v-forty", "forty", "quarenta", "numeral", "ˈfɔːrti", "t4l1-s8", note="Escreve-se **sem u**: *forty* (e não *fourty*), mesmo com *four* e *fourteen*."),
    V("v-fifty", "fifty", "cinquenta", "numeral", "ˈfɪfti", "t4l1-s14", note="*Fif-*, como em *fifteen*."),
    V("v-morning", "morning", "manhã", "substantivo", "ˈmɔːrnɪŋ", "t4l1-s12", note="*In the morning* = de manhã."),
    V("v-afternoon", "afternoon", "tarde", "substantivo", "ˌæftɚˈnuːn", "t4l1-s12", note="Do meio-dia até umas 6 da tarde. *In the afternoon* = à tarde."),
    V("v-evening", "evening", "noite (início da noite)", "substantivo", "ˈiːvnɪŋ", "t4l1-s13",
      note="Das 6 até a hora de dormir. *Good evening* cumprimenta; *good night* despede."),
    V("v-night", "night", "noite (tarde da noite)", "substantivo", "naɪt", "t4l1-s11", note="*At night* = à noite (com *at*, não *in*)."),
    V("v-am", "a.m.", "da manhã (da meia-noite ao meio-dia)", "abreviação", "ˌeɪ ˈem", "t4l1-s9",
      note="O par é **p.m.** /ˌpiː ˈem/: do meio-dia à meia-noite. *7 a.m.* = 7h; *7 p.m.* = 19h."),
]

GRAMMAR = [
    G("g-horas", "Dizer as horas", 7, [
        T("A pergunta é **What time is it?** e a resposta começa com **It's…**. Há dois jeitos de dizer a hora:\n\n"
          "1. **Digital** (o mais comum nos EUA): hora + minutos → *seven fifteen* (7:15), *eight forty-five* (8:45).\n"
          "2. **Tradicional**: minutos + *past* / *to* + hora → *quarter past nine* (9:15), *half past eight* (8:30), *quarter to ten* (9:45)."),
        TB(["Hora", "Digital", "Tradicional"],
           [["7:00", "seven", "seven o'clock"], ["9:15", "nine fifteen", "quarter past nine"],
            ["8:30", "eight thirty", "half past eight"], ["9:45", "nine forty-five", "quarter to ten"]]),
        EX("t4l1-s2"), EX("t4l1-s3"), EX("t4l1-s5"), EX("t4l1-s6"), EX("t4l1-s8"),
        T("De 31 a 59, junte a dezena e o número com hífen, como no T2: *forty-five*, *fifty-two*."),
        WARN("- ✗ *It's 7 hours.* → ✓ *It's seven (o'clock).*\n"
             "- ✗ *What hours are they?* → ✓ *What time is it?*\n"
             "- *O'clock* só para hora exata: ✗ *seven thirty o'clock*."),
        TIP("**Pronúncia:** *thirty* (30) tem a força na primeira sílaba, \"THÊR-ri\"; *thirteen* (13), na última, \"thêr-TIIN\". No americano, o *t* de *thirty* e *forty* vira um \"r\" rápido."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-at-partes-dia", "At + hora e as partes do dia", 4, [
        T("Para dizer **a que horas** algo acontece, use **at**: *at seven*, *at 8:15*. Para as partes do dia:\n\n"
          "- **in** the morning / **in** the afternoon / **in** the evening\n- **at** night"),
        EX("t4l1-s9"), EX("t4l1-s10"), EX("t4l1-s12"), EX("t4l1-s13"),
        CULT("Nos EUA, o relógio do dia a dia é de **12 horas**, com **a.m.** (manhã) e **p.m.** (tarde e noite): *7 p.m.* = 19h. O relógio de 24 horas é chamado de *military time*."),
    ], practice=["e5", "e6", "e12"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Como se diz 8:30 no jeito tradicional?", "8:30", ["half past eight", "half past nine", "eight half"], 0),
    MC("e2", "vocabulary", "Que horas são? *Quarter to ten.*", "quarter to ten", ["9:45", "10:15", "10:45"], 0, "*Quarter to ten* = quinze para as dez."),
    FB("e3", "grammar", "Complete: \"São sete horas em ponto.\"", "It's seven [[1]].", [["o'clock", "oclock"]]),
    MC("e4", "grammar", "Como se pergunta as horas?", "Escolha a pergunta.", ["What time is it?", "What hours are they?", "What hour is?"], 0),
    FB("e5", "grammar", "Complete: \"O ônibus é às 8:15.\"", "The bus is [[1]] 8:15.", [["at"]]),
    MC("e6", "grammar", "Complete a frase.", "I'm here ___ the morning.", ["in", "at", "on"], 0, "*In the morning*, mas *at night*."),
    MC("e7", "vocabulary", "Como se escreve 40?", "40", ["forty", "fourty", "fourteen"], 0, "Quarenta é *forty*, sem *u*."),
    LS("e8", "Qual hora você ouviu?", "t4l1-s8", "choose_text", ["It's eight forty-five.", "It's eight fifteen.", "It's nine forty-five."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t4l1-s9", "choose_translation",
       ["O café abre às sete da manhã.", "O café abre às sete da noite.", "O café fecha às sete da manhã."], 0),
    MC("e10", "vocabulary", "São 19h. Como se diz no relógio de 12 horas?", "19:00", ["seven p.m.", "seven a.m.", "nineteen o'clock"], 0),
    LS("e11", "Escreva a frase que você ouviu.", "t4l1-s3", "dictation", accept=["It's half past eight.", "It is half past eight."]),
    MC("e12", "vocabulary", "São 21h e você vai embora de uma festa. Como se despede?", "Escolha a despedida.",
       ["Good night!", "Good evening!", "Good morning!"], 0, "*Good night* despede; *good evening* cumprimenta."),
    ORD("e13", "Monte a pergunta: \"Que horas são?\"", sentence="t4l1-s1", use=P),
]

LESSON = lesson(
    "basico-t4-l1", TOPIC, "Que horas são?",
    "What time is it?, as horas no jeito digital e no tradicional (o'clock, half past, quarter past/to), at + hora, as partes do dia e a.m./p.m.",
    ["Perguntar e dizer as horas", "Usar at para o horário de algo", "Usar in the morning, in the afternoon, in the evening e at night",
     "Entender o relógio de 12 horas com a.m. e p.m."],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
