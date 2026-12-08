"""Simulados no formato do A2 Key (KET) #1 e #2 (exams/mock/a2-key-1.json, a2-key-2.json).

Formato fixo (GRADE-EN-A2.md, D6): Reading 30 questões / 40 min / 0–60 (mín. 24), partes 6/7/5/6/6;
Listening 25 questões / 30 min / 0–40 (mín. 16), partes 5/5/5/5/5, cada áudio até 2 vezes.
Figuras SVG só na Listening Parte 1 (3 por questão, 15 por Simulado). Writing (Partes 6 e 7) e Speaking ficam
fora da nota: viram o roteiro de autoavaliação do T11. Conteúdo inédito, elenco fixo de Chicago, escopo A2
(lista branca e gates do validador), linha do tempo de 2027 respeitada.

Cobertura planejada (o validador e o relatório do build conferem os números):
- Simulado 1: avisos do prédio, do escritório, da piscina e de remédio; o melhor fim de semana (Bia, Emma, Sam);
  a mudança do Rafa para Pilsen; Navy Pier; e-mail da Emma sobre o churrasco do Tom; anotações da festa do escritório;
  o novo emprego do Sam no hotel; conselhos de saúde, aula no Lakefront Trail, convite, a viagem a Nova York;
  quem leva o quê ao churrasco.
- Simulado 2: hotel, aeroporto, biblioteca, parque, recados; 3 cursos de verão; um dia com a Dra. Kate Wilson;
  Starved Rock; e-mail da Linda (1º condicional); o clube de corrida da Emma; a viagem da Linda a Orlando; recado,
  hotel, impressora, planos; para onde cada um vai nas férias.
"""
import os, json
import figures as F

LETTERS = ["A", "B", "C"]
DISCLAIMER = "Simulado no formato do A2 Key (KET). Não oficial e sem vínculo com a Cambridge University Press & Assessment."

INSTRUCTIONS = (
    f"**{DISCLAIMER}**\n\n"
    "55 questões em 70 minutos, em 2 partes com cronômetro próprio, na ordem e na contagem das partes do A2 Key:\n\n"
    "- **Reading**: 30 questões, 40 minutos, de 0 a 60 pontos (mínimo de 24). Partes: 1 avisos e mensagens (6), "
    "2 três textos curtos, qual deles (7), 3 texto longo (5), 4 lacunas de vocabulário (6) e 5 lacunas abertas: "
    "digite uma palavra só (6).\n"
    "- **Listening**: 25 questões, 30 minutos, de 0 a 40 pontos (mínimo de 16). Cada áudio toca até 2 vezes. Partes: "
    "1 escolha a figura (5), 2 complete as anotações com uma palavra ou um número (5), 3 conversa longa (5), "
    "4 diálogos e recados curtos (5) e 5 relacione cada pessoa a uma das 8 opções (5).\n\n"
    "Para ser aprovado, você precisa de 60 de 100 pontos e do mínimo de cada parte. Questão em branco vale erro. "
    "Leia a pergunta (e olhe as figuras) antes de dar o play.\n\n"
    "**Fora da nota:** o A2 Key oficial também tem Writing (Partes 6 e 7: um e-mail curto e uma história) e Speaking. "
    "O app não corrige texto livre nem fala: treine essas partes com o roteiro de autoavaliação da lição "
    "\"Parabéns e estratégia para o A2 Key\", no Tópico Reta Final A2."
)

PROMPTS = {
    "rp1": "Parte 1 — Leia o aviso ou a mensagem e escolha a frase que diz o mesmo.",
    "rp2": "Parte 2 — Leia os três textos. Em qual deles está a resposta?",
    "rp3": "Parte 3 — Leia o texto e responda.",
    "rp4": "Parte 4 — Leia o texto e escolha a palavra certa para a lacuna.",
    "rp5": "Parte 5 — Leia o texto e escreva UMA palavra na lacuna.",
    "lp1": "Parte 1 — Ouça e escolha a figura certa.",
    "lp2": "Parte 2 — Ouça e complete as anotações com uma palavra ou um número.",
    "lp3": "Parte 3 — Ouça a conversa e responda.",
    "lp4": "Parte 4 — Ouça e responda.",
    "lp5": "Parte 5 — Ouça a conversa e escolha a opção certa para cada pessoa.",
}
SKILL = {"rp1": "reading", "rp2": "reading", "rp3": "reading", "rp4": "vocabulary", "rp5": "grammar"}

