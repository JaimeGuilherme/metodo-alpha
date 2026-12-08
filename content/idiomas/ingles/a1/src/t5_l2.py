from alpha import *

TOPIC = "basico-t5"
PV = ["phrasal-verb"]

SENTENCES = [
    S("t5l2-s1", "She goes back home at nine.", "Ela volta para casa às nove.", highlight=["goes back"]),
    S("t5l2-s2", "Linda doesn't have a dog.", "A Linda não tem cachorro.", highlight=["doesn't have"]),
    S("t5l2-s3", "She has a cat.", "Ela tem um gato."),
    S("t5l2-s4", "Does Sam live with his family?", "O Sam mora com a família?", highlight=["Does"]),
    S("t5l2-s5", "Yes, he does.", "Sim, mora."),
    S("t5l2-s6", "His uncle and aunt live in Mexico.", "O tio e a tia dele moram no México."),
    S("t5l2-s7", "Does he go back to Mexico every year? Yes, he does.", "Ele volta para o México todo ano? Volta, sim."),
    S("t5l2-s8", "Emma doesn't have a car. She has a bike.", "A Emma não tem carro. Ela tem uma bicicleta."),
    S("t5l2-s9", "Where does Tom live?", "Onde o Tom mora?", highlight=["does"]),
    S("t5l2-s10", "What time does the café open?", "A que horas o café abre?"),
    S("t5l2-s11", "My cousins are my relatives, too.", "Os meus primos também são meus parentes."),
    S("t5l2-s12", "Tom and his family go to the park together.", "O Tom e a família vão juntos ao parque."),
    S("t5l2-s13", "Rafa only has one bag.", "O Rafa só tem uma mala."),
    S("t5l2-s14", "Davi is a student, and he also works on Saturday.", "O Davi é estudante e também trabalha no sábado.", highlight=["also"]),
    S("t5l2-s15", "Do you have a pet? No, I don't.", "Você tem um bicho de estimação? Não, não tenho."),
]

SITUATIONS = [
    SIT("t5l2-d1", "Perguntas do Rafa",
        "Domingo à tarde. O Rafa, ainda dormindo no sofá da Bia, quer saber tudo sobre os vizinhos.",
        [
            L("t5l2-d1-1", "rafa", "Bia, does Linda have a dog?", "Bia, a Linda tem cachorro?"),
            L("t5l2-d1-2", "bia", "No, she doesn't. She has a cat.", "Não, não tem. Ela tem um gato."),
            L("t5l2-d1-3", "rafa", "And does Sam live here?", "E o Sam mora aqui?",
              note="O Rafa quase disse *Sam lives here?*. Na pergunta, o -s vai para o *does*, e o verbo volta à forma básica: *Does Sam **live**…?*"),
            L("t5l2-d1-4", "bia", "No, he doesn't. He lives with his family. His uncle and aunt live in Mexico.",
              "Não, não mora. Ele mora com a família. O tio e a tia dele moram no México."),
            L("t5l2-d1-5", "rafa", "Does he go back to Mexico in December?", "Ele volta para o México em dezembro?"),
            L("t5l2-d1-6", "bia", "Yes, he does. He goes back every December.", "Volta, sim. Ele volta todo dezembro."),
            L("t5l2-d1-7", "rafa", "And Emma? Does she have a car?", "E a Emma? Ela tem carro?"),
            L("t5l2-d1-8", "bia", "No, she doesn't. She only has a bike. She goes to work by bike.", "Não, não tem. Ela só tem uma bicicleta. Ela vai trabalhar de bicicleta."),
        ], 2),
    SIT("t5l2-d2", "O sábado do Tom",
        "Sexta à tarde, no escritório. A Bia e a Emma falam do fim de semana do chefe.",
        [
            L("t5l2-d2-1", "bia", "Emma, does Tom work on Saturday?", "Emma, o Tom trabalha no sábado?"),
            L("t5l2-d2-2", "emma", "No, he doesn't. On Saturday, Tom and his family go to the park together.", "Não, não trabalha. No sábado, o Tom e a família vão juntos ao parque."),
            L("t5l2-d2-3", "bia", "What time does he go back home?", "A que horas ele volta para casa?"),
            L("t5l2-d2-4", "emma", "He goes back home at five. The children are tired!", "Ele volta para casa às cinco. As crianças voltam cansadas!"),
        ], 1),
]

