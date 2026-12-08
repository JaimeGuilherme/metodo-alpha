from common import *

FORMS = "hermanos hijos"

vocabulary = [
    V("v-familia", "la familia", "a família", "subst. f.", "/la faˈmilja/", ["s1"],
      note="Sem acento: fa-MI-lia (em português, fa-MÍ-lia tem acento)."),
    V("v-padre", "el padre", "o pai", "subst. m.", "/el ˈpadɾe/", ["s2"],
      note="No dia a dia, também papá."),
    V("v-madre", "la madre", "a mãe", "subst. f.", "/la ˈmadɾe/", ["s3"], note="No dia a dia, também mamá."),
    V("v-padres", "los padres", "os pais (pai e mãe)", "subst. m.", "/los ˈpadɾes/", ["s4"],
      note="Masculino plural para pai e mãe juntos. Na América também se ouve mis papás."),
    V("v-hermano", "el hermano, la hermana", "o irmão, a irmã", "subst.", "/el eɾˈmano, la eɾˈmana/", ["s6"],
      note="O **h** é mudo: /eɾˈmano/."),
    V("v-hijo", "el hijo, la hija", "o filho, a filha", "subst.", "/el ˈixo, la ˈixa/", ["s8"],
      note="O **h** é mudo e o **j** é forte: /ˈixo/."),
    V("v-abuelo", "el abuelo, la abuela", "o avô, a avó", "subst.", "/el aˈbwelo, la aˈbwela/", ["s9"]),
    V("v-marido", "el marido", "o marido", "subst. m.", "/el maˈɾido/", ["s13"], note="Também se diz el esposo."),
    V("v-mujer", "la mujer", "a mulher; a esposa", "subst. f.", "/la muˈxeɾ/", ["s12"],
      note="Mi mujer = minha esposa (muito comum na Espanha). Também se diz la esposa."),
    V("v-tio", "el tío, la tía", "o tio, a tia", "subst.", "/el ˈtio, la ˈtia/", ["s10"],
      note="Na Espanha, tío e tía também são gíria para \"cara\" e \"mina\" entre jovens."),
    V("v-primo", "el primo, la prima", "o primo, a prima", "subst.", "/el ˈpɾimo, la ˈpɾima/", ["s11"]),
    V("v-nieto", "el nieto, la nieta", "o neto, a neta", "subst.", "/el ˈnjeto, la ˈnjeta/", ["s14"],
      note="Com ditongo **ie**: nieto, não \"neto\"."),
]

