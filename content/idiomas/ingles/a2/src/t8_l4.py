from alpha import *

TOPIC = "pre-intermediario-t8"
# verbo + to × verbo + -ing
LEX = ["point"]

SENTENCES = [
    S("t8l4-s1", "I enjoy running.", "Eu gosto de correr.", highlight=["enjoy running"]),
    S("t8l4-s2", "Emma decided to run a marathon.", "A Emma decidiu correr uma maratona.", highlight=["decided to run"]),
    S("t8l4-s3", "I prefer to run in the morning.", "Prefiro correr de manhã.", highlight=["prefer to run"]),
    S("t8l4-s4", "She stopped drinking coffee.", "Ela parou de tomar café.", highlight=["stopped drinking"]),
    S("t8l4-s5", "The marathon is twenty-six point two miles.", "A maratona tem vinte e seis vírgula duas milhas."),
    S("t8l4-s6", "That's about forty-two kilometers.", "Isso dá uns quarenta e dois quilômetros."),
    S("t8l4-s7", "Every runner gets a medal.", "Todo corredor ganha uma medalha."),
    S("t8l4-s8", "Emma has a very healthy diet.", "A Emma tem uma alimentação muito saudável."),
    S("t8l4-s9", "Rafa wants to be fit.", "O Rafa quer ficar em forma.", highlight=["wants to be"]),
    S("t8l4-s10", "Continue step by step.", "Continue passo a passo."),
    S("t8l4-s11", "I hope to finish the race.", "Espero terminar a corrida.", highlight=["hope to finish"]),
    S("t8l4-s12", "Ben loves playing baseball.", "O Ben adora jogar beisebol.", highlight=["loves playing"]),
    S("t8l4-s13", "Did you finish reading the book?", "Você terminou de ler o livro?", highlight=["finish reading"]),
]

SITUATIONS = [
    SIT("t8l4-d1", "Quanto é uma maratona?",
        "Domingo, 26 de setembro. Faltam duas semanas para a maratona. A Emma e a Bia tomam café no café do Sam.",
        [
            L("t8l4-d1-1", "sam", "Emma, how far is the marathon?", "Emma, qual é a distância da maratona?"),
            L("t8l4-d1-2", "emma", "It's twenty-six point two miles. That's about forty-two kilometers.", "São vinte e seis vírgula duas milhas. Dá uns quarenta e dois quilômetros."),
            L("t8l4-d1-3", "bia", "Wow! When did you decide to run a marathon?", "Nossa! Quando você decidiu correr uma maratona?"),
            L("t8l4-d1-4", "emma", "Last year. I'm going to be thirty in October, and I wanted to do something special.", "No ano passado. Vou fazer trinta anos em outubro, e eu queria fazer algo especial."),
            L("t8l4-d1-5", "sam", "Do you enjoy running every day?", "Você gosta de correr todo dia?"),
            L("t8l4-d1-6", "emma", "Yes, I enjoy running. But I hate getting up at five!", "Sim, eu gosto de correr. Mas odeio acordar às cinco!",
              note="*Enjoy* sempre com **-ing**: *I enjoy running*. ✗ *I enjoy to run*."),
            L("t8l4-d1-7", "bia", "And your diet? What do you eat?", "E a sua alimentação? O que você come?"),
            L("t8l4-d1-8", "emma", "I eat a lot of rice and vegetables. And I stopped drinking coffee.", "Como muito arroz e legumes. E parei de tomar café."),
            L("t8l4-d1-9", "sam", "No coffee? But you're in a café!", "Sem café? Mas você está num café!"),
            L("t8l4-d1-10", "emma", "OK, I'd like a tea, please.", "Tá, eu queria um chá, por favor."),
        ], 2),
    SIT("t8l4-d2", "O Rafa decidiu correr",
        "À tarde, o Rafa encontra a Emma no Lakefront Trail.",
        [
            L("t8l4-d2-1", "rafa", "Emma, I decided to run, too! I want to be fit.", "Emma, decidi correr também! Quero ficar em forma.",
              note="O Rafa quase disse *I decided running* (✗). *Decide*, *want*, *hope*, *plan* e *learn* pedem **to**."),
            L("t8l4-d2-2", "emma", "Great! Do you plan to run the marathon next year?", "Ótimo! Você pretende correr a maratona no ano que vem?"),
            L("t8l4-d2-3", "rafa", "Maybe. But first I need to learn to run slowly.", "Talvez. Mas primeiro preciso aprender a correr devagar."),
            L("t8l4-d2-4", "emma", "Start with one mile a day. Then continue step by step.", "Comece com uma milha por dia. Depois continue passo a passo."),
            L("t8l4-d2-5", "rafa", "One mile? I hope to finish it!", "Uma milha? Espero conseguir terminar!"),
            L("t8l4-d2-6", "emma", "You can do it. And don't forget to drink water!", "Você consegue. E não esqueça de beber água!"),
            L("t8l4-d2-7", "rafa", "Does every runner get a medal at the end?", "Todo corredor ganha medalha no final?"),
            L("t8l4-d2-8", "emma", "In the marathon, yes. Every runner gets a medal.", "Na maratona, sim. Todo corredor ganha uma medalha."),
        ], 2),
]

