"""Simulados no formato do B1 Preliminary (PET) #1 e #2 (exams/mock/b1-preliminary-1.json, b1-preliminary-2.json).

Formato fixo (GRADE-EN-B1.md, D6 e D8): Reading 32 questões / 45 min / 0–50 (mín. 30), partes 5/5/5/5/6/6;
Listening 25 questões / 30 min / 0–50 (mín. 30), partes 7/6/6/6, cada áudio até 2 vezes.
Figuras SVG leves só na Listening Parte 1 (3 por questão, 21 por Simulado). Writing (Partes 1 e 2) e Speaking (Partes 1 a 4)
ficam fora da nota: viram o roteiro de autoavaliação do T16. Conteúdo inédito, elenco fixo de Chicago, escopo B1
(lista branca e gates do validador).

Cobertura planejada (o validador e o relatório do build conferem os números):
- Simulado 1: avisos da biblioteca, da piscina e da loja, recados; programas de fim de semana em Chicago; Linda e as
  memórias do Brooklyn; voluntários no banco de alimentos; aprender a cozinhar; convite do Rafa; dia de voluntariado da
  horta (anotações); entrevista com o Sam sobre o food truck.
- Simulado 2: avisos do prédio, do trem e do museu, recados; cursos noturnos; o triatlo da Emma; a história do trem L;
  o primeiro ano da Bia em Chicago; e-mail do Sam; excursão do escritório (anotações); entrevista com a Bia sobre o app.
"""
import os, json
import figures as F

LETTERS = ["A", "B", "C"]
EIGHT = ["A", "B", "C", "D", "E", "F", "G", "H"]
DISCLAIMER = "Simulado no formato do B1 Preliminary (PET). Não oficial e sem vínculo com a Cambridge University Press & Assessment."

INSTRUCTIONS = (
    f"**{DISCLAIMER}**\n\n"
    "57 questões em 75 minutos, em 2 partes com cronômetro próprio, na ordem e na contagem das partes do B1 Preliminary:\n\n"
    "- **Reading**: 32 questões, 45 minutos, de 0 a 50 pontos (mínimo de 30). Partes: 1 avisos e mensagens (5), "
    "2 relacione cada pessoa a um dos 8 textos (5), 3 texto longo (5), 4 frases que faltam no texto (5), "
    "5 lacunas de vocabulário (6) e 6 lacunas abertas: digite uma palavra só (6).\n"
    "- **Listening**: 25 questões, 30 minutos, de 0 a 50 pontos (mínimo de 30). Cada áudio toca até 2 vezes. Partes: "
    "1 escolha a figura (7), 2 diálogos curtos (6), 3 complete as anotações com uma palavra (6) e 4 entrevista longa (6).\n\n"
    "Para ser aprovado, você precisa de 70 de 100 pontos e do mínimo de cada parte. Questão em branco vale erro. "
    "Leia a pergunta (e olhe as figuras) antes de dar o play.\n\n"
    "**Fora da nota:** o B1 Preliminary oficial também tem Writing (Parte 1, um e-mail; Parte 2, um artigo ou uma história) "
    "e Speaking (Partes 1 a 4). O app não corrige texto livre nem fala: treine essas partes com o roteiro de autoavaliação da lição "
    "\"Parabéns e estratégia para o B1 Preliminary\", no Tópico Reta Final B1."
)

PROMPTS = {
    "rp1": "Parte 1 — Leia o aviso ou a mensagem e escolha a resposta certa.",
    "rp2": "Parte 2 — Leia a descrição da pessoa e escolha o texto (A–H) que combina melhor com ela.",
    "rp3": "Parte 3 — Leia o texto e responda.",
    "rp4": "Parte 4 — Cinco frases foram tiradas do texto. Escolha a frase (A–H) de cada lacuna.",
    "rp5": "Parte 5 — Leia o texto e escolha a palavra certa para a lacuna.",
    "rp6": "Parte 6 — Leia o texto e escreva UMA palavra na lacuna.",
    "lp1": "Parte 1 — Ouça e escolha a figura certa.",
    "lp2": "Parte 2 — Ouça o diálogo e responda.",
    "lp3": "Parte 3 — Ouça e complete as anotações com UMA palavra.",
    "lp4": "Parte 4 — Ouça a entrevista e responda.",
}
SKILL = {"rp1": "reading", "rp2": "reading", "rp3": "reading", "rp4": "reading", "rp5": "vocabulary", "rp6": "grammar"}
ROTATE = [1, 2, 0, 2, 0, 1, 0, 1, 2, 1, 2, 0]

