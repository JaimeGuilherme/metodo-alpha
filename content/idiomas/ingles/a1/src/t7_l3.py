from alpha import *

TOPIC = "basico-t7"
PHONE_EMMA = "three one two, five five five, oh one nine eight"

SENTENCES = [
    S("t7l3-s1", "Call me at eight.", "Me liga às oito.", highlight=["me"]),
    S("t7l3-s2", "Please help us.", "Por favor, ajude a gente.", highlight=["us"]),
    S("t7l3-s3", "Do you know him? Yes, I do. He's Tom.", "Você conhece ele? Conheço, sim. É o Tom.", highlight=["him"]),
    S("t7l3-s4", "I see her every day.", "Eu vejo ela todo dia.", highlight=["her"]),
    S("t7l3-s5", "Linda's son visits her twice a month.", "O filho da Linda visita ela duas vezes por mês."),
    S("t7l3-s6", "Emma meets her friends on Friday night.", "A Emma encontra os amigos na sexta à noite."),
    S("t7l3-s7", "Give this book to her, please.", "Dá este livro para ela, por favor."),
    S("t7l3-s8", "Show us your photos!", "Mostra as suas fotos para a gente!"),
    S("t7l3-s9", "Wait for me!", "Me espera!", literal="Espere por mim!"),
    S("t7l3-s10", "Tell them the address, please.", "Diga o endereço para eles, por favor."),
    S("t7l3-s11", "Excuse me, is this your bag?", "Com licença, esta bolsa é sua?"),
    S("t7l3-s12", "Do you like cats? Yes, I love them.", "Você gosta de gatos? Gosto, sim. Adoro.", highlight=["them"]),
    S("t7l3-s13", "Bia works with us.", "A Bia trabalha com a gente."),
    S("t7l3-s14", "This coffee is for you.", "Este café é para você."),
]

SITUATIONS = [
    SIT("t7l3-d1", "O Rafa conhece o Tom",
        "Sábado à tarde, no parque. A Bia e o Rafa veem o Tom com a família.",
        [
            L("t7l3-d1-1", "rafa", "Bia, who's that man? Do you know him?", "Bia, quem é aquele homem? Você conhece ele?"),
            L("t7l3-d1-2", "bia", "Yes, I do. He's Tom, my manager. I see him every day.", "Conheço, sim. É o Tom, o meu gerente. Eu vejo ele todo dia."),
            L("t7l3-d1-3", "rafa", "And the woman with him?", "E a mulher com ele?",
              note="O Rafa quase disse *with he*. Depois de preposição (*with*, *for*, *to*), o pronome muda: *with **him***."),
            L("t7l3-d1-4", "bia", "That's Kate, his wife. I don't know her.", "Aquela é a Kate, a esposa dele. Eu não conheço ela."),
            L("t7l3-d1-5", "bia", "Excuse me, Tom! Hi!", "Com licença, Tom! Oi!"),
            L("t7l3-d1-6", "tom", "Bia! Hi! Come and meet my family.", "Bia! Oi! Vem conhecer a minha família."),
            L("t7l3-d1-7", "bia", "Tom, this is Rafa. He's my friend from Brazil.", "Tom, este é o Rafa. Ele é meu amigo do Brasil."),
            L("t7l3-d1-8", "tom", "Nice to meet you, Rafa. Bia works with us. We love her!", "Prazer, Rafa. A Bia trabalha com a gente. A gente adora ela!"),
        ], 2),
    SIT("t7l3-d2", "Me espera!",
        "Quarta à noite, por telefone. A Emma chama o Rafa para sair com ela e a Bia na sexta.",
        [
            L("t7l3-d2-1", "emma", "Rafa, Bia and I go out on Friday night. Meet us at the café at eight!", "Rafa, a Bia e eu saímos na sexta à noite. Encontra a gente no café às oito!"),
            L("t7l3-d2-2", "rafa", "OK! Wait for me, please. I'm never on time!", "Beleza! Me espera, por favor. Eu nunca chego na hora!",
              note="O Rafa quase disse *Wait me*. \"Esperar alguém\" é *wait **for** someone*: *Wait for me.*"),
            L("t7l3-d2-3", "emma", "I know! Call me at seven thirty.", "Eu sei! Me liga às sete e meia."),
            L("t7l3-d2-4", "rafa", "What's your phone number?", "Qual é o seu telefone?"),
            L("t7l3-d2-5", "emma", "It's 312-555-0198.", "É 312-555-0198.", tts=f"It's {PHONE_EMMA}."),
        ], 2),
]

