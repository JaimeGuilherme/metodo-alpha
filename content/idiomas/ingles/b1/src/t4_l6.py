from alpha import *

TOPIC = "intermediario-t4"
LEX = []

STORY = [
    ("t4l6-d1-1", "Last Sunday, my family had a meeting at the restaurant after we closed.",
     "No domingo passado, a minha família fez uma reunião no restaurante depois de fechar.", None),
    ("t4l6-d1-2", "My father had a dream: a food truck that takes our tacos to every part of Chicago.",
     "O meu pai tinha um sonho: um food truck que leva os nossos tacos para todos os cantos de Chicago.", None),
    ("t4l6-d1-3", "A food truck is a kind of small restaurant with a kitchen inside a truck.",
     "Um food truck é um tipo de restaurante pequeno, com uma cozinha dentro de um caminhão.", None),
    ("t4l6-d1-4", "My mother is the person who does all the numbers, so she made a plan.",
     "A minha mãe é quem cuida de todas as contas, então ela fez um plano.", None),
    ("t4l6-d1-5", "My cousin knows a man who sells second-hand trucks.", "O meu primo conhece um homem que vende caminhões usados.", None),
    ("t4l6-d1-6", "We saw a truck which is perfect for us. It's red, and it's huge inside.",
     "A gente viu um caminhão que é perfeito para nós. É vermelho e enorme por dentro.", None),
    ("t4l6-d1-7", "This is the secret plan I've been saving money for since January.",
     "Este é o plano secreto para o qual eu venho juntando dinheiro desde janeiro.", None),
    ("t4l6-d1-8", "We need a name that people can remember. My idea is \"Rivera's To Go\".",
     "A gente precisa de um nome que as pessoas consigam lembrar. A minha ideia é \"Rivera's To Go\".", None),
    ("t4l6-d1-9", "It's the most important project of my life, and I'm so excited!", "É o projeto mais importante da minha vida, e eu estou tão animado!", None),
]
PASSAGE_STORY = " ".join(t for _, t, _, _ in STORY)

SENTENCES = [
    S("t4l6-s1", "Sam's family is going to open a food truck.", "A família do Sam vai abrir um food truck."),
    S("t4l6-s2", "We watched the St. Patrick's Day parade downtown.", "A gente assistiu ao desfile do Dia de São Patrício no centro.",
      tts="We watched the Saint Patrick's Day parade downtown."),
    S("t4l6-s3", "Every year, Chicago dyes the river green.", "Todo ano, Chicago tinge o rio de verde."),
    S("t4l6-s4", "The food truck needs a lot of customers.", "O food truck precisa de muitos clientes."),
    S("t4l6-s5", "My cousin sells second-hand cars.", "O meu primo vende carros usados."),
    S("t4l6-s6", "The dancers with green hats were amazing.", "Os dançarinos de chapéu verde estavam incríveis."),
]

SITUATIONS = [
    SIT("t4l6-d1", "A reunião dos Rivera",
        "O Sam conta o que aconteceu na reunião da família no domingo, 12 de março. Ouça o relato.",
        [L(i, "sam", t, tr, tts=tts) for i, t, tr, tts in STORY], 4),
    SIT("t4l6-d2", "Dia de São Patrício",
        "Sexta-feira, 17 de março, Dia de São Patrício. A turma se encontra à noite, todo mundo de verde. O Sam tem uma novidade.",
        [
            L("t4l6-d2-1", "emma", "Happy St. Patrick's Day, everybody! Why aren't you wearing green, Rafa?", "Feliz Dia de São Patrício, pessoal! Por que você não está de verde, Rafa?",
              tts="Happy Saint Patrick's Day, everybody! Why aren't you wearing green, Rafa?"),
            L("t4l6-d2-2", "rafa", "I am! Look, my socks are green.", "Estou, sim! Olha, as minhas meias são verdes."),
            L("t4l6-d2-3", "bia", "Did you see the river last Saturday? They dyed it bright green!", "Vocês viram o rio no sábado passado? Eles tingiram de verde vivo!"),
            L("t4l6-d2-4", "tom", "Ben and Lily watched the parade. They loved the dancers with green hats.", "O Ben e a Lily assistiram ao desfile. Eles adoraram os dançarinos de chapéu verde."),
            L("t4l6-d2-5", "linda", "My grandparents came from Ireland, so this is a special day for me.", "Os meus avós vieram da Irlanda, então este é um dia especial para mim."),
            L("t4l6-d2-6", "sam", "It's a special day for me too. I have news!", "Para mim também é um dia especial. Tenho uma novidade!"),
            L("t4l6-d2-7", "emma", "Is this the secret plan you talked about in January?", "É o plano secreto de que você falou em janeiro?"),
            L("t4l6-d2-8", "sam", "Yes! My family is going to open a food truck.", "É! A minha família vai abrir um food truck."),
            L("t4l6-d2-9", "bia", "No way! A Rivera's food truck?", "Não acredito! Um food truck do Rivera's?"),
            L("t4l6-d2-10", "sam", "That's right. It's a truck which goes to offices, parks and festivals.", "Isso mesmo. É um caminhão que vai a escritórios, parques e festivais."),
            L("t4l6-d2-11", "rafa", "Who's going to drive it?", "Quem vai dirigir?"),
            L("t4l6-d2-12", "sam", "Me! I'm the one who's been saving money for it.", "Eu! Sou eu que venho juntando dinheiro para isso."),
            L("t4l6-d2-13", "tom", "That's a great idea. Can it come to our office on Fridays?", "Que ótima ideia. Ele pode ir ao nosso escritório às sextas?"),
            L("t4l6-d2-14", "sam", "Of course. You'll be my first customers!", "Claro. Vocês vão ser os meus primeiros clientes!"),
            L("t4l6-d2-15", "linda", "To Sam and the Riveras!", "Ao Sam e aos Rivera!"),
        ], 4),
]

