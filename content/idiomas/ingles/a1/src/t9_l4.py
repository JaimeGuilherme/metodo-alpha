from alpha import *

TOPIC = "basico-t9"
PV = ["phrasal-verb"]

SENTENCES = [
    S("t9l4-s1", "I usually work at the office, but today I'm working at home.", "Eu costumo trabalhar no escritório, mas hoje estou trabalhando em casa.",
      highlight=["usually work", "I'm working"]),
    S("t9l4-s2", "I'm looking for a jacket.", "Estou procurando uma jaqueta.", highlight=["looking for"]),
    S("t9l4-s3", "Rafa is looking for his keys. He can't find them.", "O Rafa está procurando as chaves. Ele não consegue achá-las."),
    S("t9l4-s4", "Hurry up! The bus is coming.", "Anda logo! O ônibus está chegando.", highlight=["Hurry up"]),
    S("t9l4-s5", "Sorry, I don't understand.", "Desculpa, não entendi.", literal="Desculpa, eu não entendo."),
    S("t9l4-s6", "Do you remember my name? Yes, I do.", "Você lembra o meu nome? Lembro, sim."),
    S("t9l4-s7", "What does \"tip\" mean?", "O que \"tip\" quer dizer?"),
    S("t9l4-s8", "We leave home at eight every day.", "A gente sai de casa às oito todo dia."),
    S("t9l4-s9", "Right now, it's snowing.", "Neste momento, está nevando."),
    S("t9l4-s10", "I need a new coat.", "Eu preciso de um casaco novo."),
    S("t9l4-s11", "Can you hear me? Yes, I can.", "Você está me ouvindo? Estou, sim.", literal="Você consegue me ouvir? Consigo, sim."),
    S("t9l4-s12", "I like this song.", "Eu gosto desta música."),
    S("t9l4-s13", "The store opens at nine.", "A loja abre às nove."),
]

SITUATIONS = [
    SIT("t9l4-d1", "Cadê as chaves?",
        "Terça, oito e quinze da manhã. A Bia está na porta; o Rafa revira o apartamento.",
        [
            L("t9l4-d1-1", "bia", "Rafa, hurry up! The bus is coming!", "Rafa, anda logo! O ônibus está chegando!"),
            L("t9l4-d1-2", "rafa", "I'm looking for my keys!", "Estou procurando as minhas chaves!"),
            L("t9l4-d1-3", "rafa", "I need my keys. I can't find them.", "Eu preciso das chaves. Não estou achando.",
              note="O Rafa quase disse *I'm needing my keys*. *Need* é verbo de estado: nunca vai para -ing, nem agora. ✓ *I need my keys.*"),
            L("t9l4-d1-4", "bia", "Your keys? They're on the table.", "As suas chaves? Estão na mesa."),
            L("t9l4-d1-5", "rafa", "Oh! Thanks. I never remember my keys!", "Ah! Valeu. Eu nunca lembro das chaves!"),
            L("t9l4-d1-6", "bia", "Hurry up! We usually leave at eight, and it's eight fifteen!", "Anda logo! A gente costuma sair às oito, e já são oito e quinze!"),
        ], 2),
    SIT("t9l4-d2", "Onde está o e-mail?",
        "Segunda, dez da manhã, no escritório. A Emma procura uma mensagem.",
        [
            L("t9l4-d2-1", "tom", "Emma, what are you doing?", "Emma, o que você está fazendo?"),
            L("t9l4-d2-2", "emma", "I'm looking for Bia's message. I can't find it.", "Estou procurando a mensagem da Bia. Não estou achando."),
            L("t9l4-d2-3", "tom", "Bia is working at home today. She's sending the email right now.", "A Bia está trabalhando de casa hoje. Ela está mandando o e-mail agora mesmo."),
            L("t9l4-d2-4", "emma", "Oh! I remember now. Thanks, Tom.", "Ah! Agora lembrei. Obrigada, Tom."),
        ], 1),
]

