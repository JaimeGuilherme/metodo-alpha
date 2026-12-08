from common import *

FORMS = forms(irregular("ir"), irregular("venir", "e>ie", "vengo"), irregular("decir", "e>i", "digo")) + " adónde"

vocabulary = [
    V("v-ir", "ir (irregular)", "ir", "verbo", "/ˈiɾ/", ["s1"],
      note=f"Presente: {conj('ir')}. Totalmente irregular. Ir a + lugar: voy a casa, voy al centro."),
    V("v-venir", "venir (e>ie; yo vengo)", "vir", "verbo", "/beˈniɾ/", ["s7"],
      note=f"Presente: {conj('venir', 'e>ie', 'vengo')}. Venir de = vir de: Vengo de la oficina."),
    V("v-decir", "decir (e>i; yo digo)", "dizer", "verbo", "/deˈθiɾ/", ["s9"],
      note=f"Presente: {conj('decir', 'e>i', 'digo')}. Decir que…: Lucía dice que sí."),
    V("v-llevar", "llevar", "levar", "verbo", "/ʝeˈbaɾ/", ["s12"],
      note="Regular: llevo, llevas, lleva… Levar para lá é llevar; trazer para cá é traer."),
    V("v-centro", "el centro", "o centro", "subst. m.", "/el ˈθentɾo/", ["s3"],
      note="Ir ao centro: ir al centro (a + el = al)."),
    V("v-fiesta", "la fiesta", "a festa", "subst. f.", "/la ˈfjesta/", ["s8"],
      note="Evento: a festa **es** en la plaza (ser + lugar, como la clase)."),
    V("v-cine", "el cine", "o cinema", "subst. m.", "/el ˈθine/", ["s4"]),
    V("v-playa", "la playa", "a praia", "subst. f.", "/la ˈplaʝa/", ["s5"],
      note="O y soa /ʝ/: pla-ya. Madrid não tem praia: a mais próxima fica a mais de três horas de carro."),
    V("v-pueblo", "el pueblo", "o povoado; a cidadezinha", "subst. m.", "/el ˈpweblo/", ["s11"],
      note="O sentido mais comum é cidade pequena do interior: Vivo en un pueblo. O sentido de povo existe, "
           "mas é menos frequente no dia a dia."),
    V("v-juntos", "juntos, juntas", "juntos, juntas", "adj.", "/ˈxuntos, ˈxuntas/", ["s13"],
      note="O j soa /x/: /ˈxuntos/."),
]

grammar = [
    G("g1", "O verbo ir e o a do destino", [
        TAB(["Pessoa", "ir"], [
            ["yo", "voy"],
            ["tú", "vas"],
            ["él, ella, usted", "va"],
            ["nosotros, nosotras", "vamos"],
            ["vosotros, vosotras", "vais"],
            ["ellos, ellas, ustedes", "van"],
        ]),
        TXT("O destino vem com **a**, e a + el vira **al**: **Voy a casa.** **Vamos al centro.** **En agosto vamos "
            "a la playa.** O meio de transporte vem com **en**: **Vamos al centro en metro.** Para perguntar o "
            "destino: **¿Adónde vas?**"),
        PAT("ir + a + lugar", ("Vamos", "ir conjugado"), ("al centro", "a + lugar"), ("en metro.", "en + transporte")),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s16"),
        WARN("✗ Voy en casa. → ✓ Voy a casa.\n\n"
             "✗ Voy a la casa. (para a sua casa) → ✓ Voy a casa.\n\n"
             "✗ Vou al centro. → ✓ Voy al centro.\n\n"
             "✗ Vamos de metro. → ✓ Vamos en metro."),
        TIP("Pronúncia: **voy** e **doy** terminam no som /i/ fechado, numa sílaba só: /boi/. Não diga \"vói\" "
            "com o abrindo como em português."),
    ], practice=["e1", "e2", "e3", "e13"], minutes=6),
    G("g2", "Venir e venir de", [
        TXT("**Venir** tem o yo em -go (**vengo**) e o e > ie nas outras formas: vienes, viene, vienen. "
            "**Venir de** diz de onde você vem: **¿De dónde vienes? Vengo de la oficina.** "
            "Para convidar: **¿Venís a la fiesta?** **¿Vienes con nosotros?**"),
        EX("s6"), EX("s7"), EX("s8"), EX("s14"),
        TXT("**Llevar** é levar daqui para lá: **Llevo la mochila a la oficina.** Com traer (T5-l4), a coisa vem "
            "para cá."),
        EX("s12"),
    ], practice=["e4", "e8", "e9", "e12"], minutes=5),
    G("g3", "Decir e ¿Cómo se dice…?", [
        TXT("**Decir** tem o yo em -go e o e > i: **digo, dices, dice, decimos, decís, dicen**. Para contar o que "
            "alguém disse: **Lucía dice que sí.** E a pergunta mais útil do estudante: **¿Cómo se dice esto en "
            "español?**"),
        EX("s9"), EX("s10"), EX("s15"),
        WARN("✗ ¿Cómo se diz esto? → ✓ ¿Cómo se dice esto?\n\n"
             "✗ Lucía diz que sí. → ✓ Lucía dice que sí."),
        CULT("Na Espanha, **las fiestas** de bairro tomam as ruas no verão; em Lavapiés, as de agosto enchem as "
             "praças de música. **El pueblo** também é palavra afetiva: muitos madrilenhos têm \"o seu pueblo\", "
             "a cidadezinha da família, onde passam as férias."),
    ], practice=["e5", "e6", "e7"], minutes=4),
]

