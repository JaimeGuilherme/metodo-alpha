from alpha import *

TOPIC = "pre-intermediario-t9"
# frases de aeroporto e hotel · check in, check out, fill in
LEX = []

SENTENCES = [
    S("t9l3-s1", "We'd like to check in, please.", "Gostaríamos de fazer o check-in, por favor.", highlight=["check in"]),
    S("t9l3-s2", "What time do we have to check out?", "A que horas temos que fazer o check-out?", highlight=["check out"]),
    S("t9l3-s3", "Please fill in this form.", "Por favor, preencha esta ficha.", highlight=["fill in"]),
    S("t9l3-s4", "Do you have a reservation?", "O senhor tem reserva?"),
    S("t9l3-s5", "How long are you staying?", "Quanto tempo vocês vão ficar?", highlight=["are you staying"]),
    S("t9l3-s6", "Our gate is 12.", "O nosso portão é o 12.", tts="Our gate is twelve."),
    S("t9l3-s7", "Do you have your boarding pass?", "Você está com o seu cartão de embarque?"),
    S("t9l3-s8", "I only have a little luggage.", "Eu só tenho pouca bagagem.", highlight=["a little luggage"]),
    S("t9l3-s9", "There are a lot of passengers today.", "Tem muitos passageiros hoje."),
    S("t9l3-s10", "You have the window seat.", "Você ficou com a poltrona da janela."),
    S("t9l3-s11", "The reception is always open.", "A recepção está sempre aberta."),
    S("t9l3-s12", "We'd like a double room, please.", "Gostaríamos de um quarto de casal, por favor."),
    S("t9l3-s13", "I'd like a single room for three nights.", "Eu queria um quarto de solteiro por três noites."),
]

SITUATIONS = [
    SIT("t9l3-d1", "Treinando o check-in",
        "Terça-feira, 23 de novembro. O Sam agora trabalha meio período como recepcionista num hotel do centro. No café, ele faz o papel de recepcionista para o Rafa treinar antes da viagem.",
        [
            L("t9l3-d1-1", "sam", "Good evening. Do you have a reservation?", "Boa noite. O senhor tem reserva?"),
            L("t9l3-d1-2", "rafa", "Yes. We'd like to check in, please.", "Sim. Gostaríamos de fazer o check-in, por favor.",
              note="O Rafa quase disse *I'd like to do the check-in* (✗). Em inglês, *check in* é **verbo**: *We'd like to check in.* O substantivo *check-in* (com hífen) é o balcão ou o horário."),
            L("t9l3-d1-3", "sam", "What's your name, please?", "Qual é o seu nome, por favor?"),
            L("t9l3-d1-4", "rafa", "Rafael Costa. We have two single rooms.", "Rafael Costa. Temos dois quartos de solteiro."),
            L("t9l3-d1-5", "sam", "How long are you staying?", "Quanto tempo vocês vão ficar?"),
            L("t9l3-d1-6", "rafa", "Three nights.", "Três noites."),
            L("t9l3-d1-7", "sam", "OK. Please fill in this form.", "Certo. Por favor, preencha esta ficha."),
            L("t9l3-d1-8", "rafa", "Sure. What time do we have to check out?", "Claro. A que horas temos que fazer o check-out?"),
            L("t9l3-d1-9", "sam", "At eleven. Do you have any luggage?", "Às onze. O senhor tem bagagem?"),
            L("t9l3-d1-10", "rafa", "Just a little luggage. One bag and a backpack.", "Só um pouco de bagagem. Uma mala e uma mochila.",
              note="*Luggage* é incontável: ✗ *luggages*. Para contar, use *bag*: *one bag, two bags*."),
            L("t9l3-d1-11", "sam", "Perfect! You speak hotel English very well now.", "Perfeito! Você fala o inglês de hotel muito bem agora."),
        ], 3),
    SIT("t9l3-d2", "Em O'Hare",
        "Quinta-feira, 25 de novembro, Dia de Ação de Graças. A Bia e o Rafa estão no aeroporto O'Hare para o voo das nove para Nova York.",
        [
            L("t9l3-d2-1", "bia", "Do you have your boarding pass?", "Você está com o seu cartão de embarque?"),
            L("t9l3-d2-2", "rafa", "Yes, it's on my phone. Our gate is 12.", "Sim, está no meu celular. O nosso portão é o 12.", tts="Yes, it's on my phone. Our gate is twelve."),
            L("t9l3-d2-3", "bia", "And our seats?", "E as nossas poltronas?"),
            L("t9l3-d2-4", "rafa", "Our seats are together. You have the window seat.", "As nossas poltronas são juntas. Você ficou com a da janela."),
            L("t9l3-d2-5", "bia", "Thanks! Wow, there are a lot of passengers today.", "Valeu! Nossa, tem muitos passageiros hoje."),
            L("t9l3-d2-6", "rafa", "It's Thanksgiving. Everybody is going home.", "É Dia de Ação de Graças. Todo mundo está indo para casa."),
            L("t9l3-d2-7", "bia", "And we're going to New York! Come on, the plane leaves at nine.", "E a gente está indo para Nova York! Vamos, o avião sai às nove."),
        ], 2),
]

