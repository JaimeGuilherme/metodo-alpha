"""Build do Espanhol A1 (Método Alpha).

Gera, a partir das fontes em src/lessons/:
  content/es/lessons/basico/tN/lM.json   lições no schema v3 (com a lista explícita do Anki)
  _producao/registro-a1.json             registro global do vocabulário (unicidade no Nível, formas, base)
  _producao/lexico-a1.json               formas gramaticais ensinadas por lição + nomes próprios permitidos
  _producao/series-basico.json           entrada series[basico] do manifesto es-pt
  _producao/tracks-es.json               trilha falsos-amigos
  _producao/manifest-es-pt.json          manifesto completo (rascunho para a integração)
  _producao/exam-entry-basico.json       entrada series[basico].exam (Exame de Progressão)
  _producao/mock-entries-es.json         entradas mockExams (Simulados no formato do DELE A1)
  content/es/exams/progression/basico.json   Exame de Progressão (banco materializado)
  content/es/exams/mock/dele-a1-N.json + figures/*.svg   Simulados no formato do DELE A1

Uso: python3 src/build.py
"""
import hashlib
import importlib
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "src" / "lessons"))

# ordem do Nível: (módulo, tópico, arquivo)
LESSONS = [
    ("t00_l1", "basico-t00", "t00/l1.json"),
    ("t1_l1", "basico-t1", "t1/l1.json"),
    ("t1_l2", "basico-t1", "t1/l2.json"),
    ("t1_l3", "basico-t1", "t1/l3.json"),
    ("t1_l4", "basico-t1", "t1/l4.json"),
    ("t1_l5", "basico-t1", "t1/l5.json"),
    ("t2_l1", "basico-t2", "t2/l1.json"),
    ("t2_l2", "basico-t2", "t2/l2.json"),
    ("t2_l3", "basico-t2", "t2/l3.json"),
    ("t2_l4", "basico-t2", "t2/l4.json"),
    ("t2_l5", "basico-t2", "t2/l5.json"),
    ("t2_l6", "basico-t2", "t2/l6.json"),
    ("t3_l1", "basico-t3", "t3/l1.json"),
    ("t3_l2", "basico-t3", "t3/l2.json"),
    ("t3_l3", "basico-t3", "t3/l3.json"),
    ("t3_l4", "basico-t3", "t3/l4.json"),
    ("t3_l5", "basico-t3", "t3/l5.json"),
    ("t4_l1", "basico-t4", "t4/l1.json"),
    ("t4_l2", "basico-t4", "t4/l2.json"),
    ("t4_l3", "basico-t4", "t4/l3.json"),
    ("t4_l4", "basico-t4", "t4/l4.json"),
    ("t4_l5", "basico-t4", "t4/l5.json"),
    ("t4_l6", "basico-t4", "t4/l6.json"),
    ("t4_l7", "basico-t4", "t4/l7.json"),
    ("t5_l1", "basico-t5", "t5/l1.json"),
    ("t5_l2", "basico-t5", "t5/l2.json"),
    ("t5_l3", "basico-t5", "t5/l3.json"),
    ("t5_l4", "basico-t5", "t5/l4.json"),
    ("t5_l5", "basico-t5", "t5/l5.json"),
    ("t5_l6", "basico-t5", "t5/l6.json"),
    ("t6_l1", "basico-t6", "t6/l1.json"),
    ("t6_l2", "basico-t6", "t6/l2.json"),
    ("t6_l3", "basico-t6", "t6/l3.json"),
    ("t6_l4", "basico-t6", "t6/l4.json"),
    ("t6_l5", "basico-t6", "t6/l5.json"),
    ("t7_l1", "basico-t7", "t7/l1.json"),
    ("t7_l2", "basico-t7", "t7/l2.json"),
    ("t7_l3", "basico-t7", "t7/l3.json"),
    ("t7_l4", "basico-t7", "t7/l4.json"),
    ("t7_l5", "basico-t7", "t7/l5.json"),
    ("t8_l1", "basico-t8", "t8/l1.json"),
    ("t8_l2", "basico-t8", "t8/l2.json"),
    ("t8_l3", "basico-t8", "t8/l3.json"),
    ("t8_l4", "basico-t8", "t8/l4.json"),
    ("t8_l5", "basico-t8", "t8/l5.json"),
    ("t9_l1", "basico-t9", "t9/l1.json"),
    ("t9_l2", "basico-t9", "t9/l2.json"),
    ("t9_l3", "basico-t9", "t9/l3.json"),
    ("t9_l4", "basico-t9", "t9/l4.json"),
    ("t9_l5", "basico-t9", "t9/l5.json"),
    ("t10_l1", "basico-t10", "t10/l1.json"),
]