sentences = [
    S("s1", "Voy a casa.", "Vou para casa."),
    S("s2", "¿Adónde vas?", "Aonde você vai?"),
    S("s3", "Vamos al centro en metro.", "Vamos ao centro de metrô."),
    S("s4", "Los domingos voy al cine.", "Aos domingos vou ao cinema."),
    S("s5", "En agosto vamos a la playa.", "Em agosto vamos à praia."),
    S("s6", "¿De dónde vienes?", "De onde você vem?"),
    S("s7", "Vengo de la oficina.", "Venho do escritório."),
    S("s8", "¿Venís a la fiesta?", "Vocês vêm à festa?"),
    S("s9", "Lucía dice que sí.", "A Lucía diz que sim."),
    S("s10", "¿Cómo se dice esto en español?", "Como se diz isto em espanhol?"),
    S("s11", "Vivo en un pueblo pequeño.", "Moro numa cidadezinha."),
    S("s12", "Llevo la mochila a la oficina.", "Levo a mochila para o escritório."),
    S("s13", "Vamos juntos a la fiesta.", "Vamos juntos à festa."),
    S("s14", "¿Vienes con nosotros?", "Você vem com a gente?"),
    S("s15", "Yo no digo nada.", "Eu não digo nada."),
    S("s16", "El tren va a Toledo.", "O trem vai para Toledo."),
]

situations = [
    SIT("d1", "Festa na praça",
        "Quarta à noite, no bar do Mateo. A Lucía ficou em casa descansando depois do plantão, e a Júlia janta com o Thiago. O Mateo convida os dois para a festa do bairro no sábado.",
        ["mateo", "julia", "thiago"], [
            L("d1-1", "mateo", "El sábado hay una fiesta en la plaza. ¿Venís?", "No sábado tem uma festa na praça. Vocês vêm?"),
            L("d1-2", "julia", "¿A qué hora es la fiesta?", "A que horas é a festa?"),
            L("d1-3", "mateo", "A las diez de la noche. Yo salgo del bar a las nueve y media.",
              "Às dez da noite. Eu saio do bar às nove e meia."),
            L("d1-4", "thiago", "¡Sí, voy! ¿Y Lucía viene?", "Sim, eu vou! E a Lucía vem?",
              note="O Thiago quase disse ✗ ¡Sí, vou! A 1ª pessoa de ir é voy."),
            L("d1-5", "julia", "Lucía dice que sí.", "A Lucía diz que sim."),
            L("d1-6", "mateo", "¡Muy bien! Vamos juntos.", "Muito bem! Vamos juntos."),
            L("d1-7", "thiago", "¿Y qué llevo?", "E o que eu levo?"),
            L("d1-8", "mateo", "Nada. La fiesta es en la calle.", "Nada. A festa é na rua."),
        ], minutes=3),
    SIT("d2", "Voltando para casa",
        "Sexta, sete da tarde. O Thiago e a Lucía se encontram na rua, perto da praça.",
        ["lucia", "thiago"], [
            L("d2-1", "lucia", "¡Thiago! ¿De dónde vienes?", "Thiago! De onde você vem?"),
            L("d2-2", "thiago", "Vengo del centro. ¿Y tú?", "Venho do centro. E você?"),
            L("d2-3", "lucia", "Vengo del hospital. Voy a casa.", "Venho do hospital. Vou para casa."),
            L("d2-4", "thiago", "Yo también voy a casa.", "Eu também vou para casa.",
              note="O Thiago quase disse ✗ Voy en casa. O destino vem com a: voy a casa."),
            L("d2-5", "lucia", "¿Vamos en metro?", "Vamos de metrô?"),
            L("d2-6", "thiago", "No, vamos a pie. Está cerca.", "Não, vamos a pé. É perto."),
            L("d2-7", "lucia", "Muy bien. Y mañana, ¿vamos al centro?", "Muito bem. E amanhã, vamos ao centro?"),
            L("d2-8", "thiago", "Sí, vamos juntos. Y por la noche, a la fiesta.", "Sim, vamos juntos. E à noite, à festa."),
        ], minutes=2),
]

