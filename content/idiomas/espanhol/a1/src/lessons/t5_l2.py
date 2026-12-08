from common import *

FORMS = forms(
    irregular("poder", "o>ue"), irregular("volver", "o>ue"), irregular("dormir", "o>ue"),
    irregular("acostarse", "o>ue", reflexive=True), irregular("acordarse", "o>ue", reflexive=True),
    irregular("encontrar", "o>ue"), irregular("jugar", "u>ue"), irregular("contar", "o>ue"),
)

vocabulary = [
    V("v-poder", "poder (o>ue)", "poder; conseguir", "verbo", "/poˈdeɾ/", ["s1"],
      note=f"Presente: {conj('poder', 'o>ue')}. No puedo dormir = não consigo dormir."),
    V("v-volver", "volver (o>ue)", "voltar", "verbo", "/bolˈbeɾ/", ["s3"],
      note=f"Presente: {conj('volver', 'o>ue')}. Voltar para casa: volver a casa."),
    V("v-dormir", "dormir (o>ue)", "dormir", "verbo", "/doɾˈmiɾ/", ["s5"],
      note=f"Presente: {conj('dormir', 'o>ue')}."),
    V("v-acostarse", "acostarse (o>ue)", "deitar-se; ir para a cama", "verbo", "/akosˈtaɾse/", ["s7"],
      note=f"Presente: {conj('acostarse', 'o>ue', reflexive=True)}."),
    V("v-acordarse", "acordarse (o>ue)", "lembrar-se", "verbo", "/akoɾˈdaɾse/", ["s9"],
      note=f"Presente: {conj('acordarse', 'o>ue', reflexive=True)}. Lembrar-se de algo: acordarse de. "
           "Acordarse = lembrar-se ≠ acordar do sono, que é despertarse (T5-l1).",
      tags=FALSO_AMIGO),
    V("v-encontrar", "encontrar (o>ue)", "encontrar; achar", "verbo", "/enkonˈtɾaɾ/", ["s11"],
      note=f"Presente: {conj('encontrar', 'o>ue')}. A troca é no último o: en-con-**trar** → en-**cuen**-tro."),
    V("v-jugar", "jugar (u>ue)", "jogar; brincar", "verbo", "/xuˈɡaɾ/", ["s12"],
      note=f"Presente: {conj('jugar', 'u>ue')}. É o único verbo u > ue. Cuidado: el jugo é suco (na América)."),
    V("v-llamar", "llamar", "chamar; ligar (por telefone)", "verbo", "/ʝaˈmaɾ/", ["s2"],
      note="Regular: llamo, llamas, llama… Para ligar para alguém: llamar a + pessoa (Llamo a Javier). "
           "Me llamo, do T1, é este mesmo verbo com me."),
    V("v-siesta", "la siesta", "o cochilo depois do almoço", "subst. f.", "/la ˈsjesta/", ["s6"],
      note="Dormir la siesta: tirar o cochilo depois do almoço."),
    V("v-contar", "contar (o>ue)", "contar (números, uma história)", "verbo", "/konˈtaɾ/", ["s13"],
      note=f"Presente: {conj('contar', 'o>ue')}."),
]