VOCAB = [
    V("v-look-for", "look for", "procurar", "phrasal verb", "ˈlʊk fɔːr", "t9l4-s2",
      note="*Look* = olhar; *for* = em busca de. Procurar é *look for*; achar é *find*. Assim como *look at* (T2), é verbo + preposição, tratado como bloco no A1.", tags=PV),
    V("v-hurry-up", "hurry up", "apressar-se, andar logo", "phrasal verb", "ˌhɝːi ˈʌp", "t9l4-s4",
      note="*Hurry* = ter pressa; *up* reforça (\"já, de uma vez\"). *Hurry up!* = anda logo!", tags=PV),
    V("v-find", "find", "achar, encontrar", "verbo", "faɪnd", "t9l4-s3", note="*Look for* é o processo (procurar); *find* é o resultado (achar)."),
    V("v-understand", "understand", "entender", "verbo", "ˌʌndɚˈstænd", "t9l4-s5", note="Verbo de estado: *I don't understand* (✗ *I'm not understanding*)."),
    V("v-remember", "remember", "lembrar(-se de)", "verbo", "rɪˈmembɚ", "t9l4-s6", note="Sem preposição: *remember my name* (✗ *remember of*)."),
    V("v-mean", "mean", "querer dizer, significar", "verbo", "miːn", "t9l4-s7", note="*What does it mean?* = o que significa?"),
    V("v-hear", "hear", "ouvir", "verbo", "hɪr", "t9l4-s11", note="Soa igual a *here*. *Hear* = ouvir (sem esforço); *listen to* (T2) = escutar com atenção."),
    V("v-leave", "leave", "sair (de um lugar), partir", "verbo", "liːv", "t9l4-s8", note="*Leave home* = sair de casa. \"lív\", com *i* longo (≠ *live*, \"lív\" curto)."),
    V("v-right-now", "right now", "agora mesmo, neste momento", "expressão", "ˌraɪt ˈnaʊ", "t9l4-s9", note="Mais forte que *now*."),
    V("v-store", "store", "loja", "substantivo", "stɔːr", "t9l4-s13", note="No americano, *store*; no britânico, *shop*. *Grocery store* = supermercado."),
]

