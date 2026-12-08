from alpha import *

TOPIC = "pre-intermediario-t1"
# "+ed" libera o past simple regular (verbo + -ed) na lista branca a partir desta lição
LEX = ["+ed"]

SENTENCES = [
    S("t1l3-s1", "We stayed at home on Christmas Day.", "Nós ficamos em casa no dia de Natal.", highlight=["stayed"]),
    S("t1l3-s2", "Rafa cooked dinner, and we watched a movie.", "O Rafa fez o jantar, e nós assistimos a um filme.", highlight=["cooked", "watched"]),
    S("t1l3-s3", "I enjoyed the party a lot.", "Eu curti muito a festa.", highlight=["enjoyed"],
      note="*Enjoy* precisa de objeto: *I enjoyed the party*, *I enjoyed it*."),
    S("t1l3-s4", "Emma invited her friends to her house.", "A Emma convidou os amigos para a casa dela.", highlight=["invited"]),
    S("t1l3-s5", "Sam decided to stay in Mexico for a month.", "O Sam decidiu ficar no México por um mês.", highlight=["decided"]),
    S("t1l3-s6", "Sam's family planned a trip to the beach.", "A família do Sam planejou uma viagem para a praia.", highlight=["planned"]),
    S("t1l3-s7", "Linda moved to Chicago from New York.", "A Linda se mudou de Nova York para Chicago.", highlight=["moved"]),
    S("t1l3-s8", "I carried the bags to the car.", "Eu carreguei as sacolas até o carro.", highlight=["carried"]),
    S("t1l3-s9", "Bia tried the tacos, and she loved them.", "A Bia experimentou os tacos e adorou.", highlight=["tried", "loved"]),
    S("t1l3-s10", "We laughed a lot at the movie.", "Nós rimos muito do filme.", highlight=["laughed"]),
    S("t1l3-s11", "The baby next door cried at night.", "O bebê do apartamento ao lado chorou à noite.", highlight=["cried"]),
    S("t1l3-s12", "Linda rested on the sofa in the afternoon.", "A Linda descansou no sofá à tarde.", highlight=["rested"]),
    S("t1l3-s13", "Emma received a message from Tom.", "A Emma recebeu uma mensagem do Tom.", highlight=["received"]),
    S("t1l3-s14", "It snowed on Christmas Day.", "Nevou no dia de Natal.", highlight=["snowed"]),
    S("t1l3-s15", "We visited Linda, and she invited us to dinner.", "Nós visitamos a Linda, e ela nos convidou para jantar.",
      highlight=["visited", "invited"]),
]

SITUATIONS = [
    SIT("t1l3-d1", "As festas de cada um",
        "No almoço, a Emma e a Bia contam como passaram os dias de folga.",
        [
            L("t1l3-d1-1", "emma", "My holidays were great. I stayed with my parents.", "As minhas festas foram ótimas. Eu fiquei com os meus pais."),
            L("t1l3-d1-2", "bia", "That's nice! Were your cousins there too?", "Que legal! Os seus primos estavam lá também?"),
            L("t1l3-d1-3", "emma", "Yes, they were. We cooked together, and we played games every night.", "Estavam, sim. Nós cozinhamos juntos e jogamos todas as noites."),
            L("t1l3-d1-4", "bia", "Rafa and I stayed at home. We watched movies and relaxed.", "Eu e o Rafa ficamos em casa. Assistimos a filmes e descansamos."),
            L("t1l3-d1-5", "emma", "Oh, and Linda? Was she alone?", "Ah, e a Linda? Ela estava sozinha?"),
            L("t1l3-d1-6", "bia", "No. Her family visited her, and she invited us to dinner.", "Não. A família dela a visitou, e ela nos convidou para jantar."),
            L("t1l3-d1-7", "emma", "Wow! Linda cooked dinner for you?", "Nossa! A Linda fez o jantar para vocês?"),
            L("t1l3-d1-8", "bia", "Yes! We laughed a lot. It was a wonderful night.", "Sim! Nós rimos muito. Foi uma noite maravilhosa."),
        ], 2),
    SIT("t1l3-d2", "O Natal do Rafa",
        "Na academia, o Rafa conta para a Emma como foi o primeiro Natal dele em Chicago.",
        [
            L("t1l3-d2-1", "emma", "Rafa! How was your first Christmas in Chicago?", "Rafa! Como foi o seu primeiro Natal em Chicago?"),
            L("t1l3-d2-2", "rafa", "It was cold, but I enjoyed it a lot.", "Estava frio, mas eu curti muito.",
              note="O Rafa quase disse *I enjoyed a lot* (✗). *Enjoy* sempre pede um objeto: *I enjoyed it*."),
            L("t1l3-d2-3", "emma", "Was there snow?", "Teve neve?"),
            L("t1l3-d2-4", "rafa", "Yes! It snowed on Christmas Day. Bia cried. It was her first snow!", "Teve! Nevou no dia de Natal. A Bia chorou. Foi a primeira neve dela!"),
            L("t1l3-d2-5", "emma", "That's nice! And the food?", "Que fofo! E a comida?"),
            L("t1l3-d2-6", "rafa", "I cooked a Brazilian dinner. Bia tried it, and she loved it.", "Eu fiz um jantar brasileiro. A Bia experimentou e adorou."),
            L("t1l3-d2-7", "emma", "You cooked? Sam is a good teacher!", "Você cozinhou? O Sam é um bom professor!"),
        ], 2),
]

