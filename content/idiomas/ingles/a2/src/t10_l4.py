from alpha import *

TOPIC = "pre-intermediario-t10"
# integração final do Nível: festa de 29 anos do Rafa + retrospectiva do ano
LEX = []

YEAR = [
    ("t10l4-d2-1", "This year was amazing.", "Este ano foi incrível.", None),
    ("t10l4-d2-2", "In January, Sam came back from Mexico, and we started a new year together.", "Em janeiro, o Sam voltou do México, e a gente começou um ano novo junto.", None),
    ("t10l4-d2-3", "In April, Rafa moved to his studio in Pilsen.", "Em abril, o Rafa se mudou para o studio dele em Pilsen.", None),
    ("t10l4-d2-4", "In May, my mother visited me, and I turned twenty-seven.", "Em maio, a minha mãe me visitou, e eu fiz vinte e sete anos.", None),
    ("t10l4-d2-5", "In the summer, Rafa had the flu, and Sam started working at a hotel.", "No verão, o Rafa pegou gripe, e o Sam começou a trabalhar num hotel.", None),
    ("t10l4-d2-6", "In October, Emma ran the Chicago Marathon. We were very proud of her!", "Em outubro, a Emma correu a Maratona de Chicago. A gente ficou muito orgulhoso dela!", None),
    ("t10l4-d2-7", "In November, Rafa and I visited New York.", "Em novembro, eu e o Rafa conhecemos Nova York.", None),
    ("t10l4-d2-8", "And tonight, Rafa is twenty-nine!", "E hoje à noite, o Rafa faz vinte e nove anos!", None),
    ("t10l4-d2-9", "I'm lucky. I have the best friends in Chicago. Best wishes for next year!", "Eu tenho sorte. Tenho os melhores amigos em Chicago. Felicidades para o ano que vem!", None),
]
PASSAGE_YEAR = " ".join(t for _, t, _, _ in YEAR)

SENTENCES = [
    S("t10l4-s1", "Cheers! To Rafa!", "Saúde! Ao Rafa!", highlight=["Cheers"]),
    S("t10l4-s2", "Happy New Year, everybody!", "Feliz Ano-Novo, pessoal!", highlight=["Happy New Year"]),
    S("t10l4-s3", "Merry Christmas, Linda!", "Feliz Natal, Linda!", highlight=["Merry Christmas"]),
    S("t10l4-s4", "Best wishes for next year!", "Felicidades para o ano que vem!", highlight=["Best wishes"]),
    S("t10l4-s5", "Happy birthday, Rafa! You're twenty-nine today!", "Feliz aniversário, Rafa! Você faz vinte e nove anos hoje!"),
    S("t10l4-s6", "This was the best year of my life.", "Este foi o melhor ano da minha vida.", highlight=["the best"]),
    S("t10l4-s7", "We were very proud of her.", "A gente ficou muito orgulhoso dela."),
    S("t10l4-s8", "If you come to Brazil, you'll love it.", "Se vocês forem ao Brasil, vão adorar.", highlight=["If you come"]),
    S("t10l4-s9", "Ben and Lily made this card for you.", "O Ben e a Lily fizeram este cartão para você."),
    S("t10l4-s10", "I've had a wonderful year.", "Tive um ano maravilhoso.", highlight=["I've had"]),
]

