from alpha import *

TOPIC = "pre-intermediario-t5"
# pronomes indefinidos (some-/any-/no-/every- + -thing/-one/-body/-where) que ainda não eram do A1
LEX = ["something", "anything", "everything", "someone", "anyone", "everyone", "somebody", "anybody", "nobody", "everybody",
       "somewhere", "anywhere", "everywhere"]

SENTENCES = [
    S("t5l3-s1", "Did you find out anything?", "Você descobriu alguma coisa?", highlight=["find out", "anything"]),
    S("t5l3-s2", "Someone has my socks!", "Alguém está com as minhas meias!", highlight=["Someone"]),
    S("t5l3-s3", "I looked everywhere, but I didn't find anything.", "Eu procurei em todo lugar, mas não achei nada.", highlight=["everywhere", "anything"]),
    S("t5l3-s4", "Nobody knows.", "Ninguém sabe.", highlight=["Nobody knows"]),
    S("t5l3-s5", "Everyone here uses the laundry room.", "Todo mundo aqui usa a lavanderia.", highlight=["Everyone", "uses"]),
    S("t5l3-s6", "The laundry room is in the basement.", "A lavanderia fica no porão."),
    S("t5l3-s7", "That's strange!", "Que estranho!"),
    S("t5l3-s8", "Is there anybody downstairs?", "Tem alguém lá embaixo?", highlight=["anybody"]),
    S("t5l3-s9", "It was a mistake. I'm very sorry!", "Foi um engano. Me desculpe!"),
    S("t5l3-s10", "Is that true?", "Isso é verdade?"),
    S("t5l3-s11", "It was only a joke!", "Foi só uma brincadeira!"),
    S("t5l3-s12", "These are my special socks for the gym.", "Estas são as minhas meias especiais da academia."),
    S("t5l3-s13", "I want to eat something.", "Eu quero comer alguma coisa.", highlight=["something"]),
    S("t5l3-s14", "Everything is in the box.", "Está tudo na caixa.", highlight=["Everything is"]),
    S("t5l3-s15", "My keys are somewhere in the kitchen.", "As minhas chaves estão em algum lugar da cozinha.", highlight=["somewhere"]),
]

SITUATIONS = [
    SIT("t5l3-d1", "O mistério das meias",
        "Sexta-feira, 23 de abril. Na véspera da mudança, o Rafa lava as roupas na lavanderia do porão do prédio da Bia e volta irritado.",
        [
            L("t5l3-d1-1", "rafa", "Bia! Someone has my socks!", "Bia! Alguém está com as minhas meias!"),
            L("t5l3-d1-2", "bia", "Your socks? That's strange!", "As suas meias? Que estranho!"),
            L("t5l3-d1-3", "rafa", "These are my special socks for the gym. I looked everywhere, but I didn't find anything.", "São as minhas meias especiais da academia. Procurei em todo lugar, mas não achei nada."),
            L("t5l3-d1-4", "bia", "Is there anybody downstairs?", "Tem alguém lá embaixo?"),
            L("t5l3-d1-5", "rafa", "No. Nobody knows.", "Não. Ninguém sabe.",
              note="O Rafa quase disse *Nobody don't know* (✗). *Nobody* já é negativo: o verbo fica afirmativo, *Nobody knows*."),
            L("t5l3-d1-6", "bia", "Everyone here uses the laundry room.", "Todo mundo aqui usa a lavanderia.",
              note="*Everyone* pede verbo no singular: *Everyone uses*. ✗ *Everyone use* / *Everybody are*."),
            L("t5l3-d1-7", "rafa", "I'm going to find out!", "Eu vou descobrir!"),
        ], 2),
    SIT("t5l3-d2", "O culpado",
        "Uma hora depois, o Sr. Lee, o vizinho, bate na porta com um saco de roupas. O Rafa conta para a Bia.",
        [
            L("t5l3-d2-1", "bia", "Did you find out anything?", "Você descobriu alguma coisa?"),
            L("t5l3-d2-2", "rafa", "Yes! Mr. Lee had my socks. It was a mistake.", "Descobri! O Sr. Lee estava com as minhas meias. Foi um engano."),
            L("t5l3-d2-3", "bia", "Is that true?", "Isso é verdade?"),
            L("t5l3-d2-4", "rafa", "Yes. His socks are black, and my socks are black, too.", "É. As meias dele são pretas, e as minhas também."),
            L("t5l3-d2-5", "bia", "And now? Is everything OK?", "E agora? Está tudo bem?"),
            L("t5l3-d2-6", "rafa", "Yes. He said, \"Your socks are too big for me!\" It was only a joke.", "Está. Ele disse: \"As suas meias são grandes demais para mim!\" Foi só uma brincadeira."),
        ], 2),
]

VOCAB = [
    V("v2-find-out", "find out", "descobrir (uma informação)", "phrasal verb", "ˌfaɪnd ˈaʊt", "t5l3-s1",
      note="Item 29 da trilha. Irregular: *find – found – found*. *Find* (achar um objeto) × *find out* (descobrir uma informação).", tags=["phrasal-verb"]),
    V("v2-laundry", "laundry", "roupa para lavar; lavanderia", "substantivo", "ˈlɔːndri", "t5l3-s5",
      note="*Do the laundry* = lavar a roupa. *The laundry room* = a lavanderia do prédio."),
    V("v2-basement", "basement", "porão, subsolo", "substantivo", "ˈbeɪsmənt", "t5l3-s6", note="Nos prédios antigos de Chicago, é onde ficam as máquinas de lavar."),
    V("v2-socks", "socks", "meias", "substantivo (plural)", "sɑːks", "t5l3-s2", note="*A pair of socks* = um par de meias."),
    V("v2-strange", "strange", "estranho", "adjetivo", "streɪndʒ", "t5l3-s7", note="*That's strange!* = que estranho! Uma pessoa desconhecida é *a stranger*."),
    V("v2-special", "special", "especial", "adjetivo", "ˈspeʃəl", "t5l3-s12", note="Duas sílabas: \"SPÉ-xau\"."),
    V("v2-true", "true", "verdadeiro, verdade", "adjetivo", "truː", "t5l3-s10", note="*Is that true?* = isso é verdade? *That's true.* = é verdade."),
    V("v2-mistake", "mistake", "erro, engano", "substantivo", "mɪˈsteɪk", "t5l3-s9", note="*Make a mistake* = cometer um erro (com *make*, não *do*)."),
    V("v2-joke", "joke", "piada, brincadeira", "substantivo", "dʒoʊk", "t5l3-s11", note="*Tell a joke* = contar uma piada. *It was only a joke* = foi só brincadeira."),
]

