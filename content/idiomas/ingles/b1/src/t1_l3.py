from alpha import *

TOPIC = "intermediario-t1"
LEX = ["given"]

SENTENCES = [
    S("t1l3-s1", "Linda has been writing a book since January.", "A Linda está escrevendo um livro desde janeiro.", highlight=["has been writing"]),
    S("t1l3-s2", "She has written three chapters so far.", "Ela escreveu três capítulos até agora.", highlight=["has written", "so far"],
      note="Quantidade pronta (*three chapters*) pede o *present perfect* simples."),
    S("t1l3-s3", "How many pages have you written?", "Quantas páginas você escreveu?", highlight=["How many", "have you written"]),
    S("t1l3-s4", "I've written fifty pages, but it's only a draft.", "Escrevi cinquenta páginas, mas é só um rascunho."),
    S("t1l3-s5", "How long have you been writing?", "Há quanto tempo você está escrevendo?", highlight=["How long", "have you been writing"]),
    S("t1l3-s6", "Bia has finished four tasks this morning.", "A Bia terminou quatro tarefas hoje de manhã."),
    S("t1l3-s7", "Sorry, my hands are dirty. I've been painting the kitchen.", "Desculpa, as minhas mãos estão sujas. Eu estava pintando a cozinha.",
      highlight=["'ve been painting"], note="A atividade explica as mãos sujas, e talvez a cozinha nem esteja pronta."),
    S("t1l3-s8", "I've painted the kitchen. Do you like the new color?", "Pintei a cozinha. Você gostou da cor nova?", highlight=["'ve painted"],
      note="O trabalho está **pronto**: o resultado é a cozinha pintada."),
    S("t1l3-s9", "Rafa has given up candy, and he feels great.", "O Rafa largou os doces e está se sentindo ótimo.", highlight=["has given up"]),
    S("t1l3-s10", "Don't give up! You can do it.", "Não desista! Você consegue."),
    S("t1l3-s11", "My goal is to finish the book by June.", "A minha meta é terminar o livro até junho."),
    S("t1l3-s12", "I've known Sam for two years.", "Eu conheço o Sam há dois anos.", highlight=["'ve known"],
      note="*Know* é verbo de estado: nunca *I've been knowing*."),
    S("t1l3-s13", "Linda wants to publish her book next year.", "A Linda quer publicar o livro dela no ano que vem."),
    S("t1l3-s14", "Can you edit my draft this weekend?", "Você pode revisar o meu rascunho neste fim de semana?"),
    S("t1l3-s15", "We've achieved a lot this month.", "Nós conquistamos muita coisa este mês."),
    S("t1l3-s16", "Have you fixed your bike yet?", "Você já consertou a sua bicicleta?"),
]

SITUATIONS = [
    SIT("t1l3-d1", "O livro da Linda",
        "Domingo, 16 de janeiro. A Bia encontra a Linda na portaria, com uma pasta cheia de papéis.",
        [
            L("t1l3-d1-1", "bia", "Hi, Linda! What's all that paper?", "Oi, Linda! O que é toda essa papelada?"),
            L("t1l3-d1-2", "linda", "It's my book! I've been writing my memories of Brooklyn.", "É o meu livro! Eu ando escrevendo as minhas memórias do Brooklyn."),
            L("t1l3-d1-3", "bia", "That's wonderful! How long have you been writing?", "Que maravilha! Há quanto tempo você está escrevendo?"),
            L("t1l3-d1-4", "linda", "Since New Year's Eve. It was my resolution.", "Desde a véspera de Ano-Novo. Foi a minha resolução."),
            L("t1l3-d1-5", "bia", "And how many chapters have you written?", "E quantos capítulos você escreveu?"),
            L("t1l3-d1-6", "linda", "Three so far. But it's only a draft.", "Três até agora. Mas é só um rascunho."),
            L("t1l3-d1-7", "bia", "Can I read it? I can help you edit it.", "Posso ler? Eu posso te ajudar a revisar."),
            L("t1l3-d1-8", "linda", "Really? Thank you, Bia! My goal is to finish it by June.", "Sério? Obrigada, Bia! A minha meta é terminar até junho."),
        ], 3),
    SIT("t1l3-d2", "Na academia",
        "Quarta-feira, 19 de janeiro. O Rafa encontra a Emma na academia, às sete da manhã.",
        [
            L("t1l3-d2-1", "emma", "Rafa! At the gym at seven in the morning?", "Rafa! Na academia às sete da manhã?"),
            L("t1l3-d2-2", "rafa", "Yes! I've been here every morning this week.", "Sim! Eu vim todas as manhãs esta semana."),
            L("t1l3-d2-3", "emma", "Great! How many times have you been here this month?", "Ótimo! Quantas vezes você veio aqui este mês?"),
            L("t1l3-d2-4", "rafa", "Ten times. And I've given up candy.", "Dez vezes. E eu larguei os doces."),
            L("t1l3-d2-5", "emma", "Wow! How do you feel?", "Uau! Como você está se sentindo?"),
            L("t1l3-d2-6", "rafa", "Tired! I've been running for forty minutes.", "Cansado! Estou correndo há quarenta minutos."),
            L("t1l3-d2-7", "emma", "Don't give up! You can do it.", "Não desiste! Você consegue."),
            L("t1l3-d2-8", "rafa", "Thanks! We've achieved a lot this month, right?", "Valeu! A gente conquistou muita coisa este mês, né?"),
        ], 3),
]

