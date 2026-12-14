from alpha import *

TOPIC = "intermediario-t9"
LEX = []

SENTENCES = [
    S("t9l5-s1", "Prices have gone up a lot this year.", "Os preços subiram muito este ano.", highlight=["gone up"]),
    S("t9l5-s2", "My rent is going up in September.", "O meu aluguel vai subir em setembro.", highlight=["going up"]),
    S("t9l5-s3", "I need to make a budget.", "Preciso fazer um orçamento."),
    S("t9l5-s4", "I opened a bank account when I arrived.", "Abri uma conta no banco quando cheguei."),
    S("t9l5-s5", "How much do you spend on bills every month?", "Quanto você gasta com contas todo mês?"),
    S("t9l5-s6", "Our expenses are higher than our income.", "As nossas despesas estão maiores que a nossa renda."),
    S("t9l5-s7", "She asked her boss for a raise.", "Ela pediu um aumento ao chefe."),
    S("t9l5-s8", "Inflation makes everything more expensive.", "A inflação deixa tudo mais caro."),
    S("t9l5-s9", "The bank pays a little interest on savings.", "O banco paga um pouco de juros na poupança."),
    S("t9l5-s10", "Can I pay with a debit card?", "Posso pagar com cartão de débito?"),
    S("t9l5-s11", "I need to withdraw some cash.", "Preciso sacar um pouco de dinheiro."),
    S("t9l5-s12", "Check your bank statement every month.", "Confira o seu extrato bancário todo mês."),
    S("t9l5-s13", "Can I have the check, please?", "Pode trazer a conta, por favor?"),
    S("t9l5-s14", "The electric bill came today.", "A conta de luz chegou hoje."),
    S("t9l5-s15", "The price of eggs went up again.", "O preço dos ovos subiu de novo."),
    S("t9l5-s16", "We need to spend less and save more.", "Precisamos gastar menos e economizar mais."),
]

SITUATIONS = [
    SIT("t9l5-d1", "O aluguel vai subir",
        "Segunda-feira, 14 de agosto. O Rafa recebeu uma carta do senhorio e conversa com a Bia à noite.",
        [
            L("t9l5-d1-1", "rafa", "Bad news. My rent is going up in September. A hundred dollars more.", "Má notícia. O meu aluguel vai subir em setembro. Cem dólares a mais.", tts="Bad news. My rent is going up in September. A hundred dollars more."),
            L("t9l5-d1-2", "bia", "A hundred? Everything is going up this year. The price of eggs went up again too.", "Cem? Tudo está subindo este ano. O preço dos ovos subiu de novo também."),
            L("t9l5-d1-3", "rafa", "It's inflation. I think I need to make a budget.", "É a inflação. Acho que preciso fazer um orçamento."),
            L("t9l5-d1-4", "bia", "Good idea. How much do you spend on bills every month?", "Boa ideia. Quanto você gasta com contas todo mês?"),
            L("t9l5-d1-5", "rafa", "I don't know exactly. I never check my bank statement.", "Não sei exatamente. Nunca confiro o meu extrato."),
            L("t9l5-d1-6", "bia", "Rafa! Check it every month. That's what I do.", "Rafa! Confere todo mês. É o que eu faço."),
            L("t9l5-d1-7", "rafa", "OK. The electric bill came today, and the internet bill is next week.", "Tá. A conta de luz chegou hoje, e a da internet é semana que vem."),
            L("t9l5-d1-8", "bia", "And you could ask your boss for a raise. You've worked there for more than four months, haven't you?", "E você podia pedir um aumento ao seu chefe. Você trabalha lá há mais de quatro meses, não é?"),
            L("t9l5-d1-9", "rafa", "Yes, since April. Maybe in October, after my first big project.", "Sim, desde abril. Talvez em outubro, depois do meu primeiro projeto grande."),
        ], 3),
    SIT("t9l5-d2", "No banco",
        "Quarta-feira, 16 de agosto. O Sam vai ao banco abrir uma conta para o food truck.",
        [
            L("t9l5-d2-1", "sam", "Hi. I'd like to open a bank account for my food truck.", "Oi. Eu gostaria de abrir uma conta para o meu food truck."),
            L("t9l5-d2-2", "linda", "Sam! I didn't know you were here. I'm just withdrawing some cash.", "Sam! Não sabia que você estava aqui. Só estou sacando um dinheiro."),
            L("t9l5-d2-3", "sam", "Hi, Linda! Yes, the truck opens at the end of the month. Our expenses are already so high.", "Oi, Linda! Sim, o food truck abre no fim do mês. As nossas despesas já estão tão altas."),
            L("t9l5-d2-4", "linda", "Make a budget for the first six months. And keep your savings in a different account.", "Faz um orçamento para os primeiros seis meses. E deixa a sua poupança numa conta separada."),
            L("t9l5-d2-5", "sam", "The bank pays only a little interest on savings, but it's something.", "O banco paga só um pouco de juros na poupança, mas já é alguma coisa."),
            L("t9l5-d2-6", "linda", "Exactly. And your customers can pay with a debit card, can't they?", "Exatamente. E os seus clientes podem pagar com cartão de débito, né?"),
            L("t9l5-d2-7", "sam", "Of course. Nobody pays with cash anymore!", "Claro. Ninguém mais paga em dinheiro!"),
        ], 3),
]

