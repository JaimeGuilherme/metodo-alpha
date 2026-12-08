from alpha import *

TOPIC = "pre-intermediario-t1"
# Formas novas ensinadas na Gramática desta lição (lista branca do validador)
LEX = ["was", "were", "wasn't", "weren't"]

SENTENCES = [
    S("t1l1-s1", "I was at home yesterday.", "Eu estava em casa ontem.", highlight=["was"]),
    S("t1l1-s2", "We were in Chicago for the holidays.", "Nós estávamos em Chicago nas festas de fim de ano.", highlight=["were"],
      note="*The holidays*, nos EUA, são as festas de fim de ano: Natal e Ano-Novo."),
    S("t1l1-s3", "Sam wasn't here last week. He was in Mexico.", "O Sam não estava aqui na semana passada. Ele estava no México.",
      highlight=["wasn't", "was"]),
    S("t1l1-s4", "Were you sick yesterday?", "Você estava doente ontem?", highlight=["Were"]),
    S("t1l1-s5", "No, I wasn't.", "Não, não estava.", note="Resposta curta: repete só o *was*, sem o adjetivo."),
    S("t1l1-s6", "The office was very quiet last night.", "O escritório estava muito silencioso ontem à noite."),
    S("t1l1-s7", "I was born in Belo Horizonte.", "Eu nasci em Belo Horizonte.", literal="Eu fui nascida em Belo Horizonte.",
      note="Em inglês, \"nascer\" é *be born*: no passado, *I was born*."),
    S("t1l1-s8", "Rafa was born on December twelfth.", "O Rafa nasceu em 12 de dezembro."),
    S("t1l1-s9", "Emma was in Chicago two weeks ago.", "A Emma estava em Chicago duas semanas atrás.", literal="A Emma estava em Chicago duas semanas atrás.",
      note="*Ago* vem **depois** do tempo: *two weeks ago*, *a year ago*."),
    S("t1l1-s10", "Christmas was wonderful this year.", "O Natal foi maravilhoso este ano."),
    S("t1l1-s11", "The weather was terrible.", "O tempo estava horrível."),
    S("t1l1-s12", "Linda wasn't alone. Her family was with her.", "A Linda não estava sozinha. A família dela estava com ela."),
    S("t1l1-s13", "Thank you for the present!", "Obrigada pelo presente!"),
    S("t1l1-s14", "Where were you on New Year's Eve?", "Onde você estava na véspera de Ano-Novo?"),
    S("t1l1-s15", "Yes, they were.", "Sim, estavam."),
    S("t1l1-s16", "It was a holiday, and the bank was closed.", "Era feriado, e o banco estava fechado.",
      note="Nos EUA, *holiday* é o feriado; férias são *vacation*."),
]