# ═════════════════════════════════════════ SIMULADO 1
MOCK1 = {
    "id": "a2-key-1", "title": "Simulado A2 Key #1 (não oficial)",
    "rp1": [
        ("12 CLARK STREET\nThe elevator will be closed on Monday from 9 a.m. to 3 p.m.\nPlease use the stairs. Sorry!",
         "What does the sign say?",
         ["On Monday morning, you have to use the stairs.", "The stairs will be closed on Monday.",
          "The elevator will be closed all week."]),
        ("Bia,\nA customer called at four. He can't come to the meeting tomorrow because he's sick. He'll call again on Friday.\nTom",
         "Why did Tom write this message?",
         ["To tell Bia that a customer can't come to the meeting.", "To ask Bia to call the customer today.",
          "To invite Bia to a meeting on Friday."]),
        ("CITY POOL\nChildren under 10 must swim with their mother or father.\nNo food or drinks near the pool.",
         "What does the sign say?",
         ["A child of eight can't swim here alone.", "Mothers and fathers can't swim in this pool.", "You can eat next to the pool."]),
        ("Emma: Hi, Tom! The meeting with the customer is at 2:30 now, not at 2:00. Could you print the files before the meeting? Thanks!",
         "What does Emma want Tom to do?",
         ["Print some files.", "Have the meeting at two.", "Call the customer at two."]),
        ("BOOKSTORE\nThis weekend only: all books half price!\nOpen until 10 p.m. on Saturday.",
         "What does the sign say?",
         ["This weekend, the books are cheaper.", "The store closes at 10 p.m. every day.", "The store is closed this weekend."]),
        ("Take 1 pill twice a day, after meals.\nDon't take it for more than 7 days.",
         "What does it say about this medicine?",
         ["Take it after you eat.", "Take one pill every hour.", "Take it for two weeks."]),
    ],
    "rp2": ("Three friends write about their best weekend this year.",
            [("Bia", "In May, my mother visited me from Brazil. On Saturday, we took a boat tour on the river and saw the city from the "
                     "river. It was a bit cold, but the view was wonderful. In the evening, we had dinner at a Mexican restaurant in Pilsen. "
                     "My mother loved the tacos!"),
             ("Emma", "My best weekend was in October, after the marathon. My legs were really tired, but I was so happy! On Saturday, "
                      "I stayed in bed until ten. Then my friends cooked a special dinner for me at my apartment, and we played games until "
                      "midnight. I didn't run for two weeks!"),
             ("Sam", "My best weekend was in July. I went camping with my cousins near Starved Rock. We stayed outside all night, cooked our meals "
                     "on a fire and went swimming in the river. It rained on Sunday, so we came back early. I want to go again next summer!")],
            [("Who had a problem with the weather?", 2),
             ("Who saw the city from a boat?", 0),
             ("Who stayed up late?", 1),
             ("Who cooked outside?", 2),
             ("Who had a visitor from a different country?", 0),
             ("Who rested a lot?", 1),
             ("Who wants to do the same thing again?", 2)]),
    "rp3": ("My first months in Pilsen\n\n"
            "In April, I moved from Clark Street to a small studio in Pilsen. Before, I lived with my friend Bia, and it was great, "
            "but I wanted my own place. Before the move, I had to throw away a lot of old things. Finding an apartment wasn't easy. I visited nine places in three weeks! Some were too "
            "expensive, and some were too far from my office.\n\n"
            "The studio is small, but it's bright and quiet, and the rent is cheaper than on Clark Street. My friend Sam grew up in "
            "Pilsen, and his family has a restaurant near my home. He showed me the best places in the area: a great café, a "
            "park and a lot of art on the walls of the streets.\n\n"
            "The only problem is the trip to work. Before, my office was ten minutes from home. Now I take the train, and it takes "
            "forty minutes. But it's OK. I read on the train, and I've read six books this year, all in English! My vocabulary is better than ever.\n\nRafa",
            [("Why did Rafa move?", ["He wanted to live alone.", "Bia moved to New York.", "The rent on Clark Street was too expensive."]),
             ("What does Rafa say about looking for an apartment?", ["It took a lot of time.", "He found the studio on the first day.",
                                                                     "Sam found the studio for him."]),
             ("What's true about the studio?", ["It costs less than his old apartment.", "It's bigger than his old apartment.",
                                                "It's bright, but it's noisy."]),
             ("What did Sam do?", ["He showed Rafa some places in Pilsen.", "He gave Rafa a job at the restaurant.",
                                   "He helped Rafa carry his things."]),
             ("How does Rafa feel about the trip to work?", ["It's OK because he reads on the train.", "He hates it because it's long.",
                                                              "He wants to find a studio near his office."])]),
    "rp4": ("Navy Pier\n\nNavy Pier is one of the most popular places in Chicago for tourists. It's next to the lake, and the (1) ___ of "
            "the city from the end of the pier is wonderful. There are restaurants, stores and a big theater. In summer, there are "
            "(2) ___ on Wednesday and Saturday nights, so a lot of people stay late. You can also take a boat (3) ___ on the lake. "
            "It's a good idea to make a (4) ___ for the boat on weekends, because it's often full. Getting there is (5) ___: take "
            "the bus from downtown, or walk from the train. And you can (6) ___ souvenirs in the stores on the pier.",
            [["view", "sky", "space"], ["fireworks", "storms", "fires"], ["tour", "guide", "visitor"],
             ["reservation", "promise", "schedule"], ["easy", "careful", "comfortable"], ["buy", "pay", "spend"]]),
    "rp5": ("Hi Bia,\n\nThanks (1) ___ the photos from Saturday! I love the one of you and Sam at the picnic. It started to rain just "
            "after you left. Did you get home OK?\n\nI'm writing (2) ___ ask you something. Are you free next Sunday? Tom and Kate "
            "are having a barbecue, and they want you to come. If the weather (3) ___ good, we'll eat in the yard. If not, we'll "
            "eat inside. It's Ben's birthday, so we're going to celebrate with balloons!\n\nI've (4) ___ bought a gift for Ben. It's (5) ___ book about baseball. Could you bring some ice cream? "
            "Kate says the kids love it more (6) ___ cake!\n\nEmma",
            [["for"], ["to"], ["is"], ["already", "just"], ["a"], ["than"]]),
    "lp1": [
        ([("Bia", "Does the movie start at seven fifteen?"), ("Rafa", "No, that's the time of the bus. The movie starts at seven forty-five.")],
         "What time does the movie start?", 1,
         [(F.clock(7, 15), "Relógio marcando 7h15."), (F.clock(7, 45), "Relógio marcando 7h45."), (F.clock(8, 15), "Relógio marcando 8h15.")]),
        ([("Tom", "Are you taking the train to the airport tomorrow?"),
          ("Emma", "I usually take the train, but my flight is very early, so I'll take a taxi. The bus is too slow.")],
         "How is Emma going to go to the airport?", 2,
         [(F.transport("train"), "Um trem."), (F.transport("bus"), "Um ônibus."), (F.transport("taxi"), "Um táxi.")]),
        ([("Linda", "Is it going to rain on Saturday?"),
          ("Sam", "The weather forecast says rain on Friday, but on Saturday it's going to be sunny and cold.")],
         "What's the weather going to be like on Saturday?", 0,
         [(F.weather("sun"), "Sol, sem nuvens."), (F.weather("rain"), "Nuvem com chuva."), (F.weather("snow"), "Nuvem com neve.")]),
        ([("Rafa", "Oh no! I left my backpack on the train!"), ("Bia", "Was your phone in it?"),
          ("Rafa", "No, I have my phone here. But my umbrella was in it.")],
         "What did Rafa leave on the train?", 2,
         [(F.thing2("umbrella"), "Um guarda-chuva."), (F.thing("phone"), "Um celular."), (F.thing2("backpack"), "Uma mochila.")]),
        ([("Bia", "Nice sneakers! Were they expensive?"),
          ("Sam", "Not really. The black ones were fifty-four dollars, but these were forty-five.")],
         "How much were Sam's sneakers?", 0,
         [(F.tag("$45"), "Etiqueta de preço: 45 dólares."), (F.tag("$54"), "Etiqueta de preço: 54 dólares."), (F.tag("$60"), "Etiqueta de preço: 60 dólares.")]),
    ],
    "lp2": ([("Tom", "Hi, everyone. Here are the plans for our summer party."),
             ("Tom", "It's going to be on Friday, July 16, in Lincoln Park.", "It's going to be on Friday, July sixteenth, in Lincoln Park."),
             ("Tom", "We'll meet at the park at four thirty. Please don't be late!"),
             ("Tom", "The company will pay for the food, but please bring your own drinks."),
             ("Tom", "If it rains, we'll have the party at the office, in the big meeting room on floor 6.", "If it rains, we'll have the party at the office, in the big meeting room on floor six."),
             ("Tom", "You can take bus number 22. It stops near the park.", "You can take bus number twenty-two. It stops near the park.")],
            [("Summer party — day: [[1]]", ["Friday"]),
             ("Time to meet at the park: [[1]]", ["4:30", "four thirty", "half past four", "4:30 p.m."]),
             ("Bring your own: [[1]]", ["drinks"]),
             ("If it rains: the meeting room on floor [[1]]", ["6", "six"]),
             ("Bus number: [[1]]", ["22", "twenty-two", "twenty two"])]),
    "lp3": ([("Bia", "Sam! Tom says you have a new job!"),
             ("Sam", "Yes! I'm a receptionist at a hotel downtown. It's part-time, so I can study, too."),
             ("Bia", "That's great! What do you do there?"),
             ("Sam", "I check in the guests, answer the phone and help people with their luggage."),
             ("Bia", "Do you like it?"),
             ("Sam", "I love it! A lot of guests are from Mexico, so I speak Spanish every day. But the hours are hard. On Saturday, I work all night."),
             ("Bia", "Oh no! And the café?"),
             ("Sam", "I work at the café on weekdays, too, but only in the afternoon."),
             ("Bia", "Wow, you're really hard-working! When do you sleep?"),
             ("Sam", "On Sunday! I sleep all day.")],
            [("Why is Sam's new job part-time?", ["Because he studies, too.", "Because the hotel is far.", "Because he works at the café on weekends."]),
             ("What does Sam do at the hotel?", ["He helps guests when they arrive.", "He cooks breakfast for the guests.", "He cleans the rooms."]),
             ("What does Sam like about the job?", ["He can speak Spanish with the guests.", "The hours are easy.", "He can sleep at work."]),
             ("When does Sam work at the hotel all night?", ["On Saturday.", "On Sunday.", "On weekdays."]),
             ("What does Sam do on Sundays?", ["He sleeps.", "He works at the café.", "He studies all day."])]),
    "lp4": [
        ([("Linda", "Hi, Emma, it's Linda. I'm going away on Friday for a week. Could you take out my trash on Tuesday? "
                    "And please call me tonight. Thanks!")],
         "What does Linda want Emma to do on Tuesday?", ["Take out her trash.", "Go away with her.", "Call her tonight."]),
        ([("Rafa", "I hurt my back at the gym yesterday."), ("Tom", "You should lie down and rest. Don't work out this week."),
          ("Rafa", "But I have a race on Sunday!"), ("Tom", "Forget the race, Rafa.")],
         "What does Tom say Rafa should do?", ["To rest and stop working out for a week.", "To run the race on Sunday.", "To go back to the gym today."]),
        ([("Emma", "Good morning, everyone! Today, we aren't going to work out in the gym. It's warm and sunny, so we're going to run on the "
                   "Lakefront Trail. We'll meet at the bridge at eight. Run slowly at first, and slow down if you feel tired. Please bring water!")],
         "Where are they going to work out today?", ["Next to the lake.", "In the gym.", "In a park downtown."]),
        ([("Bia", "Why don't we go to the movies on Friday?"), ("Rafa", "I can't on Friday. I'm working late. How about Saturday?"),
          ("Bia", "Saturday is perfect. Sunday is good for me, too, but the movie ends on Saturday.")],
         "When are they going to the movies?", ["On Saturday.", "On Friday.", "On Sunday."]),
        ([("Linda", "How was the trip to New York, Rafa?"),
          ("Rafa", "Amazing! The best part was the musical. The ferry was fun, too, but it was really cold. And the hotel was OK.")],
         "What did Rafa like most in New York?", ["The musical.", "The ferry.", "The hotel."]),
    ],
    "lp5": ([("Emma", "Bia, I'm making a list for Tom's barbecue. Can you bring some ice cream?"),
             ("Bia", "Sure. Kate asked me, too. What about Linda?"),
             ("Emma", "Linda wanted to make a cake, but Kate already has one. So Linda is going to bring some fruit."),
             ("Bia", "And Sam? He cooks so well."),
             ("Emma", "Sam is bringing bread from his family's restaurant."),
             ("Bia", "What about Rafa? Last time he forgot the drinks!"),
             ("Emma", "I know! This time, Rafa is bringing chairs. Tom doesn't have enough for everyone."),
             ("Bia", "And you?"),
             ("Emma", "I'm bringing some games for the kids. Tom already bought the drinks.")],
            ["bread", "a cake", "chairs", "drinks", "fruit", "games", "ice cream", "rice"],
            [("What is Bia going to bring?", "ice cream"),
             ("What is Linda going to bring?", "fruit"),
             ("What is Sam going to bring?", "bread"),
             ("What is Rafa going to bring?", "chairs"),
             ("What is Emma going to bring?", "games")]),
}

