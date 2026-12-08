from alpha import *

TOPIC = "pre-intermediario-t2"
# irregulares 2 (left e read já são formas do A1: aqui ganham o sentido de passado)
LEX = ["bought", "brought", "thought", "found", "lost", "met", "told", "said", "wrote", "forgot"]

SENTENCES = [
    S("t2l2-s1", "I lost my keys on the train!", "Eu perdi as minhas chaves no trem!", highlight=["lost"]),
    S("t2l2-s2", "Bia forgot her gloves at the office.", "A Bia esqueceu as luvas no escritório.", highlight=["forgot"]),
    S("t2l2-s3", "I found my keys at the Lost and Found.", "Eu achei as minhas chaves nos achados e perdidos.", highlight=["found"]),
    S("t2l2-s4", "I gave back the keys to Ms. Park.", "Eu devolvi as chaves para a Sra. Park.", highlight=["gave back"]),
    S("t2l2-s5", "Emma bought a new scarf and a hat.", "A Emma comprou um cachecol novo e um gorro.", highlight=["bought"]),
    S("t2l2-s6", "Sam brought coffee to the office.", "O Sam trouxe café para o escritório.", highlight=["brought"]),
    S("t2l2-s7", "I thought my keys were in my bag.", "Eu achei que as chaves estavam na minha bolsa.", highlight=["thought"]),
    S("t2l2-s8", "We met Tom at the station.", "Nós encontramos o Tom na estação.", highlight=["met"]),
    S("t2l2-s9", "Linda told me the address.", "A Linda me disse o endereço.", highlight=["told"]),
    S("t2l2-s10", "The man at the desk said, \"Come back tomorrow.\"", "O homem do balcão disse: \"Volte amanhã.\"", highlight=["said"]),
    S("t2l2-s11", "Bia wrote a message to Rafa.", "A Bia escreveu uma mensagem para o Rafa.", highlight=["wrote"]),
    S("t2l2-s12", "I read the sign, but I didn't understand it.", "Eu li a placa, mas não entendi.", highlight=["read"]),
    S("t2l2-s13", "I left my purse on the bus.", "Eu deixei a minha bolsa no ônibus.", highlight=["left"]),
    S("t2l2-s14", "Did you lose your sunglasses again?", "Você perdeu os óculos de sol de novo?", highlight=["lose"]),
    S("t2l2-s15", "She lost her ring, but she found it in her coat.", "Ela perdeu o anel, mas achou no casaco.", highlight=["lost", "found"]),
    S("t2l2-s16", "I called the police, but they didn't have my bag.", "Eu liguei para a polícia, mas eles não estavam com a minha bolsa."),
]

SITUATIONS = [
    SIT("t2l2-d1", "Cadê as chaves?",
        "Terça-feira, 26 de janeiro, à noite. O Rafa liga para a Bia da porta do prédio.",
        [
            L("t2l2-d1-1", "rafa", "Bia, I lost my keys!", "Bia, eu perdi as minhas chaves!",
              note="O Rafa quase disse *I losed* (✗). *Lose* é irregular: *lose – lost – lost*."),
            L("t2l2-d1-2", "bia", "Oh no! Where did you lose them?", "Ah, não! Onde você perdeu?"),
            L("t2l2-d1-3", "rafa", "On the train, I think. I thought they were in my bag.", "No trem, eu acho. Eu achei que estavam na minha mochila."),
            L("t2l2-d1-4", "bia", "I'm at the gym now. Did you call Linda?", "Eu estou na academia agora. Você ligou para a Linda?"),
            L("t2l2-d1-5", "rafa", "Yes. She gave me her key. She was very nice.", "Liguei. Ela me deu a chave dela. Ela foi muito legal."),
            L("t2l2-d1-6", "bia", "Good. Tomorrow, go to the Lost and Found at the station.", "Ótimo. Amanhã, vá aos achados e perdidos da estação."),
        ], 2),
    SIT("t2l2-d2", "Achados e perdidos",
        "Quarta-feira à noite. A Bia chega em casa e o Rafa conta como foi o dia.",
        [
            L("t2l2-d2-1", "bia", "Rafa! Did you find your keys?", "Rafa! Você achou as chaves?"),
            L("t2l2-d2-2", "rafa", "Yes! I went to the Lost and Found this morning.", "Achei! Eu fui aos achados e perdidos hoje de manhã."),
            L("t2l2-d2-3", "bia", "What did they say?", "O que eles disseram?"),
            L("t2l2-d2-4", "rafa", "The woman said, \"Wait here.\" Then she came back with a big box.", "A mulher disse: \"Espere aqui.\" Depois ela voltou com uma caixa enorme."),
            L("t2l2-d2-5", "bia", "A big box?", "Uma caixa enorme?"),
            L("t2l2-d2-6", "rafa", "Yes! Hats, gloves, sunglasses… and my keys!", "É! Gorros, luvas, óculos de sol… e as minhas chaves!"),
            L("t2l2-d2-7", "bia", "Great! And Linda's key?", "Que bom! E a chave da Linda?"),
            L("t2l2-d2-8", "rafa", "I gave back her key, and I bought her a cake.", "Eu devolvi a chave dela e comprei um bolo para ela.",
              note="*Bought* (comprei) × *brought* (trouxe): o Rafa comprou o bolo na padaria."),
        ], 2),
]

