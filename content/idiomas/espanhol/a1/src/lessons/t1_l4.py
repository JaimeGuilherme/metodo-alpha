from common import *

FORMS = ("nosotros nosotras somos vosotros vosotras sois ellos ellas ustedes son de dónde "
         "brasileños brasileñas españoles españolas portugueses portuguesas colombianos colombianas "
         "mexicanos mexicanas")

vocabulary = [
    V("v-pais", "el país", "o país", "subst. m.", "/el paˈis/", ["s13"],
      note="Plural: los países.", forms=["países"]),
    V("v-de-donde-eres", "¿De dónde eres?", "De onde você é?", "expressão", "/de ˈdonde ˈeɾes/", ["s1"],
      note="Com usted: ¿De dónde es usted?"),
    V("v-brasil", "Brasil", "Brasil", "subst. próprio", "/bɾaˈsil/", ["s2"],
      note="Sem artigo: Soy de Brasil. O **l** final é claro (a língua toca atrás dos dentes) e não vira \"u\".",
      basis="país/nacionalidade"),
    V("v-brasileno", "brasileño, brasileña", "brasileiro, brasileira", "adj.", "/bɾasiˈleɲo, bɾasiˈleɲa/", ["s3"],
      note="Na América, também se ouve **brasilero**; na Espanha, diga **brasileño**.",
      forms=["brasileño", "brasileña"], basis="país/nacionalidade"),
    V("v-espana", "España", "Espanha", "subst. próprio", "/esˈpaɲa/", ["s5"], basis="país/nacionalidade"),
    V("v-espanol", "español, española", "espanhol, espanhola; o idioma espanhol", "adj.",
      "/espaˈɲol, espaˈɲola/", ["s4"],
      note="**El español** também é o nome do idioma, com minúscula.",
      forms=["español", "española"], basis="país/nacionalidade"),
    V("v-portugal", "Portugal", "Portugal", "subst. próprio", "/poɾtuˈɡal/", ["s15"], basis="país/nacionalidade"),
    V("v-portugues", "portugués, portuguesa", "português, portuguesa; o idioma português", "adj.",
      "/poɾtuˈɡes, poɾtuˈɡesa/", ["s14"],
      note="O masculino tem acento (portugués); o feminino, não (portuguesa).",
      forms=["portugués", "portuguesa", "portugueses", "portuguesas"], basis="país/nacionalidade"),
    V("v-colombia", "Colombia", "Colômbia", "subst. próprio", "/koˈlombja/", ["s16"], basis="país/nacionalidade"),
    V("v-colombiano", "colombiano, colombiana", "colombiano, colombiana", "adj.",
      "/kolomˈbjano, kolomˈbjana/", ["s7"], forms=["colombiano", "colombiana"], basis="país/nacionalidade"),
    V("v-mexico", "México", "México", "subst. próprio", "/ˈmexiko/", ["s17"],
      note="Aqui o **x** soa como o **j** espanhol, /x/: é uma grafia antiga que o país manteve.",
      basis="país/nacionalidade"),
    V("v-mexicano", "mexicano, mexicana", "mexicano, mexicana", "adj.", "/mexiˈkano, mexiˈkana/", ["s8"],
      forms=["mexicano", "mexicana"], basis="país/nacionalidade"),
]

