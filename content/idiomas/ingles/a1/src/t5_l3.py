from alpha import *

TOPIC = "basico-t5"

SENTENCES = [
    S("t5l3-s1", "Emma is tall.", "A Emma é alta."),
    S("t5l3-s2", "She has long blond hair and blue eyes.", "Ela tem cabelo loiro comprido e olhos azuis.", highlight=["has", "long blond hair", "blue eyes"]),
    S("t5l3-s3", "Tom has short dark hair.", "O Tom tem cabelo escuro curto."),
    S("t5l3-s4", "Sam has black hair and brown eyes.", "O Sam tem cabelo preto e olhos castanhos."),
    S("t5l3-s5", "Linda has short hair and green eyes.", "A Linda tem cabelo curto e olhos verdes."),
    S("t5l3-s6", "Rafa is really tall.", "O Rafa é muito alto.", highlight=["really"]),
    S("t5l3-s7", "Bia has very long dark hair.", "A Bia tem o cabelo escuro muito comprido.", highlight=["very"]),
    S("t5l3-s8", "Lily is short, and she has red hair.", "A Lily é baixinha e tem cabelo ruivo.", note="Cabelo ruivo em inglês é *red hair*."),
    S("t5l3-s9", "Do you have brown eyes? Yes, I do.", "Você tem olhos castanhos? Tenho, sim."),
    S("t5l3-s10", "Does Tom have blue eyes? No, he doesn't. He has green eyes.", "O Tom tem olhos azuis? Não. Ele tem olhos verdes."),
    S("t5l3-s11", "My hair is long, and my sister's hair is short.", "O meu cabelo é comprido, e o da minha irmã é curto."),
    S("t5l3-s12", "Rafa has a black bag and a blue bike.", "O Rafa tem uma mochila preta e uma bicicleta azul."),
]

SITUATIONS = [
    SIT("t5l3-d1", "Como ele é?",
        "Sexta-feira. O Rafa vai sair com a equipe pela primeira vez, e a Emma quer reconhecê-lo no bar.",
        [
            L("t5l3-d1-1", "emma", "Bia, is Rafa tall?", "Bia, o Rafa é alto?"),
            L("t5l3-d1-2", "bia", "Yes, he's really tall.", "É, ele é muito alto."),
            L("t5l3-d1-3", "emma", "Does he have dark hair?", "Ele tem cabelo escuro?"),
            L("t5l3-d1-4", "bia", "No, he doesn't. He has short brown hair and brown eyes.", "Não. Ele tem cabelo castanho curto e olhos castanhos."),
            L("t5l3-d1-5", "emma", "Does he have glasses?", "Ele usa óculos?",
              note="Para óculos, também se diz *wear glasses* (\"usar\"). O verbo *wear* chega no Tópico 9."),
            L("t5l3-d1-6", "bia", "No, he doesn't. And he has a black bag.", "Não. E ele tem uma mochila preta."),
            L("t5l3-d1-7", "emma", "Really tall, short brown hair, a black bag. OK!", "Muito alto, cabelo castanho curto, mochila preta. Certo!"),
        ], 2),
    SIT("t5l3-d2", "A foto da Lily",
        "No escritório, o Tom mostra uma foto nova da filha.",
        [
            L("t5l3-d2-1", "tom", "Look at this photo. This is Lily.", "Olhe esta foto. Esta é a Lily."),
            L("t5l3-d2-2", "bia", "Oh! She has red hair!", "Ah! Ela tem cabelo ruivo!"),
            L("t5l3-d2-3", "tom", "Yes, and green eyes. She's short. She's only five!", "É, e olhos verdes. Ela é baixinha. Só tem cinco anos!"),
        ], 1),
]

VOCAB = [
    V("v-tall", "tall", "alto, alta (pessoa, prédio)", "adjetivo", "tɑːl", "t5l3-s1", note="Para pessoas, \"alto\" é *tall*, não *high*."),
    V("v-short", "short", "baixo; curto", "adjetivo", "ʃɔːrt", "t5l3-s8",
      note="Dois sentidos: pessoa baixa (*a short girl*) e cabelo curto (*short hair*)."),
    V("v-hair", "hair", "cabelo", "substantivo", "her", "t5l3-s2",
      note="Incontável e no singular: *her hair **is** long*. ✗ *hairs*. Não confunda com *here* /hɪr/."),
    V("v-eyes", "eyes", "olhos", "substantivo (plural)", "aɪz", "t5l3-s4", note="Singular: *eye* /aɪ/, igual ao som de *I*."),
    V("v-long", "long", "comprido, longo", "adjetivo", "lɑːŋ", "t5l3-s2", note="O *ng* final é um som só, /ŋ/: não pronuncie o *g*."),
    V("v-blond", "blond", "loiro, loira", "adjetivo", "blɑːnd", "t5l3-s2", note="Também se escreve *blonde* (sobretudo para mulheres)."),
    V("v-dark", "dark", "escuro", "adjetivo", "dɑːrk", "t5l3-s3", note="*Dark hair* = cabelo escuro; também \"escuro\" para lugares e cores."),
    V("v-brown", "brown", "marrom; castanho", "adjetivo", "braʊn", "t5l3-s4", note="Para olhos e cabelo, *brown* = castanho."),
    V("v-blue", "blue", "azul", "adjetivo", "bluː", "t5l3-s2"),
    V("v-green", "green", "verde", "adjetivo", "ɡriːn", "t5l3-s5"),
    V("v-black", "black", "preto", "adjetivo", "blæk", "t5l3-s4", note="/æ/ aberto: \"blék\"."),
    V("v-red", "red", "vermelho; (cabelo) ruivo", "adjetivo", "red", "t5l3-s8"),
]

