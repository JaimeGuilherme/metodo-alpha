from common import *

FORMS = "conduzco"

vocabulary = [
    V("v-conducir", "conducir (yo conduzco)", "dirigir (carro)", "verbo", "/konduˈθiɾ/", ["s1"],
      note="Presente: " + conj("conducir", yo="conduzco") + ". Na América, manejar. Dirigir, em espanhol, é dirigir uma empresa."),
    V("v-aparcar", "aparcar", "estacionar", "verbo", "/apaɾˈkaɾ/", ["s3"], note="Na América, estacionar."),
    V("v-montar-bici", "montar en bicicleta", "andar de bicicleta", "expressão", "/monˈtaɾ en biθiˈkleta/", ["s4"],
      forms=[f"{f} en bicicleta" for f in ["monto", "montas", "monta", "montamos", "montáis", "montan"]],
      note="Montar en bici, na conversa. Regular: monto, montas, monta…"),
    V("v-ayudar", "ayudar", "ajudar", "verbo", "/aʝuˈdaɾ/", ["s5"], note="Pessoa com a: ayudar a Thiago."),
    V("v-prestar", "prestar", "emprestar", "verbo", "/pɾesˈtaɾ/", ["s6"], note="¿Me prestas…? = você me empresta…?"),
    V("v-usar", "usar", "usar", "verbo", "/uˈsaɾ/", ["s7"]),
    V("v-claro", "claro", "claro (sim, com certeza)", "interj.", "/ˈklaɾo/", ["s8"], note="Para aceitar um pedido: ¡Claro!"),
    V("v-por-supuesto", "por supuesto", "com certeza; claro", "expressão", "/poɾ suˈpwesto/", ["s8"],
      note="Mais enfático que claro. Com ditongo: supuesto."),
    V("v-un-poco", "un poco", "um pouco", "expressão", "/un ˈpoko/", ["s9"],
      note="Sozinho, depois do verbo: sé cocinar un poco. Antes de adjetivo: un poco cansado. Com substantivo: un poco de agua."),
    V("v-carne-conducir", "el carné de conducir", "a carteira de motorista", "subst. m.", "/el kaɾˈne de konduˈθiɾ/", ["s2"],
      note="Também se escreve carnet. Na América, licencia de conducir."),
]