VOCAB = [
    V("v3-go-up", "go up", "subir, aumentar (preço)", "phrasal verb", "ˌɡoʊ ˈʌp", "t9l5-s1",
      note="O contrário é *go down*. Passado: *went up*; particípio: *gone up*.", tags=["phrasal-verb"]),
    V("v3-budget", "budget", "orçamento", "substantivo", "ˈbʌdʒɪt", "t9l5-s3"),
    V("v3-account", "account", "conta (bancária, de usuário)", "substantivo", "əˈkaʊnt", "t9l5-s4", note="A conta para pagar é *bill* (ou *check*, no restaurante)."),
    V("v3-expenses", "expenses", "despesas", "substantivo", "ɪkˈspensɪz", "t9l5-s6"),
    V("v3-income", "income", "renda", "substantivo", "ˈɪnkʌm", "t9l5-s6"),
    V("v3-raise", "raise", "aumento (de salário)", "substantivo", "reɪz", "t9l5-s7", note="No inglês britânico: *pay rise*."),
    V("v3-inflation", "inflation", "inflação", "substantivo", "ɪnˈfleɪʃən", "t9l5-s8"),
    V("v3-interest", "interest", "juros; interesse", "substantivo", "ˈɪntrəst", "t9l5-s9"),
    V("v3-debit-card", "debit card", "cartão de débito", "substantivo", "ˈdebɪt kɑːrd", "t9l5-s10", note="Cartão de crédito: *credit card*."),
    V("v3-withdraw", "withdraw", "sacar (dinheiro)", "verbo", "wɪðˈdrɔː", "t9l5-s11", note="O caixa eletrônico é o *ATM*."),
    V("v3-statement", "statement", "extrato (bancário)", "substantivo", "ˈsteɪtmənt", "t9l5-s12"),
]

GRAMMAR = [
    G("g-financas", "Finanças pessoais em inglês", 7, [
        T("Para falar do seu dinheiro no dia a dia:\n\n- **renda e gastos**: *income* (o que entra), *expenses* (o que sai), *budget* (o plano)\n"
          "- **banco**: *open an account*, *withdraw cash*, *check your statement*, *interest*\n- **preços mudando**: *go up* × *go down*, *inflation*, *a raise*"),
        TB(["Português", "Inglês"],
           [["subir de preço", "go up"], ["abrir uma conta", "open an account"], ["sacar dinheiro", "withdraw cash"],
            ["pedir um aumento", "ask for a raise"], ["gastar com", "spend on"]]),
        EX("t9l5-s1"), EX("t9l5-s2"), EX("t9l5-s5"), EX("t9l5-s6"),
        WARN("✗ *The prices went up of 10%.* → ✓ *The prices went up (by) 10%.*\n\n✗ *I spend a lot with bills.* → ✓ *I spend a lot on bills.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-bill-check", "bill × check (revisão)", 5, [
        T("Revisão do A2: no inglês americano, **bill** é a conta que chega em casa (*the electric bill*) e **check** é a conta do restaurante (*Can I have the check?*). "
          "E *check* também é verbo: *check your statement*."),
        EX("t9l5-s13"), EX("t9l5-s14"), EX("t9l5-s12"),
        CULT("Nos EUA, o aluguel costuma subir uma vez por ano, quando o contrato (*lease*) é renovado. O senhorio precisa avisar por escrito antes."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete: \"Os preços subiram muito este ano.\"", "Prices have ___ a lot this year.", ["gone up", "gone down", "go up"], 0, "Subir: *go up*; particípio *gone up*."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["I spend a lot on bills.", "I spend a lot with bills.", "I spend a lot in bills."], 0, "*Spend on*."),
    MC("e3", "grammar", "Complete a frase.", "Our expenses are higher than our ___.", ["income", "budget", "raise"], 0, "*Income* = renda."),
    FB("e4", "grammar", "Complete: \"O meu aluguel vai subir em setembro.\"", "My rent is going [[1]] in September.", [["up"]], "*Go up*."),
    MC("e5", "grammar", "No restaurante, o que você pede?", "Can I have the ___, please?", ["check", "bill of light", "statement"], 0, "Restaurante: *check*."),
    MC("e6", "vocabulary", "O que significa *withdraw cash*?", "I need to withdraw some cash.", ["sacar dinheiro", "depositar dinheiro", "trocar dinheiro"], 0, "*Withdraw* = sacar."),
    MC("e7", "vocabulary", "O que é *a raise*?", "She asked her boss for a raise.", ["um aumento de salário", "uma promoção de cargo", "um empréstimo"], 0, "*Raise* = aumento."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "I need to make a ___ for the next six months.", ["budget", "statement", "interest"], 0, "*Budget* = orçamento."),
    ORD("e9", "Monte a frase: \"Os preços subiram muito este ano.\"", sentence="t9l5-s1", distractors=["went"]),
    LS("e10", "Qual frase você ouviu?", "t9l5-s16", "choose_text",
       ["We need to spend less and save more.", "We need to spend more and save less.", "We don't need to save money."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l5-s8", "choose_translation",
       ["A inflação deixa tudo mais caro.", "A inflação deixa tudo mais barato.", "Os preços estão parados."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l5-s14", "dictation", accept=["The electric bill came today."], use=P),
]

LESSON = lesson(
    "intermediario-t9-l5", TOPIC, "Preços sobem",
    "Finanças pessoais (budget, income, expenses, account, interest), a revisão de bill × check e o phrasal verb go up.",
    ["Falar de renda, gastos e orçamento", "Resolver coisas no banco",
     "Revisar bill × check", "Usar go up para preços"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
