"""Exame de Progressão do Nível Intermediário (intermediario-exame).

Mesmo formato e mesma decisão do A1 e do A2 (GRADE-EN-B1.md, D7): o sorteio "de toda a Série" é MATERIALIZADO. O gerador
copia as questões `quiz` de T1–T15 já classificadas por seção, gera as questões de significado do registro B1
(sem cognatos idênticos) e junta o conteúdo próprio: 8 textos curtos de leitura (aviso da empresa, e-mail do clube do
livro, resenha do food truck, notícia da horta, anúncio de troca de idiomas, postagem de blog, reclamação e aviso do
museu) e 10 diálogos longos de escuta. Ditado e tradução ficam só nos Desafios.
"""
import random, re
from alpha import MC, LS

SENTENCE_KEYS = ("id", "target", "translation", "transliteration", "literal", "tokens", "audio", "register", "highlight", "note", "tags")

# ───────────────────────── leitura: 8 textos curtos próprios (3 questões cada)
READING = [
    ("r1", "Um aviso da empresa", "TO ALL STAFF\n\nFrom next month, everybody will be allowed to work from home on Mondays and Fridays. "
     "The office will still be open on those days, so you can come in if you prefer. However, all team meetings will take place "
     "on Wednesdays, when everybody is in the office. Please tell your manager the days you are planning to work from home.", [
        ("What is changing next month?", ["People can work from home two days a week.", "The office will close on Mondays.", "Meetings will be online."]),
        ("When will team meetings take place?", ["On Wednesdays.", "On Mondays.", "On Fridays."]),
        ("What should people tell their manager?", ["Which days they will work from home.", "Why they prefer the office.", "When they want a meeting."]),
    ]),
    ("r2", "Um e-mail do clube do livro", "Hi everyone,\n\nOur next book club meeting will be at the library, because they're "
     "painting my living room this week. We're talking about the crime story that Emma loved. If you haven't finished it yet, "
     "don't worry: just don't tell us the ending! Please bring a cake or some cookies, and I'll make coffee.\n\nLinda", [
        ("Why will the meeting be at the library?", ["Linda's living room is getting painted.", "The library is closer.", "Emma can't come."]),
        ("Who loved the crime story?", ["Emma.", "Linda.", "The library."]),
        ("What does Linda ask people to bring?", ["A cake or some cookies.", "Coffee.", "Their own book."]),
    ]),
    ("r3", "Uma resenha do food truck", "If you're downtown at lunch, look for the green truck with the name Rivera's on it. The Rivera family "
     "makes the best tacos I've had outside Mexico. The line can be long, but it moves fast, and the prices are fair. "
     "My only complaint is that there are no tables, so you have to eat standing up. Still, it's worth it!", [
        ("What does the writer think of the tacos?", ["They're the best she's had outside Mexico.", "They're too expensive.", "They're not as good as last year."]),
        ("What is the writer's only complaint?", ["There are no tables.", "The line moves slowly.", "The truck is hard to find."]),
        ("How does the writer describe the prices?", ["Fair.", "Very high.", "Free on Fridays."]),
    ]),
    ("r4", "Uma notícia da horta comunitária", "The community garden in Pilsen had its best year ever. More than forty neighbors took part, "
     "and the vegetables were given to a local food bank. The garden was started three years ago by a few volunteers. "
     "Next spring, they're hoping to build a glass room for plants, so that people can grow vegetables even in winter.", [
        ("What happened to the vegetables?", ["They were given to a food bank.", "They were sold at a market.", "The volunteers took them home."]),
        ("Who started the garden?", ["A few volunteers.", "The city.", "A local school."]),
        ("Why do they want a glass room for plants?", ["To grow vegetables in winter.", "To have meetings inside.", "To sell more vegetables."]),
    ]),
    ("r5", "Um anúncio de troca de idiomas", "LANGUAGE EXCHANGE\n\nWould you like to practice your English or Spanish with native speakers? "
     "Join our free club every Thursday evening at the city library. You'll spend half an hour speaking each language. "
     "All levels are welcome, although beginners should bring a dictionary. No need to sign up: just come along!", [
        ("How much does the club cost?", ["Nothing.", "Ten dollars a month.", "It depends on the level."]),
        ("How long do people speak each language?", ["Half an hour.", "An hour.", "All evening."]),
        ("What should beginners bring?", ["A dictionary.", "A friend.", "Their own snacks."]),
    ]),
    ("r6", "Uma postagem de blog", "Last weekend, I left my phone on the train. By the time I noticed, the train had already left the station. "
     "I was sure I would never see it again. However, when I called my number from a friend's phone, a woman answered. "
     "She had found it on her seat and was waiting for me to call. I met her the next day and gave her some flowers to say thank you.", [
        ("When did the writer notice the phone was missing?", ["After the train had left.", "Before getting on the train.", "The next day."]),
        ("How did the writer find the phone?", ["She called her own number.", "She went to the police.", "She went back to the train."]),
        ("How did the writer say thank you?", ["She gave the woman some flowers.", "She paid for lunch.", "She sent a message."]),
    ]),
    ("r7", "Um e-mail de reclamação", "To the Customer Service Team,\n\nI am writing to complain about the coffee machine I bought from your online "
     "store. It arrived two weeks late, and when I opened the box, the glass part was in pieces. I have already called your customer "
     "service twice, but nobody has called me back. I would like a full refund as soon as possible.\n\nBest regards,\nSam Rivera", [
        ("What was the problem with the coffee machine?", ["It was damaged and arrived late.", "It was the wrong color.", "It was too small."]),
        ("What has Sam already done?", ["Called customer service twice.", "Sent the machine back.", "Bought a new machine."]),
        ("What does Sam want?", ["His money back.", "A new coffee machine.", "A discount on his next order."]),
    ]),
    ("r8", "Um aviso do museu", "SCIENCE MUSEUM\n\nThe space exhibition will be closed next week, because the museum is building new rooms. "
     "Visitors with tickets for that week can change them for a different date at no extra cost. During this time, the rest of the "
     "museum will stay open every day, and children under twelve will get in free.", [
        ("Why will the exhibition be closed?", ["The museum is building new rooms.", "The staff are on vacation.", "It's moving to a different city."]),
        ("What can people with tickets for that week do?", ["Change them for a different date.", "Get a full refund.", "Visit the exhibition early."]),
        ("Who will get in free?", ["Children under twelve.", "Everybody with a ticket.", "Students from local schools."]),
    ]),
]

