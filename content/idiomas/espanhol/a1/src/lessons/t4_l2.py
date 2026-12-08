from common import *

FORMS = ""

vocabulary = [
    V("v-lunes", "el lunes", "a segunda-feira", "subst. m.", "/el ˈlunes/", ["s1"],
      note="Os dias são masculinos e se escrevem com minúscula. Plural igual: los lunes."),
    V("v-martes", "el martes", "a terça-feira", "subst. m.", "/el ˈmaɾtes/", ["s6"]),
    V("v-miercoles", "el miércoles", "a quarta-feira", "subst. m.", "/el ˈmjeɾkoles/", ["s12"],
      note="Com acento e ditongo: miér-co-les."),
    V("v-jueves", "el jueves", "a quinta-feira", "subst. m.", "/el ˈxwebes/", ["s6"],
      note="O **j** soa /x/ e o **v** soa /b/: /ˈxwebes/."),
    V("v-viernes", "el viernes", "a sexta-feira", "subst. m.", "/el ˈbjeɾnes/", ["s1"]),
    V("v-sabado", "el sábado", "o sábado", "subst. m.", "/el ˈsabado/", ["s2"]),
    V("v-domingo", "el domingo", "o domingo", "subst. m.", "/el doˈminɡo/", ["s3"]),
    V("v-fin-de-semana", "el fin de semana", "o fim de semana", "subst. m.", "/el ˈfin de seˈmana/", ["s4"],
      note="Na Espanha, sem preposição: el fin de semana (este fim de semana) e los fines de semana (todos)."),
    V("v-trabajar", "trabajar", "trabalhar", "verbo", "/tɾabaˈxaɾ/", ["s1"], note="Regular: trabajo, trabajas, trabaja…"),
    V("v-estudiar", "estudiar", "estudar", "verbo", "/estuˈdjaɾ/", ["s6"], note="Regular: estudio, estudias…"),
    V("v-hablar", "hablar", "falar", "verbo", "/aˈblaɾ/", ["s8"],
      note="O **h** é mudo. Falar um idioma: hablar español (sem artigo)."),
    V("v-descansar", "descansar", "descansar", "verbo", "/deskanˈsaɾ/", ["s2"]),
]