# ═════════════════════════════════════════ SIMULADO 2
MOCK2 = {
    "id": "a2-key-2", "title": "Simulado A2 Key #2 (não oficial)",
    "rp1": [
        ("HOTEL GUESTS\nCheck-out time is 11 a.m.\nYou can leave your luggage at reception until 5 p.m.",
         "What does the sign say?",
         ["Guests can leave their bags at the hotel after they check out.", "Guests have to check out at 5 p.m.",
          "Reception closes at 11 a.m."]),
        ("FLIGHT 208 TO NEW YORK\nNew gate: 14\nBoarding at 6:40 p.m.",
         "What does the sign say?",
         ["Passengers for New York have to go to a different gate.", "The flight to New York is two hours late.",
          "Boarding for New York starts at 4:40."]),
        ("Sam: Bia, I'm going to be late. The bus is very slow because of the snow. Can you order my coffee for me? Large, no sugar!",
         "What does Sam want?",
         ["He wants Bia to order for him.", "He wants Bia to take a taxi.", "He doesn't want any coffee today."]),
        ("CLARK STREET LIBRARY\nYou can have the books for 3 weeks.\nLate? $1 a day for every book.",
         "What does the sign say?",
         ["You pay if you give back a book late.", "You can buy a book for $1.", "The library is closed for 3 weeks."]),
        ("LINCOLN PARK\nPlease don't leave trash in the park.\nTake it home with you. Thank you!",
         "What does the sign say?",
         ["Visitors have to take their trash with them.", "Visitors can't eat in the park.", "The park is closed today because of the trash."]),
        ("Emma,\nThank you for the flowers! They're beautiful. Would you like to come for tea next week?\nLinda",
         "Why did Linda write this message?",
         ["To invite Emma to her home.", "To ask Emma to buy some flowers.", "To ask Emma for some flowers."]),
    ],
    "rp2": ("Summer courses at the Clark Street Library",
            [("Mexican Cooking", "Learn to make three easy Mexican meals. The course is on Tuesday evenings, from 6 to 8 p.m., and you can "
                                 "eat everything you make! Please bring a bowl and a spoon. Price: $90 for six evenings."),
             ("Phone Photos", "Take better photos with your cell phone. We meet on Saturday mornings at the library and then walk to "
                              "different places in the city: the river, the parks and the lake. It's OK if you've "
                              "never taken a course before. Price: $60 for four mornings."),
             ("Swimming", "It's never too late to learn! This course is only for people over 18. We swim at the city pool on Monday and "
                          "Wednesday mornings at 7 a.m., and every teacher has only five students. Price: $120 for eight mornings. Towels are free.")],
            [("What course is in the evening?", 0),
             ("In what course do you visit different places?", 1),
             ("What course is the most expensive?", 2),
             ("In what course can you eat what you make?", 0),
             ("What course is only for people over 18?", 2),
             ("What course is on the weekend?", 1),
             ("In what course do you get something free?", 2)]),
    "rp3": ("A day with Kate Wilson, doctor\n\n"
            "Kate Wilson is a doctor at a hospital in Chicago. She's married to Tom, and they have two children, Ben and Lily.\n\n"
            "\"My day starts very early,\" says Kate. \"I get up at five thirty and go running by the lake before work. It's the only "
            "quiet moment of my day!\" At the hospital, she sees about thirty people every day. \"Most of them have a cold or the flu, "
            "but sometimes there's an emergency, and then I have to work late.\"\n\n"
            "Kate loves her job, but it isn't easy for her family. \"Tom picks up the kids from school on most days, and he cooks "
            "dinner. I do the dishes!\" she laughs. On weekends, the family turns off their phones and goes to the park or visits "
            "Tom's parents.\n\n"
            "What should young doctors do? \"Sleep well, eat healthy food and spend time with your family. You can't help "
            "people if you're always tired.\"",
            [("Why does Kate like running in the morning?", ["It's quiet.", "She can run with Tom.", "The hospital is next to the lake."]),
             ("What's the problem of most people at the hospital?", ["A cold or the flu.", "An emergency.", "They're tired."]),
             ("When does Kate work late?", ["When there's an emergency.", "Every Friday.", "When Tom cooks dinner."]),
             ("Who usually picks up the children from school?", ["Tom.", "Kate.", "Tom's parents."]),
             ("What does the family do on weekends?", ["They don't use their phones.", "They work at the hospital.", "They cook for Tom's parents."])]),
    "rp4": ("Starved Rock\n\nStarved Rock is a beautiful park about two hours from Chicago by car. Visitors can walk on long (1) ___ "
            "through the forest and see the river from the top of the hills. In spring, there are (2) ___ everywhere, and in winter, "
            "you can see ice on the rocks. If you want to stay the night, you can go (3) ___ or sleep at the hotel. The hotel is very "
            "(4) ___ in summer, so make a reservation early. Remember to bring good shoes, because the paths can be (5) ___ after the "
            "rain. And please (6) ___ your trash with you: the park is for everyone!",
            [["paths", "bridges", "fields"], ["flowers", "clouds", "storms"], ["camping", "surfing", "bowling"],
             ["popular", "quiet", "modern"], ["wet", "dry", "warm"], ["take", "throw", "put"]]),
    "rp5": ("Hi Bia,\n\nThank you (1) ___ helping me with my new phone yesterday. Now I can send photos to Leo and Mia every day! "
            "They (2) ___ never seen so many photos of their grandmother!\n\nI have a question. My son wants me to download an app for "
            "video calls, but I don't know (3) ___ to do it. Could you come to (4) ___ apartment next week? I'm free (5) ___ Tuesday "
            "and Thursday. If you come on Thursday, I (6) ___ make your favorite cookies to celebrate!\n\nLinda",
            [["for"], ["have"], ["how"], ["my"], ["on"], ["will"]]),
    "lp1": [
        ([("Bia", "My appointment with the dentist was on Tuesday, but the dentist called me today."),
          ("Emma", "Is it on Wednesday now?"), ("Bia", "No, Wednesday was full. It's on Thursday.")],
         "When is Bia's appointment now?", 2,
         [(F.calendar("TUE"), "Calendário: terça-feira (TUE)."), (F.calendar("WED"), "Calendário: quarta-feira (WED)."),
          (F.calendar("THU"), "Calendário: quinta-feira (THU).")]),
        ([("Tom", "We wanted to go camping this weekend, but it's going to rain."), ("Linda", "So what are you going to do?"),
          ("Tom", "The kids wanted to go swimming, but the pool is closed. So we're going bowling on Sunday.")],
         "What is Tom's family going to do on Sunday?", 0,
         [(F.activity("bowling"), "Bola e pinos de boliche."), (F.activity("camping"), "Uma barraca de camping."),
          (F.activity("swimming"), "Pessoa nadando.")]),
        ([("Linda", "I wanted to wear my new dress to the party, but it's too cold."), ("Emma", "What about your coat?"),
          ("Linda", "No, the coat is too heavy. I'll wear my warm sweater.")],
         "What is Linda going to wear to the party?", 1,
         [(F.clothes("dress"), "Um vestido."), (F.sweater(), "Um suéter."), (F.clothes("coat"), "Um casaco comprido com botões.")]),
        ([("Sam", "My flight leaves at three twenty and arrives at five thirty."), ("Bia", "Five thirty? Great. I'll pick you up at the airport.")],
         "What time does Sam's flight arrive?", 2,
         [(F.clock(3, 20), "Relógio marcando 3h20."), (F.clock(3, 50), "Relógio marcando 3h50."), (F.clock(5, 30), "Relógio marcando 5h30.")]),
        ([("Emma", "My bike had a problem this morning, so I didn't ride it."), ("Tom", "Did you take the bus?"),
          ("Emma", "I wanted to, but it was full. So I took the train.")],
         "How did Emma get to work this morning?", 1,
         [(F.transport("bike"), "Uma bicicleta."), (F.transport("train"), "Um trem."), (F.transport("bus"), "Um ônibus.")]),
    ],
    "lp2": ([("Emma", "Hi, everyone! Welcome to the Lakefront Running Club."),
             ("Emma", "We run together every Tuesday and every Saturday."),
             ("Emma", "On Tuesday, we run in the evening, at six forty-five. On Saturday, we run at eight in the morning."),
             ("Emma", "We meet at the café on Clark Street."),
             ("Emma", "The club costs 35 dollars a year.", "The club costs thirty-five dollars a year."),
             ("Emma", "If it rains, we'll work out in the gym. And everyone new gets a free T-shirt!")],
            [("Days: Tuesday and [[1]]", ["Saturday"]),
             ("Time on Tuesday: [[1]]", ["6:45", "six forty-five", "quarter to seven", "6:45 p.m."]),
             ("Meeting place: the café on [[1]] Street", ["Clark"]),
             ("Price for a year: $[[1]]", ["35", "thirty-five", "thirty five"]),
             ("Free gift: a [[1]]", ["T-shirt", "t-shirt", "tshirt", "T shirt"])]),
    "lp3": ([("Bia", "Linda! Are you ready for your trip?"),
             ("Linda", "Not yet! I have to pack my suitcase."),
             ("Bia", "Are you going to Miami again?"),
             ("Linda", "No, not this time. We're going to Orlando. My son and his family are coming, too. Leo and Mia want to see the parks there."),
             ("Bia", "How many days are you staying there?"),
             ("Linda", "Ten days. We're leaving on Saturday."),
             ("Bia", "Are you flying?"),
             ("Linda", "Yes. My son wanted to drive, but it's too far. It's twenty hours by car!"),
             ("Bia", "Can I help with anything?"),
             ("Linda", "Yes, please! Could you pick up my mail every two days and look after my plants?"),
             ("Bia", "Of course. No problem.")],
            [("Where is Linda going?", ["To Orlando.", "To Miami.", "To New York."]),
             ("Who is going with Linda?", ["Her son and his family.", "Her friends from Clark Street.", "Only Leo and Mia."]),
             ("How long is Linda staying?", ["Ten days.", "Two weeks.", "Twenty days."]),
             ("Why aren't they going by car?", ["It takes too long.", "Linda's son doesn't have a car.", "Flying is cheaper."]),
             ("What is Bia going to do for Linda?", ["Pick up her mail.", "Drive her to the airport.", "Help her pack."])]),
    "lp4": [
        ([("Tom", "Hi, Rafa, it's Tom. Sorry, I can't play soccer tonight. My son had an accident at school. He's OK, but I need to stay home. Can we play next Thursday? Call me, OK?")],
         "Why is Tom calling Rafa?", ["To say he can't play tonight.", "To invite Rafa to dinner.", "To ask about Rafa's son."]),
        ([("Emma", "You look tired, Bia."), ("Bia", "I stayed up until two last night. I was finishing a project for work, and I was really worried about it.")],
         "Why is Bia tired?", ["She went to bed late.", "She ran this morning.", "She was sick last night."]),
        ([("Sam", "Good evening! Your room is on the eighth floor. Breakfast is in the restaurant downstairs, from seven to ten. "
                  "And check-out is at eleven.")],
         "Where is breakfast?", ["In the restaurant downstairs.", "In the guests' rooms.", "On the eighth floor."]),
        ([("Linda", "Rafa, could you help me? My printer doesn't work."), ("Rafa", "Did you turn it on?"),
          ("Linda", "Of course!"), ("Rafa", "Oh, look. There's no paper in it.")],
         "What's the problem with the printer?", ["It has no paper.", "It isn't on.", "It's too old."]),
        ([("Emma", "Next year, I want to run a marathon in a different city, maybe in New York. But first, I want to swim better. "
                   "I'm going to take a swimming course in January. If I practice every week, I'll improve quickly.")],
         "What is Emma going to do first?", ["Take a swimming course.", "Run a marathon in New York.", "Visit a new city."]),
    ],
    "lp5": ([("Bia", "Sam, what are your plans for next summer?"),
             ("Sam", "I'm going back to Mexico to see my grandmother. What about Emma?"),
             ("Bia", "Emma wants to walk in the mountains. She loves nature."),
             ("Sam", "And Rafa? Is he going to Brazil with you?"),
             ("Bia", "No! Rafa doesn't want to fly this time. He's going to rent a house in the countryside with some friends from work."),
             ("Sam", "And Linda? She loves Miami."),
             ("Bia", "Not this year. She's going on a ship! Ten days at sea. She's so lucky!"),
             ("Sam", "Wow! What about Tom?"),
             ("Bia", "Tom's family is going to New York. Ben and Lily want to see a musical on Broadway.")],
            ["To Brazil", "To Mexico", "To New York", "To Miami", "On a ship", "To the countryside", "To the mountains", "To an island"],
            [("Where is Sam going next summer?", "To Mexico"),
             ("Where is Emma going next summer?", "To the mountains"),
             ("Where is Rafa going next summer?", "To the countryside"),
             ("Where is Linda going next summer?", "On a ship"),
             ("Where is Tom's family going next summer?", "To New York")]),
}

