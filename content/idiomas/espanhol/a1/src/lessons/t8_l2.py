from common import *

FORMS = ""


def _tener(noun, art):
    return [f"{f} {noun}" for f in ["tengo", "tienes", "tiene", "tenemos", "tenéis", "tienen"]] + [f"{art} {noun}"]


vocabulary = [
    V("v-cansado", "cansado, cansada", "cansado, cansada", "adj.", "/kanˈsado, kanˈsada/", ["s1"]),
    V("v-contento", "contento, contenta", "contente, feliz", "adj.", "/konˈtento, konˈtenta/", ["s15"],
      note="Estado do momento: estoy contento. Com o -o no fim: contento, contenta."),
    V("v-triste", "triste", "triste", "adj.", "/ˈtɾiste/", ["s5"], note="Uma forma só; plural tristes."),
    V("v-nervioso", "nervioso, nerviosa", "nervoso, nervosa", "adj.", "/neɾˈbjoso, neɾˈbjosa/", ["s6"],
      note="Com i: nervioso."),
    V("v-ocupado", "ocupado, ocupada", "ocupado, ocupada", "adj.", "/okuˈpado, okuˈpada/", ["s4"]),
    V("v-enfadado", "enfadado, enfadada", "bravo, brava; irritado", "adj.", "/enfaˈdado, enfaˈdada/", ["s7"],
      note="Na América, se diz enojado."),
    V("v-enfermo", "enfermo, enferma", "doente", "adj.", "/enˈfeɾmo, enˈfeɾma/", ["s8"],
      note="Doente é enfermo; quem cuida é el enfermero, la enfermera."),
    V("v-preocupado", "preocupado, preocupada", "preocupado, preocupada", "adj.", "/pɾeokuˈpado, pɾeokuˈpada/", ["s7"]),
    V("v-tener-hambre", "tener hambre", "ter fome", "expressão", "/teˈneɾ ˈambɾe/", ["s9"], tags=EXPRESION,
      forms=_tener("hambre", "mucha"),
      note="≠ português: fome se tem, não se está (✗ estoy con hambre). Hambre é feminino com el: mucha hambre."),
    V("v-tener-sed", "tener sed", "ter sede", "expressão", "/teˈneɾ ˈsed/", ["s10"], tags=EXPRESION,
      forms=_tener("sed", "mucha"), note="≠ português: ✗ estoy con sed → ✓ tengo sed (mucha sed)."),
    V("v-tener-sueno", "tener sueño", "ter sono", "expressão", "/teˈneɾ ˈsweɲo/", ["s11"], tags=EXPRESION,
      forms=_tener("sueño", "mucho"),
      note="≠ português: ✗ estoy con sueño → ✓ tengo sueño (mucho sueño). El sueño também é o sonho."),
    V("v-tener-prisa", "tener prisa", "estar com pressa", "expressão", "/teˈneɾ ˈpɾisa/", ["s12"], tags=EXPRESION,
      forms=_tener("prisa", "mucha"), note="≠ português: ✗ estoy con prisa → ✓ tengo prisa (mucha prisa)."),
]

