from alpha import *

TOPIC = "intermediario-t13"
LEX = []

SENTENCES = [
    S("t13l1-s1", "We'll set off early on Saturday morning.", "Vamos sair bem cedo no sábado de manhã.", highlight=["set off"]),
    S("t13l1-s2", "Could you tell me when the flight leaves?", "Você poderia me dizer quando o voo sai?", highlight=["when the flight leaves"]),
    S("t13l1-s3", "Do you know if there's a nonstop flight?", "Você sabe se tem voo direto?", highlight=["if there's a nonstop flight"]),
    S("t13l1-s4", "I'd like to know how much the bags cost.", "Eu gostaria de saber quanto custam as malas.", highlight=["how much the bags cost"]),
    S("t13l1-s5", "The nonstop flight is much more expensive than the flight with a layover.", "O voo direto é muito mais caro que o voo com escala.", highlight=["much more expensive than"]),
    S("t13l1-s6", "The flight with a layover isn't as fast as the nonstop one.", "O voo com escala não é tão rápido quanto o direto.", highlight=["isn't as fast as"]),
    S("t13l1-s7", "This is the cheapest option.", "Esta é a opção mais barata.", highlight=["the cheapest"]),
    S("t13l1-s8", "Which airline is better?", "Qual companhia aérea é melhor?"),
    S("t13l1-s9", "There's a two-hour layover in Dallas.", "Tem uma escala de duas horas em Dallas.", tts="There's a two hour layover in Dallas."),
    S("t13l1-s10", "I prefer a nonstop flight.", "Prefiro voo direto."),
    S("t13l1-s11", "I'd like an aisle seat, please.", "Eu queria um assento no corredor, por favor."),
    S("t13l1-s12", "The departure is at six in the morning.", "A partida é às seis da manhã.", tts="The departure is at six in the morning."),
    S("t13l1-s13", "Our arrival time is eleven o'clock.", "O nosso horário de chegada é onze horas.", tts="Our arrival time is eleven o'clock."),
    S("t13l1-s14", "Which terminal do we leave from?", "De qual terminal a gente sai?"),
    S("t13l1-s15", "A round-trip ticket is cheaper.", "Uma passagem de ida e volta é mais barata."),
    S("t13l1-s16", "I sent you the itinerary by email.", "Te mandei o roteiro por e-mail."),
]