VOCAB = [
    V("v3-give-up", "give up", "desistir; largar (um hábito)", "phrasal verb", "ˌɡɪv ˈʌp", "t1l3-s9",
      note="Sem objeto: *Don't give up!* (não desista). Com objeto: *give up candy*. Com verbo, -ing: *give up eating sugar*.",
      tags=["phrasal-verb"]),
    V("v3-chapter", "chapter", "capítulo", "substantivo", "ˈtʃæptɚ", "t1l3-s2"),
    V("v3-page", "page", "página", "substantivo", "peɪdʒ", "t1l3-s3", note="*On page ten* (na página dez), com *on*."),
    V("v3-draft", "draft", "rascunho", "substantivo", "dræft", "t1l3-s4", note="*The first draft* = a primeira versão."),
    V("v3-task", "task", "tarefa", "substantivo", "tæsk", "t1l3-s6", note="Mais formal que *job* ou *thing to do*. Lição de casa é *homework*."),
    V("v3-goal", "goal", "meta, objetivo; gol", "substantivo", "ɡoʊl", "t1l3-s11", note="*My goal is to…* (minha meta é…). No futebol, *goal* é o gol."),
    V("v3-so-far", "so far", "até agora", "expressão", "ˌsoʊ ˈfɑːr", "t1l3-s2", note="Pede o *present perfect*: *So far, I've written three chapters*."),
    V("v3-achieve", "achieve", "conquistar, alcançar", "verbo", "əˈtʃiːv", "t1l3-s15", note="*Achieve a goal* = alcançar uma meta."),
    V("v3-edit", "edit", "revisar, editar", "verbo", "ˈedɪt", "t1l3-s14"),
    V("v3-publish", "publish", "publicar", "verbo", "ˈpʌblɪʃ", "t1l3-s13"),
    V("v3-fix", "fix", "consertar; resolver", "verbo", "fɪks", "t1l3-s16", note="Informal e muito comum: *fix a bike*, *fix a problem*."),
]

