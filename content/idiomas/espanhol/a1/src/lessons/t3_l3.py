from common import *

FORMS = "cerca lejos oye oiga perdona perdone por"

vocabulary = [
    V("v-barrio", "el barrio", "o bairro", "subst. m.", "/el ˈbarjo/", ["s1"],
      note="O **rr** é vibrante múltipla: ba**rr**io."),
    V("v-calle", "la calle", "a rua", "subst. f.", "/la ˈkaʝe/", ["s10"],
      note="O **ll** soa /ʝ/: ca-ye. Não é o lh do português."),
    V("v-plaza", "la plaza", "a praça", "subst. f.", "/la ˈplaθa/", ["s4"]),
    V("v-banco", "el banco", "o banco (agência; assento)", "subst. m.", "/el ˈbanko/", ["s4"]),
    V("v-supermercado", "el supermercado", "o supermercado", "subst. m.", "/el supeɾmeɾˈkado/", ["s2"]),
    V("v-farmacia", "la farmacia", "a farmácia", "subst. f.", "/la faɾˈmaθja/", ["s3"],
      note="Sem acento: far-MA-cia. A sílaba forte é a mesma do português."),
    V("v-tienda", "la tienda", "a loja", "subst. f.", "/la ˈtjenda/", ["s5"],
      note="Falso amigo: **tienda** = loja ≠ **tenda** do português. A barraca de acampar é la tienda de "
           "campaña.", tags=FALSO_AMIGO),
    V("v-parque", "el parque", "o parque", "subst. m.", "/el ˈpaɾke/", ["s4"]),
    V("v-restaurante", "el restaurante", "o restaurante", "subst. m.", "/el restawˈɾante/", ["s8"]),
    V("v-hospital", "el hospital", "o hospital", "subst. m.", "/el ospiˈtal/", ["s6"],
      note="O **h** é mudo e o **l** final é claro: os-pi-TAL."),
    V("v-estacion", "la estación", "a estação", "subst. f.", "/la estaˈθjon/", ["s9"],
      note="Plural sem acento: las estaciones. La estación de metro, la estación de tren."),
    V("v-museo", "el museo", "o museu", "subst. m.", "/el muˈseo/", ["s7"]),
]

grammar = [
    G("g1", "¿Hay un… por aquí? e el… está…", [
        TXT("Para perguntar se existe um lugar por perto: **¿Hay un/una… por aquí?** Para dizer onde fica um lugar "
            "conhecido: **el/la… está…**. A resposta curta usa **uno** ou **una**: **Sí, hay uno en la plaza.**"),
        EX("s2"), EX("s3"), EX("s4"),
        TXT("**Cerca de** (perto de) e **lejos de** (longe de) também levam **de**: **cerca de la estación**, "
            "**lejos del parque**. Sem o lugar, ficam sozinhos: **Está cerca.** / **Está lejos.**"),
        EX("s6"), EX("s7"),
        WARN("✗ ¿Tiene un banco por aquí? → ✓ ¿Hay un banco por aquí?\n\n"
             "✗ Hay el museo cerca. → ✓ El museo está cerca.\n\n"
             "Para perguntar se existe: **hay**. Para um lugar conhecido: **está**."),
    ], practice=["e1", "e2", "e3", "e4"], minutes=5),
    G("g2", "Oye, oiga, perdona, perdone", [
        TXT("Para chamar a atenção de alguém na rua:\n\n"
            "- com **tú**: **oye** (ei, escuta) e **perdona** (desculpa);\n"
            "- com **usted**: **oiga** e **perdone**.\n\n"
            "São fórmulas fixas: a gramática por trás delas (o imperativo) fica para o A2."),
        EX("s10"), EX("s11"),
        TIP("Pronúncia: o **rr** de **barrio** e o **r** depois de **l**, **n** ou **s** são vibrantes múltiplos. "
            "Compare **pero** (mas) e **perro** (cachorro): um toque ou vários."),
        CULT("Nas portas da Espanha, **TIRAR** quer dizer **puxar** (não atirar) e **EMPUJAR** quer dizer "
             "**empurrar**. Outras placas comuns: **ABIERTO** (aberto), **CERRADO** (fechado), **SALIDA** (saída), "
             "**ASEOS** (banheiros). A farmácia tem uma cruz verde."),
    ], practice=["e5", "e6", "e12"], minutes=5),
]

sentences = [
    S("s1", "Mi barrio es Lavapiés.", "Meu bairro é Lavapiés."),
    S("s2", "¿Hay un supermercado por aquí?", "Tem um supermercado por aqui?"),
    S("s3", "Sí, hay uno al lado de la farmacia.", "Tem, tem um ao lado da farmácia."),
    S("s4", "El banco está en la plaza, delante del parque.", "O banco fica na praça, na frente do parque."),
    S("s5", "Hay muchas tiendas en mi calle.", "Há muitas lojas na minha rua."),
    S("s6", "El hospital está lejos.", "O hospital fica longe."),
    S("s7", "El museo está cerca de la estación.", "O museu fica perto da estação."),
    S("s8", "No hay restaurantes en esta calle.", "Não há restaurantes nesta rua."),
    S("s9", "¿Dónde está la estación?", "Onde fica a estação?"),
    S("s10", "Oye, ¿dónde está la calle del Olivo?", "Ei, onde fica a rua do Olivo?"),
    S("s11", "Perdone, ¿hay una farmacia cerca?", "Desculpe, tem uma farmácia perto?", register="polite"),
]

