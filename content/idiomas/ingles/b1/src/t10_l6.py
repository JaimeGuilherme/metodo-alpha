from alpha import *

TOPIC = "intermediario-t10"
LEX = ["sat", "sang"]

REVIEW = [
    ("t10l6-d1-1", "Last Saturday, the music festival in Grant Park was absolutely fantastic.",
     "No sábado passado, o festival de música no Grant Park foi absolutamente fantástico.", None),
    ("t10l6-d1-2", "The tickets sold out in one hour, so the park was extremely full, but the atmosphere was wonderful.",
     "Os ingressos esgotaram em uma hora, então o parque estava lotado, mas o clima estava maravilhoso.", None),
    ("t10l6-d1-3", "The first band was quite good, and their guitarist was brilliant.",
     "A primeira banda foi bem boa, e o guitarrista deles foi genial.", None),
    ("t10l6-d1-4", "But the headliner was the best part of the night.",
     "Mas a atração principal foi a melhor parte da noite.", None),
    ("t10l6-d1-5", "The singer was so good that the audience sang every song with her.",
     "A cantora foi tão boa que a plateia cantou todas as músicas com ela.", None),
    ("t10l6-d1-6", "The only problem? The stage was too far for small people like me to see!",
     "O único problema? O palco estava longe demais para pessoas baixinhas como eu enxergarem!", None),
    ("t10l6-d1-7", "If you prefer live music to music at home, don't miss this festival next year. Score: nine out of ten.",
     "Se você prefere música ao vivo a música em casa, não perca este festival no ano que vem. Nota: nove de dez.", "If you prefer live music to music at home, don't miss this festival next year. Score: nine out of ten."),
]
PASSAGE_REVIEW = " ".join(t for _, t, _, _ in REVIEW)

SENTENCES = [
    S("t10l6-s1", "The atmosphere at the festival was wonderful.", "O clima no festival estava maravilhoso."),
    S("t10l6-s2", "The headliner played for two hours.", "A atração principal tocou por duas horas.", tts="The headliner played for two hours."),
    S("t10l6-s3", "Their guitarist was brilliant.", "O guitarrista deles foi genial."),
    S("t10l6-s4", "The drummer is only nineteen.", "O baterista tem só dezenove anos.", tts="The drummer is only nineteen."),
    S("t10l6-s5", "We sat on a blanket on the grass.", "A gente sentou numa toalha na grama."),
    S("t10l6-s7", "Emma gave the festival a score of nine out of ten.", "A Emma deu ao festival nota nove de dez.", tts="Emma gave the festival a score of nine out of ten."),
    S("t10l6-s6", "It was an unforgettable night.", "Foi uma noite inesquecível."),
]

SITUATIONS = [
    SIT("t10l6-d1", "A resenha da Emma",
        "Segunda-feira, 25 de setembro. O site publica a resenha da Emma sobre o festival. Leia e ouça.",
        [L(i, "emma", t, tr, tts=tts) for i, t, tr, tts in REVIEW], 4),
    SIT("t10l6-d2", "No Grant Park",
        "Sábado, 23 de setembro, à noite. A turma toda está no festival, sentada numa toalha na grama, com o skyline atrás do palco.",
        [
            L("t10l6-d2-1", "sam", "This is absolutely brilliant! Look at the skyline behind the stage.", "Isto é absolutamente genial! Olha o skyline atrás do palco."),
            L("t10l6-d2-2", "linda", "It's beautiful. But I'm too old to stand for five hours. It's good that we brought this blanket.", "É lindo. Mas sou velha demais para ficar de pé cinco horas. Que bom que trouxemos esta toalha."),
            L("t10l6-d2-3", "tom", "The first band was quite good, wasn't it?", "A primeira banda foi bem boa, não foi?"),
            L("t10l6-d2-4", "rafa", "Their guitarist was brilliant. And the drummer is only nineteen!", "O guitarrista deles foi genial. E o baterista tem só dezenove anos!"),
            L("t10l6-d2-5", "bia", "Emma, are you taking notes for your review?", "Emma, você está anotando para a sua resenha?"),
            L("t10l6-d2-6", "emma", "Of course. So far: \"The atmosphere is wonderful, and the park is extremely full.\"", "Claro. Até agora: \"O clima está maravilhoso, e o parque está lotado.\""),
            L("t10l6-d2-7", "sam", "Here comes the headliner! I can't see. The stage is too far.", "Lá vem a atração principal! Não consigo ver. O palco está longe demais."),
            L("t10l6-d2-8", "tom", "Stand up, then. You're tall enough to see.", "Então fica de pé. Você é alto o bastante para ver."),
            L("t10l6-d2-9", "linda", "I'd rather sit here and listen. This is my favorite song!", "Prefiro ficar sentada aqui ouvindo. Esta é a minha música favorita!"),
            L("t10l6-d2-10", "emma", "Linda knows the lyrics? This is my favorite night this year.", "A Linda sabe a letra? Esta é a minha noite favorita do ano."),
            L("t10l6-d2-11", "bia", "Me too. It's an unforgettable night.", "Eu também. É uma noite inesquecível."),
        ], 4),
]

