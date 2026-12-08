from common import *

FORMS = ("a be ce de e efe ge hache i jota ka ele eme ene eñe o pe cu erre ese te u uve doble equis ye zeta "
         "cómo se llama mi tu es con tilde")

vocabulary = [
    V("v-nombre", "el nombre", "o nome", "subst. m.", "/el ˈnombɾe/", ["s5"]),
    V("v-apellido", "el apellido", "o sobrenome", "subst. m.", "/el apeˈʝido/", ["s6"],
      note="Falso amigo: **apellido** = sobrenome ≠ **apelido** do português, que em espanhol é el apodo. "
           "Na Espanha, cada pessoa tem dois apellidos.",
      tags=FALSO_AMIGO),
    V("v-encantado", "encantado, encantada", "prazer (em conhecer)", "adj.", "/enkanˈtado, enkanˈtada/", ["s7"],
      note="O homem diz **encantado**; a mulher, **encantada**.", forms=["encantado", "encantada"]),
    V("v-mucho-gusto", "mucho gusto", "muito prazer", "expressão", "/ˈmutʃo ˈɡusto/", ["s8"],
      note="Igual para homem e mulher."),
    V("v-como-se-escribe", "¿Cómo se escribe?", "Como se escreve?", "expressão", "/ˈkomo se esˈkɾibe/", ["s9"]),
    V("v-letra", "la letra", "a letra", "subst. f.", "/la ˈletɾa/", ["s17"]),
    V("v-correo", "el correo electrónico", "o e-mail", "subst. m.", "/el koˈreo elekˈtɾoniko/", ["s12"],
      note="Também se diz só **el correo**. O **rr** é vibrante, como no \"r\" forte de alguns sotaques do sul "
           "do Brasil."),
    V("v-arroba", "la arroba", "a arroba (@)", "subst. f.", "/la aˈroba/", ["s16"]),
    V("v-punto", "el punto", "o ponto", "subst. m.", "/el ˈpunto/", ["s16"],
      note="No e-mail, o ponto se lê **punto**."),
    V("v-perdon", "perdón", "desculpe; perdão", "interj.", "/peɾˈdon/", ["s13"],
      note="Para pedir desculpas ou para pedir que repitam, com educação."),
    V("v-como", "¿Cómo?", "Como?; O quê? (para pedir que repitam)", "expressão", "/ˈkomo/", ["s13"],
      note="Perdón, ¿cómo? é o jeito educado de pedir repetição."),
    V("v-por-favor", "por favor", "por favor", "expressão", "/poɾ faˈboɾ/", ["s15"]),
]

grammar = [
    G("g1", "O alfabeto espanhol", [
        TXT("O alfabeto tem 27 letras: as 26 do português e o **ñ**. Os nomes das letras são femininos: "
            "**la be**, **la eñe**."),
        TAB(["Letra", "Nome"], [
            ["A", "a"],
            ["B", "be"],
            ["C", "ce"],
            ["D", "de"],
            ["E", "e"],
            ["F", "efe"],
            ["G", "ge"],
            ["H", "hache"],
            ["I", "i"],
            ["J", "jota"],
            ["K", "ka"],
            ["L", "ele"],
            ["M", "eme"],
            ["N", "ene"],
            ["Ñ", "eñe"],
            ["O", "o"],
            ["P", "pe"],
            ["Q", "cu"],
            ["R", "erre"],
            ["S", "ese"],
            ["T", "te"],
            ["U", "u"],
            ["V", "uve"],
            ["W", "uve doble"],
            ["X", "equis"],
            ["Y", "ye"],
            ["Z", "zeta"],
        ]),
        TIP("O **ñ** (eñe) soa como o **nh** do português: España, mañana. E o **h** (hache) é sempre mudo: "
            "hola, hasta luego."),
        CULT("América: em muitos países, a letra V também se chama **ve corta** ou **ve chica**, e a B, "
             "**be larga** ou **be grande**. A letra Y também é chamada de **i griega**."),
    ], practice=["e1", "e2"], minutes=5),
    G("g2", "Perguntar e dizer o nome", [
        TAB(["Com tú", "Com usted", "Resposta"], [
            ["¿Cómo te llamas?", "¿Cómo se llama usted?", "Me llamo Júlia Ferreira."],
        ]),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"),
        TXT("Também dá para responder com **mi nombre es…** (meu nome é…) e **mi apellido es…** (meu sobrenome "
            "é…). Para perguntar só o sobrenome, em tom informal: **¿Y tu apellido?**"),
        EX("s5"), EX("s6"),
        TXT("Ao conhecer alguém, diga **encantado** (homem) ou **encantada** (mulher), ou **mucho gusto**."),
        EX("s7"), EX("s8"),
        WARN("✗ Mi apelido es Ferreira. → ✓ Mi apellido es Ferreira.\n\n"
             "✗ Mi sobrenombre es Ferreira. → ✓ Mi apellido es Ferreira.\n\n"
             "Em espanhol, **sobrenombre** e **apodo** são o *apelido* do português (o nome carinhoso). "
             "Sobrenome é **apellido**."),
        CULT("Na Espanha, cada pessoa tem **dois apellidos**: o primeiro do pai e o primeiro da mãe, nessa "
             "ordem. No Brasil, o sobrenome do pai costuma vir por último. Lucía Romero Sanz é chamada de "
             "**Lucía Romero**: no dia a dia, vale o primeiro."),
    ], practice=["e3", "e4", "e5", "e6", "e7"], minutes=6),
    G("g3", "Soletrar e ditar um e-mail", [
        TXT("Para pedir que soletrem, pergunte **¿Cómo se escribe?** A resposta vem letra por letra, com os "
            "nomes da tabela. Uma vogal com acento é dita **con tilde**: Júlia = jota, u con tilde, ele, i, a."),
        EX("s9"), EX("s10"),
        TXT("No e-mail, **@** é **arroba** e **.** é **punto**."),
        EX("s12"), EX("s16"),
        TXT("Não entendeu? Peça para repetir com educação: **Perdón, ¿cómo?** E, para soletrar, **¿Cómo se "
            "escribe, por favor?**"),
        EX("s13"), EX("s15"),
        TIP("Evite **¿Qué?** sozinho para pedir repetição: soa brusco, como \"Quê?\". Prefira **¿Cómo?**"),
    ], practice=["e8", "e10", "e12"], minutes=5),
]

