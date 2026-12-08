"""Simulados CEFR A1 #1 e #2 (exams/mock/cefr-a1-1.json, cefr-a1-2.json).

Formato fixo (GRADE-A1.md): Reading & Use of English 30 questões / 35 min / 0–60 (mín. 24);
Listening 25 questões / 25 min / 0–40 (mín. 16), maxPlays 2. Figuras SVG só na Listening Parte 1 (3 por questão)
e na Parte 4 (cena numerada). Conteúdo inédito, com o elenco de Chicago e escopo A1 puro.
"""
import os
import figures as F

LETTERS = ["A", "B", "C"]
NUMBERS = ["1", "2", "3", "4", "5", "6"]

INSTRUCTIONS = (
    "Simulado no formato das provas de nível básico (CEFR A1): 55 questões em 60 minutos, em 2 partes com cronômetro próprio.\n\n"
    "- **Reading & Use of English**: 30 questões, 35 minutos, de 0 a 60 pontos (mínimo de 24). Partes: placas e avisos, palavra e definição, "
    "texto com lacunas, respostas em minidiálogos, leitura de um texto e um formulário para completar.\n"
    "- **Listening**: 25 questões, 25 minutos, de 0 a 40 pontos (mínimo de 16). Cada áudio toca até 2 vezes. Partes: escolha a figura, "
    "anote nomes e números, minidiálogos, onde está (figura numerada) e uma conversa mais longa.\n\n"
    "Para ser aprovado, você precisa de 60 de 100 pontos e do mínimo de cada parte. Questão em branco vale erro. "
    "Na escuta, leia a pergunta e olhe as figuras antes de dar o play."
)

PROMPTS = {
    "rp1": "Parte 1 — Leia o aviso. O que ele quer dizer?",
    "rp2": "Parte 2 — Leia a definição. Qual é a palavra?",
    "rp3": "Parte 3 — Leia o texto. Escolha a palavra certa para a lacuna.",
    "rp4": "Parte 4 — Escolha a melhor resposta.",
    "rp5": "Parte 5 — Leia o texto e responda.",
    "rp6": "Parte 6 — Leia a mensagem e complete o formulário.",
    "lp1": "Parte 1 — Ouça e escolha a figura certa.",
    "lp2": "Parte 2 — Ouça e escreva a resposta.",
    "lp3": "Parte 3 — Ouça o minidiálogo e responda.",
    "lp4": "Parte 4 — Ouça e escolha o número certo na figura.",
    "lp5": "Parte 5 — Ouça a conversa e responda.",
}
SKILL = {"rp1": "reading", "rp2": "vocabulary", "rp3": "grammar", "rp4": "grammar", "rp5": "reading", "rp6": "writing"}

