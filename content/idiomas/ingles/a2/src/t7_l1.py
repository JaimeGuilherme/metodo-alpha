from alpha import *

TOPIC = "pre-intermediario-t7"
# have to / has to / had to usam formas já conhecidas (o gate do validador libera a estrutura a partir daqui)
LEX = []

SENTENCES = [
    S("t7l1-s1", "Tom has to look after Ben and Lily.", "O Tom tem que cuidar do Ben e da Lily.", highlight=["has to look after"]),
    S("t7l1-s2", "I have to take out the trash.", "Eu tenho que levar o lixo para fora.", highlight=["have to take out"]),
    S("t7l1-s3", "You don't have to wear a suit on Fridays.", "Você não precisa usar terno às sextas.", highlight=["don't have to"]),
    S("t7l1-s4", "Do you have to work on weekends?", "Você tem que trabalhar nos fins de semana?", highlight=["Do you have to"]),
    S("t7l1-s5", "I had to study all night for the exam.", "Eu tive que estudar a noite toda para a prova.", highlight=["had to"]),
    S("t7l1-s6", "Our babysitter is sick today.", "A nossa babá está doente hoje."),
    S("t7l1-s7", "The office has a new rule.", "O escritório tem uma regra nova."),
    S("t7l1-s8", "On weekdays, Bia works from nine to five.", "Nos dias de semana, a Bia trabalha das nove às cinco."),
    S("t7l1-s9", "Tom wears a suit and a tie to meetings.", "O Tom usa terno e gravata nas reuniões."),
    S("t7l1-s10", "Sam has an English test on Friday.", "O Sam tem uma prova de inglês na sexta."),
    S("t7l1-s11", "Does Emma have to wear a uniform?", "A Emma tem que usar uniforme?", highlight=["Does Emma have to"]),
    S("t7l1-s12", "We didn't have to pay for the tickets.", "Nós não precisamos pagar os ingressos.", highlight=["didn't have to"]),
]

SITUATIONS = [
    SIT("t7l1-d1", "A regra nova",
        "Segunda-feira, 7 de junho. No escritório, o Tom explica a regra nova de roupa para o verão.",
        [
            L("t7l1-d1-1", "tom", "Good morning! The office has a new rule for summer.", "Bom dia! O escritório tem uma regra nova para o verão."),
            L("t7l1-d1-2", "bia", "Do we have to wear a suit?", "A gente tem que usar terno?"),
            L("t7l1-d1-3", "tom", "No. You don't have to wear a suit on Fridays.", "Não. Vocês não precisam usar terno às sextas."),
            L("t7l1-d1-4", "emma", "And on weekdays?", "E nos dias de semana?"),
            L("t7l1-d1-5", "tom", "On weekdays, we have to dress well. I have to wear a suit and a tie to meetings.", "Nos dias de semana, temos que nos vestir bem. Eu tenho que usar terno e gravata nas reuniões."),
            L("t7l1-d1-6", "emma", "Tom, can you come to lunch today?", "Tom, você pode vir almoçar hoje?"),
            L("t7l1-d1-7", "tom", "Sorry, I can't. Our babysitter is sick. I have to look after Ben and Lily this afternoon.", "Desculpa, não posso. A nossa babá está doente. Tenho que cuidar do Ben e da Lily à tarde."),
            L("t7l1-d1-8", "bia", "Tom has to look after the kids. He's very busy!", "O Tom tem que cuidar das crianças. Ele está muito ocupado!",
              note="*He/she* pede **has to**: *Tom has to…* ✗ *Tom have to…*"),
        ], 2),
    SIT("t7l1-d2", "Véspera de aniversário",
        "À noite, o Rafa liga para o Sam. Amanhã, 8 de junho, o Sam faz 23 anos.",
        [
            L("t7l1-d2-1", "rafa", "Sam! Are we going out tomorrow? It's your birthday!", "Sam! Vamos sair amanhã? É o seu aniversário!"),
            L("t7l1-d2-2", "sam", "I can't. I have an English test on Friday, and I have to study.", "Não posso. Tenho uma prova de inglês na sexta e preciso estudar."),
            L("t7l1-d2-3", "rafa", "On your birthday?", "No seu aniversário?"),
            L("t7l1-d2-4", "sam", "Yes. It's my last exam. Last week, I had to study all night!", "É. É a minha última prova. Semana passada, eu tive que estudar a noite toda!"),
            L("t7l1-d2-5", "rafa", "OK. I have to take out the trash now. Study hard!", "Tá. Agora tenho que levar o lixo para fora. Estuda bastante!",
              note="O Rafa quase disse *I must to take out the trash* (✗). Depois de *must* nunca vem *to*; aqui, *have to* é o mais natural (próxima lição: *must*)."),
        ], 2),
]