VOCAB = [
    V("v2-prefer", "prefer", "preferir", "verbo", "prɪˈfɝː", "t8l4-s3", note="Acento no fim: \"pri-FÊR\". Com *to* ou *-ing*: *I prefer to run / I prefer running*."),
    V("v2-continue", "continue", "continuar", "verbo", "kənˈtɪnjuː", "t8l4-s10", note="Mais formal que *go on*. *Continue* + *to* ou *-ing*."),
    V("v2-mile", "mile", "milha", "substantivo", "maɪl", "t8l4-s5", note="Uma milha ≈ 1,6 km. Nos EUA, distância e velocidade são em milhas (*miles per hour*)."),
    V("v2-kilometer", "kilometer", "quilômetro", "substantivo", "kɪˈlɑːmətər", "t8l4-s6", note="Americano: \"ki-LÁ-me-ter\". No britânico, *kilometre*."),
    V("v2-medal", "medal", "medalha", "substantivo", "ˈmedəl", "t8l4-s7", note="\"MÉ-dl\". *A gold medal* = medalha de ouro."),
    V("v2-diet", "diet", "alimentação, dieta", "substantivo", "ˈdaɪət", "t8l4-s8", note="*A healthy diet* = alimentação saudável. *Be on a diet* = estar de dieta."),
    V("v2-fit", "fit", "em forma", "adjetivo", "fɪt", "t8l4-s9", note="*Be fit / get fit*. Também \"servir\" para roupa: *These jeans don't fit*."),
    V("v2-step", "step", "passo, degrau", "substantivo", "step", "t8l4-s10", note="*Step by step* = passo a passo."),
]

GRAMMAR = [
    G("g-verbo-to", "Verbo + to: decide to, want to, hope to", 5, [
        T("Depois de alguns verbos, o próximo verbo vem com **to**:\n\n"
          "- *Emma **decided to** run a marathon.*\n"
          "- *Rafa **wants to** be fit.*\n"
          "- *I **hope to** finish the race.*"),
        TB(["Verbo", "Exemplo"],
           [["want to", "I want to be fit."], ["need to", "I need to learn."], ["decide to", "She decided to run."],
            ["hope to", "I hope to finish."], ["plan to", "Do you plan to run?"], ["learn to", "Learn to run slowly."], ["forget to", "Don't forget to drink water."]]),
        EX("t8l4-s2"), EX("t8l4-s9"), EX("t8l4-s11"),
        WARN("✗ *I decided running.* → ✓ *I decided to run.*\n\n✗ *I want running.* → ✓ *I want to run.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-verbo-ing", "Verbo + -ing: enjoy running, stop drinking", 6, [
        T("Outros verbos pedem **-ing**:\n\n"
          "- *I **enjoy running**.* (gostar de)\n"
          "- *She **stopped drinking** coffee.* (parar de)\n"
          "- *Did you **finish reading** the book?* (terminar de)\n\n"
          "Com **like, love, hate, prefer** e **continue**, os dois servem: *Ben loves playing / to play baseball.*"),
        TB(["Só -ing", "-ing ou to"],
           [["enjoy", "like / love / hate"], ["finish", "prefer"], ["stop", "continue"]]),
        EX("t8l4-s1"), EX("t8l4-s4"), EX("t8l4-s12"), EX("t8l4-s13"),
        WARN("✗ *I enjoy to run.* → ✓ *I enjoy running.*\n\n✗ *I finished to read.* → ✓ *I finished reading.*"),
        CULT("A maratona tem **26,2 milhas** (*twenty-six point two miles*), cerca de 42,2 km. Nos EUA, distâncias, placas e velocidades são em milhas. Na fala, o decimal é *point*: 26.2 = *twenty-six point two*."),
    ], practice=["e4", "e5", "e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete.", "Emma decided ___ a marathon.", ["to run", "running", "run"], 0, "*Decide* + **to**."),
    MC("e2", "grammar", "Complete.", "Rafa wants ___ fit.", ["to be", "being", "be"], 0, "*Want* + **to**."),
    FB("e3", "grammar", "Complete.", "Don't forget [[1]] drink water!", [["to"]], "*Forget* + **to**."),
    MC("e4", "grammar", "Complete.", "I enjoy ___.", ["running", "to run", "run"], 0, "*Enjoy* + **-ing**."),
    MC("e5", "grammar", "Complete.", "She stopped ___ coffee.", ["drinking", "to drink", "drink"], 0, "*Stop* + **-ing** = parar de."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I decided to run.", "I decided running.", "I decided run."], 0, "*Decide* + *to*."),
    MC("e7", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Ben loves playing baseball.", "Ben enjoys to play baseball.", "Ben decided playing baseball."], 0,
       "Com *love*, *-ing* ou *to* servem. *Enjoy* só com *-ing*; *decide* só com *to*."),
    MC("e8", "vocabulary", "Quantos quilômetros tem uma maratona?", "The marathon is twenty-six point two miles.", ["Cerca de 42 km.", "26 km.", "Cerca de 16 km."], 0,
       "Uma milha ≈ 1,6 km: 26,2 milhas ≈ 42,2 km."),
    MC("e9", "vocabulary", "O que significa *fit*?", "Rafa wants to be fit.", ["em forma", "feliz", "magro"], 0, "*Fit* = em forma."),
    ORD("e10", "Monte a frase: \"Espero terminar a corrida.\"", sentence="t8l4-s11", distractors=["finishing"]),
    LS("e11", "Qual frase você ouviu?", "t8l4-s4", "choose_text",
       ["She stopped drinking coffee.", "She stopped to drink coffee.", "She started drinking coffee."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l4-s1", "dictation", accept=["I enjoy running."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t8-l4", TOPIC, "Decidi correr",
    "Verbo + to (want, need, decide, hope, plan, learn, forget) e verbo + -ing (enjoy, finish, stop), com like/love/hate e prefer nos dois jeitos.",
    ["Usar to depois de decide, want e hope", "Usar -ing depois de enjoy, finish e stop",
     "Falar de distância em milhas e quilômetros", "Falar de treino e alimentação"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