# Cada Simulado: reading = {parte: [...]}, listening = {parte: [...]}.
# Listening: (falas [(quem, texto, tts?)], pergunta, alternativas | accept, índice certo, figuras)
MOCK1 = {
    "id": "cefr-a1-1", "title": "Simulado CEFR A1 #1",
    "rp1": [
        ("PHARMACY\nOpen: Monday to Saturday, 8 a.m. to 8 p.m.\nSunday: closed",
         ["The pharmacy is closed on Sunday.", "The pharmacy opens at 8 p.m.", "The pharmacy is open every day."]),
        ("GYM POOL\nPlease take off your shoes here.", ["You can't wear shoes in this place.", "You can buy shoes at the pool.", "Your shoes are at the pool."]),
        ("LINCOLN PARK\nNo dogs in the park, please.", ["You can't walk your dog here.", "There are a lot of dogs in the park.", "Dogs are free in the park."]),
        ("CLARK STREET CAFÉ\nCoffee: $2.50\nToday only: a coffee and a cookie for $3.00",
         ["Today, a coffee and a cookie are three dollars.", "A cookie is two fifty today.", "The coffee is free today."]),
        ("BUS STOP\nBus 22 to the airport: every 20 minutes", ["You can take a bus to the airport here.", "The bus to the airport is at 8 p.m.", "There's no bus to the airport."]),
    ],
    "rp2": [
        ("You sleep in this room.", ["bedroom", "kitchen", "bathroom"]),
        ("People have dinner here, and a waiter brings the food.", ["restaurant", "library", "bank"]),
        ("This person works at a hospital and helps the doctors.", ["nurse", "teacher", "driver"]),
        ("You wear these on your feet.", ["shoes", "coats", "dresses"]),
        ("It's the month after February.", ["March", "January", "April"]),
    ],
    "rp3": ("Hi, Mom! Chicago (1) ___ really cold today, and I (2) ___ wearing my new coat. Rafa is (3) ___ work. "
            "Emma and I are at a café. Emma (4) ___ have a car. We (5) ___ the bus to work every day. Call (6) ___ on Sunday! Love, Bia",
            [["is", "are", "am"], ["am", "is", "are"], ["at", "in", "on"], ["doesn't", "don't", "isn't"], ["take", "takes", "taking"], ["me", "I", "my"]]),
    "rp4": [
        ("Can I sit here?", ["Sure, no problem.", "Yes, I'm sitting.", "It's a chair."]),
        ("How's the weather in Chicago today?", ["It's snowing.", "It's Tuesday.", "Yes, it is."]),
        ("Thank you for the cookies, Linda!", ["You're welcome.", "Yes, please.", "I'm fine, thanks."]),
        ("How often do you go to the gym?", ["Twice a week.", "At the gym.", "By bus."]),
        ("Would you like some milk in your coffee?", ["No, thank you.", "No, I wouldn't like.", "Yes, I like."]),
    ],
    "rp5": ("Dear Bia,\n\nLeo and Mia, my son's children, are at my apartment this weekend. On Saturday, we want to go to the zoo. "
            "Do you and Rafa want to come? We can meet at the bus stop on Clark Street at ten. Leo loves soccer, and Mia loves cats! "
            "Please bring an umbrella. It's raining a lot this week.\n\nThanks,\nLinda",
            [("Where are Leo and Mia this weekend?", ["At Linda's apartment.", "At the zoo.", "At school."]),
             ("When do they want to go to the zoo?", ["On Saturday.", "On Sunday.", "On Friday."]),
             ("Where can they meet?", ["At the bus stop on Clark Street.", "At the zoo.", "At Bia's apartment."]),
             ("What does Mia love?", ["Cats.", "Soccer.", "Umbrellas."]),
             ("Why does Bia need an umbrella?", ["It's raining a lot this week.", "The zoo is far.", "Mia hates the sun."])]),
    "rp6": ("Sam's message: Hi! I'm Sam Rivera. My date of birth is June 8, 2004. I live at 45 Main Street, Chicago. My phone number is 312-555-0172.\n\n"
            "Clark Street Gym — Form",
            [("Last name: [[1]]", ["Rivera"]),
             ("Date of birth (month/day/year): [[1]]", ["06/08/2004", "6/8/2004", "June 8, 2004"]),
             ("Address: [[1]] Main Street, Chicago", ["45"]),
             ("Phone: 312-555-[[1]]", ["0172"])]),
    "lp1": [
        ([("Emma", "Rafa, what time do you take the train?"), ("Rafa", "I usually take it at eight fifteen.")],
         "What time does Rafa usually take the train?", 1,
         [(F.clock(7, 45), "Relógio marcando 7h45."), (F.clock(8, 15), "Relógio marcando 8h15."), (F.clock(9, 15), "Relógio marcando 9h15.")]),
        ([("Bia", "Rafa, look at this umbrella! It's twenty dollars."), ("Rafa", "Twenty? That's cheap!")],
         "How much is the umbrella?", 1,
         [(F.tag("$12"), "Etiqueta de preço: 12 dólares."), (F.tag("$20"), "Etiqueta de preço: 20 dólares."), (F.tag("$22"), "Etiqueta de preço: 22 dólares.")]),
        ([("Tom", "Good morning, Emma! How's the weather?"), ("Emma", "It's raining, and it's really cold. I'm wearing my coat!")],
         "What's the weather like this morning?", 1,
         [(F.weather("snow"), "Nuvem com neve."), (F.weather("rain"), "Nuvem com chuva."), (F.weather("sun"), "Sol, sem nuvens.")]),
        ([("Rafa", "Is that your friend, Bia? The woman with short hair?"), ("Bia", "No, that's Kate. Emma has long hair, and she isn't wearing glasses today.")],
         "Which woman is Emma?", 2,
         [(F.person("short"), "Mulher de cabelo curto, sem óculos."), (F.person("long", True), "Mulher de cabelo comprido, de óculos."),
          (F.person("long"), "Mulher de cabelo comprido, sem óculos.")]),
        ([("Rafa", "What do you need, Bia? A new dress?"), ("Bia", "No, I have a dress. I need new shoes.")],
         "What does Bia need?", 1,
         [(F.clothes("dress"), "Um vestido."), (F.clothes("shoes"), "Um par de sapatos."), (F.clothes("coat"), "Um casaco comprido.")]),
    ],
    "lp2": [
        ([("Linda", "The new teacher at my school is Ms. Novak."), ("Bia", "How do you spell that?"), ("Linda", "N-O-V-A-K.", "N. O. V. A. K.")],
         "What's the new teacher's last name?", ["Novak", "Ms. Novak"]),
        ([("Bia", "Sam, what's your phone number?"), ("Sam", "It's 312-555-0172.", "It's three one two, five five five, oh one seven two.")],
         "Sam's phone number: 312-555-____", ["0172"]),
        ([("Rafa", "How much is this black coat?"), ("Bia", "It's ninety-five dollars.")], "How much is the coat? ($)", ["95", "ninety-five", "$95"]),
        ([("Emma", "What time does the museum open on Sunday?"), ("Linda", "At ten thirty.")],
         "What time does the museum open on Sunday?", ["10:30", "ten thirty", "half past ten", "10:30 a.m."]),
        ([("Tom", "The new restaurant is on Kedzie Avenue."), ("Bia", "Can you spell that, please?"), ("Tom", "K-E-D-Z-I-E.", "K. E. D. Z. I. E.")],
         "What street is the restaurant on?", ["Kedzie", "Kedzie Avenue"]),
    ],
    "lp3": [
        ([("Sam", "Hi, Rafa! Would you like a coffee?"), ("Rafa", "No, thank you. Can I have an apple juice?")],
         "What does Rafa want?", ["An apple juice.", "A coffee.", "A cookie."]),
        ([("Bia", "Where's Tom today?"), ("Emma", "He's working at home. His car isn't working.")],
         "Where is Tom today?", ["At home.", "At the office.", "At the café."]),
        ([("Linda", "Do you play the piano, Rafa?"), ("Rafa", "No, I can't play the piano. But I can play the guitar a little.")],
         "What can Rafa play?", ["The guitar.", "The piano.", "Nothing."]),
        ([("Emma", "How often do you go swimming, Bia?"), ("Bia", "Once a week, on Saturday.")],
         "How often does Bia go swimming?", ["Once a week.", "Twice a week.", "Every day."]),
        ([("Tom", "Is your birthday in May, Bia?"), ("Bia", "Yes, it's on May fifth.")],
         "When is Bia's birthday?", ["May 5.", "May 15.", "March 5."]),
    ],
    "lp4": ("room", "Sala com estante na parede da esquerda, sofá embaixo dela, janela, mesa e porta à direita. Números: 1 em cima da mesa, "
            "2 debaixo da mesa, 3 ao lado do sofá, 4 na estante, 5 na frente da porta, 6 em cima do sofá.", [
        ([("Bia", "Rafa, where are my keys?"), ("Rafa", "They're under the table.")], "Where are Bia's keys?", 1),
        ([("Rafa", "Where's my phone?"), ("Bia", "It's on the shelf.")], "Where is Rafa's phone?", 3),
        ([("Bia", "Where's your bag, Rafa?"), ("Rafa", "It's next to the sofa.")], "Where is Rafa's bag?", 2),
        ([("Rafa", "Where's the umbrella?"), ("Bia", "It's in front of the door.")], "Where is the umbrella?", 4),
        ([("Bia", "Is my book on the sofa?"), ("Rafa", "No, it's on the table.")], "Where is Bia's book?", 0),
    ]),
    "lp5": ([("Emma", "Rafa, your birthday is on December twelfth, right?"), ("Rafa", "Yes! It's on Saturday."),
             ("Emma", "Let's have a party at Sam's family's restaurant!"), ("Rafa", "Sam isn't here. He's in Mexico."),
             ("Emma", "OK. Let's have a party at my house, then."), ("Rafa", "Great! Can I bring my soccer friends?"),
             ("Emma", "Sure. How many friends?"), ("Rafa", "Five. And Bia, of course!"),
             ("Emma", "I can make a cake. Do you like apple cake?"), ("Rafa", "I love apple cake! Let's start at seven.")],
            [("When is Rafa's birthday?", ["On December 12.", "On December 2.", "On December 20."]),
             ("Where is the party?", ["At Emma's house.", "At Sam's family's restaurant.", "At Bia's apartment."]),
             ("Why isn't the party at the restaurant?", ["Sam is in Mexico.", "The restaurant is closed.", "It's expensive."]),
             ("How many soccer friends can Rafa bring?", ["Five.", "Two.", "Nine."]),
             ("What cake can Emma make?", ["An apple cake.", "A banana cake.", "A coffee cake."])]),
}

