from common import *

FORMS = forms(
    irregular("querer", "e>ie"), irregular("preferir", "e>ie"), irregular("empezar", "e>ie"),
    irregular("cerrar", "e>ie"), irregular("pensar", "e>ie"), irregular("entender", "e>ie"),
    irregular("despertarse", "e>ie", reflexive=True),
)

vocabulary = [
    V("v-querer", "querer (e>ie)", "querer", "verbo", "/keˈɾeɾ/", ["s1"],
      note=f"Presente: {conj('querer', 'e>ie')}."),
    V("v-preferir", "preferir (e>ie)", "preferir", "verbo", "/pɾefeˈɾiɾ/", ["s3"],
      note=f"Presente: {conj('preferir', 'e>ie')}. A troca é no último e do radical: pre-fe-**rir** → pre-**fie**-ro."),
    V("v-empezar", "empezar (e>ie)", "começar", "verbo", "/empeˈθaɾ/", ["s5"],
      note=f"Presente: {conj('empezar', 'e>ie')}."),
    V("v-cerrar", "cerrar (e>ie)", "fechar", "verbo", "/θeˈraɾ/", ["s6"],
      note=f"Presente: {conj('cerrar', 'e>ie')}. Fechar é **cerrar**; la fecha é a data (T4-l6)."),
    V("v-pensar", "pensar (e>ie)", "pensar; achar (opinião)", "verbo", "/penˈsaɾ/", ["s13"],
      note=f"Presente: {conj('pensar', 'e>ie')}. Para opinar: **Pienso que…** = Acho que…"),
    V("v-entender", "entender (e>ie)", "entender", "verbo", "/entenˈdeɾ/", ["s7"],
      note=f"Presente: {conj('entender', 'e>ie')}. A frase de sobrevivência: **No entiendo.**"),
    V("v-despertarse", "despertarse (e>ie)", "acordar (do sono)", "verbo", "/despeɾˈtaɾse/", ["s9"],
      note=f"Presente: {conj('despertarse', 'e>ie', reflexive=True)}. Acordar (do sono) é despertarse ≠ "
           "acordarse, que é lembrar-se (T5-l2). E acordar, sem se, é combinar algo.",
      tags=FALSO_AMIGO),
    V("v-ahora", "ahora", "agora", "adv.", "/aˈoɾa/", ["s14"], note="O **h** é mudo: a-ho-ra soa /aˈoɾa/."),
    V("v-clase", "la clase", "a lição com professor (de inglês, de dança); a turma", "subst. f.", "/la ˈklase/", ["s5"],
      note="Tener clase = ter lição com professor: Tengo clase de inglés."),
    V("v-examen", "el examen", "a prova; o exame", "subst. m.", "/el ekˈsamen/", ["s12"], forms=["exámenes"],
      note="Plural com acento: los exámenes (a tônica continua no xa)."),
    V("v-deberes", "los deberes", "a lição de casa", "subst. m.", "/los deˈbeɾes/", ["s15"],
      note="Na Espanha, a lição de casa é **los deberes**, sempre no plural. Na América: la tarea."),
]