GRAMMAR = [
    G("g-pp-simples-continuo", "Já fiz × venho fazendo", 7, [
        T("Os dois *present perfects* ligam o passado ao agora, mas olham para coisas diferentes:\n\n"
          "- **simples** (*have written*): o **resultado** ou a **quantidade** pronta. Pergunta típica: *How many…?*\n"
          "- **contínuo** (*have been writing*): a **atividade** e a **duração**. Pergunta típica: *How long…?*"),
        TB(["Foco", "Forma", "Exemplo"],
           [["quantidade, resultado", "have + particípio", "She has written three chapters."],
            ["duração, atividade", "have been + -ing", "She has been writing since January."],
            ["trabalho pronto", "have + particípio", "I've painted the kitchen."],
            ["atividade que explica algo", "have been + -ing", "I've been painting. My hands are dirty."]]),
        EX("t1l3-s1"), EX("t1l3-s2"), EX("t1l3-s3"), EX("t1l3-s5"),
        WARN("✗ *She has been writing three chapters.* → ✓ *She has written three chapters.*\n\n"
             "Com número de coisas prontas (*three chapters*, *fifty pages*, *ten times*), use o simples."),
        TIP("Particípios irregulares desta lição: *write → written*, *give → given*, *know → known*. *Rafa has given up candy.*"),
    ], practice=["e1", "e2", "e3", "e9"], variations=[
        VAR("var-pp-ppc", "Resultado × atividade", "Foco", [
            ("atividade (contínuo)", "t1l3-s1"), ("quantidade (simples)", "t1l3-s2"),
            ("atividade com prova visível", "t1l3-s7"), ("trabalho pronto", "t1l3-s8")]),
    ]),
    G("g-verbos-estado", "Verbos de estado: sempre no simples", 5, [
        T("Alguns verbos falam de **estados** (o que você sabe, sente, quer ou tem), não de ações. Eles não vão para o -ing, nem no *present perfect continuous*:\n\n"
          "*know, like, love, hate, want, need, believe, understand, remember, prefer, mean, own, belong*.\n\n"
          "Com eles, a duração vai no *present perfect* simples: *I've known Sam for two years.*"),
        EX("t1l3-s12"),
        WARN("✗ *I've been knowing Sam for two years.* → ✓ *I've known Sam for two years.*\n\n✗ *I've been wanting this job for ages.* soa estranho no B1: prefira ✓ *I've wanted this job for ages.*"),
        CULT("Nos EUA, *How many times have you…?* é comum em conversas sobre conquistas: *How many marathons have you run?* A resposta curta já basta: *Three!*"),
    ], practice=["e4", "e5"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "She ___ three chapters so far.",
       ["has written", "has been writing", "is writing"], 0, "Quantidade pronta (*three chapters*): *present perfect* simples."),
    MC("e2", "grammar", "Complete a frase.", "Linda ___ a book since January.",
       ["has been writing", "has written", "writes"], 0, "Duração com *since*, atividade em andamento: *has been writing*."),
    MC("e3", "grammar", "Qual pergunta combina com a resposta *Fifty pages*?", "___ have you written?",
       ["How many pages", "How long", "How much time"], 0, "*How many…?* pergunta a quantidade pronta."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I've known Sam for two years.", "I've been knowing Sam for two years.", "I know Sam for two years."], 0,
       "*Know* é verbo de estado: *present perfect* simples com *for*."),
    FB("e5", "grammar", "Complete: \"O Rafa largou os doces.\"", "Rafa has [[1]] up candy.", [["given"]],
       "O particípio de *give* é **given**."),
    MC("e6", "vocabulary", "O que significa *Don't give up!*?", "Don't give up! You can do it.",
       ["Não desista!", "Não levante!", "Não devolva!"], 0, "*Give up* = desistir."),
    MC("e7", "vocabulary", "Complete com a expressão certa.", "She has written three chapters ___.",
       ["so far", "for ages", "lately"], 0, "*So far* = até agora."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "I've written fifty pages, but it's only a ___.",
       ["draft", "goal", "task"], 0, "*Draft* = rascunho."),
    ORD("e9", "Monte a pergunta: \"Há quanto tempo você está escrevendo?\"", sentence="t1l3-s5", distractors=["many"]),
    LS("e10", "Qual frase você ouviu?", "t1l3-s8", "choose_text",
       ["I've painted the kitchen. Do you like the new color?", "I've been painting the kitchen. Do you like the new color?",
        "I painted the kitchen. Did you like the new color?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t1l3-s11", "choose_translation",
       ["A minha meta é terminar o livro até junho.", "A minha meta é começar o livro em junho.", "Eu terminei o livro em junho."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t1l3-s10", "dictation", accept=["Don't give up! You can do it."], use=P),
]

LESSON = lesson(
    "intermediario-t1-l3", TOPIC, "Já fiz × venho fazendo",
    "Present perfect simples (resultado, quantidade) × contínuo (duração, atividade), How many × How long e os verbos de estado.",
    ["Escolher entre have written e have been writing", "Perguntar How many…? e How long…?",
     "Usar os verbos de estado sem -ing", "Falar de metas, tarefas e conquistas"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
