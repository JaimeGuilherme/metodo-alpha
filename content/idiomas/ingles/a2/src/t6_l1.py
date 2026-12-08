from alpha import *

TOPIC = "pre-intermediario-t6"
# present perfect: "'ve" libera I've/you've/we've/they've; have/has e o -ed já eram conhecidos
LEX = ["'ve", "haven't"]

SENTENCES = [
    S("t6l1-s1", "Have you ever stayed up all night?", "Você já ficou acordado a noite toda?", highlight=["Have you ever stayed up"]),
    S("t6l1-s2", "I've never tried ice skating.", "Eu nunca experimentei patinar no gelo.", highlight=["I've never tried"]),
    S("t6l1-s3", "Have you ever lived abroad?", "Você já morou no exterior?", highlight=["Have you ever lived"]),
    S("t6l1-s4", "Yes, I have. I've tried it two times.", "Já, sim. Já experimentei duas vezes.", highlight=["Yes, I have"]),
    S("t6l1-s5", "No, I haven't.", "Não, nunca.", highlight=["No, I haven't"]),
    S("t6l1-s6", "Helena has visited the United States two times.", "A Helena já visitou os Estados Unidos duas vezes.", highlight=["has visited"]),
    S("t6l1-s7", "Taste this pizza. It's very good!", "Prove esta pizza. Está muito boa!"),
    S("t6l1-s8", "I love camping in summer.", "Eu adoro acampar no verão."),
    S("t6l1-s9", "I want to fly to New York in November.", "Eu quero ir de avião para Nova York em novembro."),
    S("t6l1-s10", "Have you ever surfed in Brazil?", "Você já surfou no Brasil?", highlight=["Have you ever surfed"]),
    S("t6l1-s11", "I want to ride a horse one day.", "Quero andar a cavalo um dia."),
    S("t6l1-s12", "We danced all night at the party.", "Nós dançamos a noite toda na festa."),
    S("t6l1-s13", "Emma has never tasted meat.", "A Emma nunca provou carne.", highlight=["has never tasted"]),
]

SITUATIONS = [
    SIT("t6l1-d1", "O primeiro jantar",
        "Domingo, 2 de maio. A Helena, mãe da Bia, chegou ontem de Belo Horizonte. A Bia faz um jantar com o Rafa e a Emma, e a Helena treina o inglês.",
        [
            L("t6l1-d1-1", "emma", "Helena, have you ever visited the United States?", "Helena, você já visitou os Estados Unidos?"),
            L("t6l1-d1-2", "helena", "Yes, I have. I've visited Miami and Orlando. But I've never visited Chicago!", "Já, sim. Já visitei Miami e Orlando. Mas nunca tinha visitado Chicago!"),
            L("t6l1-d1-3", "rafa", "Have you ever tried Chicago pizza?", "Você já experimentou a pizza de Chicago?",
              note="O Rafa quase disse *Have you ever went…?* (✗). Depois de *have*, use o particípio: *Have you ever tried…?* / *Have you ever been…?*"),
            L("t6l1-d1-4", "helena", "No, I haven't.", "Não, nunca."),
            L("t6l1-d1-5", "bia", "Taste this pizza. It's very good!", "Prova esta pizza. Está muito boa!"),
            L("t6l1-d1-6", "helena", "Wow! It's wonderful! Emma, have you ever lived abroad?", "Nossa! É maravilhosa! Emma, você já morou no exterior?"),
            L("t6l1-d1-7", "emma", "No, I haven't. But I've traveled to Mexico with Sam.", "Não, nunca. Mas já viajei para o México com o Sam."),
            L("t6l1-d1-8", "helena", "And Bia? Has she learned a lot in Chicago?", "E a Bia? Ela aprendeu muito em Chicago?"),
            L("t6l1-d1-9", "rafa", "Yes! She has started ice skating!", "Aprendeu! Ela começou a patinar no gelo!"),
            L("t6l1-d1-10", "bia", "Only one time! I've never tried again.", "Só uma vez! Nunca mais tentei."),
        ], 3),
    SIT("t6l1-d2", "A noite toda",
        "Depois do jantar, a Emma e o Rafa conversam enquanto lavam a louça.",
        [
            L("t6l1-d2-1", "rafa", "Emma, have you ever stayed up all night?", "Emma, você já ficou acordada a noite toda?"),
            L("t6l1-d2-2", "emma", "Yes, I have. We danced all night at Sam's party in Mexico!", "Já! A gente dançou a noite toda na festa do Sam no México!"),
            L("t6l1-d2-3", "rafa", "Have you ever surfed?", "Você já surfou?"),
            L("t6l1-d2-4", "emma", "No, I haven't. But I love camping in summer.", "Não, nunca. Mas eu adoro acampar no verão."),
            L("t6l1-d2-5", "rafa", "I've never tried camping. But I want to ride a horse one day.", "Eu nunca acampei. Mas quero andar a cavalo um dia."),
        ], 2),
]

