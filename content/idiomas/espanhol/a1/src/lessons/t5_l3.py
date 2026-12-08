from common import *

FORMS = forms(
    irregular("pedir", "e>i"), irregular("repetir", "e>i"), irregular("servir", "e>i"),
    irregular("seguir", "e>i", "sigo"), irregular("vestirse", "e>i", reflexive=True),
) + " más"

vocabulary = [
    V("v-pedir", "pedir (e>i)", "pedir (algo)", "verbo", "/peˈdiɾ/", ["s1"],
      note=f"Presente: {conj('pedir', 'e>i')}. Pedir é pedir uma coisa; fazer uma pergunta é preguntar."),
    V("v-repetir", "repetir (e>i)", "repetir", "verbo", "/repeˈtiɾ/", ["s4"],
      note=f"Presente: {conj('repetir', 'e>i')}. O infinitivo continua com e: ¿Puedes repetir?"),
    V("v-servir", "servir (e>i)", "servir", "verbo", "/seɾˈbiɾ/", ["s5"],
      note=f"Presente: {conj('servir', 'e>i')}."),
    V("v-seguir", "seguir (e>i; yo sigo)", "seguir; continuar", "verbo", "/seˈɡiɾ/", ["s6"],
      note=f"Presente: {conj('seguir', 'e>i', 'sigo')}. Na 1ª pessoa o u some: sigo (✗ siguo)."),
    V("v-vestirse", "vestirse (e>i)", "vestir-se", "verbo", "/besˈtiɾse/", ["s8"],
      note=f"Presente: {conj('vestirse', 'e>i', reflexive=True)}."),
    V("v-preguntar", "preguntar", "perguntar", "verbo", "/pɾeɡunˈtaɾ/", ["s9"],
      note="Regular: pregunto, preguntas, pregunta… Sem o r do português: pre-gun-tar."),
    V("v-pregunta", "la pregunta", "a pergunta", "subst. f.", "/la pɾeˈɡunta/", ["s10"]),
    V("v-respuesta", "la respuesta", "a resposta", "subst. f.", "/la resˈpwesta/", ["s11"],
      note="Com ue: res-**pues**-ta."),
    V("v-responder", "responder", "responder", "verbo", "/responˈdeɾ/", ["s12"], note="Regular: respondo, respondes…"),
    V("v-otra-vez", "otra vez", "outra vez; de novo", "expressão", "/ˈotɾa ˈbeθ/", ["s13"],
      note="Vez com z: /beθ/ na Espanha."),
    V("v-despacio", "despacio", "devagar", "adv.", "/desˈpaθjo/", ["s3"],
      note="¿Puedes hablar más despacio? = Você pode falar mais devagar?"),
]

grammar = [
    G("g1", "Os verbos e > i", [
        TXT("Um terceiro grupo, só de verbos em **-ir**, troca o **e** do radical por **i**, nas mesmas quatro "
            "pessoas: yo, tú, él e ellos."),
        TAB(["Pessoa", "pedir", "seguir"], [
            ["yo", "pido", "sigo"],
            ["tú", "pides", "sigues"],
            ["él, ella, usted", "pide", "sigue"],
            ["nosotros, nosotras", "pedimos", "seguimos"],
            ["vosotros, vosotras", "pedís", "seguís"],
            ["ellos, ellas, ustedes", "piden", "siguen"],
        ]),
        TXT("Seguem o modelo **repetir** (repito), **servir** (sirvo) e **vestirse** (me visto). **Seguir** tem um "
            "detalhe de escrita: na 1ª pessoa é **sigo**, sem o u, porque o som /ɡ/ já está garantido antes do o."),
        EX("s1"), EX("s5"), EX("s8"), EX("s15"),
        WARN("✗ Pedo la cena. → ✓ Pido la cena.\n\n"
             "✗ Nosotros pidimos la cena. → ✓ Nosotros pedimos la cena.\n\n"
             "✗ Seguo recto. → ✓ Sigo recto."),
        TIP("Pronúncia: aqui não há ditongo, só a troca de vogal: **pi**-do, re-**pi**-to. Atenção à tônica: "
            "**pi**-den, mas pe-**dís**, com acento gráfico."),
    ], practice=["e1", "e3", "e4", "e13"], minutes=6),
    G("g2", "Quando você não entende", [
        TXT("As frases que salvam qualquer conversa:\n\n"
            "- **No entiendo.**\n"
            "- **¿Puedes repetir, por favor?** (com usted: **¿Puede repetir?**)\n"
            "- **¿Puedes hablar más despacio?**\n"
            "- **Otra vez, por favor.**"),
        EX("s2"), EX("s3"), EX("s13"),
        TXT("E não confunda: **pedir** é pedir uma coisa (Pido la cena), **preguntar** é fazer uma pergunta "
            "(Pregunto la dirección). A pergunta é **la pregunta**; a resposta é **la respuesta**, e responder é "
            "**responder**."),
        EX("s4"), EX("s9"), EX("s10"), EX("s11"), EX("s12"),
        WARN("✗ Pregunto la cena. → ✓ Pido la cena.\n\n"
             "✗ ¿Puedes repitir? → ✓ ¿Puedes repetir?"),
    ], practice=["e5", "e6", "e7", "e8"], minutes=5),
    G("g3", "Seguir nas direções", [
        TXT("Para continuar um caminho, use **seguir**: **Sigues la calle y giras a la derecha.** **Sigo recto "
            "hasta la plaza.** Junte com o que você viu no T3: girar, cruzar, a la derecha, a la izquierda."),
        EX("s6"), EX("s7"), EX("s14"),
    ], practice=["e2", "e9"], minutes=3),
]

