"""Conteúdo dos 2 Simulados no formato do DELE A1 (dele-a1-1, dele-a1-2), Espanhol A1 (Método Alpha).

Formato oficial (Especificaciones DELE A1 2020 e Modelo 0 v2020, Instituto Cervantes), só as provas de compreensão:
  Comprensión de lectura (45 min, 25 itens)
    T1  texto epistolar de 150–175 palavras, 5 perguntas de 3 opções; a última com 3 figuras
    T2  9 textos muito curtos (20–30 palavras, A–I) para 6 enunciados
    T3  9 anúncios (20–30 palavras, A–I) para 6 pessoas (10–25 palavras)
    T4  texto de 175–210 palavras (página de agenda cultural), 8 perguntas de 3 opções
  Comprensión auditiva (25 min, 25 itens, cada áudio no máximo 2 vezes)
    T1  5 diálogos curtos (2 a 4 falas, 30–40 palavras), pergunta com 3 figuras
    T2  5 mensagens ou avisos (15–30 palavras) para 5 de 8 figuras (A–H)
    T3  8 enunciados de um monólogo (15–25 palavras): 8 inícios para 8 de 11 finais
    T4  conversa de 160–185 palavras, 7 frases para completar com 8 opções

Convenções: nas perguntas de 3 opções, a certa vem primeiro (o build fixa a posição por hash; a prova é fixa, sem
embaralhar). As figuras são chaves de src/figures.py. Só o elenco fixo fala; só vocabulário e gramática do A1
(o validador confere com o léxico do Nível inteiro) e nenhuma frase de 4+ palavras repetida das lições, do Exame
ou do outro Simulado.
"""

