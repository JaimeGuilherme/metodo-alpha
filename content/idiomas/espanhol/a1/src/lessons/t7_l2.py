from common import *

FORMS = ""

vocabulary = [
    V("v-deporte", "el deporte", "o esporte", "subst. m.", "/el deˈpoɾte/", ["s4"],
      note="Praticar esporte: hacer deporte."),
    V("v-futbol", "el fútbol", "o futebol", "subst. m.", "/el ˈfutbol/", ["s1"],
      note="Com acento no ú: fút-bol. Na Espanha, jugar al fútbol; em boa parte da América, jugar fútbol."),
    V("v-baloncesto", "el baloncesto", "o basquete", "subst. m.", "/el balonˈθesto/", ["s3"],
      note="Na América também se diz el básquetbol."),
    V("v-tenis", "el tenis", "o tênis (esporte)", "subst. m.", "/el ˈtenis/", ["s2"],
      note="O tênis de calçar é outra palavra: las zapatillas."),
    V("v-nadar", "nadar", "nadar", "verbo", "/naˈdaɾ/", ["s5"]),
    V("v-correr", "correr", "correr", "verbo", "/koˈreɾ/", ["s6"], note="Com rr forte: co-rrer."),
    V("v-gimnasio", "el gimnasio", "a academia (de ginástica)", "subst. m.", "/el ximˈnasjo/", ["s7"],
      note="Onde se faz musculação é el gimnasio (ou el gym, informal)."),
    V("v-tocar", "tocar", "tocar (instrumento); tocar (com a mão)", "verbo", "/toˈkaɾ/", ["s8"],
      note="Regular: toco, tocas, toca… Instrumento é com tocar e artigo: toco la guitarra."),
    V("v-guitarra", "la guitarra", "o violão; a guitarra", "subst. f.", "/la ɡiˈtara/", ["s8"],
      note="O violão é la guitarra; a guitarra elétrica é la guitarra eléctrica."),
    V("v-piano", "el piano", "o piano", "subst. m.", "/el ˈpjano/", ["s9"]),
    V("v-academia", "la academia", "a escola particular (de idiomas, de música, de dança)", "subst. f.",
      "/la akaˈdemja/", ["s10"],
      note="La academia é a escola particular (de idiomas, de música, de dança) ≠ academia de ginástica, que em espanhol é el gimnasio.",
      tags=FALSO_AMIGO),
    V("v-tiempo-libre", "el tiempo libre", "o tempo livre", "subst. m.", "/el ˈtjempo ˈlibɾe/", ["s11"]),
]

grammar = [
    G("g1", "Jugar al fútbol, hacer deporte", [
        TXT("Para esportes com bola e jogos, use **jugar a** + artigo: **jugar al fútbol** (a + el = al), **jugar al "
            "tenis**, **jugar al baloncesto**. Jugar é u > ue (T5): juego, juegas, juega. Para atividade física em geral: "
            "**hacer deporte**. E alguns esportes são verbos: **nadar**, **correr**."),
        EX("s1"), EX("s2"), EX("s4"), EX("s6"), EX("s13"),
        WARN("✗ Juego fútbol. → ✓ Juego al fútbol (na Espanha).\n\n"
             "✗ Jogo futebol. → ✓ Juego al fútbol.\n\n"
             "Na América, jugar fútbol, sem al, também é comum."),
        TIP("Entonação: na pergunta de sim ou não, a voz sobe no fim: **¿Juegas al tenis?** ↗. Na pergunta com palavra "
            "interrogativa, ela desce: **¿Qué haces en tu tiempo libre?** ↘."),
    ], practice=["e1", "e3", "e8"], minutes=5),
    G("g2", "Tocar um instrumento", [
        TXT("Instrumento musical é com **tocar** + artigo, sem preposição: **toco la guitarra**, **¿tocas el piano?** "
            "Jugar fica para esportes e jogos."),
        EX("s8"), EX("s9"), EX("s12"),
        WARN("✗ Juego la guitarra. → ✓ Toco la guitarra.\n\n"
             "✗ Toco a la guitarra. → ✓ Toco la guitarra."),
    ], practice=["e2", "e7", "e13"], minutes=3),
    G("g3", "Tempo livre: a academia e o gimnasio", [
        TXT("Para perguntar dos passatempos: **¿Qué haces en tu tiempo libre?** Cuidado com o falso amigo: **la "
            "academia** é a escola particular (de idiomas, de música, de dança); a academia de ginástica é **el "
            "gimnasio**."),
        EX("s7"), EX("s10"), EX("s11"), EX("s14"),
        WARN("✗ Voy a la academia para correr. → ✓ Voy al gimnasio.\n\n"
             "Júlia estudia inglés en una academia: numa escola de idiomas, não numa academia de ginástica."),
        CULT("O futebol é a paixão nacional, mas o **baloncesto** também enche ginásios na Espanha. Em Madrid, muita gente "
             "corre no Retiro e no parque Madrid Río, e as academias de idiomas e de música estão em todo bairro."),
    ], practice=["e4", "e5", "e6"], minutes=4),
]