VOCAB = [
    V("v-call", "call", "ligar (telefonar) para; chamar", "verbo", "kɑːl", "t7l3-s1", note="Sem preposição: *call me* (✗ *call to me*)."),
    V("v-help", "help", "ajudar", "verbo", "help", "t7l3-s2", note="*Help!* = Socorro! O *h* é aspirado."),
    V("v-meet", "meet", "conhecer (pela primeira vez); encontrar", "verbo", "miːt", "t7l3-s6",
      note="Soa igual a *meat* (carne, T6). *Nice to meet you* vem daqui."),
    V("v-visit", "visit", "visitar", "verbo", "ˈvɪzɪt", "t7l3-s5", note="O *s* soa /z/: \"VÍ-zit\"."),
    V("v-know", "know", "conhecer (alguém); saber", "verbo", "noʊ", "t7l3-s3", note="O *k* é mudo: \"nôu\", igual a *no*."),
    V("v-see", "see", "ver", "verbo", "siː", "t7l3-s4", note="*See* = ver (com os olhos); *watch* = assistir com atenção (TV, um jogo)."),
    V("v-give", "give", "dar", "verbo", "ɡɪv", "t7l3-s7", note="*Give it to her* = dá para ela."),
    V("v-show", "show", "mostrar", "verbo", "ʃoʊ", "t7l3-s8", note="Começa com *sh*: \"chôu\"."),
    V("v-wait", "wait", "esperar", "verbo", "weɪt", "t7l3-s9", note="Esperar alguém ou algo: *wait for*. ✗ *wait me*."),
    V("v-tell", "tell", "dizer (a alguém), contar", "verbo", "tel", "t7l3-s10", note="*Tell* + pessoa: *tell them*. O *l* final soa como \"u\": \"téu\"."),
    V("v-excuse-me", "Excuse me", "com licença; com licença, por favor (para chamar a atenção)", "expressão", "ɪkˈskjuːz mi", "t7l3-s11",
      note="*Excuse me* vem **antes** de incomodar alguém; *Sorry* vem **depois**, para se desculpar."),
]

