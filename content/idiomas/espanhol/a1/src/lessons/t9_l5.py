from common import *

FORMS = ""

vocabulary = [
    V("v-querido", "querido, querida", "querido, querida (na carta)", "adj.", "/keˈɾido, keˈɾida/", ["s1"],
      note="Para abrir uma mensagem a um amigo ou parente, com dois-pontos: Querida Lucía:"),
    V("v-estimado", "estimado, estimada", "prezado, prezada", "adj.", "/estiˈmado, estiˈmada/", ["s2"],
      note="Para abrir uma mensagem formal, com dois-pontos: Estimada señora:"),
    V("v-un-abrazo", "un abrazo", "um abraço", "expressão", "/un aˈbɾaθo/", ["s4"],
      note="Despedida informal, para amigos e família."),
    V("v-un-saludo", "un saludo", "atenciosamente; um abraço (neutro)", "expressão", "/un saˈludo/", ["s6"],
      note="Despedida neutra, boa para mensagens formais. Também: Saludos."),
    V("v-besos", "besos", "beijos", "expressão", "/ˈbesos/", ["s5"],
      note="Despedida carinhosa, para amigos próximos e família."),
    V("v-domicilio", "el domicilio", "o endereço (residencial)", "subst. m.", "/el domiˈθiljo/", ["s7"],
      note="Palavra dos formulários. Na conversa, la dirección."),
]

grammar = [
    G("g1", "A mensagem informal", [
        TXT("Uma mensagem para um amigo tem três partes: a saudação com **dois-pontos** (**Querida Lucía:**, "
            "**Querido Mateo:**, **Hola, Bruna:**), o texto (o que está acontecendo, os planos com **ir a**, um pedido "
            "com **¿Puedes…?**) e a despedida (**Un abrazo**, **Besos**, **Hasta pronto**) com o nome."),
        TAB(["Parte", "Informal", "Formal"], [
            ["saudação", "Querida Lucía:", "Estimada señora:"],
            ["pedido", "¿Puedes traer un vino?", "¿Puede usted…?"],
            ["despedida", "Un abrazo / Besos", "Un saludo"],
        ]),
        EX("s1"), EX("s3"), EX("s4"), EX("s5"), EX("s8"),
        WARN("✗ Querida Lucía, (com vírgula, como no português) → ✓ Querida Lucía:\n\n"
             "✗ Querido Lucía: → ✓ Querida Lucía: (querido concorda com a pessoa)\n\n"
             "✗ Beijos. → ✓ Besos."),
        TIP("O **x** = /ks/ de **excursión** e **próximo** aparece muito nos planos: \"El próximo sábado voy a hacer una "
            "excursión\". Leia em voz alta: PRÓK-si-mo, eks-kur-SIÓN."),
    ], practice=["e1", "e3", "e4"], minutes=5),
    G("g2", "A mensagem formal e o formulário", [
        TXT("Na mensagem formal, use **usted** e abra com **Estimado señor:** ou **Estimada señora:** (com o "
            "sobrenome, se souber). Feche com **Un saludo** e o nome completo. No formulário, os campos mais comuns são "
            "**nombre**, **apellidos**, **fecha de nacimiento**, **domicilio**, **teléfono**, **correo electrónico** e "
            "**firma**. É a primeira tarefa da prova escrita do DELE A1; a segunda é uma mensagem curta como a da "
            "Júlia."),
        EX("s2"), EX("s6"), EX("s7"), EX("s9"),
        CULT("Nas mensagens espanholas, os dois-pontos depois da saudação são a regra, também nos e-mails de trabalho. "
             "E **Un saludo** serve para quase tudo: é educado sem ser frio."),
    ], practice=["e2", "e5"], minutes=4),
]