SITUATIONS = [
    SIT("t13l1-d1", "Qual voo?",
        "Terça-feira, 24 de outubro. O Sam convidou a Bia e o Rafa para passar o Día de Muertos com a família dele em Guadalajara. A Carmen, mãe do Sam, vai também. Eles comparam voos no restaurante da família.",
        [
            L("t13l1-d1-1", "sam", "OK, there are two options. The nonstop flight is much more expensive than the flight with a layover.", "Bom, tem duas opções. O voo direto é muito mais caro que o voo com escala."),
            L("t13l1-d1-2", "rafa", "Where's the layover?", "Onde é a escala?"),
            L("t13l1-d1-3", "sam", "In Dallas, for two hours. It isn't as fast as the nonstop one, but it's the cheapest option.", "Em Dallas, por duas horas. Não é tão rápido quanto o direto, mas é a opção mais barata.", tts="In Dallas, for two hours. It isn't as fast as the nonstop one, but it's the cheapest option."),
            L("t13l1-d1-4", "carmen", "I prefer a nonstop flight. My back hurts after a long day at the airport.", "Eu prefiro voo direto. As minhas costas doem depois de um dia longo no aeroporto."),
            L("t13l1-d1-5", "bia", "Do you know if the bags are included?", "Você sabe se as malas estão incluídas?"),
            L("t13l1-d1-6", "sam", "Not on the cheap one. With bags, the price is almost the same.", "No barato, não. Com as malas, o preço fica quase igual."),
            L("t13l1-d1-7", "carmen", "Then it's easy. Nonstop, and we set off early on Saturday morning.", "Então é fácil. Direto, e a gente sai bem cedo no sábado de manhã."),
            L("t13l1-d1-8", "rafa", "Mrs. Rivera, you're a better travel planner than Sam!", "Dona Carmen, a senhora planeja viagem melhor que o Sam!"),
        ], 3),
    SIT("t13l1-d2", "Ligando para a companhia aérea",
        "Quarta-feira, 25 de outubro. A Bia liga para a companhia aérea para tirar dúvidas.",
        [
            L("t13l1-d2-1", "bia", "Hi. I have a booking for Guadalajara on Saturday. Could you tell me when the flight leaves?", "Oi. Tenho uma reserva para Guadalajara no sábado. Você poderia me dizer quando o voo sai?"),
            L("t13l1-d2-2", "carmen", "Bia, put it on speaker, please!", "Bia, põe no viva-voz, por favor!"),
            L("t13l1-d2-3", "bia", "OK. They say the departure is at six in the morning, and our arrival time is eleven o'clock.", "Tá. Eles dizem que a partida é às seis da manhã, e o horário de chegada é onze horas.", tts="OK. They say the departure is at six in the morning, and our arrival time is eleven o'clock."),
            L("t13l1-d2-4", "carmen", "Ask them which terminal we leave from.", "Pergunta de qual terminal a gente sai."),
            L("t13l1-d2-5", "bia", "Terminal five. And I'd like an aisle seat, please. Yes, thank you!", "Terminal cinco. E eu queria um assento no corredor, por favor. Isso, obrigada!"),
            L("t13l1-d2-6", "carmen", "Good. I'll send everybody the itinerary by email tonight.", "Ótimo. Mando o roteiro para todo mundo por e-mail hoje à noite."),
            L("t13l1-d2-7", "bia", "And remember to bring your passports. I'll set an alarm for four!", "E lembrem de levar os passaportes. Vou pôr o despertador para as quatro!", tts="And remember to bring your passports. I'll set an alarm for four!"),
        ], 3),
]

VOCAB = [
    V("v3-set-off", "set off", "partir, sair (de viagem)", "phrasal verb", "ˌset ˈɔːf", "t13l1-s1",
      note="*Set off early* = sair cedo. Passado: *set off*.", tags=["phrasal-verb"]),
    V("v3-nonstop", "nonstop", "direto, sem escala", "adjetivo", "ˌnɑːnˈstɑːp", "t13l1-s10"),
    V("v3-airline", "airline", "companhia aérea", "substantivo", "ˈerlaɪn", "t13l1-s8"),
    V("v3-layover", "layover", "escala, conexão", "substantivo", "ˈleɪoʊvɚ", "t13l1-s9"),
    V("v3-aisle", "aisle", "corredor (de avião, de loja)", "substantivo", "aɪl", "t13l1-s11", note="O *s* é mudo: \"ÁIL\". *Window seat* = janela."),
    V("v3-departure", "departure", "partida, saída", "substantivo", "dɪˈpɑːrtʃɚ", "t13l1-s12"),
    V("v3-arrival", "arrival", "chegada", "substantivo", "əˈraɪvəl", "t13l1-s13"),
    V("v3-terminal", "terminal", "terminal", "substantivo", "ˈtɝːmɪnəl", "t13l1-s14"),
    V("v3-round-trip", "round-trip", "de ida e volta", "adjetivo", "ˌraʊnd ˈtrɪp", "t13l1-s15", note="Só ida: *one-way*."),
    V("v3-itinerary", "itinerary", "roteiro, itinerário", "substantivo", "aɪˈtɪnəreri", "t13l1-s16"),
    V("v3-booking", "booking", "reserva", "substantivo", "ˈbʊkɪŋ", "t13l1-d2-1", note="Verbo: *book a flight*."),
]

