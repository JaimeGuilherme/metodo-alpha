"""Gera content/en do Nível Intermediário (B1): lições, entrada da Série no manifesto, trilha,
registro global do vocabulário e léxico por lição (lista branca do validador).
O A1 e o A2 são lidos só para tirar cartões repetidos (nunca são alterados).

    python src/build.py
"""
import glob, importlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PREV_LESSONS = [
    os.path.join(ROOT, "..", "a1", "content", "en", "lessons", "basico"),
    os.path.join(ROOT, "..", "a2", "content", "en", "lessons", "pre-intermediario"),
]
sys.path.insert(0, HERE)

SERIES_ID = "intermediario"
LESSON_MODULES = {
    "intermediario-t00": ["t00_l1"],
    "intermediario-t1": ["t1_l1", "t1_l2", "t1_l3", "t1_l4", "t1_l5", "t1_l6"],
    "intermediario-t2": ["t2_l1", "t2_l2", "t2_l3", "t2_l4", "t2_l5", "t2_l6"],
    "intermediario-t3": ["t3_l1", "t3_l2", "t3_l3", "t3_l4", "t3_l5", "t3_l6"],
    "intermediario-t4": ["t4_l1", "t4_l2", "t4_l3", "t4_l4", "t4_l5", "t4_l6"],
    "intermediario-t5": ["t5_l1", "t5_l2", "t5_l3", "t5_l4", "t5_l5", "t5_l6"],
    "intermediario-t6": ["t6_l1", "t6_l2", "t6_l3", "t6_l4", "t6_l5", "t6_l6"],
    "intermediario-t7": ["t7_l1", "t7_l2", "t7_l3", "t7_l4", "t7_l5", "t7_l6"],
    "intermediario-t8": ["t8_l1", "t8_l2", "t8_l3", "t8_l4", "t8_l5", "t8_l6"],
    "intermediario-t9": ["t9_l1", "t9_l2", "t9_l3", "t9_l4", "t9_l5", "t9_l6"],
    "intermediario-t10": ["t10_l1", "t10_l2", "t10_l3", "t10_l4", "t10_l5", "t10_l6"],
    "intermediario-t11": ["t11_l1", "t11_l2", "t11_l3", "t11_l4", "t11_l5", "t11_l6"],
    "intermediario-t12": ["t12_l1", "t12_l2", "t12_l3", "t12_l4", "t12_l5", "t12_l6"],
    "intermediario-t13": ["t13_l1", "t13_l2", "t13_l3", "t13_l4", "t13_l5", "t13_l6"],
    "intermediario-t14": ["t14_l1", "t14_l2", "t14_l3", "t14_l4", "t14_l5", "t14_l6"],
    "intermediario-t15": ["t15_l1", "t15_l2", "t15_l3", "t15_l4", "t15_l5", "t15_l6"],
    "intermediario-t16": ["t16_l1"],
}

# Tópicos do Nível (GRADE-EN-B1.md). Os que ainda não têm lições ficam "Em breve" (lessons: []).
TOPICS = [
    ("t00", "orientation", "Comece por Aqui", "Do A2 ao B1: o que muda, ritmo diário, Pomodoro, Anki e provas."),
    ("t1", "study", "Hábitos de Ontem e de Hoje", "Used to, present perfect continuous, still e anymore: hábitos e mudanças."),
    ("t2", "study", "Histórias que Marcaram", "Past perfect, os tempos narrativos e os conectores de história."),
    ("t3", "study", "Carreira e Desafios", "Be able to, manage to, querer que alguém faça, perguntas indiretas e o e-mail formal."),
    ("t4", "study", "Pessoas, Coisas e Lugares", "Orações relativas com who, which, that, where, whose e when."),
    ("t5", "study", "Como Funciona?", "A voz passiva no presente, no passado e com modais."),
    ("t6", "study", "E Se…?", "O 2º condicional, If I were you, unless e pedidos com would."),
    ("t7", "study", "Ela Disse Que…", "O discurso indireto: afirmações, perguntas, ordens e recados."),
    ("t8", "study", "Corpo e Mente", "Dedução com must e can't, conselhos, pronomes reflexivos e quantificadores."),
    ("t9", "study", "Consumo e Serviços", "Reclamações, phrasal verbs separáveis, question tags e have something done."),
    ("t10", "study", "Arte, Cinema e Música", "Resenhas, preferências, so e such, too e enough e o artigo."),
    ("t11", "study", "Tecnologia e Vida Digital", "Verbo + to ou -ing, preposição + -ing e formação de palavras."),
    ("t12", "study", "Meio Ambiente e Futuro", "Os futuros, a passiva com will e as orações de tempo."),
    ("t13", "study", "Viagem ao México", "Revisão dos tempos em viagem: planos, problemas, tradições e o diário."),
    ("t14", "study", "Opiniões e Debates", "Dar opinião, although e however, So do I e neither… nor."),
    ("t15", "study", "Um Ano Decisivo", "Os tempos do B1 juntos, modelos de escrita e estratégias de fala."),
    ("t16", "orientation", "Reta Final B1", "Marcos do B1, estratégia para o Exame e os Simulados, escrita e fala."),
]
CHALLENGE = {"questionCount": 20, "passPercent": 70, "timeLimitSec": 900, "xp": 50}