grammar = [
    G("g1", "O verbo ser completo", [
        TAB(["Pessoa", "ser"], [
            ["yo (eu)", "soy"],
            ["tú (você)", "eres"],
            ["él, ella, usted", "es"],
            ["nosotros, nosotras (nós)", "somos"],
            ["vosotros, vosotras (vocês, informal)", "sois"],
            ["ellos, ellas, ustedes", "son"],
        ]),
        TXT("No plural, a Espanha tem duas formas de dizer \"vocês\":\n\n"
            "- **vosotros** (só homens ou grupo misto) e **vosotras** (só mulheres): informal, com amigos e "
            "colegas.\n"
            "- **ustedes**: formal, com pessoas que você trataria por usted. O verbo vai na 3ª pessoa: "
            "ustedes **son**."),
        EX("s9"), EX("s10"), EX("s11"), EX("s12"),
        WARN("✗ Ustedes sois de Madrid. → ✓ Ustedes son de Madrid.\n\n"
             "✗ Vosotros son de Madrid. → ✓ Vosotros sois de Madrid.\n\n"
             "Ustedes combina com **son**; vosotros, com **sois**."),
        CULT("América: lá, **ustedes** é o único plural de \"vocês\", para amigos ou desconhecidos; vosotros "
             "não se usa. Na Argentina e no Uruguai existe ainda o **voseo**: no lugar de tú eres, dizem "
             "**vos sos**. Por enquanto, basta reconhecer."),
    ], practice=["e1", "e2", "e3", "e11", "e12"], minutes=6),
    G("g2", "¿De dónde eres? Soy de…", [
        TXT("Para perguntar a origem: **¿De dónde eres?** (tú) ou **¿De dónde es usted?** (usted). "
            "Para responder: **soy de** + país ou cidade."),
        PAT("Origem", ("Soy de", None), ("país ou cidade", "lugar")),
        EX("s1"), EX("s2"), EX("s3"),
        TXT("Para negar, coloque **no** antes do verbo: **No soy de España.**"),
        EX("s5"), EX("s6"),
        WARN("✗ Soy del Brasil. → ✓ Soy de Brasil.\n\n"
             "✗ Soy de el Brasil. → ✓ Soy de Brasil.\n\n"
             "Em português dizemos \"do Brasil\", mas em espanhol Brasil, España, Colombia e México não "
             "levam artigo."),
    ], practice=["e4", "e7", "e8"], minutes=5),
    G("g3", "Gênero e número das nacionalidades", [
        TXT("A nacionalidade concorda com a pessoa: masculino ou feminino, singular ou plural."),
        TAB(["Masculino", "Feminino", "Plural masc.", "Plural fem."], [
            ["brasileño", "brasileña", "brasileños", "brasileñas"],
            ["español", "española", "españoles", "españolas"],
            ["portugués", "portuguesa", "portugueses", "portuguesas"],
            ["colombiano", "colombiana", "colombianos", "colombianas"],
            ["mexicano", "mexicana", "mexicanos", "mexicanas"],
        ]),
        TXT("Terminada em **-o**: troque por **-a**. Terminada em consoante (**español**, **portugués**): "
            "acrescente **-a** no feminino; nesse caso, o acento do masculino desaparece (portugués → "
            "portuguesa). No plural, acrescente **-s** depois de vogal e **-es** depois de consoante."),
        EX("s4"), EX("s7"), EX("s14"),
        TIP("Nacionalidades e idiomas se escrevem com **minúscula**, como em português: español, brasileña. "
            "E o **ñ** soa como o nh: Espa**ñ**a, brasile**ñ**o."),
    ], practice=["e5", "e6", "e10"], minutes=5),
]

sentences = [
    S("s1", "¿De dónde eres?", "De onde você é?"),
    S("s2", "Soy de Brasil.", "Sou do Brasil."),
    S("s3", "Soy brasileña, de Salvador.", "Sou brasileira, de Salvador."),
    S("s4", "Lucía es española, de Madrid.", "Lucía é espanhola, de Madrid."),
    S("s5", "No, no soy de España.", "Não, não sou da Espanha."),
    S("s6", "No soy española. Soy brasileña.", "Não sou espanhola. Sou brasileira."),
    S("s7", "Mateo es colombiano, de Bogotá.", "Mateo é colombiano, de Bogotá."),
    S("s8", "¿Es usted mexicano?", "O senhor é mexicano?", register="polite"),
    S("s9", "Júlia y Thiago son brasileños.", "Júlia e Thiago são brasileiros."),
    S("s10", "¿Vosotros sois de Madrid?", "Vocês são de Madrid?"),
    S("s11", "Sí, somos de Madrid.", "Sim, somos de Madrid."),
    S("s12", "Ustedes son de Portugal, ¿no?", "Os senhores são de Portugal, não é?", register="polite"),
    S("s13", "¿De qué país eres?", "De que país você é?"),
    S("s14", "Ellas son portuguesas.", "Elas são portuguesas."),
    S("s15", "Nosotras somos de Portugal.", "Nós somos de Portugal."),
    S("s16", "Mateo es de Colombia.", "Mateo é da Colômbia."),
    S("s17", "¿Eres de México?", "Você é do México?"),
]

