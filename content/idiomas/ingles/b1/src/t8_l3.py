from alpha import *

TOPIC = "intermediario-t8"
LEX = ["myself", "yourself", "himself", "herself", "itself", "ourselves", "yourselves", "themselves", "drove", "kit"]

SENTENCES = [
    S("t8l3-s1", "I burned myself in the kitchen.", "Eu me queimei na cozinha.", highlight=["myself"]),
    S("t8l3-s2", "Did you hurt yourself?", "Você se machucou?", highlight=["yourself"]),
    S("t8l3-s3", "He twisted his ankle and fell.", "Ele torceu o tornozelo e caiu."),
    S("t8l3-s4", "She cut herself while she was cooking.", "Ela se cortou enquanto cozinhava.", highlight=["herself"]),
    S("t8l3-s5", "The kids made the cake themselves.", "As crianças fizeram o bolo sozinhas.", literal="As crianças mesmas fizeram o bolo.", highlight=["themselves"]),
    S("t8l3-s6", "I fixed the bike by myself.", "Consertei a bicicleta sozinho.", highlight=["by myself"]),
    S("t8l3-s7", "Enjoy yourselves at the party!", "Divirtam-se na festa!", highlight=["Enjoy yourselves"]),
    S("t8l3-s8", "Don't blame yourself. It was an accident.", "Não se culpe. Foi um acidente."),
    S("t8l3-s9", "Let me introduce myself. I'm Tom.", "Deixa eu me apresentar. Sou o Tom."),
    S("t8l3-s10", "We need the first aid kit.", "Precisamos do kit de primeiros socorros."),
    S("t8l3-s11", "Put a bandage on it.", "Coloque um curativo."),
    S("t8l3-s12", "It's only a small scratch.", "É só um arranhãozinho."),
    S("t8l3-s13", "My finger is bleeding.", "O meu dedo está sangrando."),
    S("t8l3-s14", "I hurt my wrist when I fell off my bike.", "Machuquei o pulso quando caí da bicicleta."),
    S("t8l3-s15", "Come on, cheer up! It's not that bad.", "Vamos, anime-se! Não é tão grave.", highlight=["cheer up"]),
    S("t8l3-s16", "His friends tried to make him happy.", "Os amigos tentaram deixá-lo feliz."),
]

SITUATIONS = [
    SIT("t8l3-d1", "Acidente na cozinha",
        "Sábado, 24 de junho. O Sam está treinando no food truck, e a Emma passa para provar o cardápio novo.",
        [
            L("t8l3-d1-1", "sam", "Oh no! I burned myself in the kitchen.", "Ai, não! Me queimei na cozinha."),
            L("t8l3-d1-2", "emma", "Let me see. Did you hurt yourself badly?", "Deixa eu ver. Você se machucou feio?"),
            L("t8l3-d1-3", "sam", "No, it's only my finger. But it really hurts.", "Não, é só o dedo. Mas está doendo muito."),
            L("t8l3-d1-4", "emma", "Put it under cold water. Where's the first aid kit?", "Coloca embaixo da água fria. Cadê o kit de primeiros socorros?"),
            L("t8l3-d1-5", "sam", "In the box under the window. I bought it myself last week.", "Na caixa embaixo da janela. Eu mesmo comprei semana passada."),
            L("t8l3-d1-6", "emma", "Good. Now I'll put a bandage on it.", "Ótimo. Agora vou colocar um curativo."),
            L("t8l3-d1-7", "sam", "I feel so bad. I always tell my cousin to be careful.", "Me sinto tão mal. Eu sempre falo para o meu primo tomar cuidado."),
            L("t8l3-d1-8", "emma", "Don't blame yourself. It was an accident. Everybody burns themselves in a kitchen.", "Não se culpe. Foi um acidente. Todo mundo se queima numa cozinha."),
        ], 3),
    SIT("t8l3-d2", "O tornozelo do Tom",
        "Segunda-feira, 26 de junho. O Tom torceu o tornozelo jogando futebol com o Ben no domingo. O Rafa vai visitá-lo.",
        [
            L("t8l3-d2-1", "rafa", "Tom! What happened? Did you hurt yourself playing soccer?", "Tom! O que aconteceu? Você se machucou jogando futebol?"),
            L("t8l3-d2-2", "tom", "Yes. I twisted my ankle and fell. Ben was laughing so much.", "Foi. Torci o tornozelo e caí. O Ben riu tanto."),
            L("t8l3-d2-3", "rafa", "Did you go to the hospital by yourself?", "Você foi ao hospital sozinho?"),
            L("t8l3-d2-4", "tom", "No, my wife drove me there. The doctor said I can't walk for a week.", "Não, a minha esposa me levou. O médico disse que eu não posso andar por uma semana."),
            L("t8l3-d2-5", "rafa", "That's too bad. And the barbecue at Linda's is on Saturday.", "Que pena. E o churrasco na casa da Linda é no sábado."),
            L("t8l3-d2-6", "tom", "I know. I'm a bit sad about it.", "Eu sei. Estou um pouco triste com isso."),
            L("t8l3-d2-7", "rafa", "Come on, cheer up! We'll bring the party to you. Ben and Lily made you a card themselves.", "Vamos, anime-se! A gente leva a festa até você. O Ben e a Lily fizeram um cartão para você sozinhos."),
            L("t8l3-d2-8", "tom", "That's so nice. OK, enjoy yourselves at the barbecue, but bring me some cake!", "Que fofo. Tá, divirtam-se no churrasco, mas me tragam um pedaço de bolo!"),
        ], 3),
]