MOCK2 = {
    "id": "cefr-a1-2", "title": "Simulado CEFR A1 #2",
    "rp1": [
        ("SUPERMARKET\nBags: 10¢ each", ["You pay for bags here.", "The bags are free.", "A bag is ten dollars."]),
        ("CLARK STREET LIBRARY\nNo food or drinks in the library.", ["You can't eat in the library.", "The library sells food.", "You can drink coffee in the library."]),
        ("GYM POOL\nOpen: 6 a.m. to 9 p.m.\nTowels: $2", ["You pay for a towel at the pool.", "The pool closes at 6 p.m.", "Towels are free at the pool."]),
        ("MUSEUM TICKETS\nTickets: $15\nStudents: $8\nChildren under 12: free",
         ["A ten-year-old child doesn't pay.", "Students pay fifteen dollars.", "Children pay eight dollars."]),
        ("CLARK STREET CAFÉ\nClosed today. Open again on Monday at 7 a.m.", ["The café isn't open today.", "The café opens at 7 a.m. today.", "The café is closed on Monday."]),
    ],
    "rp2": [
        ("You go here when you need a doctor.", ["hospital", "school", "bookstore"]),
        ("You put your money and your cards in it.", ["wallet", "umbrella", "towel"]),
        ("It's cold and white, and it comes in winter.", ["snow", "rain", "wind"]),
        ("This person makes coffee in a café.", ["barista", "driver", "nurse"]),
        ("This person is your mother's sister.", ["aunt", "cousin", "uncle"]),
    ],
    "rp3": ("My name is Rafa, and I'm from Brazil. I (1) ___ in Chicago with my friend Bia. I'm an engineer, and I work (2) ___ the station. "
            "I (3) ___ play soccer on Saturday. Right now, I (4) ___ studying English. My favorite sport (5) ___ soccer, and I can swim very (6) ___, too.",
            [["live", "lives", "living"], ["near", "from", "of"], ["usually", "am usually", "usual"], ["am", "do", "is"], ["is", "are", "has"], ["well", "good", "nice"]]),
    "rp4": [
        ("Excuse me, where's the bus stop?", ["It's on the corner, next to the bank.", "It's twenty minutes.", "Yes, it is."]),
        ("Do you have this shirt in a medium?", ["Yes, here you are.", "Yes, it's a shirt.", "No, I don't wear it."]),
        ("What are you doing right now, Sam?", ["I'm making a sandwich.", "I make sandwiches.", "At the café."]),
        ("Can you help me with this form?", ["Of course.", "Yes, I help.", "It's a form."]),
        ("How much are these bananas?", ["They're two dollars.", "It's two dollars.", "Two bananas."]),
    ],
    "rp5": ("Meet our manager: Tom Wilson\n\nTom Wilson is the manager of our design team. He's from Chicago, and he lives here with his wife, Kate, "
            "and their two children, Ben and Lily. Kate is a doctor. Tom goes to work by car, and he always opens the office at eight. "
            "On Saturday, he goes to the park with his family. He loves baseball, but he doesn't like traveling by plane.",
            [("What's Tom's job?", ["He's a manager.", "He's a doctor.", "He's a driver."]),
             ("Who is Kate?", ["Tom's wife.", "Tom's daughter.", "Tom's sister."]),
             ("How does Tom go to work?", ["By car.", "By bike.", "By train."]),
             ("What time does Tom open the office?", ["At eight.", "At nine.", "At seven."]),
             ("What doesn't Tom like?", ["Traveling by plane.", "Baseball.", "The park."])]),
    "rp6": ("Emma's message: Hi! My name is Emma Clark. My date of birth is October 21, 1997. My address is 8 Oak Street, Chicago, IL 60614. "
            "My email is emma.clark@example.com.\n\nClark Street Library — Form",
            [("First name: [[1]]", ["Emma"]),
             ("Date of birth (month/day/year): [[1]]", ["10/21/1997", "October 21, 1997"]),
             ("Zip code: [[1]]", ["60614"]),
             ("Email: [[1]]@example.com", ["emma.clark"])]),
    "lp1": [
        ([("Rafa", "Does the gym open at seven on Sunday?"), ("Bia", "No, it opens at eight.")],
         "What time does the gym open on Sunday?", 1,
         [(F.clock(7, 0), "Relógio marcando 7h."), (F.clock(8, 0), "Relógio marcando 8h."), (F.clock(8, 30), "Relógio marcando 8h30.")]),
        ([("Emma", "Sam, how much is a large coffee today?"), ("Sam", "It's three fifty.")],
         "What's the price of a large coffee?", 1,
         [(F.tag("$3.15"), "Etiqueta de preço: 3,15 dólares."), (F.tag("$3.50"), "Etiqueta de preço: 3,50 dólares."), (F.tag("$5.30"), "Etiqueta de preço: 5,30 dólares.")]),
        ([("Sam", "Hi, Bia! I'm in Mexico. It's sunny and hot here!"), ("Bia", "Here in Chicago, it's snowing.")],
         "What's the weather like in Sam's city today?", 0,
         [(F.weather("sun"), "Sol, sem nuvens."), (F.weather("snow"), "Nuvem com neve."), (F.weather("rain"), "Nuvem com chuva.")]),
        ([("Tom", "Emma, I'm looking for my wallet."), ("Emma", "Is it in your bag?"), ("Tom", "No. My keys and my phone are in my bag, but my wallet isn't.")],
         "What is Tom looking for?", 1,
         [(F.thing("keys"), "Um molho de chaves."), (F.thing("wallet"), "Uma carteira."), (F.thing("phone"), "Um celular.")]),
        ([("Bia", "Which man is Tom?"), ("Emma", "Tom has short hair, and today he's wearing glasses.")],
         "Which man is Tom?", 2,
         [(F.person("long"), "Pessoa de cabelo comprido, sem óculos."), (F.person("short"), "Homem de cabelo curto, sem óculos."),
          (F.person("short", True), "Homem de cabelo curto, de óculos.")]),
    ],
    "lp2": [
        ([("Emma", "This is my cousin, Megan."), ("Bia", "How do you spell her name?"), ("Emma", "M-E-G-A-N.", "M. E. G. A. N.")],
         "What's the name of Emma's cousin?", ["Megan"]),
        ([("Rafa", "What's the gym's phone number?"), ("Bia", "It's 312-555-0186.", "It's three one two, five five five, oh one eight six.")],
         "The gym's phone number: 312-555-____", ["0186"]),
        ([("Bia", "How much are these shoes?"), ("Rafa", "They're sixty-four dollars.")], "How much are the shoes? ($)", ["64", "sixty-four", "$64"]),
        ([("Tom", "What time do you finish work today, Bia?"), ("Bia", "At five thirty.")],
         "What time does Bia finish work today?", ["5:30", "five thirty", "half past five", "5:30 p.m."]),
        ([("Sam", "My family's restaurant is on Main Street, and my house is on Fulton Street."), ("Rafa", "How do you spell that?"),
          ("Sam", "F-U-L-T-O-N.", "F. U. L. T. O. N.")],
         "What street is Sam's house on?", ["Fulton", "Fulton Street"]),
    ],
    "lp3": [
        ([("Rafa", "Linda, can I use your phone? My phone isn't working."), ("Linda", "Sure. Here you are.")],
         "What does Rafa want?", ["To use Linda's phone.", "To buy a new phone.", "To call Bia."]),
        ([("Emma", "Do you want to go to the museum on Sunday?"), ("Bia", "Sorry, I can't. Rafa and I go shopping on Sunday.")],
         "Why can't Bia go to the museum?", ["She goes shopping with Rafa on Sunday.", "She works on Sunday.", "She doesn't like museums."]),
        ([("Bia", "Linda, how old is Leo?"), ("Linda", "He's ten. And Mia is seven.")], "How old is Leo?", ["Ten.", "Seven.", "Twelve."]),
        ([("Sam", "What size are you, Rafa?"), ("Rafa", "I'm a large. Can I try on this black jacket?")], "What size is Rafa?", ["Large.", "Medium.", "Small."]),
        ([("Bia", "What's your favorite season, Emma?"), ("Emma", "Spring. I don't like winter. Winter in Chicago is really cold.")],
         "What's Emma's favorite season?", ["Spring.", "Winter.", "Summer."]),
    ],
    "lp4": ("map", "Mapa com a Main Street (horizontal) e a Clark Street (vertical). Em cima, à esquerda: 3, BANK e 1 (na esquina); "
            "à direita: 2 (na esquina), PARK e 6. Embaixo, à esquerda: 5, CAFÉ e 4 (na esquina); à direita: LIBRARY e STATION.", [
        ([("Rafa", "Where's the pharmacy?"), ("Bia", "It's next to the bank, on the corner of Main Street and Clark Street.")], "Which number is the pharmacy?", 0),
        ([("Bia", "Where's the supermarket?"), ("Emma", "It's on Clark Street, next to the park.")], "Which number is the supermarket?", 1),
        ([("Linda", "Where's the bookstore?"), ("Sam", "It's on the corner, next to the café.")], "Which number is the bookstore?", 3),
        ([("Rafa", "Is the restaurant on the corner?"), ("Tom", "No. It's next to the bank, but it isn't on the corner.")], "Which number is the restaurant?", 2),
        ([("Emma", "Where's the museum?"), ("Bia", "It's next to the café. It isn't on the corner.")], "Which number is the museum?", 4),
    ]),
    "lp5": ([("Emma", "Hi, Bia! What are you doing?"), ("Bia", "I'm at home. I'm looking for my black coat, but I can't find it."),
             ("Emma", "Is it in your bedroom?"), ("Bia", "No. Oh! It's behind the door!"),
             ("Bia", "Emma, do you want to go shopping today? I need new shoes."), ("Emma", "Sure! Let's go at two. I want a green dress."),
             ("Bia", "Green? Your favorite color!"), ("Emma", "Yes! And let's have lunch at the Mexican restaurant."),
             ("Bia", "Sam isn't there. He's in Mexico."), ("Emma", "I know. But the tacos are really good!")],
            [("Where is Bia's coat?", ["Behind the door.", "In her bedroom.", "Under the bed."]),
             ("What does Bia need?", ["New shoes.", "A new coat.", "A green dress."]),
             ("What time do they go shopping?", ["At two.", "At ten.", "At twelve."]),
             ("What color is the dress Emma wants?", ["Green.", "Black.", "Blue."]),
             ("Where do they want to have lunch?", ["At the Mexican restaurant.", "At the café.", "At Emma's house."])]),
}


