from common import *

FORMS = "quería"

vocabulary = [
    V("v-tapa", "la tapa", "o petisco (porção pequena)", "subst. f.", "/la ˈtapa/", ["s10"],
      note="Em muitos bares de Madrid, a tapa vem de graça com a bebida."),
    V("v-bocadillo", "el bocadillo", "o sanduíche (de pão francês)", "subst. m.", "/el bokaˈdiʝo/", ["s8"],
      note="Un bocadillo de jamón: pão tipo baguete com recheio."),
    V("v-tostada", "la tostada", "a torrada", "subst. f.", "/la tosˈtada/", ["s9"],
      note="Típica do café da manhã: tostada con tomate."),
    V("v-cana", "la caña", "o chope pequeno", "subst. f.", "/la ˈkaɲa/", ["s2"],
      note="Uma caña é um copo pequeno de cerveja de barril."),
    V("v-vaso", "el vaso", "o copo", "subst. m.", "/el ˈbaso/", ["s3"],
      note="O copo é el vaso ≠ vaso de flores, que em espanhol é el florero ou la maceta.", tags=FALSO_AMIGO),
    V("v-taza", "la taza", "a xícara", "subst. f.", "/la ˈtaθa/", ["s4"],
      note="A xícara é la taza ≠ taça, que em espanhol é la copa.", tags=FALSO_AMIGO),
    V("v-copa", "la copa", "a taça", "subst. f.", "/la ˈkopa/", ["s5"],
      note="Una copa de vino = uma taça de vinho."),
    V("v-vino", "el vino", "o vinho", "subst. m.", "/el ˈbino/", ["s13"]),
    V("v-cortado", "el cortado", "o café pingado (com um pouco de leite)", "subst. m.", "/el koɾˈtado/", ["s11"],
      note="Café expresso com um pouco de leite, às vezes servido em vaso."),
    V("v-cuenta", "la cuenta", "a conta", "subst. f.", "/la ˈkwenta/", ["s6"],
      note="Com ue: la cuenta (e o verbo contar: cuento, cuentas)."),
    V("v-algo-mas", "¿Algo más?", "Mais alguma coisa?", "expressão", "/ˈalɡo ˈmas/", ["d1-7"],
      note="Resposta: No, nada más, gracias."),
    V("v-para-mi", "para mí", "para mim", "expressão", "/ˈpaɾa ˈmi/", ["s3"],
      note="Mí com acento depois de preposição (para mí); mi sem acento é o possessivo (mi casa)."),
]

grammar = [
    G("g1", "Pedir no bar", [
        TXT("Três fórmulas resolvem quase todo pedido:\n\n"
            "- **¿Me pones…?** (com tú, o mais comum na Espanha) ou **¿Me pone…?** (com usted): literalmente \"você me "
            "põe…?\".\n"
            "- **Quería…**: forma educada de quero. Use como fórmula pronta; o tempo verbal fica para o A2.\n"
            "- **Para mí, …**: para dizer o que é seu quando o grupo pede junto."),
        EX("s1"), EX("s2"), EX("s3"), EX("s9"), EX("s12"),
        WARN("✗ Para mi, un café. → ✓ Para mí, un café (com acento depois de preposição).\n\n"
             "✗ Para yo, un café. → ✓ Para mí, un café.\n\n"
             "Quiero un café não é erro, mas soa seco; no bar, prefira ¿Me pones…? ou Quería…"),
        TIP("Pronúncia: **caña** tem o ñ /ɲ/, como o nh de cana-de-açúcar, mas a vogal não fica nasal: /ˈkaɲa/."),
    ], practice=["e1", "e2", "e3", "e13"], minutes=5),
    G("g2", "Vaso, taza e copa", [
        TXT("Os recipientes enganam: **el vaso** é o copo (de água, de suco); **la taza** é a xícara (de café, de chá); "
            "**la copa** é a taça (de vinho). E **una caña** é o chope pequeno. O conteúdo vem com **de**: un vaso de "
            "agua, una taza de té, una copa de vino."),
        EX("s4"), EX("s5"), EX("s13"),
        WARN("✗ Un copo de agua. → ✓ Un vaso de agua.\n\n"
             "✗ Una taza de vino. → ✓ Una copa de vino.\n\n"
             "Vaso de flores é el florero; taça é la copa."),
    ], practice=["e4", "e5", "e7"], minutes=4),
    G("g3", "Fechar a conta", [
        TXT("O garçom pergunta **¿Algo más?**; se não quiser mais nada: **No, nada más, gracias.** Para pagar: **La "
            "cuenta, por favor** ou **¿Me pones la cuenta?**"),
        EX("s6"), EX("s7"), EX("s14"),
        CULT("No bar espanhol, é comum pedir no balcão, comer de pé e pagar só no fim. Em Madrid, muitos bares servem "
             "uma **tapa** de graça com a caña ou o vinho. O **cortado** às vezes vem num vaso pequeno de vidro."),
        EX("s10"), EX("s11"),
    ], practice=["e6", "e8", "e9"], minutes=4),
]