VOCAB = [
    V("v2-look-after", "look after", "cuidar de", "phrasal verb", "ˌlʊk ˈæftər", "t7l1-s1",
      note="Item 34 da trilha. *Look after the kids* = cuidar das crianças. Não confunda com *look for* (procurar, A1).", tags=["phrasal-verb"]),
    V("v2-take-out", "take out", "levar para fora; tirar", "phrasal verb", "ˌteɪk ˈaʊt", "t7l1-s2",
      note="Item 35 da trilha. *Take out the trash* = levar o lixo para fora. Irregular: *take – took – taken*.", tags=["phrasal-verb"]),
    V("v2-rule", "rule", "regra", "substantivo", "ruːl", "t7l1-s7", note="*Office rules* = regras do escritório. *Break a rule* = quebrar uma regra."),
    V("v2-weekday", "weekday", "dia de semana (segunda a sexta)", "substantivo", "ˈwiːkdeɪ", "t7l1-s8", note="*On weekdays* × *on weekends*."),
    V("v2-babysitter", "babysitter", "babá", "substantivo", "ˈbeɪbiˌsɪtər", "t7l1-s6", note="Também o verbo: *babysit* (cuidar de criança por algumas horas)."),
    V("v2-suit", "suit", "terno; conjunto social", "substantivo", "suːt", "t7l1-s9", note="Se pronuncia \"sút\". Não confunda com *sweet* (doce)."),
    V("v2-tie", "tie", "gravata", "substantivo", "taɪ", "t7l1-s9", note="*A suit and a tie* = terno e gravata."),
    V("v2-exam", "exam", "prova, exame (importante)", "substantivo", "ɪɡˈzæm", "t7l1-s5", note="*Take an exam* = fazer uma prova. *Pass an exam* = passar."),
    V("v2-test", "test", "prova, teste", "substantivo", "test", "t7l1-s10", note="Mais curto e comum que *exam*: *an English test*."),
]

GRAMMAR = [
    G("g-have-to", "Have to, has to, don't have to", 7, [
        T("**Have to** + verbo = ter que, precisar (obrigação, muitas vezes de fora: regra, trabalho, situação):\n\n"
          "- *I/you/we/they* **have to**: *I have to take out the trash.*\n"
          "- *he/she/it* **has to**: *Tom has to look after Ben and Lily.*\n\n"
          "Negativa e pergunta usam **do/does**, como um verbo comum:\n\n"
          "- **don't / doesn't have to** = não precisa (é opcional): *You don't have to wear a suit on Fridays.*\n"
          "- *Do you have to work on weekends?* / *Does Emma have to wear a uniform?*"),
        TB(["", "Exemplo"],
           [["afirmativa", "She has to work."], ["negativa", "She doesn't have to work."], ["pergunta", "Does she have to work?"], ["passado", "She had to work."]]),
        PAT("Obrigação", "<sujeito>", "have to / has to", "<verbo na base>", "<resto>"),
        EX("t7l1-s1"), EX("t7l1-s2"), EX("t7l1-s3"), EX("t7l1-s11"),
        WARN("✗ *She have to work.* → ✓ *She has to work.*\n\n✗ *Do you must work?* → ✓ *Do you have to work?*"),
        TIP("Na fala, *have to* soa \"HÉF-ta\" /ˈhæftə/ e *has to* soa \"HÉS-ta\" /ˈhæstə/: o *v* vira *f*."),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-had-to", "Had to: a obrigação no passado", 4, [
        T("No passado, só existe **had to** (para todas as pessoas):\n\n"
          "- *I had to study all night for the exam.*\n"
          "- *We didn't have to pay for the tickets.* (não precisamos)\n"
          "- *Did you have to wait?*"),
        EX("t7l1-s5"), EX("t7l1-s12"),
        WARN("✗ *I have to study yesterday.* → ✓ *I had to study yesterday.*\n\n✗ *We didn't had to pay.* → ✓ *We didn't have to pay.*"),
        CULT("Muitos escritórios americanos têm *dress code* mais leve às sextas (*casual Friday*) e no verão: sem terno e gravata, mas sem bermuda."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete.", "Tom ___ look after Ben and Lily.", ["has to", "have to", "has"], 0, "*He/she* + **has to**."),
    MC("e2", "grammar", "Complete: \"não precisa\".", "You ___ wear a suit on Fridays.", ["don't have to", "haven't to", "don't must"], 0, "Não é obrigatório: *don't have to*."),
    FB("e3", "grammar", "Complete a pergunta.", "[[1]] you have to work on weekends?", [["Do", "do"]], "Pergunta com *have to*: **Do**."),
    MC("e4", "grammar", "Complete a pergunta.", "___ Emma have to wear a uniform?", ["Does", "Do", "Has"], 0, "*She* + **Does**."),
    MC("e5", "grammar", "Complete no passado.", "I ___ study all night for the exam.", ["had to", "have to", "has to"], 0, "Passado: **had to**."),
    FB("e6", "grammar", "Complete a negativa no passado.", "We didn't [[1]] pay for the tickets.", [["have to"]], "Depois de *didn't*, a base: *have to*."),
    MC("e7", "vocabulary", "O que significa *look after*?", "Tom has to look after Ben and Lily.", ["cuidar de", "procurar", "olhar para"], 0, "*Look after* = cuidar de."),
    MC("e8", "vocabulary", "Complete: \"levar o lixo para fora\".", "I have to ___ the trash.", ["take out", "look after", "throw"], 0, "*Take out the trash*."),
    MC("e9", "vocabulary", "O que é *a tie*?", "Tom wears a suit and a tie to meetings.", ["uma gravata", "um terno", "um cinto"], 0, "*Tie* = gravata."),
    ORD("e10", "Monte a frase: \"Você não precisa usar terno às sextas.\"", sentence="t7l1-s3", distractors=["must"]),
    LS("e11", "Qual frase você ouviu?", "t7l1-s5", "choose_text",
       ["I had to study all night for the exam.", "I have to study all night for the exam.", "I had to sleep all night after the exam."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l1-s2", "dictation", accept=["I have to take out the trash."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t7-l1", TOPIC, "Tenho que…",
    "Have to, has to e don't have to para obrigação e falta de obrigação, had to no passado, e os phrasal verbs look after e take out.",
    ["Falar de obrigações com have to e has to", "Dizer que algo não é necessário com don't have to",
     "Usar had to no passado", "Usar look after e take out"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
