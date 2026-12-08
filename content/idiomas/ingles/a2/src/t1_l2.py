from alpha import *

TOPIC = "pre-intermediario-t1"
LEX = []  # there was/were usam só formas já ensinadas (there + was/were do T1-l1)

SENTENCES = [
    S("t1l2-s1", "There was a party downtown on New Year's Eve.", "Teve uma festa no centro na véspera de Ano-Novo.", highlight=["There was"]),
    S("t1l2-s2", "There were fireworks at midnight.", "Teve fogos à meia-noite.", highlight=["There were"],
      note="*Fireworks* é quase sempre plural: por isso *there were*."),
    S("t1l2-s3", "There wasn't any snow last week.", "Não teve neve na semana passada.", highlight=["There wasn't"]),
    S("t1l2-s4", "Were there many people at the party?", "Tinha muita gente na festa?", highlight=["Were there"]),
    S("t1l2-s5", "Yes, there were. The park was full.", "Tinha, sim. O parque estava lotado."),
    S("t1l2-s6", "The streets were empty at night.", "As ruas estavam vazias à noite."),
    S("t1l2-s7", "The noise outside was very loud.", "O barulho lá fora estava muito alto."),
    S("t1l2-s8", "We were inside, next to the window.", "Nós estávamos lá dentro, perto da janela."),
    S("t1l2-s9", "There was ice on the lake.", "Tinha gelo no lago."),
    S("t1l2-s10", "The view from the apartment was beautiful.", "A vista do apartamento estava linda."),
    S("t1l2-s11", "There weren't any buses at midnight.", "Não tinha nenhum ônibus à meia-noite."),
    S("t1l2-s12", "No, there wasn't.", "Não, não tinha."),
    S("t1l2-s13", "The music was really loud!", "A música estava muito alta!"),
    S("t1l2-s14", "Was there a party in your apartment?", "Teve uma festa no seu apartamento?"),
    S("t1l2-s15", "It was cold outside, but there were many people inside.", "Estava frio lá fora, mas tinha muita gente lá dentro."),
]

SITUATIONS = [
    SIT("t1l2-d1", "A virada no centro",
        "No escritório, o Tom pergunta à Bia sobre a virada do ano.",
        [
            L("t1l2-d1-1", "tom", "Hi, Bia! Where were you on New Year's Eve?", "Oi, Bia! Onde você estava na virada do ano?"),
            L("t1l2-d1-2", "bia", "We were downtown, near the lake.", "Nós estávamos no centro, perto do lago."),
            L("t1l2-d1-3", "tom", "Were there many people?", "Tinha muita gente?"),
            L("t1l2-d1-4", "bia", "Yes, there were. The streets were full.", "Tinha, sim. As ruas estavam lotadas."),
            L("t1l2-d1-5", "tom", "Was it cold?", "Estava frio?"),
            L("t1l2-d1-6", "bia", "It was very cold! There was ice on the water.", "Estava muito frio! Tinha gelo na água."),
            L("t1l2-d1-7", "tom", "Were there fireworks?", "Teve fogos?"),
            L("t1l2-d1-8", "bia", "Yes, at midnight. The view was beautiful.", "Teve, à meia-noite. A vista estava linda."),
            L("t1l2-d1-9", "tom", "I wasn't downtown. I was at home with Kate and the children.", "Eu não estava no centro. Estava em casa com a Kate e as crianças."),
        ], 2),
    SIT("t1l2-d2", "Que barulho foi esse?",
        "No dia 1º de janeiro, a Linda bate na porta do apartamento da Bia. Quem atende é o Rafa.",
        [
            L("t1l2-d2-1", "linda", "Rafa, was there a party in your apartment last night?", "Rafa, teve uma festa no seu apartamento ontem à noite?"),
            L("t1l2-d2-2", "rafa", "No, there wasn't, Ms. Park. Why?", "Não, não teve, Ms. Park. Por quê?"),
            L("t1l2-d2-3", "linda", "There was a loud noise at midnight.", "Teve um barulho alto à meia-noite."),
            L("t1l2-d2-4", "rafa", "There were fireworks outside. It wasn't us!", "Eram fogos lá fora. Não fomos nós!",
              note="O Rafa quase disse *Had fireworks outside* (✗). O \"tinha/teve\" de existência do português é *there was/there were*."),
            L("t1l2-d2-5", "linda", "Oh, the fireworks! Were they downtown?", "Ah, os fogos! Eram no centro?"),
            L("t1l2-d2-6", "rafa", "Yes, they were. The view from our window was great.", "Eram, sim. A vista da nossa janela estava ótima."),
            L("t1l2-d2-7", "linda", "My apartment was very quiet. My cat was under the bed!", "O meu apartamento estava bem silencioso. A minha gata estava debaixo da cama!"),
        ], 2),
]

