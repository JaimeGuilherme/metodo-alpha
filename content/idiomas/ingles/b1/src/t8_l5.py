from alpha import *

TOPIC = "intermediario-t8"
LEX = ["keep"]

SENTENCES = [
    S("t8l5-s1", "What are your symptoms?", "Quais são os seus sintomas?"),
    S("t8l5-s2", "I've had a sore throat since Monday.", "Estou com dor de garganta desde segunda.", highlight=["I've had", "since"]),
    S("t8l5-s3", "I feel dizzy when I stand up.", "Fico tonto quando levanto."),
    S("t8l5-s4", "I keep sneezing, and my eyes hurt.", "Não paro de espirrar, e os meus olhos doem."),
    S("t8l5-s5", "I've got a rash on my arm, and it hurts.", "Estou com uma alergia no braço, e dói.", literal="Tenho uma erupção no braço, e ela dói."),
    S("t8l5-s6", "Are you allergic to anything?", "Você tem alergia a alguma coisa?"),
    S("t8l5-s7", "My ankle is still swollen.", "O meu tornozelo ainda está inchado."),
    S("t8l5-s8", "The doctor gave me a prescription for some pills.", "A médica me deu uma receita de uns comprimidos."),
    S("t8l5-s9", "Take the prescription to the pharmacy.", "Leve a receita à farmácia."),
    S("t8l5-s10", "Do you have health insurance?", "Você tem plano de saúde?"),
    S("t8l5-s11", "My copay is twenty-five dollars.", "A minha coparticipação é de vinte e cinco dólares.", tts="My copay is twenty-five dollars."),
    S("t8l5-s12", "The nurse will take some blood.", "A enfermeira vai tirar um pouco de sangue."),
    S("t8l5-s13", "We'll have the results on Friday.", "Teremos os resultados na sexta."),
    S("t8l5-s14", "It started three days ago, and it's getting worse.", "Começou há três dias e está piorando."),
    S("t8l5-s15", "How often should I take them?", "De quanto em quanto tempo devo tomá-los?"),
    S("t8l5-s16", "Take one pill twice a day, after meals.", "Tome um comprimido duas vezes por dia, depois das refeições."),
]

SITUATIONS = [
    SIT("t8l5-d1", "No consultório da Kate",
        "Segunda-feira, 17 de julho. O Rafa está com alergia há três dias. A Kate, esposa do Tom, é médica numa clínica perto do escritório dele.",
        [
            L("t8l5-d1-1", "kate", "Hi, Rafa! Tom told me you weren't feeling well. Did they ask for your insurance card at the front desk?", "Oi, Rafa! O Tom me contou que você não estava bem. Pediram a sua carteirinha do plano na recepção?"),
            L("t8l5-d1-2", "rafa", "Yes. And I paid the copay, twenty-five dollars.", "Sim. E paguei a coparticipação, vinte e cinco dólares.", tts="Yes. And I paid the copay, twenty-five dollars."),
            L("t8l5-d1-3", "kate", "Good. So, what are your symptoms?", "Ótimo. Então, quais são os seus sintomas?"),
            L("t8l5-d1-4", "rafa", "I keep sneezing, and my eyes hurt. And I've got a rash on my arm. It's red and it hurts.", "Não paro de espirrar, e os meus olhos doem. E estou com uma alergia no braço. Está vermelha e dói."),
            L("t8l5-d1-5", "kate", "When did it start?", "Quando começou?"),
            L("t8l5-d1-6", "rafa", "Three days ago. And it's getting worse.", "Há três dias. E está piorando."),
            L("t8l5-d1-7", "kate", "Are you allergic to anything?", "Você tem alergia a alguma coisa?"),
            L("t8l5-d1-8", "rafa", "Not that I know. But we have new plants in the office.", "Que eu saiba, não. Mas tem plantas novas no escritório."),
            L("t8l5-d1-9", "kate", "That might be it. I'll give you a prescription for some pills. Take one twice a day, after meals.", "Pode ser isso. Vou te dar uma receita de uns comprimidos. Tome um duas vezes por dia, depois das refeições."),
            L("t8l5-d1-10", "rafa", "How long should I take them?", "Por quanto tempo devo tomá-los?"),
            L("t8l5-d1-11", "kate", "For a week. And the nurse will take some blood. We'll have the results on Friday.", "Por uma semana. E a enfermeira vai tirar um pouco de sangue. Teremos os resultados na sexta."),
        ], 3),
    SIT("t8l5-d2", "Depois da consulta",
        "Logo depois, o Rafa sai da farmácia com os comprimidos e liga para a Bia.",
        [
            L("t8l5-d2-1", "bia", "So? What did Kate say?", "E aí? O que a Kate disse?"),
            L("t8l5-d2-2", "rafa", "She thinks it's the new plants in the office. She gave me a prescription.", "Ela acha que são as plantas novas do escritório. Ela me deu uma receita."),
            L("t8l5-d2-3", "bia", "Do you feel dizzy or anything?", "Você está tonto ou algo assim?"),
            L("t8l5-d2-4", "rafa", "No, just tired. The pills can make you tired, the pharmacist said.", "Não, só cansado. O farmacêutico disse que os comprimidos podem dar cansaço."),
            L("t8l5-d2-5", "bia", "Was it expensive?", "Foi caro?"),
            L("t8l5-d2-6", "rafa", "Only the copay. My insurance pays for the rest.", "Só a coparticipação. O meu plano paga o resto."),
            L("t8l5-d2-7", "bia", "Good. In Brazil I never paid for the doctor. Here everything is so different.", "Que bom. No Brasil eu nunca pagava médico no posto de saúde. Aqui é tudo tão diferente."),
            L("t8l5-d2-8", "rafa", "I know. But Kate was great. I already feel better.", "Pois é. Mas a Kate foi ótima. Já me sinto melhor."),
        ], 3),
]