# ═════════════════════════════════════════ SIMULADO 1
MOCK1 = {
    "id": "b1-preliminary-1", "title": "Simulado B1 Preliminary #1 (não oficial)",
    "rp1": [
        ("CLARK STREET LIBRARY\nPlease return all books by the last day of the month. After that, you will pay one dollar for each extra day.",
         "What does the notice say?",
         ["You have to pay if you return a book late.", "The library will close at the end of the month.", "You can borrow books for one dollar a day."]),
        ("Sam, the bus is very slow because of the snow. Could you start the meeting without me? I should be there in twenty minutes. Emma",
         "Why is Emma writing to Sam?",
         ["She is going to be late for the meeting.", "She wants to cancel the meeting.", "She needs Sam to pick her up."]),
        ("POOL\nChildren under ten can only swim if their mother or father stays with them the whole time.",
         "What does the notice say?",
         ["Young children need their mother or father with them.", "Children under ten can't use the pool.", "Mothers and fathers can't swim when children are in the pool."]),
        ("Hi Rafa, the jacket you ordered isn't available in blue. We can send it in black, or we can give you your money back. Please reply by Friday.",
         "What does Rafa need to do?",
         ["Choose the black jacket or ask for his money back.", "Pay more for the blue jacket.", "Send the black jacket back by Friday."]),
        ("Bia, the man who is going to fix the washing machine will come between two and four tomorrow. Could you be at home to let him in? I'll be at the doctor's. Linda",
         "What does Linda want Bia to do?",
         ["Wait at home for someone.", "Fix the washing machine.", "Go to the doctor with her."]),
    ],
    "rp2": ("Weekend ideas in Chicago", [
        ("Science Museum", "On Saturdays, kids under twelve get in free. Children can touch everything, play science games and learn how machines work."),
        ("Lakefront Runners", "Join us every Sunday at seven in the morning for a friendly run by the lake. All levels are welcome, and it's free."),
        ("Old Movie Night", "A small, quiet theater shows movies that are more than seventy years old every Friday evening. Coffee and cake are included in the ticket."),
        ("Cooking Around the World", "Cook a Japanese dinner in teams with a cook from a famous restaurant, then eat it together. Bring your friends!"),
        ("Holiday Market", "Over fifty local artists sell handmade gifts: cups, candles, bags and more. Open every weekend in December."),
        ("Jazz Breakfast", "Enjoy eggs, bread and a loud live band on Sunday mornings. Tables fill up fast, so book early."),
        ("Bike Tour", "See the most famous buildings downtown on a three-hour bike tour. Tours leave every afternoon from the river."),
        ("Kids' Theater Show", "A musical about a lost dog for children. Tickets are forty dollars, and the show lasts two hours."),
    ], [
        ("Tom wants to take his kids somewhere they can learn something new, and he doesn't want to spend much money.", 0),
        ("Emma wants to go running outside with other people early in the morning.", 1),
        ("Linda loves old movies and wants to spend a quiet evening out.", 2),
        ("Rafa wants to learn how to make food from a different country with his friends.", 3),
        ("Bia wants to buy presents that were made by local people.", 4),
    ]),
    "rp3": ("Writing my memories\n\n"
            "When I retired from teaching last June, everybody asked me the same question: \"What are you going to do now?\" "
            "To be honest, I didn't know. For thirty years, my days had been full of students, tests and meetings. Suddenly, I had nothing to do.\n\n"
            "Then my neighbor's daughter found a box of old photos in my closet. They were from Brooklyn in the 1980s, when I was a young teacher there. "
            "As we looked at them, I told her stories about the people on my street, the corner store and the summer the lights went out in the whole city. "
            "\"You should write these down,\" she said.\n\n"
            "So I did. At first, I wrote for ten minutes every morning, just for myself. However, my friends in Chicago started asking to read the stories, "
            "and they encouraged me to keep going. Now I write for two hours a day, and I've finished twelve chapters.\n\n"
            "Writing hasn't always been easy. Some days, I sit in front of the computer and nothing comes. On those days, I go for a walk by the lake, "
            "and the ideas usually come back. I'm not sure that anybody will ever publish my book, but that isn't the point. "
            "I'm learning things about my own life that I had forgotten.", [
        ("How did Linda feel right after she retired?", ["She didn't know what to do with her time.", "She was excited about her new book.", "She wanted to go back to Brooklyn.", "She was tired of her friends' questions."]),
        ("How did Linda get the idea to write?", ["A young neighbor told her to write the stories down.", "A teacher asked her to write about Brooklyn.", "She read a book about the 1980s.", "Her old students wanted to know about her life."]),
        ("Why did Linda start writing more?", ["Her friends wanted to read the stories.", "She had more free time in the summer.", "A company wanted to publish them.", "She stopped going for walks."]),
        ("What does Linda do when she can't write?", ["She goes for a walk.", "She looks at old photos.", "She calls her friends.", "She reads other books."]),
        ("What is the most important thing about the book for Linda?", ["Remembering her own life.", "Seeing it in a store.", "Making money from it.", "Finishing it quickly."]),
    ]),
    "rp4": ("Helping at the food bank\n\n"
            "Every Saturday morning, a team of volunteers meets at the food bank in Pilsen. (1) ___ Most of them have full-time jobs, "
            "but they give up three hours of their weekend to help their neighbors.\n\n"
            "The work starts at eight. First, the volunteers open the boxes that local stores have given. (2) ___ After that, they put "
            "the food on long tables, so that families can choose what they need.\n\n"
            "At ten, the doors open. (3) ___ Some come every week, and the volunteers know their names. \"It's not only about food,\" "
            "says Sam. He has volunteered here for two years. (4) ___\n\n"
            "Many volunteers say they get more than they give. Bia started last spring, and she agrees. \"I came because I wanted to help. "
            "(5) ___ Now some of my best friends are people I met here.\"",
            ["A. They check that everything is still good to eat.",
             "B. They are students, nurses, designers and retired teachers.",
             "C. \"People want to talk and feel that somebody cares.\"",
             "D. I didn't expect to find a community at the same time.",
             "E. The food bank was built more than fifty years ago.",
             "F. By then, there is usually a long line outside.",
             "G. Volunteers have to bring their own food.",
             "H. Unfortunately, the store closed last year."],
            [1, 0, 5, 2, 3]),
    "rp5": ("Learning to cook\n\n"
            "A year ago, I couldn't cook at all. I ate in restaurants every night, and it (1) ___ me a lot of money. Then a friend (2) ___ me to try "
            "an easy recipe. I was nervous, but the result was much better than I had (3) ___. Now I cook five nights a week. "
            "My biggest (4) ___ was learning to use the oven, because I burned everything at first! I've also learned to (5) ___ my meals "
            "on Sunday, so I don't have to think about it during the week. Cooking has become one of my favorite ways to (6) ___ after work.",
            [["cost", "took", "paid", "charged"],
             ["persuaded", "made", "let", "stopped"],
             ["expected", "waited", "wanted", "wondered"],
             ["challenge", "difficult", "hard", "strong"],
             ["plan", "think", "decide", "wonder"],
             ["relax", "calm", "quiet", "slow"]],
            [0, 0, 0, 0, 0, 0]),
    "rp6": ("Hi Emma,\n\nThank you (1) ___ inviting me to your running club. I've never run (2) ___ other people before, so I'm a bit nervous! "
            "I've been running on my own (3) ___ last summer, but only for twenty minutes at a time. Is that enough? "
            "If the others are faster (4) ___ me, I'll stay at the back. By the way, (5) ___ should I bring? I don't have any special clothes. "
            "I'm looking forward (6) ___ meeting everybody on Sunday.\n\nRafa",
            [["for"], ["with"], ["since"], ["than"], ["what"], ["to"]]),
    "lp1": [
        ([("Bia", "Does the concert start at eight thirty?"), ("Emma", "No, the doors open at eight thirty. The band starts playing at nine.")],
         "What time does the concert start?", 1,
         [(F.clock(8, 30), "Relógio marcando 8h30."), (F.clock(9, 0), "Relógio marcando 9h."), (F.clock(8, 0), "Relógio marcando 8h.")]),
        ([("Linda", "How are you getting to the airport tomorrow, Rafa? Is Sam driving you?"),
          ("Rafa", "He offered, but he has to work. I thought about a taxi, but it's too expensive. The train is fine.")],
         "How is Rafa going to get to the airport?", 0,
         [(F.transport("train"), "Um trem."), (F.transport("taxi"), "Um táxi."), (F.transport("bus"), "Um ônibus.")]),
        ([("Emma", "What's the weather going to be like for the race on Sunday?"),
          ("Tom", "They said it would snow, but now they say it'll just rain. That's better than sunny and hot!")],
         "What will the weather be like on Sunday?", 2,
         [(F.weather("sun"), "Sol, sem nuvens."), (F.weather("snow"), "Nuvem com neve."), (F.weather("rain"), "Nuvem com chuva.")]),
        ([("Emma", "I think I left something at the gym. I have my phone, so that's not it."),
          ("Sam", "Your keys? Your wallet?"), ("Emma", "My keys are here. Oh no, it's my wallet!")],
         "What did Emma leave at the gym?", 1,
         [(F.thing("keys"), "Um chaveiro com chaves."), (F.thing("wallet"), "Uma carteira."), (F.thing("phone"), "Um celular.")]),
        ([("Bia", "That's a nice coat. Was it expensive?"),
          ("Linda", "It was ninety dollars, but I paid sixty because of a discount. The same coat in red was seventy.")],
         "How much did Linda pay for the coat?", 0,
         [(F.tag("$60"), "Etiqueta de preço: 60 dólares."), (F.tag("$90"), "Etiqueta de preço: 90 dólares."), (F.tag("$70"), "Etiqueta de preço: 70 dólares.")]),
        ([("Tom", "Bia, the meeting with the designers was on Tuesday, wasn't it?"),
          ("Bia", "It was, but they moved it. It's not on Wednesday either. It's on Friday now.")],
         "When is the meeting now?", 2,
         [(F.calendar("TUE"), "Calendário: terça-feira (TUE)."), (F.calendar("WED"), "Calendário: quarta-feira (WED)."), (F.calendar("FRI"), "Calendário: sexta-feira (FRI).")]),
        ([("Sam", "What are you and the kids doing this weekend, Tom?"),
          ("Tom", "We wanted to go camping, but it's too cold. Ben wanted to go bowling, but Lily won. We're going swimming.")],
         "What are Tom and his kids going to do?", 1,
         [(F.activity("bowling"), "Boliche: uma bola e três pinos."), (F.activity("swimming"), "Uma pessoa nadando."), (F.activity("camping"), "Uma barraca de acampamento.")]),
    ],
    "lp2": [
        ([("Rafa", "How was the new restaurant?"), ("Bia", "The food was delicious, but we waited almost an hour for a table. I don't think I'll go back on a Saturday.")],
         "What did Bia think of the restaurant?", ["The food was good, but the wait was too long.", "The food wasn't as good as she expected.", "It was too expensive for a Saturday."]),
        ([("Emma", "Did you finish the report, Tom?"), ("Tom", "Almost. I just need to check the numbers again. I'd rather do it carefully than send it with mistakes.")],
         "Why hasn't Tom sent the report yet?", ["He wants to check it carefully.", "He's waiting for Emma's numbers.", "He forgot about it."]),
        ([("Linda", "Are you enjoying your new job, Sam?"), ("Sam", "Most of it. My boss is great, and I like the customers. The only thing I don't like is working on Sundays.")],
         "What doesn't Sam like about his job?", ["Working on Sundays.", "His boss.", "The customers."]),
        ([("Bia", "Should we take the train or the bus to the museum?"), ("Emma", "The bus is cheaper, but the train is faster, and we're already late. Let's take the train.")],
         "Why does Emma want to take the train?", ["Because it's faster.", "Because it's cheaper.", "Because the bus is full."]),
        ([("Rafa", "I'm thinking of learning the guitar. What do you think?"), ("Linda", "Go for it! But don't buy an expensive guitar yet. Borrow one first and see if you like it.")],
         "What does Linda tell Rafa to do?", ["Borrow a guitar first.", "Buy a good guitar right away.", "Practice every day before buying a guitar."]),
        ([("Tom", "You look happy today, Emma."), ("Emma", "I am! I finally finished my first article for the magazine, and the editor loved it.")],
         "Why is Emma happy?", ["The editor liked her article.", "She got a new job at a magazine.", "She finished a race."]),
    ],
    "lp3": ([("Emma", "Hi, everybody, and thanks for coming. Here's the plan for our volunteer day at the community garden."),
             ("Emma", "We'll meet next to the big tree in the garden at nine o'clock on Saturday."),
             ("Emma", "Please bring gloves, because we'll work with plants all morning."),
             ("Emma", "The main job is to build a new fence around the vegetables."),
             ("Emma", "At twelve, we'll have lunch together. Sam's family is bringing tacos for everybody."),
             ("Emma", "In the afternoon, a teacher from the university will show us how to make soil from food waste."),
             ("Emma", "If it rains, we'll meet in the library instead and plan next year's garden.")], [
        ("Meeting place: next to the big [[1]]", ["tree"]),
        ("Bring: [[1]]", ["gloves"]),
        ("Main job: build a new [[1]]", ["fence"]),
        ("Lunch: [[1]] from Sam's family", ["tacos"]),
        ("Afternoon: learn to make soil from food [[1]]", ["waste"]),
        ("If it rains: meet in the [[1]]", ["library"]),
    ]),
    "lp4": ([("Linda", "Today I'm talking to Sam Rivera. He runs a food truck with his family. Sam, how did it all start?"),
             ("Sam", "My parents have had a restaurant for years, but they always wanted to sell to more people. A food truck was cheaper than a second restaurant, so we tried it."),
             ("Linda", "Was it difficult at first?"),
             ("Sam", "Very. In the first month, the truck broke down twice, and we lost a lot of money. My father wanted to give up, but my mother said we should wait one more month."),
             ("Linda", "And what changed?"),
             ("Sam", "A food blogger wrote about our tacos, and suddenly there was a line every day. Since then, we've been busy all the time."),
             ("Linda", "What's the hardest part of the job now?"),
             ("Sam", "The weather. In winter, fewer people want to stand outside and eat. So from December to February, we only open on weekends."),
             ("Linda", "And what's next for the Riveras?"),
             ("Sam", "We'd love to have a second truck. If everything goes well, we'll buy one next year. But my mother says we need to save more money first.")], [
        ("Why did the Riveras start a food truck?", ["It was cheaper than opening a second restaurant.", "Their restaurant had closed.", "Sam wanted to leave the restaurant."]),
        ("What happened in the first month?", ["The truck broke down twice.", "They sold all their tacos every day.", "Sam's mother wanted to give up."]),
        ("Who wanted to give up?", ["Sam's father.", "Sam's mother.", "Sam."]),
        ("What made the business successful?", ["A blogger wrote about their tacos.", "They moved the truck downtown.", "They lowered their prices."]),
        ("What do they do in winter?", ["They only open on weekends.", "They close the truck completely.", "They sell hot soup instead of tacos."]),
        ("What does Sam's mother think about a second truck?", ["They need to save more money first.", "They should buy it this year.", "It's a bad idea."]),
    ]),
}