SITUATIONS = [
    SIT("t10l4-d1", "Surpresa!",
        "Domingo, 12 de dezembro. No apartamento da Bia, todo mundo espera o Rafa no escuro.",
        [
            L("t10l4-d1-1", "bia", "Quiet, everybody! He's here! Turn off the lights!", "Silêncio, pessoal! Ele chegou! Apaguem as luzes!"),
            L("t10l4-d1-2", "sam", "Surprise! Happy birthday, Rafa!", "Surpresa! Feliz aniversário, Rafa!",
              note="Para desejar feliz aniversário: *Happy birthday!* Na música, *Happy birthday to you*. ✗ *Happy birthday for you*."),
            L("t10l4-d1-3", "rafa", "What? A party for me? I didn't know!", "O quê? Uma festa para mim? Eu não sabia!"),
            L("t10l4-d1-4", "emma", "Happy birthday! You're twenty-nine today!", "Feliz aniversário! Você faz vinte e nove anos hoje!"),
            L("t10l4-d1-5", "rafa", "Thank you! I can't believe it!", "Obrigado! Não acredito!"),
            L("t10l4-d1-6", "tom", "Ben and Lily made this card for you.", "O Ben e a Lily fizeram este cartão para você."),
            L("t10l4-d1-7", "sam", "And I brought the cake. It's your favorite!", "E eu trouxe o bolo. É o seu preferido!"),
            L("t10l4-d1-8", "rafa", "Sam! You didn't tell me!", "Sam! Você não me contou!"),
            L("t10l4-d1-9", "sam", "Of course not! If I tell you, it isn't a surprise!", "Claro que não! Se eu te conto, não é surpresa!"),
            L("t10l4-d1-10", "linda", "Happy birthday to you, dear. And Merry Christmas!", "Feliz aniversário para você, querido. E feliz Natal!"),
            L("t10l4-d1-11", "rafa", "Thank you, everybody. This was the best year of my life! If you come to Brazil, you'll love it.", "Obrigado, pessoal. Este foi o melhor ano da minha vida! Se vocês forem ao Brasil, vão adorar."),
            L("t10l4-d1-12", "tom", "Everybody, cheers! To Rafa!", "Pessoal, saúde! Ao Rafa!"),
            L("t10l4-d1-13", "emma", "Cheers! And Happy New Year!", "Saúde! E feliz Ano-Novo!"),
        ], 3),
    SIT("t10l4-d2", "A retrospectiva da Bia",
        "Na festa, a Bia pede silêncio e lê uma retrospectiva do ano. Ouça a leitura.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in YEAR], 3),
]

VOCAB = [
    V("v2-cheers", "Cheers!", "Saúde! (no brinde)", "interjeição", "tʃɪrz", "t10l4-s1", note="No brinde. No britânico, também quer dizer \"valeu\"."),
    V("v2-happy-new-year", "Happy New Year!", "Feliz Ano-Novo!", "expressão", "ˌhæpi nuː ˈjɪr", "t10l4-s2", note="A véspera é *New Year's Eve*."),
    V("v2-merry-christmas", "Merry Christmas!", "Feliz Natal!", "expressão", "ˌmeri ˈkrɪsməs", "t10l4-s3",
      note="*Merry* só aparece nesta expressão. Para incluir todo mundo, muitos americanos dizem *Happy Holidays!*"),
    V("v2-best-wishes", "Best wishes", "Felicidades, um abraço", "expressão", "ˌbest ˈwɪʃɪz", "t10l4-s4", note="Também para fechar um e-mail ou cartão: *Best wishes, Bia*."),
]

GRAMMAR = [
    G("g-revisao-a2", "Revisão final do Nível A2", 8, [
        T("Na festa e na retrospectiva da Bia aparece quase tudo do A2:"),
        TB(["Ponto", "Exemplo"],
           [["past simple", "In April, Rafa moved to his studio."], ["present perfect", "I've had a wonderful year."],
            ["superlativo", "This was the best year of my life."], ["1º condicional", "If you come to Brazil, you'll love it."],
            ["zero condicional", "If I tell you, it isn't a surprise."], ["be lucky", "I'm lucky. I have the best friends."],
            ["proud of", "We were very proud of her."]]),
        EX("t10l4-s6"), EX("t10l4-s7"), EX("t10l4-s8"), EX("t10l4-s10"),
        WARN("✗ *Happy birthday for you.* → ✓ *Happy birthday!* / *Happy birthday to you!*\n\n✗ *Congratulation!* → ✓ *Congratulations!*"),
        CULT("Em dezembro, os americanos desejam *Merry Christmas!* ou, para incluir todo mundo, *Happy Holidays!* No brinde, *Cheers!* Num cartão de fim de ano, feche com *Best wishes* ou *Happy New Year!*"),
    ], practice=["e4", "e5", "e6", "e7"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia a retrospectiva da Bia e responda.", "Where did Rafa move in April?", ["To his studio in Pilsen.", "To New York.", "To Brazil."], 0,
       passage=PASSAGE_YEAR, expl="*In April, Rafa moved to his studio in Pilsen.*"),
    MC("e2", "reading", "Leia a retrospectiva da Bia e responda.", "What did Emma do in October?", ["She ran the Chicago Marathon.", "She visited New York.", "She had the flu."], 0,
       passage=PASSAGE_YEAR, expl="*In October, Emma ran the Chicago Marathon.*"),
    MC("e3", "reading", "Leia a retrospectiva da Bia e responda.", "How old is Rafa tonight?", ["Twenty-nine.", "Twenty-seven.", "Thirty."], 0,
       passage=PASSAGE_YEAR, expl="*And tonight, Rafa is twenty-nine!*"),
    MC("e4", "grammar", "Como se deseja feliz aniversário?", "Escolha a frase certa.", ["Happy birthday!", "Happy birthday for you!", "Congratulation for birthday!"], 0,
       "*Happy birthday!* (na música, *to you*)."),
    MC("e5", "grammar", "Complete.", "This was ___ year of my life.", ["the best", "the better", "the most good"], 0, "Superlativo irregular: *the best*."),
    FB("e6", "grammar", "Complete o 1º condicional.", "If you come to Brazil, you'[[1]] love it.", [["ll"]], "Resultado: *'ll*."),
    MC("e7", "grammar", "Complete.", "We were very proud ___ her.", ["of", "for", "with"], 0, "*Proud* **of**."),
    MC("e8", "vocabulary", "O que se diz no brinde?", "Everybody, ___! To Rafa!", ["cheers", "merry", "best"], 0, "*Cheers!* = saúde!"),
    MC("e9", "vocabulary", "Como se diz \"Feliz Natal!\"?", "Escolha a expressão.", ["Merry Christmas!", "Happy Christmas Day!", "Good Christmas!"], 0,
       "*Merry Christmas!* (também *Happy Holidays!*)."),
    MC("e10", "vocabulary", "O que significa *Best wishes*?", "Best wishes for next year!", ["Felicidades", "Os melhores desejos de compra", "Boa sorte na prova"], 0,
       "Para desejar coisas boas ou fechar um cartão."),
    LS("e11", "Qual frase você ouviu?", "t10l4-s6", "choose_text",
       ["This was the best year of my life.", "This was the better year of my life.", "This is the best year of my life."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t10l4-s2", "dictation", accept=["Happy New Year, everybody!", "Happy New Year, everybody."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t10-l4", TOPIC, "Integração final: os 29 anos do Rafa",
    "Tudo do Nível A2 junto: a festa surpresa de 29 anos do Rafa, os votos de fim de ano e a retrospectiva narrada do ano da Bia.",
    ["Usar os tempos e estruturas do A2 juntos", "Desejar feliz aniversário, Natal e Ano-Novo",
     "Entender uma retrospectiva narrada", "Fazer um brinde"],
    30, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
