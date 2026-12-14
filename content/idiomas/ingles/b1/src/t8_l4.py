from alpha import *

TOPIC = "intermediario-t8"
LEX = ["each"]

SENTENCES = [
    S("t8l4-s1", "Each person needs about eight hours of sleep.", "Cada pessoa precisa de umas oito horas de sono.", highlight=["Each"]),
    S("t8l4-s2", "I go to bed at eleven every night.", "Vou para a cama às onze toda noite.", highlight=["every"]),
    S("t8l4-s3", "All my friends are stressed this month.", "Todos os meus amigos estão estressados este mês.", highlight=["All"]),
    S("t8l4-s4", "Both of my roommates snore.", "Os meus dois colegas de apartamento roncam.", highlight=["Both of"]),
    S("t8l4-s5", "Neither of them sleeps well.", "Nenhum dos dois dorme bem.", highlight=["Neither of"]),
    S("t8l4-s6", "You can call either of us.", "Você pode ligar para qualquer um de nós dois.", highlight=["either of"]),
    S("t8l4-s7", "Each of the rooms has a window.", "Cada um dos quartos tem uma janela.", highlight=["Each of"]),
    S("t8l4-s8", "I was awake at three in the morning.", "Eu estava acordado às três da manhã."),
    S("t8l4-s9", "The baby is asleep. Don't make any noise.", "O bebê está dormindo. Não faça barulho."),
    S("t8l4-s10", "There's a lot of pressure at work right now.", "Tem muita pressão no trabalho agora."),
    S("t8l4-s11", "Mental health is as important as physical health.", "A saúde mental é tão importante quanto a física."),
    S("t8l4-s12", "Talking to a therapist really helped her.", "Conversar com uma terapeuta ajudou muito ela."),
    S("t8l4-s13", "I need a new pillow.", "Preciso de um travesseiro novo."),
    S("t8l4-s14", "It took him a month to get over the flu.", "Ele levou um mês para se recuperar da gripe.", highlight=["get over"]),
    S("t8l4-s15", "She got over her cold in two days.", "Ela se recuperou do resfriado em dois dias."),
    S("t8l4-s16", "I feel overwhelmed. There's too much to do.", "Me sinto sobrecarregado. Tem coisa demais para fazer."),
]

SITUATIONS = [
    SIT("t8l4-d1", "Noites sem dormir",
        "Quarta-feira, 5 de julho. A Bia conta para a Emma, no café, que não está dormindo bem.",
        [
            L("t8l4-d1-1", "emma", "You look tired, Bia. Are you OK?", "Você parece cansada, Bia. Está tudo bem?"),
            L("t8l4-d1-2", "bia", "Not really. I was awake at three in the morning again.", "Não muito. Eu estava acordada às três da manhã de novo."),
            L("t8l4-d1-3", "emma", "Every night? Is it work?", "Toda noite? É o trabalho?"),
            L("t8l4-d1-4", "bia", "Yes. There's a lot of pressure right now. Each project has a deadline in July.", "É. Tem muita pressão agora. Cada projeto tem um prazo em julho."),
            L("t8l4-d1-5", "emma", "That's a lot. Do you talk to anyone about it?", "É muita coisa. Você conversa com alguém sobre isso?"),
            L("t8l4-d1-6", "bia", "Rafa and Tom are both very busy. Neither of them has time to talk.", "O Rafa e o Tom estão os dois muito ocupados. Nenhum dos dois tem tempo para conversar."),
            L("t8l4-d1-7", "emma", "You can call either of us, Sam or me. Any time.", "Você pode ligar para qualquer um de nós dois, o Sam ou eu. A qualquer hora."),
            L("t8l4-d1-8", "bia", "Thanks. I also want to try a therapist. My company pays for it.", "Valeu. Também quero tentar uma terapeuta. A minha empresa paga."),
            L("t8l4-d1-9", "emma", "Good idea. Mental health is as important as physical health.", "Boa ideia. A saúde mental é tão importante quanto a física."),
        ], 3),
    SIT("t8l4-d2", "Superando",
        "Sábado, 15 de julho. O Sam visita o Tom, que está quase bom do tornozelo, e eles falam de dormir mal.",
        [
            L("t8l4-d2-1", "sam", "How's your ankle? Are you walking again?", "Como está o tornozelo? Já está andando?"),
            L("t8l4-d2-2", "tom", "Yes, slowly. It took me three weeks to get over it.", "Sim, devagar. Levei três semanas para me recuperar."),
            L("t8l4-d2-3", "sam", "Good. And are you sleeping well? You look tired.", "Que bom. E você está dormindo bem? Você parece cansado."),
            L("t8l4-d2-4", "tom", "No. Both of the kids wake up at six every day. And Lily has bad dreams.", "Não. As duas crianças acordam às seis todo dia. E a Lily tem pesadelos."),
            L("t8l4-d2-5", "sam", "She'll get over it. All kids have bad dreams sometimes.", "Ela vai superar isso. Todas as crianças têm pesadelos às vezes."),
            L("t8l4-d2-6", "tom", "I know. And when they're finally asleep, I'm awake.", "Eu sei. E quando eles finalmente estão dormindo, eu estou acordado."),
            L("t8l4-d2-7", "sam", "Maybe you need a new pillow. My mother says that each pillow lasts two years.", "Talvez você precise de um travesseiro novo. A minha mãe diz que cada travesseiro dura dois anos."),
            L("t8l4-d2-8", "tom", "Ha! Maybe. Or I need two quiet kids.", "Rá! Pode ser. Ou preciso de dois filhos quietos."),
        ], 3),
]

