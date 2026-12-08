"""Conteúdo próprio do Exame de Progressão do Espanhol A1 (basico-exame).

- READING: 6 textos curtos inéditos (avisos, mensagens, cardápio, anúncio, postal), 3 perguntas cada,
  com pergunta e alternativas em espanhol, como no DELE A1.
- LISTENING: 8 diálogos longos inéditos (6 falas ou mais) com o elenco fixo: (quem fala, fala, tradução).
  O texto e a tradução mostram quem fala; o áudio (ttsText) lê só as falas. 2 perguntas cada, com pergunta e alternativas em espanhol. A alternativa certa vem primeiro;
  o app embaralha.
Só vocabulário e gramática ensinados no A1 (o validador confere com o léxico do Nível inteiro).
"""

READING = [
    {
        "id": "r1",
        "passage": "GIMNASIO OLIVO. Horario: de lunes a viernes, de 7:00 a 22:00; los sábados, de 9:00 a 14:00. Los "
                   "domingos está cerrado. Los martes y los jueves, a las 19:00, hay clase de tenis. Para hacer "
                   "deporte aquí, hay que rellenar un formulario y pagar el primer mes.",
        "questions": [
            ("¿Cuándo está cerrado el gimnasio?", ["Los domingos.", "Los sábados.", "Los lunes."]),
            ("¿A qué hora cierra el gimnasio el sábado?",
             ["A las dos de la tarde.", "A las diez de la noche.", "A las siete de la mañana."]),
            ("¿Qué hay que hacer para hacer deporte en el gimnasio?",
             ["Rellenar un formulario y pagar.", "Llevar el pasaporte.", "Tener el carné de conducir."]),
        ],
    },
    {
        "id": "r2",
        "passage": "Hola, Júlia: ¿Qué tal en Madrid? Toledo es muy bonito. Hoy hace sol, pero hace frío. Estoy aquí "
                   "con Sergio. Por la mañana vamos a visitar el museo, y por la tarde vamos a comer en un restaurante "
                   "pequeño. "
                   "El domingo volvemos a casa en tren. Besos, Lucía.",
        "questions": [
            ("¿Con quién está Lucía en Toledo?", ["Con su hermano.", "Con Júlia.", "Con su madre."]),
            ("¿Qué tiempo hace en Toledo?", ["Hace sol y frío.", "Llueve mucho.", "Hace mucho calor."]),
            ("¿Cómo vuelve Lucía a Madrid?", ["En tren.", "En coche.", "En autobús."]),
        ],
    },
    {
        "id": "r3",
        "passage": "BAR DE LA ESQUINA. Menú del día: 12,50 €. De primero: verdura o huevos con patatas. De segundo: "
                   "pollo o pescado. De postre: fruta o café. Con pan y agua. Abierto de martes a domingo.",
        "questions": [
            ("¿Cuánto cuesta el menú del día?",
             ["Doce euros con cincuenta.", "Diez euros.", "Quince euros con cincuenta."]),
            ("¿Qué hay de segundo?", ["Pollo o pescado.", "Verdura o huevos.", "Fruta o café."]),
            ("¿Qué día está cerrado el bar?", ["El lunes.", "El domingo.", "El martes."]),
        ],
    },
    {
        "id": "r4",
        "passage": "Júlia: Mañana, a las nueve, vamos en mi coche a Toledo para ver una casa. Tienes que llevar el "
                   "ordenador y los papeles. Volvemos a Madrid a las tres. Un saludo, Javier.",
        "questions": [
            ("¿Cómo van a Toledo?", ["En el coche de Javier.", "En tren.", "En autobús."]),
            ("¿Qué tiene que llevar Júlia?", ["El ordenador y los papeles.", "El pasaporte.", "Una tarta."]),
            ("¿A qué hora vuelven a Madrid?", ["A las tres.", "A las nueve.", "A las diez."]),
        ],
    },
    {
        "id": "r5",
        "passage": "Habitación en un piso para compartir en Lavapiés. El piso tiene tres habitaciones, un salón grande "
                   "y una terraza. Está cerca del metro y del supermercado. Precio: 450 € al mes. Teléfono: "
                   "600 000 002.",
        "questions": [
            ("¿Cuántas habitaciones tiene el piso?", ["Tres.", "Dos.", "Una."]),
            ("¿Cuánto cuesta la habitación?",
             ["Cuatrocientos cincuenta euros al mes.", "Cuatrocientos euros al mes.", "Quinientos euros al mes."]),
            ("¿Qué hay cerca del piso?", ["El metro y el supermercado.", "El hospital y el museo.", "La estación de tren."]),
        ],
    },
    {
        "id": "r6",
        "passage": "Querido Thiago: ¿Qué tal el trabajo nuevo? Aquí en Bogotá estoy de vacaciones con mi familia. Mis "
                   "hermanas, Camila y Sofía, son muy simpáticas. En Bogotá no hace calor: siempre es primavera. "
                   "Todos los días toco la guitarra con mi padre. Vuelvo a Madrid en enero. Un abrazo, Mateo.",
        "questions": [
            ("¿Dónde está Mateo?", ["En Bogotá, con su familia.", "En Madrid, en el bar.", "En Toledo, con Thiago."]),
            ("¿Qué hace Mateo todos los días?",
             ["Toca la guitarra con su padre.", "Juega al fútbol con sus hermanas.", "Trabaja en un bar."]),
            ("¿Cuándo vuelve Mateo a Madrid?", ["En enero.", "En diciembre.", "En febrero."]),
        ],
    },
]

