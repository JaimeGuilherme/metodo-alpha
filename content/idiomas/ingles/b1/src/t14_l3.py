from alpha import *

TOPIC = "intermediario-t14"
LEX = []

SENTENCES = [
    S("t14l3-s1", "Working from home saves time. It also saves money.", "Trabalhar de casa economiza tempo. Também economiza dinheiro.", highlight=["also"]),
    S("t14l3-s2", "It's good for the environment as well.", "Também é bom para o meio ambiente.", highlight=["as well"]),
    S("t14l3-s3", "People are happier, and they work better too.", "As pessoas ficam mais felizes e trabalham melhor também.", highlight=["too"]),
    S("t14l3-s4", "Besides, the office is too small for everybody.", "Além disso, o escritório é pequeno demais para todo mundo.", highlight=["Besides"]),
    S("t14l3-s5", "Firstly, phones distract students. Secondly, they're expensive.", "Em primeiro lugar, o celular distrai os alunos. Em segundo lugar, é caro.", highlight=["Firstly", "Secondly"]),
    S("t14l3-s6", "In addition, kids talk more at lunch.", "Além disso, as crianças conversam mais no almoço.", highlight=["In addition"]),
    S("t14l3-s7", "What's more, their test results got better.", "E mais: os resultados das provas melhoraram.", highlight=["What's more"]),
    S("t14l3-s8", "Tom pointed out that the trains are often late.", "O Tom observou que os trens muitas vezes atrasam.", highlight=["pointed out"]),
    S("t14l3-s9", "There's no evidence that it works.", "Não há evidências de que funcione."),
    S("t14l3-s10", "New research shows that kids sleep better without phones.", "Uma pesquisa nova mostra que as crianças dormem melhor sem celular."),
    S("t14l3-s11", "Experts say children need more time outside.", "Os especialistas dizem que as crianças precisam de mais tempo ao ar livre."),
    S("t14l3-s12", "Some schools, for instance, keep phones in a box.", "Algumas escolas, por exemplo, guardam os celulares numa caixa.", highlight=["for instance"]),
    S("t14l3-s13", "She pointed out a typo in my email.", "Ela apontou um erro de digitação no meu e-mail."),
    S("t14l3-s14", "That's a strong argument.", "Esse é um argumento forte."),
    S("t14l3-s15", "As a result, the school banned phones.", "Como resultado, a escola proibiu celulares.", highlight=["As a result"]),
    S("t14l3-s16", "Can I point out one more thing?", "Posso observar mais uma coisa?", highlight=["point out"]),
]

