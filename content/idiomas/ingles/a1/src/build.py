"""Gera content/en (lições + entrada da Série no manifesto + registro global do vocabulário)."""
import importlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LESSON_MODULES = {
    "basico-t00": ["t00_l1"],
    "basico-t1": ["t1_l1", "t1_l2", "t1_l3", "t1_l4", "t1_l5"],
    "basico-t2": ["t2_l1", "t2_l2", "t2_l3", "t2_l4", "t2_l5", "t2_l6"],
    "basico-t3": ["t3_l1", "t3_l2", "t3_l3", "t3_l4", "t3_l5"],
    "basico-t4": ["t4_l1", "t4_l2", "t4_l3", "t4_l4", "t4_l5", "t4_l6", "t4_l7"],
    "basico-t5": ["t5_l1", "t5_l2", "t5_l3", "t5_l4", "t5_l5"],
    "basico-t6": ["t6_l1", "t6_l2", "t6_l3", "t6_l4", "t6_l5"],
    "basico-t7": ["t7_l1", "t7_l2", "t7_l3", "t7_l4", "t7_l5"],
    "basico-t8": ["t8_l1", "t8_l2", "t8_l3", "t8_l4"],
    "basico-t9": ["t9_l1", "t9_l2", "t9_l3", "t9_l4", "t9_l5"],
    "basico-t10": ["t10_l1"],
}

# Tópicos do Nível Básico. Os que ainda não têm lições ficam "Em breve" (lessons: []).
TOPICS = [
    ("basico-t00", "orientation", "Comece por Aqui", "Como estudar pelo Método Alpha: ritmo diário, Pomodoro, Anki e provas."),
    ("basico-t1", "study", "Primeiros Contatos", "Cumprimentos, alfabeto, números de 0 a 10, países e o verbo to be completo."),
    ("basico-t2", "study", "Pessoas e Objetos", "Profissões, a/an, objetos, plurais, possessivos e família."),
    ("basico-t3", "study", "Casa e Cidade", "There is/are, preposições de lugar, a cidade, direções e transporte."),
    ("basico-t4", "study", "Tempo e Rotina", "Horas, rotina no present simple, dias, meses e datas."),
    ("basico-t5", "study", "Outras Pessoas", "Present simple com he/she, does, aparência e frequência."),
    ("basico-t6", "study", "Comida e Compras", "Comida, no café, preços, supermercado e restaurante."),
    ("basico-t7", "study", "Tempo Livre e Gostos", "Like + -ing, esportes, pronomes objeto e because."),
    ("basico-t8", "study", "Habilidades e Pedidos", "Can/can't, pedidos, formulários e mensagens curtas."),
    ("basico-t9", "study", "Agora Mesmo", "Present continuous, clima, roupas e o contraste com o present simple."),
    ("basico-t10", "orientation", "Reta Final A1", "Marcos do A1, estratégia de prova e a ponte para o A2."),
]
CHALLENGE = {"questionCount": 20, "passPercent": 70, "timeLimitSec": 900, "xp": 50}

# Itens que entram por necessidade funcional do A1 (soletrar, ditar e-mail), além dos países e nacionalidades.
FUNCTIONAL = {"v-dot": "exceção funcional: ditar e-mail", "v-double": "exceção funcional: soletrar",
              "v-designer": "cognato transparente: profissão do elenco (Bia)",
              "v-barista": "cognato transparente: profissão do elenco (Sam)"}
PLACES = {"v-brazil", "v-brazilian", "v-united-states", "v-american", "v-japan", "v-japanese",
          "v-spain", "v-spanish", "v-mexico", "v-mexican"}


def norm(t):
    return re.sub(r"\s+", " ", re.sub(r"[.,!?;:…\"]", "", t.lower().replace("’", "'"))).strip()


def dedupe_cards(lesson, seen):
    """Lista explícita do Anki sem repetir texto no Nível: a primeira ocorrência vira cartão."""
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


LESSONS = {}


def check_sources():
    """Trava: nenhuma fonte pode conter restos de rascunho ("if False")."""
    here = os.path.dirname(os.path.abspath(__file__))
    bad = [f for f in os.listdir(here) if f.endswith(".py") and f != "build.py" and "if False" in open(os.path.join(here, f), encoding="utf-8").read()]
    if bad:
        sys.exit(f"erro: resto de rascunho (if False) em {', '.join(sorted(bad))}")


