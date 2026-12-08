from common import *

FORMS = ("un una unos unas los las este esta estos estas ese esa esos esas aquel aquella aquellos aquellas "
         "esto eso aquello cuadernos")

vocabulary = [
    V("v-libro", "el libro", "o livro", "subst. m.", "/el ˈlibɾo/", ["s2"]),
    V("v-cuaderno", "el cuaderno", "o caderno", "subst. m.", "/el kwaˈdeɾno/", ["d2-4"]),
    V("v-boligrafo", "el bolígrafo", "a caneta (esferográfica)", "subst. m.", "/el boˈliɡɾafo/", ["s14"],
      note="No dia a dia da Espanha: **el boli**. América: el lapicero, la pluma (México), la birome (Argentina)."),
    V("v-lapiz", "el lápiz", "o lápis", "subst. m.", "/el ˈlapiθ/", ["s14"],
      note="Plural: los lápices (o z vira c). Na Espanha, o z soa /θ/."),
    V("v-goma", "la goma", "a borracha (de apagar)", "subst. f.", "/la ˈɡoma/", ["s4"],
      note="Falso amigo: **goma** = borracha de apagar ≠ **borracha** em espanhol, que quer dizer \"bêbada\". "
           "Também se diz la goma de borrar.", tags=FALSO_AMIGO),
    V("v-mesa", "la mesa", "a mesa", "subst. f.", "/la ˈmesa/", ["s5"]),
    V("v-silla", "la silla", "a cadeira", "subst. f.", "/la ˈsiʝa/", ["s6"],
      note="O **ll** soa /ʝ/, parecido com o \"i\" de iate: si-ya. Não é o lh do português."),
    V("v-ordenador", "el ordenador", "o computador", "subst. m.", "/el oɾdenaˈdoɾ/", ["s7"],
      note="Na América: la computadora ou el computador."),
    V("v-movil", "el móvil", "o celular", "subst. m.", "/el ˈmobil/", ["s8"],
      note="Na América: el celular. O **v** soa igual ao **b**: /ˈmobil/."),
    V("v-papel", "el papel", "o papel", "subst. m.", "/el paˈpel/", ["s12"],
      note="O **l** final é claro e não vira \"u\"."),
    V("v-carpeta", "la carpeta", "a pasta (de papéis)", "subst. f.", "/la kaɾˈpeta/", ["s11"],
      note="Carpeta é a pasta de documentos. O carpete do português, em espanhol, é la alfombra."),
    V("v-mochila", "la mochila", "a mochila", "subst. f.", "/la moˈtʃila/", ["s13"]),
]

