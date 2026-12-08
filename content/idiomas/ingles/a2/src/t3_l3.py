from alpha import *

TOPIC = "pre-intermediario-t3"
# "let" entra na fórmula fixa "Let me check my calendar", ensinada na Gramática
LEX = ["let"]

SENTENCES = [
    S("t3l3-s1", "I'm picking up my mother at the airport on Friday.", "Eu vou buscar a minha mãe no aeroporto na sexta.",
      highlight=["I'm picking up"]),
    S("t3l3-s2", "I'm meeting Emma for lunch tomorrow.", "Eu vou almoçar com a Emma amanhã.", highlight=["I'm meeting"]),
    S("t3l3-s3", "Bia has a dentist appointment on Monday.", "A Bia tem dentista marcado na segunda."),
    S("t3l3-s4", "We're having a meeting with the boss at ten.", "Nós vamos ter uma reunião com o chefe às dez.", highlight=["We're having"]),
    S("t3l3-s5", "The train leaves at 8:15.", "O trem sai às 8h15.", tts="The train leaves at eight fifteen.", highlight=["leaves"]),
    S("t3l3-s6", "What are you doing the day after tomorrow?", "O que você vai fazer depois de amanhã?", highlight=["are you doing"]),
    S("t3l3-s7", "Let me check my calendar.", "Deixa eu ver a minha agenda."),
    S("t3l3-s8", "My schedule is very busy this week.", "A minha agenda está muito cheia esta semana."),
    S("t3l3-s9", "Tom isn't coming to the office tomorrow.", "O Tom não vem ao escritório amanhã.", highlight=["isn't coming"]),
    S("t3l3-s10", "The movie starts at seven thirty.", "O filme começa às sete e meia.", highlight=["starts"]),
    S("t3l3-s11", "Are you working on Saturday?", "Você vai trabalhar no sábado?", highlight=["Are you working"]),
    S("t3l3-s12", "We're finishing the project next week.", "Nós vamos terminar o projeto na semana que vem.", highlight=["We're finishing"]),
    S("t3l3-s13", "The customer is arriving at three.", "O cliente chega às três.", highlight=["is arriving"]),
    S("t3l3-s14", "When does the meeting start?", "Quando começa a reunião?", highlight=["does", "start"]),
    S("t3l3-s15", "Sorry, I can't. I'm seeing the dentist on Thursday.", "Desculpa, não posso. Vou ao dentista na quinta.", highlight=["I'm seeing"]),
]

SITUATIONS = [
    SIT("t3l3-d1", "Marcando a reunião",
        "Segunda-feira, 8 de março. O Tom procura um horário na agenda da Bia.",
        [
            L("t3l3-d1-1", "tom", "Bia, are you free on Thursday afternoon? We have a meeting with a new customer.", "Bia, você está livre na quinta à tarde? Temos uma reunião com um cliente novo."),
            L("t3l3-d1-2", "bia", "Let me check my calendar… Sorry, I'm seeing the dentist on Thursday.", "Deixa eu ver a minha agenda… Desculpa, vou ao dentista na quinta."),
            L("t3l3-d1-3", "tom", "OK. And Friday?", "Tá. E na sexta?"),
            L("t3l3-d1-4", "bia", "Friday is fine. What time does the meeting start?", "Sexta está ótimo. Que horas começa a reunião?"),
            L("t3l3-d1-5", "tom", "It starts at ten. The customer's train arrives at nine thirty.", "Começa às dez. O trem do cliente chega às nove e meia."),
            L("t3l3-d1-6", "bia", "Great. Are we presenting the new project?", "Ótimo. A gente vai apresentar o projeto novo?"),
            L("t3l3-d1-7", "tom", "Yes. And I'm picking up the customer at the station.", "Vamos. E eu vou buscar o cliente na estação."),
            L("t3l3-d1-8", "bia", "Great. See you on Friday!", "Ótimo. Até sexta!"),
        ], 2),
    SIT("t3l3-d2", "Semana cheia",
        "À noite, em casa, a Bia tenta combinar um programa com o Rafa.",
        [
            L("t3l3-d2-1", "bia", "Rafa, are you free tomorrow night?", "Rafa, você está livre amanhã à noite?"),
            L("t3l3-d2-2", "rafa", "No, I'm meeting Sam at the gym.", "Não, vou encontrar o Sam na academia.",
              note="O Rafa quase disse *I meet Sam tomorrow* (✗). Compromisso marcado pede o present continuous: *I'm meeting Sam*."),
            L("t3l3-d2-3", "bia", "And the day after tomorrow?", "E depois de amanhã?"),
            L("t3l3-d2-4", "rafa", "I'm working late. My boss wants the project on Friday.", "Vou trabalhar até tarde. O meu chefe quer o projeto na sexta."),
            L("t3l3-d2-5", "bia", "Busy week!", "Que semana cheia!"),
            L("t3l3-d2-6", "rafa", "Yes. But on Saturday, I'm looking at an apartment!", "É. Mas no sábado eu vou ver um apartamento!"),
            L("t3l3-d2-7", "bia", "Really? Where is it?", "Sério? Onde fica?"),
            L("t3l3-d2-8", "rafa", "Near the lake. The bus leaves at nine. Do you want to come?", "Perto do lago. O ônibus sai às nove. Quer vir?"),
            L("t3l3-d2-9", "bia", "Sure!", "Claro!"),
        ], 2),
]

