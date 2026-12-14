"""Helpers de autoria do pacote Alpha Inglês B1 (schema v3), herdados do A1 e do A2. Cada função devolve o dict JSON do schema."""
import re

PQ = ["practice", "quiz"]   # Prática + banco do Desafio/Exame
P = ["practice"]            # só Prática

CAST = {
    "bia": ("Bia", "female"),
    "rafa": ("Rafa", "male"),
    "emma": ("Emma", "female"),
    "tom": ("Tom", "male"),
    "linda": ("Linda", "female"),
    "sam": ("Sam", "male"),
    # vozes convidadas (GRADE-EN-B1.md, D5): Kate no T8-l5 e no T14-l6; a mãe do Sam no T13. O validador confere.
    "kate": ("Kate", "female"),
    "carmen": ("Carmen", "female"),
}


def clean(d):
    return {k: v for k, v in d.items() if v is not None}


def V(id, term, meaning, pos, ipa, ex, note=None, tags=None):
    """Vocábulo. `ex` = id(s) das frases de exemplo; `ipa` sem barras."""
    ex = [ex] if isinstance(ex, str) else ex
    return clean({"id": id, "term": term, "meaning": meaning, "pos": pos,
                  "transliteration": f"/{ipa}/", "exampleSentenceIds": ex, "note": note, "tags": tags})


def S(id, target, tr, literal=None, note=None, tts=None, register=None, highlight=None):
    return clean({"id": id, "target": target, "translation": tr, "literal": literal, "note": note,
                  "audio": {"ttsText": tts} if tts else None, "register": register, "highlight": highlight})


def L(id, speaker, target, tr, note=None, tts=None, literal=None):
    d = S(id, target, tr, literal=literal, note=note, tts=tts)
    d["speaker"] = speaker
    return d


def SIT(id, title, context, lines, minutes=None):
    spk = []
    for l in lines:
        if l["speaker"] not in [s["id"] for s in spk]:
            name, voice = CAST[l["speaker"]]
            spk.append({"id": l["speaker"], "name": name, "voice": voice})
    return clean({"id": id, "title": title, "context": context, "estimatedMinutes": minutes,
                  "speakers": spk, "lines": lines})


# ── blocos de explicação
def T(md): return {"type": "text", "md": md}
def TIP(md): return {"type": "callout", "tone": "tip", "md": md}
def WARN(md): return {"type": "callout", "tone": "warning", "md": md}
def CULT(md): return {"type": "callout", "tone": "culture", "md": md}
def EX(sid): return {"type": "example", "sentenceId": sid}
def TB(headers, rows): return {"type": "table", "headers": headers, "rows": rows}


def PAT(label, *slots):
    """slots: strings; '<...>' = lacuna variável (fixed False)."""
    out = []
    for s in slots:
        if s.startswith("<") and s.endswith(">"):
            out.append({"text": s[1:-1], "fixed": False})
        else:
            out.append({"text": s, "fixed": True})
    return {"type": "pattern", "label": label, "slots": out}


def VAR(id, title, label, pairs):
    """Grupo de variação de 1 dimensão: pairs = [(rótulo, sentenceId)]."""
    values = [{"key": f"k{i}", "label": lab} for i, (lab, _) in enumerate(pairs)]
    return {"id": id, "title": title,
            "dimensions": [{"key": "d", "label": label, "values": values}],
            "variants": [{"coords": {"d": f"k{i}"}, "sentenceId": sid} for i, (_, sid) in enumerate(pairs)]}


def G(id, title, minutes, blocks, practice=None, variations=None):
    return clean({"id": id, "title": title, "estimatedMinutes": minutes, "blocks": blocks,
                  "variations": variations, "practice": practice})


# ── exercícios
def MC(id, skill, prompt, question, options, correct=0, expl=None, use=PQ, passage=None, shuffle=True):
    return clean({"id": id, "type": "multiple_choice", "skill": skill, "prompt": prompt, "passage": passage,
                  "question": question, "options": options,
                  "correct": [correct] if isinstance(correct, int) else correct,
                  "shuffle": shuffle, "explanation": expl, "use": use})


def FB(id, skill, prompt, text, accepts, expl=None, use=PQ, bank=None):
    """accepts: lista de listas, uma por lacuna [[1]], [[2]]…"""
    blanks = [{"id": str(i + 1), "accept": a} for i, a in enumerate(accepts)]
    return clean({"id": id, "type": "fill_blank", "skill": skill, "prompt": prompt, "text": text,
                  "blanks": blanks, "wordBank": bank, "explanation": expl, "use": use})


def ORD(id, prompt, sentence=None, tokens=None, distractors=None, expl=None, use=PQ, alts=None):
    return clean({"id": id, "type": "ordering", "skill": "grammar", "prompt": prompt, "sentenceId": sentence,
                  "tokens": tokens, "distractors": distractors, "acceptAlternatives": alts,
                  "explanation": expl, "use": use})


def LS(id, prompt, sentence, mode, options=None, correct=0, accept=None, expl=None, use=PQ, question=None):
    d = {"id": id, "type": "listening", "skill": "listening", "prompt": prompt, "sentenceId": sentence,
         "mode": mode, "question": question, "explanation": expl, "use": use}
    if mode == "dictation":
        d["accept"] = accept
    else:
        d["options"] = options
        d["correct"] = [correct]
    return clean(d)


# ── lição
def words(text):
    return [t for t in text.split() if re.search(r"[A-Za-z0-9]", t)]


def card_sentences(sentences, situations):
    """Frases do banco + falas com 3 palavras ou mais (regra do A1, mantida no A2 e no B1)."""
    ids = [s["id"] for s in sentences if len(words(s["target"])) >= 3]
    for sit in situations:
        ids += [l["id"] for l in sit["lines"] if len(words(l["target"])) >= 3]
    return ids


def lesson(id, topic, title, summary, objectives, minutes, xp, vocab, grammar, sentences, situations, exercises):
    return {
        "schemaVersion": 3, "id": id, "topicId": topic, "title": title, "summary": summary,
        "objectives": objectives, "estimatedMinutes": minutes, "xp": xp,
        "vocabulary": vocab, "grammar": grammar, "sentences": sentences, "situations": situations,
        "exercises": exercises,
        "flashcards": {"auto": {"sentences": card_sentences(sentences, situations), "situations": False,
                                "vocabulary": True, "characters": False}},
    }


def orientation(id, topic, title, summary, objectives, minutes, xp, grammar, exercises):
    return {
        "schemaVersion": 3, "id": id, "topicId": topic, "title": title, "summary": summary,
        "objectives": objectives, "estimatedMinutes": minutes, "xp": xp,
        "vocabulary": [], "grammar": grammar, "sentences": [], "situations": [], "exercises": exercises,
        "flashcards": {"auto": {"vocabulary": False, "characters": False, "situations": False, "sentences": []}},
    }
