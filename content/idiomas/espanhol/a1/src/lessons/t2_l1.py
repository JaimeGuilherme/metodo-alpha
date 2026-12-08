from common import *

FORMS = "dedica"

vocabulary = [
    V("v-a-que-te-dedicas", "¿A qué te dedicas?", "Qual é a sua profissão?; Você trabalha com quê?", "expressão",
      "/a ˈke te deˈdikas/", ["s1"],
      note="Com usted: ¿A qué se dedica usted? Também se ouve ¿En qué trabajas?"),
    V("v-trabajo", "el trabajo", "o trabalho", "subst. m.", "/el tɾaˈbaxo/", ["s8"],
      note="O **j** soa /x/, um som de garganta, mais forte que o \"rr\" de carro no Rio."),
    V("v-estudiante", "el estudiante, la estudiante", "o estudante, a estudante", "subst.",
      "/el estuˈdjante, la estuˈdjante/", ["s13"], note="Termina em -e: a mesma forma para os dois gêneros."),
    V("v-profesor", "el profesor, la profesora", "o professor, a professora", "subst.",
      "/el pɾofeˈsoɾ, la pɾofeˈsoɾa/", ["s11"]),
    V("v-medico", "el médico, la médica", "o médico, a médica", "subst.", "/el ˈmediko, la ˈmedika/", ["s7"]),
    V("v-enfermero", "el enfermero, la enfermera", "o enfermeiro, a enfermeira", "subst.",
      "/el enfeɾˈmeɾo, la enfeɾˈmeɾa/", ["s4"]),
    V("v-arquitecto", "el arquitecto, la arquitecta", "o arquiteto, a arquiteta", "subst.",
      "/el aɾkiˈtekto, la aɾkiˈtekta/", ["s2"], note="Com **c** antes do t: arqui**tec**to."),
    V("v-camarero", "el camarero, la camarera", "o garçom, a garçonete", "subst.",
      "/el kamaˈɾeɾo, la kamaˈɾeɾa/", ["s5"],
      note="Não confunda com o *camareiro* do português (quem arruma os quartos do hotel). "
           "América: el mesero (México), el mozo (Argentina)."),
    V("v-informatico", "el informático, la informática", "o profissional de informática", "subst.",
      "/el infoɾˈmatiko, la infoɾˈmatika/", ["s3"]),
    V("v-periodista", "el periodista, la periodista", "o jornalista, a jornalista", "subst.",
      "/el peɾjoˈdista, la peɾjoˈdista/", ["s11"], note="Termina em -ista: a mesma forma para os dois gêneros."),
    V("v-empresa", "la empresa", "a empresa", "subst. f.", "/la emˈpɾesa/", ["s9"],
      note="O **s** entre vogais é surdo: em-PRE-sa com o s de \"sapo\", não de \"casa\"."),
    V("v-oficina", "la oficina", "o escritório", "subst. f.", "/la ofiˈθina/", ["s10"],
      note="Falso amigo: **oficina** = escritório ≠ **oficina** do português (de carros), que em espanhol é "
           "el taller.", tags=FALSO_AMIGO),
]

grammar = [
    G("g1", "Profissões: masculino e feminino", [
        TXT("O artigo mostra o gênero da profissão. A maioria muda o final, como em português:"),
        TAB(["Regra", "Masculino", "Feminino"], [
            ["-o → -a", "el médico", "la médica"],
            ["-o → -a", "el arquitecto", "la arquitecta"],
            ["-or → -ora", "el profesor", "la profesora"],
            ["-ista (igual)", "el periodista", "la periodista"],
            ["-e (igual)", "el estudiante", "la estudiante"],
        ]),
        EX("s11"), EX("s13"),
        TIP("Pronúncia: em **oficina** o **ci** soa /θ/ na Espanha (/s/ na América), e em **trabajo** o **j** "
            "soa /x/, um som raspado na garganta. O **h** continua mudo e o **j** nunca é o j do português."),
        CULT("América: o garçom é **el mesero** no México e **el mozo** na Argentina. Na Espanha, para "
             "chamar o garçom, as pessoas dizem simplesmente **perdón** ou fazem um gesto."),
    ], practice=["e1", "e2", "e3", "e7"], minutes=5),
    G("g2", "Ser + profissão e ¿A qué te dedicas?", [
        TXT("Para dizer a profissão, use **ser** + profissão, **sem artigo**, como em português: "
            "**Soy arquitecta.** Para perguntar: **¿A qué te dedicas?** (tú) ou **¿A qué se dedica usted?** (usted)."),
        PAT("Profissão", ("Soy", None), ("profissão", "profissão")),
        EX("s1"), EX("s2"), EX("s6"), EX("s7"), EX("s5"),
        WARN("✗ Mi coche es en la oficina. → ✓ Mi coche está en el taller.\n\n"
             "**Oficina** é o escritório, onde a Júlia trabalha. A oficina de carros, em espanhol, é **el taller**."),
        WARN("✗ Soy un médico. → ✓ Soy médico.\n\n"
             "Como em português, a profissão vem sem artigo depois de ser."),
    ], practice=["e4", "e5", "e6", "e8"], minutes=5),
]