VOCAB = [
    V("v3-get-over", "get over", "superar, recuperar-se de", "phrasal verb", "ˌɡet ˈoʊvɚ", "t8l4-s14",
      note="Inseparável: *get over the flu*, *get over it*. Serve para doença, medo e fim de namoro.", tags=["phrasal-verb"]),
    V("v3-awake", "awake", "acordado", "adjetivo", "əˈweɪk", "t8l4-s8", note="Adjetivo; o verbo é *wake up*."),
    V("v3-asleep", "asleep", "dormindo, adormecido", "adjetivo", "əˈsliːp", "t8l4-s9", note="*Fall asleep* = pegar no sono. ✗ *the asleep baby* → ✓ *the sleeping baby*."),
    V("v3-pressure", "pressure", "pressão", "substantivo", "ˈpreʃɚ", "t8l4-s10"),
    V("v3-mental", "mental", "mental", "adjetivo", "ˈmentəl", "t8l4-s11"),
    V("v3-health", "health", "saúde", "substantivo", "helθ", "t8l4-s11", note="O adjetivo *healthy* você já conhece. *Health insurance* = plano de saúde."),
    V("v3-physical", "physical", "físico", "adjetivo", "ˈfɪzɪkəl", "t8l4-s11"),
    V("v3-therapist", "therapist", "terapeuta", "substantivo", "ˈθerəpɪst", "t8l4-s12"),
    V("v3-pillow", "pillow", "travesseiro", "substantivo", "ˈpɪloʊ", "t8l4-s13"),
    V("v3-snore", "snore", "roncar", "verbo", "snɔːr", "t8l4-s4"),
    V("v3-overwhelmed", "overwhelmed", "sobrecarregado", "adjetivo", "ˌoʊvɚˈwelmd", "t8l4-s16"),
]