# ═════════════════════════════════════════ SIMULADO 2
MOCK2 = {
    "id": "b1-preliminary-2", "title": "Simulado B1 Preliminary #2 (não oficial)",
    "rp1": [
        ("TO ALL NEIGHBORS\nThe water will be turned off on Thursday from ten until two while a plumber does some work. Sorry!",
         "What does the notice say?",
         ["There will be no water for a few hours on Thursday.", "Neighbors should call a plumber.", "The building will close on Thursday."]),
        ("Rafa, I can't come to the movies tonight. My boss asked me to finish a project. Can we go on Saturday instead? Sam",
         "What does Sam want to do?",
         ["Go to the movies on a different day.", "Finish the project with Rafa.", "Meet Rafa at the office."]),
        ("TRAIN PASSENGERS\nOn weekends, trains to the airport will leave every twenty minutes instead of every ten.",
         "What does the notice say?",
         ["There will be fewer trains to the airport on weekends.", "The airport train will close on weekends.", "Weekend trains to the airport will be faster."]),
        ("Hi Bia, your new glasses are ready. You can pick them up any day this week, but the store closes early on Wednesday.",
         "What should Bia know?",
         ["She can't get her glasses late on Wednesday.", "Her glasses will be ready next week.", "The store is closed on Wednesday."]),
        ("MUSEUM CAFÉ\nPlease don't take food or drinks into the exhibition rooms. You may eat here or in the garden.",
         "What does the sign say?",
         ["You can't eat in the exhibition rooms.", "The café is only for visitors with tickets.", "You can't eat in the garden."]),
    ],
    "rp2": ("Evening courses at the city college", [
        ("Better Photos with Your Phone", "Learn to take great photos with your phone. Six weeks, Tuesday evenings. You only need your phone."),
        ("Business Spanish", "For people who already speak some Spanish and want to use it at work. Write emails and lead meetings in Spanish."),
        ("Creative Writing", "Write short stories with a few other writers. Every Thursday, with a famous writer who gives advice."),
        ("Healthy Cooking", "Make quick, healthy meals for busy evenings. All the food is included."),
        ("Website Design", "Build your own website from the first page to the last. You'll need your own laptop."),
        ("Spanish for Travelers", "Learn the Spanish you need on vacation: hotels, restaurants and directions. No experience needed."),
        ("Chicago's Famous Buildings", "Discover the stories behind the city's most famous buildings, with walking tours on Saturdays."),
        ("Yoga and Relaxation", "Slow, easy yoga to help you relax after work. Bring a towel."),
    ], [
        ("Sam wants to improve the Spanish he uses with customers at work and in business emails.", 1),
        ("Linda would like to share her stories with people and get advice from an expert.", 2),
        ("Emma wants to learn to take better pictures, but she only has her phone.", 0),
        ("Rafa works late and wants to learn to make fast meals that are good for him.", 3),
        ("Bia needs something calm and relaxing after difficult days at the office.", 7),
    ]),
    "rp3": ("My first triathlon\n\n"
            "Last August, I finished my first triathlon in Chicago: a swim in the lake, a bike ride along the lakefront and a run through the park. "
            "Two years ago, I couldn't swim more than fifty meters without stopping, so this was a big achievement for me.\n\n"
            "I had already run a marathon, so I thought the running part would be easy. I was wrong. After swimming and cycling, my legs felt heavy, "
            "and the last few miles were the hardest I've ever run. I had been most worried about the swimming, but it was actually my favorite part. "
            "The water was calm, and I felt strong.\n\n"
            "Training wasn't easy to fit into my life. I trained before work three days a week and for longer on weekends. "
            "My friends were very patient when I went to bed at nine on Saturday nights! "
            "My coach told me to rest one full day a week, and I'm happy I listened. I didn't get hurt once.\n\n"
            "Would I do it again? Absolutely. Next year, I want to finish in under three hours. My advice to anyone who wants to try: "
            "start with the part you're worst at, and don't forget to enjoy it.", [
        ("Why was the triathlon a big achievement for Emma?", ["She couldn't swim well two years ago.", "It was her first race ever.", "She had been hurt the year before.", "She trained for only a month."]),
        ("Which part of the race was the most difficult for Emma?", ["The run.", "The swim.", "The bike ride.", "The start."]),
        ("How did Emma feel during the swim?", ["Strong and relaxed.", "Worried and tired.", "Cold and slow.", "Bored."]),
        ("What did Emma's coach tell her to do?", ["Rest one day a week.", "Train every day.", "Go to bed early on weekends.", "Swim before work."]),
        ("What is Emma's advice for people who want to try a triathlon?", ["Start with the part you're worst at.", "Run a marathon first.", "Find a good coach.", "Train only on weekends."]),
    ]),
    "rp4": ("A new library for the neighborhood\n\n"
            "Last month, a new library opened in Pilsen, and it has quickly become the busiest place in the neighborhood. "
            "(1) ___ Today, more than a thousand people visit it every week.\n\n"
            "The building looks very different from an old library. It has big windows, a garden on the roof and a café on the first floor. "
            "(2) ___ Visitors can also borrow laptops and even tools.\n\n"
            "The library is very popular with families. On Saturday mornings, children can come for free fun and games. (3) ___ "
            "Parents say their kids now ask to go to the library instead of watching TV.\n\n"
            "Not everybody was happy with the plan at first. (4) ___ However, the city listened to the neighbors and changed the design, "
            "so the old trees were saved.\n\n"
            "Linda comes every day, and she loves it. (5) ___ \"We didn't have a place like this when I was young,\" she says.",
            ["A. Some people were worried that the city would cut down the trees in the park next to it.",
             "B. Of course, there are also thousands of books.",
             "C. Kids can listen to stories, paint or learn to build toy cars.",
             "D. She reads the newspaper there in the morning and meets her book club in the afternoon.",
             "E. Before it opened, the neighborhood had no library at all.",
             "F. The library is only open on weekends.",
             "G. Children are not allowed in the garden.",
             "H. The old library was much bigger."],
            [4, 1, 2, 0, 3]),
    "rp5": ("My first year in Chicago\n\n"
            "When I moved to Chicago, I didn't know anybody. The first weeks were hard, and I often felt (1) ___. My job was interesting, "
            "but I wasn't (2) ___ enough to speak in meetings. Then a colleague invited me to a party. At first I said no, but then I (3) ___ my mind and went, even though I was tired. "
            "That night, I met the people who are now my best friends. Little by little, I (4) ___ used to the cold winters and the big city. "
            "Today I wouldn't (5) ___ my life here for anything. Moving here was the best (6) ___ I've ever made.",
            [["lonely", "only", "single", "empty"],
             ["confident", "sure", "certain", "safe"],
             ["changed", "made", "took", "turned"],
             ["got", "took", "turned", "made"],
             ["change", "move", "turn", "keep"],
             ["decision", "idea", "thought", "mind"]],
            [0, 0, 0, 0, 0, 0]),
    "rp6": ("Hi Linda,\n\nI hope you're well. I'm writing (1) ___ ask you a favor. My mother is visiting Chicago next month. She has read (2) ___ book about Brooklyn "
            "that you lent me, and she loved it! Would you mind meeting her for coffee? She has (3) ___ to Chicago twice, but she has never met my friends. "
            "She doesn't speak much English, (4) ___ I can help. She's staying at a hotel (5) ___ is near your house. Let me know (6) ___ you're free next weekend.\n\nSam",
            [["to"], ["the"], ["been"], ["but", "so"], ["that", "which"], ["if"]]),
    "lp1": [
        ([("Rafa", "Is the party at seven?"), ("Bia", "It was going to be at seven, but Tom has to work late. It starts at eight fifteen now, so let's meet at eight.")],
         "What time does the party start?", 2,
         [(F.clock(7, 0), "Relógio marcando 7h."), (F.clock(8, 0), "Relógio marcando 8h."), (F.clock(8, 15), "Relógio marcando 8h15.")]),
        ([("Emma", "Which one is your cousin, Sam?"), ("Sam", "She's not the woman with long hair. She's the one with short hair and glasses.")],
         "Which person is Sam's cousin?", 0,
         [(F.person("short", True), "Pessoa de cabelo curto e óculos."), (F.person("long", False), "Pessoa de cabelo comprido, sem óculos."), (F.person("short", False), "Pessoa de cabelo curto, sem óculos.")]),
        ([("Linda", "What are you wearing to the wedding, Bia?"), ("Bia", "I wanted to wear a dress, but it's going to be cold. So I'll wear my warm sweater and my long coat on top.")],
         "What will Bia wear to keep warm on top?", 1,
         [(F.clothes("dress"), "Um vestido."), (F.clothes("coat"), "Um casaco comprido com botões."), (F.clothes("shoes"), "Um par de sapatos.")]),
        ([("Tom", "Is your dentist appointment on Monday, Emma?"), ("Emma", "It was, but the dentist is sick. They moved it to Thursday. Wednesday was full.")],
         "When is Emma's appointment now?", 2,
         [(F.calendar("MON"), "Calendário: segunda-feira (MON)."), (F.calendar("WED"), "Calendário: quarta-feira (WED)."), (F.calendar("THU"), "Calendário: quinta-feira (THU).")]),
        ([("Sam", "How much were the concert tickets?"), ("Rafa", "They were forty dollars online, but I bought them at the door for thirty-five. The good seats were fifty.")],
         "How much did Rafa pay for the tickets?", 1,
         [(F.tag("$40"), "Etiqueta de preço: 40 dólares."), (F.tag("$35"), "Etiqueta de preço: 35 dólares."), (F.tag("$50"), "Etiqueta de preço: 50 dólares.")]),
        ([("Linda", "I need to buy something for my trip. I have a backpack already."), ("Emma", "An umbrella?"), ("Linda", "It never rains there in summer. No, I need a new phone. My old one broke.")],
         "What does Linda need to buy?", 0,
         [(F.thing("phone"), "Um celular."), (F.thing2("backpack"), "Uma mochila."), (F.thing2("umbrella"), "Um guarda-chuva.")]),
        ([("Bia", "How do you get to work now, Rafa? Still by bus?"), ("Rafa", "Not anymore. I tried the train for a while, but now I ride my bike every day. It's cheaper and faster.")],
         "How does Rafa get to work now?", 2,
         [(F.transport("bus"), "Um ônibus."), (F.transport("train"), "Um trem."), (F.transport("bike"), "Uma bicicleta.")]),
    ],
    "lp2": [
        ([("Sam", "Did you like the book I lent you?"), ("Linda", "The beginning was slow, but after the first few chapters I couldn't put it down.")],
         "What did Linda think of the book?", ["It got better after a slow start.", "It was boring from start to finish.", "It was too long to finish."]),
        ([("Bia", "Are you coming to the office party?"), ("Rafa", "I'd love to, but my sister is arriving from Brazil that night. I have to pick her up at the airport.")],
         "Why can't Rafa go to the party?", ["He has to meet his sister.", "He has to work late.", "He's flying to Brazil."]),
        ([("Emma", "How's your new apartment?"), ("Tom", "It's great. It's a bit smaller than the old one, but the kids can walk to school now.")],
         "What does Tom like about the new apartment?", ["The kids can walk to school.", "It's bigger than the old one.", "It's cheaper than the old one."]),
        ([("Linda", "You look tired, Emma."), ("Emma", "I am. The neighbors had a party until three in the morning, and I couldn't sleep.")],
         "Why is Emma tired?", ["Her neighbors were noisy.", "She went to a party.", "She worked until three."]),
        ([("Rafa", "Which phone should I buy?"), ("Sam", "The cheaper one is fine. You only use it for messages and photos anyway.")],
         "What does Sam think Rafa should do?", ["Buy the cheaper phone.", "Buy the more expensive phone.", "Keep his old phone."]),
        ([("Tom", "How did the presentation go?"), ("Bia", "Better than I expected. I was nervous at the start, but the customer asked lots of questions. That was a good sign.")],
         "How does Bia feel about the presentation?", ["It went better than she expected.", "She was nervous the whole time.", "The customer wasn't interested."]),
    ],
    "lp3": ([("Tom", "OK, everyone, here's the information about our office trip next month."),
             ("Tom", "We're going to a lake house in Wisconsin, about three hours from Chicago."),
             ("Tom", "The bus will leave from the parking lot behind the office at eight in the morning."),
             ("Tom", "Please bring swimming clothes, because there's a warm pool."),
             ("Tom", "On the first evening, we'll have a barbecue by the water."),
             ("Tom", "On the second day, you can choose between a boat trip and a long walk in the forest."),
             ("Tom", "If you have any questions, send an email to Emma. She's planning everything.")], [
        ("Place: a lake house in [[1]]", ["Wisconsin"]),
        ("The bus leaves from the parking lot behind the [[1]]", ["office"]),
        ("Bring: [[1]] clothes", ["swimming"]),
        ("First evening: a [[1]] by the water", ["barbecue"]),
        ("Second day: a boat trip or a long walk in the [[1]]", ["forest"]),
        ("Questions: send an email to [[1]]", ["Emma"]),
    ]),
    "lp4": ([("Emma", "Bia, your company's new app has done really well. What does it do?"),
             ("Bia", "It helps people find volunteer work in their neighborhood. You tell it what you're good at, and it shows you places that need help."),
             ("Emma", "Where did the idea come from?"),
             ("Bia", "From my own life, actually. When I moved to Chicago, I wanted to volunteer, but I didn't know where to start. I thought an app would make it easier."),
             ("Emma", "What was the hardest part of the project?"),
             ("Bia", "Making it easy to use. Our first version had too many things on each screen, and older users didn't understand it. We changed the design three times."),
             ("Emma", "How did you feel on launch day?"),
             ("Bia", "Terrified! But by the evening, two thousand people had downloaded it, so I finally relaxed."),
             ("Emma", "What's next?"),
             ("Bia", "We're adding a feature for families, so parents and kids can volunteer together. It should be ready in the spring.")], [
        ("What does Bia's app do?", ["It helps people find volunteer work.", "It helps people find new jobs.", "It helps neighbors sell old things."]),
        ("Where did the idea for the app come from?", ["Bia's own experience.", "A customer's request.", "Bia's boss."]),
        ("What was the problem with the first version?", ["It was too hard to use.", "It was too slow.", "It was too expensive."]),
        ("How many times did they change the design?", ["Three times.", "Twice.", "Once."]),
        ("When did Bia relax on launch day?", ["In the evening.", "In the morning.", "The next day."]),
        ("What will the next feature be for?", ["Families.", "Older users.", "Companies."]),
    ]),
}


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
    passage = title + "\n\n" + "\n\n".join(f"{n}\n{t}" for n, t in texts)
    options = [f"{EIGHT[j]}. {n}" for j, (n, _) in enumerate(texts)]
    for i, (q, k) in enumerate(qs):
        mc(f"rp2-q{i + 1}", "rp2", q, options, k, passage=passage, shuffle=False)
    passage, qs = M["rp3"]
    for i, (q, opts) in enumerate(qs):
        o, k = place(opts, ROTATE[i] if ROTATE[i] < 4 else 0)
        mc(f"rp3-q{i + 1}", "rp3", q, o, k, passage=passage)
    text, sents, answers = M["rp4"]
    for i, k in enumerate(answers):
        mc(f"rp4-q{i + 1}", "rp4", f"Gap ({i + 1})", sents, k, passage=text, shuffle=False)
    text, gaps, _ = M["rp5"]
    for i, opts in enumerate(gaps):
        o, k = place(opts, (i * 3 + 1) % 4)
        ex = {"id": f"rp5-q{i + 1}", "type": "multiple_choice", "skill": "vocabulary", "prompt": PROMPTS["rp5"], "passage": text,
              "question": f"Gap ({i + 1})", "options": o, "correct": [k], "shuffle": False}
        reading.append(ex)
    text, accepts = M["rp6"]
    for i, acc in enumerate(accepts):
        t = text.replace(f"({i + 1}) ___", "[[1]]")
        reading.append({"id": f"rp6-q{i + 1}", "type": "fill_blank", "skill": "grammar", "prompt": PROMPTS["rp6"],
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
    for i, (lines, q, opts) in enumerate(M["lp2"]):
        sid = f"{mid}-lp2-{i + 1}"
        sentences.append(dialogue_sentence(sid, lines, "diálogo curto"))
        o, k = place(opts, ROTATE[i])
        ls(f"lp2-q{i + 1}", "lp2", sid, q, o, k)
    lines, notes = M["lp3"]
    sid = f"{mid}-lp3"
    sentences.append(dialogue_sentence(sid, lines, "anotações"))
    for i, (note, accept) in enumerate(notes):
        ls(f"lp3-q{i + 1}", "lp3", sid, note, accept=accept)
    lines, qs = M["lp4"]
    sid = f"{mid}-lp4"
    sentences.append(dialogue_sentence(sid, lines, "entrevista longa"))
    for i, (q, opts) in enumerate(qs):
        o, k = place(opts, ROTATE[6 + i])
        ls(f"lp4-q{i + 1}", "lp4", sid, q, o, k)

    exam = {
        "$schema": "../../_schema/exam.schema.json", "schemaVersion": 3, "id": mid, "kind": "mock", "proficiencyLevel": "B1",
        "title": M["title"], "instructions": INSTRUCTIONS, "timeLimitSec": 4500, "passPercent": 70,
        "scoring": {"scaleMax": 100, "passScore": 70},
        "sections": [
            {"id": "reading", "title": "Reading", "skill": "reading", "timeLimitSec": 2700, "weight": 50,
             "exerciseIds": [e["id"] for e in reading], "shuffle": False, "maxScore": 50, "minScore": 30},
            {"id": "listening", "title": "Listening", "skill": "listening", "timeLimitSec": 1800, "weight": 50,
             "exerciseIds": [e["id"] for e in listening], "shuffle": False, "maxScore": 50, "minScore": 30},
        ],
        "sentences": sentences, "exercises": reading + listening,
    }
    entry = {"id": mid, "title": M["title"], "file": f"exams/mock/{mid}.json", "proficiencyLevel": "B1", "timeLimitSec": 4500, "access": "free"}
    return exam, entry, files


def build_mocks(content_root):
    entries = []
    figdir_rel = "exams/mock/figures"
    figdir_abs = os.path.join(content_root, figdir_rel)
    os.makedirs(figdir_abs, exist_ok=True)
    for f in os.listdir(figdir_abs):
        if f.startswith("b1-preliminary-") and f.endswith(".svg"):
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
    with open(os.path.join(content_root, "_producao", "mock-exams-en-b1.json"), "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2); f.write("\n")
    return entries