VOCAB = [
    V("v3-food-truck", "food truck", "food truck, caminhão de comida", "substantivo", "ˈfuːd trʌk", "t4l6-s1",
      note="Em português do Brasil também se diz *food truck*. *Truck* (A2) = caminhão."),
    V("v3-parade", "parade", "desfile", "substantivo", "pəˈreɪd", "t4l6-s2"),
    V("v3-dye", "dye", "tingir", "verbo", "daɪ", "t4l6-s3", note="Passado: *dyed*. Mesmo som de *die* (morrer), outro sentido."),
    V("v3-sell", "sell", "vender", "verbo", "sel", "t4l6-s5", note="Irregular: *sell, sold, sold*. O contrário é *buy* (A1)."),
    V("v3-dancer", "dancer", "dançarino, bailarino", "substantivo", "ˈdænsɚ", "t4l6-s6"),
]

GRAMMAR = [
    G("g-revisao-t4", "Revisão: as orações relativas", 6, [
        T("O Tópico mostrou como dizer **de qual pessoa, coisa, lugar ou momento** você está falando. No relato do Sam e na conversa, todas aparecem:"),
        TB(["Para", "Use", "Exemplo do Tópico"],
           [["pessoas", "who / that", "My mother is the person who does all the numbers."],
            ["coisas", "which / that", "It's a truck which goes to offices and parks."],
            ["objeto (sem pronome)", "—", "This is the secret plan I've been saving money for."],
            ["lugares", "where", "This is the street where I lived as a kid."],
            ["de quem", "whose", "He's the artist whose mural is on our restaurant."],
            ["tempo", "when", "I remember the day when we arrived."]]),
        EX("t4l6-s1"), EX("t4l6-s6"), EX("t4l6-s5"),
        WARN("✗ *My cousin knows a man which sells trucks.* → ✓ *…a man who sells trucks.*\n\n✗ *We saw a truck that it is perfect.* → ✓ *We saw a truck that is perfect.*\n\n"
             "✗ *This is the plan that I've been saving money for it.* → ✓ *This is the plan (that) I've been saving money for.*"),
        CULT("Chicago leva o Dia de São Patrício (17 de março) a sério: no sábado anterior, o rio Chicago é tingido de verde e um grande desfile passa pelo centro. "
             "A cidade recebeu muitos imigrantes irlandeses no século XIX, e até quem não tem nada de irlandês se veste de verde."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia o relato do Sam e responda.", "Who does all the numbers in the Rivera family?",
       ["Sam's mother.", "Sam's father.", "Sam's cousin."], 0, passage=PASSAGE_STORY, expl="*My mother is the person who does all the numbers.*"),
    MC("e2", "reading", "Leia o relato do Sam e responda.", "How did the family find a truck?",
       ["Sam's cousin knows a man who sells trucks.", "They saw an ad online.", "Sam's father built it."], 0, passage=PASSAGE_STORY,
       expl="*My cousin knows a man who sells second-hand trucks.*"),
    MC("e3", "reading", "Leia o relato do Sam e responda.", "What name does Sam want for the food truck?",
       ["Rivera's To Go.", "Tacos on the Street.", "The Green Truck."], 0, passage=PASSAGE_STORY, expl="*My idea is \"Rivera's To Go\".*"),
    MC("e4", "grammar", "Complete a frase.", "My cousin knows a man ___ sells second-hand trucks.", ["who", "which", "where"], 0, "Pessoa: *who*."),
    MC("e5", "grammar", "Complete a frase.", "It's a truck ___ goes to offices and parks.", ["which", "who", "whose"], 0, "Coisa: *which* (ou *that*)."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["We saw a truck that is perfect for us.", "We saw a truck that it is perfect for us.", "We saw a truck who is perfect for us."], 0,
       "*That* já é o sujeito: sem *it*."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Every year, Chicago ___ the river green.", ["dyes", "sells", "parades"], 0, "*Dye* = tingir."),
    FB("e8", "vocabulary", "Complete: \"Vocês vão ser os meus primeiros clientes!\"", "You'll be my first [[1]]!", [["customers"]],
       "Cliente de restaurante ou loja: *customer*."),
    ORD("e9", "Monte a frase: \"O meu primo vende carros usados.\"", sentence="t4l6-s5", distractors=["sold"]),
    LS("e10", "Qual frase você ouviu?", "t4l6-s6", "choose_text",
       ["The dancers with green hats were amazing.", "The dancers with the green hats are amazing.", "The dancers which had green hats were amazing."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t4l6-s1", "choose_translation",
       ["A família do Sam vai abrir um food truck.", "A família do Sam vendeu o food truck.", "A família do Sam comprou um caminhão de mudança."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l6-s4", "dictation", accept=["The food truck needs a lot of customers."], use=P),
]

LESSON = lesson(
    "intermediario-t4-l6", TOPIC, "Integração: St. Patrick's Day e o plano do food truck",
    "Revisão do Tópico com o relato do Sam sobre a reunião da família, o Dia de São Patrício em Chicago e o segredo do Sam: o food truck dos Rivera.",
    ["Entender um relato com várias orações relativas", "Revisar who, which, that, where, whose e when",
     "Acompanhar uma conversa longa com os seis personagens", "Falar de festas da cidade e de um negócio de família"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
