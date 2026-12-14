from alpha import *

TOPIC = "intermediario-t13"
LEX = []

POST = [
    ("t13l6-d1-1", "I will never forget my week in Guadalajara.",
     "Nunca vou esquecer a minha semana em Guadalajara.", None),
    ("t13l6-d1-2", "At first, everything went wrong: our flight was three hours late, and my suitcase didn't arrive.",
     "No começo, deu tudo errado: o nosso voo atrasou três horas, e a minha mala não chegou.", None),
    ("t13l6-d1-3", "Then Sam's grandmother made me the best breakfast of my life, and I started to relax.",
     "Aí a avó do Sam fez o melhor café da manhã da minha vida, e eu comecei a relaxar.", None),
    ("t13l6-d1-4", "On November first, we visited a cemetery where families were singing and telling stories next to the graves.",
     "No dia 1º de novembro, visitamos um cemitério onde as famílias estavam cantando e contando histórias ao lado dos túmulos.",
     "On November first, we visited a cemetery where families were singing and telling stories next to the graves."),
    ("t13l6-d1-5", "I had always thought the Day of the Dead was a sad day, but in Mexico it's a party for the people we love.",
     "Eu sempre tinha achado que o Dia dos Mortos era um dia triste, mas no México é uma festa para as pessoas que amamos.", None),
    ("t13l6-d1-6", "Carmen was a wonderful guide. She showed us markets, lakes and mariachi bands.",
     "A Carmen foi uma guia maravilhosa. Ela mostrou para a gente mercados, lagos e bandas de mariachi.", None),
    ("t13l6-d1-7", "Now I'm back in Chicago, and I miss it already. It was such an unforgettable trip!",
     "Agora estou de volta a Chicago e já estou com saudade. Foi uma viagem tão inesquecível!", None),
]
PASSAGE_POST = " ".join(t for _, t, _, _ in POST)

SENTENCES = [
    S("t13l6-s1", "Welcome back! How was the trip?", "Bem-vindos de volta! Como foi a viagem?"),
    S("t13l6-s2", "I have terrible jet lag.", "Estou com um jet lag horrível."),
    S("t13l6-s3", "I'm too tired to unpack tonight.", "Estou cansada demais para desfazer a mala hoje."),
    S("t13l6-s4", "Our plane landed an hour early.", "O nosso avião pousou uma hora mais cedo."),
    S("t13l6-s5", "I made a photo album of the trip.", "Fiz um álbum de fotos da viagem."),
    S("t13l6-s6", "I had always thought it was a sad day.", "Eu sempre tinha achado que era um dia triste."),
]