# Base do item no registro (padrão: "B1", conferido no English Vocabulary Profile na produção).
BASIS = {"v3-change": "A1", "v3-building": "A1"}

# Nomes próprios do B1 (pessoas, lugares, datas), aceitos em qualquer lição.
PROPER = [
    "Kate", "Carmen", "Daniel", "Grace", "Leo", "Mia", "Ben", "Lily", "Helena", "Paulo", "Carol", "Davi", "Marcos",
    "Brooklyn", "Manhattan", "Coney", "Island", "Chicago", "Belo", "Horizonte", "Rivera", "Rivera's", "Park", "Clark", "Wilson",
    "Martins", "Costa", "Lincoln", "Pilsen", "Lakefront", "Running", "Club", "Michigan", "Grant", "New", "Year", "Year's", "Eve",
    "Mexico", "Guadalajara", "Wrigley", "Field", "Cubs", "Bears", "Bulls", "Christmas", "Halloween", "Thanksgiving",
    "Ireland", "Irish", "Patrick's", "St", "Reed", "Rossi", "Maria", "Joe", "Miami", "Ruiz", "Willis", "Orlando", "Eighteenth", "Minas", "Gerais", "Wisconsin", "Alexander", "Graham", "Bell", "California", "Architecture", "Walk", "Powerball", "Mega", "Millions", "Mark", "Lopez", "Symphony", "Center", "Green", "Mill", "Uptown", "France", "French", "Grant", "Park", "Souza", "Rivera", "Florida", "Denver", "Texas", "Illinois", "Dallas", "Tlaquepaque", "Chapala",
]


def norm(t):
    return re.sub(r"\s+", " ", re.sub(r"[.,!?;:…\"]", "", t.lower().replace("’", "'"))).strip()


def previous_cards():
    """Textos que já viraram cartão no A1 e no A2: não viram cartão de novo no B1."""
    seen = set()
    for base in PREV_LESSONS:
        for f in glob.glob(os.path.join(base, "*", "*.json")):
            l = json.load(open(f, encoding="utf-8"))
            by_id = {s["id"]: s for s in l["sentences"]}
            for sit in l["situations"]:
                by_id.update({x["id"]: x for x in sit["lines"]})
            for sid in l["flashcards"]["auto"].get("sentences", []):
                seen.add(norm(by_id[sid]["target"]))
    return seen


def dedupe_cards(lesson, seen):
    """Lista explícita do Anki sem repetir texto no Nível nem do A1/A2: a primeira ocorrência vira cartão."""
    by_id = {s["id"]: s for s in lesson["sentences"]}
    for sit in lesson["situations"]:
        by_id.update({l["id"]: l for l in sit["lines"]})
    out = []
    for sid in lesson["flashcards"]["auto"]["sentences"]:
        key = norm(by_id[sid]["target"])
        if key not in seen:
            seen.add(key)
            out.append(sid)
    lesson["flashcards"]["auto"]["sentences"] = out


def check_sources():
    """Trava: nenhuma fonte pode conter restos de rascunho ("if False")."""
    bad = [f for f in os.listdir(HERE) if f.endswith(".py") and f != "build.py"
           and "if False" in open(os.path.join(HERE, f), encoding="utf-8").read()]
    if bad:
        sys.exit(f"erro: resto de rascunho (if False) em {', '.join(sorted(bad))}")


