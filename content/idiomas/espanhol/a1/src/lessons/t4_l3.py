from common import *

FORMS = "mensaje"

vocabulary = [
    V("v-comer", "comer", "comer; almoçar", "verbo", "/koˈmeɾ/", ["s2"],
      note="Na Espanha, comer também é \"almoçar\": ¿Dónde comes? = Onde você almoça?"),
    V("v-beber", "beber", "beber", "verbo", "/beˈbeɾ/", ["s3"], note="Os dois **b** soam iguais: /beˈbeɾ/."),
    V("v-leer", "leer", "ler", "verbo", "/leˈeɾ/", ["s4"], note="Com dois **e**: leo, lees, lee, leemos, leéis, leen."),
    V("v-aprender", "aprender", "aprender", "verbo", "/apɾenˈdeɾ/", ["s5"]),
    V("v-vivir", "vivir", "viver; morar", "verbo", "/biˈbiɾ/", ["s6"],
      note="Morar é **vivir**: ¿Dónde vives? = Onde você mora?"),
    V("v-escribir", "escribir", "escrever", "verbo", "/eskɾiˈbiɾ/", ["s7"]),
    V("v-abrir", "abrir", "abrir", "verbo", "/aˈbɾiɾ/", ["s8"]),
    V("v-compartir", "compartir", "compartilhar; dividir", "verbo", "/kompaɾˈtiɾ/", ["s9"],
      note="Compartir piso = dividir apartamento."),
    V("v-idioma", "el idioma", "o idioma", "subst. m.", "/el iˈdjoma/", ["s11"],
      note="Masculino, apesar do -a: el idioma, como el mapa."),
    V("v-ingles", "el inglés", "o inglês (idioma)", "subst. m.", "/el inˈɡles/", ["s10"],
      note="Também é a nacionalidade: inglés, inglesa."),
    V("v-semana", "la semana", "a semana", "subst. f.", "/la seˈmana/", ["s13"]),
    V("v-bar", "el bar", "o bar; o café", "subst. m.", "/el ˈbaɾ/", ["s16"],
      note="Na Espanha, o bar serve café da manhã, almoço, petiscos (tapas) e bebidas: é o café do bairro."),
]

grammar = [
    G("g1", "O presente dos verbos em -er e -ir", [
        TAB(["Pessoa", "comer (-er)", "vivir (-ir)"], [
            ["yo", "como", "vivo"],
            ["tú", "comes", "vives"],
            ["él, ella, usted", "come", "vive"],
            ["nosotros, nosotras", "comemos", "vivimos"],
            ["vosotros, vosotras", "coméis", "vivís"],
            ["ellos, ellas, ustedes", "comen", "viven"],
        ]),
        TXT("As duas tabelas só mudam em **nosotros** (-emos × -imos) e **vosotros** (-éis × -ís). O resto é igual. "
            "**Coger** também é -er: cojo, coges, coge… (o g vira j só na 1ª pessoa)."),
        EX("s2"), EX("s6"), EX("s9"), EX("s14"),
        TIP("Pronúncia: em **beber** e **vivir**, o b e o v soam igual, /b/. Entre vogais, esse som fica bem suave."),
    ], practice=["e1", "e2", "e3", "e4"], minutes=6),
    G("g2", "Negativa e perguntas", [
        TXT("Para negar, coloque **no** antes do verbo: **No vivo en el centro.** Para perguntar sim/não, basta a "
            "entonação e os sinais **¿?**: **¿Vives en Madrid?** Com palavra de pergunta, ela vem primeiro: "
            "**¿Dónde vives?**, **¿Qué lees?**"),
        EX("s1"), EX("s12"), EX("s15"),
        WARN("✗ Não vivo en Madrid. → ✓ No vivo en Madrid.\n\n"
             "✗ Tú vives en Madrid? → ✓ ¿Vives en Madrid?"),
    ], practice=["e5", "e6"], minutes=4),
    G("g3", "Idiomas e um aviso sobre -aje", [
        TXT("Para falar de idiomas: **¿Cuántos idiomas hablas?** **Hablo dos idiomas.** **Aprendo inglés.**"),
        EX("s10"), EX("s11"),
        WARN("✗ Escribo una mensage. → ✓ Escribo un mensaje.\n\n"
             "As palavras em -agem do português terminam em **-aje** em espanhol e são **masculinas**: el mensaje, "
             "el viaje, el equipaje, el garaje. Você vai encontrá-las nas próximas lições."),
    ], practice=["e7", "e13"], minutes=3),
]