VOCAB = [
    V("v2-stay-up", "stay up", "ficar acordado (até tarde)", "phrasal verb", "ˌsteɪ ˈʌp", "t6l1-s1",
      note="Item 33 da trilha. *Stay up late* = ficar acordado até tarde. Não confunda com *wake up* (acordar) e *get up* (levantar).", tags=["phrasal-verb"]),
    V("v2-taste", "taste", "provar (comida); ter gosto de", "verbo", "teɪst", "t6l1-s7", note="*Taste this!* = prova isto! *It tastes good* = tem um gosto bom."),
    V("v2-ice-skating", "ice skating", "patinação no gelo", "substantivo", "ˈaɪs ˌskeɪtɪŋ", "t6l1-s2",
      note="*Go ice skating* = ir patinar. No inverno, Chicago monta pistas grátis no centro."),
    V("v2-camping", "camping", "acampar, acampamento", "substantivo", "ˈkæmpɪŋ", "t6l1-s8",
      note="*Go camping* = acampar. Em inglês, *camping* não é o lugar: o lugar é *campground*."),
    V("v2-all-night", "all night", "a noite toda", "expressão", "ˌɔːl ˈnaɪt", "t6l1-s12", note="Sem *the*: *all night*, *all day*."),
    V("v2-abroad", "abroad", "no exterior, para o exterior", "advérbio", "əˈbrɔːd", "t6l1-s3", note="Sem preposição: *live abroad*, *travel abroad*."),
    V("v2-fly", "fly", "voar; ir de avião", "verbo", "flaɪ", "t6l1-s9", note="Irregular: *fly – flew – flown* (o particípio vem na próxima lição)."),
    V("v2-surf", "surf", "surfar", "verbo", "sɝːf", "t6l1-s10", note="Regular: *surfed*. *Surf the internet* = navegar na internet."),
    V("v2-horse", "horse", "cavalo", "substantivo", "hɔːrs", "t6l1-s11", note="*Ride a horse* = andar a cavalo."),
]