GRAMMAR = [
    G("g-pronomes-objeto", "Pronomes objeto: me, him, her, us, them", 6, [
        T("O português muda pouco o pronome (\"ele\" serve para \"ele trabalha\" e \"eu vejo ele\"). O inglês muda: depois do verbo, entra o **pronome objeto**."),
        TB(["Sujeito", "Objeto", "Exemplo"], [["I", "me", "Call me."], ["you", "you", "This is for you."], ["he", "him", "I see him."], ["she", "her", "I know her."],
                                               ["it", "it", "I love it."], ["we", "us", "Help us."], ["they", "them", "I love them."]]),
        EX("t7l3-s1"), EX("t7l3-s3"), EX("t7l3-s4"), EX("t7l3-s12"),
        WARN("- ✗ *I love she.* → ✓ *I love **her**.*\n- ✗ *Me call.* (\"me liga\") → ✓ *Call **me**.* (o pronome vem **depois** do verbo)\n- ✗ *I see he every day.* → ✓ *I see **him** every day.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-pronome-preposicao", "Depois de preposição: with us, for you, to her", 5, [
        T("Depois de preposição, também vem o pronome objeto: *with **us***, *for **you***, *to **her***, *for **me***. "
          "Isso vale para os phrasal verbs do T2: *Look at **him**.* *Listen to **her**.* E para *wait for*: *Wait for **me**!*"),
        PAT("Preposição", "<with / for / to / at>", "<me / you / him / her / it / us / them>"),
        EX("t7l3-s13"), EX("t7l3-s14"), EX("t7l3-s7"), EX("t7l3-s9"),
        WARN("- ✗ *with I* → ✓ *with **me***\n- ✗ *Wait me.* → ✓ *Wait **for** me.*\n- ✗ *Call to me.* → ✓ *Call me.* (*call* não leva preposição)"),
        TIP("**Pronúncia:** na fala rápida, os pronomes objeto ficam fracos: *him* soa \"im\" (*I see 'im*), *her* soa \"ər\", *them* soa \"ðəm\" e até \"əm\" (*Tell 'em*). O *h* quase desaparece."),
    ], practice=["e4", "e5", "e6"]),
    G("g-excuse-me", "Excuse me × Sorry", 3, [
        T("**Excuse me** pede licença **antes**: para chamar alguém, passar ou fazer uma pergunta. **Sorry** pede desculpa **depois** de um erro, ou pede para repetir (*Sorry?*, do T1)."),
        EX("t7l3-s11"),
        CULT("Nos EUA, *Excuse me* abre quase toda conversa com um desconhecido: no metrô, na loja, na rua. Começar direto com a pergunta (ou com *Hey!*) pode soar brusco."),
    ], practice=["e8", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "I love ___. (ela)", ["her", "she", "hers"], 0),
    MC("e2", "grammar", "Como se diz \"Me liga\"?", "Escolha a frase certa.", ["Call me.", "Me call.", "Call to me."], 0),
    FB("e3", "grammar", "Complete: \"Você conhece ele?\"", "Do you know [[1]]?", [["him"]]),
    FB("e4", "grammar", "Complete: \"A Bia trabalha com a gente.\"", "Bia works with [[1]].", [["us"]]),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["Wait for me!", "Wait me!", "Wait to me!"], 0),
    MC("e6", "grammar", "Complete a resposta.", "Do you like cats? Yes, I love ___.", ["them", "they", "their"], 0, "*Cats* = eles → objeto *them*."),
    MC("e7", "vocabulary", "O que significa *meet* em *Nice to meet you*?", "Nice to meet you.", ["conhecer", "comer", "ver"], 0),
    MC("e8", "vocabulary", "Você quer chamar a atenção de uma pessoa na rua. O que diz?", "___, is this your bag?", ["Excuse me", "Sorry", "Thank you"], 0),
    MC("e9", "vocabulary", "Você pisou no pé de alguém sem querer. O que diz?", "Escolha a frase.", ["Sorry!", "Excuse me?", "Help!"], 0),
    LS("e10", "Qual frase você ouviu?", "t7l3-s5", "choose_text",
       ["Linda's son visits her twice a month.", "Linda's son visits him twice a month.", "Linda's son visits her once a month."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l3-s8", "choose_translation",
       ["Mostra as suas fotos para a gente!", "Mostra as nossas fotos para eles!", "Dá as suas fotos para a gente!"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l3-s9", "dictation", accept=["Wait for me!"]),
    ORD("e13", "Monte a frase: \"Dá este livro para ela, por favor.\"", sentence="t7l3-s7", use=P),
]

LESSON = lesson(
    "basico-t7-l3", TOPIC, "Pronomes objeto",
    "Me, you, him, her, it, us e them depois do verbo e da preposição, verbos com objeto e a diferença entre Excuse me e Sorry.",
    ["Usar os pronomes objeto depois do verbo", "Usar os pronomes objeto depois de preposição (with us, for you)",
     "Pedir licença com Excuse me e se desculpar com Sorry"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