GRAMMAR = [
    G("g-indiretas-comparar", "Perguntas indiretas e comparar opções", 10, [
        T("**Perguntas indiretas** (revisão do T3) são mais educadas. Depois de *Could you tell me… / Do you know… / I'd like to know…*, a ordem volta a ser de **afirmativa** (sujeito + verbo), sem *do/does/did*. Para sim/não, use **if**."),
        TB(["Direta", "Indireta"],
           [["When does the flight leave?", "Could you tell me when the flight leaves?"], ["Is there a nonstop flight?", "Do you know if there's a nonstop flight?"],
            ["How much do the bags cost?", "I'd like to know how much the bags cost."]]),
        EX("t13l1-s2"), EX("t13l1-s3"), EX("t13l1-s4"),
        T("Para **comparar opções**: *much more expensive than* (muito mais), *not as fast as* (não tão… quanto), *the cheapest* (o mais barato)."),
        EX("t13l1-s5"), EX("t13l1-s6"), EX("t13l1-s7"),
        WARN("✗ *Could you tell me when does the flight leave?* → ✓ *Could you tell me when the flight leaves?*\n\n✗ *Do you know is there a nonstop flight?* → ✓ *Do you know if there's a nonstop flight?*\n\n"
             "✗ *more cheaper* → ✓ *cheaper*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-reservas", "Reservas e set off", 4, [
        T("*Set off* = sair de viagem. Na reserva: *departure* (partida), *arrival* (chegada), *layover* (escala), *aisle seat* (corredor)."),
        EX("t13l1-s1"), EX("t13l1-s9"), EX("t13l1-s11"), EX("t13l1-s15"),
        CULT("O Día de Muertos (1º e 2 de novembro) é um dos feriados mais importantes do México. Muitas famílias mexicanas que moram nos EUA viajam para casa nessa época, então as passagens ficam caras: é bom reservar cedo."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual pergunta indireta está correta?", "Escolha a opção certa.",
       ["Could you tell me when the flight leaves?", "Could you tell me when does the flight leave?", "Could you tell me when leaves the flight?"], 0, "Indireta: ordem de afirmativa."),
    MC("e2", "grammar", "Complete a frase.", "Do you know ___ there's a nonstop flight?", ["if", "is", "does"], 0, "Sim/não: *if*."),
    MC("e3", "grammar", "Complete a frase.", "The flight with a layover isn't as fast ___ the nonstop one.", ["as", "than", "like"], 0, "*not as… as*."),
    FB("e4", "grammar", "Complete: \"Esta é a opção mais barata.\"", "This is the [[1]] option.", [["cheapest"]], "Superlativo: *the cheapest*."),
    MC("e5", "grammar", "Complete a frase.", "I'd like to know how much the bags ___.", ["cost", "do cost", "does cost"], 0, "Indireta: sem *do*."),
    MC("e6", "vocabulary", "O que significa *set off*?", "We'll set off early on Saturday morning.", ["sair de viagem", "desligar", "chegar"], 0, "*Set off* = partir."),
    MC("e7", "vocabulary", "O que é *a layover*?", "There's a two-hour layover in Dallas.", ["uma escala", "um atraso", "uma reserva"], 0, "*Layover* = escala."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "I'd like an ___ seat, please.", ["aisle", "arrival", "airline"], 0, "*Aisle seat* = corredor."),
    ORD("e9", "Monte a frase: \"Vamos sair bem cedo no sábado de manhã.\"", sentence="t13l1-s1", distractors=["up"]),
    LS("e10", "Qual frase você ouviu?", "t13l1-s3", "choose_text",
       ["Do you know if there's a nonstop flight?", "Do you know when the nonstop flight leaves?", "Is there a nonstop flight?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t13l1-s15", "choose_translation",
       ["Uma passagem de ida e volta é mais barata.", "Uma passagem só de ida é mais barata.", "As passagens estão caras."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t13l1-s8", "dictation", accept=["Which airline is better?"], use=P),
]

LESSON = lesson(
    "intermediario-t13-l1", TOPIC, "Planejando a viagem",
    "Perguntas indiretas (revisão) e comparação de opções para escolher voos, o vocabulário de reservas e aeroporto e o phrasal verb set off.",
    ["Fazer perguntas indiretas educadas", "Comparar opções com than, as… as e o superlativo",
     "Fazer uma reserva de voo", "Usar set off"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