grammar = [
    G("g1", "O presente dos verbos em -ar", [
        TXT("Os verbos regulares em **-ar** perdem o -ar e ganham uma terminação para cada pessoa:"),
        TAB(["Pessoa", "trabajar", "hablar"], [
            ["yo", "trabajo", "hablo"],
            ["tú", "trabajas", "hablas"],
            ["él, ella, usted", "trabaja", "habla"],
            ["nosotros, nosotras", "trabajamos", "hablamos"],
            ["vosotros, vosotras", "trabajáis", "habláis"],
            ["ellos, ellas, ustedes", "trabajan", "hablan"],
        ]),
        TXT("Como no verbo ser, o pronome sujeito quase sempre fica de fora: **Trabajo en Madrid.** A partir de agora, "
            "todo verbo regular em -ar que você aprendeu (bajar, girar, cruzar) segue esta tabela."),
        EX("s1"), EX("s5"), EX("s10"), EX("s11"),
        WARN("✗ Yo trabaja. → ✓ Yo trabajo.\n\n"
             "✗ Trabalho en Madrid. → ✓ Trabajo en Madrid.\n\n"
             "✗ Nosotros trabajan. → ✓ Nosotros trabajamos."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Os dias da semana", [
        TXT("Os dias são **masculinos**, com **minúscula** e **sem preposição**:\n\n"
            "- **el lunes**: nesta segunda (uma vez);\n"
            "- **los lunes**: às segundas (toda semana);\n"
            "- **de lunes a viernes**: de segunda a sexta;\n"
            "- **el fin de semana**: no fim de semana."),
        EX("s2"), EX("s3"), EX("s4"), EX("s12"),
        WARN("✗ Trabajo en el lunes. → ✓ Trabajo el lunes.\n\n"
             "✗ Descanso en el fin de semana. → ✓ Descanso el fin de semana.\n\n"
             "✗ Hoy es Lunes. → ✓ Hoy es lunes."),
        TIP("Pronúncia: **jueves** tem o /x/ do j e o /b/ do v; **miércoles** leva acento no é. E sem \"feira\": "
            "em espanhol, os dias têm nome próprio, como o sábado e o domingo do português."),
    ], practice=["e4", "e5", "e6"], minutes=5),
    G("g3", "Falar idiomas", [
        TXT("Com **hablar**, o idioma vem sem artigo: **Hablo español y portugués.** Para perguntar: "
            "**¿Hablas español?**"),
        EX("s7"), EX("s8"),
        CULT("Na Espanha, muitas lojas e escritórios abrem de manhã, fecham para o almoço e reabrem à tarde, de segunda "
             "a sábado. No domingo, quase tudo fecha, menos bares, restaurantes e algumas lojas do centro."),
    ], practice=["e7", "e12"], minutes=3),
]

sentences = [
    S("s1", "Trabajo de lunes a viernes.", "Trabalho de segunda a sexta."),
    S("s2", "El sábado descanso.", "No sábado eu descanso."),
    S("s3", "Los domingos no trabajo.", "Aos domingos não trabalho."),
    S("s4", "¿Trabajas el fin de semana?", "Você trabalha no fim de semana?"),
    S("s5", "Lucía trabaja en el hospital.", "Lucía trabalha no hospital."),
    S("s6", "Estudiamos español los martes y los jueves.", "Estudamos espanhol às terças e quintas."),
    S("s7", "¿Hablas portugués, Mateo?", "Você fala português, Mateo?"),
    S("s8", "Hablo español y portugués.", "Falo espanhol e português."),
    S("s9", "Mateo trabaja y estudia.", "Mateo trabalha e estuda."),
    S("s10", "¿Vosotros trabajáis el sábado?", "Vocês trabalham no sábado?"),
    S("s11", "Ellos descansan el domingo.", "Eles descansam no domingo."),
    S("s12", "Hoy es miércoles.", "Hoje é quarta-feira."),
]

situations = [
    SIT("d1", "A semana do Mateo",
        "No bar, a Júlia e o Mateo falam da semana de trabalho de cada um.",
        ["mateo", "julia"], [
            L("d1-1", "mateo", "Júlia, ¿trabajas el sábado?", "Júlia, você trabalha no sábado?"),
            L("d1-2", "julia", "No, trabajo de lunes a viernes. ¿Y tú?", "Não, trabalho de segunda a sexta. E você?"),
            L("d1-3", "mateo", "Yo trabajo de martes a domingo. El lunes descanso.",
              "Eu trabalho de terça a domingo. Na segunda eu descanso."),
            L("d1-4", "julia", "¿Y estudias también?", "E você também estuda?"),
            L("d1-5", "mateo", "Sí, estudio los lunes por la tarde.", "Sim, estudo às segundas à tarde."),
            L("d1-6", "julia", "¡Trabajas mucho!", "Você trabalha muito!"),
        ]),
    SIT("d2", "Português ou espanhol?",
        "No escritório, o Javier pergunta à Júlia sobre os idiomas que ela fala.",
        ["javier", "julia"], [
            L("d2-1", "javier", "Júlia, ¿hablas portugués con tu familia?", "Júlia, você fala português com a sua família?"),
            L("d2-2", "julia", "Sí, hablo portugués con mi familia y español en la oficina.",
              "Sim, falo português com a minha família e espanhol no escritório."),
            L("d2-3", "javier", "¿Y Thiago? ¿Habla español?", "E o Thiago? Fala espanhol?"),
            L("d2-4", "julia", "Sí. Thiago estudia español los sábados.", "Fala. O Thiago estuda espanhol aos sábados."),
            L("d2-5", "javier", "¡Muy bien!", "Muito bem!"),
        ]),
]

exercises = [
    FB("e1", "grammar", "Complete com trabajar (yo).", "[[a]] en Madrid.", {"a": ["Trabajo"]}),
    FB("e2", "grammar", "Complete com estudiar (nosotros).", "[[a]] español.", {"a": ["Estudiamos"]}),
    FB("e3", "grammar", "Complete com hablar (vosotros).", "¿[[a]] portugués?", {"a": ["Habláis"]}),
    MC("e4", "grammar", "Escolha a frase certa: \"Trabalho na segunda.\"", "na segunda",
       ["Trabajo el lunes.", "Trabajo en el lunes.", "Trabajo en lunes."], 0, "Dias sem preposição: el lunes."),
    MC("e5", "grammar", "Como se diz \"às segundas\" (toda semana)?", "às segundas",
       ["los lunes", "el lunes", "en los lunes"], 0, "Todo lunes: los lunes."),
    MC("e6", "vocabulary", "Qual é o dia depois do miércoles?", "miércoles → …", ["jueves", "martes", "viernes"], 0),
    MC("e7", "grammar", "Escolha a frase certa: \"Falo espanhol.\"", "Falo espanhol.",
       ["Hablo español.", "Hablo el español.", "Falo español."], 0, "Hablar + idioma, sem artigo."),
    LIS("e8", "Ouça e escolha o que foi dito.", "s6", "choose_text",
        ["Estudiamos español los martes y los jueves.", "Estudiamos español los martes y los viernes.",
         "Estudian español los martes y los jueves."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s3", "choose_translation",
        ["Aos domingos não trabalho.", "No domingo eu descanso.", "Aos sábados não trabalho."], 0),
    ORD("e10", "Monte a frase.", "s1"),
    LIS("e11", "Ouça e escreva a frase.", "s12", "dictation", accept=["Hoy es miércoles."]),
    MC("e12", "grammar", "Qual forma combina com ellos?", "ellos ___", ["trabajan", "trabaja", "trabajáis"], 0),
    MC("e13", "grammar", "Escolha a frase certa.", "Hoje é segunda-feira.",
       ["Hoy es lunes.", "Hoy es Lunes.", "Hoy es el lunes-feria."], 0, "Dias com minúscula e sem \"feira\"."),
]

LESSON = LESSON(
    "basico-t4-l2", "basico-t4", "Dias da semana e verbos em -ar",
    "Conjugue os verbos regulares em -ar, diga os dias sem preposição e fale dos idiomas.",
    ["Conjugar os verbos em -ar no presente", "Dizer os dias da semana", "Usar el lunes e los lunes",
     "Dizer que idiomas você fala"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
