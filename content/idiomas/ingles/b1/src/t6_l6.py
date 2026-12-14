from alpha import *

TOPIC = "intermediario-t6"
LEX = []

MESSAGE = [
    ("t6l6-d1-1", "Hi, Mother! Thanks for the birthday message. Twenty-eight years old… I can't believe it!",
     "Oi, mãe! Obrigada pela mensagem de aniversário. Vinte e oito anos… Não acredito!", None),
    ("t6l6-d1-2", "I'm fine, but today I miss you so much. If you lived here, you'd come to my party tonight.",
     "Eu estou bem, mas hoje estou com muita saudade. Se você morasse aqui, viria à minha festa hoje à noite.", None),
    ("t6l6-d1-3", "Sometimes I think: what would happen if I went back to Belo Horizonte?",
     "Às vezes eu penso: o que aconteceria se eu voltasse para Belo Horizonte?", None),
    ("t6l6-d1-4", "I'd see you and Father every weekend, and I'd eat my grandmother's cheese bread again.",
     "Eu veria você e o pai todo fim de semana, e comeria o pão de queijo da vovó de novo.", None),
    ("t6l6-d1-5", "But if I left Chicago now, I'd lose my new job and my friends here.",
     "Mas se eu saísse de Chicago agora, perderia o meu emprego novo e os meus amigos daqui.", None),
    ("t6l6-d1-6", "I feel that I belong to two places now. My roots are in Brazil, but my life is here.",
     "Sinto que pertenço a dois lugares agora. As minhas raízes estão no Brasil, mas a minha vida está aqui.", None),
    ("t6l6-d1-7", "Don't worry, I'm not going to decide anything today. I'd rather enjoy my birthday!",
     "Não se preocupe, não vou decidir nada hoje. Prefiro aproveitar o meu aniversário!", None),
    ("t6l6-d1-8", "I'll call you as soon as I get home tonight. Love you!",
     "Te ligo assim que chegar em casa hoje à noite. Te amo!", None),
]
PASSAGE_MESSAGE = " ".join(t for _, t, _, _ in MESSAGE)

SENTENCES = [
    S("t6l6-s1", "Bia is twenty-eight today.", "A Bia faz vinte e oito anos hoje."),
    S("t6l6-s2", "Belo Horizonte is my hometown.", "Belo Horizonte é a minha cidade natal."),
    S("t6l6-s3", "I feel that I belong here.", "Sinto que pertenço a este lugar.", literal="Sinto que pertenço aqui."),
    S("t6l6-s4", "My roots are in Brazil.", "As minhas raízes estão no Brasil."),
    S("t6l6-s5", "I love learning about new cultures.", "Eu adoro aprender sobre culturas novas."),
    S("t6l6-s7", "Birthdays always make me nostalgic.", "Aniversários sempre me deixam nostálgica."),
    S("t6l6-s6", "You need a visa to work in the United States.", "Você precisa de visto para trabalhar nos Estados Unidos."),
]