def main():
    check_sources()
    topics, registry, seen = [], [], set()
    for order, (tid, kind, title, summary) in enumerate(TOPICS):
        tnum = tid.split("-")[1]  # t00, t1…
        entries = []
        for mod in LESSON_MODULES.get(tid, []):
            lesson = importlib.import_module(mod).LESSON
            LESSONS[lesson["id"]] = lesson
            if lesson["vocabulary"]:
                dedupe_cards(lesson, seen)
            lnum = lesson["id"].rsplit("-", 1)[1]
            rel = f"lessons/basico/{tnum}/{lnum}.json"
            path = os.path.join(ROOT, "content", "en", rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"$schema": "../../../../_schema/lesson.schema.json", **lesson}, f, ensure_ascii=False, indent=2)
                f.write("\n")
            entry = {"id": lesson["id"], "title": lesson["title"], "file": rel,
                     "estimatedMinutes": lesson["estimatedMinutes"], "xp": lesson["xp"], "access": "free"}
            n = len(lesson["vocabulary"])
            if n:
                entry["newItems"] = n
            entries.append(entry)
            for v in lesson["vocabulary"]:
                basis = FUNCTIONAL.get(v["id"]) or ("país/nacionalidade" if v["id"] in PLACES else "A1")
                registry.append({"id": v["id"], "term": v["term"], "pos": v.get("pos"), "lesson": lesson["id"],
                                 "ipa": v["transliteration"], "cefr": "A1", "basis": basis,
                                 "phrasalVerb": v.get("pos") == "phrasal verb"})
        topic = {"id": tid, "order": order, "title": title, "summary": summary, "lessons": entries}
        if kind == "orientation":
            topic = {"id": tid, "kind": "orientation", **{k: topic[k] for k in ("order", "title", "summary", "lessons")}}
        else:
            topic["challenge"] = CHALLENGE
        topics.append(topic)

    series = {
        "id": "basico", "order": 1, "title": "Básico", "subtitle": "Do zero ao A1",
        "description": "Inglês do zero ao A1: apresentar-se, falar de pessoas, casa, rotina, comida, gostos e do que está acontecendo agora.",
        "proficiencyLevel": "A1", "topics": topics,
    }
    # Exame de Progressão: materializado das lições de estudo T1–T9 + conteúdo próprio
    from exam import build_exam
    study = [(t["id"], [LESSONS[e["id"]] for e in t["lessons"]]) for t in topics if t.get("kind", "study") == "study" and t["lessons"]]
    if len(study) == 9:
        exam, entry = build_exam(study)
        epath = os.path.join(ROOT, "content", "en", entry["file"])
        os.makedirs(os.path.dirname(epath), exist_ok=True)
        with open(epath, "w", encoding="utf-8") as f:
            json.dump(exam, f, ensure_ascii=False, indent=2); f.write("\n")
        series["exam"] = entry
        from mocks import build_mocks
        build_mocks(os.path.join(ROOT, "content", "en"))
        print(f"exame: {len(exam['exercises'])} questões ({', '.join(f"{s['title']} {len(s['exerciseIds'])}" for s in exam['sections'])})")
    pv = [e["id"] for t in topics for e in t["lessons"]
          if any(v.get("pos") == "phrasal verb" for v in LESSONS[e["id"]]["vocabulary"])]
    tracks = [{"id": "phrasal-verbs", "title": "Phrasal Verbs", "icon": "layers", "lessonIds": pv}] if pv else []
    prod = os.path.join(ROOT, "content", "en", "_producao")
    os.makedirs(prod, exist_ok=True)
    with open(os.path.join(prod, "series-basico.json"), "w", encoding="utf-8") as f:
        json.dump(series, f, ensure_ascii=False, indent=2); f.write("\n")
    with open(os.path.join(prod, "tracks-en.json"), "w", encoding="utf-8") as f:
        json.dump(tracks, f, ensure_ascii=False, indent=2); f.write("\n")
    with open(os.path.join(prod, "registro-a1.json"), "w", encoding="utf-8") as f:
        json.dump(registry, f, ensure_ascii=False, indent=2); f.write("\n")
    print(f"ok: {sum(len(t['lessons']) for t in topics)} lições, {len(registry)} vocábulos no registro")


if __name__ == "__main__":
    main()