situations = [
    SIT("d1", "No bar: de onde vocês são?",
        "No fim da tarde, Júlia e Lucía tomam algo no bar da esquina. Mateo puxa conversa.",
        ["mateo", "lucia", "julia"], [
            L("d1-1", "mateo", "¡Buenas tardes! ¿Vosotras sois de Madrid?", "Boa tarde! Vocês são de Madrid?"),
            L("d1-2", "lucia", "Yo sí, soy de Madrid. Júlia es de Brasil.", "Eu sim, sou de Madrid. A Júlia é do Brasil."),
            L("d1-3", "mateo", "¿De Brasil? ¿De dónde?", "Do Brasil? De onde?"),
            L("d1-4", "julia", "De Salvador. ¿Y tú? ¿De dónde eres?", "De Salvador. E você? De onde você é?"),
            L("d1-5", "mateo", "Soy colombiano, de Bogotá.", "Sou colombiano, de Bogotá."),
            L("d1-6", "julia", "¡Brasil, España y Colombia!", "Brasil, Espanha e Colômbia!"),
        ]),
    SIT("d2", "Na escada, com doña Carmen",
        "Júlia e Mateo chegam juntos ao prédio. Doña Carmen, que ainda não conhece bem os dois, usa ustedes.",
        ["carmen", "julia", "mateo"], [
            L("d2-1", "carmen", "Buenos días. ¿Ustedes son de Madrid?", "Bom dia. Vocês são de Madrid?"),
            L("d2-2", "julia", "No, no somos de Madrid. Yo soy brasileña.", "Não, não somos de Madrid. Eu sou brasileira."),
            L("d2-3", "mateo", "Y yo soy colombiano.", "E eu sou colombiano."),
            L("d2-4", "carmen", "¡Ah, Brasil y Colombia! Muy bien.", "Ah, Brasil e Colômbia! Muito bem."),
            L("d2-5", "julia", "¿Y usted? ¿Es de Madrid?", "E a senhora? É de Madrid?"),
            L("d2-6", "carmen", "Sí, soy de Madrid.", "Sim, sou de Madrid."),
        ]),
]

exercises = [
    FB("e1", "grammar", "Complete com o verbo ser.", "Nosotros [[a]] de Brasil.", {"a": ["somos"]},
       "Nosotros somos."),
    FB("e2", "grammar", "Complete com o verbo ser.", "Vosotros [[a]] de Madrid.", {"a": ["sois"]},
       "Vosotros sois."),
    FB("e3", "grammar", "Complete com o verbo ser.", "Ustedes [[a]] de Colombia.", {"a": ["son"]},
       "Ustedes vai com a 3ª pessoa: son."),
    MC("e4", "grammar", "Escolha a frase certa.", "Sou do Brasil.",
       ["Soy de Brasil.", "Soy del Brasil.", "Soy de el Brasil."], 0,
       "Brasil não leva artigo em espanhol: soy de Brasil."),
    MC("e5", "grammar", "Lucía é mulher e nasceu em Madrid. Ela é…", "Lucía es…",
       ["española", "español", "españolo"], 0, "Feminino de español: española."),
    MC("e6", "grammar", "Qual é o feminino de portugués?", "portugués",
       ["portuguesa", "portuguésa", "portuguéza"], 0,
       "Portuguesa, sem acento: o acento do masculino desaparece no feminino."),
    LIS("e7", "Ouça e escolha o que foi dito.", "s7", "choose_text",
        ["Mateo es colombiano, de Bogotá.", "Mateo es mexicano, de México.", "Mateo es español, de Madrid."], 0),
    LIS("e8", "Ouça e escolha a tradução.", "s1", "choose_translation",
        ["De onde você é?", "Qual é o seu país?", "Como você se chama?"], 0),
    MC("e9", "vocabulary", "Como se escrevem as nacionalidades em espanhol?", "brasileña",
       ["Com letra minúscula", "Com letra maiúscula"], 0, "Como em português: com minúscula."),
    ORD("e10", "Monte a frase.", "s6"),
    MC("e11", "grammar", "Em Madrid, você fala com dois amigos. Como diz \"vocês são\"?", "vocês são",
       ["vosotros sois", "ustedes sois", "vosotros son"], 0,
       "Com amigos, na Espanha: vosotros sois. ✗ ustedes sois e ✗ vosotros son misturam as duas formas."),
    MC("e12", "grammar", "Na América Latina, como se diz \"vocês\" para um grupo de amigos?", "vocês",
       ["ustedes", "vosotros"], 0, "Na América, ustedes é o único plural de \"vocês\"."),
]

LESSON = LESSON(
    "basico-t1-l4", "basico-t1", "Países e nacionalidades",
    "Pergunte e diga de onde as pessoas são, com o verbo ser completo e as nacionalidades no feminino e no plural.",
    ["Conjugar o verbo ser em todas as pessoas", "Perguntar e dizer a origem",
     "Concordar a nacionalidade com a pessoa", "Diferenciar vosotros e ustedes"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