VOCAB = [
    V("v2-stay", "stay", "ficar (num lugar), hospedar-se", "verbo", "steɪ", "t1l3-s1",
      note="Regular: *stayed* (o *y* depois de vogal fica). *Stay* é \"permanecer\", não \"estar\": *I stayed at home* = fiquei em casa."),
    V("v2-enjoy", "enjoy", "aproveitar, curtir, gostar de", "verbo", "ɪnˈdʒɔɪ", "t1l3-s3",
      note="Sempre com objeto: *I enjoyed the party / I enjoyed it*. ✗ *I enjoyed.*"),
    V("v2-invite", "invite", "convidar", "verbo", "ɪnˈvaɪt", "t1l3-s4",
      note="Passado *invited* /ɪnˈvaɪtɪd/: depois de *t*, o -ed ganha sílaba."),
    V("v2-decide", "decide", "decidir", "verbo", "dɪˈsaɪd", "t1l3-s5",
      note="*Decide to* + verbo: *She decided to stay*. Passado *decided* /dɪˈsaɪdɪd/."),
    V("v2-plan", "plan", "planejar; plano", "verbo", "plæn", "t1l3-s6",
      note="Passado *planned*: consoante dobrada (vogal curta + consoante no fim)."),
    V("v2-move", "move", "mudar-se; mover", "verbo", "muːv", "t1l3-s7",
      note="*Move to* + cidade = mudar-se para: *She moved to Chicago*. Passado *moved* /muːvd/."),
    V("v2-carry", "carry", "carregar, levar (nos braços, nas mãos)", "verbo", "ˈkeri", "t1l3-s8",
      note="Consoante + *y* → *carried*. Não confunda com *car* /kɑːr/."),
    V("v2-try", "try", "experimentar, provar; tentar", "verbo", "traɪ", "t1l3-s9",
      note="Passado *tried*. Para roupa, você já conhece *try on* (A1)."),
    V("v2-laugh", "laugh", "rir", "verbo", "læf", "t1l3-s10",
      note="O *gh* soa /f/: \"léf\". *Laugh at* = rir de algo. Passado *laughed* /læft/."),
    V("v2-cry", "cry", "chorar", "verbo", "kraɪ", "t1l3-s11", note="Passado *cried* /kraɪd/."),
    V("v2-rest", "rest", "descansar; descanso", "verbo", "rest", "t1l3-s12",
      note="Falso amigo: *rest* não é \"resto\" (isso é *the rest*, no B1). Passado *rested* /ˈrestɪd/."),
    V("v2-receive", "receive", "receber", "verbo", "rɪˈsiːv", "t1l3-s13",
      note="Mais formal. Na conversa, é comum *get*: *I got a message* (o passado *got* chega no T2)."),
]

GRAMMAR = [
    G("g-past-regular", "O past simple regular: verbo + -ed", 6, [
        T("O **past simple** conta ações terminadas no passado: *I cooked dinner* (eu fiz o jantar), *It snowed* (nevou).\n\n"
          "Nos verbos **regulares**, basta acrescentar **-ed**. A forma é **a mesma para todas as pessoas**, inclusive *he/she/it*: nada de -s."),
        TB(["Presente", "Passado", "Exemplo"],
           [["I stay", "I stayed", "I stayed at home."], ["she cooks", "she cooked", "She cooked dinner."],
            ["we watch", "we watched", "We watched a movie."], ["it snows", "it snowed", "It snowed on Christmas Day."]]),
        PAT("Afirmativa", "<sujeito>", "<verbo + ed>", "<resto>"),
        EX("t1l3-s1"), EX("t1l3-s2"), EX("t1l3-s14"),
        WARN("✗ *She cookeds dinner.* → ✓ *She cooked dinner.* (no passado, a 3ª pessoa não leva -s)\n\n"
             "✗ *Yesterday I cook dinner.* → ✓ *Yesterday I cooked dinner.*"),
    ], practice=["e1", "e2", "e10"]),
    G("g-past-spelling", "A grafia do -ed", 5, [
        T("Quatro regras cobrem quase todos os verbos regulares:\n\n"
          "1. A maioria: **+ed** → *work → worked*, *stay → stayed*.\n"
          "2. Termina em **e**: **+d** → *live → lived*, *invite → invited*.\n"
          "3. **Consoante + y**: troca por **-ied** → *study → studied*, *carry → carried*, *try → tried*. Com vogal + y, o *y* fica: *play → played*, *enjoy → enjoyed*.\n"
          "4. **Uma vogal + uma consoante** no fim de palavra curta: **dobra** → *plan → planned*, *stop → stopped*, *chat → chatted*."),
        TB(["Regra", "Base", "Passado"],
           [["+ed", "watch", "watched"], ["+d", "move", "moved"], ["consoante + y", "carry", "carried"], ["vogal + y", "enjoy", "enjoyed"],
            ["dobra", "plan", "planned"]]),
        EX("t1l3-s6"), EX("t1l3-s8"), EX("t1l3-s9"),
        TIP("No inglês americano, *travel* não dobra: *traveled*. O britânico escreve *travelled*."),
    ], practice=["e3", "e4"]),
    G("g-past-ed-sound", "Os três sons do -ed", 5, [
        T("O -ed **não** é uma sílaba nova na maioria dos verbos. Ele tem três sons:\n\n"
          "- **/t/** depois de som surdo (p, k, f, s, sh, ch): *cooked* /kʊkt/, *watched* /wɑːtʃt/, *laughed* /læft/;\n"
          "- **/d/** depois dos outros sons: *stayed* /steɪd/, *moved* /muːvd/, *cried* /kraɪd/;\n"
          "- **/ɪd/**, com sílaba a mais, **só depois de t ou d**: *invited* /ɪnˈvaɪtɪd/, *decided* /dɪˈsaɪdɪd/, *rested* /ˈrestɪd/."),
        TB(["Som", "Exemplos"], [["/t/", "cooked, watched, laughed, worked"], ["/d/", "stayed, moved, cried, played"], ["/ɪd/", "invited, decided, rested, visited"]]),
        EX("t1l3-s10"), EX("t1l3-s4"), EX("t1l3-s12"),
        WARN("✗ \"cooked\" lido como \"cuqued\", com sílaba a mais → ✓ /kʊkt/, uma sílaba só. Só *t* e *d* antes do -ed ganham o /ɪd/."),
        CULT("Nas conversas da primeira semana do ano, o past simple aparece o tempo todo: *We stayed home*, *We visited family*, *I relaxed*. Uma resposta curta e um detalhe já bastam para puxar conversa."),
    ], practice=["e5", "e6", "e7"]),
]