VOCAB = [
    V("v2-check-in", "check in", "fazer o check-in", "phrasal verb", "ˌtʃek ˈɪn", "t9l3-s1",
      note="Item 42 da trilha. No hotel e no aeroporto. O substantivo é *check-in* (com hífen): *the check-in desk*.", tags=["phrasal-verb"]),
    V("v2-check-out", "check out", "fazer o check-out (sair do hotel)", "phrasal verb", "ˌtʃek ˈaʊt", "t9l3-s2",
      note="Item 43 da trilha. Na fala, *check it out* = dá uma olhada (outro sentido).", tags=["phrasal-verb"]),
    V("v2-fill-in", "fill in", "preencher (ficha, formulário)", "phrasal verb", "ˌfɪl ˈɪn", "t9l3-s3",
      note="Item 44 da trilha. No americano, também *fill out*: *fill out this form*.", tags=["phrasal-verb"]),
    V("v2-gate", "gate", "portão (de embarque)", "substantivo", "ɡeɪt", "t9l3-s6", note="*Gate 12* = portão 12. Também o portão de uma casa."),
    V("v2-boarding-pass", "boarding pass", "cartão de embarque", "substantivo", "ˈbɔːrdɪŋ pæs", "t9l3-s7", note="De *board* (embarcar). Hoje, quase sempre no celular."),
    V("v2-luggage", "luggage", "bagagem", "substantivo", "ˈlʌɡɪdʒ", "t9l3-s8", note="Incontável: *a little luggage*, *a lot of luggage*. ✗ *luggages*. Mala: *a bag* ou *a suitcase*."),
    V("v2-passenger", "passenger", "passageiro", "substantivo", "ˈpæsəndʒər", "t9l3-s9", note="\"PÉ-sen-djer\"."),
    V("v2-seat", "seat", "assento, poltrona", "substantivo", "siːt", "t9l3-s10", note="*Window seat* (janela) × *aisle seat* (corredor)."),
    V("v2-reception", "reception", "recepção", "substantivo", "rɪˈsepʃən", "t9l3-s11", note="No hotel, também *the front desk*."),
    V("v2-single-room", "single room", "quarto de solteiro", "substantivo", "ˌsɪŋɡəl ˈruːm", "t9l3-s13", note="Para uma pessoa."),
    V("v2-double-room", "double room", "quarto de casal", "substantivo", "ˌdʌbəl ˈruːm", "t9l3-s12", note="Com uma cama de casal. Com duas camas: *a twin room*."),
]