sentences = [
    S("s1", "¿Me pones un café, por favor?", "Me vê um café, por favor?"),
    S("s2", "Quería una caña.", "Eu queria um chope."),
    S("s3", "Para mí, un vaso de agua.", "Para mim, um copo de água."),
    S("s4", "Una taza de té, por favor.", "Uma xícara de chá, por favor."),
    S("s5", "Lucía toma una copa de vino.", "A Lucía toma uma taça de vinho."),
    S("s6", "La cuenta, por favor.", "A conta, por favor."),
    S("s7", "No, nada más, gracias.", "Não, mais nada, obrigado."),
    S("s8", "Un bocadillo de jamón, por favor.", "Um sanduíche de presunto, por favor."),
    S("s9", "¿Me pone una tostada?", "O senhor me vê uma torrada?"),
    S("s10", "Con la caña hay una tapa.", "Com o chope vem um petisco."),
    S("s11", "Mateo trae el cortado en un vaso.", "O Mateo traz o café pingado num copo."),
    S("s12", "Quería un bocadillo de queso.", "Eu queria um sanduíche de queijo."),
    S("s13", "Para mí, una copa de vino.", "Para mim, uma taça de vinho."),
    S("s14", "¿Me pones la cuenta?", "Me traz a conta?"),
]

situations = [
    SIT("d1", "Quarta à noite no bar do Mateo",
        "Quarta, 21 de outubro, nove e meia da noite. A Júlia, a Lucía e o Thiago jantam no bar do Mateo.",
        ["mateo", "julia", "lucia", "thiago"], [
            L("d1-1", "mateo", "¡Hola, chicos! ¿Qué queréis?", "Oi, pessoal! O que vocês querem?"),
            L("d1-2", "julia", "Para mí, una caña, por favor.", "Para mim, um chope, por favor."),
            L("d1-3", "lucia", "Yo quería un vino.", "Eu queria um vinho."),
            L("d1-4", "mateo", "¿Una copa de vino?", "Uma taça de vinho?"),
            L("d1-5", "lucia", "Sí, una copa de vino.", "Isso, uma taça de vinho."),
            L("d1-6", "thiago", "¿Me pones un vaso de agua?", "Me vê um copo de água?",
              note="O Thiago quase disse ✗ un copo de agua. O copo é el vaso."),
            L("d1-7", "mateo", "Muy bien. ¿Algo más?", "Muito bem. Mais alguma coisa?"),
            L("d1-8", "julia", "Sí. ¿Qué tapas hay?", "Sim. Que petiscos tem?"),
            L("d1-9", "mateo", "Hay jamón, queso y pescado.", "Tem presunto, queijo e peixe."),
            L("d1-10", "julia", "Jamón y queso, por favor.", "Presunto e queijo, por favor."),
        ], minutes=3),
    SIT("d2", "Um café e a conta",
        "Mais tarde, no mesmo bar. O Thiago pede a conta, mas antes ainda tem café.",
        ["thiago", "mateo", "julia"], [
            L("d2-1", "thiago", "Mateo, la cuenta, por favor.", "Mateo, a conta, por favor."),
            L("d2-2", "mateo", "¿Algo más? ¿Un café?", "Mais alguma coisa? Um café?"),
            L("d2-3", "thiago", "Sí, un cortado para mí.", "Sim, um café pingado para mim.",
              note="O Thiago quase escreveu ✗ para mi. Depois de preposição é mí, com acento."),
            L("d2-4", "julia", "Y para mí, una taza de té.", "E para mim, uma xícara de chá."),
            L("d2-5", "mateo", "¿El cortado en vaso o en taza?", "O pingado no copo ou na xícara?"),
            L("d2-6", "thiago", "En taza, por favor.", "Na xícara, por favor."),
            L("d2-7", "mateo", "Muy bien. Ahora traigo la cuenta.", "Muito bem. Já trago a conta."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "No bar, qual é o pedido mais educado?", "Quero um chope.",
       ["Quería una caña, por favor.", "Quero una caña.", "Quería una cerveja."], 0,
       "Quería é a fórmula educada; quero e cerveja são português."),
    FB("e2", "grammar", "Complete com o pronome de primeira pessoa depois de preposição.", "Para [[a]], un vaso de agua.",
       {"a": ["mí"]}, "Depois de preposição: mí, com acento."),
    MC("e3", "grammar", "Qual forma completa? (tú)", "¿Me ___ un café, por favor?", ["pones", "pone", "pongo"], 0,
       "Com tú: ¿Me pones…? Com usted: ¿Me pone…?"),
    MC("e4", "vocabulary", "Falso amigo: como se diz um copo de água?", "um copo de água",
       ["un vaso de agua", "un copo de agua", "una taza de agua"], 0, "O copo é el vaso."),
    MC("e5", "vocabulary", "Falso amigo: como se diz uma taça de vinho?", "uma taça de vinho",
       ["una copa de vino", "una taza de vino", "una taça de vino"], 0, "La taza é a xícara; a taça é la copa."),
    FB("e6", "vocabulary", "Complete: \"A conta, por favor.\"", "La [[a]], por favor.", {"a": ["cuenta"]}),
    MC("e7", "vocabulary", "No bar, una caña é…", "una caña", ["um chope pequeno", "uma cana-de-açúcar", "uma taça de vinho"], 0),
    MC("e8", "vocabulary", "O garçom quer saber se você quer mais alguma coisa. O que ele pergunta?", "Mais alguma coisa?",
       ["¿Algo más?", "¿Nada más?", "¿Más algo?"], 0),
    LIS("e9", "Ouça e escolha o que foi dito.", "s1", "choose_text",
        ["¿Me pones un café, por favor?", "¿Me pone un café, por favor?", "¿Me pones un té, por favor?"], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s3", "choose_translation",
        ["Para mim, um copo de água.", "Para mim, uma taça de vinho.", "Para você, um copo de água."], 0),
    ORD("e11", "Monte o pedido.", "s8"),
    LIS("e12", "Ouça e escreva o pedido.", "s6", "dictation", accept=["La cuenta, por favor."]),
    MC("e13", "grammar", "Escolha a frase certa: \"Para mim, um café.\"", "Para mim, um café.",
       ["Para mí, un café.", "Para mi, un café.", "Para yo, un café."], 0),
]

LESSON = LESSON(
    "basico-t6-l2", "basico-t6", "No bar",
    "Pedir no bar com ¿Me pones…?, quería e para mí, os recipientes vaso, taza e copa e a conta.",
    ["Pedir no bar com ¿Me pones…?, quería e para mí", "Diferenciar vaso, taza e copa",
     "Pedir a conta e responder ¿Algo más?", "Conhecer o bar espanhol: tapas, caña e cortado"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
