from alpha import *

TOPIC = "pre-intermediario-t3"
LEX = []

PLAN = [
    ("t3l6-d2-1", "This year, Rafa and I are going to visit New York.", "Este ano, eu e o Rafa vamos conhecer Nova York.", None),
    ("t3l6-d2-2", "We're going away for a long weekend in November.", "Vamos viajar num feriado prolongado em novembro.", None),
    ("t3l6-d2-3", "I made a reservation at a small hotel in Brooklyn yesterday.", "Ontem eu fiz uma reserva num hotel pequeno no Brooklyn.", None),
    ("t3l6-d2-4", "We're going to walk on the Brooklyn Bridge at night.", "Nós vamos caminhar na Ponte do Brooklyn à noite.", None),
    ("t3l6-d2-5", "We're going to take a tour of the city with a guide.", "Vamos fazer um passeio pela cidade com um guia.", None),
    ("t3l6-d2-6", "Rafa wants to see a baseball game, but I don't think we'll have time.", "O Rafa quer ver um jogo de beisebol, mas acho que não vamos ter tempo.", None),
    ("t3l6-d2-7", "Sightseeing in New York is expensive, but I'm going to save money.", "Passear em Nova York é caro, mas eu vou economizar.", None),
    ("t3l6-d2-8", "Linda grew up in Brooklyn. She'll probably help us with our plans.", "A Linda cresceu no Brooklyn. Ela provavelmente vai nos ajudar com os planos.", None),
    ("t3l6-d2-9", "I think it will be a wonderful trip!", "Acho que vai ser uma viagem maravilhosa!", None),
]
PASSAGE_PLAN = " ".join(t for _, t, _, _ in PLAN)

SENTENCES = [
    S("t3l6-s1", "We're going away for the weekend.", "Nós vamos viajar no fim de semana.", highlight=["going away"]),
    S("t3l6-s2", "Is there a bus tour of the city?", "Tem um passeio de ônibus pela cidade?", highlight=["tour"]),
    S("t3l6-s3", "Our guide was very funny.", "O nosso guia era muito engraçado."),
    S("t3l6-s4", "We did a lot of sightseeing downtown.", "Nós passeamos muito pelo centro."),
    S("t3l6-s5", "I'll make a reservation online tonight.", "Eu vou fazer uma reserva pela internet hoje à noite.", highlight=["I'll make"]),
    S("t3l6-s6", "There are many bridges in Chicago.", "Tem muitas pontes em Chicago."),
    S("t3l6-s7", "Helena is arriving in Chicago on May 1.", "A Helena chega a Chicago no dia 1º de maio.",
      tts="Helena is arriving in Chicago on May first.", highlight=["is arriving"]),
    S("t3l6-s8", "Rafa is going to cook dinner on Bia's birthday.", "O Rafa vai fazer o jantar no aniversário da Bia.", highlight=["is going to cook"]),
]