# a partir desta lição (regra do plural), o validador aceita o plural regular dos substantivos e adjetivos já vistos
PLURAL_FROM = "basico-t2-l3"
# a partir destas lições, o validador conjuga sozinho (presente regular) os verbos já ensinados
CONJUGATION_FROM = {"ar": "basico-t4-l2", "er": "basico-t4-l3", "ir": "basico-t4-l3"}

CHALLENGE = {"questionCount": 20, "passPercent": 70, "timeLimitSec": 900}

TOPICS = [
    ("basico-t00", "orientation", "Comece por Aqui",
     "Guia rápido: como estudar pelo Método Alpha, a rotina diária, o Anki e as provas."),
    ("basico-t1", "study", "Primeros Contactos",
     "Cumprimentos, apresentações, o alfabeto, números de 0 a 10, países e nacionalidades e o verbo ser."),
    ("basico-t2", "study", "Personas y Objetos",
     "Profissões, objetos, artigos e gênero, demonstrativos, idade, possessivos e família."),
    ("basico-t3", "study", "La Casa y la Ciudad",
     "A casa, hay × está, preposições de lugar, o bairro e como chegar."),
    ("basico-t4", "study", "Rutina y Tiempo",
     "Horas, dias, meses, datas, frequência e o presente dos verbos regulares e reflexivos."),
    ("basico-t5", "study", "Verbos Irregulares en Acción",
     "Os irregulares do presente: e>ie, o>ue, e>i, hago e salgo, ir, venir e decir."),
    ("basico-t6", "study", "Comida y Compras",
     "Comida, no bar, preços, no mercado com lo/la/los/las e o menú del día."),
    ("basico-t7", "study", "Gustos y Tiempo Libre",
     "Gustar e encantar, esportes e hobbies, conmigo e contigo, opiniões e planos de fim de semana."),
    ("basico-t8", "study", "Describir y Sentir",
     "Ser × estar, aparência, estados, o corpo, roupas e cores, e o clima."),
    ("basico-t9", "study", "Planes y Proyectos",
     "Ir a + infinitivo, obrigações, saber × poder, convites, e-mails e formulários."),
    ("basico-t10", "orientation", "Reta Final A1",
     "Marcos do A1, estratégia para o Exame e os Simulados e roteiro de autoavaliação da escrita e da fala."),
]

# nomes próprios e itens fora do léxico que podem aparecer em qualquer lição
GLOBAL_ALLOWED = [
    # elenco
    "Júlia", "Ferreira", "Thiago", "Lima", "Lucía", "Romero", "Sanz", "Javier", "Ortega", "Carmen", "Ruiz",
    "Mateo", "Gómez",
    # família e pessoas citadas (não falam nos diálogos)
    "Roberto", "Sonia", "Bruna", "Sergio", "Camila", "Sofía", "Antonio", "Elena", "Pablo", "Marta", "Ana",
    "Diego", "Lucas",
    # lugares
    "Madrid", "Salvador", "Bogotá", "Lavapiés", "Toledo", "Olivo", "España", "Barajas", "Retiro",
    # e-mail ditado em voz alta (o domínio de exemplo é example.com)
    "julia", "javier", "example",
    # interjeições
    "ah", "oh",
]

# nomes de lugar da lista global (a pessoal: Conozco a Carmen × Conozco Madrid)
PLACES = ["Madrid", "Salvador", "Bogotá", "Lavapiés", "Toledo", "Olivo", "España", "Barajas", "Retiro"]
# ir a + infinitivo só a partir do T9 (Planes y Proyectos)
IR_A_FROM = "basico-t9-l1"
# pronomes de objeto direto lo/la/los/las a partir do T6-l4
OBJ_FROM = "basico-t6-l4"

TRACK = {"id": "falsos-amigos", "title": "Falsos Amigos", "icon": "shield-alert"}


