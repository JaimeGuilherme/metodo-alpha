"""Exame de Progressão do Nível Básico (basico-exame).

O sorteio "de toda a Série" é MATERIALIZADO (mesma decisão do japonês N5): o gerador copia as questões `quiz`
de T1–T9 já classificadas por seção, gera as questões de significado do vocabulário e junta o conteúdo próprio
(6 textos curtos de leitura + 8 diálogos longos de escuta). Ditado e tradução ficam só nos Desafios.
"""
import random, re
from alpha import MC, LS

SENTENCE_KEYS = ("id", "target", "translation", "transliteration", "literal", "tokens", "audio", "register", "highlight", "note", "tags")

# ───────────────────────── leitura: 6 textos curtos próprios (3 questões cada)
READING = [
    ("r1", "Um bilhete", "Bia's note on the fridge:\n\nRafa, I'm at the gym. There's some rice and chicken in the fridge. Please buy milk and bread. Call me at six!\nBia", [
        ("Where is Bia?", ["At the gym.", "At the supermarket.", "At home."]),
        ("What does Rafa need to buy?", ["Milk and bread.", "Rice and chicken.", "Milk and chicken."]),
        ("What time can Rafa call Bia?", ["At six.", "At seven.", "At two."]),
    ]),
    ("r2", "Um aviso", "12 Clark Street — Notice\n\nOn Tuesday, there is no water in the building from 9 a.m. to 1 p.m. Questions? Call Ms. Park: 312-555-0110. Thank you!", [
        ("What day is there no water?", ["On Tuesday.", "On Thursday.", "Every day."]),
        ("What time does the water come back?", ["At 1 p.m.", "At 9 a.m.", "At 12 p.m."]),
        ("Who can answer your questions?", ["Ms. Park.", "Mr. Wilson.", "The bank."]),
    ]),
    ("r3", "Um e-mail", "Dear Tom,\n\nI'm working at home today. I can't come to the office because there's a lot of snow, and I don't have a car. "
     "I usually go to work by bike. I can answer emails and phone calls.\n\nBest,\nEmma", [
        ("Where is Emma working today?", ["At home.", "At the office.", "At the café."]),
        ("Why can't Emma come to the office?", ["There's a lot of snow, and she doesn't have a car.", "She's on vacation.", "Her bike is at the office."]),
        ("How does Emma usually go to work?", ["By bike.", "By car.", "By train."]),
    ]),
    ("r4", "Um perfil", "Sam Rivera is twenty-two, and he's from Mexico. He works at the café on Clark Street, and he studies at night. "
     "On Sunday, he's a waiter at his family's restaurant. He can cook really well, and he plays the guitar. He goes back to Mexico every December.", [
        ("Where is Sam from?", ["Mexico.", "Chicago.", "Brazil."]),
        ("What does Sam do on Sunday?", ["He's a waiter at his family's restaurant.", "He studies at the café.", "He plays soccer in the park."]),
        ("When does Sam go back to Mexico?", ["Every December.", "Every Sunday.", "Every summer."]),
    ]),
    ("r5", "Um cardápio", "Clark Street Café\n\nCoffee: small $2.50, medium $3.00, large $3.50\nTea: $2.00\nApple juice: $3.00\nSandwiches: $6.50\nCookies: $1.75\n\nOpen every day, 7 a.m. to 9 p.m.", [
        ("How much is a large coffee?", ["$3.50.", "$2.50.", "$3.00."]),
        ("How much are two cookies?", ["$3.50.", "$1.75.", "$2.00."]),
        ("What time does the café close?", ["At 9 p.m.", "At 7 p.m.", "At 7 a.m."]),
    ]),
    ("r6", "Um horário", "Clark Street Library — Hours\n\nMonday to Thursday: 9 a.m. to 8 p.m.\nFriday and Saturday: 9 a.m. to 5 p.m.\nSunday: closed", [
        ("Is the library open on Sunday?", ["No, it isn't.", "Yes, it is.", "Yes, from 9 a.m. to 5 p.m."]),
        ("What time does the library close on Friday?", ["At 5 p.m.", "At 8 p.m.", "At 9 p.m."]),
        ("Can Rafa go to the library at 7 p.m. on Monday?", ["Yes, he can.", "No, he can't.", "No, it's closed on Monday."]),
    ]),
]

