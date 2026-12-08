from common import *

FORMS = ""

vocabulary = [
    V("v-vale", "¡Vale!", "Tá bom! Combinado!", "expressão", "/ˈbale/", ["s1"],
      note="A palavra mais ouvida na Espanha para aceitar ou confirmar. Na América, se diz ¡Dale! ou ¡Listo!"),
    V("v-lo-siento", "lo siento", "sinto muito; desculpa", "expressão", "/lo ˈsjento/", ["s2"],
      note="Para recusar com educação ou lamentar. Para pedir licença ou atenção: perdona / perdone (T3)."),
    V("v-de-acuerdo", "de acuerdo", "de acordo; combinado", "expressão", "/de aˈkweɾdo/", ["s3"]),
    V("v-idea", "la idea", "a ideia", "subst. f.", "/la iˈdea/", ["s5"], note="Sem acento: i-de-a. ¡Buena idea!"),
    V("v-que-pena", "¡Qué pena!", "Que pena!", "expressão", "/ke ˈpena/", ["s4"]),
    V("v-es-que", "es que", "é que (para dar uma desculpa)", "expressão", "/ˈes ke/", ["s7"],
      note="Para justificar uma recusa: Lo siento, es que tengo que estudiar."),
]

grammar = [
    G("g1", "Propor, aceitar e recusar", [
        TXT("Para propor: **¿Vamos al…?**, **¿Quedamos a las…?**, **¿Por qué no…?** Para aceitar: **¡Vale!**, **De "
            "acuerdo**, **¡Buena idea!**, **¡Qué guay!** Para recusar com educação: **Lo siento, es que…** E para lamentar "
            "a recusa do outro: **¡Qué pena!**"),
        TAB(["Função", "Expressões"], [
            ["propor", "¿Vamos al Retiro? ¿Quedamos a las cinco? ¿Por qué no tomamos algo?"],
            ["aceitar", "¡Vale! De acuerdo. ¡Buena idea! ¡Qué guay!"],
            ["recusar", "Lo siento, es que… Lo siento, hoy no puedo."],
            ["lamentar", "¡Qué pena!"],
        ]),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s6"), EX("s8"),
        WARN("✗ Desculpa, es que trabajo. → ✓ Lo siento, es que trabajo.\n\n"
             "✗ ¡Combinado! → ✓ ¡Vale! / De acuerdo.\n\n"
             "✗ ¡Que pena! → ✓ ¡Qué pena! (com acento na exclamação)."),
        TIP("Entonação: **¡Vale!** é curto e firme, com a voz caindo; **¿Vale?**, com a voz subindo, pede confirmação: "
            "Quedamos a las cinco, ¿vale?"),
    ], practice=["e1", "e2", "e3", "e4"], minutes=5),
    G("g2", "Revisão: gostos e planos", [
        TXT("Junte o Tópico: gustar com a pessoa certa (me encanta el Retiro, a Júlia le gusta…), a mí también / "
            "tampoco, conmigo e contigo, as opiniões (es un buen plan, es muy bonito) e por qué × porque."),
        EX("s5"), EX("s7"),
        CULT("O **Retiro** é o grande parque do centro de Madrid. Aos fins de semana, os madrilenhos vão lá para passear, "
             "correr, remar no lago e ver músicos de rua. É um programa típico de sábado, e de graça."),
    ], practice=["e5", "e6", "e7"], minutes=4),
]

sentences = [
    S("s1", "¡Vale! Vamos al Retiro.", "Tá bom! Vamos ao Retiro."),
    S("s2", "Lo siento, es que tengo que estudiar.", "Sinto muito, é que eu tenho que estudar."),
    S("s3", "De acuerdo, quedamos a las cinco.", "Combinado, a gente se encontra às cinco."),
    S("s4", "¡Qué pena!", "Que pena!"),
    S("s5", "Es una buena idea.", "É uma boa ideia."),
    S("s6", "¿Por qué no tomamos algo?", "Por que a gente não toma alguma coisa?"),
    S("s7", "Es que no me gusta correr.", "É que eu não gosto de correr."),
    S("s8", "Lo siento, hoy no puedo.", "Sinto muito, hoje não posso."),
]

