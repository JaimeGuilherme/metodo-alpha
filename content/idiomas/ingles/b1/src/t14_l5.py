from alpha import *

TOPIC = "intermediario-t14"
LEX = []

SENTENCES = [
    S("t14l5-s1", "In my opinion, the city should spend more on safety.", "Na minha opinião, a cidade deveria gastar mais com segurança."),
    S("t14l5-s2", "I see your point. However, taxes are already high.", "Entendo o seu ponto. No entanto, os impostos já são altos."),
    S("t14l5-s3", "Although I agree with you, I think it's too expensive.", "Embora eu concorde com você, acho caro demais."),
    S("t14l5-s4", "Sorry to interrupt, but dinner is ready.", "Desculpa interromper, mas o jantar está pronto."),
    S("t14l5-s5", "Good manners are important at the table.", "Boas maneiras são importantes à mesa."),
    S("t14l5-s6", "Table etiquette is different in every country.", "A etiqueta à mesa é diferente em cada país."),
    S("t14l5-s7", "Linda was a wonderful host.", "A Linda foi uma anfitriã maravilhosa."),
    S("t14l5-s8", "Put your napkin on your legs, not on the table.", "Coloque o guardanapo no colo, não na mesa."),
    S("t14l5-s9", "Let's make a toast to Linda!", "Vamos fazer um brinde à Linda!"),
    S("t14l5-s10", "Don't put your elbows on the table.", "Não coloque os cotovelos na mesa."),
    S("t14l5-s11", "My father says we shouldn't talk about politics at dinner.", "O meu pai diz que a gente não deveria falar de política no jantar."),
    S("t14l5-s12", "Who do you think will win the election?", "Quem você acha que vai ganhar a eleição?"),
    S("t14l5-s13", "The new park will be paid for with our taxes.", "O parque novo vai ser pago com os nossos impostos."),
    S("t14l5-s14", "What's for dessert?", "O que tem de sobremesa?"),
    S("t14l5-s15", "Safety on the trains is better than last year.", "A segurança nos trens está melhor que no ano passado."),
    S("t14l5-s16", "Both of you have a point, so let's eat!", "Os dois têm razão, então vamos comer!"),
]

SITUATIONS = [
    SIT("t14l5-d1", "Etiqueta à mesa",
        "Sábado, 18 de novembro. A Linda convidou a turma para jantar. Antes de os outros chegarem, a Bia ajuda na cozinha e pergunta sobre etiqueta.",
        [
            L("t14l5-d1-1", "bia", "Linda, Thanksgiving is my first dinner at an American family's house. Is the etiquette very different?", "Linda, a Ação de Graças vai ser o meu primeiro jantar na casa de uma família americana. A etiqueta é muito diferente?"),
            L("t14l5-d1-2", "linda", "Not very. Put your napkin on your legs, and don't put your elbows on the table.", "Não muito. Coloca o guardanapo no colo e não põe os cotovelos na mesa."),
            L("t14l5-d1-3", "bia", "In Brazil, too. And should I bring something for the host?", "No Brasil também. E eu devo levar alguma coisa para o anfitrião?"),
            L("t14l5-d1-4", "linda", "Yes, a small gift or a dessert. And one more thing: my father always said we shouldn't talk about politics at dinner.", "Sim, um presentinho ou uma sobremesa. E mais uma coisa: o meu pai sempre dizia que a gente não deveria falar de política no jantar."),
            L("t14l5-d1-5", "bia", "Ha! In my family, politics is the main course.", "Rá! Na minha família, política é o prato principal."),
            L("t14l5-d1-6", "linda", "Good manners are good manners everywhere, dear. Now, taste this soup.", "Boas maneiras são boas maneiras em qualquer lugar, querida. Agora, prova esta sopa."),
        ], 3),
    SIT("t14l5-d2", "Discussão à mesa",
        "Mais tarde, no jantar. Apesar do conselho da Linda, o Tom e o Sam começam a falar dos planos da cidade.",
        [
            L("t14l5-d2-1", "tom", "In my opinion, the city should spend more on safety. The trains need more staff at night.", "Na minha opinião, a cidade deveria gastar mais com segurança. Os trens precisam de mais funcionários à noite."),
            L("t14l5-d2-2", "sam", "I see your point. However, taxes are already high. The new park will be paid for with our taxes too.", "Entendo o seu ponto. No entanto, os impostos já são altos. O parque novo também vai ser pago com os nossos impostos."),
            L("t14l5-d2-3", "tom", "But safety on the trains is better than last year. Firstly, there are more police officers. Secondly…", "Mas a segurança nos trens está melhor que no ano passado. Em primeiro lugar, tem mais policiais. Em segundo lugar…"),
            L("t14l5-d2-4", "emma", "Sorry to interrupt, but who do you think will win the election in the spring?", "Desculpa interromper, mas quem vocês acham que vai ganhar a eleição na primavera?"),
            L("t14l5-d2-5", "linda", "Oh no. Politics at my table! Both of you have a point, so let's eat!", "Ah, não. Política na minha mesa! Os dois têm razão, então vamos comer!"),
            L("t14l5-d2-6", "rafa", "I totally agree with Linda. What's for dessert?", "Concordo totalmente com a Linda. O que tem de sobremesa?"),
            L("t14l5-d2-7", "bia", "Let's make a toast to Linda, the best host in Chicago!", "Vamos fazer um brinde à Linda, a melhor anfitriã de Chicago!"),
        ], 3),
]

