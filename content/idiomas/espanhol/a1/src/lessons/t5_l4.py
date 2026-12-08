from common import *

FORMS = forms(
    irregular("hacer", yo="hago"), irregular("salir", yo="salgo"), irregular("poner", yo="pongo"),
    irregular("traer", yo="traigo"), irregular("conocer", yo="conozco"), irregular("saber", yo="sé"),
    irregular("ver", yo="veo"), irregular("dar", yo="doy"),
)

vocabulary = [
    V("v-hacer", "hacer (yo hago)", "fazer", "verbo", "/aˈθeɾ/", ["s1"],
      note=f"Presente: {conj('hacer', yo='hago')}. Só a 1ª pessoa é irregular."),
    V("v-salir", "salir (yo salgo)", "sair", "verbo", "/saˈliɾ/", ["s2"],
      note=f"Presente: {conj('salir', yo='salgo')}. Sair de um lugar: salir de casa."),
    V("v-poner", "poner (yo pongo)", "pôr; colocar; ligar (rádio, música)", "verbo", "/poˈneɾ/", ["s11"],
      note=f"Presente: {conj('poner', yo='pongo')}. Pongo la radio = ligo o rádio."),
    V("v-traer", "traer (yo traigo)", "trazer", "verbo", "/tɾaˈeɾ/", ["s4"],
      note=f"Presente: {conj('traer', yo='traigo')}."),
    V("v-conocer", "conocer (yo conozco)", "conhecer", "verbo", "/konoˈθeɾ/", ["s5"],
      note=f"Presente: {conj('conocer', yo='conozco')}. Pessoas e lugares: Conozco a Carmen. Conozco Madrid."),
    V("v-saber", "saber (yo sé)", "saber", "verbo", "/saˈbeɾ/", ["s7"],
      note=f"Presente: {conj('saber', yo='sé')}. Sé, com acento, é do verbo saber; se, sem acento, é o pronome."),
    V("v-ver", "ver (yo veo)", "ver; assistir (TV)", "verbo", "/ˈbeɾ/", ["s9"],
      note=f"Presente: {conj('ver', yo='veo')}. Ver la televisión = assistir televisão."),
    V("v-dar", "dar (yo doy)", "dar", "verbo", "/ˈdaɾ/", ["s10"],
      note=f"Presente: {conj('dar', yo='doy')}. Dar las gracias = agradecer."),
    V("v-ciudad", "la ciudad", "a cidade", "subst. f.", "/la θjuˈdad/", ["s5"],
      note="Termina em -dad, como quase todas as palavras do português em -dade: la ciudad, la universidad."),
    V("v-musica", "la música", "a música", "subst. f.", "/la ˈmusika/", ["s12"]),
    V("v-radio", "la radio", "o rádio", "subst. f.", "/la ˈradjo/", ["s11"],
      note="Feminino na Espanha: la radio. Em boa parte da América, o aparelho é el radio."),
    V("v-poner-la-mesa", "poner la mesa", "pôr a mesa", "expressão", "/poˈneɾ la ˈmesa/", ["s3"],
      forms=["pongo la mesa", "pones la mesa", "pone la mesa"], note="O verbo conjuga normalmente: pongo la mesa, pones la mesa…"),
]