VOCAB = [
    V("v-go-back", "go back", "voltar (para lá, para onde se estava antes)", "phrasal verb", "ˌɡoʊ ˈbæk", "t5l2-s1",
      note="*Go* = ir; *back* = de volta. Quem fala está **longe** do destino: *He goes back to Mexico.* Compare com *come back* (T4), quando a pessoa volta para onde quem fala está.", tags=PV),
    V("v-uncle", "uncle", "tio", "substantivo", "ˈʌŋkəl", "t5l2-s6"),
    V("v-aunt", "aunt", "tia", "substantivo", "ænt", "t5l2-s6", note="No americano, soa igual a *ant* (formiga): \"ént\"."),
    V("v-cousin", "cousin", "primo, prima", "substantivo", "ˈkʌzən", "t5l2-s11", note="Serve para homem e mulher. O *s* soa /z/: \"KÂ-zən\"."),
    V("v-relatives", "relatives", "parentes", "substantivo (plural)", "ˈrelətɪvz", "t5l2-s11",
      note="O \"parentes\" do português. *Parents* (T2) é só pai e mãe."),
    V("v-dog", "dog", "cachorro", "substantivo", "dɑːɡ", "t5l2-s2", note="Termina em /ɡ/ seco: \"dóg\", não \"dógui\"."),
    V("v-cat", "cat", "gato", "substantivo", "kæt", "t5l2-s3"),
    V("v-pet", "pet", "bicho de estimação", "substantivo", "pet", "t5l2-s15"),
    V("v-bike", "bike", "bicicleta", "substantivo", "baɪk", "t5l2-s8", note="Forma curta de *bicycle*. *By bike* = de bicicleta."),
    V("v-together", "together", "juntos, juntas", "advérbio", "təˈɡeðɚ", "t5l2-s12", note="Sílaba forte no meio: \"tə-GUÉ-dhər\"."),
    V("v-only", "only", "só, somente; único", "advérbio / adjetivo", "ˈoʊnli", "t5l2-s13", note="Vem antes do verbo: *She **only** has a bike.*"),
    V("v-also", "also", "também", "advérbio", "ˈɑːlsoʊ", "t5l2-s14",
      note="Vem **antes do verbo** (e depois de *be*): *he **also** works*. O *too* (T1) vai no **fim** da frase."),
]