VOCAB = [
    V("v2-pick-up", "pick up", "buscar (alguém); pegar (algo)", "phrasal verb", "ˌpɪk ˈʌp", "t3l3-s1",
      note="Item 26 da trilha. *Pick up* + pessoa = buscar de carro ou a pé: *I'm picking up my mother at the airport.* Também é pegar do chão.",
      tags=["phrasal-verb"]),
    V("v2-appointment", "appointment", "horário marcado, consulta", "substantivo", "əˈpɔɪntmənt", "t3l3-s3",
      note="Com médico, dentista ou cabeleireiro: *a dentist appointment*. Reunião de trabalho é *meeting*."),
    V("v2-meeting", "meeting", "reunião", "substantivo", "ˈmiːtɪŋ", "t3l3-s4", note="*Have a meeting* = ter uma reunião."),
    V("v2-dentist", "dentist", "dentista", "substantivo", "ˈdentɪst", "t3l3-s3",
      note="*See the dentist* ou *go to the dentist* = ir ao dentista."),
    V("v2-schedule", "schedule", "agenda, horário, programação", "substantivo", "ˈskedʒuːl", "t3l3-s8",
      note="Americano: /ˈskedʒuːl/, com *sk*. O britânico diz /ˈʃedjuːl/."),
    V("v2-calendar", "calendar", "calendário; agenda", "substantivo", "ˈkæləndər", "t3l3-s7",
      note="*Let me check my calendar* = deixa eu ver a minha agenda."),
    V("v2-the-day-after-tomorrow", "the day after tomorrow", "depois de amanhã", "expressão", "ðə ˌdeɪ ˌæftər təˈmɑːroʊ", "t3l3-s6",
      note="Sem preposição antes: *What are you doing the day after tomorrow?*"),
    V("v2-project", "project", "projeto", "substantivo", "ˈprɑːdʒekt", "t3l3-s12"),
    V("v2-boss", "boss", "chefe", "substantivo", "bɔːs", "t3l3-s4"),
    V("v2-customer", "customer", "cliente", "substantivo", "ˈkʌstəmər", "t3l3-s13", note="Quem compra numa loja ou empresa é *customer*."),
]