SITUATIONS = [
    SIT("t14l3-d1", "Os argumentos da Bia",
        "Segunda-feira, 13 de novembro. A Bia prepara os argumentos para a reunião sobre o trabalho em casa. O Tom ajuda.",
        [
            L("t14l3-d1-1", "bia", "OK, first argument: working from home saves time. It also saves money.", "Bom, primeiro argumento: trabalhar de casa economiza tempo. Também economiza dinheiro."),
            L("t14l3-d1-2", "tom", "Good. And it's good for the environment as well. Fewer cars.", "Bom. E é bom para o meio ambiente também. Menos carros."),
            L("t14l3-d1-3", "bia", "Exactly. In addition, people are happier, and they work better too.", "Exatamente. Além disso, as pessoas ficam mais felizes e trabalham melhor também."),
            L("t14l3-d1-4", "tom", "The boss will ask for evidence. Is there any research?", "O chefe vai pedir evidências. Tem alguma pesquisa?"),
            L("t14l3-d1-5", "bia", "Yes. Experts say people work better with two days a week at home. What's more, our team finished the app early!", "Sim. Os especialistas dizem que as pessoas rendem mais com dois dias por semana em casa. E mais: a nossa equipe terminou o app antes do prazo!"),
            L("t14l3-d1-6", "tom", "That's a strong argument. Can I point out one more thing? The office is too small for everybody.", "Esse é um argumento forte. Posso observar mais uma coisa? O escritório é pequeno demais para todo mundo."),
            L("t14l3-d1-7", "bia", "Great! \"Besides, the office is too small for everybody.\" I'll put that at the end.", "Ótimo! \"Além disso, o escritório é pequeno demais para todo mundo.\" Vou pôr isso no final."),
        ], 3),
    SIT("t14l3-d2", "Celular na escola",
        "Terça-feira, 14 de novembro. A escola do Ben e da Lily proibiu celulares. A Linda e o Tom conversam.",
        [
            L("t14l3-d2-1", "linda", "I heard Ben's school banned phones. What do you think?", "Fiquei sabendo que a escola do Ben proibiu celular. O que você acha?"),
            L("t14l3-d2-2", "tom", "I like it. Firstly, phones distract students. Secondly, kids talk more at lunch.", "Eu gosto. Em primeiro lugar, o celular distrai os alunos. Em segundo lugar, as crianças conversam mais no almoço."),
            L("t14l3-d2-3", "linda", "And new research shows that kids sleep better without phones.", "E uma pesquisa nova mostra que as crianças dormem melhor sem celular."),
            L("t14l3-d2-4", "tom", "Right. Ben pointed out that their test results got better too. As a result, other schools want to do the same.", "Isso. O Ben observou que os resultados das provas melhoraram também. Como resultado, outras escolas querem fazer o mesmo."),
            L("t14l3-d2-5", "linda", "How does it work? Do they take the phones?", "Como funciona? Eles pegam os celulares?"),
            L("t14l3-d2-6", "tom", "Some schools, for instance, keep phones in a box. Ben's school uses a small bag that locks.", "Algumas escolas, por exemplo, guardam os celulares numa caixa. A escola do Ben usa uma bolsinha que tranca."),
            L("t14l3-d2-7", "linda", "In my day, there were no bags like that. There were no phones!", "No meu tempo, não tinha bolsinha nenhuma. Não tinha celular!"),
        ], 3),
]

VOCAB = [
    V("v3-point-out", "point out", "observar, apontar (um fato)", "phrasal verb", "ˌpɔɪnt ˈaʊt", "t14l3-s16",
      note="*Point out that* + frase, ou *point out* + coisa: *She pointed out a typo.*", tags=["phrasal-verb"]),
    V("v3-as-well", "as well", "também (no fim da frase)", "expressão", "əz ˈwel", "t14l3-s2"),
    V("v3-besides", "besides", "além disso", "advérbio", "bɪˈsaɪdz", "t14l3-s4"),
    V("v3-firstly", "firstly", "em primeiro lugar", "advérbio", "ˈfɝːstli", "t14l3-s5", note="Depois: *secondly*, *finally*."),
    V("v3-secondly", "secondly", "em segundo lugar", "advérbio", "ˈsekəndli", "t14l3-s5"),
    V("v3-in-addition", "in addition", "além disso", "expressão", "ɪn əˈdɪʃən", "t14l3-s6"),
    V("v3-whats-more", "what's more", "e mais, além do mais", "expressão", "ˌwʌts ˈmɔːr", "t14l3-s7"),
    V("v3-evidence", "evidence", "evidência, prova", "substantivo", "ˈevɪdəns", "t14l3-s9", note="Incontável: *some evidence* (não *an evidence*)."),
    V("v3-research", "research", "pesquisa (científica)", "substantivo", "ˈriːsɝːtʃ", "t14l3-s10", note="Incontável: *new research shows…*"),
    V("v3-expert", "expert", "especialista", "substantivo", "ˈekspɝːt", "t14l3-s11"),
    V("v3-distract", "distract", "distrair", "verbo", "dɪˈstrækt", "t14l3-s5"),
    V("v3-for-instance", "for instance", "por exemplo", "expressão", "fɚ ˈɪnstəns", "t14l3-s12", note="= *for example*."),
]