grammar = [
    G("g1", "Artigos e gênero", [
        TXT("Em espanhol, os artigos funcionam como em português, mas com outras formas:"),
        TAB(["", "Masculino", "Feminino"], [
            ["Definido (o, a)", "el libro", "la mesa"],
            ["Definido plural (os, as)", "los libros", "las mesas"],
            ["Indefinido (um, uma)", "un cuaderno", "una silla"],
            ["Indefinido plural (uns, umas)", "unos cuadernos", "unas sillas"],
        ]),
        TXT("Em geral, **-o** é masculino e **-a** é feminino. As palavras terminadas em consoante precisam ser "
            "decoradas com o artigo: **el** lápiz, **el** papel, **el** móvil. Por isso todo substantivo vai para o "
            "Anki com o artigo."),
        EX("s2"), EX("s4"),
        WARN("✗ lo libro → ✓ el libro.\n\n"
             "O \"o\" do português é **el** em espanhol. **Lo** nunca vem antes de substantivo."),
        CULT("Algumas palavras têm gênero diferente do português e aparecem nas próximas lições: em espanhol "
             "se diz **la** leche (o leite) e **el** viaje (a viagem)."),
    ], practice=["e1", "e2"], minutes=5),
    G("g2", "Demonstrativos: este, ese, aquel", [
        TXT("Os demonstrativos mostram a distância, como \"este\", \"esse\" e \"aquele\":"),
        TAB(["Distância", "Masculino", "Feminino", "Plural"], [
            ["Perto de quem fala (aqui)", "este", "esta", "estos, estas"],
            ["Perto de quem ouve", "ese", "esa", "esos, esas"],
            ["Longe dos dois (lá)", "aquel", "aquella", "aquellos, aquellas"],
            ["Neutro (coisa sem nome)", "esto", "eso", "aquello"],
        ]),
        TXT("**Esto**, **eso** e **aquello** servem para algo que você ainda não sabe o que é. Nunca vêm antes de "
            "substantivo: **¿Qué es esto?**, mas **este libro**."),
        EX("s5"), EX("s12"), EX("s13"),
        WARN("✗ Esto libro es de papel. → ✓ Este libro es de papel.\n\n"
             "✗ Esa es la mi mochila. → ✓ Esa es mi mochila."),
        TIP("Pronúncia: **b** e **v** soam igual em espanhol, sempre /b/: **libro** e **móvil** têm o mesmo som. "
            "E o **ll** de **silla** e **aquella** soa /ʝ/."),
    ], practice=["e3", "e5", "e12"], minutes=6),
    G("g3", "¿Qué es esto? Es un…", [
        TXT("Para perguntar o nome de uma coisa: **¿Qué es esto?** (perto), **¿Qué es eso?** (perto de quem ouve), "
            "**¿Qué es aquello?** (longe). Para responder: **Es un…** / **Es una…**"),
        PAT("Identificar", ("Es", None), ("un / una", "artigo"), ("objeto", "objeto")),
        EX("s1"), EX("s2"), EX("s3"), EX("s11"),
    ], practice=["e4", "e13"], minutes=4),
]

sentences = [
    S("s1", "¿Qué es esto?", "O que é isto?"),
    S("s2", "Es un libro.", "É um livro."),
    S("s3", "¿Qué es eso?", "O que é isso?"),
    S("s4", "Es una goma, no es un bolígrafo.", "É uma borracha, não é uma caneta."),
    S("s5", "Esta es mi mesa.", "Esta é a minha mesa."),
    S("s6", "Y esta es tu silla.", "E esta é a sua cadeira."),
    S("s7", "Este es tu ordenador.", "Este é o seu computador."),
    S("s8", "¿Es tu móvil?", "É o seu celular?"),
    S("s9", "Sí, es mi móvil.", "Sim, é o meu celular."),
    S("s10", "¿Y aquello? ¿Qué es?", "E aquilo? O que é?"),
    S("s11", "Es una carpeta.", "É uma pasta."),
    S("s12", "Estos cuadernos son de papel.", "Estes cadernos são de papel."),
    S("s13", "¿Esa es tu mochila?", "Essa é a sua mochila?"),
    S("s14", "Un lápiz y un bolígrafo, por favor.", "Um lápis e uma caneta, por favor."),
]

situations = [
    SIT("d1", "A mesa nova da Júlia",
        "No escritório, Javier mostra à Júlia o lugar onde ela vai trabalhar.",
        ["javier", "julia"], [
            L("d1-1", "javier", "Júlia, esta es tu mesa.", "Júlia, esta é a sua mesa."),
            L("d1-2", "julia", "¡Gracias! ¿Y esta silla?", "Obrigada! E esta cadeira?"),
            L("d1-3", "javier", "Es tu silla. Y este es tu ordenador.", "É a sua cadeira. E este é o seu computador."),
            L("d1-4", "julia", "¿Y aquel ordenador?", "E aquele computador?"),
            L("d1-5", "javier", "Es mi ordenador.", "É o meu computador."),
            L("d1-6", "julia", "¿Y eso? ¿Qué es?", "E isso? O que é?"),
            L("d1-7", "javier", "Es una carpeta. ¡Bienvenida!", "É uma pasta. Bem-vinda!"),
        ]),
    SIT("d2", "Na mesa da sala",
        "Em casa, Júlia desenha na mesa da sala. Lucía chega e olha as coisas espalhadas.",
        ["lucia", "julia"], [
            L("d2-1", "lucia", "¿Qué es esto?", "O que é isto?"),
            L("d2-2", "julia", "Es una goma.", "É uma borracha."),
            L("d2-3", "lucia", "¿Una goma? ¿Y esto?", "Uma borracha? E isto?"),
            L("d2-4", "julia", "Es un lápiz. Y esto es mi cuaderno.", "É um lápis. E isto é o meu caderno."),
            L("d2-5", "lucia", "¿Y ese móvil? ¿Es tu móvil?", "E esse celular? É o seu celular?"),
            L("d2-6", "julia", "No, es tu móvil, Lucía.", "Não, é o seu celular, Lucía."),
            L("d2-7", "lucia", "¡Ah, sí! ¡Gracias!", "Ah, é! Obrigada!"),
        ]),
]