sentences = [
    S("s1", "¿Dónde comes los lunes?", "Onde você almoça às segundas?"),
    S("s2", "Como en la oficina.", "Almoço no escritório."),
    S("s3", "No bebo por la noche.", "Não bebo à noite."),
    S("s4", "Leo un libro en el metro.", "Leio um livro no metrô."),
    S("s5", "Aprendo español en Madrid.", "Aprendo espanhol em Madrid."),
    S("s6", "Vivo en Lavapiés, en la calle del Olivo.", "Moro em Lavapiés, na rua do Olivo."),
    S("s7", "Escribo un correo electrónico a Thiago.", "Escrevo um e-mail para o Thiago."),
    S("s8", "La farmacia abre a las nueve.", "A farmácia abre às nove."),
    S("s9", "Júlia y Lucía comparten piso.", "A Júlia e a Lucía dividem apartamento."),
    S("s10", "¿Vosotros habláis inglés?", "Vocês falam inglês?"),
    S("s11", "¿Cuántos idiomas hablas?", "Quantos idiomas você fala?"),
    S("s12", "No vivimos en Madrid.", "Não moramos em Madrid."),
    S("s13", "Una semana tiene siete días.", "Uma semana tem sete dias."),
    S("s14", "¿Abrís la tienda el domingo?", "Vocês abrem a loja no domingo?"),
    S("s15", "¿Qué lees?", "O que você está lendo?", literal="O que você lê?"),
    S("s16", "Mateo trabaja en el bar de la esquina.", "O Mateo trabalha no bar da esquina."),
]

situations = [
    SIT("d1", "O livro da Lucía",
        "No bar, o Mateo vê a Lucía com um livro.",
        ["mateo", "lucia"], [
            L("d1-1", "mateo", "Lucía, ¿qué lees?", "Lucía, o que você está lendo?"),
            L("d1-2", "lucia", "Leo un libro en inglés.", "Estou lendo um livro em inglês."),
            L("d1-3", "mateo", "¿Hablas inglés?", "Você fala inglês?"),
            L("d1-4", "lucia", "Sí. Y también aprendo portugués con Júlia.", "Falo. E também aprendo português com a Júlia."),
            L("d1-5", "mateo", "¿Portugués? ¡Muy bien! ¿Y escribes en portugués?", "Português? Muito bem! E você escreve em português?"),
            L("d1-6", "lucia", "No, no escribo en portugués.", "Não, não escrevo em português."),
        ]),
    SIT("d2", "Onde você mora?",
        "No escritório, o Javier conversa com a Júlia sobre onde cada um mora.",
        ["javier", "julia"], [
            L("d2-1", "javier", "Júlia, ¿dónde vives?", "Júlia, onde você mora?"),
            L("d2-2", "julia", "Vivo en Lavapiés. Comparto piso con Lucía.", "Moro em Lavapiés. Divido apartamento com a Lucía."),
            L("d2-3", "javier", "¿Y coméis en casa?", "E vocês comem em casa?"),
            L("d2-4", "julia", "Sí, comemos en casa los domingos.", "Sim, almoçamos em casa aos domingos."),
            L("d2-5", "javier", "Yo vivo con mi familia, cerca de la oficina.", "Eu moro com a minha família, perto do escritório."),
        ]),
]

exercises = [
    FB("e1", "grammar", "Complete com comer (nosotros).", "[[a]] a las dos.", {"a": ["Comemos"]}),
    FB("e2", "grammar", "Complete com vivir (nosotros).", "[[a]] en Lavapiés.", {"a": ["Vivimos"]},
       "-ir: nosotros vivimos (e não vivemos)."),
    FB("e3", "grammar", "Complete com leer (ella).", "Lucía [[a]] un libro.", {"a": ["lee"]}),
    MC("e4", "grammar", "Qual é a forma de vosotros de escribir?", "vosotros ___", ["escribís", "escribéis", "escriben"], 0,
       "-ir: vosotros -ís."),
    MC("e5", "grammar", "Escolha a frase certa: \"Não moro em Madrid.\"", "Não moro em Madrid.",
       ["No vivo en Madrid.", "Não vivo en Madrid.", "Vivo no en Madrid."], 0),
    MC("e6", "grammar", "Escolha a pergunta certa: \"Onde você mora?\"", "Onde você mora?",
       ["¿Dónde vives?", "¿Dónde vivas?", "¿Tú vives dónde?"], 0),
    MC("e7", "vocabulary", "Qual é o gênero de idioma?", "___ idioma", ["el", "la"], 0, "Masculino: el idioma."),
    LIS("e8", "Ouça e escolha o que foi dito.", "s9", "choose_text",
        ["Júlia y Lucía comparten piso.", "Júlia y Lucía comparten mesa.", "Júlia y Mateo comparten piso."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s4", "choose_translation",
        ["Leio um livro no metrô.", "Escrevo um livro no metrô.", "Leio um livro no escritório."], 0),
    ORD("e10", "Monte a frase.", "s6"),
    LIS("e11", "Ouça e escreva a frase.", "s5", "dictation", accept=["Aprendo español en Madrid."]),
    MC("e12", "vocabulary", "Na Espanha, ¿Dónde comes? quer dizer…", "¿Dónde comes?",
       ["Onde você almoça?", "O que você come?", "Onde você janta?"], 0, "Comer também é almoçar na Espanha."),
    MC("e13", "grammar", "Como se diz \"a mensagem\" em espanhol?", "a mensagem",
       ["el mensaje", "la mensaje", "la mensage"], 0, "-aje é masculino: el mensaje."),
]

LESSON = LESSON(
    "basico-t4-l3", "basico-t4", "Verbos em -er e -ir, negativa e perguntas",
    "Conjugue os verbos regulares em -er e -ir, negue com no e faça perguntas.",
    ["Conjugar os verbos em -er e -ir no presente", "Negar com no antes do verbo",
     "Fazer perguntas com e sem palavra de pergunta", "Lembrar que -aje é masculino"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