VOCAB = [
    V("v3-cheer-up", "cheer up", "animar(-se), alegrar(-se)", "phrasal verb", "ˌtʃɪr ˈʌp", "t8l3-s15",
      note="*Cheer up!* = anime-se! Para animar alguém: *cheer someone up* (com o pronome no meio, como no T9).", tags=["phrasal-verb"]),
    V("v3-burn", "burn", "queimar(-se)", "verbo", "bɝːn", "t8l3-s1", note="Passado: *burned* (ou *burnt*)."),
    V("v3-twist", "twist", "torcer", "verbo", "twɪst", "t8l3-s3", note="*Twist your ankle* = torcer o tornozelo."),
    V("v3-ankle", "ankle", "tornozelo", "substantivo", "ˈæŋkəl", "t8l3-s3"),
    V("v3-blame", "blame", "culpar", "verbo", "bleɪm", "t8l3-s8"),
    V("v3-introduce", "introduce", "apresentar (uma pessoa)", "verbo", "ˌɪntrəˈduːs", "t8l3-s9", note="Falso amigo: não é \"introduzir\"."),
    V("v3-first-aid", "first aid", "primeiros socorros", "substantivo", "ˌfɝːst ˈeɪd", "t8l3-s10"),
    V("v3-bandage", "bandage", "curativo, atadura", "substantivo", "ˈbændɪdʒ", "t8l3-s11", note="Curativo adesivo nos EUA: *Band-Aid*."),
    V("v3-scratch", "scratch", "arranhão; arranhar", "substantivo", "skrætʃ", "t8l3-s12"),
    V("v3-bleed", "bleed", "sangrar", "verbo", "bliːd", "t8l3-s13", note="Passado: *bled*."),
    V("v3-finger", "finger", "dedo (da mão)", "substantivo", "ˈfɪŋɡɚ", "t8l3-s13", note="Dedo do pé: *toe*."),
    V("v3-wrist", "wrist", "pulso", "substantivo", "rɪst", "t8l3-s14", note="O *w* é mudo: \"RÍST\"."),
]