SITUATIONS = [
    SIT("t13l6-d1", "A postagem da Bia",
        "Domingo, 5 de novembro. No avião de volta, a Bia escreve uma postagem para o blog dela sobre a viagem. Ouça e leia.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in POST], 4),
    SIT("t13l6-d2", "De volta a Chicago",
        "No mesmo dia, 18h, no aeroporto O'Hare. O Tom e a Linda vieram buscar o grupo.",
        [
            L("t13l6-d2-1", "linda", "Welcome back! How was the trip?", "Bem-vindos de volta! Como foi a viagem?"),
            L("t13l6-d2-2", "bia", "Amazing! And this time our plane landed an hour early, and my suitcase arrived!", "Incrível! E desta vez o nosso avião pousou uma hora mais cedo, e a minha mala chegou!"),
            L("t13l6-d2-3", "tom", "Ha! Everything went right on the way back. Rafa, you look tired.", "Rá! Na volta deu tudo certo. Rafa, você parece cansado."),
            L("t13l6-d2-4", "rafa", "I am. We went to a party at Carmen's cousin's house last night. I'm too tired to unpack tonight.", "Estou. Fomos a uma festa na casa da prima da Carmen ontem à noite. Estou cansado demais para desfazer a mala hoje."),
            L("t13l6-d2-5", "carmen", "Linda, these are for you. Handmade cups from Tlaquepaque. Rafa found them.", "Linda, isto é para você. Canecas feitas à mão de Tlaquepaque. Quem achou foi o Rafa."),
            L("t13l6-d2-6", "linda", "Oh, they're beautiful! Thank you, Carmen. Did the kids behave well?", "Ah, que lindas! Obrigada, Carmen. As crianças se comportaram bem?"),
            L("t13l6-d2-7", "carmen", "Very well. Bia writes in her diary every night, and Rafa learned to bargain!", "Muito bem. A Bia escreve no diário toda noite, e o Rafa aprendeu a pechinchar!"),
            L("t13l6-d2-8", "sam", "And my grandmother says they can come back every year.", "E a minha avó diz que eles podem voltar todo ano."),
            L("t13l6-d2-9", "bia", "I'll make a photo album of the trip for her. I miss Guadalajara already!", "Vou fazer um álbum de fotos da viagem para ela. Já estou com saudade de Guadalajara!"),
            L("t13l6-d2-10", "tom", "OK, travelers. Let's go home. Thanksgiving is in three weeks, and you're all invited!", "Bom, viajantes. Vamos para casa. O Dia de Ação de Graças é daqui a três semanas, e vocês estão todos convidados!", tts="OK, travelers. Let's go home. Thanksgiving is in three weeks, and you're all invited!"),
        ], 4),
]

VOCAB = [
    V("v3-jet-lag", "jet lag", "jet lag, cansaço do fuso horário", "substantivo", "ˈdʒet læɡ", "t13l6-s2"),
    V("v3-unpack", "unpack", "desfazer a mala", "verbo", "ʌnˈpæk", "t13l6-s3", note="*un-* + *pack* (fazer a mala)."),
    V("v3-album", "album", "álbum", "substantivo", "ˈælbəm", "t13l6-s5"),
    V("v3-traveler", "traveler", "viajante", "substantivo", "ˈtrævəlɚ", "t13l6-d2-10"),
]

GRAMMAR = [
    G("g-revisao-t13", "Revisão: contar uma viagem", 7, [
        T("A postagem da Bia junta o que você revisou no Tópico: **tempos narrativos**, **relativas**, **conectores** e **so / such** no final."),
        TB(["Ferramenta", "Exemplo da postagem"],
           [["past simple (sequência)", "Then Sam's grandmother made me the best breakfast of my life."],
            ["past continuous (cenário)", "families were singing and telling stories"],
            ["past perfect (antes)", "I had always thought the Day of the Dead was a sad day."],
            ["relativas", "a cemetery where families were singing"],
            ["conectores", "At first… Then… Now…"], ["ênfase final", "It was such an unforgettable trip!"]]),
        EX("t13l6-s6"), EX("t13l6-s4"),
        WARN("✗ *I always thought it was a sad day before the trip.* (fica impreciso) → ✓ *I had always thought it was a sad day.*\n\n✗ *my luggages* → ✓ *my luggage* / *my suitcase*\n\n✗ *It was so an unforgettable trip.* → ✓ *such an unforgettable trip* / *The trip was so unforgettable.*"),
    ], practice=["e4", "e5", "e6"]),
    G("g-escrita-viagem", "Modelo de escrita: uma história de viagem (~100 palavras)", 6, [
        T("Na Parte 2 de Writing do B1 Preliminary, a história começa com uma frase dada. Frase dada: *I will never forget my week in Guadalajara.* O texto da Bia (cerca de 110 palavras) é o modelo:\n\n"
          "> *I will never forget my week in Guadalajara. At first, everything went wrong: our flight was three hours late, and my suitcase didn't arrive. Then Sam's grandmother made me the best breakfast of my life, and I started to relax.*\n>\n"
          "> *On November first, we visited a cemetery where families were singing and telling stories next to the graves. I had always thought the Day of the Dead was a sad day, but in Mexico it's a party for the people we love. Carmen was a wonderful guide. She showed us markets, lakes and mariachi bands. Now I'm back in Chicago, and I miss it already. It was such an unforgettable trip!*"),
        T("**Checklist:** (1) comece com a frase dada; (2) organize em começo, meio e fim; (3) use *past perfect* pelo menos uma vez; (4) use uma relativa (*where, who, that*); (5) termine com um sentimento (*so / such*); (6) entre 90 e 110 palavras. Releia em voz alta e confira."),
        CULT("Muitos mexicanos que moram nos EUA voltam ao México para o Día de Muertos e trazem de volta pão, doces e artesanato. Em Chicago, o National Museum of Mexican Art, em Pilsen, monta todo ano uma grande exposição de altares."),
    ], practice=["e9"]),
]

EXERCISES = [
    MC("e1", "reading", "Leia a postagem da Bia e responda.", "What went wrong at the start of the trip?",
       ["The flight was late, and her suitcase didn't arrive.", "She forgot her passport.", "The hotel was closed."], 0, passage=PASSAGE_POST,
       expl="*our flight was three hours late, and my suitcase didn't arrive.*"),
    MC("e2", "reading", "Leia a postagem da Bia e responda.", "What did Bia think about the Day of the Dead before the trip?",
       ["That it was a sad day.", "That it was a party.", "That it was only for children."], 0, passage=PASSAGE_POST,
       expl="*I had always thought the Day of the Dead was a sad day.*"),
    MC("e3", "reading", "Leia a postagem da Bia e responda.", "How does Bia feel now?",
       ["She misses Guadalajara.", "She's happy the trip is over.", "She's angry with the airline."], 0, passage=PASSAGE_POST,
       expl="*Now I'm back in Chicago, and I miss it already.*"),
    MC("e4", "grammar", "Complete a frase.", "I ___ always thought it was a sad day.", ["had", "have", "was"], 0, "Ideia anterior: *past perfect*."),
    MC("e5", "grammar", "Complete a frase.", "We visited a cemetery ___ families were singing.", ["where", "which", "who"], 0, "Lugar: *where*."),
    MC("e6", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["It was such an unforgettable trip!", "It was so an unforgettable trip!", "It was such unforgettable trip!"], 0, "*such* + *a/an* + adjetivo + substantivo."),
    MC("e7", "vocabulary", "O que significa *unpack*?", "I'm too tired to unpack tonight.", ["desfazer a mala", "fazer a mala", "dormir"], 0, "*Unpack* = desfazer a mala."),
    FB("e8", "vocabulary", "Complete: \"Estou com um jet lag horrível.\"", "I have terrible jet [[1]].", [["lag"]], "*Jet lag*."),
    ORD("e9", "Monte a frase: \"Eu sempre tinha achado que era um dia triste.\"", sentence="t13l6-s6", distractors=["have"]),
    LS("e10", "Qual frase você ouviu?", "t13l6-s4", "choose_text",
       ["Our plane landed an hour early.", "Our plane landed an hour late.", "Our plane left an hour early."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t13l6-s1", "choose_translation",
       ["Bem-vindos de volta! Como foi a viagem?", "Boa viagem! Voltem logo!", "Vocês vão viajar de novo?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t13l6-s5", "dictation", accept=["I made a photo album of the trip."], use=P),
]

LESSON = lesson(
    "intermediario-t13-l6", TOPIC, "Integração: de volta a Chicago",
    "Revisão do Tópico com a postagem narrada da Bia sobre a viagem a Guadalajara, modelo de história de cerca de 100 palavras para o Writing Parte 2, e a conversa da volta no aeroporto.",
    ["Entender uma narrativa de viagem com vários tempos", "Escrever uma história de cerca de 100 palavras",
     "Revisar tempos narrativos, relativas e so / such", "Acompanhar uma conversa longa com o grupo e a Carmen"],
    26, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
