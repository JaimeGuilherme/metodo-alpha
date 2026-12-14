from alpha import *

TOPIC = "intermediario-t12"
LEX = []

SENTENCES = [
    S("t12l3-s1", "I'll call you as soon as I arrive.", "Te ligo assim que eu chegar.", highlight=["as soon as I arrive"]),
    S("t12l3-s2", "We'll start when everybody gets here.", "A gente começa quando todo mundo chegar.", highlight=["when everybody gets"]),
    S("t12l3-s3", "Wash your hands before you eat.", "Lave as mãos antes de comer.", highlight=["before you eat"]),
    S("t12l3-s4", "We'll stay until the work is done.", "A gente fica até o trabalho terminar.", highlight=["until the work is"]),
    S("t12l3-s5", "Take an umbrella in case it rains.", "Leva um guarda-chuva caso chova.", highlight=["in case it rains"]),
    S("t12l3-s6", "Bring some snacks in case people get hungry.", "Traz uns lanches caso as pessoas fiquem com fome.", highlight=["in case people get"]),
    S("t12l3-s7", "After we finish, we'll have lunch together.", "Depois que a gente terminar, vamos almoçar juntos.", highlight=["After we finish"]),
    S("t12l3-s8", "Don't forget the sunscreen.", "Não esquece o protetor solar."),
    S("t12l3-s9", "We need more volunteers for Saturday.", "Precisamos de mais voluntários para sábado."),
    S("t12l3-s10", "Bring your own tools if you have them.", "Traga as suas próprias ferramentas, se tiver."),
    S("t12l3-s11", "Don't plant the seeds too deep.", "Não plante as sementes fundo demais."),
    S("t12l3-s12", "This soil is very good for tomatoes.", "Esta terra é muito boa para tomate."),
    S("t12l3-s13", "We bought supplies for the whole day.", "Compramos suprimentos para o dia inteiro."),
    S("t12l3-s14", "It's always good to plan ahead.", "É sempre bom planejar com antecedência."),
    S("t12l3-s15", "We need to prepare everything by Friday.", "Precisamos preparar tudo até sexta."),
    S("t12l3-s16", "As soon as the garden is ready, we'll have a party.", "Assim que a horta estiver pronta, vamos fazer uma festa.", highlight=["As soon as the garden is"]),
]

SITUATIONS = [
    SIT("t12l3-d1", "Planejando a horta",
        "Sexta-feira, 13 de outubro. A Emma conseguiu um terreno vazio perto da casa da Linda para uma horta comunitária. Ela planeja o dia da plantação com a Bia.",
        [
            L("t12l3-d1-1", "emma", "OK, the big day is Saturday the twenty-first. We need more volunteers.", "Bom, o grande dia é sábado, dia vinte e um. Precisamos de mais voluntários.", tts="OK, the big day is Saturday the twenty first. We need more volunteers."),
            L("t12l3-d1-2", "bia", "I'll ask the people at work as soon as I get to the office on Monday.", "Vou perguntar para o pessoal do trabalho assim que eu chegar no escritório na segunda."),
            L("t12l3-d1-3", "emma", "Great. Tell them to bring their own tools if they have them.", "Ótimo. Diz para trazerem as próprias ferramentas, se tiverem."),
            L("t12l3-d1-4", "bia", "And what about food? People will work all morning.", "E a comida? As pessoas vão trabalhar a manhã inteira."),
            L("t12l3-d1-5", "emma", "Sam will bring tacos. And let's buy some snacks in case people get hungry early.", "O Sam vai trazer tacos. E vamos comprar uns lanches caso o pessoal fique com fome cedo."),
            L("t12l3-d1-6", "bia", "And sunscreen, in case it's sunny. And an umbrella in case it rains!", "E protetor solar, caso faça sol. E guarda-chuva caso chova!"),
            L("t12l3-d1-7", "emma", "You plan ahead like me! We'll start when everybody gets there, at nine.", "Você planeja com antecedência como eu! A gente começa quando todo mundo chegar, às nove.", tts="You plan ahead like me! We'll start when everybody gets there, at nine."),
            L("t12l3-d1-8", "bia", "Perfect. And after we finish, we'll have a surprise for you.", "Perfeito. E depois que a gente terminar, vamos ter uma surpresa para você."),
            L("t12l3-d1-9", "emma", "A surprise? Oh no. Is it because of my birthday?", "Uma surpresa? Ah, não. É por causa do meu aniversário?"),
        ], 3),
    SIT("t12l3-d2", "Sementes e terra",
        "Terça-feira, 17 de outubro. A Linda, que cuida do jardim há trinta anos, dá dicas ao Tom.",
        [
            L("t12l3-d2-1", "tom", "Linda, Emma asked me to buy the seeds. What do we need?", "Linda, a Emma me pediu para comprar as sementes. Do que a gente precisa?"),
            L("t12l3-d2-2", "linda", "Tomatoes, beans and some flowers. Is the soil ready?", "Tomate, feijão e algumas flores. A terra está pronta?"),
            L("t12l3-d2-3", "tom", "Not yet. The soil will arrive on Friday.", "Ainda não. A terra vai chegar na sexta."),
            L("t12l3-d2-4", "linda", "Then we need to prepare everything by Friday night. Don't plant the seeds too deep.", "Então precisamos preparar tudo até sexta à noite. Não plante as sementes fundo demais."),
            L("t12l3-d2-5", "tom", "And when will the tomatoes be ready?", "E quando os tomates vão ficar prontos?"),
            L("t12l3-d2-6", "linda", "Not until next summer, dear. In October, it's better to plant flowers and wait.", "Só no verão que vem, querido. Em outubro, é melhor plantar flores e esperar."),
            L("t12l3-d2-7", "tom", "OK. I'll text you as soon as I find the seeds.", "Tá. Te mando mensagem assim que eu achar as sementes."),
        ], 3),
]

