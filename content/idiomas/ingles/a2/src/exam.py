"""Exame de Progressão do Nível Pré-Intermediário (pre-intermediario-exame).

Mesmo formato e mesma decisão do A1 (GRADE-EN-A2.md, D5): o sorteio "de toda a Série" é MATERIALIZADO. O gerador
copia as questões `quiz` de T1–T10 já classificadas por seção, gera as questões de significado do registro A2
(sem cognatos idênticos) e junta o conteúdo próprio: 6 textos curtos de leitura (anúncio de apartamento, aviso do
prédio, e-mail, postagem de viagem, receita, cartaz da maratona) e 8 diálogos longos de escuta. Ditado e tradução
ficam só nos Desafios.
"""
import random, re
from alpha import MC, LS

SENTENCE_KEYS = ("id", "target", "translation", "transliteration", "literal", "tokens", "audio", "register", "highlight", "note", "tags")

# ───────────────────────── leitura: 6 textos curtos próprios (3 questões cada)
READING = [
    ("r1", "Um anúncio de apartamento", "FOR RENT — Pilsen\n\nBright studio on the second floor, five minutes from the train. Modern kitchen and a new "
     "washing machine in the basement. Rent: $1,100 a month. You can move in on June 1. Call Ms. Lee: 312-555-0147.", [
        ("Where is the washing machine?", ["In the basement.", "In the kitchen.", "On the second floor."]),
        ("How much is the rent?", ["$1,100 a month.", "$1,100 a week.", "$110 a month."]),
        ("When can someone move in?", ["On June 1.", "Today.", "In January."]),
    ]),
    ("r2", "Um aviso do prédio", "12 Clark Street\n\nPlease take your bikes out of the basement before Friday. On Saturday morning, we're "
     "going to clean the basement and paint the walls. You can put your bikes back on Sunday. Questions? Call Ms. Park. Thank you!", [
        ("What do people have to do before Friday?", ["Take their bikes out of the basement.", "Clean the basement.", "Paint their walls."]),
        ("When can people put their bikes back?", ["On Sunday.", "On Saturday morning.", "On Friday."]),
        ("Who should people call with questions?", ["Ms. Park.", "Ms. Lee.", "Tom."]),
    ]),
    ("r3", "Um e-mail", "Hi team,\n\nOur meeting with the customer from New York is on Thursday at 10 a.m., not on Wednesday. Please read the "
     "project files before the meeting. Bia, could you print a copy for everyone? After the meeting, we're having lunch together at "
     "the Mexican restaurant. The company is paying!\n\nTom", [
        ("When is the meeting?", ["On Thursday.", "On Wednesday.", "On Friday."]),
        ("What does Tom want Bia to do?", ["Print the files for the team.", "Call the customer.", "Make a reservation for lunch."]),
        ("Who is paying for lunch?", ["The company.", "Tom.", "The customer."]),
    ]),
    ("r4", "Uma postagem de viagem", "Day 3 in New York! This morning, we walked across the Brooklyn Bridge. It was cold, but the view of "
     "the city was amazing. Yesterday we took the ferry, and last night we saw a musical on Broadway. Tomorrow we're flying back to "
     "Chicago. I don't want to go home!", [
        ("What did they do this morning?", ["They walked across a bridge.", "They took a ferry.", "They saw a musical."]),
        ("When did they see the musical?", ["Last night.", "This morning.", "On the first day."]),
        ("When are they going back to Chicago?", ["Tomorrow.", "Today.", "Next week."]),
    ]),
    ("r5", "Uma receita", "Sam's Mexican Rice\n\nYou need: 2 cups of rice, 1 onion, 2 tomatoes, oil and salt.\n\n1. Cook the onion in a little oil for 5 minutes.\n"
     "2. Add the rice and the tomatoes, and mix.\n"
     "3. Add 4 cups of water and a bit of salt. Cook for 20 minutes.", [
        ("How many tomatoes do you need?", ["Two.", "One.", "Four."]),
        ("What do you cook first?", ["The onion.", "The rice.", "The tomatoes."]),
        ("How much water do you add?", ["Four cups.", "Two cups.", "Five cups."]),
    ]),
    ("r6", "Um cartaz da maratona", "CHICAGO MARATHON\nSunday, October 10\n\nStart: 7:30 a.m. in Grant Park\nSome streets downtown will be "
     "closed from 5 a.m. to 4 p.m. Please take the train.\nThere's water for every runner every 2 miles.", [
        ("Where does the marathon start?", ["In Grant Park.", "In Pilsen.", "At the lake."]),
        ("What should people do on that day?", ["Take the train.", "Drive downtown early.", "Bring water for every runner."]),
        ("When do the streets open again?", ["At 4 p.m.", "At 5 a.m.", "At 7:30 a.m."]),
    ]),
]

