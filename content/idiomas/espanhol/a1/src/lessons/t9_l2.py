from common import *

FORMS = ""

vocabulary = [
    V("v-necesitar", "necesitar", "precisar", "verbo", "/neθesiˈtaɾ/", ["s3"],
      note="Sem de: necesito tu pasaporte, necesito firmar (✗ necesito de)."),
    V("v-pasaporte", "el pasaporte", "o passaporte", "subst. m.", "/el pasaˈpoɾte/", ["s3"], note="Com um s só no meio: pasaporte."),
    V("v-cita", "la cita", "o horário marcado; a consulta; o encontro", "subst. f.", "/la ˈθita/", ["s9"],
      note="Tener una cita con el médico = ter consulta marcada. Também é o encontro romântico."),
    V("v-formulario", "el formulario", "o formulário", "subst. m.", "/el foɾmuˈlaɾjo/", ["s1"]),
    V("v-rellenar", "rellenar", "preencher", "verbo", "/reʝeˈnaɾ/", ["s1"], note="Rellenar un formulario. Na América, llenar."),
    V("v-firmar", "firmar", "assinar", "verbo", "/fiɾˈmaɾ/", ["s2"]),
    V("v-horario", "el horario", "o horário (de funcionamento)", "subst. m.", "/el oˈɾaɾjo/", ["s10"],
      note="O horário de abertura é el horario; a hora do relógio é la hora."),
    V("v-abierto", "abierto, abierta", "aberto, aberta", "adj.", "/aˈbjeɾto, aˈbjeɾta/", ["s5"], note="Com estar: está abierto."),
    V("v-cerrado", "cerrado, cerrada", "fechado, fechada", "adj.", "/θeˈrado, θeˈrada/", ["s6"],
      note="De cerrar (fechar). Com estar: está cerrado."),
    V("v-datos-personales", "los datos personales", "os dados pessoais", "subst. m.", "/los ˈdatos peɾsoˈnales/", ["s11"]),
    V("v-firma", "la firma", "a assinatura", "subst. f.", "/la ˈfiɾma/", ["s12"]),
    V("v-fecha-nacimiento", "la fecha de nacimiento", "a data de nascimento", "subst. f.", "/la ˈfetʃa de naθiˈmjento/", ["s7"]),
]