grammar = [
    G("g1", "Ser × estar", [
        TXT("Os dois verbos são \"ser/estar\" em português, mas a divisão é clara: **ser** diz como a pessoa ou a "
            "coisa é (aparência, jeito, profissão, origem); **estar** diz como ela está agora (estado, humor, "
            "saúde) e onde está. Por isso a mesma pessoa pode ser simpática e estar cansada."),
        TAB(["", "ser (como é)", "estar (como está)"], [
            ["pergunta", "¿Cómo es Lucía?", "¿Cómo está Lucía?"],
            ["resposta", "Es simpática y morena.", "Está cansada."],
            ["também", "profissão e origem: es enfermera, es de Madrid", "lugar: está en casa"],
        ]),
        EX("s1"), EX("s4"), EX("s8"), EX("s13"), EX("s14"),
        WARN("✗ Soy cansada. → ✓ Estoy cansada.\n\n"
             "✗ Estoy enfermera. → ✓ Soy enfermera.\n\n"
             "✗ Soy bien. → ✓ Estoy bien."),
        TIP("Heterotônicos: em **policía** (po-li-CÍ-a) a força cai no í; em português é po-LÍ-cia. O acento escrito "
            "espanhol sempre mostra a sílaba forte: confie nele."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Estados: estoy cansado, estoy contenta", [
        TXT("Com **estar**, o adjetivo também concorda: **Javier está ocupado**, **Lucía está cansada**, **los "
            "chicos están contentos**. Para perguntar: **¿Cómo estás?** **¿Estás bien?** **¿Por qué estás triste?**"),
        EX("s5"), EX("s6"), EX("s7"), EX("s15"),
        WARN("✗ Estoy chateado. → ✓ Estoy enfadado (bravo, irritado) ou Estoy triste (chateado, magoado).\n\n"
             "✗ Estoy embarazada (querendo dizer envergonhada). → embarazada é grávida! Envergonhada é avergonzada."),
    ], practice=["e4", "e5"], minutes=4),
    G("g3", "Tener hambre, sed, sueño e prisa", [
        TXT("Fome, sede, sono e pressa se **têm** em espanhol: **tengo hambre**, **¿tienes sed?**, **tengo sueño**, "
            "**tengo prisa**. Para intensificar, **mucho/mucha**, que concorda com o substantivo: **mucha hambre**, "
            "**mucha sed**, **mucha prisa**, mas **mucho sueño**."),
        TAB(["Português", "Espanhol"], [
            ["estou com fome", "tengo hambre"],
            ["estou com sede", "tengo sed"],
            ["estou com sono", "tengo sueño"],
            ["estou com pressa", "tengo prisa"],
        ]),
        EX("s9"), EX("s10"), EX("s11"), EX("s12"),
        WARN("✗ Estoy con hambre. → ✓ Tengo hambre.\n\n"
             "✗ Tengo mucho hambre. → ✓ Tengo mucha hambre.\n\n"
             "✗ Tengo mucha sueño. → ✓ Tengo mucho sueño."),
    ], practice=["e6", "e7", "e8"], minutes=4),
]

sentences = [
    S("s1", "Lucía es simpática, pero hoy está cansada.", "A Lucía é simpática, mas hoje está cansada."),
    S("s2", "¿Cómo estás?", "Como você está?"),
    S("s4", "Javier está muy ocupado.", "O Javier está muito ocupado."),
    S("s5", "¿Por qué estás triste?", "Por que você está triste?"),
    S("s6", "Estoy nervioso porque tengo un examen.", "Estou nervoso porque tenho uma prova."),
    S("s7", "No estoy enfadado, estoy preocupado.", "Não estou bravo, estou preocupado."),
    S("s8", "Thiago está enfermo.", "O Thiago está doente."),
    S("s9", "¿Tienes hambre, Thiago?", "Você está com fome, Thiago?"),
    S("s10", "No, pero tengo mucha sed.", "Não, mas estou com muita sede."),
    S("s11", "Tengo mucho sueño.", "Estou com muito sono."),
    S("s12", "Lo siento, tengo prisa.", "Desculpa, estou com pressa."),
    S("s13", "Estoy bien, gracias.", "Estou bem, obrigado."),
    S("s14", "Soy enfermera y estoy en el hospital.", "Sou enfermeira e estou no hospital."),
    S("s15", "Mateo siempre está contento.", "O Mateo está sempre contente."),
]

situations = [
    SIT("d1", "Depois do plantão",
        "Terça, 3 de novembro, às 7h30. A Lucía volta do plantão da noite e encontra a Júlia na cozinha.",
        ["julia", "lucia"], [
            L("d1-1", "julia", "Buenos días, Lucía. ¿Cómo estás?", "Bom dia, Lucía. Como você está?"),
            L("d1-2", "lucia", "Estoy muy cansada. Tengo mucho sueño.", "Estou muito cansada. Estou com muito sono."),
            L("d1-3", "julia", "¿Tienes hambre? Hay pan y café.", "Está com fome? Tem pão e café."),
            L("d1-4", "lucia", "No, gracias. Pero tengo sed.", "Não, obrigada. Mas estou com sede."),
            L("d1-5", "julia", "Hay agua en la nevera.", "Tem água na geladeira."),
            L("d1-6", "lucia", "¿Y tú? Estás un poco nerviosa, ¿no?", "E você? Está um pouco nervosa, né?"),
            L("d1-7", "julia", "Sí, estoy preocupada. Hoy tengo mucho trabajo.", "Estou, estou preocupada. Hoje tenho muito trabalho."),
            L("d1-8", "lucia", "Tranquila, eres una arquitecta muy buena.", "Calma, você é uma arquiteta muito boa."),
            L("d1-9", "julia", "¡Son las ocho y media! Tengo prisa.", "São oito e meia! Estou com pressa.",
              note="A Júlia quase disse ✗ Estoy con prisa. Pressa, fome, sede e sono se têm: tengo prisa."),
            L("d1-10", "lucia", "¡Hasta luego! Yo me acuesto.", "Até mais! Eu vou me deitar."),
        ], minutes=3),
    SIT("d2", "Um dia difícil",
        "Terça, 3 de novembro, às 13h30, no escritório. A Júlia acha o Javier diferente.",
        ["julia", "javier"], [
            L("d2-1", "julia", "Javier, ¿estás enfadado?", "Javier, você está bravo?"),
            L("d2-2", "javier", "No, no estoy enfadado. Estoy muy ocupado.", "Não, não estou bravo. Estou muito ocupado."),
            L("d2-3", "javier", "Y estoy un poco nervioso, porque hoy es un día difícil.",
              "E estou um pouco nervoso, porque hoje é um dia difícil."),
            L("d2-4", "julia", "¿Comemos juntos a las dos?", "A gente almoça junto às duas?"),
            L("d2-5", "javier", "Lo siento, hoy no puedo. Tengo prisa.", "Desculpa, hoje não posso. Estou com pressa."),
            L("d2-6", "julia", "¡Qué pena! Yo tengo mucha hambre.", "Que pena! Eu estou com muita fome."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual verbo completa?", "Lucía ___ cansada.", ["está", "es", "tiene"], 0,
       "Estado do momento: estar."),
    MC("e2", "grammar", "Qual verbo completa?", "Lucía ___ enfermera.", ["es", "está", "tiene"], 0,
       "Profissão: ser."),
    MC("e3", "grammar", "Escolha a frase certa: \"Estou bem, obrigado.\"", "Estou bem, obrigado.",
       ["Estoy bien, gracias.", "Soy bien, gracias.", "Tengo bien, gracias."], 0),
    FB("e4", "grammar", "Complete com estar (yo).", "No [[a]] enfadado, estoy preocupado.", {"a": ["estoy"]}),
    MC("e5", "grammar", "Qual forma completa?", "Javier está muy ___.", ["ocupado", "ocupada", "ocupados"], 0),
    MC("e6", "vocabulary", "Escolha a frase certa: \"Estou com fome.\"", "Estou com fome.",
       ["Tengo hambre.", "Estoy con hambre.", "Soy hambre."], 0, "Fome se tem: tengo hambre."),
    FB("e7", "vocabulary", "Complete: \"Estou com muito sono.\"", "Tengo [[a]] sueño.", {"a": ["mucho"]},
       "Sueño é masculino: mucho sueño."),
    MC("e8", "vocabulary", "Qual forma completa?", "Tengo ___ sed.", ["mucha", "mucho", "muy"], 0,
       "Sed é feminino: mucha sed."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s1", "choose_text",
        ["Lucía es simpática, pero hoy está cansada.", "Lucía es simpática, pero hoy está triste.",
         "Lucía está cansada, pero es simpática."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s12", "choose_translation",
        ["Desculpa, estou com pressa.", "Desculpa, estou com sono.", "Desculpa, estou com fome."], 0),
    ORD("e11", "Monte a frase.", "s6"),
    LIS("e12", "Ouça e escreva a frase.", "s10", "dictation", accept=["No, pero tengo mucha sed."]),
    MC("e13", "vocabulary", "Em espanhol, embarazada é…", "embarazada", ["grávida", "envergonhada", "cansada"], 0,
       "Falso amigo perigoso: envergonhada é avergonzada."),
]

LESSON = LESSON(
    "basico-t8-l2", "basico-t8", "¿Cómo estás?",
    "Ser × estar com estados físicos e emocionais, e as expressões tener hambre, sed, sueño e prisa.",
    ["Distinguir ser (como é) de estar (como está)", "Dizer como você está com estar + adjetivo",
     "Usar tener hambre, sed, sueño e prisa", "Não cair em embarazada"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
