from common import *

FORMS = "cuándo setiembre"

M = "subst. m. (sem artigo)"

vocabulary = [
    V("v-enero", "enero", "janeiro", M, "/eˈneɾo/", ["s1"]),
    V("v-febrero", "febrero", "fevereiro", M, "/feˈbɾeɾo/", ["s1"]),
    V("v-marzo", "marzo", "março", M, "/ˈmaɾθo/", ["s1"], note="O **z** soa /θ/ na Espanha."),
    V("v-abril", "abril", "abril", M, "/aˈbɾil/", ["s1"], note="O **l** final é claro, sem virar \"u\"."),
    V("v-mayo", "mayo", "maio", M, "/ˈmaʝo/", ["s1"], note="Com **y**: ma-yo."),
    V("v-junio", "junio", "junho", M, "/ˈxunjo/", ["s1"], note="O **j** soa /x/. Cuidado na escuta: junio × julio."),
    V("v-julio", "julio", "julho", M, "/ˈxuljo/", ["s2"]),
    V("v-agosto", "agosto", "agosto", M, "/aˈɡosto/", ["s2"]),
    V("v-septiembre", "septiembre", "setembro", M, "/sepˈtjembɾe/", ["s2"], note="Também se escreve setiembre."),
    V("v-octubre", "octubre", "outubro", M, "/okˈtubɾe/", ["s2"]),
    V("v-noviembre", "noviembre", "novembro", M, "/noˈbjembɾe/", ["s2"]),
    V("v-diciembre", "diciembre", "dezembro", M, "/diˈθjembɾe/", ["s2"]),
]

grammar = [
    G("g1", "Os meses: en + mês", [
        TXT("Os meses são masculinos, se escrevem com **minúscula** e vêm sem artigo. Para dizer quando: **en** + mês: "
            "**en agosto**. Para um período: **de septiembre a junio**. E para o mês atual: **Estamos en octubre.**"),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s5"), EX("s6"),
        WARN("✗ en el mayo → ✓ en mayo.\n\n"
             "✗ Estamos en Octubre. → ✓ Estamos en octubre.\n\n"
             "✗ maio, junho, julho → ✓ mayo, junio, julio."),
        TIP("Pronúncia: **junio** e **julio** começam com /x/ e só mudam no meio (n × l): na escuta, preste atenção. "
            "**Marzo** e **diciembre** têm o /θ/; **mayo** tem o /ʝ/."),
    ], practice=["e1", "e2", "e3", "e4", "e5"], minutes=5),
    G("g2", "¿Cuándo…?", [
        TXT("Para perguntar quando: **¿Cuándo…?** A resposta pode ser um mês (**En diciembre.**), um dia "
            "(**El sábado.**) ou uma parte do dia (**Por la tarde.**)."),
        EX("s8"), EX("s9"),
        CULT("Datas importantes na Espanha: **6 de enero**, os Reyes Magos, quando as crianças ganham presentes; "
             "**15 de mayo**, San Isidro, o padroeiro de Madrid, com festa popular; em **agosto**, muita gente sai de "
             "férias, e Lavapiés tem as suas festas de bairro; e em **31 de diciembre**, Nochevieja: a tradição é comer "
             "12 uvas com as 12 badaladas da meia-noite."),
    ], practice=["e6", "e12"], minutes=4),
]

sentences = [
    S("s1", "Enero, febrero, marzo, abril, mayo, junio.", "Janeiro, fevereiro, março, abril, maio, junho."),
    S("s2", "Julio, agosto, septiembre, octubre, noviembre, diciembre.",
      "Julho, agosto, setembro, outubro, novembro, dezembro."),
    S("s3", "¿Estamos en septiembre?", "Estamos em setembro?"),
    S("s4", "No, estamos en octubre.", "Não, estamos em outubro."),
    S("s5", "En agosto no trabajo.", "Em agosto não trabalho."),
    S("s6", "Estudio español de septiembre a junio.", "Estudo espanhol de setembro a junho."),
    S("s7", "Lucía descansa en julio.", "A Lucía descansa em julho."),
    S("s8", "¿Cuándo descansas?", "Quando você descansa?"),
    S("s9", "En diciembre, Mateo está en Bogotá.", "Em dezembro, o Mateo está em Bogotá."),
    S("s10", "En abril y mayo trabajo mucho.", "Em abril e maio trabalho muito."),
    S("s11", "Febrero tiene veintiocho días.", "Fevereiro tem vinte e oito dias."),
]