grammar = [
    G("g1", "O yo irregular", [
        TXT("Estes verbos só são irregulares na **1ª pessoa (yo)**. Do tú em diante, conjugam como regulares: "
            "hago, **haces, hace, hacemos, hacéis, hacen**."),
        TAB(["Infinitivo", "yo", "tú"], [
            ["hacer", "hago", "haces"],
            ["salir", "salgo", "sales"],
            ["poner", "pongo", "pones"],
            ["traer", "traigo", "traes"],
            ["conocer", "conozco", "conoces"],
            ["saber", "sé", "sabes"],
            ["ver", "veo", "ves"],
            ["dar", "doy", "das"],
        ]),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s15"),
        WARN("✗ Haco los deberes. → ✓ Hago los deberes.\n\n"
             "✗ Salo de casa a las ocho. → ✓ Salgo de casa a las ocho.\n\n"
             "✗ Sabo hablar inglés. → ✓ Sé hablar inglés.\n\n"
             "✗ Faço / ✗ Ponho / ✗ Sei: é português."),
        TIP("Pronúncia: em **hago**, o h é mudo e o g é suave: /ˈaɡo/. Em **conozco**, o z e o c soam /θ/ e /k/: "
            "/koˈnoθko/. Em **sé** e **doy**, a palavra tem uma sílaba só."),
    ], practice=["e1", "e2", "e3", "e8"], minutes=6),
    G("g2", "Saber × conocer", [
        TXT("Os dois são conhecer/saber em português, mas dividem o trabalho:\n\n"
            "- **saber**: informação e habilidade. **No sé dónde está el museo.** **Sé hablar inglés** (saber + "
            "infinitivo = saber fazer).\n"
            "- **conocer**: pessoas, lugares, coisas que você já viu ou experimentou. **No conozco la ciudad.** "
            "**¿Conoces a doña Carmen?**"),
        EX("s5"), EX("s6"), EX("s7"), EX("s8"), EX("s16"),
        WARN("✗ ¿Sabes a doña Carmen? → ✓ ¿Conoces a doña Carmen?\n\n"
             "✗ ¿Sabes Madrid? → ✓ ¿Conoces Madrid?\n\n"
             "✗ Conozco hablar inglés. → ✓ Sé hablar inglés."),
    ], practice=["e4", "e5", "e9"], minutes=5),
    G("g3", "A a pessoal", [
        TXT("Quando quem recebe a ação é uma **pessoa**, o espanhol coloca **a** antes dela: **Veo a Lucía.** "
            "**Conozco a doña Carmen.** **Llamo a mi madre.** Com lugares e coisas, não: **Conozco Madrid.** "
            "**Veo la televisión.** E a + el vira **al**: Conozco al padre de Javier."),
        EX("s13"), EX("s14"), EX("s17"), EX("s9"),
        WARN("✗ Conozco doña Carmen. → ✓ Conozco a doña Carmen.\n\n"
             "✗ Veo Lucía en la cocina. → ✓ Veo a Lucía en la cocina.\n\n"
             "✗ Conozco a Madrid. → ✓ Conozco Madrid."),
        TIP("Com **tener**, não há a pessoal: **Tengo dos hermanos.**"),
    ], practice=["e6", "e7", "e11"], minutes=4),
]

sentences = [
    S("s1", "Hago los deberes por la noche.", "Faço a lição de casa à noite."),
    S("s2", "Salgo de casa a las ocho.", "Saio de casa às oito."),
    S("s3", "Pongo la mesa a las nueve.", "Ponho a mesa às nove."),
    S("s4", "Mañana traigo las fotos.", "Amanhã trago as fotos."),
    S("s5", "No conozco la ciudad.", "Não conheço a cidade."),
    S("s6", "¿Conoces a doña Carmen?", "Você conhece a dona Carmen?"),
    S("s7", "No sé dónde está el museo.", "Não sei onde fica o museu."),
    S("s8", "Sé hablar inglés.", "Sei falar inglês."),
    S("s9", "Veo la televisión por la noche.", "Assisto televisão à noite."),
    S("s10", "Doy las gracias a Mateo.", "Agradeço ao Mateo."),
    S("s11", "Pongo la radio por la mañana.", "Ligo o rádio de manhã."),
    S("s12", "Mateo estudia música.", "O Mateo estuda música."),
    S("s13", "Veo a Lucía en la cocina.", "Vejo a Lucía na cozinha."),
    S("s14", "Conozco Madrid y Toledo.", "Conheço Madrid e Toledo."),
    S("s15", "¿Qué haces el sábado?", "O que você faz no sábado?"),
    S("s16", "¿Sabes dónde vive doña Carmen?", "Você sabe onde a dona Carmen mora?"),
    S("s17", "Llamo a mi madre los domingos.", "Ligo para a minha mãe aos domingos."),
]

situations = [
    SIT("d1", "Você conhece a doña Carmen?",
        "Quinta à noite, no bar. O Mateo quer saber se o Thiago já conhece o bairro e as pessoas.",
        ["mateo", "thiago"], [
            L("d1-1", "mateo", "Thiago, ¿conoces el barrio?", "Thiago, você conhece o bairro?"),
            L("d1-2", "thiago", "No. No conozco la ciudad.", "Não. Não conheço a cidade.",
              note="O Thiago quase disse ✗ No conoço. A 1ª pessoa de conocer é conozco."),
            L("d1-3", "mateo", "¿Y conoces a doña Carmen?", "E você conhece a dona Carmen?"),
            L("d1-4", "thiago", "¿Doña Carmen? No sé quién es.", "Dona Carmen? Não sei quem é."),
            L("d1-5", "mateo", "Es una amiga de Júlia. Vive en su calle.", "É uma amiga da Júlia. Mora na rua dela."),
            L("d1-6", "thiago", "¿Y tú conoces a su familia?", "E você conhece a família dela?"),
            L("d1-7", "mateo", "Sí, conozco a su nieto Pablo.", "Sim, conheço o neto dela, o Pablo."),
            L("d1-8", "mateo", "Los sábados por la tarde, Pablo y Marta ven a su abuela.",
              "Aos sábados à tarde, o Pablo e a Marta veem a avó."),
            L("d1-9", "thiago", "¿Y qué haces tú el sábado?", "E o que você faz no sábado?"),
            L("d1-10", "mateo", "Trabajo en el bar, como siempre.", "Trabalho no bar, como sempre."),
        ], minutes=3),
    SIT("d2", "Sexta à noite em casa",
        "Sexta, nove da noite. A Júlia prepara o jantar e o Thiago ajuda.",
        ["julia", "thiago"], [
            L("d2-1", "julia", "Thiago, ¿pones la mesa, por favor?", "Thiago, você põe a mesa, por favor?"),
            L("d2-2", "thiago", "Sí, ahora pongo la mesa.", "Claro, agora ponho a mesa."),
            L("d2-3", "julia", "Gracias. Yo hago la cena.", "Obrigada. Eu faço o jantar."),
            L("d2-4", "thiago", "¿Pongo música?", "Ponho música?"),
            L("d2-5", "julia", "Prefiero la radio. ¿Sabes dónde está?", "Prefiro o rádio. Você sabe onde está?"),
            L("d2-6", "thiago", "Sí, sé dónde está: en el salón.", "Sei onde está: na sala.",
              note="O Thiago quase disse ✗ Sí, sei. A 1ª pessoa de saber é sé, com acento."),
            L("d2-7", "julia", "¿Y mañana qué haces?", "E amanhã, o que você faz?"),
            L("d2-8", "thiago", "Salgo. Quiero conocer la ciudad.", "Vou sair. Quero conhecer a cidade."),
        ], minutes=2),
]

