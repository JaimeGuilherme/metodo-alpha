"""Ajudantes para escrever as lições do Espanhol A1 (Método Alpha) em Python.

Cada lição é um módulo em src/lessons/ que define:
  LESSON  -> dicionário no formato do schema v3 (sem flashcards: o build preenche)
  FORMS   -> formas gramaticais ensinadas na lição (alimentam o léxico do validador)
O build.py gera o JSON final, a lista explícita do Anki, o registro do vocabulário e o léxico.
"""

# ───────────────────────────── elenco fixo (Madrid, Lavapiés) ─────────────────────────────
CAST = {
    "julia": {"name": "Júlia", "voice": "female"},
    "thiago": {"name": "Thiago", "voice": "male"},
    "lucia": {"name": "Lucía", "voice": "female"},
    "javier": {"name": "Javier", "voice": "male"},
    "carmen": {"name": "Carmen", "voice": "female"},
    "mateo": {"name": "Mateo", "voice": "male"},
}


def speakers(*ids):
    return [{"id": i, "name": CAST[i]["name"], "voice": CAST[i]["voice"]} for i in ids]


# ───────────────────────────── frases e falas ─────────────────────────────
def _sentence(id, target, translation, literal=None, note=None, tts=None, tags=None, register=None):
    s = {"id": id, "target": target, "translation": translation}
    if literal:
        s["literal"] = literal
    if tts:
        s["audio"] = {"ttsText": tts}
    if register:
        s["register"] = register
    if note:
        s["note"] = note
    if tags:
        s["tags"] = tags
    return s


def S(id, target, translation, **kw):
    return _sentence(id, target, translation, **kw)


def L(id, speaker, target, translation, **kw):
    s = _sentence(id, target, translation, **kw)
    s["speaker"] = speaker
    return s


def SIT(id, title, context, cast_ids, lines, minutes=None):
    sit = {"id": id, "title": title, "context": context, "speakers": speakers(*cast_ids), "lines": lines}
    if minutes:
        sit["estimatedMinutes"] = minutes
    return sit


# ───────────────────────────── vocabulário ─────────────────────────────
def V(id, term, meaning, pos, ipa, ex, note=None, tags=None, forms=None, basis="A1"):
    """forms: formas flexionadas aceitas na frase de exemplo e no léxico (ex.: encantada).
    basis: A1 | país/nacionalidade | exceção funcional | cognato transparente (vai só para o registro)."""
    v = {"id": id, "term": term, "meaning": meaning, "pos": pos, "transliteration": ipa, "exampleSentenceIds": ex}
    if note:
        v["note"] = note
    if tags:
        v["tags"] = tags
    v["_forms"] = forms or []
    v["_basis"] = basis
    return v


FALSO_AMIGO = ["falso-amigo"]
EXPRESION = ["expresion"]


# ───────────────────────────── gramática ─────────────────────────────
def TXT(md):
    return {"type": "text", "md": md}


def TAB(headers, rows):
    return {"type": "table", "headers": headers, "rows": rows}


def TIP(md):
    return {"type": "callout", "tone": "tip", "md": md}


def WARN(md):
    return {"type": "callout", "tone": "warning", "md": md}


def CULT(md):
    return {"type": "callout", "tone": "culture", "md": md}


def EX(sid):
    return {"type": "example", "sentenceId": sid}


def PAT(label, *slots):
    """slots: ("texto", "papel" | None) — papel None = parte fixa."""
    return {"type": "pattern", "label": label,
            "slots": [{"text": t, "role": r, "fixed": False} if r else {"text": t, "fixed": True} for t, r in slots]}


def G(id, title, blocks, practice=None, minutes=None):
    g = {"id": id, "title": title, "blocks": blocks}
    if minutes:
        g["estimatedMinutes"] = minutes
    if practice:
        g["practice"] = practice
    return g


# ───────────────────────────── exercícios ─────────────────────────────
BOTH = ["practice", "quiz"]
PRACTICE = ["practice"]


def _ex(id, type, skill, prompt, explanation, use, **fields):
    e = {"id": id, "type": type, "skill": skill}
    if prompt:
        e["prompt"] = prompt
    e.update({k: v for k, v in fields.items() if v is not None})
    if explanation:
        e["explanation"] = explanation
    e["use"] = use
    return e


