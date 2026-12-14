from alpha import *

TOPIC = "intermediario-t7"
LEX = []

SENTENCES = [
    S("t7l4-s1", "My father told me to check the gas every morning.", "O meu pai me mandou verificar o gás toda manhã.", highlight=["told me to check"]),
    S("t7l4-s2", "He told me not to park near the school.", "Ele me disse para não estacionar perto da escola.", highlight=["told me not to park"]),
    S("t7l4-s3", "Ms. Reed asked us to send the reports by Friday.", "A Ms. Reed pediu para a gente mandar os relatórios até sexta.", highlight=["asked us to send"]),
    S("t7l4-s4", "She asked me not to be late.", "Ela me pediu para não me atrasar.", highlight=["asked me not to be"]),
    S("t7l4-s5", "\"Wait here,\" she said.", "\"Espere aqui\", ela disse."),
    S("t7l4-s6", "She told me to wait there.", "Ela me disse para esperar lá."),
    S("t7l4-s7", "\"Please don't touch the engine,\" he said.", "\"Por favor, não mexa no motor\", ele disse."),
    S("t7l4-s8", "He asked us not to touch the engine.", "Ele pediu para a gente não mexer no motor."),
    S("t7l4-s9", "Can you pass on the message to Emma?", "Você pode passar o recado para a Emma?", highlight=["pass on"]),
    S("t7l4-s10", "I passed on your message to the team.", "Passei o seu recado para a equipe."),
    S("t7l4-s11", "Read the instructions carefully.", "Leia as instruções com atenção."),
    S("t7l4-s12", "The gas tank is empty again.", "O tanque de gás está vazio de novo."),
    S("t7l4-s13", "Call me immediately if there's a problem.", "Me liga imediatamente se tiver algum problema."),
    S("t7l4-s14", "He asked politely, so I said yes.", "Ele pediu com educação, então eu disse que sim."),
    S("t7l4-s15", "Wipe the table after every order.", "Limpe a mesa depois de cada pedido."),
    S("t7l4-s16", "Unplug the coffee machine at night.", "Tire a cafeteira da tomada à noite."),
]

SITUATIONS = [
    SIT("t7l4-d1", "As regras do caminhão",
        "Sexta-feira, 26 de maio. O Sam treina o primo no food truck e conta as instruções que o pai deu.",
        [
            L("t7l4-d1-1", "sam", "OK, my father gave me a list of instructions for the truck.", "Pronto, o pai me deu uma lista de instruções para o caminhão."),
            L("t7l4-d1-2", "rafa", "Your cousin isn't here yet. Should I take notes for him?", "O seu primo ainda não chegou. Quer que eu anote para ele?"),
            L("t7l4-d1-3", "sam", "Yes, please. First, he told me to check the gas every morning.", "Sim, por favor. Primeiro, ele me mandou verificar o gás toda manhã."),
            L("t7l4-d1-4", "rafa", "Check the gas. Got it. What's next?", "Verificar o gás. Anotado. E depois?"),
            L("t7l4-d1-5", "sam", "He told me not to park near the school. There's no space there.", "Ele me disse para não estacionar perto da escola. Não tem espaço lá."),
            L("t7l4-d1-6", "rafa", "And the kitchen?", "E a cozinha?"),
            L("t7l4-d1-7", "sam", "He asked us to wipe the table after every order and to unplug the coffee machine at night.", "Ele pediu para a gente limpar a mesa depois de cada pedido e tirar a cafeteira da tomada à noite."),
            L("t7l4-d1-8", "rafa", "Anything about the engine?", "Alguma coisa sobre o motor?"),
            L("t7l4-d1-9", "sam", "He asked us not to touch it. And he told me to call him immediately if there was a problem.", "Ele pediu para a gente não mexer. E me disse para ligar para ele imediatamente se tivesse algum problema."),
            L("t7l4-d1-10", "rafa", "OK. I'll pass on the list to your cousin.", "Tá bom. Vou passar a lista para o seu primo."),
        ], 3),
    SIT("t7l4-d2", "O recado da Ms. Reed",
        "Terça-feira, 30 de maio. A Ms. Reed saiu cedo e deixou um recado com o Rafa para a equipe.",
        [
            L("t7l4-d2-1", "rafa", "Everybody, Ms. Reed asked me to pass on a message.", "Pessoal, a Ms. Reed me pediu para passar um recado."),
            L("t7l4-d2-2", "rafa", "She asked us to send the reports by Friday.", "Ela pediu para a gente mandar os relatórios até sexta."),
            L("t7l4-d2-3", "rafa", "She also told us to read the client's instructions carefully.", "Ela também mandou a gente ler as instruções do cliente com atenção."),
            L("t7l4-d2-4", "rafa", "And she asked me not to forget one thing: the meeting on Monday is at nine, not at ten.", "E ela me pediu para não esquecer uma coisa: a reunião de segunda é às nove, não às dez."),
            L("t7l4-d2-5", "rafa", "She asked everybody not to be late, because the client is coming.", "Ela pediu para ninguém se atrasar, porque o cliente vem."),
            L("t7l4-d2-6", "rafa", "That's all. If you have questions, she told me to give you her number.", "É isso. Se tiverem perguntas, ela me disse para passar o número dela para vocês."),
        ], 3),
]