sentences = [
    S("s1", "Querida Lucía:", "Querida Lucía,"),
    S("s2", "Estimada señora:", "Prezada senhora,"),
    S("s3", "¿Qué tal en Toledo?", "Como está aí em Toledo?"),
    S("s4", "Un abrazo, Júlia.", "Um abraço, Júlia."),
    S("s5", "Besos y hasta pronto.", "Beijos e até logo."),
    S("s6", "Un saludo, Thiago Lima.", "Atenciosamente, Thiago Lima."),
    S("s7", "Mi domicilio es calle del Olivo, 12.", "Meu endereço é calle del Olivo, 12.",
      tts="Mi domicilio es calle del Olivo, doce."),
    S("s8", "Querido Mateo: ¿Te apetece venir el lunes?", "Querido Mateo, está a fim de vir na segunda?"),
    S("s9", "Le escribo para dar mis datos personales.", "Escrevo à senhora para passar os meus dados pessoais."),
]

situations = [
    SIT("d1", "Texto: a mensagem da Júlia para a Lucía",
        "Sábado, 14 de novembro. A Lucía passa o fim de semana em Toledo com o Sergio, e a Júlia escreve para ela.",
        ["julia"], [
            L("d1-1", "julia", "Querida Lucía:", "Querida Lucía,"),
            L("d1-2", "julia", "¿Qué tal en Toledo con Sergio?", "Como está aí em Toledo com o Sergio?"),
            L("d1-3", "julia", "Aquí estamos bien. Hoy hace sol, pero hace frío.", "Aqui estamos bem. Hoje está fazendo sol, mas está frio."),
            L("d1-4", "julia", "El lunes treinta es el cumpleaños de Thiago y vamos a hacer una cena en casa.",
              "Na segunda, dia trinta, é o aniversário do Thiago, e vamos fazer um jantar em casa."),
            L("d1-5", "julia", "¿Puedes traer un vino de Toledo?", "Você pode trazer um vinho de Toledo?"),
            L("d1-6", "julia", "Un abrazo y hasta pronto, Júlia.", "Um abraço e até logo, Júlia."),
        ], minutes=2),
    SIT("d2", "Feliz aniversário, Thiago!",
        "Segunda, 30 de novembro, às 21h, em casa. O Thiago comemora 29 anos com a Júlia, a Lucía e o Mateo.",
        ["lucia", "thiago", "mateo", "julia"], [
            L("d2-1", "lucia", "¡Felicidades, Thiago! ¿Cuántos años tienes?", "Parabéns, Thiago! Quantos anos você faz?"),
            L("d2-2", "thiago", "Veintinueve. ¡Muchas gracias!", "Vinte e nove. Muito obrigado!"),
            L("d2-3", "mateo", "Aquí están los pasteles de queso.", "Aqui estão os doces de queijo."),
            L("d2-4", "thiago", "¡Qué bonitos! Muchas gracias, Mateo.", "Que bonitos! Muito obrigado, Mateo.",
              note="O Thiago esperava o pastel brasileiro, frito e salgado. Na Espanha, el pastel é doce."),
            L("d2-5", "julia", "Y la tarta es de doña Carmen.", "E o bolo é da dona Carmen."),
            L("d2-6", "mateo", "¿Qué vas a hacer el año que viene, Thiago?", "O que você vai fazer no ano que vem, Thiago?"),
            L("d2-7", "thiago", "Voy a trabajar mucho en la empresa nueva.", "Vou trabalhar muito na empresa nova.",
              note="O Thiago quase disse ✗ Voy trabajar. Ir a + infinitivo sempre com a."),
            L("d2-8", "lucia", "¡Y vas a hablar español muy bien!", "E vai falar espanhol muito bem!"),
            L("d2-9", "thiago", "¡Claro! Ahora hablo un poco.", "Claro! Agora eu falo um pouco."),
            L("d2-10", "mateo", "En diciembre voy a Bogotá. ¿Te apetece visitar Colombia el año que viene?",
              "Em dezembro vou a Bogotá. Está a fim de visitar a Colômbia no ano que vem?"),
            L("d2-11", "thiago", "¡Por supuesto! Es una buena idea.", "Com certeza! É uma boa ideia."),
            L("d2-12", "julia", "¡Vamos a comer la tarta!", "Vamos comer o bolo!"),
        ], minutes=4),
]

