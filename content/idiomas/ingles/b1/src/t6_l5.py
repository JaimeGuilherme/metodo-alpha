from alpha import *

TOPIC = "intermediario-t6"
LEX = []

SENTENCES = [
    S("t6l5-s1", "What would you do if you found a wallet on the street?", "O que você faria se achasse uma carteira na rua?", highlight=["What would you do if"]),
    S("t6l5-s2", "I'd take it to the police.", "Eu levaria para a polícia."),
    S("t6l5-s3", "Would you tell the truth if it hurt your friend?", "Você diria a verdade se magoasse o seu amigo?", highlight=["tell the truth"]),
    S("t6l5-s4", "I'd never lie to my best friend.", "Eu nunca mentiria para o meu melhor amigo.", highlight=["lie"]),
    S("t6l5-s5", "It's a difficult dilemma.", "É um dilema difícil.", literal="É um dilema difícil."),
    S("t6l5-s6", "If a colleague cheated on a test, would you tell your boss?", "Se um colega colasse numa prova, você contaria ao chefe?"),
    S("t6l5-s7", "It isn't fair.", "Não é justo."),
    S("t6l5-s8", "I'd feel guilty if I kept the money.", "Eu me sentiria culpado se ficasse com o dinheiro."),
    S("t6l5-s9", "She's very generous with her time.", "Ela é muito generosa com o tempo dela."),
    S("t6l5-s10", "Don't be so selfish.", "Não seja tão egoísta."),
    S("t6l5-s11", "Honesty is very important to me.", "A honestidade é muito importante para mim."),
    S("t6l5-s12", "He pretended he didn't see me.", "Ele fingiu que não me viu."),
    S("t6l5-s13", "If he behaved like that at work, he'd lose his job.", "Se ele se comportasse assim no trabalho, perderia o emprego."),
    S("t6l5-s14", "It depends on the person.", "Depende da pessoa."),
    S("t6l5-s15", "What would you do in my place?", "O que você faria no meu lugar?"),
    S("t6l5-s16", "That's a difficult question. Let me think.", "Essa é uma pergunta difícil. Deixa eu pensar."),
]

SITUATIONS = [
    SIT("t6l5-d1", "O jogo dos dilemas",
        "Sexta-feira, 28 de abril. Depois do trabalho, a Bia, a Emma e o Tom jogam um jogo de perguntas difíceis.",
        [
            L("t6l5-d1-1", "emma", "OK, next card: \"What would you do if you found a wallet with a thousand dollars?\"", "Pronto, próxima carta: \"O que você faria se achasse uma carteira com mil dólares?\""),
            L("t6l5-d1-2", "tom", "Easy. I'd take it to the police. I'd feel guilty if I kept the money.", "Fácil. Eu levaria para a polícia. Eu me sentiria culpado se ficasse com o dinheiro."),
            L("t6l5-d1-3", "bia", "Me too. Honesty is very important to me.", "Eu também. A honestidade é muito importante para mim."),
            L("t6l5-d1-4", "emma", "Next one: \"If a colleague cheated on a test, would you tell your boss?\"", "Próxima: \"Se um colega colasse numa prova, você contaria ao chefe?\""),
            L("t6l5-d1-5", "bia", "Well, that's a difficult question. Let me think.", "Bom, essa é uma pergunta difícil. Deixa eu pensar."),
            L("t6l5-d1-6", "tom", "It depends on the person. First, I'd talk to my colleague.", "Depende da pessoa. Primeiro, eu falaria com o meu colega."),
            L("t6l5-d1-7", "emma", "And if he didn't listen?", "E se ele não escutasse?"),
            L("t6l5-d1-8", "tom", "Then I'd tell the boss. It isn't fair to the team.", "Aí eu contaria ao chefe. Não é justo com a equipe."),
            L("t6l5-d1-9", "bia", "This game is a dilemma machine!", "Este jogo é uma máquina de dilemas!"),
        ], 3),
    SIT("t6l5-d2", "Contar ou não contar?",
        "Terça-feira, 2 de maio. O Sam pede a opinião da Linda sobre um problema com um amigo.",
        [
            L("t6l5-d2-1", "sam", "Linda, what would you do in my place?", "Linda, o que você faria no meu lugar?"),
            L("t6l5-d2-2", "linda", "Tell me the problem first, dear.", "Primeiro me conta o problema, querido."),
            L("t6l5-d2-3", "sam", "My friend's new car has a problem, and the man who sold it to him knew.", "O carro novo do meu amigo tem um problema, e o homem que vendeu sabia."),
            L("t6l5-d2-4", "linda", "How do you know?", "Como você sabe?"),
            L("t6l5-d2-5", "sam", "My cousin knows him. He just pretended everything was OK.", "O meu primo conhece ele. Ele só fingiu que estava tudo bem."),
            L("t6l5-d2-6", "linda", "If I were you, I'd tell your friend. Would you want to know?", "Se eu fosse você, eu contaria para o seu amigo. Você ia querer saber?"),
            L("t6l5-d2-7", "sam", "Yes, I would. But he's so happy with the car.", "Ia, sim. Mas ele está tão feliz com o carro."),
            L("t6l5-d2-8", "linda", "A good friend tells the truth when it's difficult too.", "Um bom amigo diz a verdade, mesmo quando é difícil."),
            L("t6l5-d2-9", "sam", "You're right. I'd never lie to him. I'll call him tonight.", "Você tem razão. Eu nunca mentiria para ele. Vou ligar para ele hoje à noite."),
        ], 3),
]

