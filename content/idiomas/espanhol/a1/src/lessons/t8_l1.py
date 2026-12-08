from common import *

FORMS = ""

vocabulary = [
    V("v-alto", "alto, alta", "alto, alta", "adj.", "/ˈalto, ˈalta/", ["s1"]),
    V("v-bajo", "bajo, baja", "baixo, baixa", "adj.", "/ˈbaxo, ˈbaxa/", ["s3"], note="Com j: bajo, baja."),
    V("v-delgado", "delgado, delgada", "magro, magra", "adj.", "/delˈɡado, delˈɡada/", ["s9"],
      note="Magro em espanhol é delgado (flaco é mais informal)."),
    V("v-rubio", "rubio, rubia", "loiro, loira", "adj.", "/ˈrubjo, ˈrubja/", ["s5"], tags=FALSO_AMIGO,
      note="≠ português: rubio é loiro. Ruivo em espanhol é pelirrojo."),
    V("v-moreno", "moreno, morena", "moreno, morena; de cabelo escuro", "adj.", "/moˈɾeno, moˈɾena/", ["s1"],
      note="Na Espanha, moreno é sobretudo quem tem cabelo escuro. Estar moreno é estar bronzeado."),
    V("v-pelirrojo", "pelirrojo, pelirroja", "ruivo, ruiva", "adj.", "/peliˈroxo, peliˈroxa/", ["d1-6"],
      note="Pelo (cabelo) + rojo (vermelho)."),
    V("v-pelo", "el pelo", "o cabelo", "subst. m.", "/el ˈpelo/", ["s2"],
      note="O cabelo é el pelo (cabello é mais formal). Sempre no singular: tiene el pelo largo."),
    V("v-ojos", "los ojos", "os olhos", "subst. m.", "/los ˈoxos/", ["s11"], note="No singular: el ojo."),
    V("v-largo", "largo, larga", "comprido, comprida", "adj.", "/ˈlaɾɡo, ˈlaɾɡa/", ["s4"], tags=FALSO_AMIGO,
      note="≠ português: largo é comprido. Largo em português é ancho."),
    V("v-corto", "corto, corta", "curto, curta", "adj.", "/ˈkoɾto, ˈkoɾta/", ["s2"]),
    V("v-guapo", "guapo, guapa", "bonito, bonita (pessoa)", "adj.", "/ˈɡwapo, ˈɡwapa/", ["s13"],
      note="Para pessoas, guapo é o elogio mais comum na Espanha. Para coisas e lugares, bonito."),
    V("v-simpatico", "simpático, simpática", "simpático, simpática", "adj.", "/simˈpatiko, simˈpatika/", ["s7"]),
]

