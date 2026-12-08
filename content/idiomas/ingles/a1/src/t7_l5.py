from alpha import *

TOPIC = "basico-t7"

SENTENCES = [
    S("t7l5-s1", "Let's go to the zoo!", "Vamos ao zoológico!", highlight=["Let's go"]),
    S("t7l5-s2", "Do you want to play soccer? Yes, I do.", "Você quer jogar futebol? Quero, sim.", highlight=["want to play"]),
    S("t7l5-s3", "That's a good idea.", "É uma boa ideia."),
    S("t7l5-s4", "Why not? Let's go!", "Por que não? Vamos!"),
    S("t7l5-s5", "Let's have a party on Friday.", "Vamos fazer uma festa na sexta.", literal="Vamos ter uma festa na sexta."),
    S("t7l5-s6", "I want a new bike.", "Eu quero uma bicicleta nova."),
    S("t7l5-s7", "Rafa doesn't want to work on Sunday.", "O Rafa não quer trabalhar no domingo."),
]

MESSAGE = [
    ("Hi, friends! Do you want to go to the zoo on Saturday?", "Oi, gente! Vocês querem ir ao zoológico no sábado?"),
    ("The Lincoln Park Zoo is free, and it's really beautiful.", "O zoológico do Lincoln Park é de graça e é muito bonito."),
    ("Let's meet at the café at ten.", "Vamos nos encontrar no café às dez."),
    ("Then, let's have lunch at Sam's family's restaurant.", "Depois, vamos almoçar no restaurante da família do Sam."),
    ("Call me, OK? Bia.", "Me liguem, tá? Bia."),
]

SITUATIONS = [
    SIT("t7l5-d1", "A mensagem da Bia",
        "Texto narrado: na quinta à noite, a Bia manda uma mensagem para o grupo dos amigos.",
        [L(f"t7l5-d1-{i + 1}", "bia", en, pt) for i, (en, pt) in enumerate(MESSAGE)], 2),
    SIT("t7l5-d2", "Os planos do fim de semana",
        "Sexta à noite, no café. Os amigos respondem à mensagem da Bia ao vivo.",
        [
            L("t7l5-d2-1", "rafa", "The zoo? I don't really like zoos. Let's play soccer in the park!", "O zoológico? Eu não gosto muito de zoológico. Vamos jogar futebol no parque!",
              note="O Rafa quase disse *Let's to play soccer*. Depois de *Let's*, o verbo vem direto, sem *to*."),
            L("t7l5-d2-2", "emma", "Soccer? I think the zoo is a great idea.", "Futebol? Eu acho o zoológico uma ótima ideia."),
            L("t7l5-d2-3", "sam", "I work on Saturday morning, but let's have lunch together!", "Eu trabalho no sábado de manhã, mas vamos almoçar juntos!"),
            L("t7l5-d2-4", "bia", "Rafa, do you want to play soccer on Sunday?", "Rafa, você quer jogar futebol no domingo?"),
            L("t7l5-d2-5", "rafa", "On Sunday? Why not? Sundays are boring!", "No domingo? Por que não? Domingo é chato!"),
            L("t7l5-d2-6", "emma", "OK! Let's go to the zoo on Saturday and play soccer on Sunday.", "Beleza! Vamos ao zoológico no sábado e jogar futebol no domingo."),
            L("t7l5-d2-7", "bia", "Good idea! And let's have a party at my apartment on Sunday night.", "Boa ideia! E vamos fazer uma festa no meu apartamento no domingo à noite."),
            L("t7l5-d2-8", "rafa", "A party? I love parties!", "Uma festa? Eu adoro festas!"),
        ], 2),
]

VOCAB = [
    V("v-lets", "Let's…", "Vamos…", "expressão", "lets", "t7l5-s1", note="*Let's* = *let us*. Sempre com apóstrofo e com o verbo direto: *Let's go*. *Lets* sem apóstrofo é outra palavra."),
    V("v-want", "want", "querer", "verbo", "wɑːnt", "t7l5-s6", note="*Want* + coisa (*I want a bike*) ou *want to* + verbo (*I want to play*). Para pedir em loja ou restaurante, prefira *I'd like* (T6)."),
    V("v-idea", "idea", "ideia", "substantivo", "aɪˈdiːə", "t7l5-s3", note="Sílaba forte no meio: \"ai-DÍ-ə\". *Good idea!* = boa ideia!"),
    V("v-why-not", "Why not?", "Por que não?", "expressão", "ˌwaɪ ˈnɑːt", "t7l5-s4", note="Para aceitar um convite com animação."),
    V("v-party", "party", "festa", "substantivo", "ˈpɑːrɾi", "t7l5-s5", note="Plural: *parties*. Fazer uma festa: *have a party*."),
    V("v-zoo", "zoo", "zoológico", "substantivo", "zuː", "t7l5-s1", note="Com /z/: \"zú\"."),
]