sentences = [
    S("s1", "Los domingos juego al fútbol.", "Aos domingos jogo futebol."),
    S("s2", "¿Juegas al tenis?", "Você joga tênis?"),
    S("s3", "Me gusta mucho el baloncesto.", "Gosto muito de basquete."),
    S("s4", "Hago deporte tres veces a la semana.", "Faço esporte três vezes por semana."),
    S("s5", "Lucía nada los sábados.", "A Lucía nada aos sábados."),
    S("s6", "Corro en el parque por la mañana.", "Corro no parque de manhã."),
    S("s7", "Voy al gimnasio después del trabajo.", "Vou à academia depois do trabalho."),
    S("s8", "Mateo toca la guitarra.", "O Mateo toca violão."),
    S("s9", "¿Tocas el piano?", "Você toca piano?"),
    S("s10", "Júlia estudia inglés en una academia.", "A Júlia estuda inglês numa escola de idiomas."),
    S("s11", "¿Qué haces en tu tiempo libre?", "O que você faz no seu tempo livre?"),
    S("s12", "En mi tiempo libre, toco el piano.", "No meu tempo livre, toco piano."),
    S("s13", "Diego y Lucas juegan al fútbol en el parque.", "O Diego e o Lucas jogam futebol no parque."),
    S("s14", "No me gusta el deporte.", "Não gosto de esporte."),
]

situations = [
    SIT("d1", "Futebol, violão e academia",
        "Quarta, 28 de outubro, à noite, no bar. O Mateo e o Thiago falam do que fazem no tempo livre.",
        ["thiago", "mateo"], [
            L("d1-1", "thiago", "Mateo, ¿qué haces en tu tiempo libre?", "Mateo, o que você faz no seu tempo livre?"),
            L("d1-2", "mateo", "Toco la guitarra. Estudio música, ¿sabes?", "Toco violão. Estudo música, sabia?"),
            L("d1-3", "thiago", "¡Qué bien!", "Que legal!"),
            L("d1-4", "mateo", "¿Y tú? ¿Haces deporte?", "E você? Faz esporte?"),
            L("d1-5", "thiago", "Sí, juego al fútbol. ¿Hay un gimnasio por aquí?", "Faço, jogo futebol. Tem uma academia por aqui?",
              note="O Thiago quase disse ✗ ¿Hay una academia por aquí? A academia de ginástica é el gimnasio."),
            L("d1-6", "mateo", "Sí, en la calle del Olivo hay un gimnasio.", "Tem, na calle del Olivo tem uma academia."),
            L("d1-7", "thiago", "¿Y tú juegas al fútbol?", "E você joga futebol?"),
            L("d1-8", "mateo", "No, no me gusta el fútbol. Me gusta el baloncesto.", "Não, não gosto de futebol. Gosto de basquete."),
        ], minutes=3),
    SIT("d2", "Escola de idiomas ou academia?",
        "Quinta, 29 de outubro, no café da manhã. A Lucía e a Júlia falam dos planos do dia.",
        ["lucia", "julia"], [
            L("d2-1", "lucia", "Júlia, ¿hoy tienes clase de inglés?", "Júlia, hoje você tem lição de inglês?"),
            L("d2-2", "julia", "Sí, a las ocho, en la academia.", "Tenho, às oito, na escola de idiomas."),
            L("d2-3", "lucia", "¿Te gusta la academia?", "Você gosta da escola?"),
            L("d2-4", "julia", "Sí, me encanta. ¿Y tú? ¿Vas al gimnasio?", "Gosto, adoro. E você? Vai à academia?"),
            L("d2-5", "lucia", "No. Corro en el parque y nado los sábados.", "Não. Corro no parque e nado aos sábados."),
        ], minutes=2),
]