SITUATIONS = [
    SIT("t1l1-d1", "De volta ao escritório",
        "Primeira segunda-feira de janeiro de 2027. A Emma encontra a Bia na cozinha do escritório depois das festas.",
        [
            L("t1l1-d1-1", "emma", "Hi, Bia! How were your holidays?", "Oi, Bia! Como foram as suas festas?"),
            L("t1l1-d1-2", "bia", "Very good, thanks. Were you in Chicago?", "Muito boas, obrigada. Você estava em Chicago?"),
            L("t1l1-d1-3", "emma", "Yes, I was. I was at my parents' house for Christmas.", "Estava, sim. Eu estava na casa dos meus pais no Natal."),
            L("t1l1-d1-4", "bia", "Was it fun?", "Foi divertido?"),
            L("t1l1-d1-5", "emma", "Yes, it was. My cousins were there too. And you? Where were you?",
              "Foi, sim. Os meus primos estavam lá também. E você? Onde você estava?"),
            L("t1l1-d1-6", "bia", "I was here, at home. Rafa was with me.", "Eu estava aqui, em casa. O Rafa estava comigo."),
            L("t1l1-d1-7", "emma", "Was it your first Christmas in the United States?", "Foi o seu primeiro Natal nos Estados Unidos?"),
            L("t1l1-d1-8", "bia", "Yes, it was. It was cold, but it was wonderful.", "Foi, sim. Estava frio, mas foi maravilhoso."),
        ], 2),
    SIT("t1l1-d2", "Onde você estava ontem à noite?",
        "A Linda encontra o Rafa no corredor do prédio da Clark Street.",
        [
            L("t1l1-d2-1", "linda", "Rafa, where were you last night?", "Rafa, onde você estava ontem à noite?"),
            L("t1l1-d2-2", "rafa", "I was at the gym, Ms. Park. Why?", "Eu estava na academia, Ms. Park. Por quê?"),
            L("t1l1-d2-3", "linda", "Your lights were on, but the apartment was very quiet.", "As suas luzes estavam acesas, mas o apartamento estava muito silencioso."),
            L("t1l1-d2-4", "rafa", "Bia was at home. She was very tired.", "A Bia estava em casa. Ela estava muito cansada."),
            L("t1l1-d2-5", "linda", "Oh, OK. And where were you on New Year's Eve?", "Ah, tá. E onde vocês estavam na véspera de Ano-Novo?"),
            L("t1l1-d2-6", "rafa", "We were at a party with Emma. Were you alone?", "Nós estávamos numa festa com a Emma. A senhora estava sozinha?",
              note="O Rafa quase disse *You was alone?* (✗). Com *you*, o passado de *be* é sempre *were*, e a pergunta começa pelo verbo: *Were you…?*"),
            L("t1l1-d2-7", "linda", "No, I wasn't. Daniel and the children were with me.", "Não, não estava. O Daniel e as crianças estavam comigo."),
        ], 2),
]

VOCAB = [
    V("v2-yesterday", "yesterday", "ontem", "advérbio", "ˈjestɚdeɪ", "t1l1-s1",
      note="Vai no começo ou no fim da frase: *Yesterday I was at home* / *I was at home yesterday*. Sem preposição: ✗ *in yesterday*."),
    V("v2-last-night", "last night", "ontem à noite", "expressão", "ˌlæst ˈnaɪt", "t1l1-s6",
      note="*Last* = o último, o passado: *last week* (semana passada), *last year* (ano passado). Nunca com *the* nem *in*: ✗ *in the last week*."),
    V("v2-ago", "ago", "atrás (tempo)", "advérbio", "əˈɡoʊ", "t1l1-s9",
      note="Sempre **depois** do período: *two days ago*, *a year ago*. ✗ *ago two days*."),
    V("v2-born", "born", "nascido (be born = nascer)", "adjetivo", "bɔːrn", "t1l1-s7",
      note="\"Eu nasci\" é *I was born*. Cidade e país com *in*; data com *on*: *I was born on May fifth*."),
    V("v2-holiday", "holiday", "feriado; (the holidays) festas de fim de ano", "substantivo", "ˈhɑːlədeɪ", "t1l1-s16",
      note="No inglês americano, *holiday* é o feriado. Férias são *vacation* (A1). No britânico, *holiday* também é \"férias\"."),
    V("v2-present", "present", "presente (que se dá)", "substantivo", "ˈprezənt", "t1l1-s13",
      note="O acento é na primeira sílaba: PREsent. Sinônimo comum: *gift*."),
    V("v2-wonderful", "wonderful", "maravilhoso", "adjetivo", "ˈwʌndɚfəl", "t1l1-s10"),
    V("v2-terrible", "terrible", "horrível, péssimo", "adjetivo", "ˈterəbəl", "t1l1-s11",
      note="Falso amigo parcial: em inglês, *terrible* é \"muito ruim\", sem o tom de \"assustador\" do português."),
    V("v2-sick", "sick", "doente", "adjetivo", "sɪk", "t1l1-s4",
      note="*I was sick* = eu estava doente. No americano, *sick* é a palavra comum para \"doente\"."),
    V("v2-alone", "alone", "sozinho", "adjetivo", "əˈloʊn", "t1l1-s12",
      note="Vem depois de *be*: *She was alone*. Não varia para o feminino nem para o plural."),
    V("v2-quiet", "quiet", "silencioso, tranquilo", "adjetivo", "ˈkwaɪət", "t1l1-s6",
      note="Duas sílabas: \"KUAI-et\". Não confunda com *quite* /kwaɪt/ (bastante)."),
]

