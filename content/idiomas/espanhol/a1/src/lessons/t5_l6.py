from common import *

FORMS = ""

vocabulary = [
    V("v-mensaje", "el mensaje", "a mensagem", "subst. m.", "/el menˈsaxe/", ["s1"],
      note="Masculino, como todas as palavras em -aje (T4-l3): el mensaje, el viaje, el equipaje."),
    V("v-vecino", "el vecino, la vecina", "o vizinho, a vizinha", "subst.", "/el beˈθino, la beˈθina/", ["s2"],
      forms=["vecino", "vecina"], note="O c antes de i soa /θ/ na Espanha: ve-ci-no."),
    V("v-tranquilo", "tranquilo, tranquila", "tranquilo, tranquila; calmo", "adj.", "/tɾanˈkilo, tɾanˈkila/", ["s6"],
      note="Sem trema e com qu = /k/: tran-qui-lo."),
    V("v-portal", "el portal", "a entrada do prédio; o hall", "subst. m.", "/el poɾˈtal/", ["s9"],
      note="Na Espanha, el portal é a porta da rua do prédio e o hall de entrada."),
    V("v-ruido", "el ruido", "o barulho", "subst. m.", "/el ˈrwido/", ["s5"],
      note="O r inicial é forte, e ui é uma sílaba só: /ˈrwido/."),
    V("v-nuevo", "nuevo, nueva", "novo, nova", "adj.", "/ˈnwebo, ˈnweba/", ["s7"],
      note="Com ue: **nue**-vo. Soy nuevo en el barrio = sou novo no bairro."),
]

grammar = [
    G("g1", "Revisão: os grupos de irregulares", [
        TXT("Todos os irregulares do T5 cabem em poucos grupos. A dica é a **bota**: nos grupos que mudam o radical, "
            "a troca aparece em yo, tú, él e ellos (o desenho da bota na tabela) e some em nosotros e vosotros."),
        TAB(["Grupo", "yo", "nosotros"], [
            ["e > ie (querer)", "quiero", "queremos"],
            ["o > ue (poder)", "puedo", "podemos"],
            ["u > ue (jugar)", "juego", "jugamos"],
            ["e > i (pedir)", "pido", "pedimos"],
            ["yo em -go (hacer, salir, poner, traer)", "hago, salgo, pongo, traigo", "hacemos, salimos"],
            ["-go + troca (venir, decir)", "vengo, digo", "venimos, decimos"],
            ["outros yo (conocer, saber, ver, dar)", "conozco, sé, veo, doy", "conocemos, sabemos"],
            ["ir", "voy", "vamos"],
        ]),
        EX("s5"), EX("s7"), EX("s14"),
        WARN("✗ No durmo bien. → ✓ No duermo bien.\n\n"
             "✗ Sou novo en el barrio. → ✓ Soy nuevo en el barrio.\n\n"
             "✗ Conozco doña Carmen. → ✓ Conozco a doña Carmen.\n\n"
             "✗ Vuelvo en casa a las nueve. → ✓ Vuelvo a casa a las nueve."),
        TIP("Pronúncia: os ditongos do T5 sempre ficam numa sílaba só, e é ali que cai a força: **nue**-vo, "
            "**rui**-do, **quie**-ro. Quando a palavra foge da regra da tônica, aparece o acento gráfico: "
            "**sé**, **adónde**, **pedís**."),
    ], practice=["e1", "e2", "e3", "e4", "e6"], minutes=6),
    G("g2", "Usted com os irregulares", [
        TXT("Doña Carmen trata quem não conhece por **usted**. O verbo vai na forma de **él, ella**, com a mesma "
            "irregularidade: **¿Usted sale por la noche?** **¿Usted conoce a Pablo?** **¿Es usted el amigo de "
            "Júlia?**"),
        EX("s13"), EX("s8"),
        TIP("Com usted, o pronome aparece mais do que com tú, por respeito e para evitar confusão com él: "
            "**¿Usted viene mañana?**"),
    ], practice=["e5", "e9"], minutes=4),
]