sentences = [
    S("s1", "Los viernes pedimos la cena.", "Às sextas pedimos o jantar."),
    S("s2", "¿Puedes repetir, por favor?", "Você pode repetir, por favor?"),
    S("s3", "¿Puedes hablar más despacio?", "Você pode falar mais devagar?"),
    S("s4", "Repito la pregunta.", "Repito a pergunta."),
    S("s5", "Mateo sirve la cena en el bar.", "O Mateo serve o jantar no bar."),
    S("s6", "Sigues la calle y giras a la derecha.", "Você segue a rua e vira à direita."),
    S("s7", "Sigo recto hasta la plaza.", "Sigo reto até a praça."),
    S("s8", "Me visto en cinco minutos.", "Eu me visto em cinco minutos."),
    S("s9", "Pregunto la dirección en la farmacia.", "Pergunto o endereço na farmácia."),
    S("s10", "No entiendo la pregunta.", "Não entendo a pergunta."),
    S("s11", "¿Cuál es la respuesta?", "Qual é a resposta?"),
    S("s12", "Lucía responde en inglés.", "A Lucía responde em inglês."),
    S("s13", "Otra vez, por favor.", "Outra vez, por favor."),
    S("s14", "Seguimos recto y cruzamos la plaza.", "Seguimos reto e atravessamos a praça."),
    S("s15", "¿Qué pides en el bar?", "O que você pede no bar?"),
]

