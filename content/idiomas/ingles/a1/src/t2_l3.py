from alpha import *

TOPIC = "basico-t2"

SENTENCES = [
    S("t2l3-s1", "These are my pens.", "Estas são as minhas canetas.", highlight=["These"]),
    S("t2l3-s2", "Those are new chairs.", "Aquelas são cadeiras novas.", highlight=["Those"]),
    S("t2l3-s3", "Two laptops and three notebooks, please.", "Dois laptops e três cadernos, por favor."),
    S("t2l3-s4", "How old are you?", "Quantos anos você tem?", literal="Quão velho você é?"),
    S("t2l3-s5", "I'm twenty-six.", "Tenho vinte e seis anos.", literal="Eu sou vinte e seis."),
    S("t2l3-s6", "Bia is twenty-six years old.", "A Bia tem vinte e seis anos.", literal="A Bia é vinte e seis anos velha."),
    S("t2l3-s7", "How old is Sam? He's twenty-two.", "Quantos anos o Sam tem? Ele tem vinte e dois."),
    S("t2l3-s8", "Emma is twenty-nine, and Rafa is twenty-seven.", "A Emma tem vinte e nove, e o Rafa tem vinte e sete."),
    S("t2l3-s9", "Twelve people are here today.", "Doze pessoas estão aqui hoje."),
    S("t2l3-s10", "This laptop is old, and that laptop is new.", "Este laptop é velho, e aquele laptop é novo."),
    S("t2l3-s11", "One person, two people.", "Uma pessoa, duas pessoas."),
    S("t2l3-s12", "Eleven, twelve, thirteen, fourteen, fifteen.", "Onze, doze, treze, catorze, quinze."),
    S("t2l3-s13", "Sixteen, seventeen, eighteen, nineteen, twenty!", "Dezesseis, dezessete, dezoito, dezenove, vinte!"),
    S("t2l3-s14", "Are these your pens? Yes, they are.", "Estas são as suas canetas? Sim, são."),
    S("t2l3-s15", "Those people are students.", "Aquelas pessoas são estudantes."),
    S("t2l3-s16", "Thirteen students are new.", "Treze alunos são novos."),
]

SITUATIONS = [
    SIT("t2l3-d1", "Quantos anos você tem?",
        "A Emma passa pela mesa da Bia. As duas já são amigas.",
        [
            L("t2l3-d1-1", "emma", "Bia, are these your pens?", "Bia, estas são as suas canetas?"),
            L("t2l3-d1-2", "bia", "Yes, they are. Thank you!", "Sim, são. Obrigada!"),
            L("t2l3-d1-3", "emma", "And those notebooks?", "E aqueles cadernos?"),
            L("t2l3-d1-4", "bia", "No, they aren't.", "Não, não são."),
            L("t2l3-d1-5", "emma", "Bia, how old are you? Twenty-five?", "Bia, quantos anos você tem? Vinte e cinco?"),
            L("t2l3-d1-6", "bia", "No, I'm twenty-six. And you?", "Não, tenho vinte e seis. E você?"),
            L("t2l3-d1-7", "emma", "I'm twenty-nine.", "Tenho vinte e nove."),
            L("t2l3-d1-8", "bia", "And Sam? How old is he?", "E o Sam? Quantos anos ele tem?"),
            L("t2l3-d1-9", "emma", "He's twenty-two. He's a student.", "Ele tem vinte e dois. Ele é estudante."),
        ], 2),
    SIT("t2l3-d2", "Quantas pessoas?",
        "O Tom conta a equipe para a reunião.",
        [
            L("t2l3-d2-1", "tom", "Team, stand up, please!", "Equipe, de pé, por favor!"),
            L("t2l3-d2-2", "tom", "One, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve.",
              "Um, dois, três, quatro, cinco, seis, sete, oito, nove, dez, onze, doze."),
            L("t2l3-d2-3", "tom", "Twelve people. OK, sit down, please!", "Doze pessoas. Certo, sentem-se, por favor!"),
            L("t2l3-d2-4", "emma", "Thirteen, Tom! Bia is here, too.", "Treze, Tom! A Bia também está aqui."),
            L("t2l3-d2-5", "tom", "Oh, sorry! Thirteen people.", "Ah, desculpe! Treze pessoas.",
              note="Sem entonação de pergunta, *sorry* é \"desculpe\". Com entonação de pergunta (*Sorry?*), pede para repetir."),
        ], 1),
]