VOCAB = [
    V("v3-atmosphere", "atmosphere", "clima, ambiente", "substantivo", "ˈætməsfɪr", "t10l6-s1"),
    V("v3-headliner", "headliner", "atração principal", "substantivo", "ˈhedlaɪnɚ", "t10l6-s2"),
    V("v3-guitarist", "guitarist", "guitarrista, violonista", "substantivo", "ɡɪˈtɑːrɪst", "t10l6-s3"),
    V("v3-drummer", "drummer", "baterista", "substantivo", "ˈdrʌmɚ", "t10l6-s4", note="A bateria: *the drums*."),
    V("v3-blanket", "blanket", "cobertor, toalha de piquenique", "substantivo", "ˈblæŋkɪt", "t10l6-s5"),
    V("v3-grass", "grass", "grama", "substantivo", "ɡræs", "t10l6-s5"),
    V("v3-score", "score", "nota, pontuação", "substantivo", "skɔːr", "t10l6-s7", note="*Nine out of ten* = nove de dez."),
    V("v3-unforgettable", "unforgettable", "inesquecível", "adjetivo", "ˌʌnfɚˈɡetəbəl", "t10l6-s6"),
]

GRAMMAR = [
    G("g-revisao-t10", "Revisão: arte, cinema e música", 7, [
        T("Passados irregulares da resenha: *sat* (de *sit*) e *sang* (de *sing*). O Tópico ensinou a **opinar** e a **graduar** o que você sente. A resenha da Emma usa tudo:"),
        TB(["Forma", "Uso", "Exemplo do Tópico"],
           [["absolutely + extremo", "opinião forte", "absolutely fantastic"], ["quite / pretty / extremely", "graduar", "quite good, extremely full"],
            ["so / such… that", "consequência", "so good that the audience sang"], ["too / enough + to", "limite", "too far for small people like me to see"],
            ["prefer… to / would rather", "preferência", "If you prefer live music to music at home…"], ["sell out, dress up", "phrasal verbs do Tópico", "The tickets sold out in one hour."]]),
        EX("t10l6-s1"), EX("t10l6-s3"), EX("t10l6-s6"),
        WARN("✗ *It was very fantastic.* → ✓ *It was absolutely fantastic.*\n\n✗ *too far for see* → ✓ *too far to see*\n\n✗ *I prefer more live music.* → ✓ *I prefer live music.*"),
        CULT("O Grant Park, entre o centro e o lago Michigan, recebe festivais gratuitos e pagos o verão inteiro. Muita gente leva toalha (*blanket*) e comida e assiste sentada na grama, com o skyline atrás do palco."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia a resenha da Emma e responda.", "How fast did the tickets sell out?",
       ["In one hour.", "In one day.", "In one week."], 0, passage=PASSAGE_REVIEW, expl="*The tickets sold out in one hour.*"),
    MC("e2", "reading", "Leia a resenha da Emma e responda.", "What was the only problem?",
       ["The stage was too far for her to see.", "The music was too loud.", "The tickets were too expensive."], 0, passage=PASSAGE_REVIEW,
       expl="*The stage was too far for small people like me to see!*"),
    MC("e3", "reading", "Leia a resenha da Emma e responda.", "What score does Emma give the festival?",
       ["Nine out of ten.", "Ten out of ten.", "Five out of ten."], 0, passage=PASSAGE_REVIEW, expl="*Score: nine out of ten.*"),
    MC("e4", "grammar", "Complete a frase.", "The festival was ___ fantastic.", ["absolutely", "very", "quite"], 0, "Extremo: *absolutely*."),
    MC("e5", "grammar", "Complete a frase.", "You're tall ___ to see.", ["enough", "too", "so"], 0, "Adjetivo + *enough* + *to*."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I'd rather sit here and listen.", "I'd rather to sit here and listen.", "I'd rather sitting here."], 0, "*'d rather* + verbo sem *to*."),
    MC("e7", "vocabulary", "O que é *the headliner*?", "The headliner played for two hours.", ["a atração principal", "a primeira banda", "o ingresso"], 0, "*Headliner* = atração principal."),
    FB("e8", "vocabulary", "Complete: \"Foi uma noite inesquecível.\"", "It was an [[1]] night.", [["unforgettable"]], "*Unforgettable* = inesquecível."),
    ORD("e9", "Monte a frase: \"O guitarrista deles foi genial.\"", sentence="t10l6-s3", distractors=["very"]),
    LS("e10", "Qual frase você ouviu?", "t10l6-s5", "choose_text",
       ["We sat on a blanket on the grass.", "We slept on a blanket on the grass.", "We sat on the grass without a blanket."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t10l6-s1", "choose_translation",
       ["O clima no festival estava maravilhoso.", "O tempo no festival estava frio.", "O festival estava vazio."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l6-s6", "dictation", accept=["It was an unforgettable night."], use=P),
]

LESSON = lesson(
    "intermediario-t10-l6", TOPIC, "Integração: show no Grant Park",
    "Revisão do Tópico com a resenha da Emma sobre o festival no Grant Park e a noite da turma no show, com adjetivos extremos, intensificadores, too/enough e preferências.",
    ["Entender uma resenha de show", "Revisar adjetivos extremos, quite/pretty/extremely, too/enough e prefer",
     "Acompanhar uma conversa longa com os seis personagens", "Falar de festivais e bandas"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