VOCAB = [
    V("v3-pass-on", "pass on", "passar (um recado, uma informação) adiante", "phrasal verb", "ˌpæs ˈɑːn", "t7l4-s9",
      note="*Pass on a message to someone*. Com pronome no meio (*pass it on*) só mais adiante, no T9.", tags=["phrasal-verb"]),
    V("v3-instructions", "instructions", "instruções", "substantivo", "ɪnˈstrʌkʃənz", "t7l4-s11", note="Quase sempre no plural."),
    V("v3-gas", "gas", "gás; gasolina (nos EUA)", "substantivo", "ɡæs", "t7l4-s12", note="Nos EUA, *gas* também é gasolina: *gas station* = posto."),
    V("v3-tank", "tank", "tanque", "substantivo", "tæŋk", "t7l4-s12"),
    V("v3-engine", "engine", "motor", "substantivo", "ˈendʒɪn", "t7l4-s7"),
    V("v3-immediately", "immediately", "imediatamente", "advérbio", "ɪˈmiːdiətli", "t7l4-s13"),
    V("v3-politely", "politely", "com educação, educadamente", "advérbio", "pəˈlaɪtli", "t7l4-s14", note="De *polite* (A2) + *-ly*."),
    V("v3-wipe", "wipe", "limpar (passando um pano)", "verbo", "waɪp", "t7l4-s15"),
    V("v3-unplug", "unplug", "tirar da tomada", "verbo", "ʌnˈplʌɡ", "t7l4-s16"),
]

GRAMMAR = [
    G("g-ordens-relatadas", "Ordens e pedidos relatados", 8, [
        T("Para contar uma **ordem** ou um **pedido**, use:\n\n"
          "- ordem: ***told* + pessoa + *to* + verbo** → *He **told me to check** the gas.*\n"
          "- pedido: ***asked* + pessoa + *to* + verbo** → *She **asked us to send** the reports.*\n"
          "- negativa: ***not to*** → *He told me **not to park** near the school.*\n\n"
          "Aqui não há recuo de tempo: o verbo fica no infinitivo com *to*."),
        TB(["A pessoa disse", "Você conta"],
           [["\"Wait here.\"", "She told me to wait there."],
            ["\"Please send the reports by Friday.\"", "She asked us to send the reports by Friday."],
            ["\"Please don't touch the engine.\"", "He asked us not to touch the engine."],
            ["\"Don't be late.\"", "She told us not to be late."]]),
        EX("t7l4-s5"), EX("t7l4-s6"), EX("t7l4-s7"), EX("t7l4-s8"),
        WARN("✗ *She said me to wait.* → ✓ *She told me to wait.*\n\n✗ *He told me don't park there.* → ✓ *He told me not to park there.*\n\n"
             "✗ *She asked us that we send the reports.* → ✓ *She asked us to send the reports.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-instrucoes", "Dando instruções", 4, [
        T("Instruções diretas usam o **imperativo** (A1): *Read the instructions carefully.* / *Wipe the table after every order.* / *Unplug the coffee machine at night.*\n\n"
          "Quando você passa essas instruções para outra pessoa, elas viram *told/asked someone to…*. E para passar um recado: *pass on*."),
        EX("t7l4-s11"), EX("t7l4-s15"), EX("t7l4-s16"), EX("t7l4-s9"),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "O pai disse: \"Check the gas every morning.\" Complete.", "My father told me ___ the gas every morning.", ["to check", "check", "checking"], 0,
       "*told* + pessoa + *to* + verbo."),
    MC("e2", "grammar", "Ele disse: \"Don't park near the school.\" Complete.", "He told me ___ near the school.", ["not to park", "don't park", "to not parking"], 0, "Negativa: *not to*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["She told me to wait.", "She said me to wait.", "She told to me wait."], 0, "*Tell* + pessoa + *to*."),
    FB("e4", "grammar", "Ela pediu: \"Please send the reports by Friday.\" Complete.", "She asked us [[1]] send the reports by Friday.", [["to"]], "*asked* + pessoa + *to*."),
    MC("e5", "grammar", "Ela disse: \"Please don't be late.\" Complete.", "She asked me ___ late.", ["not to be", "to not being", "don't be"], 0, "*asked me not to be*."),
    MC("e6", "vocabulary", "O que significa *pass on* nesta frase?", "Can you pass on the message to Emma?", ["passar o recado adiante", "ignorar o recado", "apagar o recado"], 0,
       "*Pass on* = passar adiante."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "Call me ___ if there's a problem.", ["immediately", "politely", "carefully"], 0, "*Immediately* = imediatamente."),
    MC("e8", "vocabulary", "O que significa *unplug*?", "Unplug the coffee machine at night.", ["tirar da tomada", "ligar", "lavar"], 0, "*Unplug* = tirar da tomada."),
    ORD("e9", "Monte a frase: \"Ele me disse para não estacionar perto da escola.\"", sentence="t7l4-s2", distractors=["don't"]),
    LS("e10", "Qual frase você ouviu?", "t7l4-s4", "choose_text",
       ["She asked me not to be late.", "She asked me to be late.", "She told me I was late."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l4-s10", "choose_translation",
       ["Passei o seu recado para a equipe.", "A equipe me passou o seu recado.", "Esqueci o seu recado."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l4-s11", "dictation", accept=["Read the instructions carefully."], use=P),
]

LESSON = lesson(
    "intermediario-t7-l4", TOPIC, "Ordens e pedidos",
    "Ordens e pedidos relatados com told/asked someone (not) to, instruções no imperativo e o phrasal verb pass on.",
    ["Relatar ordens com told someone to", "Relatar pedidos com asked someone to",
     "Fazer a negativa com not to", "Passar recados e instruções (pass on)"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