situations = [
    SIT("d1", "Férias",
        "No bar, a Lucía e o Mateo falam das férias de cada um.",
        ["lucia", "mateo"], [
            L("d1-1", "lucia", "Mateo, ¿cuándo descansas?", "Mateo, quando você descansa?"),
            L("d1-2", "mateo", "En diciembre. En diciembre estoy en Bogotá con mi familia.",
              "Em dezembro. Em dezembro estou em Bogotá com a minha família."),
            L("d1-3", "lucia", "¿Y en agosto?", "E em agosto?"),
            L("d1-4", "mateo", "En agosto trabajo mucho en el bar.", "Em agosto trabalho muito no bar."),
            L("d1-5", "lucia", "Yo descanso en julio.", "Eu descanso em julho."),
        ]),
    SIT("d2", "O calendário do escritório",
        "No escritório, o Javier mostra à Júlia o calendário do ano.",
        ["javier", "julia"], [
            L("d2-1", "javier", "Júlia, en agosto no trabajamos.", "Júlia, em agosto não trabalhamos."),
            L("d2-2", "julia", "¿No trabajamos en agosto? ¡Muy bien!", "Não trabalhamos em agosto? Muito bem!"),
            L("d2-3", "javier", "Y en diciembre descansamos una semana.", "E em dezembro descansamos uma semana."),
            L("d2-4", "julia", "¿Y en enero?", "E em janeiro?"),
            L("d2-5", "javier", "En enero trabajamos mucho.", "Em janeiro trabalhamos muito."),
        ]),
]

exercises = [
    MC("e1", "vocabulary", "Qual é o mês depois de junio?", "junio → …", ["julio", "mayo", "agosto"], 0),
    MC("e2", "vocabulary", "Como se diz \"março\"?", "março", ["marzo", "março", "marso"], 0),
    MC("e3", "grammar", "Escolha a frase certa: \"Em agosto não trabalho.\"", "Em agosto não trabalho.",
       ["En agosto no trabajo.", "En el agosto no trabajo.", "En Agosto no trabajo."], 0,
       "Mês sem artigo e com minúscula."),
    FB("e4", "grammar", "Complete: \"Estamos em outubro.\"", "Estamos [[a]] octubre.", {"a": ["en"]}),
    FB("e5", "vocabulary", "Complete o período: \"de setembro a junho\".", "de [[a]] a junio", {"a": ["septiembre", "setiembre"]}),
    MC("e6", "grammar", "Qual pergunta pede um momento?", "Quando?", ["¿Cuándo?", "¿Cuánto?", "¿Dónde?"], 0),
    LIS("e7", "Ouça e escolha o que foi dito.", "s7", "choose_text",
        ["Lucía descansa en julio.", "Lucía descansa en junio.", "Lucía trabaja en julio."], 0),
    LIS("e8", "Ouça e escolha a tradução.", "s6", "choose_translation",
        ["Estudo espanhol de setembro a junho.", "Estudo espanhol de setembro a julho.", "Estudo inglês de setembro a junho."], 0),
    ORD("e9", "Monte a frase.", "s9"),
    LIS("e10", "Ouça e escreva a pergunta.", "s3", "dictation", accept=["¿Estamos en septiembre?", "¿Estamos en setiembre?"]),
    MC("e11", "reading", "O que se comemora na Espanha em 6 de enero?", "6 de enero",
       ["Os Reyes Magos", "San Isidro", "Nochevieja"], 0),
    MC("e12", "reading", "Quem é San Isidro?", "San Isidro",
       ["O padroeiro de Madrid", "O rei da Espanha", "Um time de futebol"], 0, "A festa de San Isidro é em 15 de mayo."),
]

LESSON = LESSON(
    "basico-t4-l5", "basico-t4", "Meses",
    "Diga os meses com en, pergunte ¿Cuándo? e conheça as datas importantes da Espanha.",
    ["Dizer os meses do ano", "Usar en + mês e de… a…", "Perguntar ¿Cuándo?", "Conhecer datas da cultura espanhola"],
    25, 50, vocabulary, grammar, sentences, situations, exercises)