exercises = [
    FB("e1", "grammar", "Complete com o verbo hacer (yo).", "[[a]] los deberes por la noche.", {"a": ["Hago"]}),
    FB("e2", "grammar", "Complete com o verbo salir (yo).", "[[a]] de casa a las ocho.", {"a": ["Salgo"]}),
    MC("e3", "grammar", "Qual é a 1ª pessoa de conocer?", "conocer", ["conozco", "conoco", "conoço"], 0),
    MC("e4", "grammar", "Escolha a frase certa: \"Você conhece a dona Carmen?\"", "Você conhece a dona Carmen?",
       ["¿Conoces a doña Carmen?", "¿Sabes a doña Carmen?", "¿Conoces doña Carmen?"], 0,
       "Pessoa é com conocer, e com a pessoal."),
    FB("e5", "grammar", "Complete com saber ou conocer (yo): \"Não sei onde fica o museu.\"",
       "No [[a]] dónde está el museo.", {"a": ["sé"]}, "Informação é com saber: sé, com acento."),
    MC("e6", "grammar", "Escolha a frase certa: \"Vejo a Lucía na cozinha.\"", "Vejo a Lucía na cozinha.",
       ["Veo a Lucía en la cocina.", "Veo Lucía en la cocina.", "Veo a la Lucía en la cocina."], 0,
       "Pessoa leva a pessoal: veo a Lucía."),
    MC("e7", "grammar", "Escolha a frase certa: \"Conheço Madrid e Toledo.\"", "Conheço Madrid e Toledo.",
       ["Conozco Madrid y Toledo.", "Conozco a Madrid y Toledo.", "Sé Madrid y Toledo."], 0,
       "Lugar é com conocer e sem a pessoal."),
    FB("e8", "grammar", "Complete com o verbo poner (tú).", "Thiago, ¿[[a]] la mesa, por favor?", {"a": ["pones"]}),
    LIS("e9", "Ouça e escolha o que foi dito.", "s16", "choose_text",
        ["¿Sabes dónde vive doña Carmen?", "¿Sabes dónde vive Marta?", "¿Sabes dónde está doña Carmen?"], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s14", "choose_translation",
        ["Conheço Madrid e Toledo.", "Sei onde ficam Madrid e Toledo.", "Moro em Madrid e em Toledo."], 0),
    ORD("e11", "Monte a frase.", "s13"),
    LIS("e12", "Ouça e escreva a pergunta.", "s15", "dictation", accept=["¿Qué haces el sábado?"]),
    MC("e13", "vocabulary", "\"Doy las gracias a Mateo\" quer dizer…", "Doy las gracias a Mateo.",
       ["Agradeço ao Mateo.", "Dou presentes ao Mateo.", "Dou parabéns ao Mateo."], 0),
    FB("e14", "vocabulary", "Complete com o que o Mateo estuda (a arte dos sons).", "Mateo estudia [[a]].",
       {"a": ["música"]}),
]

LESSON = LESSON(
    "basico-t5-l4", "basico-t5", "Hago, salgo, conozco",
    "Os verbos com yo irregular, saber × conocer e a a pessoal antes de pessoas.",
    ["Conjugar hacer, salir, poner, traer, conocer, saber, ver e dar", "Escolher entre saber e conocer",
     "Usar a a pessoal antes de pessoas", "Falar das tarefas da casa"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