grammar = [
    G("g1", "A família com os possessivos", [
        TXT("A família vem com os possessivos da lição anterior: **mi padre**, **mis padres**, **tu hermana**, "
            "**su hijo**. E com **de** + nome: **la mujer de Javier**."),
        EX("s1"), EX("s2"), EX("s3"), EX("s10"), EX("s11"),
        TIP("Foco de pronúncia: o **j** de **hijo**, **hija** e **mujer** é um som raspado na garganta, /x/, "
            "parecido com o \"rr\" carioca, porém mais forte. Já o **h** de **hijo** e **hermano** é mudo. "
            "Então **hijo** soa /ˈixo/: sem o h e com o j forte."),
        WARN("✗ Mis pais son de Salvador. → ✓ Mis padres son de Salvador.\n\n"
             "✗ Los mis padres. → ✓ Mis padres.\n\n"
             "Pais é **padres**; e o possessivo não leva artigo."),
    ], practice=["e5", "e8"], minutes=5),
    G("g2", "O masculino plural para homens e mulheres", [
        TXT("Como em português, o masculino plural junta homens e mulheres:"),
        TAB(["Palavra", "Pode significar"], [
            ["los padres", "o pai e a mãe"],
            ["los hermanos", "os irmãos (ou irmãos e irmãs)"],
            ["los hijos", "os filhos (ou filhos e filhas)"],
            ["los abuelos", "os avós"],
            ["los tíos", "os tios (ou tios e tias)"],
        ]),
        EX("s4"), EX("s9"), EX("s15"),
    ], practice=["e1", "e2", "e3", "e4"], minutes=4),
    G("g3", "¿Tienes hermanos?", [
        TXT("Para perguntar e responder sobre a família, use **tener**: **¿Tienes hermanos?** "
            "**Sí, tengo una hermana.** / **No, no tengo hermanos.**"),
        EX("s5"), EX("s6"), EX("s8"), EX("s14"),
        CULT("Na Espanha, os filhos recebem os dois apellidos: o primeiro do pai e o primeiro da mãe. Os "
             "netos de doña Carmen, por exemplo, têm o apellido do pai e, em segundo lugar, o da mãe, Elena."),
    ], practice=["e6", "e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "Esta es mi familia.", "Esta é a minha família."),
    S("s2", "Mi padre se llama Roberto y es médico.", "Meu pai se chama Roberto e é médico."),
    S("s3", "Mi madre se llama Sonia. Es profesora.", "Minha mãe se chama Sonia. É professora."),
    S("s4", "Mis padres son de Salvador.", "Meus pais são de Salvador."),
    S("s5", "¿Tienes hermanos?", "Você tem irmãos?"),
    S("s6", "Sí, tengo una hermana, Bruna.", "Sim, tenho uma irmã, a Bruna."),
    S("s7", "Bruna tiene diecinueve años y es estudiante.", "Bruna tem dezenove anos e é estudante."),
    S("s8", "No, no tengo hijos.", "Não, não tenho filhos."),
    S("s9", "Mis abuelos son brasileños.", "Meus avós são brasileiros."),
    S("s10", "Mi tía es la hermana de mi madre.", "Minha tia é a irmã da minha mãe."),
    S("s11", "Mi primo es el hijo de mi tío.", "Meu primo é o filho do meu tio."),
    S("s12", "La mujer de Javier se llama Ana.", "A esposa do Javier se chama Ana."),
    S("s13", "El marido de Carmen se llama Antonio.", "O marido da Carmen se chama Antonio."),
    S("s14", "Carmen tiene dos nietos.", "Carmen tem dois netos."),
    S("s15", "Tengo dos hermanos: un hermano y una hermana.", "Tenho dois irmãos: um irmão e uma irmã."),
]

situations = [
    SIT("d1", "A foto da família da Júlia",
        "Na sala, Júlia mostra à Lucía uma foto da família, que ficou em Salvador.",
        ["lucia", "julia"], [
            L("d1-1", "lucia", "¿Es tu familia, Júlia?", "É a sua família, Júlia?"),
            L("d1-2", "julia", "Sí. Estos son mis padres, Roberto y Sonia.", "É. Estes são os meus pais, Roberto e Sonia."),
            L("d1-3", "lucia", "¿Y esta chica?", "E esta moça?"),
            L("d1-4", "julia", "Es mi hermana, Bruna. Tiene diecinueve años.", "É a minha irmã, Bruna. Tem dezenove anos."),
            L("d1-5", "lucia", "¿Y él?", "E ele?"),
            L("d1-6", "julia", "Es mi abuelo. ¿Y tú? ¿Tienes hermanos?", "É o meu avô. E você? Tem irmãos?"),
            L("d1-7", "lucia", "Sí, tengo un hermano, Sergio.", "Tenho, tenho um irmão, o Sergio."),
            L("d1-8", "julia", "¿Cuántos años tiene Sergio?", "Quantos anos o Sergio tem?"),
            L("d1-9", "lucia", "Tiene veinticinco.", "Tem vinte e cinco."),
        ]),
    SIT("d2", "A família do Mateo",
        "No bar, Júlia pergunta ao Mateo sobre a família dele, que mora na Colômbia.",
        ["julia", "mateo"], [
            L("d2-1", "julia", "Mateo, ¿tu familia es de Bogotá?", "Mateo, a sua família é de Bogotá?"),
            L("d2-2", "mateo", "Sí, mis padres y mis hermanas son de Bogotá.", "Sim, meus pais e minhas irmãs são de Bogotá."),
            L("d2-3", "julia", "¿Tienes hermanas?", "Você tem irmãs?"),
            L("d2-4", "mateo", "Sí, tengo dos hermanas: Camila y Sofía.", "Tenho, tenho duas irmãs: Camila e Sofía."),
            L("d2-5", "julia", "¿Y tus abuelos?", "E os seus avós?"),
            L("d2-6", "mateo", "Mis abuelos también son de Bogotá.", "Meus avós também são de Bogotá."),
        ]),
]

exercises = [
    MC("e1", "vocabulary", "Como se diz \"pai e mãe\" juntos?", "pai e mãe",
       ["los padres", "los parientes", "los pais"], 0, "Pai e mãe = los padres. Los parientes são os parentes."),
    MC("e2", "vocabulary", "Complete: a irmã da minha mãe é minha…", "La hermana de mi madre es mi…",
       ["tía", "prima", "abuela"], 0),
    MC("e3", "vocabulary", "Complete: o filho do meu tio é meu…", "El hijo de mi tío es mi…",
       ["primo", "nieto", "hermano"], 0),
    MC("e4", "vocabulary", "Para doña Carmen, os filhos da filha dela são…", "Pablo y Marta",
       ["sus nietos", "sus hijos", "sus primos"], 0, "Os filhos dos filhos são los nietos."),
    FB("e5", "vocabulary", "Complete: \"Meus pais são de Salvador.\"", "Mis [[a]] son de Salvador.", {"a": ["padres"]}),
    FB("e6", "grammar", "Pergunte se a pessoa tem irmãos.", "¿Tienes [[a]]?", {"a": ["hermanos"]}),
    MC("e7", "grammar", "Uma pessoa tem um irmão e uma irmã. Como ela diz isso?", "um irmão e uma irmã",
       ["Tengo dos hermanos.", "Tengo dos hermanas.", "Tengo un hermanos."], 0,
       "O masculino plural junta homens e mulheres: dos hermanos."),
    MC("e8", "phonetic", "Como soa o h de hijo?", "hijo", ["É mudo", "Como o r de rato", "Como o h do inglês"], 0,
       "O h é sempre mudo; o som forte de hijo vem do j."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s2", "choose_text",
        ["Mi padre se llama Roberto y es médico.", "Mi padre se llama Roberto y es profesor.",
         "Mi madre se llama Sonia y es médica."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s10", "choose_translation",
        ["Minha tia é a irmã da minha mãe.", "Minha prima é a filha da minha tia.", "Minha avó é a mãe da minha mãe."], 0),
    ORD("e11", "Monte a frase.", "s13"),
    LIS("e12", "Ouça e escreva a frase.", "s14", "dictation", accept=["Carmen tiene dos nietos."]),
    MC("e13", "vocabulary", "Na Espanha, o que quer dizer \"mi mujer\"?", "mi mujer",
       ["minha esposa", "minha mãe", "minha filha"], 0, "Mi mujer = minha esposa (também la esposa)."),
]

LESSON = LESSON(
    "basico-t2-l5", "basico-t2", "Família",
    "Apresente a família com os possessivos, use o masculino plural e pergunte ¿Tienes hermanos?",
    ["Nomear os membros da família", "Usar o masculino plural para homens e mulheres",
     "Perguntar e responder com tener", "Pronunciar o j e o h de hijo"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