GRAMMAR = [
    G("g-hotel", "No hotel: frases de check-in", 6, [
        T("Frases que o recepcionista diz e o que você responde:"),
        TB(["Recepcionista", "Você"],
           [["Do you have a reservation?", "Yes. We'd like to check in, please."], ["How long are you staying?", "Three nights."],
            ["Please fill in this form.", "Sure."], ["Do you have any luggage?", "Just one bag."], ["Check-out is at eleven.", "What time do we have to check out?"]]),
        EX("t9l3-s1"), EX("t9l3-s2"), EX("t9l3-s3"), EX("t9l3-s5"),
        WARN("✗ *I'd like to do the check-in.* → ✓ *I'd like to check in.*\n\nO verbo é *check in* (sem hífen); o substantivo é *check-in*."),
        TIP("*How long are you staying?* usa o present continuous para um plano já combinado (T3)."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-aeroporto", "No aeroporto: gate, boarding pass, luggage", 5, [
        T("No aeroporto, você vai precisar do **boarding pass** (cartão de embarque), do número do **gate** (portão) e do **seat** (poltrona).\n\n"
          "**Luggage** (bagagem) é incontável: *a little luggage*, *a lot of luggage*, *How much luggage?*"),
        EX("t9l3-s6"), EX("t9l3-s7"), EX("t9l3-s8"), EX("t9l3-s10"),
        WARN("✗ *I have two luggages.* → ✓ *I have two bags.*"),
        CULT("Nos EUA, a fila de segurança do aeroporto é da **TSA**: tire o notebook da mochila e líquidos só em frascos pequenos. No hotel, é costume deixar alguns dólares de gorjeta para quem leva a bagagem e para a limpeza do quarto."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Na recepção do hotel, você diz:", "Escolha a frase certa.",
       ["We'd like to check in, please.", "We'd like to do the check-in, please.", "We'd like make check-in, please."], 0, "*Check in* é verbo."),
    FB("e2", "grammar", "Complete.", "Please fill [[1]] this form.", [["in"]], "*Fill in* = preencher."),
    MC("e3", "grammar", "Complete.", "What time do we have to check ___?", ["out", "off", "away"], 0, "Sair do hotel: *check out*."),
    MC("e4", "grammar", "Responda ao recepcionista.", "How long are you staying?", ["Three nights.", "Since three nights.", "Three nights ago."], 0,
       "Resposta curta: *Three nights.*"),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I only have a little luggage.", "I only have a few luggages.", "I only have two luggages."], 0,
       "*Luggage* é incontável."),
    MC("e6", "vocabulary", "O que é *a boarding pass*?", "Do you have your boarding pass?", ["cartão de embarque", "passaporte", "passagem de ônibus"], 0,
       "*Boarding pass* = cartão de embarque."),
    MC("e7", "vocabulary", "O que é *the gate*?", "Our gate is 12.", ["o portão de embarque", "o portão de casa", "a poltrona"], 0, "No aeroporto, *gate* = portão."),
    MC("e8", "vocabulary", "O que é *a double room*?", "We'd like a double room, please.", ["quarto de casal", "quarto duplo de solteiro", "dois quartos"], 0,
       "*Double room* = cama de casal."),
    MC("e9", "vocabulary", "Quem são *passengers*?", "There are a lot of passengers today.", ["passageiros", "pilotos", "turistas"], 0, "*Passenger* = passageiro."),
    ORD("e10", "Monte a frase: \"Por favor, preencha esta ficha.\"", sentence="t9l3-s3", distractors=["on"]),
    LS("e11", "Qual frase você ouviu?", "t9l3-s2", "choose_text",
       ["What time do we have to check out?", "What time do we have to check in?", "What time do you have to check out?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l3-s1", "dictation", accept=["We'd like to check in, please."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t9-l3", TOPIC, "No aeroporto e no hotel",
    "Frases de aeroporto e de hotel, a ficha do check-in e os phrasal verbs check in, check out e fill in.",
    ["Fazer o check-in no hotel", "Entender as perguntas do recepcionista",
     "Usar o vocabulário do aeroporto", "Usar check in, check out e fill in"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
