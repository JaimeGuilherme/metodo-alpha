from common import *

FORMS = "veces al"

vocabulary = [
    V("v-fecha", "la fecha", "a data", "subst. f.", "/la ˈfetʃa/", ["s1"],
      note="Falso amigo: **fecha** = data ≠ **fechar** do português, que em espanhol é cerrar. "
           "Fecha de nacimiento = data de nascimento.", tags=FALSO_AMIGO),
    V("v-cumpleanos", "el cumpleaños", "o aniversário", "subst. m.", "/el kumpleˈaɲos/", ["s5"],
      note="Uma palavra só, masculina e igual no plural: los cumpleaños."),
    V("v-cuando-cumpleanos", "¿Cuándo es tu cumpleaños?", "Quando é o seu aniversário?", "expressão",
      "/ˈkwando ˈes tu kumpleˈaɲos/", ["s4"]),
    V("v-dia", "el día", "o dia", "subst. m.", "/el ˈdia/", ["s13"], note="Masculino, apesar do -a: el día, como el mapa."),
    V("v-mes", "el mes", "o mês", "subst. m.", "/el ˈmes/", ["s13"], note="Sem acento. Plural: los meses."),
    V("v-siempre", "siempre", "sempre", "adv.", "/ˈsjempɾe/", ["s6"], note="Com ditongo **ie**: siempre."),
    V("v-normalmente", "normalmente", "normalmente; geralmente", "adv.", "/noɾmalˈmente/", ["s7"]),
    V("v-a-menudo", "a menudo", "com frequência", "expressão", "/a meˈnudo/", ["s8"]),
    V("v-a-veces", "a veces", "às vezes", "expressão", "/a ˈbeθes/", ["s9"]),
    V("v-nunca", "nunca", "nunca", "adv.", "/ˈnunka/", ["s10"]),
    V("v-todos-los-dias", "todos los días", "todos os dias", "expressão", "/ˈtodos los ˈdias/", ["s11"]),
    V("v-una-vez-semana", "una vez a la semana", "uma vez por semana", "expressão", "/ˈuna ˈbeθ a la seˈmana/", ["s12"],
      note="Duas vezes: dos veces a la semana. Por mês: una vez al mes."),
]