EMAIL = ("Querida Lucía: ¿Qué tal en Toledo con Sergio? Aquí estamos bien. Hoy hace sol, pero hace frío. El lunes treinta es "
         "el cumpleaños de Thiago y vamos a hacer una cena en casa. ¿Puedes traer un vino de Toledo? Un abrazo y hasta "
         "pronto, Júlia.")
FORM = ("Nombre: Thiago. Apellidos: Lima. Fecha de nacimiento: 30/11/1997. Domicilio: calle del Olivo, 12, 3.º B, "
        "28012 Madrid. Teléfono: 600 000 001. Correo electrónico: thiago.lima@example.com. Firma: Thiago Lima.")

exercises = [
    MC("e1", "grammar", "Como começa uma mensagem para uma amiga?", "Saudação para a Lucía",
       ["Querida Lucía:", "Querida Lucía,", "Querido Lucía:"], 0, "Em espanhol, a saudação leva dois-pontos."),
    MC("e2", "grammar", "Como começa uma mensagem formal para uma senhora?", "Saudação formal",
       ["Estimada señora:", "Querida señora,", "Hola, señora,"], 0),
    MC("e3", "vocabulary", "Para uma amiga próxima, qual despedida é mais carinhosa?", "Despedida carinhosa",
       ["Besos.", "Un saludo.", "Estimada señora."], 0),
    FB("e4", "grammar", "Complete a saudação para o Mateo.", "[[a]] Mateo: ¿Te apetece venir el lunes?", {"a": ["Querido"]},
       "Mateo é homem: querido."),
    MC("e5", "vocabulary", "Num formulário, domicilio é…", "domicilio", ["o endereço de casa", "o telefone", "a assinatura"], 0),
    MC("e6", "reading", "Leia a mensagem da Júlia. O que ela pede à Lucía?", "O que a Júlia pede à Lucía?",
       ["Trazer um vinho de Toledo", "Comprar o bolo", "Voltar no sábado"], 0, passage=EMAIL),
    MC("e7", "reading", "Leia de novo. Quando é o aniversário do Thiago?", "Quando é o aniversário do Thiago?",
       ["Na segunda, dia 30", "No sábado, dia 14", "No domingo, dia 15"], 0, passage=EMAIL),
    MC("e8", "reading", "Leia o formulário do Thiago. Qual é a data de nascimento dele?", "Qual é a data de nascimento do Thiago?",
       ["30 de novembro de 1997", "12 de novembro de 1997", "30 de dezembro de 1997"], 0, passage=FORM),
    MC("e9", "reading", "Leia o formulário de novo. Onde o Thiago mora?", "Onde o Thiago mora?",
       ["Na calle del Olivo, em Madrid", "Em Toledo", "Em Salvador"], 0, passage=FORM),
    LIS("e10", "Ouça e escolha o que foi dito.", "s3", "choose_text",
        ["¿Qué tal en Toledo?", "¿Qué tal en Madrid?", "¿Qué tal el viaje?"], 0),
    LIS("e11", "Ouça e escolha a tradução.", "s9", "choose_translation",
        ["Escrevo à senhora para passar os meus dados pessoais.", "Escrevo à senhora para pedir um formulário.",
         "Escrevo para a minha família."], 0),
    ORD("e12", "Monte a frase.", "s9"),
    LIS("e13", "Ouça e escreva a despedida.", "s5", "dictation", accept=["Besos y hasta pronto."]),
]

LESSON = LESSON(
    "basico-t9-l5", "basico-t9", "Integração: um e-mail e um formulário",
    "A mensagem informal (Querida Lucía:) e a formal (Estimada señora:), as despedidas, o formulário e o aniversário "
    "do Thiago, preparando a prova escrita do DELE A1.",
    ["Escrever uma mensagem informal com saudação, texto e despedida", "Abrir e fechar uma mensagem formal",
     "Ler e preencher um formulário com os dados pessoais", "Usar o Tópico inteiro numa conversa de festa"],
    30, 60, vocabulary, grammar, sentences, situations, exercises)