grammar = [
    G("g1", "Os verbos o > ue (e o jugar)", [
        TXT("Este grupo troca o **o** do radical por **ue**, nas mesmas quatro pessoas do e > ie: yo, tú, él e "
            "ellos. Nosotros e vosotros ficam como o infinitivo."),
        TAB(["Pessoa", "poder", "volver", "dormir"], [
            ["yo", "puedo", "vuelvo", "duermo"],
            ["tú", "puedes", "vuelves", "duermes"],
            ["él, ella, usted", "puede", "vuelve", "duerme"],
            ["nosotros, nosotras", "podemos", "volvemos", "dormimos"],
            ["vosotros, vosotras", "podéis", "volvéis", "dormís"],
            ["ellos, ellas, ustedes", "pueden", "vuelven", "duermen"],
        ]),
        TXT("Seguem o mesmo modelo **encontrar** (encuentro), **contar** (cuento), **acostarse** (me acuesto) e "
            "**acordarse** (me acuerdo). **Jugar** é o único com **u > ue**: juego, juegas, juega, jugamos, jugáis, "
            "juegan."),
        EX("s3"), EX("s5"), EX("s11"), EX("s12"), EX("s16"),
        WARN("✗ Volvo a casa a las siete. → ✓ Vuelvo a casa a las siete.\n\n"
             "✗ Nosotros puedemos cenar a las diez. → ✓ Podemos cenar a las diez.\n\n"
             "✗ Encontro mi móvil. → ✓ Encuentro mi móvil.\n\n"
             "✗ Diego jugo en el parque. → ✓ Diego juega en el parque."),
        TIP("Pronúncia: **ue** é uma sílaba só, com a força no e: **pue**-do, **vuel**-vo, **duer**-mo. "
            "Não separe em pu-e-do."),
    ], practice=["e1", "e3", "e4", "e5"], minutes=6),
    G("g2", "Poder + infinitivo e os pedidos", [
        TXT("**Poder** + infinitivo diz o que você consegue ou pode fazer: **Podemos cenar a las diez.** "
            "**No puedo dormir.** Na pergunta, vira um pedido educado: **¿Puedo abrir la ventana?** "
            "**¿Puedes llamar a Javier?**"),
        PAT("poder + infinitivo", ("¿Puedo", "poder conjugado"), ("abrir", "infinitivo"), ("la ventana?", None)),
        EX("s1"), EX("s2"), EX("s14"), EX("s15"),
        TIP("Com **llamar**, a pessoa vem com **a**: Llamo a Javier. Llamo a mi madre. Essa preposição, a **a "
            "pessoal**, volta no T5-l4."),
    ], practice=["e2", "e9", "e13"], minutes=5),
    G("g3", "Acordarse, acostarse e la siesta", [
        TXT("**Acordarse de** é lembrar-se de: **No me acuerdo de su nombre.** **¿Te acuerdas de Mateo?** "
            "Para o sono, junte os verbos do dia: **me despierto** (acordo), **me acuesto** (vou para a cama) e "
            "**duermo** (durmo)."),
        EX("s4"), EX("s7"), EX("s8"), EX("s9"), EX("s10"),
        WARN("✗ No me acordo de su nombre. → ✓ No me acuerdo de su nombre.\n\n"
             "✗ Me acuerdo a las siete. (= eu me lembro) → ✓ Me despierto a las siete.\n\n"
             "Acordarse é lembrar-se; acordar do sono é despertarse."),
        CULT("**La siesta** existe, mas pouca gente que trabalha em escritório dorme depois do almoço em dia de "
             "semana. Ela é mais comum no fim de semana, no verão e em cidades pequenas. Em Madrid, o mais comum é "
             "dormir tarde: muita gente **se acuesta** depois da meia-noite."),
        EX("s6"),
    ], practice=["e6", "e7", "e8"], minutes=5),
]

sentences = [
    S("s1", "No puedo dormir.", "Não consigo dormir."),
    S("s2", "¿Puedes llamar a Javier?", "Você pode ligar para o Javier?"),
    S("s3", "Vuelvo a casa a las siete.", "Volto para casa às sete."),
    S("s4", "¿A qué hora vuelves?", "A que horas você volta?"),
    S("s5", "Duermo ocho horas.", "Durmo oito horas."),
    S("s6", "Los domingos duermo la siesta.", "Aos domingos tiro um cochilo depois do almoço."),
    S("s7", "Me acuesto a las once y media.", "Vou para a cama às onze e meia."),
    S("s8", "¿A qué hora os acostáis?", "A que horas vocês vão para a cama?"),
    S("s9", "No me acuerdo de su nombre.", "Não me lembro do nome dele."),
    S("s10", "¿Te acuerdas de Mateo?", "Você se lembra do Mateo?"),
    S("s11", "No encuentro mi móvil.", "Não encontro meu celular."),
    S("s12", "Diego y Lucas juegan en el parque.", "O Diego e o Lucas brincam no parque."),
    S("s13", "Cuento hasta diez en español.", "Conto até dez em espanhol."),
    S("s14", "Podemos cenar a las diez.", "Podemos jantar às dez."),
    S("s15", "¿Puedo abrir la ventana?", "Posso abrir a janela?"),
    S("s16", "Javier vuelve en metro.", "O Javier volta de metrô."),
]