exercises = [
    FB("e1", "grammar", "Complete com o verbo ir (yo).", "[[a]] a casa.", {"a": ["Voy"]}),
    FB("e2", "grammar", "Complete com a preposição e o artigo juntos.", "Vamos [[a]] centro en metro.", {"a": ["al"]},
       "Destino com a; a + el = al."),
    MC("e3", "grammar", "Escolha a frase certa: \"Vou para casa.\"", "Vou para casa.",
       ["Voy a casa.", "Voy en casa.", "Vou a casa."], 0,
       "Destino com a e sem artigo para a própria casa. ✗ Voy en casa é portunhol."),
    FB("e4", "grammar", "Complete com o verbo venir (tú).", "¿De dónde [[a]]?", {"a": ["vienes"]}),
    FB("e5", "grammar", "Complete com o verbo decir.", "Lucía [[a]] que sí.", {"a": ["dice"]}),
    MC("e6", "grammar", "Como perguntar: \"Como se diz isto em espanhol?\"", "Como se diz isto em espanhol?",
       ["¿Cómo se dice esto en español?", "¿Cómo se digo esto en español?", "¿Cómo se diz esto en español?"], 0),
    MC("e7", "vocabulary", "Na frase \"Vivo en un pueblo pequeño\", un pueblo é…", "Vivo en un pueblo pequeño.",
       ["uma cidadezinha", "o povo", "um bairro de Madrid"], 0),
    MC("e8", "vocabulary", "Escolha a frase certa: \"Levo a mochila para o escritório.\"",
       "Levo a mochila para o escritório.",
       ["Llevo la mochila a la oficina.", "Levo la mochila a la oficina.", "Llevo la mochila en la oficina."], 0,
       "Levar é llevar, e o destino vem com a."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s8", "choose_text",
        ["¿Venís a la fiesta?", "¿Vais a la fiesta?", "¿Venís al cine?"], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s3", "choose_translation",
        ["Vamos ao centro de metrô.", "Vamos ao cinema de metrô.", "Voltamos do centro de metrô."], 0),
    ORD("e11", "Monte a frase.", "s13"),
    LIS("e12", "Ouça e escreva a pergunta.", "s6", "dictation", accept=["¿De dónde vienes?"]),
    MC("e13", "grammar", "Qual forma completa? \"Los domingos ___ al cine.\"", "Los domingos ___ al cine.",
       ["voy", "vou", "vo"], 0),
]

LESSON = LESSON(
    "basico-t5-l5", "basico-t5", "Ir, venir e decir",
    "O verbo ir com a + lugar, venir de, decir e a pergunta ¿Cómo se dice…?",
    ["Conjugar ir, venir e decir", "Dizer aonde você vai com a + lugar e en + transporte",
     "Dizer de onde você vem e convidar", "Perguntar como se diz uma palavra"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