SITUATIONS = [
    SIT("t6l6-d1", "Mensagem de voz para a mãe",
        "Sexta-feira, 5 de maio, aniversário de 28 anos da Bia. De manhã, ela grava uma mensagem de voz para a mãe, em inglês, para treinar. Ouça a mensagem.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in MESSAGE], 4),
    SIT("t6l6-d2", "E se eu voltasse para o Brasil?",
        "Sexta-feira, 5 de maio, à noite. A turma comemora o aniversário da Bia no Rivera's.",
        [
            L("t6l6-d2-1", "sam", "Happy birthday, Bia! The cake is on the house.", "Feliz aniversário, Bia! O bolo é por conta da casa."),
            L("t6l6-d2-2", "bia", "Thank you, Sam! You're all so kind.", "Obrigada, Sam! Vocês todos são tão gentis."),
            L("t6l6-d2-3", "emma", "You look a little sad. Is everything OK?", "Você parece um pouco triste. Está tudo bem?"),
            L("t6l6-d2-4", "bia", "I miss my family. Sometimes I think: what if I went back to Brazil?", "Estou com saudade da minha família. Às vezes eu penso: e se eu voltasse para o Brasil?"),
            L("t6l6-d2-5", "rafa", "I think about that too. If I went back, I'd miss Chicago.", "Eu também penso nisso. Se eu voltasse, eu sentiria falta de Chicago."),
            L("t6l6-d2-6", "linda", "If I were you, I'd visit them more often, unless the tickets are too expensive.", "Se eu fosse você, eu visitaria a família mais vezes, a não ser que as passagens estejam caras demais."),
            L("t6l6-d2-7", "bia", "I'm saving up for December. I'll book the tickets as soon as I can.", "Estou juntando dinheiro para dezembro. Vou comprar as passagens assim que puder."),
            L("t6l6-d2-8", "tom", "What would you miss the most if you left Chicago?", "Do que você sentiria mais falta se saísse de Chicago?"),
            L("t6l6-d2-9", "bia", "You, of course! And the lake in summer.", "De vocês, claro! E do lago no verão."),
            L("t6l6-d2-10", "emma", "Do you mind if we sing now? Sam has the candles ready.", "Você se importa se a gente cantar agora? O Sam já está com as velas prontas."),
            L("t6l6-d2-11", "bia", "Go ahead! But please don't sing too loud.", "Podem cantar! Mas, por favor, não cantem muito alto."),
            L("t6l6-d2-12", "rafa", "Too late! One, two, three…", "Tarde demais! Um, dois, três…"),
        ], 4),
]

VOCAB = [
    V("v3-hometown", "hometown", "cidade natal", "substantivo", "ˈhoʊmtaʊn", "t6l6-s2"),
    V("v3-nostalgic", "nostalgic", "nostálgico, com saudade (do passado)", "adjetivo", "nəˈstældʒɪk", "t6l6-s7", note="Para saudade de pessoas, o inglês usa *miss*: *I miss my family*."),
    V("v3-roots", "roots", "raízes, origens", "substantivo", "ruːts", "t6l6-s4"),
    V("v3-culture", "culture", "cultura", "substantivo", "ˈkʌltʃɚ", "t6l6-s5"),
    V("v3-visa", "visa", "visto (de entrada ou trabalho)", "substantivo", "ˈviːzə", "t6l6-s6", note="Pronúncia: \"VÍ-za\"."),
]

GRAMMAR = [
    G("g-revisao-t6", "Revisão: condicionais e pedidos", 6, [
        T("O Tópico mostrou como falar do que **não é real** e como pedir as coisas com educação. Na mensagem da Bia e na festa, todas as formas aparecem:"),
        TB(["Forma", "Uso", "Exemplo do Tópico"],
           [["If + passado, would + verbo", "situação imaginária", "If I went back, I'd miss Chicago."],
            ["If I were you, I'd…", "conselho", "If I were you, I'd visit them more often."],
            ["unless / as soon as + presente", "condição real", "I'll book the tickets as soon as I can."],
            ["Would you mind…? / Do you mind if…?", "pedido educado", "Do you mind if we sing now?"],
            ["I'd rather + verbo", "preferência", "I'd rather enjoy my birthday!"]]),
        EX("t6l6-s1"), EX("t6l6-s3"), EX("t6l6-s4"),
        WARN("✗ *If I would go back, I would miss Chicago.* → ✓ *If I went back, I'd miss Chicago.*\n\n"
             "✗ *…unless the tickets aren't expensive.* → ✓ *…unless the tickets are too expensive.*\n\n✗ *I'd rather to stay.* → ✓ *I'd rather stay.*"),
        CULT("Saudade não tem tradução exata em inglês. Os brasileiros nos EUA costumam dizer *I miss my family* ou *I'm homesick* (T1-l5). Muitos chamam a vida entre dois países de *living between two worlds*."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia a mensagem da Bia e responda.", "What would Bia do every weekend if she went back to Brazil?",
       ["She'd see her parents.", "She'd work at a café.", "She'd travel around Brazil."], 0, passage=PASSAGE_MESSAGE, expl="*I'd see you and Dad every weekend.*"),
    MC("e2", "reading", "Leia a mensagem da Bia e responda.", "What would Bia lose if she left Chicago now?",
       ["Her new job and her friends.", "Her apartment and her car.", "Her visa."], 0, passage=PASSAGE_MESSAGE,
       expl="*If I left Chicago now, I'd lose my new job and my friends here.*"),
    MC("e3", "reading", "Leia a mensagem da Bia e responda.", "Is Bia going to decide today?",
       ["No. She'd rather enjoy her birthday.", "Yes. She's going back to Brazil.", "Yes. She's going to stay in Chicago."], 0, passage=PASSAGE_MESSAGE,
       expl="*I'm not going to decide anything today. I'd rather enjoy my birthday!*"),
    MC("e4", "grammar", "Complete a frase.", "If I went back, I ___ Chicago.", ["would miss", "will miss", "missed"], 0, "Imaginário: *would* + verbo."),
    MC("e5", "grammar", "Complete o conselho.", "If I ___ you, I'd visit them more often.", ["were", "am", "would be"], 0, "*If I were you*."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I'll book the tickets as soon as I can.", "I'll book the tickets as soon as I will can.", "I book the tickets as soon as I could."], 0,
       "Depois de *as soon as*: presente."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Belo Horizonte is my ___.", ["hometown", "roots", "culture"], 0, "*Hometown* = cidade natal."),
    FB("e8", "vocabulary", "Complete: \"Aniversários sempre me deixam nostálgica.\"", "Birthdays always make me [[1]].", [["nostalgic"]], "*Nostalgic* = nostálgico."),
    ORD("e9", "Monte a frase: \"As minhas raízes estão no Brasil.\"", sentence="t6l6-s4", distractors=["is"]),
    LS("e10", "Qual frase você ouviu?", "t6l6-s6", "choose_text",
       ["You need a visa to work in the United States.", "You need a visa to live in the United States.", "You don't need a visa to work in the United States."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l6-s5", "choose_translation",
       ["Eu adoro aprender sobre culturas novas.", "Eu adoro ensinar a minha cultura.", "Eu adoro morar em outros países."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l6-s2", "dictation", accept=["Belo Horizonte is my hometown."], use=P),
]

LESSON = lesson(
    "intermediario-t6-l6", TOPIC, "Integração: os 28 anos da Bia",
    "Revisão do Tópico com a mensagem de voz da Bia para a mãe no dia do aniversário e a conversa na festa: e se ela voltasse para o Brasil?",
    ["Entender uma mensagem longa cheia de situações imaginárias", "Revisar o 2º condicional, If I were you, unless e as soon as",
     "Acompanhar uma conversa longa com os seis personagens", "Falar de saudade, raízes e pertencimento"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