situations = [
    SIT("d1", "Procurando o supermercado",
        "Júlia encontra doña Carmen na porta do prédio e pergunta o que há no bairro.",
        ["julia", "carmen"], [
            L("d1-1", "julia", "Perdone, doña Carmen. ¿Hay un supermercado por aquí?",
              "Com licença, dona Carmen. Tem um supermercado por aqui?"),
            L("d1-2", "carmen", "Sí, hay uno en mi calle, al lado de la farmacia.",
              "Tem, tem um na minha rua, ao lado da farmácia."),
            L("d1-3", "julia", "¿Y hay un banco cerca?", "E tem um banco perto?"),
            L("d1-4", "carmen", "Sí, el banco está en la plaza, delante del parque.", "Tem, o banco fica na praça, na frente do parque."),
            L("d1-5", "julia", "¿Y el museo? ¿Está lejos?", "E o museu? Fica longe?"),
            L("d1-6", "carmen", "No, está cerca, al lado de la estación.", "Não, fica perto, ao lado da estação."),
            L("d1-7", "julia", "¡Gracias, doña Carmen!", "Obrigada, dona Carmen!"),
        ]),
    SIT("d2", "Oye, Mateo",
        "Lucía precisa de um carregador e pergunta ao Mateo por uma loja de celulares.",
        ["lucia", "mateo"], [
            L("d2-1", "lucia", "Oye, Mateo, ¿hay una tienda de móviles en el barrio?", "Ei, Mateo, tem uma loja de celulares no bairro?"),
            L("d2-2", "mateo", "Sí, hay una en la calle del Olivo.", "Tem, tem uma na rua do Olivo."),
            L("d2-3", "lucia", "¿En la calle del Olivo? ¡Es mi calle!", "Na rua do Olivo? É a minha rua!"),
            L("d2-4", "mateo", "Sí, está al lado del restaurante.", "É, fica ao lado do restaurante."),
            L("d2-5", "lucia", "¡Gracias, Mateo!", "Obrigada, Mateo!"),
        ]),
]

exercises = [
    MC("e1", "grammar", "Escolha a pergunta certa: \"Tem um banco por aqui?\"", "Tem um banco por aqui?",
       ["¿Hay un banco por aquí?", "¿Tiene un banco por aquí?", "¿Está un banco por aquí?"], 0,
       "Para perguntar se existe: hay."),
    MC("e2", "grammar", "Escolha a frase certa: \"O museu fica perto.\"", "O museu fica perto.",
       ["El museo está cerca.", "Hay el museo cerca.", "El museo es cerca."], 0,
       "Lugar conhecido (el museo): está."),
    FB("e3", "grammar", "Complete a pergunta: \"Tem uma farmácia por aqui?\"", "¿[[a]] una farmacia por aquí?", {"a": ["Hay"]}),
    FB("e4", "grammar", "Complete: \"O hospital fica longe.\"", "El hospital está [[a]].", {"a": ["lejos"]}),
    MC("e5", "grammar", "Você quer falar com uma senhora desconhecida na rua. Como começa?", "Com licença…",
       ["Perdone…", "Oye…", "Perdona…"], 0, "Com usted: perdone ou oiga."),
    MC("e6", "vocabulary", "Na porta está escrito TIRAR. O que você faz?", "TIRAR",
       ["Puxo a porta", "Empurro a porta", "Atiro algo"], 0, "Tirar = puxar. Empujar = empurrar."),
    MC("e7", "vocabulary", "Falso amigo: em espanhol, tienda é…", "tienda", ["a loja", "a barraca", "a tenda de feira"], 0,
       "Tienda = loja."),
    LIS("e8", "Ouça e escolha o que foi dito.", "s7", "choose_text",
        ["El museo está cerca de la estación.", "El museo está lejos de la estación.", "El banco está cerca de la estación."], 0),
    LIS("e9", "Ouça e escolha a tradução.", "s5", "choose_translation",
        ["Há muitas lojas na minha rua.", "Não há lojas na minha rua.", "Há muitas lojas no meu bairro."], 0),
    ORD("e10", "Monte a frase.", "s4"),
    LIS("e11", "Ouça e escreva a pergunta.", "s2", "dictation", accept=["¿Hay un supermercado por aquí?"]),
    MC("e12", "grammar", "Você chama o Mateo, um amigo. O que diz?", "Ei, Mateo…",
       ["Oye, Mateo…", "Oiga, Mateo…"], 0, "Com tú: oye. Com usted: oiga."),
]

LESSON = LESSON(
    "basico-t3-l3", "basico-t3", "No bairro",
    "Pergunte o que há no bairro, diga onde ficam os lugares e chame a atenção de alguém com oye e oiga.",
    ["Perguntar ¿Hay un… por aquí?", "Dizer onde fica um lugar com está, cerca de e lejos de",
     "Chamar a atenção com oye, oiga, perdona e perdone", "Ler placas e não confundir tienda"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