VOCAB = [
    V("v3-etiquette", "etiquette", "etiqueta (regras de comportamento)", "substantivo", "ˈetɪkɪt", "t14l5-s6"),
    V("v3-manners", "manners", "boas maneiras, modos", "substantivo", "ˈmænɚz", "t14l5-s5", note="Sempre no plural: *good manners*."),
    V("v3-interrupt", "interrupt", "interromper", "verbo", "ˌɪntəˈrʌpt", "t14l5-s4"),
    V("v3-host", "host", "anfitrião, anfitriã", "substantivo", "hoʊst", "t14l5-s7"),
    V("v3-napkin", "napkin", "guardanapo", "substantivo", "ˈnæpkɪn", "t14l5-s8"),
    V("v3-toast", "toast", "brinde; torrada", "substantivo", "toʊst", "t14l5-s9", note="*Make a toast to someone* = fazer um brinde."),
    V("v3-elbow", "elbow", "cotovelo", "substantivo", "ˈelboʊ", "t14l5-s10"),
    V("v3-politics", "politics", "política", "substantivo", "ˈpɑːlətɪks", "t14l5-s11", note="Verbo no singular: *Politics is…*"),
    V("v3-election", "election", "eleição", "substantivo", "ɪˈlekʃən", "t14l5-s12"),
    V("v3-tax", "tax", "imposto", "substantivo", "tæks", "t14l5-s13"),
    V("v3-dessert", "dessert", "sobremesa", "substantivo", "dɪˈzɝːt", "t14l5-s14", note="Cuidado: *desert* (um *s*) é deserto."),
    V("v3-safety", "safety", "segurança (contra perigos)", "substantivo", "ˈseɪfti", "t14l5-s15", note="*Security* (T11) = proteção contra ataques e roubos."),
]

GRAMMAR = [
    G("g-revisao-opinioes", "Revisão: opiniões e conectores numa discussão", 9, [
        T("Numa discussão de verdade, você junta tudo do Tópico: **dar opinião** (*In my opinion*), **concordar/discordar** (*I see your point*), **contrastar** (*However, although*), **somar** (*Firstly, In addition*) e **interromper com educação**."),
        TB(["Função", "Exemplo"],
           [["dar opinião", "In my opinion, the city should spend more on safety."], ["discordar com educação", "I see your point. However, taxes are already high."],
            ["contrastar", "Although I agree with you, I think it's too expensive."], ["interromper", "Sorry to interrupt, but…"],
            ["encerrar a discussão", "Both of you have a point."]]),
        EX("t14l5-s1"), EX("t14l5-s2"), EX("t14l5-s3"), EX("t14l5-s4"), EX("t14l5-s16"),
        WARN("✗ *Although I agree, but it's expensive.* → ✓ *Although I agree, it's expensive.*\n\n✗ *Politics are boring.* → ✓ *Politics is boring.*\n\n✗ *I'm agree with Tom.* → ✓ *I agree with Tom.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-etiqueta", "Etiqueta à mesa", 4, [
        T("À mesa nos EUA: *napkin on your legs* (no colo), *no elbows on the table*, leve algo para o *host*, e espere todos estarem servidos para começar."),
        EX("t14l5-s5"), EX("t14l5-s8"), EX("t14l5-s10"), EX("t14l5-s9"),
        CULT("Muitas famílias americanas evitam falar de política e religião no jantar, principalmente nos feriados. Outro costume: elogiar a comida do anfitrião e oferecer ajuda para lavar a louça."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Como discordar com educação?", "Escolha a opção certa.",
       ["I see your point. However, taxes are already high.", "You're wrong. Taxes are high.", "I'm not agree. Taxes are high."], 0, "*I see your point. However,…*"),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Although I agree with you, I think it's too expensive.", "Although I agree with you, but I think it's too expensive.", "Although I'm agree with you, it's too expensive."], 0, "*Although* sem *but*."),
    MC("e3", "grammar", "Como interromper com educação?", "Escolha a opção certa.", ["Sorry to interrupt, but…", "Stop talking!", "Be quiet, please, now."], 0, "*Sorry to interrupt, but…*"),
    FB("e4", "grammar", "Complete: \"Os dois têm razão.\"", "[[1]] of you have a point.", [["Both", "both"]], "*Both of you*."),
    MC("e5", "grammar", "Complete a frase.", "Politics ___ a difficult subject at dinner.", ["is", "are", "be"], 0, "*Politics* + verbo no singular."),
    MC("e6", "vocabulary", "O que é *a napkin*?", "Put your napkin on your lap.", ["um guardanapo", "um garfo", "um prato"], 0, "*Napkin* = guardanapo."),
    MC("e7", "vocabulary", "Quem é *the host*?", "Linda was a wonderful host.", ["a anfitriã", "a convidada", "a cozinheira"], 0, "*Host* = anfitrião."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "What's for ___?", ["dessert", "politics", "manners"], 0, "*Dessert* = sobremesa."),
    ORD("e9", "Monte a frase: \"Não coloque os cotovelos na mesa.\"", sentence="t14l5-s10", distractors=["at"]),
    LS("e10", "Qual frase você ouviu?", "t14l5-s4", "choose_text",
       ["Sorry to interrupt, but dinner is ready.", "Sorry I'm late, but dinner is ready.", "Sorry to interrupt, but I'm leaving."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t14l5-s9", "choose_translation",
       ["Vamos fazer um brinde à Linda!", "Vamos fazer torradas para a Linda!", "Vamos agradecer à Linda!"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t14l5-s5", "dictation", accept=["Good manners are important at the table."], use=P),
]

LESSON = lesson(
    "intermediario-t14-l5", TOPIC, "Discussão à mesa",
    "Revisão de opiniões e conectores numa discussão à mesa, interromper com educação, e o vocabulário de etiqueta, política leve e cidade.",
    ["Juntar opinião, contraste e adição numa discussão", "Interromper e encerrar uma discussão com educação",
     "Conhecer a etiqueta à mesa nos EUA", "Falar de política leve e da cidade"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