grammar = [
    G("g1", "Os verbos e > ie", [
        TXT("Alguns verbos trocam o **e** do radical por **ie** quando esse e é a sílaba tônica. Isso acontece em "
            "quatro pessoas: yo, tú, él e ellos. Em **nosotros** e **vosotros** a tônica vai para a terminação, e o "
            "verbo volta ao normal. As terminações são as de sempre."),
        TAB(["Pessoa", "querer", "preferir"], [
            ["yo", "quiero", "prefiero"],
            ["tú", "quieres", "prefieres"],
            ["él, ella, usted", "quiere", "prefiere"],
            ["nosotros, nosotras", "queremos", "preferimos"],
            ["vosotros, vosotras", "queréis", "preferís"],
            ["ellos, ellas, ustedes", "quieren", "prefieren"],
        ]),
        TXT("Seguem o mesmo modelo: **empezar** (empieza), **cerrar** (cierra), **pensar** (pienso), **entender** "
            "(entiendo) e **despertarse** (me despierto). No vocabulário, a marca **(e>ie)** avisa que o verbo muda."),
        EX("s5"), EX("s6"), EX("s7"), EX("s16"),
        WARN("✗ Quero descansar. → ✓ Quiero descansar.\n\n"
             "✗ Nosotros prefierimos el metro. → ✓ Nosotros preferimos el metro.\n\n"
             "✗ La tienda cerra a las nueve. → ✓ La tienda cierra a las nueve."),
        TIP("Pronúncia: o ditongo **ie** é uma sílaba só, e é ali que cai a força: **quie**-ro, **pien**-so, "
            "em-**pie**-za. Quando a força sai do radical (que-**re**-mos), o ditongo some."),
    ], practice=["e1", "e3", "e4", "e13"], minutes=6),
    G("g2", "Querer e preferir + infinitivo", [
        TXT("Para dizer o que você quer ou prefere fazer, use **querer** ou **preferir** + verbo no **infinitivo**, "
            "como em português: **Quiero descansar.** **Prefiero cenar en casa.** Com coisas, o substantivo vem "
            "direto: **Preferimos el metro.**"),
        PAT("querer / preferir + infinitivo", ("Quiero", "querer conjugado"), ("descansar", "infinitivo"),
            ("el domingo.", None)),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s17"),
        TIP("Para comparar duas opções: **¿Qué prefieres, el metro o el autobús?**"),
    ], practice=["e2", "e5", "e9"], minutes=5),
    G("g3", "Despertarse, a lição de casa e as provas", [
        TXT("Acordar (do sono) é **despertarse**, reflexivo como levantarse: **Me despierto a las seis y media.** "
            "**¿A qué hora te despiertas?**"),
        EX("s9"), EX("s10"), EX("s11"),
        WARN("✗ Me acordo a las siete. → ✓ Me despierto a las siete.\n\n"
             "Acordarse é lembrar-se (T5-l2). E acordar, sem se, é combinar: acordar un precio."),
        TXT("Para os estudos: **la clase** (a lição com professor), **el examen** (a prova) e **los deberes** "
            "(a lição de casa, sempre no plural). Para dar opinião: **Pienso que…** = Acho que…"),
        EX("s12"), EX("s13"), EX("s14"), EX("s15"),
    ], practice=["e6", "e7", "e8"], minutes=5),
]

sentences = [
    S("s1", "Quiero descansar el domingo.", "Quero descansar no domingo."),
    S("s2", "¿Quieres cenar en el bar de Mateo?", "Você quer jantar no bar do Mateo?"),
    S("s3", "Prefiero cenar en casa.", "Prefiro jantar em casa."),
    S("s4", "Preferimos el metro.", "Preferimos o metrô."),
    S("s5", "La clase empieza a las ocho.", "A lição começa às oito."),
    S("s6", "La tienda cierra a las nueve.", "A loja fecha às nove."),
    S("s7", "No entiendo el mapa.", "Não entendo o mapa."),
    S("s9", "Me despierto a las seis y media.", "Eu acordo às seis e meia."),
    S("s10", "¿A qué hora te despiertas?", "A que horas você acorda?"),
    S("s11", "Lucía se despierta muy temprano.", "A Lucía acorda muito cedo."),
    S("s12", "El examen es el jueves.", "A prova é na quinta."),
    S("s13", "Pienso que la tienda cierra a las diez.", "Acho que a loja fecha às dez."),
    S("s14", "Ahora tengo clase de inglés.", "Agora tenho lição de inglês."),
    S("s15", "Los jueves tengo muchos deberes.", "Às quintas tenho muita lição de casa."),
    S("s16", "¿Entendéis el español?", "Vocês entendem o espanhol?"),
    S("s17", "¿Qué prefieres, el metro o el autobús?", "O que você prefere, o metrô ou o ônibus?"),
]