VOCAB = [
    V("v3-in-case", "in case", "caso, para o caso de", "expressão", "ɪn ˈkeɪs", "t12l3-s5", note="*In case* + presente: *in case it rains* (não *in case it will rain*)."),
    V("v3-sunscreen", "sunscreen", "protetor solar", "substantivo", "ˈsʌnskriːn", "t12l3-s8"),
    V("v3-volunteer", "volunteer", "voluntário", "substantivo", "ˌvɑːlənˈtɪr", "t12l3-s9", note="Também verbo: *volunteer at the garden*."),
    V("v3-seed", "seed", "semente", "substantivo", "siːd", "t12l3-s11"),
    V("v3-soil", "soil", "terra, solo", "substantivo", "sɔɪl", "t12l3-s12"),
    V("v3-supplies", "supplies", "suprimentos, materiais", "substantivo", "səˈplaɪz", "t12l3-s13"),
    V("v3-ahead", "ahead", "à frente, com antecedência", "advérbio", "əˈhed", "t12l3-s14", note="*Plan ahead* = planejar com antecedência."),
    V("v3-prepare", "prepare", "preparar", "verbo", "prɪˈper", "t12l3-s15"),
    V("v3-snack", "snack", "lanche, petisco", "substantivo", "snæk", "t12l3-s6"),
]

GRAMMAR = [
    G("g-oracoes-tempo", "Orações de tempo e in case", 10, [
        T("Depois de **when, as soon as, before, after, until** e **in case**, use o **presente** mesmo falando do futuro. O *will* fica só na outra parte da frase."),
        TB(["Conector", "Sentido", "Exemplo"],
           [["when", "quando", "We'll start when everybody gets here."], ["as soon as", "assim que", "I'll call you as soon as I arrive."],
            ["before / after", "antes / depois que", "After we finish, we'll have lunch."], ["until", "até que", "We'll stay until the work is done."],
            ["in case", "caso (por precaução)", "Take an umbrella in case it rains."]]),
        EX("t12l3-s1"), EX("t12l3-s2"), EX("t12l3-s4"), EX("t12l3-s5"), EX("t12l3-s6"), EX("t12l3-s16"),
        WARN("✗ *I'll call you as soon as I will arrive.* → ✓ *I'll call you as soon as I arrive.*\n\n✗ *Take an umbrella in case it will rain.* → ✓ *in case it rains*\n\n"
             "*In case* ≠ *if*: *Take an umbrella in case it rains* (leve de qualquer jeito, por precaução). *Take an umbrella if it rains* (só se chover)."),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-horta", "Planejar e preparar", 4, [
        T("Na horta: *seeds* (sementes), *soil* (terra), *tools* (ferramentas), *volunteers* (voluntários). *Plan ahead* = planejar com antecedência."),
        EX("t12l3-s9"), EX("t12l3-s10"), EX("t12l3-s14"), EX("t12l3-s15"),
        CULT("Hortas comunitárias (*community gardens*) são comuns em Chicago: terrenos vazios viram canteiros que os vizinhos cuidam juntos, muitas vezes com voluntários nos fins de semana."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I'll call you as soon as I ___.", ["arrive", "will arrive", "arrived"], 0, "Depois de *as soon as*: presente."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Take an umbrella in case it rains.", "Take an umbrella in case it will rain.", "Take an umbrella in case of it rains."], 0, "*In case* + presente."),
    MC("e3", "grammar", "Complete a frase.", "We'll start ___ everybody gets here.", ["when", "in case", "until"], 0, "*When* = quando."),
    FB("e4", "grammar", "Complete: \"A gente fica até o trabalho terminar.\"", "We'll stay [[1]] the work is done.", [["until"]], "*Until* = até que."),
    MC("e5", "grammar", "Você leva lanches por precaução.", "Bring some snacks ___ people get hungry.", ["in case", "as soon as", "after"], 0, "Precaução: *in case*."),
    MC("e6", "vocabulary", "O que é *sunscreen*?", "Don't forget the sunscreen.", ["protetor solar", "guarda-chuva", "chapéu"], 0, "*Sunscreen* = protetor solar."),
    MC("e7", "vocabulary", "O que são *seeds*?", "Don't plant the seeds too deep.", ["sementes", "ferramentas", "flores"], 0, "*Seed* = semente."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "We need more ___ for Saturday.", ["volunteers", "tools", "soil"], 0, "*Volunteer* = voluntário."),
    ORD("e9", "Monte a frase: \"Te ligo assim que eu chegar.\"", sentence="t12l3-s1", distractors=["will"]),
    LS("e10", "Qual frase você ouviu?", "t12l3-s16", "choose_text",
       ["As soon as the garden is ready, we'll have a party.", "As soon as the garden was ready, we had a party.", "When the party is ready, we'll go to the garden."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t12l3-s14", "choose_translation",
       ["É sempre bom planejar com antecedência.", "Nunca é bom planejar demais.", "É sempre bom trabalhar na horta."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t12l3-s3", "dictation", accept=["Wash your hands before you eat."], use=P),
]

LESSON = lesson(
    "intermediario-t12-l3", TOPIC, "Assim que…",
    "Orações de tempo com when, as soon as, before, after e until (presente com sentido de futuro), in case para precaução e o vocabulário de planejamento e jardinagem.",
    ["Usar o presente depois de when, as soon as e until", "Diferenciar in case e if",
     "Planejar um evento", "Falar de horta e jardinagem"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