situations = [
    SIT("d1", "Cadê o celular?",
        "Segunda à noite, no apartamento. O Thiago procura o celular por todo lado, e a Júlia liga para o número dele.",
        ["thiago", "julia"], [
            L("d1-1", "thiago", "Júlia, no encuentro mi móvil.", "Júlia, não encontro meu celular.",
              note="O Thiago quase disse ✗ no encontro. Encontrar muda para encuentro."),
            L("d1-2", "julia", "¿Está en tu mochila?", "Está na sua mochila?"),
            L("d1-3", "thiago", "No, no está en mi mochila.", "Não, não está na minha mochila."),
            L("d1-4", "julia", "¿Puedo llamar a tu móvil?", "Posso ligar para o seu celular?"),
            L("d1-5", "thiago", "Sí, gracias.", "Pode, obrigado."),
            L("d1-6", "thiago", "¡Ah! Está debajo del sofá.", "Ah! Está debaixo do sofá."),
            L("d1-7", "julia", "Thiago, ¿a qué hora te acuestas?", "Thiago, a que horas você vai para a cama?"),
            L("d1-8", "thiago", "Tarde. Me acuesto a la una y no puedo dormir.", "Tarde. Vou para a cama à uma e não consigo dormir."),
            L("d1-9", "julia", "En casa nos despertamos a las siete.", "Aqui em casa a gente acorda às sete."),
            L("d1-10", "thiago", "Muy bien. Hoy me acuesto temprano.", "Muito bem. Hoje vou para a cama cedo."),
        ], minutes=3),
    SIT("d2", "A siesta da Lucía",
        "Terça, quatro da tarde. A Lucía trabalha esta noite no hospital e vai dormir um pouco antes.",
        ["thiago", "lucia"], [
            L("d2-1", "thiago", "Lucía, ¿duermes ahora?", "Lucía, você vai dormir agora?"),
            L("d2-2", "lucia", "Sí, duermo la siesta. Esta noche trabajo en el hospital.",
              "Vou, vou tirar um cochilo. Esta noite trabalho no hospital."),
            L("d2-3", "thiago", "¿Y a qué hora vuelves?", "E a que horas você volta?"),
            L("d2-4", "lucia", "Vuelvo a casa a las siete de la mañana.", "Volto para casa às sete da manhã."),
            L("d2-5", "thiago", "Yo vuelvo a casa a las ocho.", "Eu volto para casa às oito.",
              note="O Thiago quase disse ✗ Volvo a casa. Volver muda para vuelvo."),
            L("d2-6", "lucia", "Muy bien. ¿Puedes cerrar la puerta, por favor?", "Muito bem. Pode fechar a porta, por favor?"),
            L("d2-7", "thiago", "Sí. ¡Hasta luego, Lucía!", "Posso. Até mais, Lucía!"),
        ], minutes=2),
]

exercises = [
    FB("e1", "grammar", "Complete com o verbo volver: \"Volto para casa às sete.\"",
       "[[a]] a casa a las siete.", {"a": ["Vuelvo"]}),
    FB("e2", "grammar", "Complete com o verbo poder: \"Não consigo dormir.\"", "No [[a]] dormir.", {"a": ["puedo"]}),
    FB("e3", "grammar", "Complete com o verbo acostarse.", "¿A qué hora os [[a]]?", {"a": ["acostáis"]}),
    MC("e4", "grammar", "Escolha a frase certa: \"Volto para casa às sete.\"", "Volto para casa às sete.",
       ["Vuelvo a casa a las siete.", "Volvo a casa a las siete.", "Vuelvo en casa a las siete."], 0,
       "Volver muda para vuelvo; e o destino vem com a: a casa."),
    MC("e5", "grammar", "Qual forma completa? \"Diego y Lucas ___ en el parque.\"", "Diego y Lucas ___ en el parque.",
       ["juegan", "jugan", "juegamos"], 0, "Jugar é u > ue: juegan. Jugamos é nosotros."),
    MC("e6", "vocabulary", "Falso amigo: \"¿Te acuerdas de Mateo?\" quer dizer…", "¿Te acuerdas de Mateo?",
       ["Você se lembra do Mateo?", "Você acorda o Mateo?", "Você combina com o Mateo?"], 0,
       "Acordarse = lembrar-se. Acordar do sono é despertarse."),
    FB("e7", "grammar", "Complete com a preposição que acompanha acordarse.", "No me acuerdo [[a]] su nombre.",
       {"a": ["de"]}),
    MC("e8", "vocabulary", "Na Espanha, la siesta é…", "la siesta",
       ["um cochilo depois do almoço", "o jantar tardio", "a lição de casa"], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "s16", "choose_text",
        ["Javier vuelve en metro.", "Javier vuelve en tren.", "Javier vuelve a pie."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s11", "choose_translation",
        ["Não encontro meu celular.", "Não me lembro do meu celular.", "Não ligo para o meu celular."], 0),
    ORD("e11", "Monte a frase.", "s9"),
    LIS("e12", "Ouça e escreva a pergunta.", "s4", "dictation", accept=["¿A qué hora vuelves?"]),
    MC("e13", "grammar", "Como pedir: \"Posso abrir a janela?\"", "Posso abrir a janela?",
       ["¿Puedo abrir la ventana?", "¿Podo abrir la ventana?", "¿Posso abrir la ventana?"], 0,
       "Poder muda para puedo. ✗ Posso é português."),
]

LESSON = LESSON(
    "basico-t5-l2", "basico-t5", "Poder e voltar: o > ue",
    "Os verbos que trocam o por ue, poder + infinitivo, o sono e o falso amigo acordarse.",
    ["Conjugar os verbos o > ue e o jugar", "Pedir e dizer o que você consegue fazer com poder",
     "Falar do sono: despertarse, acostarse, dormir", "Usar acordarse de para lembrar-se"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