GRAMMAR = [
    G("g-indefinidos", "Something, anyone, nobody, everywhere", 7, [
        T("Os indefinidos combinam um começo e um final:\n\n"
          "- **-thing** = coisa; **-one** ou **-body** = pessoa; **-where** = lugar.\n\n"
          "E seguem a regra de *some* × *any*:\n\n"
          "- **some-** na afirmativa (e em ofertas): *I want to eat something.*\n"
          "- **any-** na pergunta e na negativa: *Did you find out anything?* *I didn't find anything.*\n"
          "- **no-** = nenhum, já é negativo: *Nobody knows.*\n"
          "- **every-** = todo(s): *Everything is in the box.*"),
        TB(["", "-thing", "-one / -body", "-where"],
           [["some-", "something", "someone / somebody", "somewhere"], ["any-", "anything", "anyone / anybody", "anywhere"],
            ["no-", "nothing", "no one / nobody", "nowhere"], ["every-", "everything", "everyone / everybody", "everywhere"]]),
        EX("t5l3-s13"), EX("t5l3-s2"), EX("t5l3-s3"), EX("t5l3-s15"),
        TIP("*-one* e *-body* são iguais: *someone* = *somebody*. O *-one* é um pouco mais comum na escrita."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-nobody-everyone", "Nobody knows, everyone uses: concordância e negativa", 6, [
        T("Duas armadilhas do brasileiro:\n\n"
          "1. **No-** já é negativo. Não junte com *don't* (dupla negativa): *Nobody knows.* / *I don't know anything.*\n"
          "2. **Every-**, **some-** e **no-** pedem verbo no **singular**: *Everyone **uses** the laundry room.* *Everything **is** in the box.*"),
        TB(["Errado", "Certo"],
           [["Nobody don't know.", "Nobody knows."], ["I don't know nothing.", "I don't know anything."], ["Everybody are here.", "Everybody is here."]]),
        EX("t5l3-s4"), EX("t5l3-s5"), EX("t5l3-s14"),
        WARN("✗ *Nobody don't know.* → ✓ *Nobody knows.*\n\n✗ *I don't know nothing.* → ✓ *I don't know anything.* (ou *I know nothing.*)\n\n✗ *Everybody are here.* → ✓ *Everybody is here.*"),
        CULT("Meia sumida na lavanderia do prédio é um clássico americano: muita gente deixa as roupas na secadora e outra pessoa tira para usar a máquina. Por isso há quem cole um aviso: *Please don't leave your laundry in the machine!*"),
    ], practice=["e5", "e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a pergunta.", "Did you find out ___?", ["anything", "something", "nothing"], 0, "Pergunta: **any-**."),
    MC("e2", "grammar", "Complete a afirmativa.", "I want to eat ___.", ["something", "anything", "nothing"], 0, "Afirmativa: **some-**."),
    FB("e3", "grammar", "Complete: \"em todo lugar\".", "I looked [[1]], but I didn't find anything.", [["everywhere"]], "Lugar: **-where**; todo: **every-**."),
    MC("e4", "grammar", "Complete: \"em algum lugar\".", "My keys are ___ in the kitchen.", ["somewhere", "anywhere", "nowhere"], 0, "Afirmativa, lugar: **somewhere**."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Nobody knows.", "Nobody don't know.", "Nobody doesn't know."], 0,
       "*Nobody* já é negativo."),
    MC("e6", "grammar", "Complete.", "Everyone here ___ the laundry room.", ["uses", "use", "are using"], 0, "*Everyone* + verbo no singular."),
    FB("e7", "grammar", "Corrija: \"I didn't find nothing.\"", "I didn't find [[1]].", [["anything"]], "Com *didn't*: **anything**."),
    MC("e8", "vocabulary", "O que significa *find out*?", "I'm going to find out!", ["descobrir", "achar um objeto", "sair"], 0, "*Find out* = descobrir uma informação."),
    MC("e9", "vocabulary", "Complete: \"Foi um engano.\"", "It was a ___.", ["mistake", "joke", "laundry"], 0, "*Mistake* = erro, engano."),
    ORD("e10", "Monte a frase: \"Está tudo na caixa.\"", sentence="t5l3-s14", distractors=["are"]),
    LS("e11", "Qual frase você ouviu?", "t5l3-s8", "choose_text",
       ["Is there anybody downstairs?", "Is there nobody downstairs?", "Is there anybody upstairs?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l3-s4", "dictation", accept=["Nobody knows."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t5-l3", TOPIC, "Alguém viu minhas meias?",
    "Pronomes indefinidos com some-, any-, no- e every-; verbo no singular com everyone; a dupla negativa; e o phrasal verb find out.",
    ["Usar something, anyone, nobody e everywhere", "Evitar a dupla negativa",
     "Concordar everyone e everybody com o verbo no singular", "Usar find out"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