LISTENING = [
    {
        "id": "a1", "title": "Fútbol el domingo",
        "lines": [
            ("Thiago", "Mateo, ¿jugamos al fútbol el sábado?", "Mateo, vamos jogar futebol no sábado?"),
            ("Mateo", "El sábado no puedo, es que trabajo en el bar.", "No sábado não posso, é que trabalho no bar."),
            ("Thiago", "¿Y el domingo?", "E no domingo?"),
            ("Mateo", "Vale, el domingo a las once en el parque.", "Tá bom, no domingo às onze no parque."),
            ("Thiago", "¡Genial! Hasta el domingo.", "Ótimo! Até domingo."),
            ("Mateo", "Hasta el domingo, Thiago.", "Até domingo, Thiago."),
        ],
        "questions": [
            ("¿Por qué no puede jugar Mateo el sábado?",
             ["Porque trabaja en el bar.", "Porque está enfermo.", "Porque tiene que estudiar."]),
            ("¿Cuándo juegan al fútbol?", ["El domingo a las once.", "El sábado a las once.", "El domingo a la una."]),
        ],
    },
    {
        "id": "a2", "title": "Júlia está mal",
        "lines": [
            ("Lucía", "Júlia, ¿qué te pasa?", "Júlia, o que você tem?"),
            ("Júlia", "Me duele mucho la cabeza y tengo un poco de fiebre.", "Minha cabeça dói muito e estou com um pouco de febre."),
            ("Lucía", "¿Te duele la garganta?", "Sua garganta dói?"),
            ("Júlia", "No, la garganta no. Pero estoy muy cansada.", "Não, a garganta não. Mas estou muito cansada."),
            ("Lucía", "Tienes que descansar. Hoy no vas a la oficina.", "Você tem que descansar. Hoje você não vai ao escritório."),
            ("Júlia", "Vale. Voy a dormir un poco.", "Tá bom. Vou dormir um pouco."),
        ],
        "questions": [
            ("¿Qué le duele a Júlia?", ["La cabeza.", "La garganta.", "El estómago."]),
            ("¿Qué tiene que hacer Júlia hoy?", ["Descansar en casa.", "Ir a la oficina.", "Ir a la farmacia."]),
        ],
    },
    {
        "id": "a3", "title": "No bar",
        "lines": [
            ("Mateo", "Buenos días, Javier. ¿Qué te pongo?", "Bom dia, Javier. O que vai ser?"),
            ("Javier", "Un cortado y una tostada con tomate, por favor.", "Um café pingado e uma torrada com tomate, por favor."),
            ("Mateo", "¿Algo más?", "Mais alguma coisa?"),
            ("Javier", "Sí, una botella de agua. ¿Cuánto es?", "Sim, uma garrafa de água. Quanto é?"),
            ("Mateo", "Son cuatro euros con veinte.", "São quatro euros e vinte."),
            ("Javier", "Aquí tienes. ¡Hasta luego, Mateo!", "Aqui está. Até mais, Mateo!"),
        ],
        "questions": [
            ("¿Qué pide Javier para beber?", ["Un cortado y agua.", "Un café con leche.", "Una caña."]),
            ("¿Cuánto paga Javier?", ["Cuatro euros con veinte.", "Cuatro euros con cincuenta.", "Dos euros con veinte."]),
        ],
    },
    {
        "id": "a4", "title": "Onde fica a farmácia?",
        "lines": [
            ("Thiago", "Perdone, doña Carmen, ¿hay una farmacia por aquí?", "Com licença, dona Carmen, tem uma farmácia por aqui?"),
            ("Carmen", "Sí, hijo. Tiene que ir recto y girar a la derecha.", "Tem, meu filho. O senhor tem que ir reto e virar à direita."),
            ("Carmen", "La farmacia está al lado del supermercado.", "A farmácia fica ao lado do supermercado."),
            ("Thiago", "¿Está lejos?", "É longe?"),
            ("Carmen", "No, está a dos calles.", "Não, fica a duas quadras."),
            ("Thiago", "Muchas gracias.", "Muito obrigado."),
        ],
        "questions": [
            ("¿Dónde está la farmacia?", ["Al lado del supermercado.", "Delante del banco.", "En la plaza."]),
            ("¿La farmacia está lejos?", ["No, está a dos calles.", "Sí, está muy lejos.", "Sí, hay que coger el metro."]),
        ],
    },
    {
        "id": "a5", "title": "Planos para o fim de semana",
        "lines": [
            ("Júlia", "Javier, ¿qué vas a hacer el fin de semana?", "Javier, o que você vai fazer no fim de semana?"),
            ("Javier", "Voy a visitar a mi madre en Toledo con Ana y los chicos.", "Vou visitar a minha mãe em Toledo com a Ana e as crianças."),
            ("Júlia", "¡Qué bien! ¿Vais en tren?", "Que bom! Vocês vão de trem?"),
            ("Javier", "No, vamos en coche. Volvemos el domingo por la noche.", "Não, vamos de carro. Voltamos no domingo à noite."),
            ("Júlia", "Yo voy a estudiar inglés y a pasear por el Retiro.", "Eu vou estudar inglês e passear pelo Retiro."),
            ("Javier", "¡Qué buen plan!", "Que bom programa!"),
        ],
        "questions": [
            ("¿A quién va a visitar Javier?", ["A su madre.", "A su hermano.", "A un amigo."]),
            ("¿Cómo va Javier a Toledo?", ["En coche.", "En tren.", "En autobús."]),
        ],
    },
    {
        "id": "a6", "title": "Chuva e frio",
        "lines": [
            ("Thiago", "Lucía, ¿qué tiempo hace hoy?", "Lucía, como está o tempo hoje?"),
            ("Lucía", "Hace mucho frío y llueve.", "Está muito frio e está chovendo."),
            ("Thiago", "Vale, llevo el abrigo negro.", "Tá bom, vou com o casaco preto."),
            ("Lucía", "Y el paraguas, Thiago.", "E o guarda-chuva, Thiago."),
            ("Thiago", "¿El paraguas? No tengo paraguas.", "O guarda-chuva? Não tenho guarda-chuva."),
            ("Lucía", "Yo tengo dos. Tú llevas el rojo.", "Eu tenho dois. Você leva o vermelho."),
        ],
        "questions": [
            ("¿Qué tiempo hace?", ["Hace frío y llueve.", "Hace sol y calor.", "Está nublado, pero no llueve."]),
            ("¿Qué paraguas lleva Thiago?", ["El rojo.", "El negro.", "El azul."]),
        ],
    },
    {
        "id": "a7", "title": "Um café com doña Carmen",
        "lines": [
            ("Carmen", "Júlia, ¿le apetece tomar un café en mi casa esta tarde?", "Júlia, a senhora está a fim de tomar um café na minha casa hoje à tarde?"),
            ("Júlia", "Lo siento, doña Carmen, es que esta tarde trabajo.", "Sinto muito, dona Carmen, é que hoje à tarde eu trabalho."),
            ("Carmen", "¡Qué pena! ¿Y mañana?", "Que pena! E amanhã?"),
            ("Júlia", "Mañana sí. ¿A qué hora?", "Amanhã sim. A que horas?"),
            ("Carmen", "A las cinco.", "Às cinco."),
            ("Júlia", "De acuerdo. Hasta mañana.", "Combinado. Até amanhã."),
        ],
        "questions": [
            ("¿Por qué no puede Júlia esta tarde?", ["Porque trabaja.", "Porque está enferma.", "Porque va al cine."]),
            ("¿Cuándo toman el café?", ["Mañana a las cinco.", "Esta tarde a las cinco.", "Mañana a las seis."]),
        ],
    },
    {
        "id": "a8", "title": "As compras do jantar",
        "lines": [
            ("Júlia", "Thiago, ¿qué necesitamos para la cena?", "Thiago, do que a gente precisa para o jantar?"),
            ("Thiago", "Un kilo de tomates, una botella de vino y pan.", "Um quilo de tomates, uma garrafa de vinho e pão."),
            ("Júlia", "¿Y queso?", "E queijo?"),
            ("Thiago", "Sí, queso también. Y unas naranjas para el desayuno.", "Sim, queijo também. E umas laranjas para o café da manhã."),
            ("Júlia", "Vale. ¿Vamos al mercado ahora?", "Tá bom. Vamos ao mercado agora?"),
            ("Thiago", "Sí, el mercado cierra a las dos.", "Vamos, o mercado fecha às duas."),
        ],
        "questions": [
            ("¿Qué compran para el desayuno?", ["Unas naranjas.", "Un kilo de tomates.", "Una botella de vino."]),
            ("¿A qué hora cierra el mercado?", ["A las dos.", "A las doce.", "A las diez."]),
        ],
    },
]