# ───────────────────────── escuta: 8 diálogos longos próprios (2 questões cada)
LISTENING = [
    ("l1", "A luz da cozinha", [
        ("Rafa", "Hi, Linda! The light in our kitchen doesn't work."), ("Linda", "Oh, no! Can I come on Tuesday?"),
        ("Rafa", "Tuesday is OK. What time?"), ("Linda", "At six. Is that OK?"), ("Rafa", "Yes. Bia is home at six. Thank you!"),
    ], [
        ("What's the problem?", ["The kitchen light doesn't work.", "There's no water in the kitchen.", "The TV doesn't work."]),
        ("When can Linda come?", ["On Tuesday at six.", "On Thursday at six.", "On Tuesday at seven."]),
    ]),
    ("l2", "O pedido da Bia", [
        ("Sam", "Good morning, Bia! What would you like?"), ("Bia", "A large coffee, please. No sugar."),
        ("Sam", "Would you like a cookie, too?"), ("Bia", "Yes, please."), ("Sam", "That's $5.25."), ("Bia", "Here you are."),
    ], [
        ("What does Bia order?", ["A large coffee and a cookie.", "A small coffee and a sandwich.", "A large tea and a cookie."]),
        ("How much is it?", ["$5.25.", "$3.50.", "$2.25."]),
    ]),
    ("l3", "A neve", [
        ("Tom", "Emma, where are you?"), ("Emma", "I'm at home, Tom. It's snowing, and it's really cold."),
        ("Tom", "Are you working today?"), ("Emma", "Yes, I am. I'm working at home. I'm writing the email to the team right now."),
    ], [
        ("What's the weather like?", ["It's snowing, and it's cold.", "It's sunny, and it's hot.", "It's raining, but it isn't cold."]),
        ("What is Emma doing right now?", ["She's writing an email.", "She's going to the office.", "She's talking to Bia."]),
    ]),
    ("l4", "Planos de fim de semana", [
        ("Rafa", "Emma, do you want to go to the zoo on Saturday?"), ("Emma", "Sorry, I can't. I go running on Saturday morning."),
        ("Rafa", "And on Sunday?"), ("Emma", "Sunday is great! Let's go at ten."), ("Rafa", "OK! Let's meet at the café."),
    ], [
        ("When do they go to the zoo?", ["On Sunday at ten.", "On Saturday at ten.", "On Sunday at two."]),
        ("What does Emma do on Saturday morning?", ["She goes running.", "She goes swimming.", "She works at the office."]),
    ]),
    ("l5", "A família da Linda", [
        ("Bia", "Linda, how often does your son visit you?"), ("Linda", "Twice a month, on Sunday. He comes with his children."),
        ("Bia", "How old are they?"), ("Linda", "Leo is ten, and Mia is seven."), ("Bia", "Do they like cookies?"), ("Linda", "Yes! They love cookies."),
    ], [
        ("How often does Linda's son visit her?", ["Twice a month.", "Once a week.", "Every Sunday."]),
        ("How old is Mia?", ["Seven.", "Ten.", "Eleven."]),
    ]),
    ("l6", "No supermercado", [
        ("Rafa", "Do we need any bread?"), ("Bia", "No, we don't. We need milk and eggs."),
        ("Rafa", "How many apples do we need?"), ("Bia", "Six. And a bottle of juice, please."), ("Rafa", "OK. How much money do you have?"), ("Bia", "Thirty dollars."),
    ], [
        ("What don't they need?", ["Bread.", "Milk.", "Eggs."]),
        ("How many apples do they need?", ["Six.", "Two.", "Sixteen."]),
    ]),
    ("l7", "Um favor do Tom", [
        ("Tom", "Hi, Bia. Are you at the office?"), ("Bia", "Yes, I am. I'm at my desk."),
        ("Tom", "Can you send the photos to Emma, please? She's at the café."), ("Bia", "Sure. I can send them now."), ("Tom", "Thanks, Bia!"),
    ], [
        ("Where is Emma?", ["At the café.", "At the office.", "At home."]),
        ("What does Tom want?", ["He wants Bia to send the photos to Emma.", "He wants a coffee.", "He wants Emma's phone number."]),
    ]),
    ("l8", "Esportes", [
        ("Sam", "Rafa, do you play soccer on Sunday?"), ("Rafa", "No, I play soccer on Saturday. On Sunday, I go swimming at the gym."),
        ("Sam", "Nice! I don't swim. I go running on Monday."), ("Rafa", "And you play the guitar, right?"), ("Sam", "Yes, I do. I play every evening."),
    ], [
        ("When does Rafa go swimming?", ["On Sunday.", "On Saturday.", "On Monday."]),
        ("What instrument does Sam play?", ["The guitar.", "The piano.", "He doesn't play an instrument."]),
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
    """Significado (termo → sentido) de todo vocábulo de T1–T9, com distratores da mesma classe e sem sinônimos."""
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
        ex = MC(f"ex-voc-{v['id'][2:]}", "vocabulary", "O que significa?", v["term"], options, 0)
        ex.pop("use", None)
        out.append(ex)
    return out


def build_exam(lessons_by_topic):
    """lessons_by_topic: lista de (topicId, [LESSON…]) só dos Tópicos de estudo T1–T9."""
    rng = random.Random(20261202)
    study = [l for _, ls in lessons_by_topic for l in ls]
    sentences, exercises, reading_ids, listening_ids = own_content()
    vocab_ids, gr_ids = [], []
    seen_sent = set()

    def need_sentence(s):
        if s["id"] not in seen_sent:
            seen_sent.add(s["id"]); sentences.append(copy_sentence(s))

    for l in study:
        by_id = lesson_sentences(l)
        prefix = l["id"].replace("basico-", "").replace("-", "")  # t3l2
        for e in l["exercises"]:
            if "quiz" not in e.get("use", ["practice", "quiz"]):
                continue
            if e["type"] == "listening" and e["mode"] != "choose_text":
                continue  # ditado e tradução ficam só nos Desafios
            ex = {k: v for k, v in e.items() if k != "use"}
            ex["id"] = f"{prefix}-{e['id']}"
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
        "schemaVersion": 3, "id": "basico-exame", "kind": "progression", "seriesId": "basico",
        "title": "Exame de Progressão — Nível Básico (A1)",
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
    entry = {"id": "basico-exame", "title": "Exame de Progressão — Nível Básico", "file": "exams/progression/basico.json",
             "timeLimitSec": 3600, "passPercent": 60, "xp": 100, "access": "free"}
    return exam, entry