sentences = [
    S("s1", "Tengo un mensaje de Lucía.", "Tenho uma mensagem da Lucía."),
    S("s2", "Doña Carmen es mi vecina.", "A dona Carmen é minha vizinha."),
    S("s3", "Mis vecinos son muy tranquilos.", "Meus vizinhos são muito tranquilos."),
    S("s5", "Hay mucho ruido en la calle.", "Tem muito barulho na rua."),
    S("s6", "Lavapiés no es un barrio tranquilo.", "Lavapiés não é um bairro tranquilo."),
    S("s7", "Soy nuevo en el barrio.", "Sou novo no bairro."),
    S("s8", "¿Usted conoce a mi vecino?", "O senhor conhece o meu vizinho?"),
    S("s9", "El portal está a la derecha del bar.", "A entrada do prédio fica à direita do bar."),
    S("s10", "Escribo un mensaje a Júlia.", "Escrevo uma mensagem para a Júlia."),
    S("s11", "Tengo un móvil nuevo.", "Tenho um celular novo."),
    S("s12", "La tienda nueva cierra a las diez.", "A loja nova fecha às dez."),
    S("s13", "¿Usted sale por la noche?", "A senhora sai à noite?"),
    S("s14", "Doña Carmen se acuesta a las diez.", "A dona Carmen vai para a cama às dez."),
]

situations = [
    SIT("d1", "No portal, com doña Carmen",
        "Sábado, 17 de outubro, dez da manhã. O Thiago sai do prédio e encontra uma senhora no portal. É doña "
        "Carmen, a vizinha e dona do apartamento da Júlia. Ela não conhece o Thiago e usa usted.",
        ["carmen", "thiago"], [
            L("d1-1", "carmen", "Buenos días. ¿Es usted el amigo de Júlia?", "Bom dia. O senhor é o amigo da Júlia?"),
            L("d1-2", "thiago", "Sí, me llamo Thiago. ¿Usted es doña Carmen?", "Sou, me chamo Thiago. A senhora é a dona Carmen?"),
            L("d1-3", "carmen", "Sí, soy yo. Encantada. ¿Qué tal en Madrid?", "Sim, sou eu. Muito prazer. Como vai em Madrid?"),
            L("d1-4", "thiago", "Muy bien, gracias. Por la noche no duermo bien.", "Muito bem, obrigado. À noite não durmo bem.",
              note="O Thiago quase disse ✗ No durmo bien. Dormir muda para duermo."),
            L("d1-5", "carmen", "¿No duerme bien? ¿Por el ruido?", "Não dorme bem? Por causa do barulho?"),
            L("d1-6", "thiago", "Sí. Hay mucho ruido en la calle.", "Sim. Tem muito barulho na rua."),
            L("d1-7", "carmen", "Es Lavapiés. No es un barrio tranquilo.", "É Lavapiés. Não é um bairro tranquilo."),
            L("d1-8", "thiago", "¿Y usted sale por la noche?", "E a senhora sai à noite?"),
            L("d1-9", "carmen", "No, nunca salgo por la noche. Me acuesto a las diez.",
              "Não, nunca saio à noite. Vou para a cama às dez."),
            L("d1-10", "thiago", "¿Y sus nietos vienen a su casa?", "E os seus netos vêm à sua casa?"),
            L("d1-11", "carmen", "Sí, vienen los sábados por la tarde. ¿Usted conoce a Pablo?",
              "Vêm, aos sábados à tarde. O senhor conhece o Pablo?"),
            L("d1-12", "thiago", "No, no conozco a Pablo. Soy nuevo en el barrio.", "Não, não conheço o Pablo. Sou novo no bairro.",
              note="O Thiago quase disse ✗ Sou novo. Em espanhol: soy nuevo."),
            L("d1-13", "carmen", "¡Bienvenido al barrio, Thiago!", "Bem-vindo ao bairro, Thiago!"),
        ], minutes=4),
    SIT("d2", "Texto: a mensagem do Thiago",
        "Logo depois, o Thiago escreve uma mensagem para a Júlia, que saiu cedo e passa o dia fora.",
        ["thiago"], [
            L("d2-1", "thiago", "Hola, Júlia. Ahora conozco a doña Carmen, tu vecina.",
              "Oi, Júlia. Agora conheço a dona Carmen, sua vizinha."),
            L("d2-2", "thiago", "Hablamos en el portal.", "Conversamos no portal."),
            L("d2-3", "thiago", "Ahora voy al centro con Lucía.", "Agora vou ao centro com a Lucía."),
            L("d2-4", "thiago", "Vuelvo a casa a las nueve.", "Volto para casa às nove."),
            L("d2-5", "thiago", "¡Y traigo la cena!", "E eu trago o jantar!"),
            L("d2-6", "thiago", "Por la noche vamos juntos a la fiesta de la plaza.", "À noite vamos juntos à festa da praça."),
        ], minutes=2),
]