def dialogue_sentence(sid, lines, context):
    target = "\n".join(f"{l[0]}: {l[1]}" for l in lines)
    tts = " ".join(l[2] if len(l) > 2 else l[1] for l in lines)
    return {"id": sid, "target": target, "translation": f"Diálogo: {context}.", "audio": {"ttsText": tts}}


def build_mock(M, figdir_rel, figdir_abs):
    mid = M["id"]
    os.makedirs(figdir_abs, exist_ok=True)
    sentences, reading, listening = [], [], []
    files = {}

    def save(name, content, alt):
        rel = f"{figdir_rel}/{mid}-{name}.svg"
        files[rel] = content
        return {"src": rel, "alt": alt}

    def mc(eid, part, question, options, correct=0, passage=None):
        ex = {"id": eid, "type": "multiple_choice", "skill": SKILL[part], "prompt": PROMPTS[part]}
        if passage:
            ex["passage"] = passage
        ex.update({"question": question, "options": options, "correct": [correct], "shuffle": part not in ("rp3",)})
        reading.append(ex)

    for i, (sign, opts) in enumerate(M["rp1"]):
        mc(f"rp1-q{i + 1}", "rp1", "What does this sign mean?", opts, passage=sign)
    for i, (definition, opts) in enumerate(M["rp2"]):
        mc(f"rp2-q{i + 1}", "rp2", definition, opts)
    text, gaps = M["rp3"]
    for i, opts in enumerate(gaps):
        mc(f"rp3-q{i + 1}", "rp3", f"Gap ({i + 1})", opts, passage=text)
    for i, (line, opts) in enumerate(M["rp4"]):
        mc(f"rp4-q{i + 1}", "rp4", line, opts)
    passage, qs = M["rp5"]
    for i, (q, opts) in enumerate(qs):
        mc(f"rp5-q{i + 1}", "rp5", q, opts, passage=passage)
    message, fields = M["rp6"]
    for i, (field, accept) in enumerate(fields):
        reading.append({"id": f"rp6-q{i + 1}", "type": "fill_blank", "skill": "writing", "prompt": PROMPTS["rp6"],
                        "text": f"{message}\n{field}", "blanks": [{"id": "1", "accept": accept}]})

    def ls(eid, part, sid, question, options=None, correct=0, accept=None, fig=None, opt_figs=None):
        ex = {"id": eid, "type": "listening", "skill": "listening", "prompt": PROMPTS[part], "sentenceId": sid,
              "mode": "dictation" if accept else "choose_text", "question": question, "maxPlays": 2}
        if accept:
            ex["accept"] = accept
        else:
            ex["options"] = options; ex["correct"] = [correct]
        if fig:
            ex["figure"] = fig
        if opt_figs:
            ex["optionFigures"] = opt_figs
        listening.append(ex)

    for i, (lines, q, correct, figs) in enumerate(M["lp1"]):
        sid = f"{mid}-lp1-{i + 1}"
        sentences.append(dialogue_sentence(sid, lines, "escolha a figura"))
        opt_figs = [save(f"lp1-q{i + 1}-{LETTERS[k].lower()}", s, alt) for k, (s, alt) in enumerate(figs)]
        ls(f"lp1-q{i + 1}", "lp1", sid, q, LETTERS, correct, opt_figs=opt_figs)
    for i, (lines, q, accept) in enumerate(M["lp2"]):
        sid = f"{mid}-lp2-{i + 1}"
        sentences.append(dialogue_sentence(sid, lines, "nomes e números"))
        ls(f"lp2-q{i + 1}", "lp2", sid, q, accept=accept)
    for i, (lines, q, opts) in enumerate(M["lp3"]):
        sid = f"{mid}-lp3-{i + 1}"
        sentences.append(dialogue_sentence(sid, lines, "minidiálogo"))
        ls(f"lp3-q{i + 1}", "lp3", sid, q, opts, 0)
    kind, alt, items = M["lp4"]
    scene = save("lp4-scene", F.room() if kind == "room" else F.street_map(), alt)
    for i, (lines, q, correct) in enumerate(items):
        sid = f"{mid}-lp4-{i + 1}"
        sentences.append(dialogue_sentence(sid, lines, "onde está"))
        ls(f"lp4-q{i + 1}", "lp4", sid, q, NUMBERS, correct, fig=scene)
    lines, qs = M["lp5"]
    sid = f"{mid}-lp5"
    sentences.append(dialogue_sentence(sid, lines, "conversa mais longa"))
    for i, (q, opts) in enumerate(qs):
        ls(f"lp5-q{i + 1}", "lp5", sid, q, opts, 0)

    exam = {
        "$schema": "../../_schema/exam.schema.json", "schemaVersion": 3, "id": mid, "kind": "mock", "proficiencyLevel": "A1",
        "title": M["title"], "instructions": INSTRUCTIONS, "timeLimitSec": 3600, "passPercent": 60,
        "scoring": {"scaleMax": 100, "passScore": 60},
        "sections": [
            {"id": "reading", "title": "Reading & Use of English", "skill": "reading", "timeLimitSec": 2100, "weight": 60,
             "exerciseIds": [e["id"] for e in reading], "shuffle": False, "maxScore": 60, "minScore": 24},
            {"id": "listening", "title": "Listening", "skill": "listening", "timeLimitSec": 1500, "weight": 40,
             "exerciseIds": [e["id"] for e in listening], "shuffle": False, "maxScore": 40, "minScore": 16},
        ],
        "sentences": sentences, "exercises": reading + listening,
    }
    entry = {"id": mid, "title": M["title"], "file": f"exams/mock/{mid}.json", "proficiencyLevel": "A1", "timeLimitSec": 3600, "access": "free"}
    return exam, entry, files


def build_mocks(content_root):
    import json
    entries, total_figs = [], 0
    figdir_rel = "exams/mock/figures"
    figdir_abs = os.path.join(content_root, figdir_rel)
    if os.path.isdir(figdir_abs):
        for f in os.listdir(figdir_abs):
            if f.startswith("cefr-a1-") and f.endswith(".svg"):
                os.remove(os.path.join(figdir_abs, f))
    for M in (MOCK1, MOCK2):
        exam, entry, files = build_mock(M, figdir_rel, figdir_abs)
        for rel, content in files.items():
            with open(os.path.join(content_root, rel), "w", encoding="utf-8") as f:
                f.write(content)
        with open(os.path.join(content_root, entry["file"]), "w", encoding="utf-8") as f:
            json.dump(exam, f, ensure_ascii=False, indent=2); f.write("\n")
        entries.append(entry); total_figs += len(files)
        print(f"simulado {entry['id']}: {len(exam['exercises'])} questões, {len(files)} figuras")
    with open(os.path.join(content_root, "_producao", "mock-exams-en.json"), "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2); f.write("\n")
    return entries
