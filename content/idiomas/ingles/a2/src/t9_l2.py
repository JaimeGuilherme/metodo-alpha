from alpha import *

TOPIC = "pre-intermediario-t9"
# desculpas: Sorry I'm late / I'm sorry I… / I'm afraid… · so (resultado) × because (causa)
LEX = ["so"]

EMAIL = [
    ("t9l2-d2-1", "Hi, Linda! I'm really sorry I didn't come to your barbecue on Sunday.", "Oi, Linda! Sinto muito por não ter ido ao seu churrasco no domingo.", None),
    ("t9l2-d2-2", "Unfortunately, I had to finish a big project for work, so I was at the office on Sunday.", "Infelizmente, eu tive que terminar um projeto grande do trabalho, então fiquei no escritório no domingo.", None),
    ("t9l2-d2-3", "Actually, I was there at ten at night!", "Na verdade, eu estava lá às dez da noite!", None),
    ("t9l2-d2-4", "Please forgive me. Rafa says the food was amazing.", "Por favor, me desculpe. O Rafa disse que a comida estava incrível.", None),
    ("t9l2-d2-5", "Anyway, why don't we have coffee this weekend? Love, Bia.", "Enfim, por que a gente não toma um café neste fim de semana? Beijos, Bia.", None),
]
PASSAGE_EMAIL = " ".join(t for _, t, _, _ in EMAIL)

SENTENCES = [
    S("t9l2-s1", "Sorry I'm late.", "Desculpa o atraso.", literal="Desculpa, estou atrasado.", highlight=["Sorry I'm late"]),
    S("t9l2-s2", "I missed the bus, so I walked.", "Perdi o ônibus, então vim a pé.", highlight=["so"]),
    S("t9l2-s3", "I walked because I missed the bus.", "Vim a pé porque perdi o ônibus.", highlight=["because"]),
    S("t9l2-s4", "I'm afraid I can't come.", "Infelizmente, não vou poder ir.", literal="Receio que não posso ir.", highlight=["I'm afraid"]),
    S("t9l2-s5", "I'm sorry I didn't come to your barbecue.", "Desculpa não ter ido ao seu churrasco.", highlight=["I'm sorry I didn't"]),
    S("t9l2-s6", "Actually, I forgot my phone.", "Na verdade, eu esqueci o celular.", highlight=["Actually"]),
    S("t9l2-s7", "Unfortunately, I had to work.", "Infelizmente, eu tive que trabalhar."),
    S("t9l2-s8", "Anyway, let's have coffee this weekend.", "Enfim, vamos tomar um café neste fim de semana."),
    S("t9l2-s9", "Please forgive me.", "Por favor, me perdoe."),
    S("t9l2-s10", "That's not a good excuse!", "Isso não é uma boa desculpa!"),
    S("t9l2-s11", "What's the reason?", "Qual é o motivo?"),
    S("t9l2-s12", "Sorry for being late.", "Desculpa pelo atraso.", highlight=["Sorry for being"]),
]