def main():
    check_sources()
    out_dir = os.path.join(ROOT, "content", "en")
    topics, registry, seen = [], [], previous_cards()
    lexicon = {"proper": PROPER, "lessons": {}}
    lessons = {}
    for order, (tnum, kind, title, summary) in enumerate(TOPICS):
        tid = f"{SERIES_ID}-{tnum}"
        entries = []
        for mod_name in LESSON_MODULES.get(tid, []):
            mod = importlib.import_module(mod_name)
            lesson = mod.LESSON
            lessons[lesson["id"]] = lesson
            lexicon["lessons"][lesson["id"]] = list(getattr(mod, "LEX", []))
            if lesson["vocabulary"]:
                dedupe_cards(lesson, seen)
            lnum = lesson["id"].rsplit("-", 1)[1]
            rel = f"lessons/{SERIES_ID}/{tnum}/{lnum}.json"
            path = os.path.join(out_dir, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"$schema": "../../../../_schema/lesson.schema.json", **lesson}, f, ensure_ascii=False, indent=2)
                f.write("\n")
            entry = {"id": lesson["id"], "title": lesson["title"], "file": rel,
                     "estimatedMinutes": lesson["estimatedMinutes"], "xp": lesson["xp"], "access": "free"}
            if lesson["vocabulary"]:
                entry["newItems"] = len(lesson["vocabulary"])
            entries.append(entry)
            for v in lesson["vocabulary"]:
                registry.append({"id": v["id"], "term": v["term"], "pos": v.get("pos"), "lesson": lesson["id"],
                                 "ipa": v["transliteration"], "cefr": "B1", "basis": BASIS.get(v["id"], "B1"),
                                 "phrasalVerb": v.get("pos") == "phrasal verb"})
        topic = {"id": tid, "order": order, "title": title, "summary": summary, "lessons": entries}
        if kind == "orientation":
            topic = {"id": tid, "kind": "orientation", **{k: topic[k] for k in ("order", "title", "summary", "lessons")}}
        else:
            topic["challenge"] = CHALLENGE
        topics.append(topic)

    series = {
        "id": SERIES_ID, "order": 3, "title": "Intermediário", "subtitle": "Do A2 ao B1",
        "description": "Inglês do A2 ao B1: hábitos do passado, histórias, trabalho, relativas, passiva, hipóteses, discurso indireto e opiniões.",
        "proficiencyLevel": "B1", "topics": topics,
    }
    # Exame de Progressão (materializado de T1–T15 + conteúdo próprio) e os 2 Simulados B1 Preliminary, quando os 15 Tópicos estiverem completos.
    study = [(t["id"], [lessons[e["id"]] for e in t["lessons"]]) for t in topics if t.get("kind", "study") == "study" and t["lessons"]]
    if len(study) == 15 and len(study[-1][1]) == 6:
        from exam import build_exam
        from mocks import build_mocks
        exam, entry = build_exam(study)
        epath = os.path.join(out_dir, entry["file"])
        os.makedirs(os.path.dirname(epath), exist_ok=True)
        with open(epath, "w", encoding="utf-8") as f:
            json.dump(exam, f, ensure_ascii=False, indent=2)
            f.write("\n")
        series["exam"] = entry
        os.makedirs(os.path.join(out_dir, "exams", "mock"), exist_ok=True)
        os.makedirs(os.path.join(out_dir, "_producao"), exist_ok=True)
        build_mocks(out_dir)
        sec = ", ".join(f"{s['title']} {len(s['exerciseIds'])}" for s in exam["sections"])
        print(f"exame: {len(exam['exercises'])} questões no banco ({sec})")
    pv = [e["id"] for t in topics for e in t["lessons"]
          if any(v.get("pos") == "phrasal verb" for v in lessons[e["id"]]["vocabulary"])]
    tracks = [{"id": "phrasal-verbs", "title": "Phrasal Verbs", "icon": "layers", "lessonIds": pv}] if pv else []
    prod = os.path.join(out_dir, "_producao")
    os.makedirs(prod, exist_ok=True)
    for name, data in [("series-intermediario.json", series), ("tracks-en-b1.json", tracks),
                       ("registro-b1.json", registry), ("lexico-b1.json", lexicon)]:
        with open(os.path.join(prod, name), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.write("\n")
    print(f"ok: {sum(len(t['lessons']) for t in topics)} lições, {len(registry)} vocábulos no registro, "
          f"{sum(len(e) for e in lexicon['lessons'].values())} formas declaradas no léxico")


if __name__ == "__main__":
    main()