situations = [
    SIT("d1", "Mais devagar, por favor",
        "Quarta à tarde. O Thiago quer ir ao museu e pergunta o caminho ao Mateo, na porta do bar.",
        ["thiago", "mateo"], [
            L("d1-1", "thiago", "Mateo, ¿dónde está el museo?", "Mateo, onde fica o museu?"),
            L("d1-2", "mateo", "Sigues la calle, giras a la derecha y cruzas la plaza.",
              "Você segue a rua, vira à direita e atravessa a praça."),
            L("d1-3", "thiago", "Perdona, no entiendo. ¿Puedes repetir, por favor?",
              "Desculpa, não entendo. Você pode repetir, por favor?",
              note="O Thiago quase disse ✗ ¿Puedes repitir? O infinitivo é repetir; só repito, repites, repite e repiten mudam."),
            L("d1-4", "mateo", "Sí. Sigues la calle y giras a la derecha.", "Claro. Você segue a rua e vira à direita."),
            L("d1-5", "thiago", "¿Puedes hablar más despacio?", "Você pode falar mais devagar?"),
            L("d1-6", "mateo", "Sigues recto. Después, a la derecha.", "Você segue reto. Depois, à direita."),
            L("d1-7", "mateo", "Después cruzas la plaza. El museo está a la izquierda.",
              "Depois você atravessa a praça. O museu fica à esquerda."),
            L("d1-8", "thiago", "¡Muchas gracias, Mateo!", "Muito obrigado, Mateo!"),
        ], minutes=3),
    SIT("d2", "Perguntas para a Lucía",
        "Quarta, sete da manhã. A Lucía chega do plantão da noite no hospital, e o Thiago, que acordou cedo, quer saber como é o trabalho dela.",
        ["thiago", "lucia"], [
            L("d2-1", "thiago", "Lucía, tengo una pregunta.", "Lucía, tenho uma pergunta."),
            L("d2-2", "lucia", "Sí. ¿Cuál es la pregunta?", "Pode falar. Qual é a pergunta?"),
            L("d2-3", "thiago", "En el hospital, ¿sirves la cena?", "No hospital, você serve o jantar?",
              note="O Thiago quase disse ✗ ¿Serves la cena? Servir muda para sirves."),
            L("d2-4", "lucia", "No, no sirvo la cena. Soy enfermera.", "Não, eu não sirvo o jantar. Sou enfermeira."),
            L("d2-5", "thiago", "¿Y qué pedís vosotros por la noche?", "E o que vocês pedem à noite?"),
            L("d2-6", "lucia", "A veces pedimos la cena en el bar de Mateo.", "Às vezes pedimos o jantar no bar do Mateo."),
            L("d2-7", "thiago", "Otra pregunta: ¿te vistes en el hospital?", "Outra pergunta: você se troca no hospital?"),
            L("d2-8", "lucia", "Sí, me visto en el hospital. ¡Y ahora, a la cama!", "Sim, me troco no hospital. E agora, cama!"),
        ], minutes=3),
]

exercises = [
    FB("e1", "grammar", "Complete com o verbo pedir (nosotros).", "Los viernes [[a]] la cena.", {"a": ["pedimos"]}),
    FB("e2", "grammar", "Complete com o verbo seguir (tú).", "[[a]] la calle y giras a la derecha.", {"a": ["Sigues"]}),
    FB("e3", "grammar", "Complete com o verbo vestirse (yo).", "Me [[a]] en cinco minutos.", {"a": ["visto"]}),
    MC("e4", "grammar", "Em qual forma o e NÃO vira i?", "pedir", ["pedimos", "pides", "piden"], 0,
       "Nosotros e vosotros ficam com o e do infinitivo: pedimos, pedís."),
    MC("e5", "grammar", "Escolha a frase certa: \"Peço o jantar às nove.\"", "Peço o jantar às nove.",
       ["Pido la cena a las nueve.", "Pedo la cena a las nueve.", "Pregunto la cena a las nueve."], 0,
       "Pedir muda para pido. Preguntar é só para perguntas."),
    MC("e6", "vocabulary", "Você não entendeu o que o Mateo disse. O que você fala?", "No entiendo.",
       ["¿Puedes repetir, por favor?", "¿Puedes pedir, por favor?", "¿Puedes servir, por favor?"], 0),
    FB("e7", "vocabulary", "Complete: \"Você pode falar mais devagar?\"", "¿Puedes hablar más [[a]]?",
       {"a": ["despacio"]}),
    MC("e8", "vocabulary", "Qual palavra forma par com la pregunta?", "la pregunta",
       ["la respuesta", "la cuenta", "la repetición"], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "s6", "choose_text",
        ["Sigues la calle y giras a la derecha.", "Sigues la calle y giras a la izquierda.",
         "Sigo la calle y giro a la derecha."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s3", "choose_translation",
        ["Você pode falar mais devagar?", "Você pode falar mais alto?", "Você pode repetir mais uma vez?"], 0),
    ORD("e11", "Monte a frase.", "s9"),
    LIS("e12", "Ouça e escreva a pergunta.", "s2", "dictation", accept=["¿Puedes repetir, por favor?"]),
    MC("e13", "grammar", "Qual forma completa? \"Mateo ___ la cena en el bar.\"", "Mateo ___ la cena en el bar.",
       ["sirve", "serve", "servie"], 0, "Servir é e > i: sirve."),
]

LESSON = LESSON(
    "basico-t5-l3", "basico-t5", "Pedir e repetir: e > i",
    "Os verbos que trocam e por i, as frases para quando você não entende e seguir nas direções.",
    ["Conjugar os verbos e > i no presente", "Pedir para repetir e para falar mais devagar",
     "Diferenciar pedir e preguntar", "Dar e entender direções com seguir"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