# posição da alternativa certa na escuta (o motor mostra as alternativas na ordem do arquivo)
ROTATE = [1, 0, 2, 2, 1, 0, 1, 2, 0, 0]


def place(options, k):
    """Põe a alternativa certa (options[0]) na posição k e devolve (alternativas, índice certo)."""
    rest = options[1:]
    out = rest[:k] + [options[0]] + rest[k:]
    return out, k


def dialogue_sentence(sid, lines, context):
    target = "\n".join(f"{l[0]}: {l[1]}" for l in lines)
    tts = " ".join(l[2] if len(l) > 2 else l[1] for l in lines)
    return {"id": sid, "target": target, "translation": f"Áudio do Simulado: {context}.", "audio": {"ttsText": tts}}


def build_mock(M, figdir_rel):
    mid = M["id"]
    sentences, reading, listening = [], [], []
    files = {}

    def save(name, content, alt):
        rel = f"{figdir_rel}/{mid}-{name}.svg"
        files[rel] = content
        return {"src": rel, "alt": alt}

    def mc(eid, part, question, options, correct=0, passage=None, shuffle=True):
        ex = {"id": eid, "type": "multiple_choice", "skill": SKILL[part], "prompt": PROMPTS[part]}
        if passage:
            ex["passage"] = passage
        ex.update({"question": question, "options": options, "correct": [correct], "shuffle": shuffle})
        reading.append(ex)

    for i, (notice, q, opts) in enumerate(M["rp1"]):
        mc(f"rp1-q{i + 1}", "rp1", q, opts, passage=notice)
    title, texts, qs = M["rp2"]
    names = [n for n, _ in texts]
    passage = title + "\n\n" + "\n\n".join(f"{LETTERS[k]}. {n}\n{t}" for k, (n, t) in enumerate(texts))
    for i, (q, k) in enumerate(qs):
        mc(f"rp2-q{i + 1}", "rp2", q, [f"{LETTERS[j]}. {n}" for j, n in enumerate(names)], k, passage=passage, shuffle=False)
    passage, qs = M["rp3"]
    for i, (q, opts) in enumerate(qs):
        mc(f"rp3-q{i + 1}", "rp3", q, opts, passage=passage)
    text, gaps = M["rp4"]
    for i, opts in enumerate(gaps):
        mc(f"rp4-q{i + 1}", "rp4", f"Gap ({i + 1})", opts, passage=text)
    text, accepts = M["rp5"]
    for i, acc in enumerate(accepts):
        t = text.replace(f"({i + 1}) ___", "[[1]]")
        reading.append({"id": f"rp5-q{i + 1}", "type": "fill_blank", "skill": "grammar", "prompt": PROMPTS["rp5"],
                        "text": t, "blanks": [{"id": "1", "accept": acc}]})

    def ls(eid, part, sid, question, options=None, correct=0, accept=None, opt_figs=None):
        ex = {"id": eid, "type": "listening", "skill": "listening", "prompt": PROMPTS[part], "sentenceId": sid,
              "mode": "dictation" if accept else "choose_text", "question": question, "maxPlays": 2}
        if accept:
            ex["accept"] = accept
        else:
            ex["options"] = options; ex["correct"] = [correct]
        if opt_figs:
            ex["optionFigures"] = opt_figs
        listening.append(ex)

    for i, (lines, q, correct, figs) in enumerate(M["lp1"]):
        sid = f"{mid}-lp1-{i + 1}"
        sentences.append(dialogue_sentence(sid, lines, "escolha a figura"))
        opt_figs = [save(f"lp1-q{i + 1}-{LETTERS[k].lower()}", s, alt) for k, (s, alt) in enumerate(figs)]
        ls(f"lp1-q{i + 1}", "lp1", sid, q, LETTERS, correct, opt_figs=opt_figs)
    lines, notes = M["lp2"]
    sid = f"{mid}-lp2"
    sentences.append(dialogue_sentence(sid, lines, "anotações"))
    for i, (note, accept) in enumerate(notes):
        ls(f"lp2-q{i + 1}", "lp2", sid, note, accept=accept)
    lines, qs = M["lp3"]
    sid = f"{mid}-lp3"
    sentences.append(dialogue_sentence(sid, lines, "conversa longa"))
    for i, (q, opts) in enumerate(qs):
        o, k = place(opts, ROTATE[i])
        ls(f"lp3-q{i + 1}", "lp3", sid, q, o, k)
    for i, (lines, q, opts) in enumerate(M["lp4"]):
        sid = f"{mid}-lp4-{i + 1}"
        sentences.append(dialogue_sentence(sid, lines, "diálogo ou recado curto"))
        o, k = place(opts, ROTATE[5 + i])
        ls(f"lp4-q{i + 1}", "lp4", sid, q, o, k)
    lines, options, qs = M["lp5"]
    sid = f"{mid}-lp5"
    sentences.append(dialogue_sentence(sid, lines, "relacione"))
    for i, (q, ans) in enumerate(qs):
        ls(f"lp5-q{i + 1}", "lp5", sid, q, options, options.index(ans))

    exam = {
        "$schema": "../../_schema/exam.schema.json", "schemaVersion": 3, "id": mid, "kind": "mock", "proficiencyLevel": "A2",
        "title": M["title"], "instructions": INSTRUCTIONS, "timeLimitSec": 4200, "passPercent": 60,
        "scoring": {"scaleMax": 100, "passScore": 60},
        "sections": [
            {"id": "reading", "title": "Reading", "skill": "reading", "timeLimitSec": 2400, "weight": 60,
             "exerciseIds": [e["id"] for e in reading], "shuffle": False, "maxScore": 60, "minScore": 24},
            {"id": "listening", "title": "Listening", "skill": "listening", "timeLimitSec": 1800, "weight": 40,
             "exerciseIds": [e["id"] for e in listening], "shuffle": False, "maxScore": 40, "minScore": 16},
        ],
        "sentences": sentences, "exercises": reading + listening,
    }
    entry = {"id": mid, "title": M["title"], "file": f"exams/mock/{mid}.json", "proficiencyLevel": "A2", "timeLimitSec": 4200, "access": "free"}
    return exam, entry, files


def build_mocks(content_root):
    entries = []
    figdir_rel = "exams/mock/figures"
    figdir_abs = os.path.join(content_root, figdir_rel)
    os.makedirs(figdir_abs, exist_ok=True)
    for f in os.listdir(figdir_abs):
        if f.startswith("a2-key-") and f.endswith(".svg"):
            os.remove(os.path.join(figdir_abs, f))
    for M in (MOCK1, MOCK2):
        exam, entry, files = build_mock(M, figdir_rel)
        for rel, content in files.items():
            with open(os.path.join(content_root, rel), "w", encoding="utf-8") as f:
                f.write(content)
        with open(os.path.join(content_root, entry["file"]), "w", encoding="utf-8") as f:
            json.dump(exam, f, ensure_ascii=False, indent=2); f.write("\n")
        entries.append(entry)
        print(f"simulado {entry['id']}: {len(exam['exercises'])} questões, {len(files)} figuras")
    with open(os.path.join(content_root, "_producao", "mock-exams-en-a2.json"), "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2); f.write("\n")
    return entries