# ───────────────────────── escuta: 8 diálogos longos próprios (2 questões cada)
LISTENING = [
    ("l1", "No médico", [
        ("Bia", "Rafa, what did the doctor say?"), ("Rafa", "It isn't the flu. I have a bad cold."),
        ("Bia", "Do you have to stay home?"), ("Rafa", "Yes, for two days. And I should drink a lot of water."),
        ("Bia", "Should I bring you some soup?"), ("Rafa", "Yes, please! Chicken soup, if you can."),
    ], [
        ("What's the matter with Rafa?", ["He has a bad cold.", "He has the flu.", "He has a headache."]),
        ("What is Bia going to bring Rafa?", ["Some soup.", "Some water.", "Some medicine."]),
    ]),
    ("l2", "No aeroporto", [
        ("Emma", "Tom, our flight is late."), ("Tom", "Oh no! How late?"),
        ("Emma", "Two hours. Now it leaves at eleven forty."), ("Tom", "OK. Let's get something to eat. There's a café near our gate."),
    ], [
        ("What time does the flight leave now?", ["At 11:40.", "At 9:40.", "At 10:40."]),
        ("What are they going to do now?", ["Eat something.", "Go back home.", "Go to a different gate."]),
    ]),
    ("l3", "Na recepção do hotel", [
        ("Bia", "Good evening. I'd like a double room for two nights, please."),
        ("Sam", "I'm sorry, we only have a single room tonight. Tomorrow we'll have a double room."),
        ("Bia", "OK. I'll take the single room tonight."), ("Sam", "Great. Can you fill in this form, please?"),
    ], [
        ("What room is Bia going to have tonight?", ["A single room.", "A double room.", "No room."]),
        ("What does Sam ask Bia to do?", ["Fill in a form.", "Come back tomorrow.", "Pay for two nights now."]),
    ]),
    ("l4", "Um convite", [
        ("Linda", "Emma, why don't we go to the jazz club on Friday?"),
        ("Emma", "I'd love to, but I'm working late on Friday. How about Saturday?"),
        ("Linda", "Saturday is great. The music starts at nine."), ("Emma", "Perfect! Let's have dinner first."),
    ], [
        ("When are they going to the jazz club?", ["On Saturday.", "On Friday.", "On Sunday."]),
        ("Why can't Emma go on Friday?", ["She's working late.", "She has dinner with Tom.", "She doesn't like jazz."]),
    ]),
    ("l5", "Dois apartamentos", [
        ("Sam", "So, what studio do you like more?"),
        ("Rafa", "The studio on Main Street is bigger, but the one in Pilsen is cheaper and quieter."),
        ("Sam", "And the Pilsen studio is near my family's restaurant!"), ("Rafa", "Then I'll choose Pilsen!"),
    ], [
        ("What's good about the studio on Main Street?", ["It's bigger.", "It's cheaper.", "It's quieter."]),
        ("What does Rafa decide?", ["To choose the studio in Pilsen.", "To choose the studio on Main Street.", "To stay with Bia."]),
    ]),
    ("l6", "Desculpas", [
        ("Bia", "I'm so sorry I'm late, Tom. The train stopped for twenty minutes."),
        ("Tom", "That's OK. We haven't started yet. The customer is late, too."),
        ("Bia", "Good! Can I get a coffee first?"), ("Tom", "Sure, but be quick!"),
    ], [
        ("Why is Bia late?", ["Her train stopped.", "She got up late.", "She went to the wrong office."]),
        ("Has the meeting started?", ["No, not yet.", "Yes, at nine.", "Yes, twenty minutes ago."]),
    ]),
    ("l7", "Planos para o fim de semana", [
        ("Rafa", "What are you doing on Saturday, Emma?"),
        ("Emma", "If it's sunny, I'll ride my bike to the lake. If it rains, I'll stay home and read."),
        ("Rafa", "The weather forecast says it's going to rain."), ("Emma", "Then I'll call you, and we can go to the movies!"),
    ], [
        ("What will Emma do if it's sunny?", ["Ride her bike to the lake.", "Stay home and read.", "Go to the movies."]),
        ("What does the weather forecast say?", ["It's going to rain.", "It's going to be sunny.", "It's going to snow."]),
    ]),
    ("l8", "Experiências", [
        ("Linda", "Sam, have you ever been on a ship?"), ("Sam", "No, never. But I've been on a boat on the lake. Have you?"),
        ("Linda", "Yes, twice. The food was wonderful, but I was sick on the second day!"), ("Sam", "Oh no! I think I'll stay on the boat."),
    ], [
        ("Has Sam ever been on a ship?", ["No, never.", "Yes, once.", "Yes, twice."]),
        ("What happened to Linda on a ship?", ["She was sick.", "She lost her bag.", "She didn't like the food."]),
    ]),
]