GRAMMAR = [
    G("g-each-every-all", "each, every e all", 7, [
        T("**every** + singular: o grupo inteiro, um por um → *every night*\n\n"
          "**each** + singular: cada um, separadamente (bom para grupos pequenos) → *Each person needs eight hours.*\n\n"
          "**all** + plural: todos juntos → *All my friends are stressed.*\n\n"
          "Com *of* + pronome ou *the/my*, só **each of** e **all of**: *each of the rooms*, *all of us*, nunca *every of*."),
        EX("t8l4-s1"), EX("t8l4-s2"), EX("t8l4-s3"), EX("t8l4-s7"),
    ], practice=["e1", "e2"]),
    G("g-both-neither-either", "both, neither e either", 7, [
        T("Para **duas** pessoas ou coisas:\n\n- **both (of)** = os dois → verbo no plural: *Both of my roommates snore.*\n"
          "- **neither (of)** = nenhum dos dois → verbo **afirmativo**, normalmente no singular: *Neither of them sleeps well.*\n"
          "- **either (of)** = qualquer um dos dois: *You can call either of us.*"),
        TB(["Palavra", "Sentido", "Exemplo"],
           [["both", "os dois", "Both of them are tired."], ["neither", "nenhum dos dois", "Neither of them has time."],
            ["either", "qualquer um dos dois", "Either day is fine."]]),
        EX("t8l4-s4"), EX("t8l4-s5"), EX("t8l4-s6"),
        WARN("✗ *Neither of them don't sleep well.* → ✓ *Neither of them sleeps well.* (*neither* já é negativo)\n\n✗ *Every of my friends* → ✓ *All of my friends* / *Each of my friends*"),
    ], practice=["e3", "e4", "e5"]),
    G("g-get-over", "Saúde mental e get over", 4, [
        T("*Get over* = superar uma doença, um medo ou uma perda. *Awake* e *asleep* são adjetivos: *I'm awake*, *The baby is asleep*."),
        EX("t8l4-s14"), EX("t8l4-s15"), EX("t8l4-s8"), EX("t8l4-s9"),
        CULT("Nos EUA, muitas empresas incluem sessões com terapeuta no plano de saúde, e falar de *mental health* no trabalho é cada vez mais comum."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I go to bed at eleven ___ night.", ["every", "all", "both"], 0, "*Every* + singular."),
    MC("e2", "grammar", "Complete a frase.", "___ my friends are stressed this month.", ["All", "Every", "Each"], 0, "*All* + plural."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Neither of them sleeps well.", "Neither of them don't sleep well.", "Neither of them doesn't sleep well."], 0, "*Neither* já é negativo."),
    FB("e4", "grammar", "Complete: \"Os meus dois colegas de apartamento roncam.\"", "[[1]] of my roommates snore.", [["Both", "both"]], "Os dois: *both*."),
    MC("e5", "grammar", "Complete: \"Você pode ligar para qualquer um de nós dois.\"", "You can call ___ of us.", ["either", "neither", "both"], 0, "Qualquer um dos dois: *either*."),
    MC("e6", "vocabulary", "O que significa *get over* nesta frase?", "She got over her cold in two days.", ["se recuperou de", "falou sobre", "esqueceu"], 0, "*Get over* = superar."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "The baby is ___. Don't make any noise.", ["asleep", "awake", "tired"], 0, "*Asleep* = dormindo."),
    MC("e8", "vocabulary", "O que é *a pillow*?", "I need a new pillow.", ["um travesseiro", "um cobertor", "um colchão"], 0, "*Pillow* = travesseiro."),
    ORD("e9", "Monte a frase: \"Ela se recuperou do resfriado em dois dias.\"", sentence="t8l4-s15", distractors=["over"]),
    LS("e10", "Qual frase você ouviu?", "t8l4-s16", "choose_text",
       ["I feel overwhelmed. There's too much to do.", "I feel overwhelmed. There's nothing to do.", "I felt fine. There wasn't much to do."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t8l4-s11", "choose_translation",
       ["A saúde mental é tão importante quanto a física.", "A saúde física é mais importante que a mental.", "A saúde mental não é importante."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l4-s13", "dictation", accept=["I need a new pillow."], use=P),
]

LESSON = lesson(
    "intermediario-t8-l4", TOPIC, "Sono e estresse",
    "each, every e all, both, neither e either, o vocabulário de sono e saúde mental e o phrasal verb get over.",
    ["Diferenciar each, every e all", "Falar de duas pessoas com both, neither e either",
     "Usar neither com verbo afirmativo", "Falar de sono e estresse e usar get over"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