VOCAB = [
    V("v3-dilemma", "dilemma", "dilema", "substantivo", "dɪˈlemə", "t6l5-s5"),
    V("v3-truth", "truth", "verdade", "substantivo", "truːθ", "t6l5-s3", note="*Tell the truth* = dizer a verdade (com *tell*, não *say*)."),
    V("v3-lie", "lie", "mentir; mentira", "verbo", "laɪ", "t6l5-s4", note="*Lie to someone*. Passado: *lied*. *Tell a lie* = contar uma mentira."),
    V("v3-cheat", "cheat", "colar (em prova), trapacear", "verbo", "tʃiːt", "t6l5-s6"),
    V("v3-fair", "fair", "justo", "adjetivo", "fer", "t6l5-s7", note="O contrário é *unfair*. *It isn't fair!* é muito comum."),
    V("v3-guilty", "guilty", "culpado", "adjetivo", "ˈɡɪlti", "t6l5-s8", note="O *u* é mudo: \"GUÍL-ti\"."),
    V("v3-generous", "generous", "generoso", "adjetivo", "ˈdʒenɚəs", "t6l5-s9"),
    V("v3-selfish", "selfish", "egoísta", "adjetivo", "ˈselfɪʃ", "t6l5-s10"),
    V("v3-honesty", "honesty", "honestidade", "substantivo", "ˈɑːnəsti", "t6l5-s11", note="O *h* é mudo, como em *honest* (T3-l5)."),
    V("v3-pretend", "pretend", "fingir", "verbo", "prɪˈtend", "t6l5-s12", note="Falso amigo: não é \"pretender\" (que é *intend* ou *plan*)."),
    V("v3-behave", "behave", "comportar-se", "verbo", "bɪˈheɪv", "t6l5-s13", note="*Behave yourself!* é o que se diz para uma criança: comporte-se!"),
    V("v3-depend-on", "depend on", "depender de", "expressão", "dɪˈpend ɑːn", "t6l5-s14", note="Sempre com *on*: ✗ *depend of*. *It depends* = depende."),
]