exercises = [
    MC("e1", "grammar", "Qual artigo combina com mesa?", "___ mesa", ["la", "el", "lo"], 0, "Mesa é feminino: la mesa."),
    MC("e2", "grammar", "Qual é o artigo de \"um livro\"?", "___ libro", ["un", "uno", "una"], 0,
       "Antes de substantivo masculino, uno vira un: un libro."),
    FB("e3", "grammar", "Complete com o demonstrativo de algo perto de quem fala.", "[[a]] cuaderno es de papel.",
       {"a": ["Este"]}, "Perto de quem fala: este (masculino)."),
    FB("e4", "grammar", "Pergunte o que é uma coisa que está longe de você e de quem ouve.", "¿Qué es [[a]]?",
       {"a": ["aquello"]}, "Longe dos dois, sem saber o nome: aquello."),
    MC("e5", "grammar", "Escolha a frase certa.", "Este livro é de papel.",
       ["Este libro es de papel.", "Esto libro es de papel.", "Lo libro es de papel."], 0,
       "Esto nunca vem antes de substantivo, e lo não é artigo de substantivo."),
    MC("e6", "vocabulary", "Falso amigo: em espanhol, goma é…", "goma",
       ["borracha (de apagar)", "bêbada", "cola"], 0, "Goma = borracha de apagar. Borracha, em espanhol, é bêbada."),
    MC("e7", "vocabulary", "Como se diz \"celular\" na Espanha?", "celular",
       ["el móvil", "el ordenador", "la carpeta"], 0, "Na Espanha, el móvil; na América, el celular."),
    MC("e8", "vocabulary", "O que é una carpeta?", "carpeta", ["uma pasta de papéis", "um carpete", "um caderno"], 0,
       "Carpeta = pasta. O carpete é la alfombra."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s4", "choose_text",
        ["Es una goma, no es un bolígrafo.", "Es una goma, no es un cuaderno.", "Es una mesa, no es un bolígrafo."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s14", "choose_translation",
        ["Um lápis e uma caneta, por favor.", "Um livro e uma caneta, por favor.", "Um lápis e uma borracha, por favor."], 0),
    ORD("e11", "Monte a pergunta.", "s13"),
    MC("e12", "grammar", "O computador está longe de você e de quem ouve. O que você diz?", "computador lá longe",
       ["aquel ordenador", "este ordenador", "ese ordenador"], 0, "Longe dos dois: aquel."),
    LIS("e13", "Ouça e escreva a pergunta.", "s1", "dictation", accept=["¿Qué es esto?"],
        explanation="Qué com acento, porque é pergunta."),
]

LESSON = LESSON(
    "basico-t2-l2", "basico-t2", "Objetos, artigos e demonstrativos",
    "Nomeie objetos com o artigo certo, mostre a distância com este, ese e aquel e pergunte ¿Qué es esto?",
    ["Usar el, la, los, las, un, una", "Usar este, ese e aquel", "Perguntar ¿Qué es esto?",
     "Não confundir goma e borracha"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
