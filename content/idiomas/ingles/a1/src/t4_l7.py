from alpha import *

TOPIC = "basico-t4"

SENTENCES = [
    S("t4l7-s1", "First, I have breakfast. Then I go to work.", "Primeiro, eu tomo café da manhã. Depois, vou para o trabalho.", highlight=["First", "Then"]),
    S("t4l7-s2", "We arrive at the airport at ten.", "Nós chegamos ao aeroporto às dez.", highlight=["arrive at"]),
    S("t4l7-s3", "The plane is late.", "O avião está atrasado."),
    S("t4l7-s4", "I'm tired and hungry!", "Estou cansado e com fome!"),
    S("t4l7-s5", "Are you hungry? Yes, I am.", "Você está com fome? Estou, sim."),
    S("t4l7-s6", "We arrive in Chicago on Sunday night.", "Nós chegamos a Chicago no domingo à noite.", highlight=["arrive in"]),
    S("t4l7-s7", "The airport is far from the city.", "O aeroporto é longe da cidade."),
    S("t4l7-s8", "I take a shower, and then I go to bed.", "Eu tomo banho e depois vou dormir."),
]

SITUATIONS = [
    SIT("t4l7-d1", "O Rafa chega a Chicago",
        "Domingo, 22h30, no aeroporto O'Hare. A Bia espera o Rafa, que vai ficar no sofá dela nos primeiros dias.",
        [
            L("t4l7-d1-1", "bia", "Rafa! Welcome to Chicago!", "Rafa! Bem-vindo a Chicago!"),
            L("t4l7-d1-2", "rafa", "Bia! Hi! Thank you!", "Bia! Oi! Obrigado!"),
            L("t4l7-d1-3", "rafa", "Bia, what time is it?", "Bia, que horas são?",
              note="O Rafa quase disse *What hours are they?*. Em inglês, a hora é uma só: *What time is it?*"),
            L("t4l7-d1-4", "bia", "It's ten thirty p.m. Are you tired?", "São dez e meia da noite. Você está cansado?"),
            L("t4l7-d1-5", "rafa", "Yes, I am. And I'm hungry!", "Estou, sim. E estou com fome!"),
            L("t4l7-d1-6", "bia", "There's a café here at the airport.", "Tem um café aqui no aeroporto."),
            L("t4l7-d1-7", "rafa", "OK! And then?", "Beleza! E depois?"),
            L("t4l7-d1-8", "bia", "Then we go to my apartment by train. It's twelve stops.", "Depois vamos para o meu apartamento de trem. São doze paradas."),
            L("t4l7-d1-9", "rafa", "Twelve stops! Is it far?", "Doze paradas! É longe?"),
            L("t4l7-d1-10", "bia", "Yes. The airport is far from the city.", "É. O aeroporto é longe da cidade."),
            L("t4l7-d1-11", "rafa", "What time do you get up tomorrow?", "A que horas você se levanta amanhã?"),
            L("t4l7-d1-12", "bia", "I get up at quarter to seven. Tomorrow is Monday!", "Eu me levanto quinze para as sete. Amanhã é segunda!"),
            L("t4l7-d1-13", "rafa", "And Wednesday is my first day at my new job.", "E quarta é o meu primeiro dia no emprego novo."),
        ], 3),
    SIT("t4l7-d2", "Um dia na vida da Bia",
        "Texto narrado: o diário da Bia sobre uma semana normal, agora com o Rafa em casa.",
        [
            L("t4l7-d2-1", "bia", "On Monday, I wake up at six thirty.", "Na segunda, eu acordo às seis e meia."),
            L("t4l7-d2-2", "bia", "I get up at quarter to seven, and I take a shower.", "Eu me levanto quinze para as sete e tomo banho."),
            L("t4l7-d2-3", "bia", "Then I have breakfast with Rafa.", "Depois tomo café da manhã com o Rafa."),
            L("t4l7-d2-4", "bia", "I go to work by bus, and I start work at nine.", "Vou para o trabalho de ônibus e começo a trabalhar às nove."),
            L("t4l7-d2-5", "bia", "I finish work at five thirty, and I come back home at six.", "Termino o trabalho às cinco e meia e volto para casa às seis."),
            L("t4l7-d2-6", "bia", "In the evening, we watch TV.", "À noite, nós assistimos TV."),
            L("t4l7-d2-7", "bia", "On Friday night, we go out with Emma and Sam.", "Na sexta à noite, saímos com a Emma e o Sam."),
            L("t4l7-d2-8", "bia", "I go to bed at eleven. I'm tired!", "Eu vou dormir às onze. Estou cansada!"),
        ], 3),
]