GRAMMAR = [
    G("g-doesnt", "Negativa: doesn't", 5, [
        T("Com *he*, *she*, *it*, a negativa usa **doesn't** (= *does not*). O -s **sai** do verbo e fica no *doesn't*: o verbo volta para a forma básica."),
        PAT("Negativa", "He / She / It", "doesn't", "<verbo base>", "<resto>."),
        TB(["Afirmativa", "Negativa"], [["She has a cat.", "She doesn't have a dog."], ["He works on Monday.", "He doesn't work on Saturday."], ["It opens at seven.", "It doesn't open on Sunday."]]),
        EX("t5l2-s2"), EX("t5l2-s8"),
        WARN("- ✗ *She don't have a car.* → ✓ *She **doesn't** have a car.*\n- ✗ *She doesn't **has** a car.* → ✓ *She doesn't **have** a car.* (o -s não aparece duas vezes)"),
    ], practice=["e1", "e2"]),
    G("g-does", "Perguntas: Does…? e respostas curtas", 6, [
        T("Para perguntar sobre *he*, *she* ou *it*, use **Does** antes do sujeito, com o verbo na forma básica. A resposta curta repete o *does*: **Yes, she does.** / **No, she doesn't.** Com palavra de pergunta: *Where **does** Tom live?*"),
        PAT("Pergunta", "Does", "he / she / it", "<verbo base>", "<resto>?"),
        EX("t5l2-s4"), EX("t5l2-s5"), EX("t5l2-s7"), EX("t5l2-s9"), EX("t5l2-s10"),
        WARN("- ✗ *Does she works?* → ✓ *Does she **work**?*\n- ✗ *Sam lives here?* → ✓ *Does Sam live here?*\n- ✗ *Yes, she has.* → ✓ *Yes, she **does**.*"),
        TIP("**Pronúncia:** *does* forte soa /dʌz/ (\"dâz\"); no começo da pergunta, fica fraco: /dəz/. *Doesn't* soa \"DÂ-zənt\"."),
    ], practice=["e3", "e4", "e5"]),
    G("g-go-back-also", "Go back × come back; also × too", 3, [
        T("**Go back** = voltar para um lugar **longe** de quem fala (*Sam goes back to Mexico*). **Come back** (T4) = voltar para **perto** de quem fala (*I come back home at six*).\n\n**Also** e **too** são \"também\": *also* vai antes do verbo, *too* vai no fim da frase."),
        EX("t5l2-s1"), EX("t5l2-s14"),
        CULT("Animais de estimação fazem parte da família nos EUA: muitos prédios anunciam se são *pet-friendly* (aceitam bichos)."),
    ], practice=["e8", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "Linda ___ have a dog.", ["doesn't", "don't", "isn't"], 0, "*Linda* = *she* → **doesn't**."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["She doesn't have a car.", "She doesn't has a car.", "She don't have a car."], 0),
    FB("e3", "grammar", "Complete: \"O Sam mora com a família?\"", "[[1]] Sam live with his family?", [["Does"]]),
    MC("e4", "grammar", "Alguém pergunta: *Does Emma have a car?* Ela não tem. Responda.", "Does Emma have a car?",
       ["No, she doesn't.", "No, she isn't.", "No, she don't."], 0),
    MC("e5", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.", ["Where does Tom live?", "Where does Tom lives?", "Where Tom lives?"], 0),
    ORD("e6", "Monte a frase: \"A Emma não tem carro. Ela tem uma bicicleta.\"", sentence="t5l2-s8"),
    MC("e7", "vocabulary", "O que significa *relatives*?", "my relatives", ["parentes", "pais", "primos"], 0,
       "*Relatives* = parentes. *Parents* = pai e mãe."),
    MC("e8", "vocabulary", "O Sam mora em Chicago e vai visitar o México. Ele…", "Sam ___ to Mexico every December.", ["goes back", "comes back", "gets back"], 0,
       "Quem fala está em Chicago, longe do México → *go back*."),
    FB("e9", "vocabulary", "Complete com *also*: \"Ele também trabalha no sábado.\"", "He [[1]] works on Saturday.", [["also"]], "*Also* vai antes do verbo."),
    LS("e10", "Qual frase você ouviu?", "t5l2-s6", "choose_text",
       ["His uncle and aunt live in Mexico.", "His uncle and aunt lives in Mexico.", "His cousin and aunt live in Mexico."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t5l2-s12", "choose_translation",
       ["O Tom e a família vão juntos ao parque.", "O Tom e a família não vão ao parque.", "O Tom vai sozinho ao parque."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l2-s1", "dictation", accept=["She goes back home at nine.", "She goes back home at 9."]),
    ORD("e13", "Monte a pergunta: \"Onde o Tom mora?\"", sentence="t5l2-s9", use=P),
]

LESSON = lesson(
    "basico-t5-l2", TOPIC, "Does she…? She doesn't…",
    "A negativa com doesn't, as perguntas com Does…?, os parentes e animais, also × too e o phrasal verb go back.",
    ["Negar com doesn't + verbo base", "Perguntar com Does…? e responder com Yes, she does / No, she doesn't",
     "Diferenciar go back e come back", "Usar also antes do verbo e too no fim da frase"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