GRAMMAR = [
    G("g-pp-ever-never", "Present perfect: Have you ever…? I've never…", 8, [
        T("O **present perfect** fala de **experiências** na vida, sem dizer quando:\n\n"
          "- **have / has** + **particípio**. Nos verbos regulares, o particípio é igual ao passado: *visit → visited*, *try → tried*.\n"
          "- *I/you/we/they* **have** (*'ve*); *he/she/it* **has** (*'s*).\n\n"
          "Para perguntar sobre a vida toda, use **ever** (alguma vez): *Have you ever lived abroad?*\n\n"
          "Para dizer \"nunca\", use **never**, que já é negativo: *I've never tried ice skating.*"),
        TB(["Forma", "Exemplo"],
           [["afirmativa", "She has visited the United States."], ["negativa", "I haven't tried it. / I've never tried it."],
            ["pergunta", "Have you ever lived abroad?"], ["respostas curtas", "Yes, I have. / No, I haven't."]]),
        PAT("Pergunta", "Have / Has", "<sujeito>", "ever", "<particípio>", "<resto>"),
        EX("t6l1-s3"), EX("t6l1-s2"), EX("t6l1-s6"), EX("t6l1-s13"),
        WARN("✗ *Have you ever went…?* → ✓ *Have you ever been…?* / *Have you ever tried…?*\n\n✗ *I haven't never…* → ✓ *I've never…*"),
        TIP("*I've* /aɪv/ é fraco e curto, quase \"áiv\". Na resposta curta, a forma é cheia: *Yes, I have* (nunca *Yes, I've*)."),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-did-you-ever", "Did you ever…? no americano", 3, [
        T("No inglês americano do dia a dia, muita gente pergunta *Did you ever…?* no lugar de *Have you ever…?*. Você vai ouvir as duas formas; nas provas e na escrita, prefira **Have you ever…?**"),
        EX("t6l1-s1"), EX("t6l1-s10"),
        CULT("Pizza de Chicago (*deep dish*) é alta, assada numa forma funda, com o molho de tomate por cima do queijo. Turista que visita a cidade sempre ouve a pergunta: *Have you ever tried Chicago pizza?*"),
    ], practice=["e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a pergunta.", "___ you ever lived abroad?", ["Have", "Has", "Did have"], 0, "*You* + **have**."),
    MC("e2", "grammar", "Complete.", "Helena ___ visited the United States two times.", ["has", "have", "is"], 0, "*He/she* + **has**."),
    FB("e3", "grammar", "Complete com o particípio de *try*.", "I've never [[1]] ice skating.", [["tried"]], "Regular: *try → tried*."),
    MC("e4", "grammar", "Responda que nunca fez.", "Have you ever surfed?", ["No, I haven't.", "No, I didn't.", "No, I haven't never."], 0, "Resposta curta: *No, I haven't*."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Have you ever tried Chicago pizza?", "Have you ever try Chicago pizza?", "Have you ever went to Chicago?"], 0, "*Have* + particípio."),
    MC("e6", "grammar", "Qual pergunta é a mais indicada para provas?", "Pergunte se a pessoa já surfou.",
       ["Have you ever surfed?", "Do you ever surfed?", "Are you ever surfed?"], 0, "Experiência: *Have you ever…?*"),
    MC("e7", "vocabulary", "O que significa *stay up*?", "Have you ever stayed up all night?", ["ficar acordado", "levantar cedo", "ficar em casa"], 0,
       "*Stay up* = ficar acordado."),
    MC("e8", "vocabulary", "Complete: \"morar no exterior\".", "Have you ever lived ___?", ["abroad", "in abroad", "to abroad"], 0, "*Abroad* não leva preposição."),
    MC("e9", "vocabulary", "O que significa *taste*?", "Taste this pizza. It's very good!", ["provar", "pegar", "cortar"], 0, "*Taste* = provar comida."),
    ORD("e10", "Monte a frase: \"Eu nunca experimentei patinar no gelo.\"", sentence="t6l1-s2", distractors=["ever"]),
    LS("e11", "Qual frase você ouviu?", "t6l1-s13", "choose_text", ["Emma has never tasted meat.", "Emma has ever tasted meat.", "Emma never tastes meat."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l1-s1", "dictation", accept=["Have you ever stayed up all night?"], use=P),
]

LESSON = lesson(
    "pre-intermediario-t6-l1", TOPIC, "Você já…?",
    "Present perfect para experiências: have/has + particípio regular, Have you ever…? e I've never…; respostas curtas; e o phrasal verb stay up.",
    ["Perguntar sobre experiências com Have you ever…?", "Dizer que nunca fez algo com never",
     "Usar have e has com o particípio regular", "Usar stay up"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