MOCKS = [
    # ════════════════════════════════════════ Simulado #1 ════════════════════════════════════════
    {
        "id": "dele-a1-1",
        "n": 1,
        "lectura": {
            "t1": {
                "intro": "um e-mail de Júlia para a irmã, Bruna",
                "passage": (
                    "Querida Bruna:\n"
                    "¿Qué tal estás? Yo estoy muy contenta, porque el mes que viene vienes a Madrid. Tu avión llega "
                    "a Barajas el sábado 9 de enero, a las diez de la mañana. Thiago va a ir conmigo al aeropuerto y "
                    "después vamos a casa en metro.\n"
                    "Mi piso es pequeño, pero tiene un salón grande con muchas ventanas. Vas a dormir en mi "
                    "habitación y yo voy a dormir en el sofá. Lucía, mi compañera de piso, también quiere conocer a "
                    "mi hermana.\n"
                    "En enero hace mucho frío en Madrid. Tienes que traer un abrigo. No necesitas paraguas: en casa "
                    "tenemos dos.\n"
                    "El domingo vamos a visitar un museo del centro y, por la tarde, vamos a pasear por el Retiro. "
                    "Por la noche, Mateo nos invita a cenar en el bar de la esquina. Mateo es camarero y es muy simpático.\n"
                    "¿Qué te apetece hacer en Madrid? ¿Me escribes esta semana?\n"
                    "Besos,\n"
                    "Júlia"
                ),
                "questions": [
                    ("¿Cuándo llega Bruna a Madrid?",
                     ["El sábado por la mañana.", "El sábado por la noche.", "El domingo por la mañana."],
                     "O avião chega a Barajas no sábado, 9 de janeiro, às dez da manhã."),
                    ("¿Cómo van a ir del aeropuerto a casa?",
                     ["En metro.", "En coche.", "En autobús."],
                     "Júlia escreve que, depois do aeroporto, vão para casa de metrô."),
                    ("¿Dónde va a dormir Bruna?",
                     ["En la habitación de Júlia.", "En el sofá del salón.", "En la casa de Lucía."],
                     "Bruna vai dormir no quarto da Júlia; quem dorme no sofá é a Júlia."),
                    ("¿Qué van a hacer el domingo por la noche?",
                     ["Cenar en el bar.", "Pasear por el Retiro.", "Visitar un museo."],
                     "O museu é de manhã e o Retiro à tarde; à noite, jantam no bar da esquina com o convite do Mateo."),
                ],
                "image_question": ("¿Qué tiene que llevar Bruna a Madrid?", ["abrigo", "paraguas", "gafas"],
                                   "Em janeiro faz muito frio: Bruna tem de levar um casaco. Guarda-chuva não precisa, "
                                   "porque em casa há dois."),
            },
            "t2": {
                "texts": [
                    "Thiago: Hoy no hay leche y tampoco hay pan para el desayuno. ¿Puedes comprar una botella de "
                    "leche y pan en el supermercado de la esquina? Gracias. Lucía.",
                    "Martes 15: a las nueve, cita con el médico. A las once, clase de inglés en la academia. Por la "
                    "noche, cena en casa de Javier.",
                    "FARMACIA DEL OLIVO. Abierta de lunes a sábado, de nueve de la mañana a diez de la noche. Los "
                    "domingos está abierta por la mañana, de diez a dos.",
                    "GIMNASIO. Las clases de baloncesto empiezan el lunes 11 de enero, a las siete de la tarde. Hay "
                    "que llevar ropa de deporte y una botella de agua.",
                    "Hola, Thiago: El sábado hay un concierto de guitarra en el bar. Empieza a las diez de la noche y "
                    "la entrada cuesta cinco euros. ¿Vienes? Mateo.",
                    "Vecinos: El martes no hay agua en los pisos de diez de la mañana a dos de la tarde. Lo siento "
                    "mucho. Doña Carmen.",
                    "TIENDA DE ROPA. Esta semana, abrigos a cincuenta euros y zapatos a treinta euros. Abierto de "
                    "lunes a sábado, de diez de la mañana a nueve de la noche.",
                    "Júlia: Mañana no voy a la oficina porque estoy enfermo. Por favor, tienes que llamar a la "
                    "empresa de Toledo por la mañana. Gracias. Javier.",
                    "RESTAURANTE LA PLAZA. Menú del día de lunes a viernes: primero, segundo, postre, pan y agua, "
                    "catorce euros. Sábados y domingos, cerrado.",
                ],
                "items": [
                    ("Esta persona no va a trabajar mañana.", "H",
                     "Javier não vai ao escritório amanhã porque está doente."),
                    ("Una persona necesita algo para desayunar.", "A",
                     "Lucía pede leite e pão para o café da manhã."),
                    ("Aquí puedes comprar algo el domingo por la mañana.", "C",
                     "A farmácia abre aos domingos de manhã, das dez às duas."),
                    ("Esta persona invita a un amigo a un concierto.", "E",
                     "Mateo convida Thiago para o show de violão no bar."),
                    ("Esta persona va al médico.", "B",
                     "Na agenda: terça, às nove, consulta com o médico."),
                    ("Para esta clase necesitas algo para beber.", "D",
                     "Nos treinos de basquete do ginásio é preciso levar uma garrafa de água."),
                ],
            },
            "t3": {
                "ads": [
                    "ACADEMIA LAVAPIÉS. Clases de inglés y de portugués de lunes a jueves, de siete a nueve de la "
                    "noche. Precio: noventa euros al mes.",
                    "HABITACIÓN EN UN PISO DE LAVAPIÉS. Habitación grande en un piso con dos chicas, cerca del metro. "
                    "Precio: trescientos ochenta euros al mes. Teléfono: 600 000 002.",
                    "CLASES DE GUITARRA Y PIANO. Un profesor de música da clases en tu casa los sábados y los "
                    "domingos. Precio: veinte euros la hora.",
                    "TIENDA DE BICICLETAS. Bicicletas nuevas a doscientos euros. También hay bicicletas pequeñas para "
                    "los hijos. Abierto de martes a domingo, en la calle del Olivo.",
                    "RESTAURANTE COLOMBIANO. Comida de Bogotá en el centro de Madrid. Menú del día: doce euros, con "
                    "café. Los lunes, cerrado.",
                    "EXCURSIÓN A TOLEDO. El sábado, el autobús sale de la plaza a las ocho de la mañana y vuelve a "
                    "las siete de la tarde. Precio: treinta euros.",
                    "FÚTBOL EN EL PARQUE. Jugamos al fútbol todos los domingos a las once en el Retiro. No hay que "
                    "pagar. Puedes venir con tus amigos.",
                    "CLASES DE COCINA. Los viernes por la tarde vamos a cocinar platos españoles de pescado y de "
                    "carne. Precio: cuarenta euros la clase.",
                    "VACACIONES EN LA PLAYA. Una semana en un hotel cerca de la playa, en julio o en agosto. Precio: "
                    "quinientos euros por persona, con el desayuno.",
                ],
                "items": [
                    ("Sergio", "Quiero aprender a tocar la guitarra, pero de lunes a viernes trabajo mucho y no "
                               "tengo tiempo.", "C",
                     "O professor de violão vai à casa do aluno no fim de semana."),
                    ("Ana", "Mis hijos quieren montar en bicicleta y yo quiero comprar dos bicicletas para ellos.",
                     "D", "A loja de bicicletas tem bicicletas pequenas para os filhos."),
                    ("Bruna", "Voy a vivir en Madrid el año que viene y necesito una habitación cerca del metro.",
                     "B", "O anúncio B oferece um quarto perto do metrô."),
                    ("Elena", "Me gusta mucho viajar, pero no tengo coche. Quiero visitar una ciudad bonita el "
                              "sábado.", "F", "A excursão a Toledo vai de ônibus, no sábado."),
                    ("Pablo", "Me encanta jugar al fútbol en el parque los domingos con mis amigos.", "G",
                     "Futebol no Retiro, aos domingos, e pode ir com os amigos."),
                    ("Marta", "Quiero hablar bien inglés. Por la tarde, después de clase, tengo tiempo para "
                              "estudiar.", "A", "A academia tem inglês à noite, de segunda a quinta."),
                ],
            },
            "t4": {
                "intro": "a agenda cultural de um fim de semana em Lavapiés",
                "passage": (
                    "FIN DE SEMANA EN LAVAPIÉS\n"
                    "VIERNES\n"
                    "Concierto de música colombiana en la plaza, a las nueve de la noche. No hay que pagar entrada.\n"
                    "Cine en el parque: una película española a las diez de la noche. La entrada cuesta tres euros. Puedes llevar tu silla.\n"
                    "SÁBADO\n"
                    "Mercado de fruta y verdura en la calle del Olivo, de nueve de la mañana a dos de la tarde. También hay pan y queso.\n"
                    "Exposición de fotos de Madrid en el museo del barrio, de diez de la mañana a ocho de la tarde. "
                    "Entrada: cinco euros; para estudiantes, dos euros con cincuenta.\n"
                    "Aprender a bailar: clase en la academia del barrio, a las seis de la tarde. Hay que reservar por "
                    "teléfono.\n"
                    "DOMINGO\n"
                    "Excursión en bicicleta por Madrid. Salimos de la plaza a las diez de la mañana y volvemos a la "
                    "una. Tienes que llevar tu bicicleta y una botella de agua.\n"
                    "Comida en la plaza: tapas y bocadillos a dos euros, de una a cuatro de la tarde. Los vecinos del "
                    "barrio cocinan para la fiesta."
                ),
                "questions": [
                    ("¿Dónde es el concierto del viernes?", ["En la plaza.", "En el parque.", "En el museo."],
                     "O show de música colombiana é na praça, às nove da noite."),
                    ("¿Cuánto cuesta la entrada del cine?", ["Tres euros.", "Cinco euros.", "No hay que pagar."],
                     "O cinema no parque custa três euros; o show da praça é que é de graça."),
                    ("¿Qué hay en la calle del Olivo el sábado?", ["Un mercado.", "Un concierto.", "Una excursión."],
                     "No sábado há um mercado de frutas e verduras na calle del Olivo."),
                    ("¿Cuánto paga un estudiante en la exposición?",
                     ["Dos euros con cincuenta.", "Cinco euros.", "Tres euros."],
                     "A entrada custa cinco euros; para estudantes, dois euros e cinquenta."),
                    ("¿Qué hay que hacer para ir a la clase de la academia?",
                     ["Reservar por teléfono.", "Llevar agua.", "Pagar cinco euros."],
                     "Para aprender a dançar na academia é preciso reservar por telefone."),
                    ("¿A qué hora vuelve la excursión en bicicleta?", ["A la una.", "A las diez.", "A las cuatro."],
                     "Saem da praça às dez e voltam à uma."),
                    ("¿Qué tienen que llevar las personas de la excursión?",
                     ["Su bicicleta y agua.", "Un mapa y un bocadillo.", "Ropa de deporte."],
                     "O texto diz: é preciso levar a sua bicicleta e uma garrafa de água."),
                    ("¿Qué comida hay en la plaza el domingo?",
                     ["Tapas y bocadillos.", "Pescado y carne.", "Fruta y verdura."],
                     "No domingo há tapas e sanduíches a dois euros na praça."),
                ],
            },
        },
        "auditiva": {
            "t1": [
                {"lines": [("Thiago", "Lucía, ¿compramos manzanas para el postre?",
                            "Lucía, a gente compra maçãs para a sobremesa?"),
                           ("Lucía", "No, hoy las manzanas están muy caras. Prefiero un kilo de naranjas para el desayuno.",
                            "Não, hoje as maçãs estão muito caras. Prefiro um quilo de laranjas para o café da manhã."),
                           ("Thiago", "Vale. ¿Y tomates para la cena?", "Tá. E tomates para o jantar?"),
                           ("Lucía", "No, tomates tenemos en casa.", "Não, tomates a gente tem em casa.")],
                 "question": "¿Qué compra Lucía?", "options": ["naranjas", "manzanas", "tomates"],
                 "expl": "As maçãs estão caras e há tomates em casa: Lucía compra um quilo de laranjas."},
                {"lines": [("Javier", "Júlia, ¿el tren a Toledo sale a las nueve?",
                            "Júlia, o trem para Toledo sai às nove?"),
                           ("Júlia", "No, sale a las diez y cuarto. Tenemos que estar en la estación a las diez.",
                            "Não, sai às dez e quinze. Temos de estar na estação às dez."),
                           ("Javier", "Vale, voy a la estación en metro.", "Tá, eu vou para a estação de metrô.")],
                 "question": "¿A qué hora sale el tren?", "options": ["reloj-1015", "reloj-0900", "reloj-1000"],
                 "expl": "O trem sai às dez e quinze; às dez é a hora de estar na estação."},
                {"lines": [("Thiago", "Mateo, ¿vamos al parque esta tarde?", "Mateo, vamos ao parque hoje à tarde?"),
                           ("Mateo", "Hoy no, Thiago. Hace mucho viento y está nublado. No llueve, pero hace frío.",
                            "Hoje não, Thiago. Está ventando muito e está nublado. Não chove, mas está frio."),
                           ("Thiago", "Vale, ¿vamos al cine? Hay una película española a las seis.",
                            "Tá, vamos ao cinema? Tem um filme espanhol às seis.")],
                 "question": "¿Qué tiempo hace esta tarde?", "options": ["nublado-viento", "sol", "lluvia"],
                 "expl": "Está ventando muito e está nublado, mas não chove."},
                {"lines": [("Júlia", "Hola, doña Carmen. ¿Cómo está usted hoy?",
                            "Oi, dona Carmen. Como a senhora está hoje?"),
                           ("Carmen", "Hoy no muy bien, hija. Me duele mucho la pierna.",
                            "Hoje não muito bem, filha. Minha perna dói muito."),
                           ("Júlia", "¿Y la cabeza, doña Carmen?", "E a cabeça, dona Carmen?"),
                           ("Carmen", "No, la cabeza no me duele. Gracias, hija.",
                            "Não, a cabeça não dói. Obrigada, filha.")],
                 "question": "¿Qué le duele a doña Carmen?", "options": ["pierna", "cabeza", "estomago"],
                 "expl": "Dona Carmen diz que a perna dói muito; a cabeça, não."},
                {"lines": [("Júlia", "Javier, ¿vienes en coche a la oficina?", "Javier, você vem de carro para o escritório?"),
                           ("Javier", "No, el coche es para el fin de semana. Vivo cerca de la oficina y vengo a pie.",
                            "Não, o carro é para o fim de semana. Moro perto do escritório e venho a pé."),
                           ("Júlia", "¡Qué bien! Yo vengo en metro.", "Que bom! Eu venho de metrô.")],
                 "question": "¿Cómo va Javier a la oficina?", "options": ["a-pie", "coche", "metro"],
                 "expl": "Javier mora perto e vai a pé; quem vai de metrô é a Júlia."},
            ],
            "t2": {
                "images": ["caja-naranjas", "autobus", "museo", "tren", "balon", "farmacia", "guitarra", "tarta"],
                "items": [
                    ("Buenos días. Hoy, en el supermercado, el kilo de naranjas cuesta un euro con cincuenta. Las "
                     "naranjas están al lado de la puerta.",
                     "Bom dia. Hoje, no supermercado, o quilo de laranjas custa um euro e cinquenta. As laranjas estão "
                     "ao lado da porta.", "caja-naranjas", "O aviso do supermercado fala do preço das laranjas."),
                    ("El tren de las once y media para Toledo hoy sale a las doce menos cuarto.",
                     "O trem das onze e meia para Toledo hoje sai às quinze para o meio-dia.", "tren",
                     "Aviso da estação sobre o trem para Toledo."),
                    ("El museo cierra a las ocho. Tienen que salir en diez minutos. Muchas gracias y buenas tardes.",
                     "O museu fecha às oito. Vocês têm de sair em dez minutos. Muito obrigado e boa tarde.", "museo",
                     "Aviso de fechamento do museu."),
                    ("Hola, Thiago, soy Javier. El domingo mis hijos juegan al fútbol en el parque. ¿Juegas con "
                     "nosotros a las once?",
                     "Oi, Thiago, é o Javier. No domingo meus filhos jogam futebol no parque. Você joga com a gente às "
                     "onze?", "balon", "Javier convida Thiago para jogar futebol com os filhos."),
                    ("Hola, Júlia, soy Lucía. La farmacia del Olivo está cerrada hoy, pero hay otra farmacia abierta "
                     "en la plaza, al lado del banco.",
                     "Oi, Júlia, é a Lucía. A farmácia da calle del Olivo está fechada hoje, mas há outra farmácia "
                     "aberta na praça, ao lado do banco.", "farmacia", "A mensagem da Lucía é sobre a farmácia."),
                ],
            },
            "t3": {
                "speaker": "Carmen",
                "intro": "doña Carmen fala da vida dela",
                "items": [
                    ("Me llamo Carmen Ruiz, tengo setenta años y vivo", "en la calle del Olivo, en una casa grande.",
                     "Eu me chamo Carmen Ruiz, tenho setenta anos e moro na calle del Olivo, numa casa grande."),
                    ("Mi marido, Antonio, tiene setenta y dos años y", "le encanta cocinar para la familia los domingos.",
                     "Meu marido, Antonio, tem setenta e dois anos e adora cozinhar para a família aos domingos."),
                    ("Mi hija Elena tiene cuarenta y cinco años y", "es profesora de inglés en una academia del centro.",
                     "Minha filha Elena tem quarenta e cinco anos e é professora de inglês numa escola de idiomas do centro."),
                    ("Los sábados por la tarde, mis nietos, Pablo y Marta,", "vienen a mi casa a comer tarta conmigo.",
                     "Aos sábados à tarde, meus netos, Pablo e Marta, vêm à minha casa comer bolo comigo."),
                    ("Por la noche no salgo nunca de casa, porque", "me acuesto todos los días a las diez.",
                     "À noite nunca saio de casa, porque vou para a cama todos os dias às dez."),
                    ("Me gusta mucho mi barrio, pero", "no es un barrio tranquilo y hay mucho ruido por la noche.",
                     "Gosto muito do meu bairro, mas não é um bairro tranquilo e há muito barulho à noite."),
                    ("Por la mañana, normalmente, voy a pie al mercado y", "compro fruta y verdura para la semana.",
                     "De manhã, normalmente, vou a pé ao mercado e compro frutas e verduras para a semana."),
                    ("Mi vecina Júlia es brasileña, muy simpática, y", "a veces toma un café conmigo en mi casa.",
                     "Minha vizinha Júlia é brasileira, muito simpática, e às vezes toma um café comigo na minha casa."),
                ],
                "distractors": ["trabaja en un hospital del centro.", "vamos al cine los viernes por la noche.",
                                "tiene un coche rojo muy bonito."],
                "expl": "No monólogo, doña Carmen diz: «{full}»",
            },
            "t4": {
                "intro": "Júlia e Thiago falam do trabalho novo dele",
                "lines": [
                    ("Júlia", "Thiago, ¿qué tal tu trabajo nuevo?", "Thiago, como vai o seu trabalho novo?"),
                    ("Thiago", "Muy bien, Júlia. La empresa es pequeña, pero los compañeros son muy simpáticos.",
                     "Muito bem, Júlia. A empresa é pequena, mas os colegas são muito simpáticos."),
                    ("Júlia", "¿Y dónde está la oficina?", "E onde fica o escritório?"),
                    ("Thiago", "En el centro, cerca del museo. Voy en metro y son veinte minutos.",
                     "No centro, perto do museu. Vou de metrô, são vinte minutos."),
                    ("Júlia", "¿Cuántas personas trabajan en la empresa?", "Quantas pessoas trabalham na empresa?"),
                    ("Thiago", "Somos doce: diez informáticos y dos personas en la oficina.",
                     "Somos doze: dez técnicos de informática e duas pessoas no escritório."),
                    ("Júlia", "¿A qué hora empiezas?", "A que horas você começa?"),
                    ("Thiago", "Empiezo a las ocho y media y salgo a las cinco. Los viernes salgo a las tres.",
                     "Começo às oito e meia e saio às cinco. Às sextas, saio às três."),
                    ("Júlia", "¡Qué bien! ¿Y dónde comes?", "Que bom! E onde você almoça?"),
                    ("Thiago", "Normalmente como un bocadillo en la oficina, pero los jueves comemos juntos en un "
                               "restaurante colombiano.",
                     "Normalmente como um sanduíche no escritório, mas às quintas almoçamos juntos num restaurante "
                     "colombiano."),
                    ("Júlia", "¿Hablas español en el trabajo?", "Você fala espanhol no trabalho?"),
                    ("Thiago", "Sí, siempre. Hay una compañera de Portugal y a veces hablamos en portugués.",
                     "Sim, sempre. Há uma colega de Portugal e às vezes falamos em português."),
                    ("Júlia", "¿Tienes mucho trabajo?", "Você tem muito trabalho?"),
                    ("Thiago", "Sí, un poco, pero es muy interesante y aprendo mucho todos los días.",
                     "Sim, um pouco, mas é muito interessante e aprendo muito todos os dias."),
                    ("Júlia", "¿Y qué vas a hacer este fin de semana?", "E o que você vai fazer neste fim de semana?"),
                    ("Thiago", "El sábado voy a jugar al baloncesto con Mateo y el domingo quiero descansar en casa.",
                     "No sábado vou jogar basquete com o Mateo e no domingo quero descansar em casa."),
                    ("Júlia", "¡Qué guay! Yo voy a estar en casa con Lucía.", "Que legal! Eu vou ficar em casa com a Lucía."),
                ],
                "box": ["pequeña", "museo", "metro", "tres", "restaurante", "Portugal", "baloncesto", "fútbol"],
                "items": [
                    ("La empresa de Thiago es ___.", "pequeña", "A empresa é pequena, mas os colegas são simpáticos."),
                    ("La oficina está cerca del ___.", "museo", "O escritório fica no centro, perto do museu."),
                    ("Thiago va a la oficina en ___.", "metro", "Thiago vai de metrô: são vinte minutos."),
                    ("Los viernes, Thiago sale del trabajo a las ___.", "tres", "Às sextas, Thiago sai às três."),
                    ("Los jueves, Thiago come en un ___.", "restaurante",
                     "Às quintas, os colegas almoçam juntos num restaurante colombiano."),
                    ("Una compañera de Thiago es de ___.", "Portugal",
                     "Há uma colega de Portugal, e às vezes falam em português."),
                    ("El sábado, Thiago va a jugar al ___.", "baloncesto",
                     "No sábado, Thiago vai jogar basquete com o Mateo."),
                ],
            },
        },
    },
    # ════════════════════════════════════════ Simulado #2 ════════════════════════════════════════
    {
        "id": "dele-a1-2",
        "n": 2,
        "lectura": {
            "t1": {
                "intro": "um e-mail de Mateo, de Bogotá, para Thiago",
                "passage": (
                    "Hola, Thiago:\n"
                    "¿Cómo estás? Yo estoy en Bogotá con mi familia. Mis padres, mis abuelos y mis hermanas, "
                    "Camila y Sofía, están muy contentos. Aquí no hace calor: por la mañana hace sol, pero por la "
                    "tarde llueve mucho y hace un poco de frío.\n"
                    "Todos los días como con mi familia y por la tarde paseo por el centro con mis hermanas. Los "
                    "sábados toco la guitarra con mis amigos en un bar pequeño de mi barrio. ¡Me encanta!\n"
                    "Vuelvo a Madrid el viernes 8 de enero. Mi avión llega a Barajas a las siete de la mañana. ¿Puedes "
                    "ir al aeropuerto? Tengo dos maletas muy grandes.\n"
                    "Tengo un regalo para ti: un paquete de café de Colombia. Para Júlia y Lucía tengo dos libros de "
                    "fotos de Bogotá. Mi abuela dice que el café de Colombia es el café número uno.\n"
                    "¿Y tú? ¿Qué tal tu trabajo nuevo? ¿Juegas al fútbol con los compañeros?\n"
                    "Un abrazo,\n"
                    "Mateo"
                ),
                "questions": [
                    ("¿Qué tiempo hace en Bogotá por la tarde?",
                     ["Llueve y hace un poco de frío.", "Hace mucho calor.", "Hace sol y viento."],
                     "De manhã faz sol, mas à tarde chove muito e faz um pouco de frio."),
                    ("¿Qué hace Mateo los sábados?",
                     ["Toca la guitarra con sus amigos.", "Pasea con sus hermanas.", "Trabaja en un bar."],
                     "Aos sábados, Mateo toca violão com os amigos num bar do bairro."),
                    ("¿Cuándo llega Mateo a Madrid?",
                     ["El viernes por la mañana.", "El viernes por la noche.", "El sábado por la mañana."],
                     "O avião chega a Barajas na sexta, 8 de janeiro, às sete da manhã."),
                    ("¿Qué necesita Mateo el viernes?",
                     ["Ayuda con sus maletas.", "Un paquete de café.", "Unos libros de fotos."],
                     "Mateo pergunta se Thiago pode ir ao aeroporto: ele tem duas malas muito grandes."),
                ],
                "image_question": ("¿Qué regalo tiene Mateo para Thiago?", ["cafe-paquete", "camiseta", "libro"],
                                   "O presente do Thiago é um pacote de café da Colômbia; os livros são para Júlia e "
                                   "Lucía."),
            },
            "t2": {
                "texts": [
                    "Lucía: Esta noche ceno con Javier y su familia en un restaurante del centro. Vuelvo a casa a las "
                    "once. Tu cena está en la nevera. Besos, Júlia.",
                    "METRO DE LAVAPIÉS. Abierto todos los días de seis de la mañana a una y media de la noche. Los "
                    "viernes y los sábados cierra a las dos y media.",
                    "Semana de Thiago. Lunes: a las nueve de la noche, fútbol con los compañeros. Miércoles: cita en "
                    "el banco a las cuatro. Viernes: cena con Lucía y Júlia.",
                    "DESAYUNOS EN EL BAR. Los lunes, cerrado. De martes a domingo, desayuno de ocho a once: café con "
                    "leche y tostada, dos euros con cincuenta.",
                    "Thiago: Esta tarde no puedo ir al gimnasio contigo, porque tengo que trabajar en el hospital. "
                    "¿Vamos mañana a las siete? Lucía.",
                    "MUSEO DEL BARRIO. Exposición de cuadros de Toledo. Abierto de martes a domingo, de diez a seis. "
                    "Los lunes, cerrado. Entrada: cuatro euros.",
                    "ACADEMIA. El examen de inglés es el jueves a las nueve de la mañana. Hay que llevar un bolígrafo "
                    "azul o negro y el pasaporte.",
                    "Hola, Júlia: Tengo un paquete para ti en mi casa. Puedes venir esta tarde, después de las cinco. "
                    "Doña Carmen.",
                    "EL TIEMPO EN MADRID. Por la mañana hace sol. Por la tarde está nublado y hace viento. Por la "
                    "noche llueve y hace mucho frío.",
                ],
                "items": [
                    ("Una persona no puede hacer deporte hoy.", "E",
                     "Lucía não pode ir à academia hoje porque trabalha no hospital."),
                    ("Aquí puedes desayunar el domingo.", "D", "O bar serve café da manhã de terça a domingo."),
                    ("Una persona tiene algo para otra persona.", "H",
                     "Dona Carmen tem um pacote para a Júlia."),
                    ("Para esto necesitas el pasaporte.", "G",
                     "Na prova de inglês é preciso levar caneta e passaporte."),
                    ("Una persona no va a cenar en casa.", "A",
                     "Júlia janta hoje com o Javier e a família num restaurante."),
                    ("Por la noche hace mal tiempo.", "I",
                     "À noite chove e faz muito frio em Madrid."),
                ],
            },
            "t3": {
                "ads": [
                    "CLASES DE ESPAÑOL. Para personas de Brasil, de Portugal y de Colombia. De lunes a viernes, por la mañana, de nueve a "
                    "una. Precio: ciento veinte euros al mes.",
                    "HOTEL EN TOLEDO. Habitaciones grandes con terraza, cerca del museo. Precio: setenta euros la "
                    "noche, con el desayuno. Abierto todos los días.",
                    "TIENDA DE MÓVILES. Móviles nuevos a cien euros. Abierto de lunes a sábado, de diez de la mañana "
                    "a nueve de la noche, en la calle del Olivo.",
                    "PISO EN LAVAPIÉS. Tres habitaciones, salón, cocina, dos baños y terraza. Cerca del metro. Precio: "
                    "novecientos euros al mes. Es un piso para una familia.",
                    "CORRER EN EL RETIRO. Corremos juntos los martes y los jueves a las siete de la mañana. No tienes "
                    "que pagar nada. También pueden venir tus amigos.",
                    "RESTAURANTE BRASILEÑO. Comida de Salvador en Madrid. Abierto de miércoles a domingo, de una a "
                    "cinco y de ocho a doce de la noche.",
                    "BILLETES DE AVIÓN. Billetes de Madrid a Bogotá para enero y febrero a seiscientos euros. Llamar "
                    "al teléfono 600 000 003.",
                    "FARMACIA DE LA PLAZA. Abierta todos los días, por la mañana, por la tarde y por la noche. Está "
                    "al lado del banco, en la plaza.",
                    "TEATRO EN LAVAPIÉS. El viernes y el sábado, a las nueve de la noche. Entrada: quince euros; para "
                    "estudiantes, diez euros.",
                ],
                "items": [
                    ("Mateo", "En enero quiero visitar a mi familia en Bogotá, pero necesito un billete de avión.",
                     "G", "O anúncio G vende passagens de Madri para Bogotá em janeiro."),
                    ("Ana", "Este fin de semana quiero ir a una ciudad bonita con mi marido y dormir en un hotel.",
                     "B", "Hotel em Toledo, com quartos grandes e terraço."),
                    ("Sergio", "Me gusta correr con mis amigos por la mañana, pero no quiero pagar un gimnasio.", "E",
                     "Correr no Retiro de manhã, com os amigos e sem pagar."),
                    ("Bruna", "Voy a vivir en Madrid el año que viene y quiero aprender español por la mañana.", "A",
                     "Espanhol de manhã, para pessoas do Brasil, de Portugal e da Colômbia."),
                    ("Thiago", "Mi móvil es muy malo. Necesito un móvil nuevo, pero no quiero pagar mucho.", "C",
                     "A loja de celulares tem celulares novos a cem euros."),
                    ("Lucía", "Me encanta el teatro, pero los viernes por la noche trabajo en el hospital.", "I",
                     "O teatro tem sessão também no sábado à noite."),
                ],
            },
            "t4": {
                "intro": "o programa de uma semana de cultura colombiana em Lavapiés",
                "passage": (
                    "SEMANA DE COLOMBIA EN LAVAPIÉS (del lunes 14 al domingo 20 de diciembre)\n"
                    "LUNES Y MARTES: Exposición de fotos de Bogotá en el museo del barrio, de diez de la mañana a ocho "
                    "de la tarde. La entrada no cuesta nada.\n"
                    "MIÉRCOLES: Clase de cocina colombiana en la academia, de seis a ocho de la tarde. Precio: veinte "
                    "euros. Tienes que reservar por teléfono.\n"
                    "JUEVES: Película colombiana en el cine de la plaza, a las nueve de la noche. Es una película muy "
                    "divertida. Entrada: cuatro euros.\n"
                    "VIERNES: Concierto de guitarra y piano en el bar de la esquina. Empieza a las diez y media de la "
                    "noche y la entrada cuesta seis euros.\n"
                    "SÁBADO: Mercado de comida de Colombia en la plaza, de once de la mañana a tres de la tarde. Un "
                    "café de Colombia cuesta un euro y un bocadillo de pollo, tres euros.\n"
                    "DOMINGO: Fiesta en el parque, a las cinco de la tarde. Bailamos música colombiana y cantamos "
                    "juntos. Tampoco cuesta nada. Puedes ir con tu familia y tus amigos."
                ),
                "questions": [
                    ("¿Cuánto cuesta la exposición de fotos?", ["No hay que pagar.", "Cuatro euros.", "Veinte euros."],
                     "A exposição de fotos de Bogotá é de graça."),
                    ("¿Qué día hay clase de cocina?", ["El miércoles.", "El jueves.", "El sábado."],
                     "A oficina de cozinha colombiana é na quarta, das seis às oito."),
                    ("¿Qué hay que hacer para ir a la clase de cocina?",
                     ["Reservar por teléfono.", "Llevar comida.", "Ir al museo."],
                     "Para a oficina de cozinha é preciso reservar por telefone."),
                    ("¿Dónde puedes ver la película?", ["En el cine de la plaza.", "En el museo.", "En el bar de la esquina."],
                     "O filme é no cinema da praça, na quinta."),
                    ("¿A qué hora empieza el concierto?",
                     ["A las diez y media de la noche.", "A las nueve de la noche.", "A las cinco de la tarde."],
                     "O show de violão e piano começa às dez e meia da noite."),
                    ("¿Cuánto cuesta la entrada del concierto?", ["Seis euros.", "Cuatro euros.", "Un euro."],
                     "A entrada do show de sexta custa seis euros."),
                    ("¿Cuánto cuesta un café el sábado?", ["Un euro.", "Tres euros.", "Seis euros."],
                     "No mercado de sábado, um café da Colômbia custa um euro."),
                    ("¿Qué pueden hacer las personas el domingo en el parque?",
                     ["Bailar y cantar.", "Comer y beber.", "Ver una película."],
                     "No domingo, no parque, dançam música colombiana e cantam juntos."),
                ],
            },
        },
        "auditiva": {
            "t1": [
                {"lines": [("Mateo", "Hola, Javier. ¿Qué te pongo? ¿Te pongo un café con leche?",
                            "Oi, Javier. O que vai ser? Quer um café com leite?"),
                           ("Javier", "No, gracias, hoy no quiero café. Prefiero un té.",
                            "Não, obrigado, hoje não quero café. Prefiro um chá."),
                           ("Mateo", "¿Y algo para comer?", "E alguma coisa para comer?"),
                           ("Javier", "Sí, una tostada con tomate, por favor. Tengo mucha hambre.", "Sim, uma torrada com tomate, por favor. Estou com muita fome.")],
                 "question": "¿Qué bebe Javier?", "options": ["te", "cafe", "zumo"],
                 "expl": "Javier não quer café hoje: prefere um chá."},
                {"lines": [("Thiago", "Perdona, Lucía, ¿el banco está al lado de la farmacia?",
                            "Desculpa, Lucía, o banco fica ao lado da farmácia?"),
                           ("Lucía", "No, al lado de la farmacia está el supermercado. El banco está delante del "
                                     "parque, en la plaza.",
                            "Não, ao lado da farmácia fica o supermercado. O banco fica em frente ao parque, na praça."),
                           ("Thiago", "Ah, vale. Muchas gracias.", "Ah, tá. Muito obrigado.")],
                 "question": "¿Dónde está el banco?",
                 "options": ["banco-parque", "banco-farmacia", "banco-supermercado"],
                 "expl": "O banco fica na praça, em frente ao parque; ao lado da farmácia fica o supermercado."},
                {"lines": [("Lucía", "Júlia, ¿tu examen de inglés es el martes?", "Júlia, a sua prova de inglês é na terça?"),
                           ("Júlia", "No, el martes tengo clase. El examen es el jueves por la mañana.",
                            "Não, na terça eu tenho inglês. A prova é na quinta de manhã."),
                           ("Lucía", "¿Y cuándo estudias?", "E quando você estuda?"),
                           ("Júlia", "El miércoles por la noche, en casa.", "Na quarta à noite, em casa.")],
                 "question": "¿Qué día es el examen de Júlia?",
                 "options": ["cal-jueves", "cal-martes", "cal-miercoles"],
                 "expl": "A prova é na quinta de manhã; na terça ela tem inglês e na quarta estuda."},
                {"lines": [("Júlia", "¿Qué compras, Thiago? ¿Una camiseta?", "O que você está comprando, Thiago? Uma camiseta?"),
                           ("Thiago", "No, camisetas tengo muchas. Compro unos pantalones negros para el trabajo.",
                            "Não, camisetas eu tenho muitas. Estou comprando uma calça preta para o trabalho."),
                           ("Júlia", "¡Qué bonitos! ¿Y zapatos también?", "Que bonita! E sapatos também?"),
                           ("Thiago", "No, zapatos no necesito. Tengo unos zapatos negros nuevos.", "Não, sapatos não preciso. Tenho uns sapatos pretos novos.")],
                 "question": "¿Qué compra Thiago?", "options": ["pantalones", "camiseta-tienda", "zapatos"],
                 "expl": "Thiago já tem muitas camisetas e não precisa de sapatos: compra uma calça preta."},
                {"lines": [("Carmen", "Júlia, hija, ¿me ayudas mañana? Tengo cita con el médico a las once menos cuarto.",
                            "Júlia, filha, você me ajuda amanhã? Tenho consulta com o médico às quinze para as onze."),
                           ("Júlia", "Claro, doña Carmen. ¿Vamos juntas a las diez y media?",
                            "Claro, dona Carmen. Vamos juntas às dez e meia?"),
                           ("Carmen", "Muy bien. Muchas gracias, hija.", "Muito bem. Muito obrigada, filha.")],
                 "question": "¿A qué hora es la cita con el médico?",
                 "options": ["reloj-1045", "reloj-1030", "reloj-1115"],
                 "expl": "A consulta é às quinze para as onze (10h45); às dez e meia é a hora de sair juntas."},
            ],
            "t2": {
                "images": ["coche", "avion", "pollo", "huevos", "pesa", "pescado", "paraguas-gris", "cine"],
                "items": [
                    ("El avión de las ocho para Bogotá sale hoy a las nueve y cuarto. Muchas gracias.",
                     "O avião das oito para Bogotá sai hoje às nove e quinze. Muito obrigado.", "avion",
                     "Aviso do aeroporto sobre o avião para Bogotá."),
                    ("Hoy, en el mercado, el kilo de pescado cuesta nueve euros. El pescado está muy bueno y muy "
                     "barato.",
                     "Hoje, no mercado, o quilo de peixe custa nove euros. O peixe está muito bom e muito barato.",
                     "pescado", "Aviso do mercado sobre o preço do peixe."),
                    ("El gimnasio cierra hoy a las nueve de la noche. Mañana está abierto de siete de la mañana a "
                     "diez de la noche.",
                     "A academia fecha hoje às nove da noite. Amanhã está aberta das sete da manhã às dez da noite.",
                     "pesa", "Aviso do horário da academia de ginástica."),
                    ("Júlia, soy Lucía. Estoy en el supermercado. ¿Necesitamos huevos para la tarta? ¿Me llamas, por "
                     "favor?",
                     "Júlia, é a Lucía. Estou no supermercado. A gente precisa de ovos para o bolo? Você me liga, por "
                     "favor?", "huevos", "Lucía pergunta se precisam de ovos."),
                    ("La película empieza en cinco minutos. Por favor, no pueden hablar por el móvil. Gracias y buenas "
                     "noches.",
                     "O filme começa em cinco minutos. Por favor, não podem falar ao celular. Obrigado e boa noite.",
                     "cine", "Aviso do cinema antes do filme."),
                ],
            },
            "t3": {
                "speaker": "Mateo",
                "intro": "Mateo fala da vida dele",
                "items": [
                    ("Me llamo Mateo Gómez, soy de Bogotá y ahora vivo en Madrid,", "en un piso pequeño de Lavapiés.",
                     "Eu me chamo Mateo Gómez, sou de Bogotá e agora moro em Madri, num apartamento pequeno de Lavapiés."),
                    ("Trabajo de camarero en el bar de la esquina", "de martes a domingo, por la mañana y por la tarde.",
                     "Trabalho de garçom no bar da esquina de terça a domingo, de manhã e à tarde."),
                    ("Los lunes no trabajo en el bar y, por la tarde,", "estudio música en una academia.",
                     "Às segundas não trabalho no bar e, à tarde, estudo música numa escola."),
                    ("Me encanta tocar la guitarra y", "a veces toco con mis amigos en el bar los viernes por la noche.",
                     "Adoro tocar violão e às vezes toco com meus amigos no bar às sextas à noite."),
                    ("No me gusta mucho el fútbol, pero", "me encanta el baloncesto y juego en el parque con mis amigos.",
                     "Não gosto muito de futebol, mas adoro basquete e jogo no parque com meus amigos."),
                    ("Mis padres, mis abuelos y mis dos hermanas", "viven en Bogotá y los llamo todos los domingos.",
                     "Meus pais, meus avós e minhas duas irmãs moram em Bogotá, e eu ligo para eles todos os domingos."),
                    ("En diciembre no trabajo en Madrid, porque", "voy a Bogotá para estar con mi familia.",
                     "Em dezembro não trabalho em Madri, porque vou a Bogotá para ficar com a minha família."),
                    ("Tengo una bicicleta azul muy bonita y", "la uso para ir al trabajo todos los días.",
                     "Tenho uma bicicleta azul muito bonita e uso para ir ao trabalho todos os dias."),
                ],
                "distractors": ["trabajo en un hospital del centro.", "no me gusta la música.",
                                "vivo con mis padres en Toledo."],
                "expl": "No monólogo, Mateo diz: «{full}»",
            },
            "t4": {
                "intro": "Javier e Júlia falam do jantar do escritório",
                "lines": [
                    ("Javier", "Júlia, ¿vienes a la cena de la oficina?", "Júlia, você vem ao jantar do escritório?"),
                    ("Júlia", "Sí, claro. ¿Qué día es?", "Sim, claro. Que dia é?"),
                    ("Javier", "Es el viernes dieciocho de diciembre, a las nueve de la noche.",
                     "É na sexta, dezoito de dezembro, às nove da noite."),
                    ("Júlia", "¿Y dónde es?", "E onde é?"),
                    ("Javier", "En un restaurante español del centro, cerca de la estación de metro. Es pequeño, pero "
                               "la comida es muy buena.",
                     "Num restaurante espanhol do centro, perto da estação de metrô. É pequeno, mas a comida é muito "
                     "boa."),
                    ("Júlia", "¿Vamos juntos en tu coche?", "Vamos juntos no seu carro?"),
                    ("Javier", "No, en el centro no puedo aparcar. Vamos en metro: la estación está al lado.",
                     "Não, no centro não consigo estacionar. Vamos de metrô: a estação fica ao lado."),
                    ("Júlia", "¿Hay que pagar algo?", "É preciso pagar alguma coisa?"),
                    ("Javier", "No, la empresa paga la cena. Pero el vino lo pagamos nosotros.",
                     "Não, a empresa paga o jantar. Mas o vinho a gente paga."),
                    ("Júlia", "¡Genial! ¿Va Ana contigo?", "Ótimo! A Ana vai com você?"),
                    ("Javier", "Sí, mi mujer viene también. Y tú, ¿vas con Thiago?",
                     "Sim, minha esposa vem também. E você, vai com o Thiago?"),
                    ("Júlia", "No, Thiago tiene una cena con su empresa ese día.",
                     "Não, o Thiago tem um jantar com a empresa dele nesse dia."),
                    ("Javier", "Ah, vale. Otra pregunta: la oficina cierra una semana en diciembre, del veinticuatro "
                               "al treinta y uno. ¿Vas a viajar?",
                     "Ah, tá. Outra pergunta: o escritório fecha uma semana em dezembro, do dia vinte e quatro ao "
                     "trinta e um. Você vai viajar?"),
                    ("Júlia", "No, voy a estar en Madrid. Mi hermana viene a Madrid en enero y quiero estar en casa "
                              "con ella.",
                     "Não, vou ficar em Madri. Minha irmã vem a Madri em janeiro e quero estar em casa com ela."),
                    ("Javier", "¡Qué bien! ¿Y a qué hora volvemos a casa después de la cena?",
                     "Que bom! E a que horas voltamos para casa depois do jantar?"),
                    ("Júlia", "No sé. El metro cierra a la una y media, ¿no?", "Não sei. O metrô fecha à uma e meia, não é?"),
                ],
                "box": ["viernes", "nueve", "estación", "empresa", "mujer", "semana", "enero", "sábado"],
                "items": [
                    ("La cena de la oficina es el ___ dieciocho de diciembre.", "viernes",
                     "O jantar é na sexta, dezoito de dezembro."),
                    ("La cena empieza a las ___ de la noche.", "nueve", "O jantar é às nove da noite."),
                    ("El restaurante está cerca de la ___ de metro.", "estación",
                     "O restaurante fica perto da estação de metrô."),
                    ("La cena la paga la ___.", "empresa", "A empresa paga o jantar; o vinho, não."),
                    ("Javier va a la cena con su ___.", "mujer", "Javier vai com a esposa, Ana."),
                    ("En diciembre, la oficina cierra una ___.", "semana",
                     "O escritório fecha uma semana, do dia 24 ao 31."),
                    ("La hermana de Júlia viene a Madrid en ___.", "enero", "A irmã da Júlia vem em janeiro."),
                ],
            },
        },
    },
]