SITUATIONS = [
    SIT("t9l2-d1", "Atrasado de novo",
        "Sexta-feira, 29 de outubro. A turma do escritório está no boliche, e o Rafa chega atrasado.",
        [
            L("t9l2-d1-1", "bia", "Rafa! You're late again!", "Rafa! Atrasado de novo!"),
            L("t9l2-d1-2", "rafa", "Sorry I'm late. I missed the bus, so I walked.", "Desculpa o atraso. Perdi o ônibus, então vim a pé.",
              note="O Rafa quase disse *Sorry for be late* (✗). Diga **Sorry I'm late** ou **Sorry for being late**."),
            L("t9l2-d1-3", "tom", "Why didn't you call?", "Por que você não ligou?"),
            L("t9l2-d1-4", "rafa", "Because my phone was at home. Actually, I forgot it.", "Porque o meu celular estava em casa. Na verdade, eu esqueci.",
              note="**Falso amigo:** *actually* = na verdade. \"Atualmente\" é *now* ou *these days*."),
            L("t9l2-d1-5", "emma", "That's not a good excuse!", "Isso não é uma boa desculpa!"),
            L("t9l2-d1-6", "rafa", "I know, I know. Unfortunately, I'm terrible at bowling, too!", "Eu sei, eu sei. Infelizmente, eu também sou péssimo no boliche!"),
            L("t9l2-d1-7", "tom", "I'm afraid we started the game an hour ago.", "Infelizmente, a gente começou o jogo há uma hora."),
            L("t9l2-d1-8", "bia", "Anyway, we're happy you're here. It's your turn!", "Enfim, a gente está feliz que você veio. É a sua vez!"),
        ], 2),
    SIT("t9l2-d2", "O e-mail de desculpas",
        "A Bia não foi ao churrasco da Linda no domingo, 24 de outubro. Ela manda um e-mail para a vizinha. Ouça a leitura.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in EMAIL], 2),
]

VOCAB = [
    V("v2-reason", "reason", "motivo, razão", "substantivo", "ˈriːzən", "t9l2-s11", note="*The reason is…* / *for this reason*."),
    V("v2-excuse", "excuse", "desculpa (justificativa)", "substantivo", "ɪkˈskjuːs", "t9l2-s10",
      note="Substantivo com *s* sem vibração: \"iks-KIÚS\". No verbo *Excuse me*, soa *z*."),
    V("v2-unfortunately", "unfortunately", "infelizmente", "advérbio", "ʌnˈfɔːrtʃənətli", "t9l2-s7", note="Para dar uma notícia ruim. O contrário é *fortunately* (felizmente)."),
    V("v2-actually", "actually", "na verdade", "advérbio", "ˈæktʃuəli", "t9l2-s6",
      note="**Falso amigo:** não é \"atualmente\" (*now*, *these days*). *Actually* corrige ou acrescenta uma informação."),
    V("v2-anyway", "anyway", "enfim, de qualquer jeito", "advérbio", "ˈeniweɪ", "t9l2-s8", note="Para mudar de assunto ou encerrar: *Anyway, let's have coffee.*"),
    V("v2-forgive", "forgive", "perdoar", "verbo", "fərˈɡɪv", "t9l2-s9", note="Irregular: *forgive – forgave – forgiven*. *Please forgive me.*"),
]

GRAMMAR = [
    G("g-desculpas", "Pedir desculpas: Sorry I'm late", 5, [
        T("Jeitos de pedir desculpas:\n\n"
          "- **Sorry I'm late.** (pelo atraso)\n"
          "- **I'm sorry I** + passado: *I'm sorry I didn't come to your barbecue.*\n"
          "- **Sorry for** + **-ing**: *Sorry for being late.*\n\n"
          "Para dar uma notícia ruim com educação: **I'm afraid…** (= infelizmente / receio que): *I'm afraid I can't come.*"),
        EX("t9l2-s1"), EX("t9l2-s4"), EX("t9l2-s5"), EX("t9l2-s12"),
        WARN("✗ *Sorry for be late.* → ✓ *Sorry I'm late.* / *Sorry for being late.*"),
        TIP("Para aceitar uma desculpa: *That's OK. / Don't worry about it. / No problem.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-so-because", "So × because", 5, [
        T("**Because** apresenta a **causa** (o porquê). **So** apresenta o **resultado** (então, por isso):\n\n"
          "- *I walked **because** I missed the bus.* (causa)\n"
          "- *I missed the bus, **so** I walked.* (resultado)\n\n"
          "Antes de *so*, normalmente vai uma vírgula."),
        TB(["Causa", "Resultado"],
           [["because I missed the bus", "so I walked"], ["because I had to work", "so I was at the office"]]),
        EX("t9l2-s2"), EX("t9l2-s3"),
        WARN("**Falso amigo:** *actually* = na verdade, não \"atualmente\".\n\n✗ *Actually, I live in Chicago* (querendo dizer \"atualmente\") → ✓ *Now I live in Chicago.*"),
    ], practice=["e4", "e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Peça desculpas pelo atraso.", "Escolha a frase certa.", ["Sorry I'm late.", "Sorry for be late.", "Sorry I late."], 0,
       "*Sorry I'm late* ou *Sorry for being late*."),
    FB("e2", "grammar", "Complete.", "Sorry for [[1]] late.", [["being"]], "*Sorry for* + **-ing**."),
    MC("e3", "grammar", "Dê a notícia ruim com educação.", "___ I can't come.", ["I'm afraid", "I'm scared", "I afraid"], 0, "*I'm afraid* = infelizmente, receio que."),
    MC("e4", "grammar", "Complete com o resultado.", "I missed the bus, ___ I walked.", ["so", "because", "but"], 0, "Resultado: **so**."),
    MC("e5", "grammar", "Complete com a causa.", "I walked ___ I missed the bus.", ["because", "so", "and"], 0, "Causa: **because**."),
    MC("e6", "vocabulary", "O que significa *actually*?", "Actually, I forgot my phone.", ["na verdade", "atualmente", "infelizmente"], 0,
       "Falso amigo: *actually* = na verdade."),
    MC("e7", "vocabulary", "O que significa *unfortunately*?", "Unfortunately, I had to work.", ["infelizmente", "felizmente", "finalmente"], 0,
       "*Unfortunately* = infelizmente."),
    MC("e8", "reading", "Leia o e-mail da Bia e responda.", "Why didn't Bia go to the barbecue?", ["She had to finish a project.", "She was sick.", "She missed the bus."], 0,
       passage=PASSAGE_EMAIL, expl="*Unfortunately, I had to finish a big project for work.*"),
    MC("e9", "reading", "Leia o e-mail da Bia e responda.", "What does Bia want to do this weekend?", ["Have coffee with Linda.", "Go to a barbecue.", "Work at the office."], 0,
       passage=PASSAGE_EMAIL, expl="*Anyway, why don't we have coffee this weekend?*"),
    ORD("e10", "Monte a frase: \"Perdi o ônibus, então vim a pé.\"", sentence="t9l2-s2", distractors=["because"]),
    LS("e11", "Qual frase você ouviu?", "t9l2-s4", "choose_text",
       ["I'm afraid I can't come.", "I'm afraid I can come.", "I'm sorry I can't come."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l2-s1", "dictation", accept=["Sorry I'm late."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t9-l2", TOPIC, "Desculpa, é que…",
    "Pedir desculpas (Sorry I'm late, I'm sorry I…, I'm afraid…), so × because, o falso amigo actually e um e-mail de desculpas.",
    ["Pedir desculpas e dar o motivo", "Usar so para resultado e because para causa",
     "Usar actually, unfortunately e anyway", "Entender um e-mail de desculpas"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