GRAMMAR = [
    G("g-simple-continuous", "Present simple × present continuous", 6, [
        T("Os dois presentes falam de coisas diferentes:\n\n"
          "- **Present simple**: hábito, rotina, o que é sempre verdade. Palavras-sinal: *every day*, *usually*, *always*, *on Monday*.\n"
          "- **Present continuous**: o que está acontecendo **agora** (ou só hoje). Palavras-sinal: *now*, *right now*, *today*, *Look!*\n\n"
          "*I **usually work** at the office, but today **I'm working** at home.*"),
        TB(["Present simple (hábito)", "Present continuous (agora)"], [["I work at the office.", "I'm working at home today."], ["It snows a lot in winter.", "It's snowing right now."],
                                                                         ["We leave at eight every day.", "The bus is coming!"]]),
        EX("t9l4-s1"), EX("t9l4-s8"), EX("t9l4-s9"),
        WARN("- ✗ *I'm going to work every day.* (hábito) → ✓ *I go to work every day.*\n- ✗ *Look! It snows!* (agora) → ✓ *Look! It's snowing!*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-estado", "Verbos de estado: like, want, know, need…", 5, [
        T("Alguns verbos falam de **estados** (gostar, querer, saber, precisar, entender, lembrar, ouvir), não de ações. Eles **não vão para -ing**, nem quando a frase é sobre agora:\n\n"
          "*like, love, hate, want, need, know, understand, remember, mean, hear*\n\n"
          "*I **like** this song.* (não *I'm liking*) — *I **need** a new coat.* — *Can you **hear** me?*"),
        EX("t9l4-s12"), EX("t9l4-s10"), EX("t9l4-s5"), EX("t9l4-s6"), EX("t9l4-s11"),
        WARN("- ✗ *I'm liking it.* → ✓ *I like it.*\n- ✗ *I'm needing my keys.* (o Rafa quase diz) → ✓ *I need my keys.*\n- ✗ *I'm not understanding.* → ✓ *I don't understand.*"),
        TIP("**Pronúncia:** *hear* e *here* soam iguais: \"hír\". E *understand* tem a força no fim: \"ân-dər-STÉND\"."),
    ], practice=["e4", "e5", "e6"]),
    G("g-look-for-hurry", "Look for × find; hurry up", 4, [
        T("**Look for** é procurar (o processo); **find** é achar (o resultado). Por isso é comum ouvir os dois juntos: *I'm looking for my keys. I can't find them.*\n\n"
          "**Hurry up!** é o \"anda logo!\", muito usado com o present continuous: *Hurry up! The bus is coming.*"),
        EX("t9l4-s2"), EX("t9l4-s3"), EX("t9l4-s4"),
        WARN("- ✗ *I'm searching my keys.* → ✓ *I'm looking for my keys.*\n- ✗ *I'm looking my keys.* (falta o *for*) → ✓ *I'm looking **for** my keys.*"),
        CULT("Nos EUA, *Hurry up!* entre amigos é normal, mas com desconhecidos soa grosseiro. No trabalho, a forma educada é *We need to leave now* ou *We're late*."),
    ], practice=["e7", "e8", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Hábito ou agora? Complete.", "I usually ___ at the office.", ["work", "am working", "working"], 0, "*Usually* = hábito → present simple."),
    MC("e2", "grammar", "Hábito ou agora? Complete.", "Look! It ___!", ["'s snowing", "snows", "snowing"], 0, "*Look!* = agora → present continuous."),
    FB("e3", "grammar", "Complete com *work*: \"Hoje estou trabalhando em casa.\"", "Today I'm [[1]] at home.", [["working"]]),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I like this song.", "I'm liking this song.", "I liking this song."], 0, "*Like* é verbo de estado."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I need a new coat.", "I'm needing a new coat.", "I needing a new coat."], 0),
    MC("e6", "grammar", "Você não entendeu. O que diz?", "Escolha a frase certa.", ["Sorry, I don't understand.", "Sorry, I'm not understanding.", "Sorry, I no understand."], 0),
    MC("e7", "vocabulary", "Complete: \"Estou procurando uma jaqueta.\"", "I'm ___ a jacket.", ["looking for", "finding", "looking"], 0),
    MC("e8", "vocabulary", "O ônibus está chegando e o seu amigo está atrasado. O que você diz?", "___! The bus is coming.", ["Hurry up", "Look for", "Take off"], 0),
    FB("e9", "vocabulary", "Complete: \"Ele não consegue achá-las.\"", "He can't [[1]] them.", [["find"]]),
    LS("e10", "Qual frase você ouviu?", "t9l4-s1", "choose_text",
       ["I usually work at the office, but today I'm working at home.", "I usually work at home, but today I'm working at the office.",
        "I'm working at the office, but today I usually work at home."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t9l4-s3", "choose_translation",
       ["O Rafa está procurando as chaves. Ele não consegue achá-las.", "O Rafa achou as chaves.", "O Rafa sempre perde as chaves."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l4-s4", "dictation", accept=["Hurry up! The bus is coming.", "Hurry up! The bus is coming!"]),
    ORD("e13", "Monte a frase: \"Estou procurando uma jaqueta.\"", sentence="t9l4-s2", use=P),
]

LESSON = lesson(
    "basico-t9-l4", TOPIC, "Todo dia × agora",
    "Present simple para hábitos e present continuous para agora, os verbos de estado que não vão para -ing e os phrasal verbs look for e hurry up.",
    ["Escolher entre present simple e present continuous", "Usar like, want, need, know e outros verbos de estado sem -ing",
     "Usar look for × find e hurry up"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