GRAMMAR = [
    G("g-present-continuous-futuro", "Present continuous para compromissos marcados", 6, [
        T("Quando o plano **já está marcado** (com hora, lugar, outra pessoa), o inglês usa o **present continuous** com uma expressão de futuro: "
          "*I'm meeting Emma for lunch tomorrow.*\n\n"
          "A diferença para o *going to* é pequena: *going to* é a **intenção**; o present continuous é o **compromisso na agenda**. "
          "A expressão de tempo (*tomorrow, on Friday, at ten*) mostra que é futuro."),
        TB(["Compromisso", "Exemplo"],
           [["encontro", "I'm meeting Emma tomorrow."], ["consulta", "I'm seeing the dentist on Thursday."], ["buscar alguém", "I'm picking up my mother on Friday."],
            ["pergunta", "Are you working on Saturday?"]]),
        EX("t3l3-s2"), EX("t3l3-s4"), EX("t3l3-s11"),
        WARN("✗ *I meet Emma tomorrow.* → ✓ *I'm meeting Emma tomorrow.*\n\n✗ *I see the dentist on Thursday.* → ✓ *I'm seeing the dentist on Thursday.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-present-simple-horarios", "Present simple para horários fixos", 5, [
        T("Para **horários de transporte, filmes, reuniões e eventos** (tabelas que não dependem de você), use o **present simple**: "
          "*The train leaves at 8:15. The movie starts at seven thirty. When does the meeting start?*"),
        TB(["Horário fixo", "Pergunta"], [["The train leaves at 8:15.", "When does the train leave?"], ["The movie starts at seven thirty.", "What time does the movie start?"]]),
        EX("t3l3-s5"), EX("t3l3-s10"), EX("t3l3-s14"),
        TIP("Pense em quem decide: se é a tabela (o trem, o cinema), present simple; se é você, present continuous ou *going to*."),
    ], practice=["e4", "e5"]),
    G("g-agenda", "Combinando horários: Let me check my calendar", 4, [
        T("Fórmulas para marcar compromissos:\n\n"
          "- *Are you free on…?* = você está livre na…?\n"
          "- *Let me check my calendar.* = deixa eu ver a minha agenda (*let me* = deixa eu);\n"
          "- *Sorry, I can't. I'm…* = desculpa, não posso. Eu vou…\n\n"
          "*Appointment* é o horário marcado com médico ou dentista; *meeting* é reunião."),
        EX("t3l3-s7"), EX("t3l3-s15"),
        CULT("No trabalho, nos EUA, quase tudo passa pelo calendário compartilhado: é comum ouvir *Send me a calendar invite* (me mande um convite na agenda)."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com o compromisso marcado.", "I ___ Emma for lunch tomorrow.", ["'m meeting", "meet", "met"], 0,
       "Compromisso na agenda: present continuous, *I'm meeting*."),
    FB("e2", "grammar", "Complete com o present continuous de *pick up*.", "I [[1]] up my mother at the airport on Friday.",
       [["'m picking", "am picking"]], "*I'm picking up*."),
    MC("e3", "grammar", "Complete a pergunta.", "___ you working on Saturday?", ["Are", "Do", "Is"], 0, "Present continuous: *Are you working…?*"),
    MC("e4", "grammar", "Complete com o horário fixo.", "The train ___ at 8:15.", ["leaves", "is leaving", "leave"], 0,
       "Horário de tabela: present simple, *leaves*."),
    MC("e5", "grammar", "Complete a pergunta.", "When ___ the meeting start?", ["does", "is", "do"], 0, "*When does the meeting start?*"),
    MC("e6", "vocabulary", "Qual palavra completa?", "Bia has a dentist ___ on Monday.", ["appointment", "meeting", "project"], 0,
       "Com dentista ou médico: *appointment*."),
    MC("e7", "vocabulary", "O que significa *the day after tomorrow*?", "What are you doing the day after tomorrow?",
       ["depois de amanhã", "amanhã de manhã", "anteontem"], 0),
    MC("e8", "vocabulary", "O que significa *pick up* aqui?", "I'm picking up my mother at the airport on Friday.",
       ["buscar", "esperar", "visitar"], 0, "*Pick up* + pessoa = buscar."),
    ORD("e9", "Monte a frase: \"Deixa eu ver a minha agenda.\"", sentence="t3l3-s7", distractors=["see"]),
    LS("e10", "Qual frase você ouviu?", "t3l3-s9", "choose_text",
       ["Tom isn't coming to the office tomorrow.", "Tom didn't come to the office yesterday.", "Tom is coming to the office tomorrow."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l3-s8", "choose_translation",
       ["A minha agenda está muito cheia esta semana.", "O meu calendário está na mesa.", "A minha semana foi muito tranquila."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l3-s2", "dictation", accept=["I'm meeting Emma for lunch tomorrow.", "I am meeting Emma for lunch tomorrow."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t3-l3", TOPIC, "Já está marcado",
    "Present continuous para compromissos marcados, present simple para horários fixos, fórmulas para combinar horários e o phrasal verb pick up.",
    ["Falar de compromissos com o present continuous", "Falar de horários de trem, filme e reunião com o present simple",
     "Combinar um horário com alguém", "Buscar alguém com pick up"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