exercises = [
    FB("e1", "grammar", "Complete com a preposição e o artigo juntos.", "Los domingos juego [[a]] fútbol.", {"a": ["al"]},
       "Jugar a + el fútbol = jugar al fútbol."),
    MC("e2", "grammar", "Qual verbo completa?", "Mateo ___ la guitarra.", ["toca", "juega", "tuca"], 0,
       "Instrumento é com tocar."),
    MC("e3", "grammar", "Escolha a frase certa: \"Você joga tênis?\"", "Você joga tênis?",
       ["¿Juegas al tenis?", "¿Juegas el tenis?", "¿Tocas al tenis?"], 0, "Na Espanha: jugar al + esporte."),
    MC("e4", "vocabulary", "Falso amigo: você quer fazer musculação. Aonde vai?", "Quero fazer musculação.",
       ["al gimnasio", "a la academia", "al deporte"], 0, "A academia de ginástica é el gimnasio."),
    MC("e5", "vocabulary", "Na frase \"Júlia estudia inglés en una academia\", academia é…", "Júlia estudia inglés en una academia.",
       ["uma escola particular de idiomas", "uma academia de ginástica", "a universidade"], 0),
    FB("e6", "vocabulary", "Complete: \"O que você faz no seu tempo livre?\"", "¿Qué haces en tu tiempo [[a]]?", {"a": ["libre"]}),
    MC("e7", "grammar", "Qual opção completa?", "¿___ el piano?", ["Tocas", "Juegas", "Tocas al"], 0),
    MC("e8", "vocabulary", "Na frase \"Corro en el parque por la mañana\", corro é…", "Corro en el parque por la mañana.",
       ["eu corro", "eu ando", "eu nado"], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "s8", "choose_text",
        ["Mateo toca la guitarra.", "Mateo toca el piano.", "Mateo juega al fútbol."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s7", "choose_translation",
        ["Vou à academia depois do trabalho.", "Vou à escola de idiomas depois do trabalho.", "Vou ao parque depois do trabalho."], 0),
    ORD("e11", "Monte a frase.", "s13"),
    LIS("e12", "Ouça e escreva a pergunta.", "s11", "dictation", accept=["¿Qué haces en tu tiempo libre?"]),
    MC("e13", "grammar", "Escolha a frase certa: \"Eu toco violão.\"", "Eu toco violão.",
       ["Toco la guitarra.", "Juego la guitarra.", "Toco a la guitarra."], 0),
]

LESSON = LESSON(
    "basico-t7-l2", "basico-t7", "Esportes e passatempos",
    "Jugar al + esporte, tocar + instrumento, o tempo livre e o falso amigo academia.",
    ["Falar de esportes com jugar al e hacer deporte", "Falar de instrumentos com tocar",
     "Perguntar sobre o tempo livre", "Diferenciar academia e gimnasio"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
