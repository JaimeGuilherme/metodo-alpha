from common import *

FORMS = ""

vocabulary = [
    V("v-direccion", "la dirección", "o endereço; a direção", "subst. f.", "/la diɾekˈθjon/", ["s1"],
      note="Endereço é **dirección** (com cc: /kθ/). Plural sem acento: direcciones."),
    V("v-esquina", "la esquina", "a esquina", "subst. f.", "/la esˈkina/", ["s3"]),
    V("v-codigo-postal", "el código postal", "o CEP", "subst. m.", "/el ˈkodiɡo posˈtal/", ["s2"],
      note="Na Espanha, 5 dígitos; os de Madrid começam com 28. Diz-se dígito por dígito ou em pares."),
    V("v-mapa", "el mapa", "o mapa", "subst. m.", "/el ˈmapa/", ["s5"],
      note="Masculino, apesar do -a: el mapa, como em português."),
    V("v-tren", "el tren", "o trem", "subst. m.", "/el ˈtɾen/", ["s6"]),
    V("v-a-pie", "a pie", "a pé", "expressão", "/a ˈpje/", ["s4"], note="Com **ie**: a pie, não \"a pé\"."),
]

grammar = [
    G("g1", "O endereço espanhol", [
        TXT("Um endereço na Espanha tem esta ordem: **calle** + nome, **número**, **andar** (com º) e **letra** "
            "da porta. Depois vêm o **código postal** e a cidade."),
        TAB(["Na carta", "Em voz alta"], [
            ["C/ del Olivo, 12, 3.º B", "calle del Olivo, doce, tercero B"],
            ["28012 Madrid", "dos, ocho, cero, uno, dos, Madrid"],
        ]),
        EX("s1"), EX("s2"),
        TXT("**C/** é a abreviatura de **calle**; **3.º B** quer dizer terceiro andar, porta B. Para perguntar: "
            "**¿Cuál es tu dirección?**"),
        CULT("Num prédio espanhol, o térreo é **la planta baja** e o 1º andar é **el primer piso**. As portas de cada "
             "andar têm letras (A, B, C) ou números, e o interfone mostra essa combinação: 3.º B."),
    ], practice=["e1", "e2"], minutes=5),
    G("g2", "Descrever o bairro", [
        TXT("Para descrever o bairro, junte o que você já sabe: **hay** para o que existe, **está** para os lugares "
            "conhecidos, **cerca/lejos** para a distância e **a dos calles** (a duas quadras) para medir."),
        EX("s3"), EX("s4"), EX("s6"),
        WARN("✗ La estación es a dos calles. → ✓ La estación está a dos calles.\n\n"
             "✗ ¿Tiene un supermercado cerca? → ✓ ¿Hay un supermercado cerca?"),
        TIP("Pronúncia: em **dirección**, o primeiro **c** soa /k/ e o segundo /θ/: di-rec-CIÓN. Em **esquina**, "
            "o **qu** soa /k/, sem o u."),
    ], practice=["e3", "e4", "e5"], minutes=4),
]

sentences = [
    S("s1", "Mi dirección es calle del Olivo, 12, 3.º B.", "Meu endereço é rua do Olivo, 12, 3º B.",
      tts="Mi dirección es calle del Olivo, doce, tercero be."),
    S("s2", "El código postal es 28012.", "O CEP é 28012.", tts="El código postal es dos, ocho, cero, uno, dos."),
    S("s3", "Hay un supermercado en la esquina.", "Tem um supermercado na esquina."),
    S("s4", "¿Al parque? ¡A pie! Está muy cerca.", "Para o parque? A pé! Fica muito perto."),
    S("s5", "¿Tienes un mapa del barrio?", "Você tem um mapa do bairro?"),
    S("s6", "La estación de tren está lejos.", "A estação de trem fica longe."),
    S("s7", "La estación de metro está a dos calles.", "A estação de metrô fica a duas quadras."),
    S("s8", "¿En metro o a pie?", "De metrô ou a pé?"),
]