VOCAB = [
    V("v2-midnight", "midnight", "meia-noite", "substantivo", "ˈmɪdnaɪt", "t1l2-s2",
      note="Com *at*: *at midnight*. Meio-dia é *noon* (*at noon*)."),
    V("v2-fireworks", "fireworks", "fogos de artifício", "substantivo (plural)", "ˈfaɪɚwɝːks", "t1l2-s2",
      note="Quase sempre no plural: *There were fireworks.*"),
    V("v2-noise", "noise", "barulho", "substantivo", "nɔɪz", "t1l2-s7",
      note="*A noise* é um barulho; *noise*, sem artigo, é barulho em geral: *There was a lot of noise* (você vê *a lot of* no T5)."),
    V("v2-loud", "loud", "alto (som)", "adjetivo", "laʊd", "t1l2-s13",
      note="Para som, \"alto\" é *loud*, nunca *high* nem *tall*: *loud music*, *a loud noise*."),
    V("v2-full", "full", "cheio, lotado", "adjetivo", "fʊl", "t1l2-s5"),
    V("v2-empty", "empty", "vazio", "adjetivo", "ˈempti", "t1l2-s6"),
    V("v2-outside", "outside", "lá fora, do lado de fora", "advérbio", "ˌaʊtˈsaɪd", "t1l2-s7"),
    V("v2-inside", "inside", "lá dentro, do lado de dentro", "advérbio", "ˌɪnˈsaɪd", "t1l2-s8"),
    V("v2-downtown", "downtown", "no centro da cidade; o centro", "advérbio", "ˌdaʊnˈtaʊn", "t1l2-s1",
      note="Americano. Sem preposição depois de *be* ou *go*: *We were downtown*. No britânico: *in the city centre*."),
    V("v2-lake", "lake", "lago", "substantivo", "leɪk", "t1l2-s9",
      note="Em Chicago, *the lake* é o Lake Michigan, que congela em parte no inverno."),
    V("v2-view", "view", "vista", "substantivo", "vjuː", "t1l2-s10"),
    V("v2-ice", "ice", "gelo", "substantivo (incontável)", "aɪs", "t1l2-s9",
      note="Incontável: *There was ice*, sem *an*. Cubo de gelo é *an ice cube*."),
]