GRAMMAR = [
    G("g-lets", "Let's…: fazer convites e sugestões", 5, [
        T("Para sugerir algo para o grupo (\"vamos…\"), use **Let's** + verbo na forma básica. Não é preciso nenhum tempo futuro: o dia fica no fim da frase.\n\n"
          "- *Let's go to the zoo on Saturday.*\n- *Let's have lunch together.*\n\nPara responder: **Good idea!**, **Why not?**, **OK!** Para recusar com educação: *Sorry, I work on Saturday.*"),
        PAT("Sugestão", "Let's", "<verbo base>", "<resto>."),
        EX("t7l5-s1"), EX("t7l5-s4"), EX("t7l5-s5"),
        WARN("- ✗ *Let's to go.* → ✓ *Let's go.*\n- ✗ *Lets go.* (sem apóstrofo) → ✓ *Let's go.*\n- ✗ *We go to the zoo?* (para sugerir) → ✓ *Let's go to the zoo!*"),
        TIP("**Pronúncia:** *Let's* é uma sílaba só, com /ts/ no fim: \"léts\". *Let's go* soa quase \"lets-GÔU\", com o *go* mais forte."),
    ], practice=["e1", "e3", "e4"]),
    G("g-want-to", "Want e Do you want to…?", 5, [
        T("**Want** (querer) aceita coisa ou verbo. Com verbo, coloque **to**: *I want **to** play.* Para convidar alguém, pergunte **Do you want to…?**\n\n"
          "- *I want a new bike.*\n- *Do you want to play soccer?* → *Yes, I do.* / *Why not?*\n- *Rafa doesn't want to work on Sunday.*"),
        EX("t7l5-s6"), EX("t7l5-s2"), EX("t7l5-s7"),
        WARN("- ✗ *Do you want play?* → ✓ *Do you want **to** play?*\n- *Let's* não leva *to*; *want* leva: *Let's play* × *I want to play*."),
        CULT("O Lincoln Park Zoo, em Chicago, é um dos poucos zoológicos grandes dos EUA com entrada gratuita, aberto o ano todo. Nos fins de semana, os parques da cidade ficam cheios de gente jogando futebol, beisebol e vôlei."),
    ], practice=["e2", "e9"]),
]

PASSAGE = " ".join(en for en, _ in MESSAGE)

EXERCISES = [
    MC("e1", "grammar", "Complete a sugestão.", "Let's ___ to the zoo!", ["go", "to go", "going"], 0, "Depois de *Let's*, o verbo vem direto."),
    MC("e2", "grammar", "Complete o convite.", "Do you want ___ soccer?", ["to play", "play", "playing"], 0, "*Want* + *to* + verbo."),
    FB("e3", "grammar", "Complete: \"Vamos fazer uma festa na sexta.\"", "[[1]] have a party on Friday.", [["Let's"]]),
    MC("e4", "grammar", "Um amigo diz: *Let's go to the zoo!* Você gostou da ideia. Responda.", "Let's go to the zoo!", ["Good idea!", "Yes, I am.", "Yes, I let's."], 0),
    MC("e5", "reading", "Leia a mensagem da Bia e responda.", "Where do they meet on Saturday?", ["At the café.", "At the zoo.", "At the restaurant."], 0, passage=PASSAGE),
    MC("e6", "reading", "Leia a mensagem da Bia e responda.", "Is the zoo expensive?", ["No, it's free.", "Yes, it's expensive.", "Yes, it's ten dollars."], 0, passage=PASSAGE),
    MC("e7", "reading", "Leia a mensagem da Bia e responda.", "What time do they meet?", ["At ten.", "At two.", "At eight."], 0, passage=PASSAGE),
    MC("e8", "vocabulary", "O que significa *Why not?*", "Why not? Let's go!", ["Por que não?", "Por quê?", "Porque não."], 0),
    FB("e9", "grammar", "Complete: \"O Rafa não quer trabalhar no domingo.\"", "Rafa doesn't [[1]] to work on Sunday.", [["want"]]),
    LS("e10", "Qual frase você ouviu?", "t7l5-d2-6", "choose_text",
       ["OK! Let's go to the zoo on Saturday and play soccer on Sunday.", "OK! Let's go to the zoo on Sunday and play soccer on Saturday.",
        "OK! Let's go to the park on Saturday and play soccer on Sunday."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l5-s7", "choose_translation",
       ["O Rafa não quer trabalhar no domingo.", "O Rafa não trabalha no domingo.", "O Rafa quer trabalhar no domingo."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l5-s1", "dictation", accept=["Let's go to the zoo!"]),
    ORD("e13", "Monte a pergunta: \"Você quer jogar futebol? Quero, sim.\"", sentence="t7l5-s2", use=P),
]

LESSON = lesson(
    "basico-t7-l5", TOPIC, "Integração: um fim de semana com amigos",
    "A mensagem da Bia e os planos do fim de semana com Let's…, Do you want to…? e tudo do Tópico 7: gostos, esportes, pronomes e opiniões.",
    ["Fazer sugestões com Let's…", "Convidar com Do you want to…? e responder com Good idea! / Why not?",
     "Combinar planos usando os gostos, os esportes e as opiniões do Tópico 7"],
    25, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