VOCAB = [
    V("v3-symptom", "symptom", "sintoma", "substantivo", "ˈsɪmptəm", "t8l5-s1"),
    V("v3-throat", "throat", "garganta", "substantivo", "θroʊt", "t8l5-s2", note="*A sore throat* = dor de garganta."),
    V("v3-dizzy", "dizzy", "tonto", "adjetivo", "ˈdɪzi", "t8l5-s3"),
    V("v3-sneeze", "sneeze", "espirrar", "verbo", "sniːz", "t8l5-s4", note="Quando alguém espirra: *Bless you!* (= Saúde!)."),
    V("v3-rash", "rash", "vermelhidão, erupção na pele", "substantivo", "ræʃ", "t8l5-s5"),
    V("v3-allergic", "allergic", "alérgico", "adjetivo", "əˈlɝːdʒɪk", "t8l5-s6", note="*Allergic to* + coisa. Tônica no meio: \"a-LÉR-jic\"."),
    V("v3-swollen", "swollen", "inchado", "adjetivo", "ˈswoʊlən", "t8l5-s7"),
    V("v3-prescription", "prescription", "receita (médica)", "substantivo", "prɪˈskrɪpʃən", "t8l5-s8", note="Receita de bolo é *recipe*."),
    V("v3-insurance", "insurance", "seguro; plano de saúde", "substantivo", "ɪnˈʃʊrəns", "t8l5-s10", note="*Health insurance* = plano de saúde."),
    V("v3-copay", "copay", "coparticipação (valor fixo por consulta)", "substantivo", "ˈkoʊpeɪ", "t8l5-s11"),
    V("v3-blood", "blood", "sangue", "substantivo", "blʌd", "t8l5-s12", note="Pronúncia: \"BLÂD\"."),
    V("v3-result", "result", "resultado", "substantivo", "rɪˈzʌlt", "t8l5-s13"),
]