situations = [
    SIT("d1", "Domingo de manhã na cozinha",
        "Domingo, 11 de outubro. É a primeira manhã do Thiago em Madrid. Ele dormiu no sofá e encontra a Lucía na cozinha.",
        ["lucia", "thiago"], [
            L("d1-1", "lucia", "¡Buenos días, Thiago! ¿Qué tal en el sofá?", "Bom dia, Thiago! Como foi no sofá?"),
            L("d1-2", "thiago", "Muy bien. Los domingos me despierto a las diez.", "Muito bem. Aos domingos eu acordo às dez.",
              note="O Thiago quase disse ✗ Me acordo a las diez. Acordar (do sono) é despertarse; acordarse é lembrar-se."),
            L("d1-3", "lucia", "¿Quieres desayunar?", "Quer tomar café da manhã?"),
            L("d1-4", "thiago", "Sí, gracias. ¿Y Júlia?", "Quero, obrigado. E a Júlia?"),
            L("d1-5", "lucia", "Está en su habitación. Estudia inglés.", "Está no quarto dela. Está estudando inglês."),
            L("d1-6", "thiago", "¿Hoy? ¿El domingo?", "Hoje? No domingo?"),
            L("d1-7", "lucia", "Sí. El jueves tiene un examen y tiene muchos deberes.",
              "Sim. Na quinta ela tem uma prova e tem muita lição de casa."),
            L("d1-8", "thiago", "¿Y tú? ¿Trabajas hoy?", "E você? Trabalha hoje?"),
            L("d1-9", "lucia", "Hoy no. Prefiero descansar en casa.", "Hoje não. Prefiro descansar em casa."),
        ], minutes=3),
    SIT("d2", "No escritório, a prova de inglês",
        "Segunda de manhã. Javier sabe que a Júlia tem prova de inglês na quinta.",
        ["javier", "julia"], [
            L("d2-1", "javier", "Júlia, ¿cuándo es tu examen de inglés?", "Júlia, quando é a sua prova de inglês?"),
            L("d2-2", "julia", "El jueves. La clase empieza a las ocho.", "Na quinta. A lição começa às oito."),
            L("d2-3", "javier", "¿Entiendes bien a la profesora?", "Você entende bem a professora?"),
            L("d2-4", "julia", "Sí. A veces no entiendo.", "Sim. Às vezes não entendo."),
            L("d2-5", "javier", "¿Quieres comer temprano el jueves?", "Quer almoçar cedo na quinta?"),
            L("d2-6", "julia", "Sí, prefiero comer a la una.", "Sim, prefiro almoçar à uma."),
            L("d2-7", "javier", "Muy bien. Y el jueves la oficina cierra a las seis.", "Muito bem. E na quinta o escritório fecha às seis."),
        ], minutes=2),
]

exercises = [
    FB("e1", "grammar", "Complete com o verbo querer: \"Eu quero descansar no domingo.\"",
       "[[a]] descansar el domingo.", {"a": ["Quiero"]}),
    FB("e2", "grammar", "Complete com o verbo preferir: \"Prefiro jantar em casa.\"",
       "[[a]] cenar en casa.", {"a": ["Prefiero"]}),
    FB("e3", "grammar", "Complete com o verbo empezar.", "¿A qué hora [[a]] la clase?", {"a": ["empieza"]}),
    MC("e4", "grammar", "Em qual forma o e NÃO vira ie?", "querer", ["queremos", "quieres", "quieren"], 0,
       "Em nosotros e vosotros a tônica está na terminação (que-re-mos), e o radical fica como no infinitivo."),
    MC("e5", "grammar", "Escolha a frase certa: \"A loja fecha às nove.\"", "A loja fecha às nove.",
       ["La tienda cierra a las nueve.", "La tienda cerra a las nueve.", "La tienda fecha a las nueve."], 0,
       "Fechar é cerrar, que muda para cierra. ✗ fecha é a data (la fecha)."),
    MC("e6", "vocabulary", "Falso amigo: \"Me despierto a las siete\" quer dizer…", "Me despierto a las siete.",
       ["Eu acordo às sete.", "Eu me lembro às sete.", "Eu combino às sete."], 0,
       "Despertarse é acordar do sono. Acordarse é lembrar-se."),
    MC("e7", "vocabulary", "Como se diz em espanhol: \"Eu acordo às sete\"?", "Eu acordo às sete.",
       ["Me despierto a las siete.", "Me acordo a las siete.", "Despierto a las siete."], 0,
       "✗ Me acordo é portunhol. E despertarse é reflexivo: me despierto."),
    FB("e8", "vocabulary", "Complete: \"Às quintas tenho muita lição de casa.\"",
       "Los jueves tengo muchos [[a]].", {"a": ["deberes"]}),
    LIS("e9", "Ouça e escolha o que foi dito.", "s2", "choose_text",
        ["¿Quieres cenar en el bar de Mateo?", "¿Prefieres cenar en el bar de Mateo?", "¿Quieres comer en el bar de Mateo?"], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s14", "choose_translation",
        ["Agora tenho lição de inglês.", "Hoje tenho prova de inglês.", "Agora estudo inglês em casa."], 0),
    ORD("e11", "Monte a frase.", "s13"),
    LIS("e12", "Ouça e escreva a pergunta.", "s10", "dictation", accept=["¿A qué hora te despiertas?"]),
    MC("e13", "grammar", "Qual forma completa? \"Nosotros ___ el metro.\"", "Nosotros ___ el metro.",
       ["preferimos", "prefierimos", "prefieren"], 0, "Nosotros não muda: preferimos."),
]

LESSON = LESSON(
    "basico-t5-l1", "basico-t5", "Querer e preferir: e > ie",
    "Os verbos que trocam e por ie, querer e preferir + infinitivo e o falso amigo despertarse.",
    ["Conjugar os verbos e > ie no presente", "Dizer o que você quer e prefere fazer",
     "Falar de lições, provas e lição de casa", "Usar despertarse para acordar do sono"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