VOCAB = [
    V("v-eleven", "eleven", "onze", "numeral", "ɪˈlevən", "t2l3-s12", note="Sílaba forte no meio: \"i-LÉ-vən\"."),
    V("v-twelve", "twelve", "doze", "numeral", "twelv", "t2l3-s9", note="Termina em /v/ vibrado: \"tuélv\"."),
    V("v-thirteen", "thirteen", "treze", "numeral", "ˌθɝːˈtiːn", "t2l3-s16", note="/θ/ no começo e sílaba forte no fim: \"thêr-TIIN\"."),
    V("v-fourteen", "fourteen", "catorze, quatorze", "numeral", "ˌfɔːrˈtiːn", "t2l3-s12"),
    V("v-fifteen", "fifteen", "quinze", "numeral", "ˌfɪfˈtiːn", "t2l3-s12", note="*Fif-*, e não *five-*: a grafia muda."),
    V("v-sixteen", "sixteen", "dezesseis", "numeral", "ˌsɪkˈstiːn", "t2l3-s13"),
    V("v-seventeen", "seventeen", "dezessete", "numeral", "ˌsevənˈtiːn", "t2l3-s13"),
    V("v-eighteen", "eighteen", "dezoito", "numeral", "ˌeɪˈtiːn", "t2l3-s13", note="Um *t* só na escrita (*eighteen*), e o *gh* é mudo."),
    V("v-nineteen", "nineteen", "dezenove", "numeral", "ˌnaɪnˈtiːn", "t2l3-s13"),
    V("v-twenty", "twenty", "vinte", "numeral", "ˈtwenti", "t2l3-s13",
      note="De 21 a 29, junte com hífen: *twenty-one*, *twenty-six*. No inglês americano, o *t* do meio quase some: \"TUÉ-ni\"."),
    V("v-person", "person", "pessoa", "substantivo", "ˈpɝːsən", "t2l3-s11",
      note="Plural irregular: *one person*, *two **people***. *People* é sempre plural: *people **are***."),
    V("v-old", "old", "velho, antigo; (com idade) de idade", "adjetivo", "oʊld", "t2l3-s10",
      note="Na idade: *How old are you?* / *I'm 26 (years old).* Para coisas: *an old laptop*."),
]