situations = [
    SIT("d1", "Videochamada com o Thiago",
        "Thiago, amigo da Júlia, ainda está no Brasil, mas vai se mudar para Madrid. Ele liga por vídeo para "
        "saber como é o bairro novo dela.",
        ["thiago", "julia"], [
            L("d1-1", "thiago", "¡Hola, Júlia! ¿Qué tal Lavapiés?", "Oi, Júlia! E aí, como é Lavapiés?"),
            L("d1-2", "julia", "¡Muy bien! Es un barrio grande y hay muchas tiendas.", "Muito bom! É um bairro grande e tem muitas lojas."),
            L("d1-3", "thiago", "¿Hay un supermercado cerca?", "Tem um supermercado perto?",
              note="O Thiago quase disse ✗ ¿Tiene un supermercado cerca? Para perguntar se existe: hay."),
            L("d1-4", "julia", "Sí, hay uno en la esquina de mi calle.", "Tem, tem um na esquina da minha rua."),
            L("d1-5", "thiago", "¿Y el metro? ¿Está lejos?", "E o metrô? Fica longe?",
              note="O Thiago quase disse ✗ ¿Es lejos? Localização é com estar."),
            L("d1-6", "julia", "No, la estación está a dos calles.", "Não, a estação fica a duas quadras."),
            L("d1-7", "thiago", "¿Y cuál es tu dirección?", "E qual é o seu endereço?"),
            L("d1-8", "julia", "Calle del Olivo, 12, 3.º B.", "Rua do Olivo, 12, 3º B.",
              tts="Calle del Olivo, doce, tercero be."),
            L("d1-9", "thiago", "¿Tercero B? ¿Y el código postal?", "Terceiro B? E o CEP?"),
            L("d1-10", "julia", "Es el 28012.", "É 28012.", tts="Es el dos, ocho, cero, uno, dos."),
            L("d1-11", "thiago", "¿Y hay un museo en tu barrio?", "E tem um museu no seu bairro?"),
            L("d1-12", "julia", "Sí, hay un museo muy grande cerca de la estación.", "Tem, tem um museu muito grande perto da estação."),
            L("d1-13", "thiago", "¡Muy bien! ¡Hasta luego, Júlia!", "Muito bom! Até mais, Júlia!"),
        ], minutes=4),
    SIT("d2", "Texto: o bairro da Júlia",
        "Júlia escreve um texto curto para o grupo de conversa do bairro.",
        ["julia"], [
            L("d2-1", "julia", "Mi dirección es calle del Olivo, 12, 3.º B, en Lavapiés.",
              "Meu endereço é rua do Olivo, 12, 3º B, em Lavapiés.", tts="Mi dirección es calle del Olivo, doce, tercero be, en Lavapiés."),
            L("d2-2", "julia", "Mi piso es pequeño y tiene una terraza.", "Meu apartamento é pequeno e tem uma varanda."),
            L("d2-3", "julia", "En la esquina hay un supermercado y una farmacia.", "Na esquina tem um supermercado e uma farmácia."),
            L("d2-4", "julia", "La estación de metro está a dos calles.", "A estação de metrô fica a duas quadras."),
            L("d2-5", "julia", "Tengo que coger el metro y bajar en la tercera parada.",
              "Tenho que pegar o metrô e descer na terceira parada."),
            L("d2-6", "julia", "El parque está cerca y el hospital de Lucía está lejos.",
              "O parque fica perto e o hospital da Lucía fica longe."),
        ], minutes=2),
]

PASSAGE = ("Mi dirección es calle del Olivo, 12, 3.º B, en Lavapiés. Mi piso es pequeño y tiene una terraza. En la "
           "esquina hay un supermercado y una farmacia. La estación de metro está a dos calles. Tengo que coger el "
           "metro y bajar en la tercera parada. El parque está cerca y el hospital de Lucía está lejos.")

exercises = [
    MC("e1", "reading", "No endereço \"C/ del Olivo, 12, 3.º B\", o que quer dizer 3.º B?", "3.º B",
       ["Terceiro andar, porta B", "Bloco 3, casa B", "Rua 3, número B"], 0),
    MC("e2", "vocabulary", "Como se diz CEP em espanhol?", "CEP",
       ["el código postal", "la dirección", "la calle"], 0),
    FB("e3", "grammar", "Complete: a estação (conhecida) fica a duas quadras.", "La estación de metro [[a]] a dos calles.", {"a": ["está"]}),
    FB("e4", "grammar", "Complete: na esquina existe um supermercado.", "En la esquina [[a]] un supermercado.", {"a": ["hay"]}),
    MC("e5", "grammar", "Escolha a pergunta certa: \"Tem um supermercado perto?\"", "Tem um supermercado perto?",
       ["¿Hay un supermercado cerca?", "¿Tiene un supermercado cerca?", "¿Es un supermercado cerca?"], 0),
    MC("e6", "reading", "Leia o texto da Júlia e responda.", "O que tem na esquina?",
       ["Um supermercado e uma farmácia", "A estação de metrô", "Um parque e um museu"], 0, passage=PASSAGE),
    MC("e7", "reading", "Leia o texto da Júlia e responda.", "Em qual parada a Júlia desce do metrô?",
       ["Na terceira", "Na segunda", "Na primeira"], 0, passage=PASSAGE),
    MC("e8", "reading", "Leia o texto da Júlia e responda.", "O que fica longe?",
       ["O hospital da Lucía", "O parque", "A estação de metrô"], 0, passage=PASSAGE),
    LIS("e9", "Ouça e escolha o que foi dito.", "d1-6", "choose_text",
        ["No, la estación está a dos calles.", "No, la estación está a tres calles.", "No, la estación está lejos."], 0),
    LIS("e10", "Ouça e escreva o código postal, só com algarismos.", "s2", "dictation", accept=["28012"]),
    ORD("e11", "Monte a frase.", "s7"),
    MC("e12", "vocabulary", "Qual é o gênero de mapa?", "___ mapa", ["el", "la"], 0,
       "Masculino, apesar do -a: el mapa."),
]

LESSON = LESSON(
    "basico-t3-l5", "basico-t3", "Integração: um bairro novo",
    "O bairro da Júlia: o endereço espanhol, a videochamada com o Thiago e um texto sobre Lavapiés.",
    ["Ler e dizer um endereço espanhol", "Descrever o bairro com hay, está, cerca e lejos",
     "Entender um diálogo longo e um texto de descrição"],
    30, 60, vocabulary, grammar, sentences, situations, exercises)