EXERCISES = [
    FB("e1", "grammar", "Complete com o passado de *stay*.", "We [[1]] at home on Christmas Day.", [["stayed"]],
       "Vogal + y: o *y* fica. *Stay → stayed*."),
    MC("e2", "grammar", "Complete com o passado.", "Rafa ___ dinner, and we watched a movie.",
       ["cooked", "cooks", "cookeds"], 0, "No passado, a forma é a mesma para todas as pessoas: **cooked**, sem -s."),
    FB("e3", "grammar", "Complete com o passado de *carry*.", "I [[1]] the bags to the car.", [["carried"]],
       "Consoante + y → **-ied**: *carried*."),
    MC("e4", "grammar", "Qual é o passado de *plan*?", "Sam's family ___ a trip to the beach.",
       ["planned", "planed", "planied"], 0, "Vogal curta + uma consoante: dobra. **Planned**."),
    MC("e5", "phonetic", "Em qual verbo o -ed ganha uma sílaba a mais (/ɪd/)?", "Escolha o verbo.",
       ["invited", "cooked", "stayed"], 0, "Só depois de *t* ou *d*: *invi**t**ed* /ɪnˈvaɪtɪd/. *Cooked* /kʊkt/ e *stayed* /steɪd/ têm uma sílaba a menos."),
    MC("e6", "phonetic", "Como termina a pronúncia de *laughed*?", "We laughed a lot at the movie.",
       ["/t/, como em \"léft\"", "/ɪd/, com sílaba a mais", "/d/, vibrado"], 0, "Depois do som /f/ (surdo), o -ed soa /t/: /læft/."),
    MC("e7", "vocabulary", "O que significa *rest* na frase?", "Linda rested on the sofa in the afternoon.",
       ["descansou", "restou", "arrumou"], 0, "Falso amigo: *rest* é **descansar**."),
    ORD("e8", "Monte a frase: \"A Emma convidou os amigos para a casa dela.\"", sentence="t1l3-s4", distractors=["invites"]),
    LS("e9", "Qual frase você ouviu?", "t1l3-s9", "choose_text",
       ["Bia tried the tacos, and she loved them.", "Bia tries the tacos, and she loves them.", "Bia tried the tacos, but she hated them."], 0),
    MC("e10", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["Yesterday I enjoyed the party.", "Yesterday I enjoy the party.", "Yesterday I enjoyed."], 0,
       "*Yesterday* pede o passado, e *enjoy* precisa de objeto."),
    LS("e11", "O que significa a frase que você ouviu?", "t1l3-s7", "choose_translation",
       ["A Linda se mudou de Nova York para Chicago.", "A Linda visitou Nova York e Chicago.", "A Linda mora em Nova York."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t1l3-s14", "dictation", accept=["It snowed on Christmas Day."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t1-l3", TOPIC, "O que você fez? (-ed)",
    "O past simple regular: verbo + -ed para todas as pessoas, as regras de grafia e os três sons do -ed.",
    ["Contar ações terminadas no passado com verbos regulares", "Escrever o -ed certo (stayed, moved, carried, planned)",
     "Pronunciar o -ed como /t/, /d/ ou /ɪd/"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