VOCAB = [
    V("v2-lose", "lose", "perder (um objeto)", "verbo", "luːz", "t2l2-s14",
      note="Irregular: *lose – lost – lost*. O *s* soa /z/. Não confunda com *loose* /luːs/ (folgado). Perder o ônibus é *miss* (T3)."),
    V("v2-forget", "forget", "esquecer", "verbo", "fərˈɡet", "t2l2-s2",
      note="Irregular: *forget – forgot – forgotten*. *Forget* + lugar não é natural: diga *I left my gloves at the office*."),
    V("v2-give-back", "give back", "devolver", "phrasal verb", "ˌɡɪv ˈbæk", "t2l2-s4",
      note="Item 23 da trilha. *Give back* + o que se devolve: *I gave back the keys*. *Give* = dar; *back* = de volta.",
      tags=["phrasal-verb"]),
    V("v2-police", "police", "polícia", "substantivo", "pəˈliːs", "t2l2-s16",
      note="Tônica no fim: \"pə-LÍS\". Leva verbo no plural: *The police are here.*"),
    V("v2-purse", "purse", "bolsa (feminina)", "substantivo", "pɝːs", "t2l2-s13",
      note="No inglês americano, *purse* é bolsa de mão. *Bag* serve para qualquer bolsa ou sacola."),
    V("v2-ring", "ring", "anel", "substantivo", "rɪŋ", "t2l2-s15", note="*Ring* também é tocar (telefone): *The phone rang*."),
    V("v2-gloves", "gloves", "luvas", "substantivo (plural)", "ɡlʌvz", "t2l2-s2", note="O *o* soa /ʌ/: \"glâvz\". Um par: *a pair of gloves*."),
    V("v2-scarf", "scarf", "cachecol, lenço", "substantivo", "skɑːrf", "t2l2-s5", note="Plural irregular: *scarves*."),
    V("v2-hat", "hat", "chapéu, gorro", "substantivo", "hæt", "t2l2-s5", note="No inverno de Chicago, *hat* é o gorro de lã."),
    V("v2-sunglasses", "sunglasses", "óculos de sol", "substantivo (plural)", "ˈsʌnˌɡlæsɪz", "t2l2-s14",
      note="Sempre no plural: *my sunglasses are…*"),
    V("v2-lost-and-found", "Lost and Found", "achados e perdidos", "substantivo", "ˌlɔːst ən ˈfaʊnd", "t2l2-s3",
      note="Literalmente \"perdido e achado\". Estações, escolas e lojas têm um *Lost and Found*."),
]