grammar = [
    G("g1", "¿Cómo es? Ser + adjetivo", [
        TXT("Para descrever como uma pessoa é (aparência e jeito), use **ser** + adjetivo. O adjetivo concorda com a "
            "pessoa: **Sergio es alto**, **Bruna es baja**, **los hijos de Javier son rubios**. A pergunta é **¿Cómo "
            "es?** (como ele é?), e para a própria pessoa, **¿Cómo eres?**"),
        TAB(["Pessoa", "Masculino", "Feminino", "Plural"], [
            ["alto", "es alto", "es alta", "son altos, son altas"],
            ["moreno", "es moreno", "es morena", "son morenos, son morenas"],
            ["simpático", "es simpático", "es simpática", "son simpáticos, son simpáticas"],
        ]),
        EX("s1"), EX("s3"), EX("s7"), EX("s8"), EX("s10"),
        WARN("✗ Bruna es bajo. → ✓ Bruna es baja.\n\n"
             "✗ Mi hermano es magro. → ✓ Mi hermano es delgado."),
        TIP("Pronúncia, o foco do Tópico: os **heterotônicos**, palavras parecidas com o português, mas com a força em "
            "outra sílaba. Você já viu **teléfono** (te-LÉ-fo-no) e **academia** (a-ca-DE-mia). O acento escrito "
            "mostra a sílaba forte: **simpático** (sim-PÁ-ti-co) tem a força no mesmo lugar do português."),
    ], practice=["e1", "e6", "e8"], minutes=5),
    G("g2", "Tener el pelo…, tener los ojos…", [
        TXT("Para o cabelo e os olhos, use **tener** + artigo: **Tiene el pelo largo**, **Tiene el pelo corto y "
            "rubio**, **Tiene los ojos grandes**. O cabelo vem sempre no singular (el pelo), e os olhos no plural, "
            "então o adjetivo também vai para o plural: los ojos grandes."),
        PAT("Descrever o cabelo", ("Tiene", None), ("el pelo", None), ("largo / corto / rubio", "adjetivo")),
        EX("s2"), EX("s4"), EX("s11"),
        WARN("✗ Es el pelo largo. → ✓ Tiene el pelo largo.\n\n"
             "✗ Tiene el cabelo corto. → ✓ Tiene el pelo corto.\n\n"
             "✗ Tiene los ojos grande. → ✓ Tiene los ojos grandes."),
    ], practice=["e4", "e5"], minutes=4),
    G("g3", "Rubio, largo e as cores do cabelo", [
        TXT("Dois falsos amigos clássicos: **rubio** é loiro (ruivo é **pelirrojo**) e **largo** é comprido (largo, "
            "em português, é ancho). Com o cabelo: **rubio** (loiro), **moreno** (escuro), **pelirrojo** (ruivo)."),
        EX("s5"), EX("s12"), EX("s9"), EX("s13"),
        WARN("✗ Es rubia (querendo dizer ruiva). → ✓ Es pelirroja.\n\n"
             "✗ La calle es muy larga (querendo dizer larga, ampla). → ✓ La calle es muy ancha."),
        CULT("Na Espanha, **guapo** e **guapa** são elogios do dia a dia, até entre amigos e na família: ¡Qué guapa "
             "estás! Para coisas e lugares, o adjetivo é **bonito**: una plaza bonita."),
    ], practice=["e2", "e3", "e7", "e13"], minutes=4),
]

sentences = [
    S("s1", "Mi hermano es alto y moreno.", "Meu irmão é alto e moreno."),
    S("s2", "Tiene el pelo corto.", "Ele tem o cabelo curto."),
    S("s3", "Bruna es baja y morena.", "A Bruna é baixa e morena."),
    S("s4", "Bruna tiene el pelo muy largo.", "A Bruna tem o cabelo muito comprido."),
    S("s5", "Lucas es rubio y tiene el pelo corto.", "O Lucas é loiro e tem o cabelo curto."),
    S("s7", "Sergio es muy simpático.", "O Sergio é muito simpático."),
    S("s8", "¿Cómo es tu hermana?", "Como é a sua irmã?"),
    S("s9", "Es delgada y muy guapa.", "Ela é magra e muito bonita."),
    S("s10", "Thiago no es alto, pero tampoco es bajo.", "O Thiago não é alto, mas também não é baixo."),
    S("s11", "Tiene los ojos grandes y el pelo rubio.", "Ela tem os olhos grandes e o cabelo loiro."),
    S("s12", "Los hijos de Javier son rubios.", "Os filhos do Javier são loiros."),
    S("s13", "Es un chico muy guapo.", "É um rapaz muito bonito."),
]