def tts_of(lines):
    return " ".join(txt for _, txt in lines)


def own_content():
    sentences, reading_ids, listening_ids, exercises = [], [], [], []
    for rid, _title, passage, qs in READING:
        for i, (q, opts) in enumerate(qs):
            ex = MC(f"ex-{rid}-q{i + 1}", "reading", "Leia o texto e responda.", q, opts, 0, passage=passage)
            ex.pop("use", None)
            exercises.append(ex); reading_ids.append(ex["id"])
    for lid, title, lines, qs in LISTENING:
        sid = f"ex-{lid}"
        target = "\n".join(f"{who}: {txt}" for who, txt in lines)
        sentences.append({"id": sid, "target": target, "translation": f"Diálogo: {title.lower()}.", "audio": {"ttsText": tts_of(lines)}})
        for i, (q, opts) in enumerate(qs):
            ex = LS(f"ex-{lid}-q{i + 1}", "Ouça o diálogo e responda.", sid, "choose_text", opts, 0, question=q)
            ex["maxPlays"] = 2
            ex.pop("use", None)
            exercises.append(ex); listening_ids.append(ex["id"])
    return sentences, exercises, reading_ids, listening_ids


def lesson_sentences(lesson):
    out = {s["id"]: s for s in lesson["sentences"]}
    for sit in lesson["situations"]:
        for l in sit["lines"]:
            out[l["id"]] = l
    return out


def copy_sentence(s):
    return {k: s[k] for k in SENTENCE_KEYS if k in s}


CONTENT_WORDS = re.compile(r"[a-záéíóúâêôãõç]{4,}")


def core_words(meaning):
    return set(CONTENT_WORDS.findall(meaning.lower()))


def vocab_questions(lessons, rng):
    """Significado (termo → sentido) de todo vocábulo de T1–T10, com distratores da mesma classe e sem sinônimos."""
    items = [(l["id"], v) for l in lessons for v in l["vocabulary"]]
    out = []
    for lid, v in items:
        term = re.sub(r"[^a-z ]", "", v["term"].lower()).strip()
        plain = re.sub(r"[^a-z ]", " ", v["meaning"].lower().replace("á", "a").replace("ê", "e").replace("ó", "o"))
        if term and re.search(rf"\b{re.escape(term)}\b", plain):
            continue  # cognato idêntico (barista, hotel, piano): a questão não mede nada
        pos = v["pos"].split(" (")[0].split(" /")[0]
        mine = core_words(v["meaning"])
        pool = [w for _, w in items if w["id"] != v["id"] and w["pos"].split(" (")[0].split(" /")[0] == pos
                and not (core_words(w["meaning"]) & mine) and w["meaning"] != v["meaning"]]
        if len(pool) < 2:
            pool = [w for _, w in items if w["id"] != v["id"] and not (core_words(w["meaning"]) & mine)]
        dis = rng.sample(pool, 2)
        options = [v["meaning"], dis[0]["meaning"], dis[1]["meaning"]]
        if len(set(options)) < 3:
            continue
        ex = MC(f"ex-voc-{v['id'].split('-', 1)[1]}", "vocabulary", "O que significa?", v["term"], options, 0)
        ex.pop("use", None)
        out.append(ex)
    return out