PASSAGE = ("Nunca salgo por la noche. Me acuesto a las diez. Mis nietos vienen los sábados por la tarde.")

exercises = [
    FB("e1", "grammar", "Complete com o verbo dormir (yo).", "No [[a]] bien por el ruido.", {"a": ["duermo"]}),
    FB("e2", "grammar", "Complete com o verbo salir (yo).", "Nunca [[a]] por la noche.", {"a": ["salgo"]}),
    FB("e3", "grammar", "Complete com o verbo venir (ellos).", "Los sábados mis nietos [[a]] a mi casa.",
       {"a": ["vienen"]}),
    MC("e4", "grammar", "Escolha a frase certa: \"Sou novo no bairro.\"", "Sou novo no bairro.",
       ["Soy nuevo en el barrio.", "Sou nuevo en el barrio.", "Soy novo en el barrio."], 0),
    MC("e5", "grammar", "Doña Carmen pergunta ao Thiago, com usted, se ele conhece o Pablo. Qual forma completa?",
       "¿Usted ___ a Pablo?", ["conoce", "conoces", "conozco"], 0, "Usted usa a forma de él: conoce."),
    MC("e6", "grammar", "Escolha a frase certa: \"Conheço a vizinha da Júlia.\"", "Conheço a vizinha da Júlia.",
       ["Conozco a la vecina de Júlia.", "Conozco la vecina de Júlia.", "Sé a la vecina de Júlia."], 0,
       "Pessoa: conocer + a pessoal."),
    MC("e7", "vocabulary", "Na frase \"Hay mucho ruido en la calle\", el ruido é…", "Hay mucho ruido en la calle.",
       ["o barulho", "o trânsito", "a festa"], 0),
    FB("e8", "vocabulary", "Complete: \"Lavapiés não é um bairro calmo.\"", "Lavapiés no es un barrio [[a]].",
       {"a": ["tranquilo"]}),
    LIS("e9", "Ouça e escolha o que foi dito.", "d1-9", "choose_text",
        ["No, nunca salgo por la noche. Me acuesto a las diez.", "No, nunca salgo por la noche. Me acuesto a las doce.",
         "No, nunca salgo por la tarde. Me acuesto a las diez."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s1", "choose_translation",
        ["Tenho uma mensagem da Lucía.", "Tenho uma mesa da Lucía.", "Escrevo uma mensagem para a Lucía."], 0),
    ORD("e11", "Monte a frase.", "d2-3"),
    LIS("e12", "Ouça e escreva a frase.", "s7", "dictation", accept=["Soy nuevo en el barrio."]),
    MC("e13", "reading", "Leia o que doña Carmen diz. A que horas ela vai para a cama?", "A que horas ela vai para a cama?",
       ["Às dez", "À meia-noite", "Às nove"], 0, passage=PASSAGE),
    MC("e14", "reading", "Leia de novo. Quem visita doña Carmen aos sábados?", "Quem visita doña Carmen aos sábados?",
       ["Os netos dela", "O Thiago", "A Júlia e a Lucía"], 0, passage=PASSAGE),
]

LESSON = LESSON(
    "basico-t5-l6", "basico-t5", "Integração: o sábado do Thiago",
    "Revisão dos irregulares do presente num sábado em Lavapiés: o Thiago conhece doña Carmen.",
    ["Revisar todos os grupos de irregulares do presente", "Usar os irregulares com usted",
     "Falar do bairro, dos vizinhos e do barulho", "Escrever uma mensagem curta com planos do dia"],
    30, 60, vocabulary, grammar, sentences, situations, exercises)