sentences = [
    S("s1", "¿A qué te dedicas?", "Qual é a sua profissão?", literal="A que você se dedica?"),
    S("s2", "Soy arquitecta, ¿y tú?", "Sou arquiteta, e você?"),
    S("s3", "Thiago es informático.", "Thiago trabalha com informática."),
    S("s4", "Lucía es enfermera.", "Lucía é enfermeira."),
    S("s5", "Mateo es camarero y estudiante.", "Mateo é garçom e estudante."),
    S("s6", "¿A qué se dedica usted?", "Qual é a profissão do senhor?", register="polite"),
    S("s7", "Soy médica, ¿y usted?", "Sou médica, e o senhor?", register="polite"),
    S("s8", "¿Qué tal el trabajo?", "Como vai o trabalho?"),
    S("s9", "La empresa es española.", "A empresa é espanhola."),
    S("s10", "¿Eres de la oficina?", "Você é do escritório?"),
    S("s11", "Él es profesor y ella es periodista.", "Ele é professor e ela é jornalista."),
    S("s12", "Javier también es arquitecto.", "Javier também é arquiteto."),
    S("s13", "No soy profesora, soy estudiante.", "Não sou professora, sou estudante."),
]

situations = [
    SIT("d1", "No bar: e você, faz o quê?",
        "Júlia e Lucía tomam algo no bar da esquina. Mateo, que já as conhece, puxa conversa.",
        ["mateo", "julia", "lucia"], [
            L("d1-1", "mateo", "Júlia, ¿a qué te dedicas?", "Júlia, qual é a sua profissão?"),
            L("d1-2", "julia", "Soy arquitecta. ¿Y tú? ¿Eres camarero?", "Sou arquiteta. E você? É garçom?"),
            L("d1-3", "mateo", "Soy camarero y también estudiante.", "Sou garçom e também estudante."),
            L("d1-4", "julia", "¿Y tú, Lucía?", "E você, Lucía?"),
            L("d1-5", "lucia", "Yo soy enfermera.", "Eu sou enfermeira."),
            L("d1-6", "mateo", "¡Enfermera, arquitecta y camarero!", "Enfermeira, arquiteta e garçom!"),
        ]),
    SIT("d2", "No escritório",
        "Fim do primeiro dia. Javier conversa com a Júlia sobre o trabalho e os amigos dela.",
        ["javier", "julia"], [
            L("d2-1", "javier", "Júlia, ¿qué tal el trabajo?", "Júlia, como vai o trabalho?"),
            L("d2-2", "julia", "¡Muy bien, gracias!", "Muito bem, obrigada!"),
            L("d2-3", "javier", "¿Y tu amigo Thiago? ¿A qué se dedica?", "E o seu amigo Thiago? Qual é a profissão dele?"),
            L("d2-4", "julia", "Es informático.", "Trabalha com informática."),
            L("d2-5", "javier", "¡Muy bien! ¿Y Lucía? ¿Es arquitecta?", "Muito bem! E a Lucía? É arquiteta?"),
            L("d2-6", "julia", "No, Lucía es enfermera.", "Não, a Lucía é enfermeira."),
        ]),
]

exercises = [
    MC("e1", "vocabulary", "Qual é o feminino de profesor?", "el profesor → la…",
       ["profesora", "profesoria", "profesorra"], 0, "-or → -ora: profesor, profesora."),
    MC("e2", "vocabulary", "Qual é o feminino de periodista?", "el periodista → …",
       ["la periodista", "la periodisto", "la periodiste"], 0,
       "Profissões em -ista têm a mesma forma: muda só o artigo."),
    FB("e3", "vocabulary", "Complete: \"Lucía é enfermeira.\"", "Lucía es [[a]].", {"a": ["enfermera"]},
       "Feminino de enfermero: enfermera."),
    FB("e4", "grammar", "Complete a pergunta sobre a profissão (com tú).", "¿A qué te [[a]]?", {"a": ["dedicas"]}),
    MC("e5", "grammar", "Como perguntar a profissão a uma senhora que você não conhece?", "Qual é a sua profissão?",
       ["¿A qué se dedica usted?", "¿A qué te dedicas?"], 0, "Com usted: ¿A qué se dedica usted?"),
    MC("e6", "vocabulary", "Falso amigo: em espanhol, oficina significa…", "oficina",
       ["escritório", "oficina mecânica", "consultório"], 0,
       "Oficina = escritório. A oficina de carros é el taller."),
    MC("e7", "vocabulary", "O que faz um camarero?", "camarero",
       ["Serve as mesas (garçom)", "Arruma os quartos do hotel", "Cozinha no restaurante"], 0,
       "Camarero = garçom. Não confunda com o camareiro do português."),
    MC("e8", "grammar", "Escolha a frase certa: \"Sou médico.\"", "Sou médico.",
       ["Soy médico.", "Soy un médico.", "Soy de médico."], 0, "Profissão depois de ser vem sem artigo."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s5", "choose_text",
        ["Mateo es camarero y estudiante.", "Mateo es camarero y periodista.", "Mateo es médico y estudiante."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s10", "choose_translation",
        ["Você é do escritório?", "Você é da oficina?", "Você é da empresa?"], 0),
    ORD("e11", "Monte a frase.", "s11"),
    LIS("e12", "Ouça e escreva a frase.", "s4", "dictation", accept=["Lucía es enfermera."]),
]

LESSON = LESSON(
    "basico-t2-l1", "basico-t2", "Profissões",
    "Diga e pergunte a profissão, com o gênero certo e o falso amigo oficina.",
    ["Formar o feminino das profissões", "Dizer a profissão com ser, sem artigo",
     "Perguntar ¿A qué te dedicas? e ¿A qué se dedica usted?", "Não confundir oficina com o português"],
    25, 50, vocabulary, grammar, sentences, situations, exercises)
