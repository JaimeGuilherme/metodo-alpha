from alpha import *

TOPIC = "basico-t1"
PHONE_BIA = "three one two, five five five, oh one four seven"
PHONE_EMMA = "three one two, five five five, oh one nine eight"

SENTENCES = [
    S("t1l3-s1", "She's Emma Clark.", "Ela é a Emma Clark.", highlight=["She's"]),
    S("t1l3-s2", "He's Tom Wilson.", "Ele é o Tom Wilson.", highlight=["He's"]),
    S("t1l3-s3", "It's 312-555-0147.", "É 312-555-0147.", tts=f"It's {PHONE_BIA}.", highlight=["It's"],
      note="Telefones americanos têm 10 dígitos: 3 do código de área (312 = Chicago) + 7. Os números 555-01xx são reservados para exemplos."),
    S("t1l3-s4", "My phone number is 312-555-0198.", "Meu telefone é 312-555-0198.", tts=f"My phone number is {PHONE_EMMA}."),
    S("t1l3-s5", "She's fine, thank you.", "Ela está bem, obrigada.", highlight=["She's"]),
    S("t1l3-s6", "Tom is OK.", "O Tom está bem.", note="*OK* = bem, tudo certo; é menos entusiasmado que *fine*."),
    S("t1l3-s7", "Zero, one, two, three.", "Zero, um, dois, três."),
    S("t1l3-s8", "Four, five, six, seven.", "Quatro, cinco, seis, sete."),
    S("t1l3-s9", "Eight, nine, ten!", "Oito, nove, dez!"),
    S("t1l3-s10", "OK, it's eight.", "Certo, é o oito.", highlight=["it's"]),
    S("t1l3-s11", "She's Linda, and he's Sam.", "Ela é a Linda, e ele é o Sam."),
    S("t1l3-s12", "Bia is fine, and Tom is OK.", "A Bia está bem, e o Tom está ok."),
    S("t1l3-s13", "Two, four, six, eight, ten!", "Dois, quatro, seis, oito, dez!"),
    S("t1l3-s14", "He's fine, and she's OK.", "Ele está bem, e ela está ok."),
]

SITUATIONS = [
    SIT("t1l3-d1", "Trocando telefones",
        "No fim do dia, a Emma e a Bia trocam números de telefone.",
        [
            L("t1l3-d1-1", "emma", "Bia, what's your phone number?", "Bia, qual é o seu telefone?"),
            L("t1l3-d1-2", "bia", "My phone number is 312-555-0147.", "Meu telefone é 312-555-0147.",
              tts=f"My phone number is {PHONE_BIA}."),
            L("t1l3-d1-3", "emma", "Sorry? Three, one, two…", "Como? Três, um, dois…"),
            L("t1l3-d1-4", "bia", "Three, one, two, five, five, five, oh, one, four, seven.",
              "Três, um, dois, cinco, cinco, cinco, zero, um, quatro, sete.",
              note="No telefone, o 0 costuma ser lido *oh* /oʊ/, como a letra O."),
            L("t1l3-d1-5", "emma", "OK. Thank you!", "Certo. Obrigada!"),
            L("t1l3-d1-6", "bia", "And your phone number?", "E o seu telefone?"),
            L("t1l3-d1-7", "emma", "It's 312-555-0198.", "É 312-555-0198.", tts=f"It's {PHONE_EMMA}."),
            L("t1l3-d1-8", "bia", "OK, thank you.", "Certo, obrigada."),
        ], 2),
    SIT("t1l3-d2", "A foto no celular",
        "De manhã, a Linda encontra a Bia na porta do prédio. A Bia mostra no celular uma foto com a equipe.",
        [
            L("t1l3-d2-1", "linda", "Good morning, Bia! How are you?", "Bom dia, Bia! Como vai?"),
            L("t1l3-d2-2", "bia", "I'm fine, thank you. And you?", "Estou bem, obrigada. E você?"),
            L("t1l3-d2-3", "linda", "I'm OK. Emma?", "Estou bem. A Emma?",
              note="A Linda aponta para a foto. Uma palavra só, com entonação de pergunta, já funciona como pergunta."),
            L("t1l3-d2-4", "bia", "Yes, she's Emma. And he's Tom.", "Sim, ela é a Emma. E ele é o Tom."),
            L("t1l3-d2-5", "linda", "Tom and Emma. OK!", "Tom e Emma. Certo!"),
        ], 1),
]

VOCAB = [
    V("v-zero", "zero", "zero", "numeral", "ˈzɪroʊ", "t1l3-s7", note="Em telefones, o 0 costuma ser lido *oh* /oʊ/."),
    V("v-one", "one", "um, uma", "numeral", "wʌn", "t1l3-s7", note="Soa \"uân\", como *won*."),
    V("v-two", "two", "dois, duas", "numeral", "tuː", "t1l3-s7", note="Mesmo som de *to* e *too*: \"tuu\", com o *t* seco e o *u* longo."),
    V("v-three", "three", "três", "numeral", "θriː", "t1l3-s7",
      note="/θ/: ponta da língua entre os dentes. Não confunda com *tree* (árvore) nem *free* (livre)."),
    V("v-four", "four", "quatro", "numeral", "fɔːr", "t1l3-s8", note="Mesmo som de *for*."),
    V("v-five", "five", "cinco", "numeral", "faɪv", "t1l3-s8", note="Termina em /v/ vibrado: \"fáiv\", sem \"i\" no fim."),
    V("v-six", "six", "seis", "numeral", "sɪks", "t1l3-s8", note="/ɪ/ é um \"i\" curto e relaxado."),
    V("v-seven", "seven", "sete", "numeral", "ˈsevən", "t1l3-s8"),
    V("v-eight", "eight", "oito", "numeral", "eɪt", "t1l3-s9", note="O *gh* é mudo: \"eit\"."),
    V("v-nine", "nine", "nove", "numeral", "naɪn", "t1l3-s9"),
    V("v-ten", "ten", "dez", "numeral", "ten", "t1l3-s9"),
    V("v-ok", "OK", "certo; tudo bem; ok", "interjeição", "ˌoʊˈkeɪ", "t1l3-s6",
      note="Como resposta a *How are you?*, *I'm OK* = estou bem (sem entusiasmo)."),
]