GRAMMAR = [
    G("g-have-aparencia", "Descrever a aparência: be e have", 6, [
        T("Para descrever uma pessoa, use **be** para o corpo como um todo (*She's tall*) e **have/has** para cabelo e olhos (*She has blue eyes*)."),
        PAT("Com be", "<pessoa>", "is", "<adjetivo>."),
        PAT("Com have", "<pessoa>", "has", "<adjetivo>", "hair / eyes."),
        EX("t5l3-s1"), EX("t5l3-s2"), EX("t5l3-s3"), EX("t5l3-s10"),
        WARN("- ✗ *She is long hair.* → ✓ *She **has** long hair.*\n- ✗ *eyes blue* → ✓ ***blue** eyes* (o adjetivo vem **antes** do substantivo).\n"
             "- ✗ *She has long hairs.* → ✓ *She has long **hair**.* (cabelo é singular)\n- Adjetivos não têm plural: ✗ *blues eyes* → ✓ *blue eyes*."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-have-got", "Have got: só para reconhecer", 3, [
        T("No inglês britânico (e às vezes no americano), aparece **have got / has got** com o mesmo sentido de *have / has*:\n\n"
          "- *She's got blue eyes.* = *She has blue eyes.*\n- *I've got a cat.* = *I have a cat.*\n\n"
          "Você **não precisa usar** essa forma no inglês americano; só reconheça quando ouvir. Cuidado: em *She's got*, o *'s* é *has*, não *is*."),
    ], practice=["e9"]),
    G("g-very-really", "Very e really: intensificadores", 3, [
        T("**Very** e **really** reforçam o adjetivo e vêm **antes** dele: *very long hair*, *really tall*. *Really* é mais comum na fala."),
        EX("t5l3-s6"), EX("t5l3-s7"),
        TIP("**Pronúncia:** *hair* /her/ (\"hér\") × *here* /hɪr/ (\"hír\"): a vogal muda o sentido. E o *h* dos dois é aspirado."),
        CULT("Nos EUA, comentários sobre o corpo de alguém (peso, altura, idade) são evitados. Descrever cabelo, olhos e roupas é o normal, por exemplo para reconhecer alguém num lugar cheio."),
    ], practice=["e5"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "She ___ long blond hair.", ["has", "is", "have"], 0, "Cabelo e olhos → **have/has**."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Sam has brown eyes.", "Sam has eyes brown.", "Sam is brown eyes."], 0),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Bia has long hair.", "Bia has long hairs.", "Bia has longs hair."], 0,
       "*Hair* é singular, e o adjetivo não vai para o plural."),
    FB("e4", "grammar", "Complete: \"A Emma é alta.\"", "Emma [[1]] tall.", [["is"]]),
    FB("e5", "grammar", "Complete: \"O Rafa é muito alto.\"", "Rafa is [[1]] tall.", [["really", "very"]]),
    MC("e6", "vocabulary", "Como se diz \"cabelo ruivo\"?", "cabelo ruivo", ["red hair", "brown hair", "orange hair"], 0),
    MC("e7", "vocabulary", "O que significa *short* em *short hair*?", "short hair", ["curto", "baixo", "escuro"], 0,
       "Para cabelo, *short* = curto; para pessoa, *short* = baixa."),
    ORD("e8", "Monte a frase: \"Ela tem cabelo loiro comprido e olhos azuis.\"", sentence="t5l3-s2"),
    MC("e9", "grammar", "*She's got green eyes.* significa…", "She's got green eyes.", ["Ela tem olhos verdes.", "Ela está com olhos verdes agora.", "Ela era de olhos verdes."], 0,
       "*Has got* = *has*. O *'s* aqui é *has*."),
    LS("e10", "Qual frase você ouviu?", "t5l3-s4", "choose_text",
       ["Sam has black hair and brown eyes.", "Sam has brown hair and black eyes.", "Sam has black hair and blue eyes."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t5l3-s5", "choose_translation",
       ["A Linda tem cabelo curto e olhos verdes.", "A Linda tem cabelo comprido e olhos verdes.", "A Linda é baixa e tem olhos azuis."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l3-s1", "dictation", accept=["Emma is tall."], use=P),
    ORD("e13", "Monte a frase: \"O Tom tem cabelo escuro curto.\"", sentence="t5l3-s3", use=P),
]

LESSON = lesson(
    "basico-t5-l3", TOPIC, "Descrevendo pessoas",
    "Altura, cabelo, olhos e cores com be e have/has, o have got para reconhecer e os intensificadores very e really.",
    ["Descrever a aparência de alguém", "Usar be para o corpo e have/has para cabelo e olhos", "Pôr o adjetivo antes do substantivo",
     "Reconhecer have got e usar very e really"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