GRAMMAR = [
    G("g-adicao", "Somar argumentos: also, as well, too, besides, in addition", 10, [
        T("Para **somar** uma ideia a outra:"),
        TB(["Conector", "Posição", "Exemplo"],
           [["also", "antes do verbo principal (depois de be)", "It also saves money."], ["as well / too", "no fim da frase", "It's good for the environment as well."],
            ["Besides, / In addition, / What's more,", "começo de frase, com vírgula", "In addition, kids talk more at lunch."],
            ["Firstly, … Secondly, … Finally, …", "para organizar a lista", "Firstly, phones distract students."],
            ["As a result,", "consequência (T12)", "As a result, the school banned phones."]]),
        EX("t14l3-s1"), EX("t14l3-s2"), EX("t14l3-s3"), EX("t14l3-s4"), EX("t14l3-s5"), EX("t14l3-s6"),
        WARN("✗ *It saves also money.* → ✓ *It also saves money.*\n\n✗ *Also, too it's cheap.* → ✓ *It's cheap too.*\n\n✗ *an evidence* / *researches* → ✓ *some evidence* / *research* (incontáveis)"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-argumentos", "Argumentos e point out", 4, [
        T("*Point out* = chamar a atenção para um fato: *Tom pointed out that the trains are often late.* Um bom argumento tem *evidence*, *research* ou *experts*, e um exemplo (*for instance*)."),
        EX("t14l3-s8"), EX("t14l3-s9"), EX("t14l3-s12"), EX("t14l3-s14"),
        CULT("Vários estados americanos aprovaram leis que proíbem ou limitam o celular nas escolas. Os defensores citam pesquisas sobre atenção e sono; os críticos falam da segurança e do contato com os pais."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual frase está correta?", "Escolha a opção certa.", ["It also saves money.", "It saves also money.", "Also it saves money too."], 0, "*Also* antes do verbo principal."),
    MC("e2", "grammar", "Complete a frase.", "It's good for the environment as ___.", ["well", "also", "besides"], 0, "*As well* no fim."),
    MC("e3", "grammar", "Complete a frase.", "___, phones distract students. Secondly, they're expensive.", ["Firstly", "Besides", "Too"], 0, "*Firstly… Secondly…*"),
    FB("e4", "grammar", "Complete: \"Além disso, as crianças conversam mais no almoço.\"", "In [[1]], kids talk more at lunch.", [["addition"]], "*In addition*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["New research shows that kids sleep better.", "New researches show that kids sleep better.", "A new research show that kids sleep better."], 0, "*Research* é incontável."),
    MC("e6", "vocabulary", "O que significa *point out*?", "Tom pointed out that the trains are often late.", ["observar, apontar", "esquecer", "reclamar"], 0, "*Point out* = observar."),
    MC("e7", "vocabulary", "O que significa *for instance*?", "Some schools, for instance, keep phones in a box.", ["por exemplo", "por isso", "por fim"], 0, "*For instance* = por exemplo."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "There's no ___ that it works.", ["evidence", "expert", "besides"], 0, "*Evidence* = evidência."),
    ORD("e9", "Monte a frase: \"Posso observar mais uma coisa?\"", sentence="t14l3-s16", distractors=["at"]),
    LS("e10", "Qual frase você ouviu?", "t14l3-s7", "choose_text",
       ["What's more, their test results got better.", "What's more, their test results got worse.", "As a result, their test results got better."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t14l3-s11", "choose_translation",
       ["Os especialistas dizem que as crianças precisam de mais tempo ao ar livre.", "As crianças dizem que precisam de mais tempo livre.", "Os professores dizem que as crianças estudam pouco."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t14l3-s14", "dictation", accept=["That's a strong argument.", "That is a strong argument."], use=P),
]

LESSON = lesson(
    "intermediario-t14-l3", TOPIC, "Além disso",
    "Somar e organizar argumentos com also, as well, too, besides, in addition, what's more e firstly/secondly, o vocabulário de evidências e o phrasal verb point out.",
    ["Posicionar also, as well e too", "Organizar argumentos com firstly, secondly e in addition",
     "Usar evidence e research como incontáveis", "Usar point out"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