GRAMMAR = [
    G("g-reflexivos", "Pronomes reflexivos", 8, [
        T("Use um **pronome reflexivo** quando quem faz e quem recebe a ação são **a mesma pessoa**:"),
        TB(["Pronome", "Reflexivo", "Exemplo"],
           [["I", "myself", "I burned myself."], ["you", "yourself", "Did you hurt yourself?"], ["he", "himself", "He cut himself."],
            ["she", "herself", "She cut herself."], ["it", "itself", "The door closes itself."], ["we", "ourselves", "We enjoyed ourselves."],
            ["you (plural)", "yourselves", "Enjoy yourselves!"], ["they", "themselves", "They made it themselves."]]),
        T("O passado de *drive* também aparece: *My wife drove me.* Três usos especiais:\n\n- **by + reflexivo** = sozinho: *I fixed the bike by myself.*\n"
          "- **ênfase** (eu mesmo): *I bought it myself.*\n- expressões fixas: *Enjoy yourself!*, *Help yourself!*, *Let me introduce myself.*"),
        EX("t8l3-s1"), EX("t8l3-s2"), EX("t8l3-s6"), EX("t8l3-s7"),
        WARN("✗ *I hurt me.* → ✓ *I hurt myself.*\n\n✗ *She cut her.* (ela mesma) → ✓ *She cut herself.*\n\n✗ *Did you enjoy?* → ✓ *Did you enjoy yourself?* (ou *Did you enjoy it?*)"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-acidentes", "Acidentes leves e cheer up", 4, [
        T("Para contar um acidente leve: *I burned myself*, *He twisted his ankle*, *My finger is bleeding*, *It's only a small scratch*.\n\n"
          "Para animar alguém triste: *Cheer up! It's not that bad.*"),
        EX("t8l3-s3"), EX("t8l3-s13"), EX("t8l3-s15"), EX("t8l3-s16"),
        CULT("Nos EUA, *Band-Aid* virou o nome comum do curativo adesivo, como \"Band-Aid\" no Brasil. Quase todo carro, cozinha e food truck tem um *first aid kit*."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I burned ___ in the kitchen.", ["myself", "me", "my"], 0, "Mesma pessoa: *myself*."),
    MC("e2", "grammar", "Complete a frase.", "She cut ___ while she was cooking.", ["herself", "her", "himself"], 0, "*She* → *herself*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I hurt myself.", "I hurt me.", "I hurt mine."], 0, "Mesma pessoa pede reflexivo."),
    FB("e4", "grammar", "Complete: \"Consertei a bicicleta sozinho.\"", "I fixed the bike by [[1]].", [["myself"]], "*By myself* = sozinho."),
    MC("e5", "grammar", "Complete a frase.", "Enjoy ___ at the party, everybody!", ["yourselves", "yourself", "themselves"], 0, "Plural (*everybody*): *yourselves*."),
    MC("e6", "vocabulary", "O que significa *cheer up*?", "Come on, cheer up! It's not that bad.", ["anime-se", "acalme-se", "levante-se"], 0, "*Cheer up* = animar-se."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "He twisted his ___ and fell.", ["ankle", "finger", "scratch"], 0, "*Ankle* = tornozelo."),
    MC("e8", "vocabulary", "O que significa *introduce* nesta frase?", "Let me introduce myself.", ["apresentar", "introduzir", "convidar"], 0, "Falso amigo: *introduce* = apresentar."),
    ORD("e9", "Monte a frase: \"Você se machucou?\"", sentence="t8l3-s2", distractors=["you"]),
    LS("e10", "Qual frase você ouviu?", "t8l3-s13", "choose_text",
       ["My finger is bleeding.", "My finger is burning.", "My fingers are bleeding."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t8l3-s8", "choose_translation",
       ["Não se culpe. Foi um acidente.", "Não me culpe. Foi um acidente.", "A culpa foi sua."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l3-s12", "dictation", accept=["It's only a small scratch.", "It is only a small scratch."], use=P),
]

LESSON = lesson(
    "intermediario-t8-l3", TOPIC, "Eu mesmo",
    "Os pronomes reflexivos (myself, yourself…), by myself, as expressões enjoy yourself e introduce myself, o vocabulário de acidentes leves e o phrasal verb cheer up.",
    ["Usar os pronomes reflexivos quando sujeito e objeto são a mesma pessoa", "Dizer sozinho com by myself",
     "Contar um acidente leve", "Animar alguém com cheer up"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