situations = [
    SIT("d1", "A foto do Sergio",
        "Segunda, 2 de novembro, no fim da tarde, antes do plantão da Lucía. O Thiago vê uma foto na sala e pergunta quem são as pessoas.",
        ["thiago", "lucia"], [
            L("d1-1", "thiago", "Lucía, ¿quién es el chico de la foto?", "Lucía, quem é o rapaz da foto?"),
            L("d1-2", "lucia", "Es mi hermano, Sergio. Tiene veinticinco años.", "É o meu irmão, o Sergio. Ele tem vinte e cinco anos."),
            L("d1-3", "thiago", "¿Cómo es?", "Como ele é?"),
            L("d1-4", "lucia", "Es alto y moreno, y es muy simpático.", "É alto e moreno, e é muito simpático."),
            L("d1-5", "thiago", "¿Y la chica es rubia?", "E a moça é loira?",
              note="O Thiago queria dizer ruiva, mas rubia é loira. Ruiva em espanhol é pelirroja."),
            L("d1-6", "lucia", "No, rubia no. Es pelirroja, como mi madre.", "Não, loira não. É ruiva, como a minha mãe."),
            L("d1-7", "thiago", "Ah, sí. Y tiene el pelo muy largo.", "Ah, é. E tem o cabelo muito comprido."),
            L("d1-8", "lucia", "Es la novia de Sergio. Es muy guapa, ¿no?", "É a namorada do Sergio. Ela é muito bonita, né?"),
        ], minutes=3),
    SIT("d2", "A irmã da Júlia",
        "Segunda, 2 de novembro, no escritório. O Javier vê uma foto na mesa da Júlia.",
        ["javier", "julia"], [
            L("d2-1", "javier", "¿Quién es la chica de la foto?", "Quem é a moça da foto?"),
            L("d2-2", "julia", "Es mi hermana, Bruna. Es estudiante.", "É a minha irmã, a Bruna. É estudante."),
            L("d2-3", "javier", "¿Cómo es?", "Como ela é?"),
            L("d2-4", "julia", "Es baja y delgada, y tiene el pelo largo.", "É baixa e magra, e tem o cabelo comprido."),
            L("d2-5", "javier", "Mis hijos son rubios, como Ana.", "Os meus filhos são loiros, como a Ana."),
            L("d2-6", "julia", "¿Y Ana es alta?", "E a Ana é alta?"),
            L("d2-7", "javier", "No, es baja. Yo soy alto y moreno, como mi madre.",
              "Não, é baixa. Eu sou alto e moreno, como a minha mãe."),
        ], minutes=2),
]

exercises = [
    MC("e1", "grammar", "Qual forma completa?", "Bruna es ___ y morena.", ["baja", "bajo", "bajas"], 0,
       "Bruna é feminino singular: baja."),
    MC("e2", "vocabulary", "Em espanhol, rubio é…", "rubio", ["loiro", "ruivo", "moreno"], 0,
       "Ruivo é pelirrojo."),
    MC("e3", "vocabulary", "Como se diz \"cabelo comprido\"?", "cabelo comprido",
       ["el pelo largo", "el pelo ancho", "el pelo corto"], 0, "Largo em espanhol é comprido; ancho é largo."),
    FB("e4", "grammar", "Complete com o verbo tener (ela).", "Bruna [[a]] el pelo largo.", {"a": ["tiene"]}),
    MC("e5", "grammar", "Escolha a frase certa: \"Ele tem o cabelo curto.\"", "Ele tem o cabelo curto.",
       ["Tiene el pelo corto.", "Es el pelo corto.", "Está el pelo corto."], 0, "Para o cabelo: tener el pelo…"),
    MC("e6", "grammar", "Qual forma completa?", "Los hijos de Javier son ___.", ["rubios", "rubio", "rubias"], 0,
       "Hijos é masculino plural: rubios."),
    FB("e7", "vocabulary", "Complete: \"Ela é ruiva.\"", "Es [[a]].", {"a": ["pelirroja"]},
       "Ruiva é pelirroja; rubia é loira."),
    MC("e8", "grammar", "Qual pergunta pede a descrição de uma pessoa?", "Como ele é?",
       ["¿Cómo es?", "¿Cómo está?", "¿Qué es?"], 0, "¿Cómo es? pergunta como a pessoa é."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s1", "choose_text",
        ["Mi hermano es alto y moreno.", "Mi hermano es bajo y moreno.", "Mi hermano es alto y rubio."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s7", "choose_translation",
        ["O Sergio é muito simpático.", "O Sergio é muito alto.", "O Sergio não é simpático."], 0),
    ORD("e11", "Monte a frase.", "s11"),
    LIS("e12", "Ouça e escreva a frase.", "s9", "dictation", accept=["Es delgada y muy guapa."]),
    MC("e13", "vocabulary", "Na frase \"Bruna es delgada\", delgada é…", "Bruna es delgada.",
       ["magra", "alta", "loira"], 0),
]

LESSON = LESSON(
    "basico-t8-l1", "basico-t8", "¿Cómo es?",
    "Descrever pessoas com ser + adjetivo e tener el pelo…, com os falsos amigos rubio e largo.",
    ["Descrever pessoas com ser + adjetivo", "Falar do cabelo e dos olhos com tener",
     "Não cair em rubio (loiro) e largo (comprido)", "Perguntar ¿Cómo es?"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
