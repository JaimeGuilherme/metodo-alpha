from alpha import *

TOPIC = "pre-intermediario-t5"
LEX = []

EMAIL = [
    ("t5l5-d2-1", "Hi, family! Today was my moving day.", "Oi, família! Hoje foi o dia da minha mudança.", None),
    ("t5l5-d2-2", "Sam has a big truck, and he helped me with everything.", "O Sam tem uma caminhonete grande e me ajudou com tudo.", None),
    ("t5l5-d2-3", "We put a lot of boxes into the truck.", "Nós colocamos muitas caixas na caminhonete.", None),
    ("t5l5-d2-4", "There was too much traffic, but we got to Pilsen in the morning.", "Tinha trânsito demais, mas chegamos em Pilsen ainda de manhã.", None),
    ("t5l5-d2-5", "My studio is small, but there's enough space for my things.", "O meu studio é pequeno, mas tem espaço suficiente para as minhas coisas.", None),
    ("t5l5-d2-6", "Bia brought a mirror and some curtains for the windows.", "A Bia trouxe um espelho e umas cortinas para as janelas.", None),
    ("t5l5-d2-7", "Emma gave me a lamp. Everyone helped!", "A Emma me deu um abajur. Todo mundo ajudou!", None),
    ("t5l5-d2-8", "In the evening, we cleaned up Bia's apartment. Now her sofa is free!", "À noite, a gente arrumou o apartamento da Bia. Agora o sofá dela está livre!", None),
    ("t5l5-d2-9", "I'm very tired, but I'm very happy. Love, Rafa.", "Estou muito cansado, mas muito feliz. Beijos, Rafa.", None),
]
PASSAGE_EMAIL = " ".join(t for _, t, _, _ in EMAIL)

SENTENCES = [
    S("t5l5-s1", "We cleaned up the old apartment.", "Nós arrumamos o apartamento antigo.", highlight=["cleaned up"]),
    S("t5l5-s2", "Sam has a big truck.", "O Sam tem uma caminhonete grande."),
    S("t5l5-s3", "My socks are in the top drawer.", "As minhas meias estão na gaveta de cima."),
    S("t5l5-s4", "There's a big mirror in the bathroom.", "Tem um espelho grande no banheiro."),
    S("t5l5-s5", "The curtain is too long for the window.", "A cortina é comprida demais para a janela."),
    S("t5l5-s6", "I needed a truck for the move.", "Eu precisava de uma caminhonete para a mudança.", highlight=["needed a truck"]),
    S("t5l5-s7", "Let's put the boxes into the truck.", "Vamos colocar as caixas na caminhonete.", highlight=["into"]),
    S("t5l5-s8", "We have a few sandwiches and a little juice.", "Temos alguns sanduíches e um pouco de suco.", highlight=["a few", "a little"]),
]

SITUATIONS = [
    SIT("t5l5-d1", "O dia da mudança",
        "Sábado, 24 de abril. O Sam chega cedo com a caminhonete do restaurante da família. A Bia e a Emma vêm ajudar.",
        [
            L("t5l5-d1-1", "sam", "Good morning! The truck is outside.", "Bom dia! A caminhonete está lá fora."),
            L("t5l5-d1-2", "rafa", "Great! I needed a truck for the move. Thanks, Sam!", "Ótimo! Eu precisava de uma caminhonete para a mudança. Valeu, Sam!",
              note="O Rafa quase disse *I needed of a truck* (✗). Em inglês, *need* vem direto, sem *of*: *I needed a truck*."),
            L("t5l5-d1-3", "emma", "OK, everybody. Let's put the boxes into the truck.", "Bom, pessoal. Vamos colocar as caixas na caminhonete."),
            L("t5l5-d1-4", "bia", "This box is too heavy! What's in it?", "Esta caixa está pesada demais! O que tem nela?"),
            L("t5l5-d1-5", "rafa", "Books. I have too many books!", "Livros. Eu tenho livros demais!"),
            L("t5l5-d1-6", "sam", "Is everything in the truck?", "Está tudo na caminhonete?"),
            L("t5l5-d1-7", "rafa", "No. The mirror and the lamp are upstairs.", "Não. O espelho e o abajur estão lá em cima."),
            L("t5l5-d1-8", "emma", "Wow, your studio is bright! Where do the curtains go?", "Nossa, o seu studio é claro! Onde vão as cortinas?"),
            L("t5l5-d1-9", "rafa", "On the big window. And my socks go in the top drawer!", "Na janela grande. E as minhas meias vão na gaveta de cima!"),
            L("t5l5-d1-10", "bia", "Your special socks?", "As suas meias especiais?"),
            L("t5l5-d1-11", "rafa", "Yes! Nobody can take them now!", "É! Agora ninguém pega!"),
            L("t5l5-d1-12", "sam", "OK. Is there anything to eat? I'm hungry!", "Bom. Tem alguma coisa para comer? Estou com fome!"),
            L("t5l5-d1-13", "bia", "We have a few sandwiches and a little juice.", "Temos alguns sanduíches e um pouco de suco."),
        ], 3),
    SIT("t5l5-d2", "Mensagem para a família",
        "À noite, o Rafa escreve para os pais em Belo Horizonte, em inglês, para treinar. Ouça a leitura.",
        [L(i, "rafa", t, tr, tts=tts) for i, t, tr, tts in EMAIL], 2),
]