SITUATIONS = [
    SIT("t3l6-d1", "Ligação para Belo Horizonte",
        "Domingo, 28 de março. A Helena, mãe da Bia, é professora e está estudando inglês para a viagem de maio. "
        "Na ligação, ela pede para treinar: só inglês!",
        [
            L("t3l6-d1-1", "helena", "Hi, Bia! Let's speak English. I'm studying for my trip!", "Oi, Bia! Vamos falar em inglês. Estou estudando para a viagem!"),
            L("t3l6-d1-2", "bia", "OK! How are you?", "Tá bom! Como você está?"),
            L("t3l6-d1-3", "helena", "I'm fine. I bought my ticket yesterday. I'm arriving on Saturday, May 1.", "Estou bem. Comprei a passagem ontem. Chego no sábado, 1º de maio.",
              tts="I'm fine. I bought my ticket yesterday. I'm arriving on Saturday, May first."),
            L("t3l6-d1-4", "bia", "Great! I'm picking you up at the airport.", "Ótimo! Eu vou te buscar no aeroporto."),
            L("t3l6-d1-5", "helena", "Thank you! What are we going to do in Chicago?", "Obrigada! O que nós vamos fazer em Chicago?"),
            L("t3l6-d1-6", "bia", "We're going to take a bus tour of the city with a guide.", "Vamos fazer um passeio de ônibus pela cidade com um guia."),
            L("t3l6-d1-7", "helena", "Is it expensive?", "É caro?"),
            L("t3l6-d1-8", "bia", "No. I'll make a reservation tonight.", "Não. Vou fazer a reserva hoje à noite."),
            L("t3l6-d1-9", "helena", "And your birthday?", "E o seu aniversário?"),
            L("t3l6-d1-10", "bia", "Rafa is cooking dinner for us on May 5.", "O Rafa vai fazer o jantar para a gente no dia 5 de maio.",
              tts="Rafa is cooking dinner for us on May fifth."),
            L("t3l6-d1-11", "helena", "Wonderful! I'll bring you a present from Brazil.", "Maravilha! Vou te levar um presente do Brasil."),
            L("t3l6-d1-12", "bia", "And on May 8, we're going away to a small town in Michigan.", "E no dia 8 de maio, vamos viajar para uma cidade pequena em Michigan.",
              tts="And on May eighth, we're going away to a small town in Michigan."),
            L("t3l6-d1-13", "helena", "I think it will be a wonderful visit!", "Acho que vai ser uma visita maravilhosa!"),
        ], 3),
    SIT("t3l6-d2", "O plano de Nova York",
        "No mesmo dia, a Bia escreve no diário os planos para o fim do ano. Ouça a leitura.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in PLAN], 2),
    SIT("t3l6-d3", "O Rafa vai conhecer a Helena",
        "Na academia, a Emma tenta marcar um programa com o Rafa.",
        [
            L("t3l6-d3-1", "emma", "Rafa, are you free on May 5?", "Rafa, você está livre no dia 5 de maio?", tts="Rafa, are you free on May fifth?"),
            L("t3l6-d3-2", "rafa", "No, I'm cooking dinner for Bia's mother. It's Bia's birthday!", "Não, vou fazer o jantar para a mãe da Bia. É o aniversário da Bia!",
              note="O Rafa quase disse *I will cook dinner*. Como já está combinado, o natural é o present continuous: *I'm cooking dinner*."),
            L("t3l6-d3-3", "emma", "Nice! Is her mother coming from Brazil?", "Que legal! A mãe dela vem do Brasil?"),
            L("t3l6-d3-4", "rafa", "Yes. She's arriving on May 1. I'm a little nervous!", "Vem. Ela chega no dia 1º de maio. Estou um pouco nervoso!",
              tts="Yes. She's arriving on May first. I'm a little nervous!"),
            L("t3l6-d3-5", "emma", "Don't be nervous. She'll love you!", "Não fique nervoso. Ela vai te adorar!"),
        ], 1),
]

VOCAB = [
    V("v2-go-away", "go away", "viajar, sair (por uns dias); ir embora", "phrasal verb", "ˌɡoʊ əˈweɪ", "t3l6-s1",
      note="Item 27 da trilha. *Go away for the weekend* = viajar no fim de semana. Sozinho e no imperativo, *Go away!* é \"vai embora!\", grosseiro.",
      tags=["phrasal-verb"]),
    V("v2-tour", "tour", "passeio, visita guiada", "substantivo", "tʊr", "t3l6-s2", note="*Take a tour* = fazer um passeio. *A bus tour* = passeio de ônibus."),
    V("v2-guide", "guide", "guia", "substantivo", "ɡaɪd", "t3l6-s3", note="A pessoa (*a tour guide*) ou o livro (*a guidebook*)."),
    V("v2-sightseeing", "sightseeing", "passeio turístico (ver os pontos da cidade)", "substantivo", "ˈsaɪtˌsiːɪŋ", "t3l6-s4",
      note="*Do some sightseeing* / *go sightseeing* = passear pelos pontos turísticos."),
    V("v2-reservation", "reservation", "reserva", "substantivo", "ˌrezərˈveɪʃən", "t3l6-s5",
      note="*Make a reservation* = fazer uma reserva (hotel, restaurante, passeio)."),
    V("v2-bridge", "bridge", "ponte", "substantivo", "brɪdʒ", "t3l6-s6",
      note="Chicago tem dezenas de pontes móveis no rio; em Nova York, a mais famosa é a Brooklyn Bridge."),
]

GRAMMAR = [
    G("g-tres-futuros", "Revisão: going to, present continuous ou will?", 7, [
        T("O Tópico trouxe três jeitos de falar do futuro. A escolha depende de **quando** a decisão foi tomada:\n\n"
          "- **going to**: plano ou intenção já decidida (*We're going to take a boat tour*), ou previsão com evidência;\n"
          "- **present continuous**: compromisso marcado, com data, hora ou passagem (*I'm arriving on May 1*);\n"
          "- **will**: decisão na hora, oferta, promessa (*I'll make a reservation tonight*) ou opinião (*I think it will be wonderful*)."),
        TB(["Situação", "Futuro", "Exemplo"],
           [["plano decidido", "going to", "Rafa is going to cook dinner on Bia's birthday."],
            ["compromisso marcado", "present continuous", "Helena is arriving in Chicago on May 1."],
            ["decisão agora", "will", "I'll make a reservation online tonight."], ["opinião", "will", "I think it will be a wonderful trip!"]]),
        EX("t3l6-s8"), EX("t3l6-s7"), EX("t3l6-s5"),
        WARN("✗ *I will visit my mom next week.* (quando já está marcado) → ✓ *I'm visiting my mom next week.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-viagem", "Planejando a viagem: go away, tour, reservation", 4, [
        T("Combinações úteis para planos de viagem:\n\n"
          "- **go away** (for the weekend) = viajar por uns dias;\n"
          "- **take a tour** / **a bus tour** = fazer um passeio;\n"
          "- **make a reservation** = fazer uma reserva;\n"
          "- **do some sightseeing** = passear pelos pontos turísticos."),
        EX("t3l6-s1"), EX("t3l6-s2"), EX("t3l6-s4"),
        CULT("Chicago é famosa pela arquitetura: os passeios guiados pelos prédios do centro (de ônibus, a pé ou de barco pelo rio) são o programa mais indicado para quem visita a cidade, e as reservas costumam esgotar nos fins de semana da primavera."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Compromisso com passagem comprada: complete.", "Helena ___ in Chicago on May 1.", ["is arriving", "will arrive", "arrives to"], 0,
       "Já está marcado: present continuous."),
    MC("e2", "grammar", "Decisão na hora: complete.", "Is it expensive? No. ___ a reservation tonight.", ["I'll make", "I made", "I making"], 0,
       "Decidiu agora: *I'll make*."),
    MC("e3", "grammar", "Plano decidido: complete.", "Rafa ___ cook dinner on Bia's birthday.", ["is going to", "goes to", "will to"], 0,
       "Plano: *is going to cook*."),
    MC("e4", "grammar", "Opinião sobre o futuro: complete.", "I think it ___ a wonderful trip!", ["will be", "is being", "be"], 0, "Opinião: *will be*."),
    MC("e5", "vocabulary", "O que significa *go away* aqui?", "We're going away for the weekend.",
       ["viajar por uns dias", "ir embora para sempre", "voltar para casa"], 0, "*Go away for the weekend* = viajar no fim de semana."),
    MC("e6", "vocabulary", "Complete.", "I'll make a ___ online tonight.", ["reservation", "tour", "guide"], 0, "*Make a reservation* = fazer uma reserva."),
    MC("e7", "reading", "Leia o plano da Bia e responda.", "When are Bia and Rafa going to New York?",
       ["In November.", "In May.", "Next weekend."], 0, passage=PASSAGE_PLAN, expl="*We're going away for a long weekend in November.*"),
    MC("e8", "reading", "Leia o plano da Bia e responda.", "Who is probably going to help them with their plans?",
       ["Linda.", "Helena.", "A tour guide."], 0, passage=PASSAGE_PLAN, expl="*Linda grew up in Brooklyn. She'll probably help us with our plans.*"),
    ORD("e9", "Monte a frase: \"Nós vamos viajar no fim de semana.\"", sentence="t3l6-s1", distractors=["will"]),
    LS("e10", "Qual frase você ouviu?", "t3l6-d1-4", "choose_text",
       ["Great! I'm picking you up at the airport.", "Great! I picked you up at the airport.", "Great! I'm waiting for you at the airport."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l6-s6", "choose_translation",
       ["Tem muitas pontes em Chicago.", "Tem muitos ônibus em Chicago.", "Tem uma ponte famosa em Chicago."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l6-s1", "dictation", accept=["We're going away for the weekend.", "We are going away for the weekend."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t3-l6", TOPIC, "Integração: Nova York e a visita da mãe",
    "Revisão do Tópico com a ligação da Helena e o plano de Nova York: going to × present continuous × will, vocabulário de viagem e o phrasal verb go away.",
    ["Escolher entre going to, present continuous e will", "Planejar uma visita e uma viagem",
     "Entender um plano de viagem narrado", "Usar go away, tour e reservation"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