# ───────────────────────── escuta: 10 diálogos longos próprios (2 questões cada)
LISTENING = [
    ("l1", "Um problema no trabalho", [
        ("Tom", "Bia, have you finished the report for the customer?"),
        ("Bia", "Not yet. My computer stopped working this morning, and I had to call the help desk."),
        ("Tom", "Oh no. Did they fix it?"),
        ("Bia", "Yes, but I lost two hours. I'll send you the report before six."),
        ("Tom", "That's fine. The customer won't read it until tomorrow anyway."),
    ], [
        ("Why hasn't Bia finished the report?", ["Her computer stopped working.", "She was in a meeting.", "The customer changed the plan."]),
        ("When will Bia send the report?", ["Before six.", "Tomorrow morning.", "In two hours."]),
    ]),
    ("l2", "Escolhendo um presente", [
        ("Emma", "What should we buy Linda for her birthday? I was thinking about a book."),
        ("Sam", "She has hundreds of books. What about a new pan for her kitchen?"),
        ("Emma", "She doesn't really enjoy cooking. Oh, I know! Tickets for the jazz festival."),
        ("Sam", "Perfect. She's always talking about jazz. Let's buy two, so she can take a friend."),
    ], [
        ("What do they decide to buy Linda?", ["Tickets for a jazz festival.", "A book.", "A new pan."]),
        ("Why do they want two tickets?", ["So Linda can take a friend.", "Because they're cheaper.", "So Sam can go too."]),
    ]),
    ("l3", "Uma reclamação no restaurante", [
        ("Rafa", "Excuse me, I ordered the chicken, but this is fish."),
        ("Sam", "I'm so sorry. I'll take it back and bring you the chicken right away."),
        ("Rafa", "Thanks. And could we have some more bread, please?"),
        ("Sam", "Of course. And the dessert is free tonight, because of the mistake."),
    ], [
        ("What was the problem?", ["Rafa got fish instead of chicken.", "The food was cold.", "There was no bread."]),
        ("What does Sam offer?", ["A free dessert.", "A free drink.", "A discount on the bill."]),
    ]),
    ("l4", "Planos para as férias", [
        ("Linda", "Are you going back to Brazil for the holidays, Bia?"),
        ("Bia", "I was going to, but the flights are too expensive in December. I'm going in March instead."),
        ("Linda", "So you'll be in Chicago for New Year's Eve?"),
        ("Bia", "Yes. If it's not too cold, we might watch the fireworks by the lake."),
    ], [
        ("Why isn't Bia going to Brazil in December?", ["The flights are too expensive.", "She has to work.", "Her family is visiting her."]),
        ("When is she going to Brazil?", ["In March.", "In January.", "Next December."]),
    ]),
    ("l5", "No médico", [
        ("Emma", "My knee hurts. It started after the race last week."),
        ("Rafa", "You should see a doctor. Have you tried putting ice on it?"),
        ("Emma", "Yes, but it hasn't helped. I'm worried I won't be able to run in the spring."),
        ("Rafa", "If I were you, I'd stop running for a few weeks and go swimming instead."),
    ], [
        ("When did Emma's knee start to hurt?", ["After a race last week.", "This morning.", "Last spring."]),
        ("What does Rafa tell Emma to do?", ["Stop running and swim instead.", "Run more slowly.", "Buy new running shoes."]),
    ]),
    ("l6", "Um recado", [
        ("Sam", "Bia, Tom called while you were out. He asked if you could call him back."),
        ("Bia", "Did he say what it was about?"),
        ("Sam", "He said they had moved the meeting to Thursday, and he wanted to know if that was OK."),
        ("Bia", "Thursday's fine. I'll call him after lunch."),
    ], [
        ("What did Tom want Bia to do?", ["Call him back.", "Send him an email.", "Go to his office."]),
        ("What had changed?", ["The day of the meeting.", "The time of lunch.", "The place of the meeting."]),
    ]),
    ("l7", "Procurando apartamento", [
        ("Rafa", "I saw two apartments today. The first one was bigger, but it was really far from the train."),
        ("Linda", "And the second one?"),
        ("Rafa", "It's smaller, although it has a nice balcony. And it's only five minutes from the station."),
        ("Linda", "Then the second one sounds better. You hate long commutes!"),
    ], [
        ("What was the problem with the first apartment?", ["It was far from the train.", "It was too small.", "It had no balcony."]),
        ("What is good about the second apartment?", ["It's close to the station.", "It's bigger.", "It's cheaper."]),
    ]),
    ("l8", "Uma opinião sobre um filme", [
        ("Emma", "Did you enjoy the movie last night?"),
        ("Tom", "The actors were great, but the story was too long. I nearly fell asleep."),
        ("Emma", "Really? I thought the ending was amazing."),
        ("Tom", "So did Kate. Maybe I was just tired after work."),
    ], [
        ("What did Tom like about the movie?", ["The actors.", "The story.", "The ending."]),
        ("Why does Tom think he didn't enjoy it?", ["He was tired after work.", "He had seen it before.", "The theater was too hot."]),
    ]),
    ("l9", "Uma mudança de planos", [
        ("Bia", "Are we still meeting at the museum at ten tomorrow?"),
        ("Sam", "Actually, I have to work in the morning now. Could we meet at two instead?"),
        ("Bia", "Two is fine, but the museum closes at five, so we won't have much time."),
        ("Sam", "Then let's go on Sunday. I'm free all day."),
    ], [
        ("Why can't Sam meet in the morning?", ["He has to work.", "The museum is closed.", "He has a doctor's appointment."]),
        ("What do they decide in the end?", ["To go on Sunday.", "To meet at two.", "To meet at ten."]),
    ]),
    ("l10", "Discutindo uma ideia", [
        ("Linda", "The city wants to close our street to cars on weekends. What do you think?"),
        ("Tom", "I think it's a great idea. Kids could play outside, and it would be much quieter."),
        ("Linda", "I see your point, but where would people park?"),
        ("Tom", "There's a big parking garage near the park. Besides, most people here take the train."),
    ], [
        ("What does Tom think about the plan?", ["It's a great idea.", "It's too expensive.", "It will be noisy."]),
        ("What is Linda worried about?", ["Where people would park.", "The children's safety.", "The train schedule."]),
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
    """Significado (termo → sentido) de todo vocábulo de T1–T15, com distratores da mesma classe e sem sinônimos."""
    items = [(l["id"], v) for l in lessons for v in l["vocabulary"]]
    out = []
    for lid, v in items:
        term = re.sub(r"[^a-z ]", "", v["term"].lower()).strip()
        plain = re.sub(r"[^a-z ]", " ", v["meaning"].lower().replace("á", "a").replace("ê", "e").replace("ó", "o"))
        if term and re.search(rf"\b{re.escape(term)}\b", plain):
            continue  # cognato idêntico: a questão não mede nada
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
    """lessons_by_topic: lista de (topicId, [LESSON…]) só dos Tópicos de estudo T1–T15."""
    rng = random.Random(20261214)
    study = [l for _, ls in lessons_by_topic for l in ls]
    sentences, exercises, reading_ids, listening_ids = own_content()
    vocab_ids, gr_ids = [], []
    seen_sent = set()

    def need_sentence(s):
        if s["id"] not in seen_sent:
            seen_sent.add(s["id"]); sentences.append(copy_sentence(s))

    for l in study:
        by_id = lesson_sentences(l)
        prefix = l["id"].replace("intermediario-", "").replace("-", "")  # t3l2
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
        "schemaVersion": 3, "id": "intermediario-exame", "kind": "progression", "seriesId": "intermediario",
        "title": "Exame de Progressão — Nível Intermediário (B1)",
        "instructions": ("55 questões em 60 minutos, em 3 partes com cronômetro próprio: **Vocabulary** (20 questões, 15 min), "
                         "**Grammar & Reading** (20 questões, 25 min) e **Listening** (15 questões, 20 min).\n\n"
                         "Para ser aprovado, você precisa de **60 de 100 pontos** e do mínimo de cada parte (12, 16 e 12). "
                         "A prova não corrige a cada questão: o resultado e a revisão aparecem no final. Questão em branco vale erro. "
                         "Na escuta, leia a pergunta antes de ouvir: cada áudio toca no máximo duas vezes."),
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
    entry = {"id": "intermediario-exame", "title": "Exame de Progressão — Nível Intermediário", "file": "exams/progression/intermediario.json",
             "timeLimitSec": 3600, "passPercent": 60, "xp": 100, "access": "free"}
    return exam, entry