VOCAB = [
    V("v-then", "then", "depois, em seguida; então", "advérbio", "ðen", "t4l7-s1",
      note="Para a sequência: *First…, then…* /ð/ no começo, como em *this*."),
    V("v-airport", "airport", "aeroporto", "substantivo", "ˈerpɔːrt", "t4l7-s2", note="*Air* (ar) + *port* (porto): \"ÉR-port\"."),
    V("v-arrive", "arrive", "chegar", "verbo", "əˈraɪv", "t4l7-s2",
      note="*Arrive **at*** um lugar pequeno (aeroporto, estação); *arrive **in*** cidade ou país. ✗ *arrive to Chicago*."),
    V("v-plane", "plane", "avião", "substantivo", "pleɪn", "t4l7-s3", note="Forma curta de *airplane*."),
    V("v-tired", "tired", "cansado, cansada", "adjetivo", "ˈtaɪɚd", "t4l7-s4", note="Com *to be*: *I'm tired.* Uma sílaba e meia: \"TÁI-ərd\"."),
    V("v-hungry", "hungry", "com fome", "adjetivo", "ˈhʌŋɡri", "t4l7-s5",
      note="Com *to be*, não com *have*: ✗ *I have hunger* → ✓ *I'm hungry.*"),
]

GRAMMAR = [
    G("g-sequencia", "Contar a sequência: first, then", 4, [
        T("Para contar uma rotina em ordem, abra com **first** (primeiro) e continue com **then** (depois). Não precisa de vírgula depois de *then*."),
        EX("t4l7-s1"), EX("t4l7-s8"),
        PAT("Sequência", "First,", "<ação 1>.", "Then", "<ação 2>."),
    ], practice=["e1", "e2"]),
    G("g-revisao-t4", "Revisão do Tópico 4: tempo e rotina", 5, [
        T("Tudo do Tópico 4 num dia: **horas** (*at six thirty*, *quarter to seven*), **present simple** (*I get up*, *we watch TV*), **dias** com *on*, **meses** com *in*, **datas** com *on* e os phrasal verbs **wake up**, **get up**, **go out** e **come back**."),
        EX("t4l7-s2"), EX("t4l7-s6"), EX("t4l7-s4"),
        WARN("Fome e cansaço usam **to be**: ✗ *I have hunger* / ✗ *I have tired* → ✓ *I'm hungry* / ✓ *I'm tired*. E *arrive* leva *at* ou *in*, nunca *to*."),
        CULT("O aeroporto O'Hare (ORD) fica a cerca de 45 minutos do centro de Chicago pela linha azul do *L*, o trem urbano que você conheceu no Tópico 3."),
    ], practice=["e3", "e4", "e5"]),
]

PASSAGE = ("On Monday, I wake up at six thirty. I get up at quarter to seven, and I take a shower. Then I have breakfast with Rafa. "
           "I go to work by bus, and I start work at nine. I finish work at five thirty, and I come back home at six. "
           "On Friday night, we go out with Emma and Sam.")

EXERCISES = [
    FB("e1", "grammar", "Complete: \"Primeiro, eu tomo café da manhã. Depois, vou para o trabalho.\"",
       "First, I have breakfast. [[1]] I go to work.", [["Then"]]),
    ORD("e2", "Monte a frase: \"Eu tomo banho e depois vou dormir.\"", sentence="t4l7-s8"),
    MC("e3", "grammar", "Como dizer \"Estou com fome\"?", "Escolha a frase.", ["I'm hungry.", "I have hunger.", "I'm hunger."], 0),
    MC("e4", "grammar", "Complete a frase.", "We arrive ___ Chicago on Sunday night.", ["in", "to", "at"], 0, "Cidade → *arrive **in***."),
    MC("e5", "grammar", "Complete a frase.", "We arrive ___ the airport at ten.", ["at", "to", "in"], 0, "Lugar pequeno (aeroporto, estação) → *arrive **at***."),
    MC("e6", "reading", "Leia o texto e responda.", "A que horas a Bia volta para casa?",
       ["At six.", "At nine.", "At quarter to seven."], 0, passage=PASSAGE),
    MC("e7", "reading", "Leia o texto e responda.", "Como a Bia vai para o trabalho?",
       ["by bus.", "by train.", "by car."], 0, passage=PASSAGE),
    MC("e8", "reading", "Leia o texto e responda.", "Quando eles saem para se divertir?",
       ["on Friday night.", "on Monday.", "on Sunday morning."], 0, passage=PASSAGE),
    LS("e9", "Qual frase você ouviu?", "t4l7-d1-8", "choose_text",
       ["Then we go to my apartment by train. It's twelve stops.", "Then we go to my apartment by bus. It's twelve stops.",
        "Then we go to my apartment by train. It's two stops."], 0),
    LS("e10", "O que significa a frase que você ouviu?", "t4l7-s3", "choose_translation",
       ["O avião está atrasado.", "O avião está cheio.", "O trem está atrasado."], 0),
    MC("e11", "vocabulary", "O que significa *tired*?", "I'm tired!", ["cansado", "com fome", "atrasado"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l7-s4", "dictation", accept=["I'm tired and hungry!", "I am tired and hungry!"], use=P),
]

LESSON = lesson(
    "basico-t4-l7", TOPIC, "Integração: um dia na vida da Bia",
    "A chegada do Rafa a Chicago e o diário de uma semana da Bia: horas, rotina, dias e phrasal verbs do Tópico 4.",
    ["Contar uma rotina em sequência com first e then", "Usar arrive at / arrive in", "Dizer fome e cansaço com to be (I'm hungry, I'm tired)",
     "Entender um texto sobre a rotina de uma semana"],
    25, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