GRAMMAR = [
    G("g-was-were", "Was e were: o passado de to be", 7, [
        T("No A1, *to be* tinha três formas no presente (*am, is, are*). No passado são só **duas**:\n\n"
          "- **was**: com *I*, *he*, *she* e *it*;\n"
          "- **were**: com *you*, *we* e *they*.\n\n"
          "Como no presente, *was/were* é \"ser\" **e** \"estar\": *I was tired* (eu estava cansada), *It was a holiday* (era feriado)."),
        TB(["Pessoa", "Afirmativa", "Negativa"],
           [["I", "I was", "I wasn't"], ["you", "you were", "you weren't"], ["he / she / it", "she was", "she wasn't"],
            ["we", "we were", "we weren't"], ["they", "they were", "they weren't"]]),
        PAT("Afirmativa e negativa", "<sujeito>", "was / were", "(not)", "<lugar ou adjetivo>"),
        EX("t1l1-s1"), EX("t1l1-s2"), EX("t1l1-s3"), EX("t1l1-s12"),
        WARN("✗ *They was at home.* → ✓ *They were at home.*\n\n✗ *I were tired.* → ✓ *I was tired.*\n\n"
             "A negativa é *was not / were not*, quase sempre contraída: *wasn't* /ˈwʌzənt/, *weren't* /wɝːnt/."),
        TIP("**Pronúncia:** *was* tem duas formas. Sozinho ou no fim da frase, é forte: /wʌz/ (*Yes, I was.*). No meio da frase, fica fraco: /wəz/ (*I was at home* soa \"ai-uəz-at-HOUM\")."),
    ], practice=["e1", "e2", "e3", "e10"], variations=[
        VAR("var-was-were", "A mesma estrutura, pessoas diferentes", "Pessoa", [
            ("I was", "t1l1-s1"), ("we were", "t1l1-s2"), ("he wasn't / he was", "t1l1-s3"), ("she wasn't", "t1l1-s12")]),
    ]),
    G("g-was-were-perguntas", "Perguntas e respostas curtas", 5, [
        T("Na pergunta, *was/were* vai para **antes do sujeito**, como no presente (*Are you…?* → *Were you…?*). "
          "Com palavra de pergunta, ela vem primeiro: *Where were you?*, *How was it?*"),
        PAT("Pergunta", "Was / Were", "<sujeito>", "<resto>?"),
        EX("t1l1-s4"), EX("t1l1-s5"), EX("t1l1-s14"),
        TB(["Pergunta", "Sim", "Não"],
           [["Were you sick?", "Yes, I was.", "No, I wasn't."], ["Was it fun?", "Yes, it was.", "No, it wasn't."],
            ["Were they at home?", "Yes, they were.", "No, they weren't."]]),
        EX("t1l1-s15"),
        WARN("✗ *You was alone?* → ✓ *Were you alone?*\n\n✗ *Yes, I was sick.* como resposta curta soa repetitivo: diga só ✓ *Yes, I was.*"),
        CULT("*How were your holidays?* é a pergunta mais ouvida nos escritórios americanos na primeira semana de janeiro. A resposta esperada é curta e positiva: *Great, thanks! And yours?*… e a conversa segue."),
    ], practice=["e4", "e7"]),
    G("g-tempo-passado", "Ontem, semana passada, dois dias atrás e o nascimento", 5, [
        T("Para situar no passado, use:\n\n"
          "- **yesterday** (ontem), **last night** (ontem à noite);\n"
          "- **last** + período: *last week*, *last year*, *last Monday*;\n"
          "- período + **ago**: *two weeks ago*, *a year ago*.\n\n"
          "Nenhuma dessas expressões leva preposição."),
        EX("t1l1-s6"), EX("t1l1-s9"),
        WARN("✗ *in last week* → ✓ *last week*\n\n✗ *on yesterday* → ✓ *yesterday*\n\n✗ *ago two weeks* → ✓ *two weeks ago*"),
        T("**Nascer** em inglês é *be born*, e no passado vira **was born** (ou *were born*):\n\n"
          "- cidade e país com *in*: *I was born in Belo Horizonte*;\n"
          "- dia com *on*: *Rafa was born on December twelfth*."),
        EX("t1l1-s7"), EX("t1l1-s8"),
        WARN("✗ *I born in Brazil.* → ✓ *I was born in Brazil.*\n\n✗ *I was born in 5 of May.* → ✓ *I was born on May fifth.*"),
    ], practice=["e5", "e6", "e12"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com o passado de *to be*.", "Sam ___ in Mexico last week.",
       ["was", "were", "is"], 0, "*Sam* = *he*: passado com **was**. *Is* é presente e não combina com *last week*."),
    FB("e2", "grammar", "Complete: \"Nós estávamos na festa da Emma.\"", "We [[1]] at Emma's party.", [["were"]],
       "Com *we*, o passado de *be* é **were**."),
    FB("e3", "grammar", "Complete com a negativa: \"A Linda não estava sozinha.\"", "Linda [[1]] alone.", [["wasn't", "was not"]],
       "*Linda* = *she*: negativa **wasn't** (ou *was not*)."),
    MC("e4", "grammar", "Linda pergunta: *Were you sick yesterday?* Qual é a resposta curta certa?", "Were you sick yesterday?",
       ["No, I wasn't.", "No, I weren't.", "No, I didn't."], 0,
       "Com *I*, a resposta curta é *I was / I wasn't*. *Weren't* é para *you, we, they*."),
    MC("e5", "vocabulary", "O que significa *ago* na frase?", "Emma was in Chicago two weeks ago.",
       ["duas semanas atrás", "daqui a duas semanas", "durante duas semanas"], 0,
       "*Ago* conta para trás a partir de agora e vem **depois** do período."),
    ORD("e6", "Monte a frase: \"Eu nasci em Belo Horizonte.\"", sentence="t1l1-s7", distractors=["am"]),
    ORD("e7", "Monte a pergunta: \"Onde você estava na véspera de Ano-Novo?\"", sentence="t1l1-s14", distractors=["was"]),
    LS("e8", "Qual frase você ouviu?", "t1l1-s3", "choose_text",
       ["Sam wasn't here last week. He was in Mexico.", "Sam was here last week. He wasn't in Mexico.",
        "Sam isn't here this week. He is in Mexico."], 0),
    LS("e9", "O que significa a frase que você ouviu?", "t1l1-s11", "choose_translation",
       ["O tempo estava horrível.", "O tempo estava maravilhoso.", "O tempo está horrível hoje."], 0),
    MC("e10", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["They were at home.", "They was at home.", "They are at home yesterday."], 0,
       "*They* pede **were**. Com *yesterday*, o verbo vai para o passado."),
    LS("e11", "Escreva a frase que você ouviu.", "t1l1-s1", "dictation", accept=["I was at home yesterday."], use=P),
    MC("e12", "vocabulary", "Nos EUA, o que é *a holiday*?", "It was a holiday, and the bank was closed.",
       ["um feriado", "as férias de verão", "um hotel"], 0,
       "No inglês americano, *holiday* é feriado. Férias são *vacation*."),
]

LESSON = lesson(
    "pre-intermediario-t1-l1", TOPIC, "Onde você estava?",
    "O passado de to be (was/were): afirmativa, negativa, perguntas, respostas curtas, ago, last e was born.",
    ["Usar was e were com todas as pessoas", "Fazer perguntas e dar respostas curtas no passado",
     "Situar no passado com yesterday, last e ago", "Dizer onde e quando nasceu com was born"],
    22, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