GRAMMAR = [
    G("g-plural", "Plural dos substantivos", 6, [
        T("Na maioria das palavras, o plural é só acrescentar **-s**. Algumas pedem **-es** ou trocam o **-y** por **-ies**, e umas poucas são irregulares."),
        TB(["Regra", "Singular", "Plural"],
           [["+ s (a maioria)", "pen, laptop, student", "pens, laptops, students"],
            ["+ es (depois de s, x, ch, sh)", "box, watch", "boxes, watches"],
            ["consoante + y → ies", "city", "cities"],
            ["irregulares", "person, man, woman, child", "people, men, women, children"]]),
        EX("t2l3-s3"), EX("t2l3-s11"), EX("t2l3-s15"),
        WARN("*People* já é plural: ✗ *People is here.* → ✓ *People are here.* E *a/an* nunca vai com plural: ✗ *a pens* → ✓ *pens*."),
        TIP("**Pronúncia do -s:** /z/ depois de som vibrado (*pens* \"penz\", *chairs*), /s/ depois de som surdo (*desks*, *laptops*) e /ɪz/ depois de s, x, ch, sh (*nurses*, *boxes*). Não engula o -s: ele é a única marca do plural."),
    ], practice=["e2", "e3", "e6"]),
    G("g-these-those", "These e those: o plural de this e that", 4, [
        T("No plural, **this** vira **these** (estes, estas) e **that** vira **those** (aqueles, aquelas). O verbo vai para o plural: *These **are**…*"),
        TB(["Perto", "Longe"], [["this pen", "that pen"], ["these pens", "those pens"]]),
        EX("t2l3-s1"), EX("t2l3-s2"), EX("t2l3-s14"),
        TIP("*This* /ðɪs/ tem \"i\" curto; *these* /ðiːz/ tem \"i\" longo e termina em /z/. A diferença de som é a diferença de número."),
    ], practice=["e4", "e12"]),
    G("g-idade", "A idade: How old are you?", 5, [
        T("Em inglês, idade se diz com **to be**, e não com \"ter\": você **é** 26 anos. A pergunta é **How old are you?** (literalmente, \"quão velho você é?\")."),
        PAT("Resposta", "I'm", "<número>", "(years old)."),
        EX("t2l3-s4"), EX("t2l3-s5"), EX("t2l3-s6"), EX("t2l3-s7"),
        WARN("- ✗ *I have 26 years.* → ✓ *I'm 26.* ou *I'm 26 years old.*\n"
             "- ✗ *I'm 26 years.* → com *years*, o *old* é obrigatório: *I'm 26 years old.*"),
        CULT("Perguntar a idade de um adulto que você acabou de conhecer pode soar indiscreto nos EUA. Entre amigos, tudo bem."),
    ], practice=["e5", "e7"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Como se diz 15?", "15", ["fifteen", "fourteen", "five"], 0),
    MC("e2", "grammar", "Qual é o plural de *person*?", "one person, two…", ["people", "persones", "personies"], 0),
    FB("e3", "grammar", "Complete com o plural de *laptop*.", "Two [[1]], please.", [["laptops"]]),
    FB("e4", "grammar", "Complete: \"Estas são as minhas canetas.\"", "[[1]] are my pens.", [["These"]]),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I'm twenty-six.", "I have twenty-six years.", "I'm twenty-six years."], 0,
       "Idade com *to be*: *I'm 26* ou *I'm 26 years old*."),
    MC("e6", "grammar", "Complete a frase.", "Those people ___ students.", ["are", "is", "am"], 0, "*People* é plural → **are**."),
    ORD("e7", "Monte a pergunta: \"Quantos anos você tem?\"", sentence="t2l3-s4"),
    LS("e8", "Qual frase você ouviu?", "t2l3-s8", "choose_text",
       ["Emma is twenty-nine, and Rafa is twenty-seven.", "Emma is twenty-five, and Rafa is twenty-seven.", "Emma is twenty-nine, and Rafa is seventeen."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t2l3-s10", "choose_translation",
       ["Este laptop é velho, e aquele laptop é novo.", "Este laptop é novo, e aquele laptop é velho.", "Estes laptops são velhos."], 0),
    LS("e10", "Escreva a frase que você ouviu.", "t2l3-s6", "dictation",
       accept=["Bia is twenty-six years old.", "Bia is 26 years old.", "Bia is twenty six years old."]),
    MC("e11", "phonetic", "Em *fourteen*, qual sílaba é a forte?", "fourteen", ["a última (four-TEEN)", "a primeira (FOUR-teen)"], 0,
       "Os números de 13 a 19 têm a força no **-teen**."),
    MC("e12", "grammar", "Os laptops estão longe de você. Complete.", "___ are laptops.", ["Those", "These", "This"], 0,
       "Plural + longe → **those**."),
    ORD("e13", "Monte a frase: \"Estas são as minhas canetas.\"", sentence="t2l3-s1", use=P),
]

LESSON = lesson(
    "basico-t2-l3", TOPIC, "Plurais, these/those, números 11–20 e idade",
    "O plural dos substantivos (com people), these e those, os números de 11 a 20 e a idade com How old are you?",
    ["Formar o plural regular e os irregulares mais comuns", "Usar these e those", "Dizer os números de 11 a 29",
     "Perguntar e dizer a idade com to be"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