def MC(id, skill, prompt, question, options, correct, explanation=None, use=BOTH, passage=None, shuffle=None):
    return _ex(id, "multiple_choice", skill, prompt, explanation, use, passage=passage, question=question,
               options=options, correct=[correct] if isinstance(correct, int) else correct, shuffle=shuffle)


def FB(id, skill, prompt, text, blanks, explanation=None, use=BOTH, word_bank=None):
    """blanks: {"a": ["resp1", "resp2"]}"""
    return _ex(id, "fill_blank", skill, prompt, explanation, use, text=text,
               blanks=[{"id": k, "accept": v} for k, v in blanks.items()], wordBank=word_bank)


def ORD(id, prompt, sentence_id, explanation=None, use=BOTH, skill="grammar"):
    return _ex(id, "ordering", skill, prompt, explanation, use, sentenceId=sentence_id)


def LIS(id, prompt, sentence_id, mode, options=None, correct=None, accept=None, question=None,
        explanation=None, use=BOTH, max_plays=None):
    return _ex(id, "listening", "listening", prompt, explanation, use, sentenceId=sentence_id, mode=mode,
               question=question, options=options,
               correct=None if correct is None else ([correct] if isinstance(correct, int) else correct),
               accept=accept, maxPlays=max_plays)


# ───────────────────────────── lição ─────────────────────────────
def LESSON(id, topic, title, summary, objectives, minutes, xp, vocabulary, grammar, sentences, situations,
           exercises):
    return {
        "schemaVersion": 3,
        "id": id,
        "topicId": topic,
        "title": title,
        "summary": summary,
        "objectives": objectives,
        "estimatedMinutes": minutes,
        "xp": xp,
        "vocabulary": vocabulary,
        "grammar": grammar,
        "sentences": sentences,
        "situations": situations,
        "exercises": exercises,
    }


# ───────────────────────────── paradigmas do presente (para declarar FORMS) ─────────────────────────────
_ENDINGS = {"ar": ["o", "as", "a", "amos", "áis", "an"], "er": ["o", "es", "e", "emos", "éis", "en"],
            "ir": ["o", "es", "e", "imos", "ís", "en"]}
_IR = ["voy", "vas", "va", "vamos", "vais", "van"]
_VOWELS = "aeiouáéíóú"


def _strip_mono(form):
    """Formas de uma sílaba não levam acento (dais, veis)."""
    groups = [c for i, c in enumerate(form) if c in _VOWELS and (i == 0 or form[i - 1] not in _VOWELS)]
    if len(groups) == 1:
        return form.translate(str.maketrans("áéíóú", "aeiou"))
    return form


def paradigm(inf, change=None, yo=None, reflexive=False):
    """Presente do indicativo: change = 'e>ie' | 'o>ue' | 'u>ue' | 'e>i'; yo = 1ª pessoa irregular.
    Devolve a lista das 6 formas (sem pronome) e, se reflexivo, também o infinitivo com os pronomes colados."""
    if inf == "ir":
        return list(_IR)
    cls, stem = inf[-2:], inf[:-2]
    changed = stem
    if change:
        a, b = change.split(">")
        i = stem.rfind(a)
        changed = stem[:i] + b + stem[i + 1:]
    forms = []
    for p, e in enumerate(_ENDINGS[cls]):
        st = changed if p in (0, 1, 2, 5) else stem
        if p == 0 and cls != "ar" and st.endswith("g"):
            st = st[:-1] + "j"
        forms.append(_strip_mono(st + e))
    if yo:
        forms[0] = yo
    if reflexive:
        forms += [inf + p for p in ("me", "te", "se", "nos", "os")]
    return forms


def forms(*paradigms):
    """Junta paradigmas numa string para FORMS."""
    return " ".join(f for p in paradigms for f in p)


def irregular(inf, change=None, yo=None, reflexive=False):
    """Só as formas que fogem do presente regular (o que a lição precisa declarar em FORMS)."""
    base = inf[:-2] if reflexive else inf
    if base == "ir":
        return paradigm("ir")
    regular = paradigm(base)
    return [f for f in paradigm(base, change, yo) if f not in regular]


def conj(inf, change=None, yo=None, reflexive=False):
    """Paradigma por extenso para a nota do vocábulo: quiero, quieres, quiere, queremos, queréis, quieren."""
    base = inf[:-2] if reflexive else inf
    fs = paradigm(base, change, yo)
    if reflexive:
        fs = [f"{p} {f}" for p, f in zip(["me", "te", "se", "nos", "os", "se"], fs)]
    return ", ".join(fs)