def build_exam(lessons_by_topic):
    """lessons_by_topic: lista de (topicId, [LESSON…]) só dos Tópicos de estudo T1–T10."""
    rng = random.Random(20261208)
    study = [l for _, ls in lessons_by_topic for l in ls]
    sentences, exercises, reading_ids, listening_ids = own_content()
    vocab_ids, gr_ids = [], []
    seen_sent = set()

    def need_sentence(s):
        if s["id"] not in seen_sent:
            seen_sent.add(s["id"]); sentences.append(copy_sentence(s))

    for l in study:
        by_id = lesson_sentences(l)
        prefix = l["id"].replace("pre-intermediario-", "").replace("-", "")  # t3l2
        for e in l["exercises"]:
            if "quiz" not in e.get("use", ["practice", "quiz"]):
                continue
            if e["type"] == "listening" and e["mode"] != "choose_text":
                continue  # ditado e tradução ficam só nos Desafios
            ex = {k: v for k, v in e.items() if k != "use"}
            ex["id"] = f"{prefix}-{e['id']}"
            if ex["type"] == "listening":
                ex["maxPlays"] = 2
            if ex.get("sentenceId"):
                need_sentence(by_id[ex["sentenceId"]])
            exercises.append(ex)
            if e["type"] == "listening":
                listening_ids.append(ex["id"])
            elif e["skill"] == "vocabulary":
                vocab_ids.append(ex["id"])
            else:
                gr_ids.append(ex["id"])
    voc = vocab_questions(study, rng)
    exercises += voc
    vocab_ids += [e["id"] for e in voc]
    gr_ids += reading_ids

    exam = {
        "$schema": "../../_schema/exam.schema.json",
        "schemaVersion": 3, "id": "pre-intermediario-exame", "kind": "progression", "seriesId": "pre-intermediario",
        "title": "Exame de Progressão — Nível Pré-Intermediário (A2)",
        "instructions": ("55 questões em 60 minutos, em 3 partes com cronômetro próprio: **Vocabulary** (20 questões, 15 min), "
                         "**Grammar & Reading** (20 questões, 25 min) e **Listening** (15 questões, 20 min).\n\n"
                         "Para ser aprovado, você precisa de **60 de 100 pontos** e do mínimo de cada parte (12, 16 e 12). "
                         "A prova não corrige a cada questão: o resultado e a revisão aparecem no final. Questão em branco vale erro. "
                         "Na escuta, leia a pergunta antes de ouvir."),
        "timeLimitSec": 3600, "passPercent": 60,
        "scoring": {"scaleMax": 100, "passScore": 60},
        "sections": [
            {"id": "vocabulary", "title": "Vocabulary", "skill": "vocabulary", "timeLimitSec": 900, "weight": 30,
             "exerciseIds": vocab_ids, "draw": 20, "shuffle": True, "maxScore": 30, "minScore": 12},
            {"id": "grammar-reading", "title": "Grammar & Reading", "skill": "grammar", "timeLimitSec": 1500, "weight": 40,
             "exerciseIds": gr_ids, "draw": 20, "shuffle": True, "maxScore": 40, "minScore": 16},
            {"id": "listening", "title": "Listening", "skill": "listening", "timeLimitSec": 1200, "weight": 30,
             "exerciseIds": listening_ids, "draw": 15, "shuffle": True, "maxScore": 30, "minScore": 12},
        ],
        "sentences": sentences,
        "exercises": exercises,
    }
    entry = {"id": "pre-intermediario-exame", "title": "Exame de Progressão — Nível Pré-Intermediário", "file": "exams/progression/pre-intermediario.json",
             "timeLimitSec": 3600, "passPercent": 60, "xp": 100, "access": "free"}
    return exam, entry