grammar = [
    G("g1", "As datas", [
        TXT("A data segue a ordem do português: **el** + número + **de** + mês. **El cinco de mayo.** Com o dia da "
            "semana: **Hoy es martes, seis de octubre.** O dia 1 pode ser **el uno** ou **el primero de mayo**."),
        TXT("Para perguntar: **¿Qué fecha es hoy?** Por escrito, como no Brasil: 06/10 = 6 de outubro."),
        EX("s1"), EX("s2"), EX("s3"),
        WARN("✗ Mi cumpleaños es en el catorce de marzo. → ✓ Mi cumpleaños es el catorce de marzo.\n\n"
             "✗ Nunca no trabajo el domingo. → ✓ Nunca trabajo el domingo. / No trabajo nunca el domingo."),
    ], practice=["e1", "e2", "e3"], minutes=5),
    G("g2", "Com que frequência?", [
        TAB(["Advérbio", "Sentido"], [
            ["siempre", "sempre"],
            ["normalmente", "normalmente"],
            ["a menudo", "com frequência"],
            ["a veces", "às vezes"],
            ["nunca", "nunca"],
            ["todos los días", "todos os dias"],
            ["una vez a la semana", "uma vez por semana"],
        ]),
        TXT("Eles podem vir no começo ou depois do verbo: **Siempre desayuno en casa.** / **Desayuno en casa todos los "
            "días.** Com **nunca**, há duas ordens: **Nunca como en la oficina.** ou **No como nunca en la oficina.** "
            "(com o no antes do verbo)."),
        EX("s6"), EX("s7"), EX("s8"), EX("s9"), EX("s10"), EX("s14"),
        TIP("Pronúncia: em **a veces**, o v soa /b/ e o c soa /θ/ na Espanha; em **siempre**, o ditongo ie."),
    ], practice=["e4", "e5", "e6", "e12"], minutes=5),
    G("g3", "¿Cuándo es tu cumpleaños?", [
        TXT("Para perguntar o aniversário: **¿Cuándo es tu cumpleaños?** Para responder: **Es el** + data."),
        EX("s4"), EX("s5"), EX("s3"),
        CULT("Na Espanha, quem faz aniversário costuma convidar: leva doces para o trabalho ou paga a rodada no bar. "
             "Para dar os parabéns: **¡Feliz cumpleaños!** ou **¡Felicidades!**, que você vai praticar no Tópico 9."),
    ], practice=["e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "¿Qué fecha es hoy?", "Que data é hoje?"),
    S("s2", "Hoy es martes, seis de octubre.", "Hoje é terça-feira, seis de outubro."),
    S("s3", "Mi cumpleaños es el catorce de marzo.", "Meu aniversário é no dia catorze de março."),
    S("s4", "¿Cuándo es tu cumpleaños?", "Quando é o seu aniversário?"),
    S("s5", "El cumpleaños de Lucía es el quince de mayo.", "O aniversário da Lucía é no dia quinze de maio."),
    S("s6", "Siempre desayuno en casa.", "Sempre tomo café da manhã em casa."),
    S("s7", "Normalmente como a las dos.", "Normalmente almoço às duas."),
    S("s8", "A menudo leo en el metro.", "Com frequência leio no metrô."),
    S("s9", "A veces ceno en el bar.", "Às vezes janto no bar."),
    S("s10", "Nunca trabajo el domingo.", "Nunca trabalho no domingo."),
    S("s11", "Hablo con mi familia todos los días.", "Falo com a minha família todos os dias."),
    S("s12", "Estudio español una vez a la semana.", "Estudo espanhol uma vez por semana."),
    S("s13", "Un mes tiene treinta días o treinta y un días.", "Um mês tem trinta ou trinta e um dias."),
    S("s14", "No como nunca en la oficina.", "Nunca almoço no escritório."),
    S("s15", "¿En qué mes estamos?", "Em que mês estamos?"),
]

situations = [
    SIT("d1", "Aniversários no escritório",
        "No escritório, o Javier quer anotar os aniversários da equipe.",
        ["javier", "julia"], [
            L("d1-1", "javier", "Júlia, ¿cuándo es tu cumpleaños?", "Júlia, quando é o seu aniversário?"),
            L("d1-2", "julia", "Es el catorce de marzo. ¿Y tu cumpleaños?", "É no dia catorze de março. E o seu aniversário?"),
            L("d1-3", "javier", "El veintidós de abril.", "Dia vinte e dois de abril."),
            L("d1-4", "julia", "¿Qué fecha es hoy?", "Que data é hoje?"),
            L("d1-5", "javier", "Hoy es martes, seis de octubre.", "Hoje é terça-feira, seis de outubro."),
            L("d1-6", "julia", "¡El sábado, Thiago está en Madrid!", "No sábado, o Thiago já está em Madrid!"),
        ]),
    SIT("d2", "Com que frequência?",
        "No bar, o Mateo conversa com a Lucía sobre os hábitos dela.",
        ["mateo", "lucia"], [
            L("d2-1", "mateo", "Lucía, ¿siempre comes en el hospital?", "Lucía, você sempre almoça no hospital?"),
            L("d2-2", "lucia", "Normalmente sí. A veces como en casa.", "Normalmente sim. Às vezes almoço em casa."),
            L("d2-3", "mateo", "¿Y cenas aquí, en el bar?", "E você janta aqui, no bar?"),
            L("d2-4", "lucia", "A veces, una vez a la semana.", "Às vezes, uma vez por semana."),
            L("d2-5", "mateo", "¿Y Júlia?", "E a Júlia?"),
            L("d2-6", "lucia", "Júlia normalmente cena en casa.", "A Júlia normalmente janta em casa."),
        ]),
]

exercises = [
    MC("e1", "grammar", "Escolha a frase certa: \"Meu aniversário é no dia 14 de março.\"", "14 de março",
       ["Mi cumpleaños es el catorce de marzo.", "Mi cumpleaños es en el catorce de marzo.", "Mi cumpleaños es marzo catorce."], 0,
       "Data: el + número + de + mês, sem en."),
    FB("e2", "vocabulary", "Complete: \"Que data é hoje?\"", "¿Qué [[a]] es hoy?", {"a": ["fecha"]}),
    MC("e3", "vocabulary", "Falso amigo: em espanhol, fecha é…", "fecha", ["a data", "o fecho", "a fechadura"], 0),
    MC("e4", "grammar", "Escolha a frase certa: \"Nunca almoço no escritório.\"", "Nunca almoço no escritório.",
       ["Nunca como en la oficina.", "Nunca no como en la oficina.", "No nunca como en la oficina."], 0,
       "Nunca + verbo, ou no + verbo + nunca."),
    FB("e5", "vocabulary", "Complete: \"Às vezes janto no bar.\"", "A [[a]] ceno en el bar.", {"a": ["veces"]}),
    MC("e6", "vocabulary", "Qual é o mais frequente?", "frequência", ["siempre", "a menudo", "a veces"], 0),
    MC("e7", "vocabulary", "Qual é o gênero de día?", "___ día", ["el", "la"], 0, "Masculino: el día."),
    LIS("e8", "Ouça e escolha o que foi dito.", "s5", "choose_text",
        ["El cumpleaños de Lucía es el quince de mayo.", "El cumpleaños de Lucía es el quince de marzo.",
         "El cumpleaños de Lucía es el cinco de mayo."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s12", "choose_translation",
        ["Estudo espanhol uma vez por semana.", "Estudo espanhol todos os dias.", "Estudo espanhol duas vezes por semana."], 0),
    ORD("e10", "Monte a frase.", "s11"),
    LIS("e11", "Ouça e escreva a pergunta.", "s4", "dictation", accept=["¿Cuándo es tu cumpleaños?"]),
    MC("e12", "grammar", "Escolha a outra ordem certa de \"Nunca trabajo el domingo\".", "Nunca trabajo el domingo.",
       ["No trabajo nunca el domingo.", "Trabajo nunca el domingo.", "Nunca no trabajo el domingo."], 0),
    MC("e13", "reading", "Leia o diálogo. Javier diz que hoje é terça, 6 de outubro. Quando o Thiago chega?", "Thiago",
       ["No sábado, dia 10", "Na terça, dia 6", "No domingo, dia 11"], 0, "¡El sábado, Thiago está en Madrid!"),
]

LESSON = LESSON(
    "basico-t4-l6", "basico-t4", "Datas e frequência",
    "Diga datas e aniversários, conte com que frequência faz as coisas e não confunda fecha com o português.",
    ["Dizer a data com el + número + de + mês", "Perguntar ¿Cuándo es tu cumpleaños?",
     "Usar os advérbios de frequência", "Usar nunca nas duas ordens"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