grammar = [
    G("g1", "Tener que × hay que", [
        TXT("**Tener que** + infinitivo é a obrigação de uma pessoa: **tienes que firmar aquí**, **tengo que "
            "trabajar**. **Hay que** + infinitivo é uma regra geral, sem dizer quem: **hay que rellenar el "
            "formulario** (é preciso preencher). Hay que nunca muda: não tem sujeito."),
        TAB(["", "Quem", "Exemplo"], [
            ["tener que", "uma pessoa (tengo, tienes…)", "Tienes que pagar el primer mes."],
            ["hay que", "todo mundo, a regra", "Hay que firmar aquí."],
        ]),
        EX("s1"), EX("s2"), EX("s11"),
        WARN("✗ Tengo de trabajar. → ✓ Tengo que trabajar.\n\n"
             "✗ Yo hay que firmar. → ✓ Tengo que firmar (ou: Hay que firmar)."),
        TIP("O **x** de **taxi** e **examen** soa /ks/, nunca /ʃ/ (como em xícara): ek-SA-men. E o **h** de **horario** "
            "e **hotel** é mudo: o-RA-rio."),
    ], practice=["e1", "e2", "e3"], minutes=6),
    G("g2", "Necesitar e para + infinitivo", [
        TXT("**Necesitar** vai direto ao substantivo ou ao infinitivo, sem **de**: **necesito tu pasaporte**, "
            "**necesitamos dos fotos**, **necesito firmar**. Para dizer a finalidade, **para** + infinitivo: "
            "**necesito un bolígrafo para firmar**."),
        EX("s3"), EX("s4"), EX("s13"),
        WARN("✗ Necesito de tu pasaporte. → ✓ Necesito tu pasaporte.\n\n"
             "✗ Preciso un bolígrafo. → ✓ Necesito un bolígrafo."),
    ], practice=["e4", "e5", "e6"], minutes=4),
    G("g3", "O formulário e o horário", [
        TXT("Num formulário espanhol aparecem: **nombre**, **apellidos** (os dois), **fecha de nacimiento** (dia, "
            "mês e ano), **dirección**, **teléfono**, **correo electrónico** e **firma**. Para lugares e lojas: "
            "**el horario**, **está abierto**, **está cerrado**."),
        EX("s5"), EX("s6"), EX("s7"), EX("s8"), EX("s12"),
        CULT("Na Espanha, muitos serviços pedem **cita previa** (horário marcado), do médico à prefeitura. E nos "
             "formulários há espaço para dois sobrenomes: o primeiro do pai e o primeiro da mãe."),
    ], practice=["e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "Tienes que rellenar el formulario.", "Você tem que preencher o formulário."),
    S("s2", "Hay que firmar aquí.", "É preciso assinar aqui."),
    S("s3", "Necesito tu pasaporte.", "Preciso do seu passaporte."),
    S("s4", "Necesito un bolígrafo para firmar.", "Preciso de uma caneta para assinar."),
    S("s5", "El gimnasio está abierto de lunes a sábado.", "A academia está aberta de segunda a sábado."),
    S("s6", "Los domingos está cerrado.", "Aos domingos está fechada."),
    S("s7", "¿Cuál es tu fecha de nacimiento?", "Qual é a sua data de nascimento?"),
    S("s8", "Mi fecha de nacimiento es el 30 de noviembre de 1997.", "Minha data de nascimento é 30 de novembro de 1997.",
      tts="Mi fecha de nacimiento es el treinta de noviembre de mil novecientos noventa y siete."),
    S("s9", "El jueves tengo una cita con el médico.", "Na quinta tenho consulta com o médico."),
    S("s10", "¿Cuál es el horario del bar?", "Qual é o horário do bar?"),
    S("s11", "Hay que escribir los datos personales.", "É preciso escrever os dados pessoais."),
    S("s12", "Tu firma, por favor.", "Sua assinatura, por favor."),
    S("s13", "Necesitamos dos fotos para el formulario.", "Precisamos de duas fotos para o formulário."),
]

situations = [
    SIT("d1", "O formulário da academia",
        "Terça, 10 de novembro, às 17h, em casa. O Thiago vai se inscrever na academia da calle del Olivo, e a Lucía "
        "ajuda com o formulário.",
        ["thiago", "lucia"], [
            L("d1-1", "thiago", "Lucía, tengo que rellenar este formulario para el gimnasio.",
              "Lucía, tenho que preencher este formulário para a academia."),
            L("d1-2", "lucia", "Vale. ¿Qué datos personales hay que escribir?", "Tá. Que dados pessoais é preciso escrever?"),
            L("d1-3", "thiago", "Nombre, apellidos, fecha de nacimiento y dirección.", "Nome, sobrenomes, data de nascimento e endereço."),
            L("d1-4", "lucia", "¿Cuál es tu fecha de nacimiento?", "Qual é a sua data de nascimento?"),
            L("d1-5", "thiago", "El 30 de noviembre de 1997.", "30 de novembro de 1997.",
              tts="El treinta de noviembre de mil novecientos noventa y siete."),
            L("d1-6", "lucia", "¡Tu cumpleaños es este mes!", "Seu aniversário é este mês!"),
            L("d1-7", "thiago", "Sí. ¿Y aquí? ¿Necesito el pasaporte?", "É. E aqui? Preciso do passaporte?"),
            L("d1-8", "lucia", "Sí, hay que escribir el número del pasaporte. Y tienes que firmar aquí.",
              "Precisa, é preciso escrever o número do passaporte. E você tem que assinar aqui."),
            L("d1-9", "thiago", "¿Necesito una foto también?", "Preciso de uma foto também?",
              note="O Thiago quase disse ✗ ¿Necesito de una foto? Necesitar vai sem de."),
            L("d1-10", "lucia", "No, pero tienes que pagar el primer mes.", "Não, mas você tem que pagar o primeiro mês."),
        ], minutes=3),
    SIT("d2", "O horário do bar",
        "Terça, 10 de novembro, no bar da esquina. A Júlia pergunta ao Mateo sobre o horário.",
        ["julia", "mateo"], [
            L("d2-1", "julia", "Mateo, ¿cuál es el horario del bar?", "Mateo, qual é o horário do bar?"),
            L("d2-2", "mateo", "Está abierto de martes a domingo, de las ocho de la mañana a las doce de la noche.",
              "Está aberto de terça a domingo, das oito da manhã à meia-noite."),
            L("d2-3", "julia", "¿Y los lunes?", "E às segundas?"),
            L("d2-4", "mateo", "Los lunes está cerrado. Yo estudio música.", "Às segundas está fechado. Eu estudo música.",
              note="Às segundas, o Mateo descansa do bar e estuda música à tarde."),
            L("d2-5", "julia", "Yo el jueves tengo una cita con el médico.", "Eu, na quinta, tenho consulta com o médico."),
            L("d2-6", "mateo", "¿Estás enferma?", "Você está doente?"),
            L("d2-7", "julia", "No, estoy bien. Es para el trabajo.", "Não, estou bem. É para o trabalho."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa? (regra geral, sem pessoa)", "___ que firmar aquí.", ["Hay", "Tengo", "Es"], 0,
       "Regra geral: hay que."),
    MC("e2", "grammar", "Qual forma completa? (obrigação do Thiago)", "Thiago ___ que pagar el primer mes.", ["tiene", "hay", "es"], 0),
    MC("e3", "grammar", "Escolha a frase certa: \"Tenho que trabalhar.\"", "Tenho que trabalhar.",
       ["Tengo que trabajar.", "Tengo de trabajar.", "Hay que trabajo."], 0),
    MC("e4", "grammar", "Escolha a frase certa: \"Preciso do seu passaporte.\"", "Preciso do seu passaporte.",
       ["Necesito tu pasaporte.", "Necesito de tu pasaporte.", "Preciso tu pasaporte."], 0, "Necesitar vai sem de."),
    FB("e5", "grammar", "Complete com a finalidade.", "Necesito un bolígrafo [[a]] firmar.", {"a": ["para"]}),
    FB("e6", "vocabulary", "Complete com necesitar (nosotros).", "[[a]] dos fotos para el formulario.", {"a": ["Necesitamos"]}),
    MC("e7", "vocabulary", "Em espanhol, rellenar un formulario é…", "rellenar un formulario",
       ["preencher um formulário", "assinar um formulário", "enviar um formulário"], 0),
    LIS("e8", "Ouça e escolha o que foi dito.", "s5", "choose_text",
        ["El gimnasio está abierto de lunes a sábado.", "El gimnasio está cerrado de lunes a sábado.",
         "El gimnasio está abierto de lunes a viernes."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s9", "choose_translation",
        ["Na quinta tenho consulta com o médico.", "Na terça tenho consulta com o médico.", "Na quinta tenho um encontro no bar."], 0),
    ORD("e10", "Monte a frase.", "s4"),
    LIS("e11", "Ouça e escreva a frase.", "s1", "dictation", accept=["Tienes que rellenar el formulario."]),
    MC("e12", "vocabulary", "Como se diz \"a assinatura\"?", "a assinatura", ["la firma", "la asignatura", "el nombre"], 0,
       "La asignatura é a matéria da escola."),
    MC("e13", "vocabulary", "Qual é o sentido de \"Los domingos está cerrado\"?", "Los domingos está cerrado.",
       ["Aos domingos está fechado.", "Aos domingos está aberto.", "Aos domingos está cheio."], 0),
]

LESSON = LESSON(
    "basico-t9-l2", "basico-t9", "Obrigações",
    "Tener que × hay que, necesitar sem de, para + infinitivo, os dados pessoais de um formulário e o horário.",
    ["Diferenciar tener que (pessoa) de hay que (regra geral)", "Usar necesitar sem de e para + infinitivo",
     "Preencher os dados pessoais de um formulário", "Perguntar e dizer o horário"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