sentences = [
    S("s1", "¿Cómo te llamas?", "Como você se chama?"),
    S("s2", "Me llamo Júlia Ferreira.", "Eu me chamo Júlia Ferreira."),
    S("s3", "¿Cómo se llama usted?", "Como a senhora se chama?", register="polite"),
    S("s4", "Me llamo Carmen Ruiz.", "Eu me chamo Carmen Ruiz."),
    S("s5", "Mi nombre es Lucía.", "Meu nome é Lucía."),
    S("s6", "Mi apellido es Romero.", "Meu sobrenome é Romero."),
    S("s7", "Encantado, Júlia. Soy Javier.", "Prazer, Júlia. Sou o Javier."),
    S("s8", "Mucho gusto, Mateo.", "Muito prazer, Mateo."),
    S("s9", "¿Cómo se escribe?", "Como se escreve?"),
    S("s10", "J-Ú-L-I-A.", "J-Ú-L-I-A.", tts="jota, u con tilde, ele, i, a."),
    S("s12", "Mi correo electrónico es julia.ferreira@example.com.", "Meu e-mail é julia.ferreira@example.com.",
      tts="Mi correo electrónico es julia punto ferreira arroba example punto com."),
    S("s13", "Perdón, ¿cómo?", "Desculpe, como?"),
    S("s15", "Perdón, ¿cómo se escribe, por favor?", "Desculpe, como se escreve, por favor?"),
    S("s16", "Es julia punto ferreira arroba example punto com.", "É julia ponto ferreira arroba example ponto com.",
      note="Assim se dita um e-mail em voz alta."),
    S("s17", "¿Qué letra es?", "Que letra é?"),
]

situations = [
    SIT("d1", "Com a dona do apartamento",
        "Júlia vai assinar o contrato de aluguel com a dona do apartamento. A senhora da escada era ela!",
        ["carmen", "julia"], [
            L("d1-1", "carmen", "Buenas tardes. ¿Cómo se llama usted?", "Boa tarde. Como você se chama?"),
            L("d1-2", "julia", "Me llamo Júlia Ferreira.", "Eu me chamo Júlia Ferreira."),
            L("d1-3", "carmen", "¿Júlia? ¿Cómo se escribe?", "Júlia? Como se escreve?"),
            L("d1-4", "julia", "J-Ú-L-I-A.", "J-Ú-L-I-A.", tts="jota, u con tilde, ele, i, a."),
            L("d1-5", "carmen", "Ah, con tilde. Muy bien.", "Ah, com acento. Muito bem.",
              note="Em espanhol, o nome se escreveria Julia, sem acento. Por isso doña Carmen comenta a tilde."),
            L("d1-6", "carmen", "Encantada, Júlia. Me llamo Carmen Ruiz.", "Prazer, Júlia. Eu me chamo Carmen Ruiz."),
            L("d1-7", "julia", "Mucho gusto.", "Muito prazer."),
        ]),
    SIT("d2", "Ditando o e-mail",
        "Na sala do apartamento, Lucía quer o e-mail da Júlia para mandar as fotos da festa do bairro.",
        ["lucia", "julia"], [
            L("d2-1", "lucia", "Júlia, ¿y tu correo electrónico?", "Júlia, e o seu e-mail?"),
            L("d2-2", "julia", "Es julia punto ferreira arroba example punto com.",
              "É julia ponto ferreira arroba example ponto com."),
            L("d2-3", "lucia", "Perdón, ¿cómo se escribe Ferreira?", "Desculpe, como se escreve Ferreira?"),
            L("d2-4", "julia", "F-E-R-R-E-I-R-A.", "F-E-R-R-E-I-R-A.", tts="efe, e, erre, erre, e, i, erre, a."),
            L("d2-5", "lucia", "¡Gracias!", "Obrigada!"),
            L("d2-6", "julia", "De nada.", "De nada."),
        ]),
]