GRAMMAR = [
    G("g-irregulares-2", "Verbos irregulares 2", 7, [
        T("Mais doze passados irregulares de uso diário. Como sempre, a forma é a mesma para todas as pessoas, "
          "e na pergunta e na negativa o verbo volta para a base (*Did you find…? I didn't find…*)."),
        TB(["Base", "Passado", "Exemplo"],
           [["buy", "bought", "Emma bought a scarf."], ["bring", "brought", "Sam brought coffee."], ["think", "thought", "I thought they were in my bag."],
            ["find", "found", "I found my keys."], ["lose", "lost", "I lost my keys."], ["leave", "left", "I left my purse on the bus."],
            ["meet", "met", "We met Tom."], ["tell", "told", "Linda told me the address."], ["say", "said", "He said, \"Come back tomorrow.\""],
            ["write", "wrote", "Bia wrote a message."], ["read", "read", "I read the sign."], ["forget", "forgot", "Bia forgot her gloves."]]),
        EX("t2l2-s1"), EX("t2l2-s3"), EX("t2l2-s13"),
        WARN("✗ *I losed my keys.* → ✓ *I lost my keys.*\n\n✗ *I finded them.* → ✓ *I found them.*"),
    ], practice=["e1", "e2", "e5"]),
    G("g-bought-brought", "Bought × brought, said × told", 5, [
        T("Dois pares que confundem:\n\n"
          "- **bought** /bɑːt/ = comprou (*buy*); **brought** /brɑːt/ = trouxe (*bring*). A diferença é só o *r*.\n"
          "- **said** = disse (algo); **told** = disse **a alguém**: *told* pede a pessoa logo depois: *Linda told me…*, *He said, \"…\"*."),
        TB(["Verbo", "Depois dele", "Exemplo"], [["said", "o que foi dito", "He said, \"Come back tomorrow.\""], ["told", "a pessoa", "Linda told me the address."]]),
        EX("t2l2-s5"), EX("t2l2-s6"), EX("t2l2-s9"),
        WARN("✗ *Linda said me the address.* → ✓ *Linda told me the address.*\n\n✗ *He told, \"Come back tomorrow.\"* → ✓ *He said, \"Come back tomorrow.\"*"),
    ], practice=["e3", "e4"]),
    G("g-read-left", "Read e left: formas iguais, sentido novo", 4, [
        T("Dois verbos que você já conhece no presente ganham passado com cara conhecida:\n\n"
          "- **read** no passado escreve igual, mas soa **/red/**, como *red* (vermelho);\n"
          "- **left** é o passado de **leave** (sair, deixar): *I left my purse on the bus*. Você também já conhece *left* como \"esquerda\"."),
        EX("t2l2-s12"), EX("t2l2-s13"),
        TIP("O contexto resolve: com *yesterday* ou *last night*, *read* é /red/; com *every day*, é /riːd/."),
        CULT("Em Chicago, objetos esquecidos no trem e no ônibus vão para o *Lost and Found* da empresa de transporte. Luvas e gorros são os campeões do inverno."),
    ], practice=["e6", "e7"]),
]

EXERCISES = [
    FB("e1", "grammar", "Complete com o passado de *find*.", "I [[1]] my keys at the Lost and Found.", [["found"]], "*Find → found*."),
    MC("e2", "grammar", "Complete a frase.", "I ___ my keys on the train!", ["lost", "losed", "lose"], 0, "*Lose → lost*. Nunca *losed*."),
    MC("e3", "grammar", "Complete a frase: \"O Sam trouxe café para o escritório.\"", "Sam ___ coffee to the office.",
       ["brought", "bought", "bring"], 0, "Trouxe = **brought** (*bring*). *Bought* = comprou."),
    MC("e4", "grammar", "Complete a frase.", "Linda ___ me the address.", ["told", "said", "say"], 0,
       "Com a pessoa logo depois, use **told**: *told me*."),
    FB("e5", "grammar", "Complete com o passado de *write*.", "Bia [[1]] a message to Rafa.", [["wrote"]], "*Write → wrote*."),
    MC("e6", "phonetic", "Como soa *read* nesta frase?", "I read the sign, but I didn't understand it.",
       ["/red/, como red", "/riːd/, como reed", "/reɪd/"], 0, "No passado, *read* soa /red/."),
    MC("e7", "vocabulary", "O que significa *left* nesta frase?", "I left my purse on the bus.",
       ["deixei", "esquerda", "levei"], 0, "Aqui, *left* é o passado de *leave*: deixei."),
    MC("e8", "vocabulary", "O que significa *give back*?", "I gave back the keys to Ms. Park.",
       ["devolver", "dar um presente", "voltar"], 0, "*Give back* = devolver."),
    ORD("e9", "Monte a frase: \"A Emma comprou um cachecol novo e um gorro.\"", sentence="t2l2-s5", distractors=["brought"]),
    LS("e10", "Qual frase você ouviu?", "t2l2-s2", "choose_text",
       ["Bia forgot her gloves at the office.", "Bia forgets her gloves at the office.", "Bia lost her gloves at the office."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l2-s7", "choose_translation",
       ["Eu achei que as chaves estavam na minha bolsa.", "Eu achei as chaves na minha bolsa.", "Eu acho que as chaves estão na minha bolsa."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l2-s4", "dictation", accept=["I gave back the keys to Ms. Park."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t2-l2", TOPIC, "Perdi minhas chaves!",
    "Mais doze passados irregulares, bought × brought, said × told, read e left no passado e o phrasal verb give back.",
    ["Usar mais 12 passados irregulares do dia a dia", "Diferenciar bought × brought e said × told",
     "Contar que perdeu e achou alguma coisa", "Devolver algo com give back"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