VOCAB = [
    V("v2-clean-up", "clean up", "arrumar, limpar tudo", "phrasal verb", "ˌkliːn ˈʌp", "t5l5-s1",
      note="Item 32 da trilha. *Clean* = limpar; *clean up* = deixar tudo arrumado e limpo, depois de uma festa ou de uma mudança.", tags=["phrasal-verb"]),
    V("v2-truck", "truck", "caminhão, caminhonete", "substantivo", "trʌk", "t5l5-s2", note="Nos EUA, a picape também é *truck* (*a pickup truck*)."),
    V("v2-drawer", "drawer", "gaveta", "substantivo", "drɔːr", "t5l5-s3", note="Uma sílaba só no americano: \"drór\". *The top drawer* = a gaveta de cima."),
    V("v2-mirror", "mirror", "espelho", "substantivo", "ˈmɪrər", "t5l5-s4", note="Dois *r* seguidos: \"MÍ-rer\"."),
    V("v2-curtain", "curtain", "cortina", "substantivo", "ˈkɝːtən", "t5l5-s5", note="O americano engole o *t*: \"KÊR-n\"."),
]

GRAMMAR = [
    G("g-revisao-t5", "Revisão: quantidade, indefinidos e movimento", 6, [
        T("O dia da mudança junta tudo do Tópico:\n\n"
          "- **quantidade**: *a lot of boxes*, *a few sandwiches*, *a little juice*;\n"
          "- **excesso e falta**: *too many books*, *too much traffic*, *enough space*;\n"
          "- **indefinidos**: *Is everything in the truck?* *Is there anything to eat?* *Nobody can take them.*;\n"
          "- **movimento**: *put the boxes into the truck*."),
        TB(["Estrutura", "Exemplo"],
           [["a few / a little", "a few sandwiches, a little juice"], ["too many / too much", "too many books, too much traffic"],
            ["enough + substantivo", "enough space"], ["every- / any- / no-", "everything, anything, nobody"], ["into", "into the truck"]]),
        EX("t5l5-s8"), EX("t5l5-s7"), EX("t5l5-s5"),
        WARN("✗ *too much books* → ✓ *too many books*\n\n✗ *Everybody are here* → ✓ *Everybody is here*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-need", "Need sem of", 3, [
        T("O português diz \"precisar **de**\"; o inglês não usa preposição depois de *need*:\n\n"
          "- *I need a truck.* / *I needed a truck for the move.*\n"
          "- *I need to call Sam.* (com verbo, use *to*)"),
        EX("t5l5-s6"),
        WARN("✗ *I need of a truck.* → ✓ *I need a truck.*"),
        CULT("Nos EUA, muita gente faz a mudança sozinha alugando um caminhão por um dia. Em Chicago, o 1º de maio é a data mais disputada, porque muitos contratos de aluguel terminam no fim de abril."),
    ], practice=["e5"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia a mensagem do Rafa e responda.", "Who helped Rafa with a truck?", ["Sam.", "Emma.", "Bia."], 0,
       passage=PASSAGE_EMAIL, expl="*Sam has a big truck, and he helped me with everything.*"),
    MC("e2", "reading", "Leia a mensagem do Rafa e responda.", "Is Rafa's studio big?", ["No, but there's enough space.", "Yes, it's very big.", "No, and there isn't enough space."], 0,
       passage=PASSAGE_EMAIL, expl="*My studio is small, but there's enough space for my things.*"),
    MC("e3", "reading", "Leia a mensagem do Rafa e responda.", "What did Bia bring?", ["A mirror and some curtains.", "A lamp.", "A truck."], 0,
       passage=PASSAGE_EMAIL, expl="*Bia brought a mirror and some curtains for the windows.*"),
    MC("e4", "grammar", "Complete.", "There was too ___ traffic.", ["much", "many", "few"], 0, "*Traffic* é incontável: **too much**."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I needed a truck.", "I needed of a truck.", "I needed to a truck."], 0,
       "*Need* + substantivo, sem *of*."),
    FB("e6", "grammar", "Complete com a preposição de movimento.", "Let's put the boxes [[1]] the truck.", [["into"]], "Para dentro: **into**."),
    MC("e7", "grammar", "Complete.", "Is there ___ to eat? I'm hungry!", ["anything", "nothing", "everything"], 0, "Pergunta: **anything**."),
    MC("e8", "vocabulary", "O que significa *clean up*?", "We cleaned up the old apartment.", ["arrumar, limpar tudo", "jogar fora", "mudar de casa"], 0,
       "*Clean up* = deixar tudo limpo e arrumado."),
    MC("e9", "vocabulary", "Complete: \"a gaveta de cima\".", "My socks are in the top ___.", ["drawer", "mirror", "curtain"], 0, "*Drawer* = gaveta."),
    ORD("e10", "Monte a frase: \"Nós arrumamos o apartamento antigo.\"", sentence="t5l5-s1", distractors=["out"]),
    LS("e11", "Qual frase você ouviu?", "t5l5-d1-5", "choose_text", ["Books. I have too many books!", "Books. I have too much books!", "Books. I have a few books!"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t5l5-s2", "dictation", accept=["Sam has a big truck."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t5-l5", TOPIC, "Integração: o dia da mudança do Rafa",
    "Revisão do Tópico no dia da mudança do Rafa, com diálogo longo e a mensagem dele para a família: quantidades, indefinidos, movimento e clean up.",
    ["Usar quantidades, indefinidos e preposições de movimento juntos", "Entender uma mensagem narrada",
     "Usar clean up", "Usar need sem of"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