GRAMMAR = [
    G("g-sintomas", "Descrever sintomas no B1", 8, [
        T("No médico, você precisa dizer **o que sente**, **desde quando** e **se está piorando**:\n\n"
          "- *I've got / I have* + sintoma → *I've got a rash.*\n- *I feel* + adjetivo → *I feel dizzy.*\n"
          "- *My … hurts / is swollen* → *My ankle is still swollen.*\n- *I keep* + -ing (não paro de) → *I keep sneezing.*\n"
          "- **desde quando**: *I've had it since Monday* / *It started three days ago.*\n- **piorando**: *It's getting worse.*"),
        TB(["Pergunta do médico", "Resposta"],
           [["What are your symptoms?", "I've had a sore throat since Monday."], ["When did it start?", "Three days ago."],
            ["Are you allergic to anything?", "Not that I know."], ["How often should I take them?", "Twice a day, after meals."]]),
        EX("t8l5-s2"), EX("t8l5-s3"), EX("t8l5-s4"), EX("t8l5-s14"),
        WARN("✗ *I have a sore throat since Monday.* → ✓ *I've had a sore throat since Monday.*\n\n✗ *I'm allergic of cats.* → ✓ *I'm allergic to cats.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-sistema-saude", "O sistema de saúde americano", 4, [
        T("Nos EUA quase tudo passa pelo **health insurance**. Na consulta, você paga um valor fixo, o **copay**; o plano paga o resto. Com a **prescription**, você compra o remédio na *pharmacy*."),
        EX("t8l5-s10"), EX("t8l5-s11"), EX("t8l5-s8"), EX("t8l5-s9"),
        CULT("Não existe SUS nos EUA. Quem trabalha costuma ter *health insurance* pela empresa; sem plano, uma ida ao pronto-socorro pode custar milhares de dólares. Por isso, na recepção, a primeira pergunta é quase sempre pela carteirinha do plano."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete: \"Estou com dor de garganta desde segunda.\"", "I ___ a sore throat since Monday.", ["have had", "have", "had"], 0, "Desde quando, até agora: *present perfect*."),
    MC("e2", "grammar", "Complete: \"Não paro de espirrar.\"", "I keep ___.", ["sneezing", "sneeze", "to sneeze"], 0, "*Keep* + -ing."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I'm allergic to cats.", "I'm allergic of cats.", "I have allergic to cats."], 0, "*Allergic to*."),
    FB("e4", "grammar", "Complete: \"Está piorando.\"", "It's getting [[1]].", [["worse"]], "Piorar: *get worse*."),
    MC("e5", "grammar", "O médico pergunta *When did it start?*. Qual resposta combina?", "When did it start?", ["Three days ago.", "Twice a day.", "Since three days."], 0, "*Ago* para o passado."),
    MC("e6", "vocabulary", "O que é *a prescription*?", "The doctor gave me a prescription.", ["uma receita médica", "uma receita de bolo", "uma conta"], 0, "*Prescription* = receita médica."),
    MC("e7", "vocabulary", "O que é *copay*?", "My copay is twenty-five dollars.", ["o valor fixo que o paciente paga", "o salário do médico", "o preço do remédio"], 0, "*Copay* = coparticipação."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "I feel ___ when I stand up.", ["dizzy", "allergic", "swollen"], 0, "*Dizzy* = tonto."),
    ORD("e9", "Monte a frase: \"Você tem plano de saúde?\"", sentence="t8l5-s10", distractors=["has"]),
    LS("e10", "Qual frase você ouviu?", "t8l5-s16", "choose_text",
       ["Take one pill twice a day, after meals.", "Take two pills once a day, before meals.", "Take one pill three times a day."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t8l5-s13", "choose_translation",
       ["Teremos os resultados na sexta.", "Tivemos os resultados na sexta.", "Os resultados chegaram ontem."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l5-s7", "dictation", accept=["My ankle is still swollen."], use=P),
]

LESSON = lesson(
    "intermediario-t8-l5", TOPIC, "No consultório",
    "Como descrever sintomas no B1 (desde quando, piorando, keep + -ing), o vocabulário de exames e receitas e o sistema de saúde americano (insurance, copay).",
    ["Descrever sintomas, desde quando e se estão piorando", "Responder às perguntas do médico",
     "Entender receitas e posologia", "Entender insurance e copay"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