exercises = [
    MC("e1", "vocabulary", "Qual é o nome da letra Ñ?", "Ñ", ["eñe", "ene", "uve"], 0,
       "Ñ é eñe; N é ene."),
    MC("e2", "vocabulary", "Na Espanha, como se chama a letra V?", "V", ["uve", "be", "zeta"], 0,
       "Na Espanha, V é uve. Em vários países da América, também ve corta ou ve chica."),
    MC("e3", "grammar", "Qual pergunta é a informal?", "Como você se chama?",
       ["¿Cómo te llamas?", "¿Cómo se llama usted?", "¿Cómo se escribe?"], 0,
       "Com tú: ¿Cómo te llamas? Com usted: ¿Cómo se llama usted?"),
    MC("e4", "grammar", "Você fala com uma senhora que não conhece. Como pergunta o nome dela?",
       "Como a senhora se chama?", ["¿Cómo se llama usted?", "¿Cómo te llamas?", "¿Cómo se escribe?"], 0,
       "Com pessoas mais velhas ou desconhecidas, use usted: ¿Cómo se llama usted?"),
    MC("e5", "vocabulary", "Falso amigo: em espanhol, apellido significa…", "apellido",
       ["sobrenome", "apelido", "nome do meio"], 0,
       "Apellido = sobrenome. O apelido do português é el apodo."),
    MC("e6", "grammar", "Escolha a frase certa: \"Meu sobrenome é Ferreira.\"", "Meu sobrenome é Ferreira.",
       ["Mi apellido es Ferreira.", "Mi apelido es Ferreira.", "Mi sobrenombre es Ferreira."], 0,
       "✗ apelido (português) e ✗ sobrenombre (= apelido). Sobrenome é apellido."),
    FB("e7", "vocabulary", "Complete: \"Meu sobrenome é Romero.\"", "Mi [[a]] es Romero.", {"a": ["apellido"]},
       "Sobrenome = apellido."),
    FB("e8", "grammar", "Complete: \"Como se escreve?\"", "¿Cómo se [[a]]?", {"a": ["escribe"]},
       "Escrever = escribir; com usted ou de forma impessoal, escribe."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s9", "choose_text",
        ["¿Cómo se escribe?", "¿Cómo te llamas?", "¿Cómo se llama usted?"], 0),
    LIS("e10", "Ouça o nome soletrado e escreva-o.", "s10", "dictation", accept=["Júlia"],
        explanation="Jota, u con tilde, ele, i, a: Júlia, com acento no u."),
    MC("e11", "vocabulary", "Como se diz @ em espanhol?", "@", ["arroba", "punto", "letra"], 0,
       "@ = arroba; . = punto."),
    ORD("e12", "Monte a frase.", "s15"),
    MC("e13", "vocabulary", "Você não entendeu o que disseram. Qual é o jeito educado de pedir que repitam?",
       "Desculpe, como?", ["Perdón, ¿cómo?", "¿Qué?", "Gracias."], 0,
       "¿Qué? sozinho soa brusco. Perdón, ¿cómo? é o jeito educado."),
    LIS("e14", "Ouça e escolha a tradução.", "s6", "choose_translation",
        ["Meu sobrenome é Romero.", "Meu apelido é Romero.", "Meu nome é Romero."], 0),
]

LESSON = LESSON(
    "basico-t1-l2", "basico-t1", "O alfabeto e como soletrar",
    "Pergunte e diga o nome, soletre letra por letra e dite um e-mail.",
    ["Dizer o nome das letras", "Perguntar e dizer o nome e o sobrenome",
     "Soletrar e ditar um e-mail", "Pedir que repitam com educação"],
    25, 50, vocabulary, grammar, sentences, situations, exercises)