situations = [
    SIT("d1", "Um sábado no Retiro",
        "Sábado, 31 de outubro, de manhã. O Thiago quer conhecer o Retiro e convida a Lucía e a Júlia.",
        ["thiago", "lucia", "julia"], [
            L("d1-1", "thiago", "¡Buenos días! ¿Vamos al Retiro?", "Bom dia! Vamos ao Retiro?"),
            L("d1-2", "lucia", "¡Vale! Me encanta el Retiro.", "Vamos! Adoro o Retiro."),
            L("d1-3", "thiago", "Júlia, ¿vienes con nosotros?", "Júlia, você vem com a gente?"),
            L("d1-4", "julia", "Lo siento, es que hoy tengo que estudiar inglés.",
              "Sinto muito, é que hoje tenho que estudar inglês."),
            L("d1-5", "thiago", "¡Qué pena!", "Que pena!"),
            L("d1-6", "julia", "Pero por la tarde estoy libre. ¿Quedamos a las cinco?",
              "Mas à tarde estou livre. A gente se encontra às cinco?"),
            L("d1-7", "thiago", "De acuerdo. ¿En la puerta del Retiro?", "Combinado. Na entrada do Retiro?",
              note="O Thiago quase disse ✗ ¡Combinado! Na Espanha, para aceitar: ¡Vale! ou De acuerdo."),
            L("d1-8", "julia", "Sí. ¿Y por qué no tomamos algo después?", "Isso. E por que a gente não toma alguma coisa depois?"),
            L("d1-9", "thiago", "¡Buena idea!", "Boa ideia!"),
            L("d1-10", "lucia", "El Retiro es un parque muy grande y muy bonito.", "O Retiro é um parque muito grande e muito bonito."),
            L("d1-11", "thiago", "¿Puedo correr en el parque?", "Dá para correr no parque?"),
            L("d1-12", "lucia", "Sí, y yo corro contigo.", "Dá, e eu corro com você."),
            L("d1-13", "julia", "¡Qué guay! ¡Hasta luego, chicos!", "Que legal! Até mais, pessoal!"),
        ], minutes=4),
    SIT("d2", "Texto: a mensagem para o Mateo",
        "No caminho para o parque, o Thiago escreve uma mensagem para o Mateo, que trabalha no bar até a noite.",
        ["thiago"], [
            L("d2-1", "thiago", "Hola, Mateo. Hoy vamos al Retiro con Lucía.", "Oi, Mateo. Hoje vamos ao Retiro com a Lucía."),
            L("d2-2", "thiago", "Por la tarde quedamos con Júlia.", "À tarde a gente encontra a Júlia."),
            L("d2-3", "thiago", "¿Vienes con nosotros después del trabajo?", "Você vem com a gente depois do trabalho?"),
            L("d2-4", "thiago", "Es un buen plan, ¿no?", "É um bom programa, não é?"),
            L("d2-5", "thiago", "¡Hasta luego!", "Até mais!"),
        ], minutes=2),
]

PASSAGE = ("Hola, Mateo. Hoy vamos al Retiro con Lucía. Por la tarde quedamos con Júlia. ¿Vienes con nosotros después "
           "del trabajo? Es un buen plan, ¿no?")

exercises = [
    MC("e1", "vocabulary", "Seu amigo convida e você aceita. O que diz?", "¿Vamos al cine?", ["¡Vale!", "Lo siento.", "¡Qué pena!"], 0),
    MC("e2", "vocabulary", "Você recusa com educação. Qual frase está certa?", "Sinto muito, é que eu trabalho.",
       ["Lo siento, es que trabajo.", "¡Vale!, es que trabajo.", "Desculpa, es que trabajo."], 0,
       "Para recusar: lo siento, es que…"),
    MC("e3", "vocabulary", "Seu amigo não pode ir. Você lamenta.", "Lo siento, hoy no puedo.",
       ["¡Qué pena!", "¡Qué guay!", "¡De acuerdo!"], 0),
    FB("e4", "vocabulary", "Complete a desculpa (é que…).", "Lo siento, [[a]] que tengo que estudiar.", {"a": ["es"]}),
    FB("e5", "vocabulary", "Complete: \"É uma boa ideia.\"", "Es una buena [[a]].", {"a": ["idea"]}),
    MC("e6", "grammar", "Qual forma completa a proposta?", "¿___ no tomamos algo?", ["Por qué", "Porque", "Por que"], 0,
       "É uma pergunta: por qué, separado e com acento."),
    MC("e7", "grammar", "Você também gosta. Responda.", "Me encanta el Retiro. — A mí ___.", ["también", "tampoco", "no"], 0),
    MC("e8", "reading", "Leia a mensagem do Thiago. Com quem eles se encontram à tarde?", "Com quem eles se encontram à tarde?",
       ["Com a Júlia", "Com o Mateo", "Com o Javier"], 0, passage=PASSAGE),
    MC("e9", "reading", "Leia de novo. O que o Thiago pergunta ao Mateo?", "O que o Thiago pergunta ao Mateo?",
       ["Se ele vem depois do trabalho", "Se ele trabalha no sábado", "Se ele gosta do Retiro"], 0, passage=PASSAGE),
    LIS("e10", "Ouça e escolha o que foi dito.", "s2", "choose_text",
        ["Lo siento, es que tengo que estudiar.", "Lo siento, es que tengo que trabajar.", "Lo siento, es que no puedo."], 0),
    LIS("e11", "Ouça e escolha a tradução.", "s3", "choose_translation",
        ["Combinado, a gente se encontra às cinco.", "Combinado, a gente sai às cinco.", "Desculpa, não posso às cinco."], 0),
    ORD("e12", "Monte a proposta.", "s6"),
    LIS("e13", "Ouça e escreva a frase.", "s8", "dictation", accept=["Lo siento, hoy no puedo."]),
]

LESSON = LESSON(
    "basico-t7-l5", "basico-t7", "Integração: um sábado no Retiro",
    "Propor, aceitar e recusar planos com ¡Vale!, de acuerdo, lo siento, es que e ¡Qué pena!, num sábado no Retiro.",
    ["Propor programas com ¿Vamos…? e ¿Por qué no…?", "Aceitar com ¡Vale! e de acuerdo",
     "Recusar com lo siento, es que…", "Ler uma mensagem curta com planos"],
    30, 60, vocabulary, grammar, sentences, situations, exercises)