def norm_text(t: str) -> str:
    t = unicodedata.normalize("NFC", t).lower()
    t = re.sub(r"[¿?¡!.,;:\"“”«»()…—–-]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


SPELLED = re.compile(r"^¿?([A-ZÁÉÍÓÚÑÜ]-)+[A-ZÁÉÍÓÚÑÜ][.?]?$")


def word_count(t: str) -> int:
    t = re.sub(r"\d[\d ]*\d|\d", " 0 ", t)  # um número (com espaços de agrupamento) conta como uma palavra
    return len([w for w in norm_text(t).split(" ") if w])


def card_eligible(target: str) -> bool:
    return word_count(target) >= 3 and not SPELLED.match(target.strip()) and target.strip()[-1] in ".?!"


# ═════════════════ T10: marcos do A1 calculados das lições ═════════════════
def milestones(built, registry, seen_cards):
    tags = lambda t: sum(1 for r in registry if t in r["tags"])
    return {
        "licoes": len(built),
        "topicos": len({t for t, _ in built}),
        "vocab": len(registry),
        "gramatica": sum(len(l["grammar"]) for _, l in built),
        "frases": len(seen_cards),
        "dialogos": sum(len(l["situations"]) for _, l in built),
        "falas": sum(len(sit["lines"]) for _, l in built for sit in l["situations"]),
        "trilha": tags("falso-amigo") + tags("expresion"),
        "falsos": tags("falso-amigo"),
        "expressoes": tags("expresion"),
    }


def fill_milestones(lesson, built, registry, seen_cards):
    """Troca os marcadores ⟪chave⟫ do guia pelos números reais (só em guias que os usam)."""
    m = milestones(built, registry, seen_cards)
    fill = lambda t: re.sub(r"⟪(\w+)⟫", lambda x: str(m[x.group(1)]), t)
    for g in lesson["grammar"]:
        for b in g["blocks"]:
            if "md" in b:
                b["md"] = fill(b["md"])
            if b["type"] == "table":
                b["rows"] = [[fill(c) for c in row] for row in b["rows"]]
    assert "⟪" not in json.dumps(lesson, ensure_ascii=False), "marcador do guia sem valor"


# ═════════════════ Exame de Progressão (basico-exame), banco materializado ═════════════════
EXAM_ENTRY = {"id": "basico-exame", "title": "Exame de Progressão — Nível Básico (A1)",
              "file": "exams/progression/basico.json", "timeLimitSec": 3600, "passPercent": 60, "xp": 100,
              "access": "free"}
EXAM_SECTIONS = [  # (id, título, habilidade, minutos, sorteio, máximo, mínimo)
    ("vocabulario", "Vocabulario", "vocabulary", 15, 20, 30, 12),
    ("gramatica-lectura", "Gramática y Lectura", "grammar", 25, 20, 40, 16),
    ("comprension-auditiva", "Comprensión Auditiva", "listening", 20, 15, 30, 12),
]
EXAM_INSTRUCTIONS = (
    "O Exame de Progressão conclui o Nível Básico (A1). São 3 seções, cada uma com cronômetro próprio:\n\n"
    "- **Vocabulario**: 20 questões em 15 min (0 a 30 pontos, mínimo 12);\n"
    "- **Gramática y Lectura**: 20 questões em 25 min (0 a 40 pontos, mínimo 16);\n"
    "- **Comprensión Auditiva**: 15 questões em 20 min (0 a 30 pontos, mínimo 12). Cada áudio toca no máximo duas "
    "vezes.\n\n"
    "A aprovação pede **60 de 100** e o mínimo de cada seção. As questões são sorteadas a cada tentativa, a correção "
    "aparece no fim e questão em branco vale erro: responda todas.")


def _seed(*parts) -> int:
    return int(hashlib.sha256("|".join(parts).encode()).hexdigest()[:8], 16)


def core(text: str, pt: bool = False) -> str:
    """Forma nuclear para comparar termo e significado (cognato idêntico): sem artigo, marca, acento e pontuação."""
    t = re.split(r"[,;(]", text)[0]
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = re.sub(r"[¿?¡!.]", "", t).strip()
    art = r"^(o|a|os|as) " if pt else r"^(el|la|los|las) "
    return re.sub(art, "", t).strip()


def identical_cognate(v) -> bool:
    return core(v["term"]) == core(v["meaning"], pt=True)


def _group(pos: str) -> str:
    return "subst" if pos.startswith("subst") else pos if pos in ("adj.", "verbo") else "outros"


def meaning_questions(registry_by_id, vocab):
    """Questões de significado (termo → sentido), sem cognatos idênticos; 3 distratores da mesma classe."""
    out = []
    pool = [v for v in vocab if not identical_cognate(v)]
    for v in pool:
        g = _group(v["pos"])
        same = [w for w in pool if w is not v and _group(w["pos"]) == g and core(w["meaning"], True) != core(v["meaning"], True)]
        same.sort(key=lambda w: _seed(v["id"], w["id"]))
        opts, seen = [], {core(v["meaning"], True)}
        for w in same:
            c = core(w["meaning"], True)
            if c not in seen:
                seen.add(c)
                opts.append(w["meaning"])
            if len(opts) == 3:
                break
        k = _seed("pos", v["id"]) % 4
        options = opts[:k] + [v["meaning"]] + opts[k:]
        term = re.sub(r"\s*\(.*\)$", "", v["term"])
        out.append({"id": f"vg-{v['id'][2:]}", "type": "multiple_choice", "skill": "vocabulary",
                    "prompt": "Escolha o significado.", "question": term, "options": options, "correct": [k],
                    "use": ["quiz"]})
    return out


def exam_section_of(ex):
    """Seção do Exame para um exercício de lição (ou None se não entra)."""
    if not (ex.get("use") or ["practice", "quiz"]).__contains__("quiz"):
        return None
    if ex["type"] == "listening":
        return "comprension-auditiva" if ex["mode"] == "choose_text" else None
    if ex["skill"] == "vocabulary":
        return "vocabulario"
    if ex["skill"] in ("grammar", "reading"):
        return "gramatica-lectura"
    return None


def build_exam(built, registry):
    from exam_content import READING, LISTENING
    exercises, sentences = [], []
    pools = {sid: [] for sid, *_ in EXAM_SECTIONS}
    for topic, lesson in built:
        tag = lesson["id"].replace("basico-", "").replace("-", "")  # t1l1
        sent = {s["id"]: s for s in lesson["sentences"] + [l for sit in lesson["situations"] for l in sit["lines"]]}
        for ex in lesson["exercises"]:
            sec = exam_section_of(ex)
            if not sec:
                continue
            e = json.loads(json.dumps(ex, ensure_ascii=False))
            e["id"] = f"{tag}-{ex['id']}"
            if "sentenceId" in e:
                src = sent[e["sentenceId"]]
                sid = f"{tag}-{src['id']}"
                if not any(x["id"] == sid for x in sentences):
                    copy = {k: v for k, v in src.items() if k not in ("speaker", "startMs", "endMs")}
                    copy["id"] = sid
                    sentences.append(copy)
                e["sentenceId"] = sid
            if e["type"] == "listening":
                e["maxPlays"] = 2
            exercises.append(e)
            pools[sec].append(e["id"])
    vocab = [v for _, l in built for v in l["vocabulary"]]
    for q in meaning_questions({r["id"]: r for r in registry}, vocab):
        exercises.append(q)
        pools["vocabulario"].append(q["id"])
    for r in READING:
        for i, (question, options) in enumerate(r["questions"], 1):
            k = _seed(r["id"], str(i)) % len(options)
            opts = options[1:k + 1] + [options[0]] + options[k + 1:]
            exercises.append({"id": f"ex-{r['id']}-q{i}", "type": "multiple_choice", "skill": "reading",
                              "prompt": "Leia o texto e responda.", "passage": r["passage"], "question": question,
                              "options": opts, "correct": [k], "use": ["quiz"]})
            pools["gramatica-lectura"].append(f"ex-{r['id']}-q{i}")
    for a in LISTENING:
        sid = f"ex-{a['id']}"
        sentences.append({"id": sid, "target": " ".join(f"{who}: {txt}" for who, txt, _ in a["lines"]),
                          "translation": " ".join(f"{who}: {pt}" for who, _, pt in a["lines"]),
                          "audio": {"ttsText": " ".join(t for _, t, _ in a["lines"])},
                          "tags": ["exame", "dialogo"]})
        for i, (question, options) in enumerate(a["questions"], 1):
            k = _seed(a["id"], str(i)) % len(options)
            opts = options[1:k + 1] + [options[0]] + options[k + 1:]
            exercises.append({"id": f"ex-{a['id']}-q{i}", "type": "listening", "skill": "listening",
                              "prompt": "Ouça o diálogo e responda.", "sentenceId": sid, "mode": "choose_text",
                              "question": question, "options": opts, "correct": [k], "maxPlays": 2, "use": ["quiz"]})
            pools["comprension-auditiva"].append(f"ex-{a['id']}-q{i}")
    sections = [{"id": sid, "title": title, "skill": skill, "timeLimitSec": minutes * 60, "weight": mx,
                 "exerciseIds": pools[sid], "draw": draw, "shuffle": True, "maxScore": mx, "minScore": mn}
                for sid, title, skill, minutes, draw, mx, mn in EXAM_SECTIONS]
    print(f"Exame: {', '.join(f'{s['id']} {len(s['exerciseIds'])}' for s in sections)}; "
          f"{len([v for v in vocab if identical_cognate(v)])} cognatos idênticos fora das questões de significado")
    return {"schemaVersion": 3, "id": EXAM_ENTRY["id"], "kind": "progression", "seriesId": "basico",
            "proficiencyLevel": "A1", "title": EXAM_ENTRY["title"], "instructions": EXAM_INSTRUCTIONS,
            "timeLimitSec": EXAM_ENTRY["timeLimitSec"], "passPercent": EXAM_ENTRY["passPercent"],
            "scoring": {"scaleMax": 100, "passScore": 60}, "sections": sections, "sentences": sentences,
            "exercises": exercises}


# ═══════════════ Simulados no formato do DELE A1 (dele-a1-1, dele-a1-2) ═══════════════
MOCK_SECTIONS = [  # id, título, habilidade, minutos, itens, mínimo
    ("comprension-lectura", "Comprensión de lectura", "reading", 45, 25, 15),
    ("comprension-auditiva", "Comprensión auditiva", "listening", 25, 25, 15),
]
MOCK_INSTRUCTIONS = (
    "Simulado **não oficial** no formato do DELE A1, **sem vínculo com o Instituto Cervantes**. Reproduz a estrutura "
    "das duas provas de compreensão do exame, na ordem oficial, com conteúdo inédito.\n\n"
    "- **Comprensión de lectura:** 4 tarefas, 25 itens, 45 min. Mínimo de 15 acertos.\n"
    "- **Comprensión auditiva:** 4 tarefas, 25 itens, 25 min. Mínimo de 15 acertos. Cada áudio toca no máximo 2 vezes.\n\n"
    "Aprovação: **30 de 50** e o mínimo de cada prova. A prova é fixa: as questões são as mesmas a cada tentativa.\n\n"
    "As provas de Escrita e de Fala não são corrigidas pelo app: use o roteiro de autoavaliação do guia **Reta Final A1**."
)
LETTERS = "ABCDEFGHIJK"


def mock_entry(m):
    return {"id": m["id"], "title": f"Simulado no formato do DELE A1 #{m['n']}", "file": f"exams/mock/{m['id']}.json",
            "proficiencyLevel": "A1", "timeLimitSec": sum(x[3] for x in MOCK_SECTIONS) * 60, "access": "free"}


def _place(mid, eid, options):
    """A certa vem primeiro na fonte; a posição final é fixada por hash (a prova é fixa, sem embaralhar)."""
    k = _seed(mid, eid) % len(options)
    return options[1:k + 1] + [options[0]] + options[k + 1:], k


def _ordered(mid, key, items):
    return sorted(items, key=lambda x: _seed(mid, key, x))


def build_mocks():
    from figures import FIGURES, svg
    from mock_content import MOCKS
    fig_dir = ROOT / "content/es/exams/mock/figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    for old in fig_dir.glob("*.svg"):
        old.unlink()
    entries = []
    for m in MOCKS:
        mid = m["id"]
        used_figs = {}

        def fig(key):
            body, alt = FIGURES[key]
            name = f"{mid}-{key}.svg"
            used_figs[name] = svg(body)
            return {"src": f"exams/mock/figures/{name}", "alt": alt}

        ex, sents, lectura, auditiva = [], [], [], []
        L, A = m["lectura"], m["auditiva"]
        # ── Comprensión de lectura ──
        t1 = L["t1"]
        p1 = f"Tarefa 1 — Leia {t1['intro']} e escolha a opção correta (A, B ou C)."
        for i, (q, opts, expl) in enumerate(t1["questions"], 1):
            o, k = _place(mid, f"l1-{i}", opts)
            ex.append({"id": f"l1-{i}", "type": "multiple_choice", "skill": "reading", "prompt": p1, "passage": t1["passage"],
                       "question": q, "options": o, "correct": [k], "shuffle": False, "explanation": expl, "use": ["quiz"]})
        q, keys, expl = t1["image_question"]
        o, k = _place(mid, "l1-5", keys)
        ex.append({"id": "l1-5", "type": "multiple_choice", "skill": "reading", "prompt": p1 + " As opções são figuras.",
                   "passage": t1["passage"], "question": q, "options": ["A", "B", "C"], "correct": [k], "shuffle": False,
                   "optionFigures": [fig(x) for x in o], "explanation": expl, "use": ["quiz"]})
        for task, src, n0, prompt in (
                ("l2", L["t2"], 6, "Tarefa 2 — Leia os nove textos (A–I) e relacione cada frase com um texto. Três textos sobram."),
                ("l3", L["t3"], 12, "Tarefa 3 — Leia os nove anúncios (A–I) e escolha o anúncio certo para cada pessoa. Três anúncios sobram.")):
            texts = src.get("texts") or src.get("ads")
            passage = "\n".join(f"{LETTERS[i]}. {t}" for i, t in enumerate(texts))
            for j, it in enumerate(src["items"]):
                question, letter, expl = (it[0], it[1], it[2]) if task == "l2" else (f"{it[0]}: {it[1]}", it[2], it[3])
                ex.append({"id": f"{task}-{n0 + j}", "type": "multiple_choice", "skill": "reading", "prompt": prompt,
                           "passage": passage, "question": question, "options": list(LETTERS[:9]),
                           "correct": [LETTERS.index(letter)], "shuffle": False, "explanation": expl, "use": ["quiz"]})
        t4 = L["t4"]
        for i, (q, opts, expl) in enumerate(t4["questions"], 18):
            o, k = _place(mid, f"l4-{i}", opts)
            ex.append({"id": f"l4-{i}", "type": "multiple_choice", "skill": "reading",
                       "prompt": f"Tarefa 4 — Leia {t4['intro']} e escolha a opção correta (A, B ou C).",
                       "passage": t4["passage"], "question": q, "options": o, "correct": [k], "shuffle": False,
                       "explanation": expl, "use": ["quiz"]})
        lectura = [e["id"] for e in ex]
        # ── Comprensión auditiva ──
        def dialogue(sid, lines, tag):
            sents.append({"id": sid, "target": " ".join(f"{w}: {t}" for w, t, _ in lines),
                          "translation": " ".join(f"{w}: {pt}" for w, _, pt in lines),
                          "audio": {"ttsText": " ".join(t for _, t, _ in lines)}, "tags": ["simulado", tag]})
        for i, d in enumerate(A["t1"], 1):
            dialogue(f"s-a1-{i}", d["lines"], "dialogo")
            o, k = _place(mid, f"a1-{i}", d["options"])
            ex.append({"id": f"a1-{i}", "type": "listening", "skill": "listening",
                       "prompt": "Tarefa 1 — Ouça o diálogo e escolha a figura certa (A, B ou C).",
                       "sentenceId": f"s-a1-{i}", "mode": "choose_text", "question": d["question"],
                       "options": ["A", "B", "C"], "correct": [k], "optionFigures": [fig(x) for x in o], "maxPlays": 2,
                       "explanation": d["expl"], "use": ["quiz"]})
        t2 = A["t2"]
        figs8 = [fig(x) for x in t2["images"]]
        for j, (es, pt, key, expl) in enumerate(t2["items"]):
            n = 6 + j
            sents.append({"id": f"s-a2-{n}", "target": es, "translation": pt, "tags": ["simulado", "aviso"]})
            ex.append({"id": f"a2-{n}", "type": "listening", "skill": "listening",
                       "prompt": "Tarefa 2 — Ouça a mensagem e escolha a figura certa (A–H). Três figuras sobram.",
                       "sentenceId": f"s-a2-{n}", "mode": "choose_text", "options": list(LETTERS[:8]),
                       "correct": [t2["images"].index(key)], "optionFigures": figs8, "maxPlays": 2, "explanation": expl,
                       "use": ["quiz"]})
        t3 = A["t3"]
        endings = _ordered(mid, "a3", [it[1] for it in t3["items"]] + t3["distractors"])
        for j, (begin, end, pt) in enumerate(t3["items"]):
            n = 11 + j
            full = f"{begin} {end}"
            sents.append({"id": f"s-a3-{n}", "target": full, "translation": pt, "tags": ["simulado", "monologo"]})
            ex.append({"id": f"a3-{n}", "type": "listening", "skill": "listening",
                       "prompt": f"Tarefa 3 — Ouça o que {t3['intro'].split(' fala')[0]} diz e escolha o final certo da frase. "
                                 "Há onze finais e três sobram.",
                       "sentenceId": f"s-a3-{n}", "mode": "choose_text", "question": f"{begin}…", "options": endings,
                       "correct": [endings.index(end)], "maxPlays": 2, "explanation": t3["expl"].format(full=full),
                       "use": ["quiz"]})
        t4 = A["t4"]
        dialogue("s-a4", t4["lines"], "conversa")
        box = _ordered(mid, "a4", t4["box"])
        for j, (sentence, answer, expl) in enumerate(t4["items"]):
            n = 19 + j
            ex.append({"id": f"a4-{n}", "type": "listening", "skill": "listening",
                       "prompt": f"Tarefa 4 — Ouça a conversa ({t4['intro']}) e complete a frase. Há oito opções e uma sobra.",
                       "sentenceId": "s-a4", "mode": "choose_text", "question": sentence, "options": box,
                       "correct": [box.index(answer)], "maxPlays": 2, "explanation": expl, "use": ["quiz"]})
        auditiva = [e["id"] for e in ex if e["id"] not in lectura]
        sections = []
        for (sid, title, skill, minutes, items, mn), ids in zip(MOCK_SECTIONS, (lectura, auditiva)):
            assert len(ids) == items, f"{mid} {sid}: {len(ids)} itens"
            sections.append({"id": sid, "title": title, "skill": skill, "timeLimitSec": minutes * 60, "weight": items,
                             "exerciseIds": ids, "shuffle": False, "maxScore": items, "minScore": mn})
        entry = mock_entry(m)
        exam = {"schemaVersion": 3, "id": mid, "kind": "mock", "proficiencyLevel": "A1", "title": entry["title"],
                "instructions": MOCK_INSTRUCTIONS, "timeLimitSec": entry["timeLimitSec"], "passPercent": 60,
                "scoring": {"scaleMax": 50, "passScore": 30}, "sections": sections, "sentences": sents, "exercises": ex}
        out = ROOT / "content/es" / entry["file"]
        out.write_text(json.dumps(exam, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        for name, content in used_figs.items():
            (fig_dir / name).write_text(content, encoding="utf-8")
        entries.append(entry)
        print(f"{mid}: {len(lectura)} itens de leitura, {len(auditiva)} de audição, {len(used_figs)} figuras "
              f"(maior: {max(len(c.encode()) for c in used_figs.values())} bytes)")
    return entries


def main():
    seen_cards: set[str] = set()
    built: list = []  # (tópico, lição) de estudo, na ordem do Nível
    registry, lexicon, lesson_entries = [], {}, {}
    track_lessons = []
    term_owner: dict[str, str] = {}
    for mod_name, topic, rel in LESSONS:
        mod = importlib.import_module(mod_name)
        lesson = json.loads(json.dumps(mod.LESSON, ensure_ascii=False))
        assert lesson["topicId"] == topic, f"{mod_name}: topicId {lesson['topicId']} ≠ {topic}"
        kind = next(k for t, k, *_ in TOPICS if t == topic)
        has_track = False
        for v in lesson["vocabulary"]:
            forms = v.pop("_forms")
            basis = v.pop("_basis")
            key = norm_text(v["term"])
            if key in term_owner:
                raise SystemExit(f"vocábulo repetido no Nível: {v['term']} ({term_owner[key]} e {lesson['id']})")
            term_owner[key] = lesson["id"]
            registry.append({"id": v["id"], "term": v["term"], "lesson": lesson["id"], "pos": v.get("pos"),
                             "basis": basis, "forms": forms, "tags": v.get("tags", [])})
            if "falso-amigo" in v.get("tags", []) or "expresion" in v.get("tags", []):
                has_track = True
        if has_track:
            track_lessons.append(lesson["id"])
        # lista explícita do Anki: frases do banco e falas (3+ palavras), sem repetir texto no Nível
        cards = []
        if kind == "study":
            for s in lesson["sentences"] + [l for sit in lesson["situations"] for l in sit["lines"]]:
                if card_eligible(s["target"]):
                    k = norm_text(s["target"])
                    if k not in seen_cards:
                        seen_cards.add(k)
                        cards.append(s["id"])
            lesson["flashcards"] = {"auto": {"sentences": cards, "situations": False, "vocabulary": True,
                                             "characters": False}}
        else:
            lesson["flashcards"] = {"auto": {"sentences": [], "situations": False, "vocabulary": False,
                                             "characters": False}}
        if kind == "study":
            built.append((topic, lesson))
        else:
            fill_milestones(lesson, built, registry, seen_cards)
        out = ROOT / "content/es/lessons/basico" / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(lesson, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        lexicon[lesson["id"]] = sorted(set(mod.FORMS.split()))
        lesson_entries.setdefault(topic, []).append({
            "id": lesson["id"], "title": lesson["title"], "file": f"lessons/basico/{rel}",
            "estimatedMinutes": lesson["estimatedMinutes"], "xp": lesson["xp"], "access": "free",
            "newItems": len(lesson["vocabulary"]),
        })
        print(f"{lesson['id']}: {len(lesson['vocabulary'])} vocábulos, {len(lesson['grammar'])} pontos de gramática, "
              f"{len(lesson['exercises'])} exercícios, {len(cards)} cartões em Frases")

    topics = []
    for order, (tid, kind, title, summary) in enumerate(TOPICS):
        t = {"id": tid}
        if kind == "orientation":
            t["kind"] = "orientation"
        t.update({"order": order, "title": title, "summary": summary, "lessons": lesson_entries.get(tid, [])})
        if kind == "study":
            t["challenge"] = dict(CHALLENGE)
        topics.append(t)
    series = {
        "id": "basico", "order": 1, "title": "Básico", "subtitle": "Nível A1",
        "description": "Do zero ao A1: cumprimentos, a casa e a cidade, a rotina, compras, gostos e planos, "
                       "só no presente. Equivalente ao CEFR A1, com Simulados no formato do DELE A1.",
        "proficiencyLevel": "A1", "topics": topics,
    }
    exam = build_exam(built, registry)
    out = ROOT / "content/es" / EXAM_ENTRY["file"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(exam, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    series["exam"] = dict(EXAM_ENTRY)
    mock_entries = build_mocks()
    tracks = [{**TRACK, "lessonIds": track_lessons}]
    config = json.loads((ROOT / "_producao/manifest-es-config.json").read_text(encoding="utf-8"))
    others = [
        ("pre-intermediario", "Pré-Intermediário", "A2"), ("intermediario", "Intermediário", "B1"),
        ("pos-intermediario", "Pós-Intermediário", "B2"), ("avancado", "Avançado", "C1"), ("dominio", "Domínio", "C2"),
    ]
    manifest = {"schemaVersion": 3, **config, "series": [series] + [
        {"id": sid, "order": i + 2, "title": title, "subtitle": f"Nível {lvl}", "proficiencyLevel": lvl, "topics": []}
        for i, (sid, title, lvl) in enumerate(others)], "mockExams": mock_entries, "tracks": tracks}
    prod = ROOT / "_producao"
    dump = lambda name, obj: (prod / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    dump("series-basico.json", series)
    dump("tracks-es.json", tracks)
    dump("exam-entry-basico.json", EXAM_ENTRY)
    dump("mock-entries-es.json", mock_entries)
    dump("manifest-es-pt.json", manifest)
    dump("registro-a1.json", registry)
    dump("lexico-a1.json", {"global": GLOBAL_ALLOWED, "places": PLACES, "pluralFrom": PLURAL_FROM,
                            "conjugation": CONJUGATION_FROM, "irAFrom": IR_A_FROM, "objFrom": OBJ_FROM, "lessons": lexicon})
    print(f"Total: {len(registry)} vocábulos, {len(seen_cards)} cartões em Espanhol::Frases, "
          f"trilha {TRACK['id']}: {len([r for r in registry if 'falso-amigo' in r['tags'] or 'expresion' in r['tags']])} itens")


if __name__ == "__main__":
    main()