GRAMMAR = [
    G("g-there-was-were", "There was e there were", 6, [
        T("No A1 você aprendeu *there is / there are* (\"tem\", \"há\"). No passado, o *is/are* vira *was/were*:\n\n"
          "- **there was** + singular ou incontável: *There was a party*, *There was ice*;\n"
          "- **there were** + plural: *There were fireworks*.\n\n"
          "É o \"tinha\", \"teve\" ou \"havia\" do português quando falamos de **existência**."),
        TB(["", "Singular ou incontável", "Plural"],
           [["Afirmativa", "There was a party.", "There were fireworks."], ["Negativa", "There wasn't any snow.", "There weren't any buses."],
            ["Pergunta", "Was there a party?", "Were there many people?"], ["Resposta", "Yes, there was. / No, there wasn't.", "Yes, there were. / No, there weren't."]]),
        EX("t1l2-s1"), EX("t1l2-s2"), EX("t1l2-s3"), EX("t1l2-s11"),
        WARN("✗ *There were a party.* → ✓ *There was a party.*\n\n✗ *There was many people.* → ✓ *There were many people.*\n\n"
             "Na negativa, *any* acompanha o substantivo: *There weren't any buses*."),
    ], practice=["e1", "e2", "e3"]),
    G("g-tinha-teve", "\"Tinha\" e \"teve\": a armadilha do have", 4, [
        T("Em português, dizemos \"tinha muita gente\" e \"teve fogos\" com o verbo **ter**. Em inglês, **existência** nunca usa *have*: usa *there was / there were*.\n\n"
          "*Have* fica para **posse** (o que alguém tem): *I have a cat*."),
        EX("t1l2-s4"), EX("t1l2-s5"), EX("t1l2-s12"),
        WARN("✗ *Had many people at the party.* → ✓ *There were many people at the party.*\n\n✗ *Had fireworks outside.* → ✓ *There were fireworks outside.*"),
        TIP("**Pronúncia:** em *there was* e *there were*, o *there* é fraco e se junta ao verbo: \"ðer-uəz\", \"ðer-uɚ\". O /ð/ é o mesmo de *this* e *that*: ponta da língua entre os dentes, com vibração."),
    ], practice=["e4", "e5"]),
    G("g-descrever-evento", "Como foi? Descrevendo um evento", 5, [
        T("Para contar como foi uma festa, uma viagem ou uma noite, combine as três peças do passado de *be*:\n\n"
          "1. **Onde e quando:** *We were downtown on New Year's Eve.*\n"
          "2. **O que tinha:** *There were fireworks at midnight.*\n"
          "3. **Como estava:** *The streets were empty. The music was really loud.*"),
        EX("t1l2-s6"), EX("t1l2-s7"), EX("t1l2-s8"), EX("t1l2-s10"), EX("t1l2-s15"),
        WARN("✗ *Was cold outside.* → ✓ *It was cold outside.* Como no presente, o clima e as situações precisam do sujeito *it*.\n\n"
             "✗ *The music was very high.* → ✓ *The music was very loud.*"),
        CULT("Em Chicago, a virada do ano tem fogos no Navy Pier, à beira do Lake Michigan. Com temperaturas abaixo de zero, muita gente assiste de dentro de restaurantes e apartamentos com vista para o lago."),
    ], practice=["e6", "e7", "e10"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com there was ou there were.", "___ fireworks at midnight.",
       ["There were", "There was", "Had"], 0, "*Fireworks* é plural: **There were**."),
    FB("e2", "grammar", "Complete: \"Teve uma festa no centro.\"", "[[1]] a party downtown.", [["There was"]],
       "Singular: **There was** a party."),
    FB("e3", "grammar", "Complete a negativa: \"Não tinha nenhum ônibus.\"", "There [[1]] any buses.", [["weren't", "were not"]],
       "Plural na negativa: **weren't** (ou *were not*) + *any*."),
    MC("e4", "grammar", "Como dizer \"Tinha muita gente na festa\"?", "Escolha a frase certa.",
       ["There were many people at the party.", "Had many people at the party.", "There was many people at the party."], 0,
       "Existência é *there was/were*, nunca *had*. *People* é plural: **were**."),
    MC("e5", "grammar", "Responda: *Was there a party in your apartment?*", "Was there a party in your apartment?",
       ["No, there wasn't.", "No, there weren't.", "No, it hadn't."], 0, "A pergunta é com *was*: a resposta curta repete **there wasn't**."),
    MC("e6", "vocabulary", "Qual é o contrário de *full*?", "The park was full.",
       ["empty", "loud", "quiet"], 0, "*Full* (cheio) × **empty** (vazio)."),
    MC("e7", "vocabulary", "Como dizer \"a música estava alta\"?", "The music was ___.",
       ["loud", "high", "tall"], 0, "Para som, \"alto\" é **loud**. *High* é altura; *tall* é para pessoas e prédios."),
    ORD("e8", "Monte a pergunta: \"Tinha muita gente na festa?\"", sentence="t1l2-s4", distractors=["had"]),
    LS("e9", "Qual frase você ouviu?", "t1l2-s9", "choose_text",
       ["There was ice on the lake.", "There were ice on the lake.", "There is ice on the lake."], 0),
    LS("e10", "O que significa a frase que você ouviu?", "t1l2-s6", "choose_translation",
       ["As ruas estavam vazias à noite.", "As ruas estavam cheias à noite.", "As ruas estão vazias hoje."], 0),
    MC("e11", "vocabulary", "O que significa *downtown*?", "We were downtown, near the lake.",
       ["no centro da cidade", "no andar de baixo", "fora da cidade"], 0,
       "*Downtown* é o centro da cidade, no inglês americano."),
    LS("e12", "Escreva a frase que você ouviu.", "t1l2-s2", "dictation", accept=["There were fireworks at midnight."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t1-l2", TOPIC, "Teve muita gente!",
    "There was / there were para dizer o que tinha num lugar, e o passado de be para descrever como foi.",
    ["Usar there was e there were nas três formas", "Evitar o \"tinha\" com have",
     "Descrever um evento: onde, o que tinha e como estava"],
    20, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