GRAMMAR = [
    G("g-dilemas", "What would you do if…? Falando de dilemas", 7, [
        T("Dilemas são situações imaginárias, então pedem o **2º condicional**. A pergunta-chave é ***What would you do if…?*** e a resposta vem com ***I'd…*** ou ***I wouldn't…***"),
        TB(["Pergunta", "Resposta"],
           [["What would you do if you found a wallet?", "I'd take it to the police."],
            ["Would you tell the truth?", "Yes, I would. / No, I wouldn't."],
            ["If a colleague cheated, would you tell your boss?", "It depends on the person."]]),
        T("Para ganhar tempo antes de responder: *That's a difficult question. Let me think.* / *It depends.* / *Hmm, I'm not sure.*"),
        EX("t6l5-s1"), EX("t6l5-s2"), EX("t6l5-s6"), EX("t6l5-s8"),
        WARN("✗ *What would you do if you would find a wallet?* → ✓ *…if you found a wallet?*\n\n✗ *It depends of the person.* → ✓ *It depends on the person.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-valores", "Valores e atitudes", 5, [
        T("Adjetivos para falar do caráter e das atitudes de alguém:\n\n"
          "- positivos: *honest* (T3-l5), *generous*, *fair*\n- negativos: *selfish*, *unfair*\n- sentimentos: *I'd feel guilty*\n\n"
          "E dois falsos amigos: *pretend* = fingir, *ignore* (T6-l2) = não dar atenção."),
        EX("t6l5-s3"), EX("t6l5-s4"), EX("t6l5-s12"), EX("t6l5-s7"),
        TIP("Na Speaking Parte 4 do B1 Preliminary, o examinador faz perguntas como *What would you do if…?*. Responda com o 2º condicional e dê um motivo: *I'd…, because…*"),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a pergunta.", "What would you do if you ___ a wallet on the street?", ["found", "would find", "find"], 0, "Parte do *if*: passado."),
    MC("e2", "grammar", "Complete a resposta.", "I ___ it to the police.", ["would take", "will took", "took"], 0, "Resposta imaginária: *would* + verbo."),
    FB("e3", "grammar", "Complete: \"Eu me sentiria culpado se ficasse com o dinheiro.\"", "I'd feel guilty if I [[1]] the money.", [["kept"]], "Passado de *keep*: *kept*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["It depends on the person.", "It depends of the person.", "It depends from the person."], 0, "*Depend on*."),
    MC("e5", "vocabulary", "O que significa *pretend*?", "He pretended he didn't see me.", ["fingiu", "pretendeu", "percebeu"], 0, "Falso amigo: *pretend* = fingir."),
    MC("e6", "vocabulary", "Complete com a palavra certa.", "Don't be so ___. Share with your brother.", ["selfish", "generous", "fair"], 0, "*Selfish* = egoísta."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Would you tell the ___ if it hurt your friend?", ["truth", "lie", "honest"], 0, "*Tell the truth*."),
    MC("e8", "vocabulary", "O que significa *It isn't fair*?", "It isn't fair to the team.", ["Não é justo.", "Não é bonito.", "Não é fácil."], 0, "*Fair* = justo."),
    ORD("e9", "Monte a frase: \"O que você faria no meu lugar?\"", sentence="t6l5-s15", distractors=["will"]),
    LS("e10", "Qual frase você ouviu?", "t6l5-s4", "choose_text",
       ["I'd never lie to my best friend.", "I never lied to my best friend.", "I'll never lie to my best friend."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t6l5-s13", "choose_translation",
       ["Se ele se comportasse assim no trabalho, perderia o emprego.", "Ele se comportou mal e perdeu o emprego.", "Se ele trabalhasse mais, ganharia mais."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l5-s11", "dictation", accept=["Honesty is very important to me."], use=P),
]

LESSON = lesson(
    "intermediario-t6-l5", TOPIC, "Dilemas",
    "Falar de dilemas e situações difíceis com What would you do if…?, ganhar tempo para responder e descrever valores e atitudes (honesty, fair, selfish, guilty).",
    ["Perguntar e responder What would you do if…?", "Ganhar tempo numa resposta difícil (It depends…)",
     "Falar de valores e atitudes", "Evitar os falsos amigos pretend e ignore"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