grammar = [
    G("g1", "Saber × poder + infinitivo", [
        TXT("**Saber** + infinitivo é uma habilidade aprendida: **sé conducir**, **¿sabes nadar?** **Poder** + "
            "infinitivo é a possibilidade ou a permissão agora: **hoy no puedo conducir** (estou cansado), **¿puedo "
            "usar tu ordenador?** Por isso: Sé conducir, pero hoy no puedo."),
        TAB(["Verbo", "Sentido", "Exemplo"], [
            ["saber", "habilidade (aprendeu)", "Sé conducir. ¿Sabes montar en bicicleta?"],
            ["poder", "possibilidade, permissão", "Hoy no puedo conducir. ¿Puedo usar tu ordenador?"],
        ]),
        EX("s1"), EX("s2"), EX("s4"), EX("s10"), EX("s11"),
        WARN("✗ Sé dirigir. → ✓ Sé conducir (dirigir é dirigir uma empresa).\n\n"
             "✗ Conozco nadar. → ✓ Sé nadar.\n\n"
             "✗ Conduco. → ✓ Conduzco."),
        TIP("O **x** = /ks/ de novo: **taxi** (TAK-si), **examen**, **próximo**. E o **z** de **conduzco** é /θ/: "
            "con-DUZ-co, com a língua entre os dentes."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Pedidos e favores", [
        TXT("Para pedir permissão: **¿Puedo** + infinitivo? (posso…?). Para pedir um favor: **¿Puedes** + infinitivo? "
            "ou **¿Me** + verbo? (**¿Me prestas tu bicicleta?**, **¿Me puedes ayudar?**). Para aceitar: **¡Claro!**, "
            "**Por supuesto**, **¡Vale!**; para recusar: **Lo siento, es que…**"),
        EX("s5"), EX("s6"), EX("s7"), EX("s8"),
        WARN("✗ ¿Me empresta tu bicicleta? → ✓ ¿Me prestas tu bicicleta?\n\n"
             "✗ ¿Me ajudas? → ✓ ¿Me ayudas?"),
    ], practice=["e4", "e5", "e6"], minutes=4),
    G("g3", "Un poco", [
        TXT("**Un poco** sozinho vem depois do verbo: **sé cocinar un poco**, **hablo inglés un poco**. Antes de "
            "adjetivo: **estoy un poco cansada**. Antes de substantivo, com de: **un poco de agua** (T6)."),
        EX("s9"), EX("s3"),
        CULT("Em Madrid, quase ninguém vai de carro ao centro: é difícil **aparcar** e o metrô chega a todo lugar. "
             "Muitos madrilenhos usam a bicicleta pública da cidade ou vão **a pie**."),
    ], practice=["e7", "e13"], minutes=3),
]

sentences = [
    S("s1", "¿Sabes conducir, Júlia?", "Você sabe dirigir, Júlia?"),
    S("s2", "Sí, pero no tengo el carné de conducir español.", "Sei, mas não tenho a carteira de motorista espanhola."),
    S("s3", "En el centro es muy difícil aparcar.", "No centro é muito difícil estacionar."),
    S("s4", "Mateo sabe montar en bicicleta.", "O Mateo sabe andar de bicicleta."),
    S("s5", "¿Me puedes ayudar?", "Você pode me ajudar?"),
    S("s6", "¿Me prestas tu bicicleta?", "Você me empresta a sua bicicleta?"),
    S("s7", "¿Puedo usar tu ordenador?", "Posso usar o seu computador?"),
    S("s8", "¡Claro! Por supuesto.", "Claro! Com certeza."),
    S("s9", "Sé cocinar un poco.", "Sei cozinhar um pouco."),
    S("s10", "Hoy no puedo conducir: estoy muy cansado.", "Hoje não posso dirigir: estou muito cansado."),
    S("s11", "¿Conduces tú o conduzco yo?", "Você dirige ou eu dirijo?"),
]

situations = [
    SIT("d1", "Uma visita em Toledo",
        "Quinta, 12 de novembro, no escritório. O Javier e a Júlia vão ver uma casa em Toledo no dia seguinte.",
        ["javier", "julia"], [
            L("d1-1", "javier", "Júlia, mañana tenemos que ver una casa en Toledo. ¿Sabes conducir?",
              "Júlia, amanhã temos que ver uma casa em Toledo. Você sabe dirigir?"),
            L("d1-2", "julia", "Sí, sé conducir, pero no tengo el carné de conducir español.",
              "Sei, sei dirigir, mas não tenho a carteira de motorista espanhola.",
              note="A Júlia quase disse ✗ Sé dirigir. O carro se conduce; dirigir é dirigir uma empresa."),
            L("d1-3", "javier", "No pasa nada. Conduzco yo.", "Não tem problema. Eu dirijo."),
            L("d1-4", "julia", "¿Puedo usar tu ordenador esta tarde?", "Posso usar o seu computador hoje à tarde?"),
            L("d1-5", "javier", "¡Claro! Por supuesto.", "Claro! Com certeza."),
            L("d1-6", "julia", "Gracias. ¿Y en Toledo es fácil aparcar?", "Obrigada. E em Toledo é fácil estacionar?"),
            L("d1-7", "javier", "No, en el centro es muy difícil. Pero sé dónde aparcar.", "Não, no centro é muito difícil. Mas eu sei onde estacionar."),
        ], minutes=3),
    SIT("d2", "A bicicleta do Mateo",
        "Quinta, 12 de novembro, à noite, no bar. O Thiago quer passear de bicicleta no sábado.",
        ["thiago", "mateo"], [
            L("d2-1", "thiago", "Mateo, ¿me prestas tu bicicleta el sábado?", "Mateo, você me empresta a sua bicicleta no sábado?"),
            L("d2-2", "mateo", "¡Claro! ¿Sabes montar en bicicleta?", "Claro! Você sabe andar de bicicleta?"),
            L("d2-3", "thiago", "Sí, un poco.", "Sei, um pouco."),
            L("d2-4", "mateo", "¿Y sabes nadar?", "E você sabe nadar?"),
            L("d2-5", "thiago", "No, no sé nadar, pero sé jugar al fútbol.", "Não, não sei nadar, mas sei jogar futebol."),
            L("d2-6", "mateo", "El domingo jugamos juntos, ¿vale?", "No domingo a gente joga junto, tá?"),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual verbo completa? (habilidade)", "¿___ conducir?", ["Sabes", "Puedes", "Conoces"], 0,
       "Habilidade aprendida: saber."),
    MC("e2", "grammar", "Qual verbo completa? (hoje não é possível)", "Hoy no ___ conducir: estoy muy cansado.",
       ["puedo", "sé", "conozco"], 0, "Possibilidade agora: poder."),
    FB("e3", "grammar", "Complete com conducir (yo).", "¿Conduces tú o [[a]] yo?", {"a": ["conduzco"]},
       "Conducir: yo conduzco."),
    MC("e4", "vocabulary", "Como se pede \"Você me empresta a sua bicicleta?\"", "Você me empresta a sua bicicleta?",
       ["¿Me prestas tu bicicleta?", "¿Me empresta tu bicicleta?", "¿Me usas tu bicicleta?"], 0),
    MC("e5", "grammar", "Como se pede permissão para usar o computador?", "Posso usar o seu computador?",
       ["¿Puedo usar tu ordenador?", "¿Sé usar tu ordenador?", "¿Puedes usar mi ordenador?"], 0),
    FB("e6", "vocabulary", "Complete a resposta: \"Com certeza.\"", "Por [[a]].", {"a": ["supuesto"]}),
    MC("e7", "vocabulary", "Qual frase está certa: \"Sei cozinhar um pouco.\"", "Sei cozinhar um pouco.",
       ["Sé cocinar un poco.", "Sé cocinar un poco de.", "Sé cocinar poco un."], 0),
    LIS("e8", "Ouça e escolha o que foi dito.", "s3", "choose_text",
        ["En el centro es muy difícil aparcar.", "En el centro es muy fácil aparcar.", "En el centro es muy difícil conducir."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s6", "choose_translation",
        ["Você me empresta a sua bicicleta?", "Você me ajuda com a bicicleta?", "Você sabe andar de bicicleta?"], 0),
    ORD("e10", "Monte a frase.", "s2"),
    LIS("e11", "Ouça e escreva a frase.", "s5", "dictation", accept=["¿Me puedes ayudar?"]),
    MC("e12", "vocabulary", "Em espanhol, aparcar é…", "aparcar", ["estacionar", "parar de vez", "consertar"], 0),
    MC("e13", "vocabulary", "Como se diz \"a carteira de motorista\"?", "a carteira de motorista",
       ["el carné de conducir", "la cartera de conducir", "el pasaporte"], 0, "La cartera é a carteira de dinheiro."),
]

LESSON = LESSON(
    "basico-t9-l3", "basico-t9", "Sé nadar / ¿Puedo…?",
    "Saber × poder + infinitivo, pedidos e favores (¿Puedo…?, ¿Me prestas…?), ¡Claro!, por supuesto e un poco.",
    ["Diferenciar saber (habilidade) de poder (possibilidade)", "Pedir permissão e favores",
     "Aceitar com ¡Claro! e por supuesto", "Usar un poco depois do verbo"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