GRAMMAR = [
    G("g-numeros-0-10", "Números de 0 a 10 e o telefone", 5, [
        T("Os números de 0 a 10 são a base de tudo: telefones, preços e horários. Em telefones, cada dígito é lido **separado**, em blocos com uma pequena pausa."),
        TB(["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"],
           [["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]]),
        PAT("Telefone em voz alta", "three one two", "five five five", "oh one four seven"),
        EX("t1l3-s3"), EX("t1l3-s13"),
        TIP("**Pronúncia:** *three* /θriː/ tem a língua entre os dentes; *two* /tuː/ tem o *t* seco, sem virar \"tch\"; e *eight* /eɪt/ tem o *gh* mudo."),
    ], practice=["e1", "e2", "e11"]),
    G("g-he-she-it", "He, she, it + is", 6, [
        T("Para falar de outra pessoa ou de uma coisa, o verbo *to be* vira **is**:\n\n"
          "- **he** = ele → *He is* / **He's**\n"
          "- **she** = ela → *She is* / **She's**\n"
          "- **it** = ele/ela para coisas, números e animais → *It is* / **It's**\n\n"
          "Com um nome, também é *is*: *Tom is OK.*"),
        TB(["Pessoa", "Forma cheia", "Contração"],
           [["eu", "I am", "I'm"], ["você", "you are", "you're"], ["ele", "he is", "he's"],
            ["ela", "she is", "she's"], ["coisa, número", "it is", "it's"]]),
        EX("t1l3-s1"), EX("t1l3-s2"), EX("t1l3-s10"),
        WARN("Em inglês, a frase **sempre** tem sujeito. O português aceita \"É a Emma\" ou \"Está bem\", mas o inglês não:\n\n"
             "- ✗ *Is Emma.* → ✓ *She's Emma.*\n"
             "- ✗ *Is fine.* → ✓ *She's fine.* ou *It's fine.*"),
    ], practice=["e5", "e6", "e7"], variations=[
        VAR("var-he-she-it", "Uma pessoa, duas, uma coisa", "Sujeito", [
            ("She's", "t1l3-s1"), ("He's", "t1l3-s2"), ("It's", "t1l3-s10"), ("She's / he's", "t1l3-s11")]),
    ]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Qual número é *seven*?", "seven", ["7", "6", "9"], 0),
    MC("e2", "vocabulary", "Como se diz o número 8?", "8", ["eight", "nine", "six"], 0,
       "*Eight* /eɪt/: o *gh* é mudo."),
    LS("e3", "Qual sequência você ouviu?", "t1l3-s13", "choose_text",
       ["Two, four, six, eight, ten!", "Two, three, six, eight, ten!", "Two, four, five, eight, nine!"], 0),
    LS("e4", "Qual telefone você ouviu?", "t1l3-s3", "choose_text",
       ["It's 312-555-0147.", "It's 312-555-0174.", "It's 213-555-0147."], 0),
    FB("e5", "grammar", "Complete: \"Ela é a Emma Clark.\"", "[[1]] Emma Clark.", [["She's", "She is"]]),
    FB("e6", "grammar", "Complete: \"Ele é o Tom Wilson.\"", "[[1]] Tom Wilson.", [["He's", "He is"]]),
    MC("e7", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["She's fine.", "Is fine.", "She fine."], 0,
       "Em inglês, a frase precisa de sujeito (*she*) e de verbo (*'s* = *is*)."),
    ORD("e8", "Monte a frase: \"Ela é a Linda, e ele é o Sam.\"", sentence="t1l3-s11"),
    MC("e9", "vocabulary", "No telefone, como o 0 costuma ser lido, além de *zero*?", "312-555-0147",
       ["oh", "dot", "at"], 0, "No telefone, o 0 vira *oh* /oʊ/, como a letra O."),
    LS("e10", "O que significa a frase que você ouviu?", "t1l3-s12", "choose_translation",
       ["A Bia está bem, e o Tom está ok.", "A Bia é a Emma, e o Tom é o Sam.", "A Bia está bem, e o Tom também."], 0),
    MC("e11", "phonetic", "Em qual número o *th* soa /θ/ (língua entre os dentes)?", "/θ/", ["three", "two", "ten"], 0),
    FB("e12", "vocabulary", "Escreva por extenso: \"É o 9.\"", "It's [[1]].", [["nine"]], use=P),
]

LESSON = lesson(
    "basico-t1-l3", TOPIC, "Números de 0 a 10, telefone e he/she/it",
    "Contar de 0 a 10, ditar um telefone e falar de outras pessoas com he's, she's e it's.",
    ["Dizer e entender os números de 0 a 10", "Ditar e anotar um número de telefone",
     "Usar he is, she is e it is (e as contrações)", "Nunca deixar a frase sem sujeito"],
    20, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
