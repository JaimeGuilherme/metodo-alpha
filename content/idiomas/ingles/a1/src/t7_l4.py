from alpha import *

TOPIC = "basico-t7"

SENTENCES = [
    S("t7l4-s1", "Soccer is fun, but tennis is boring.", "Futebol é divertido, mas tênis é chato.", highlight=["but"]),
    S("t7l4-s2", "Would you like tea or coffee?", "Você quer chá ou café?", highlight=["or"]),
    S("t7l4-s3", "Why do you like Chicago? Because it's beautiful.", "Por que você gosta de Chicago? Porque é bonita.", highlight=["Why", "Because"]),
    S("t7l4-s4", "Why are you tired? Because I work a lot.", "Por que você está cansado? Porque eu trabalho muito."),
    S("t7l4-s5", "I think English is difficult, but it's interesting.", "Eu acho o inglês difícil, mas é interessante.", highlight=["I think"]),
    S("t7l4-s6", "Tom is really funny.", "O Tom é muito engraçado."),
    S("t7l4-s7", "The game is great!", "O jogo é ótimo!"),
    S("t7l4-s8", "Bia's job is interesting.", "O trabalho da Bia é interessante."),
    S("t7l4-s9", "This movie is bad.", "Este filme é ruim."),
    S("t7l4-s10", "Is Japanese easy? No, it's difficult.", "Japonês é fácil? Não, é difícil."),
    S("t7l4-s11", "Rafa likes Chicago, but he hates Mondays.", "O Rafa gosta de Chicago, mas odeia segunda-feira."),
    S("t7l4-s12", "Sam is a student, and he works at the café.", "O Sam é estudante e trabalha no café."),
    S("t7l4-s13", "Life in Chicago is different.", "A vida em Chicago é diferente."),
    S("t7l4-s14", "This book is really good.", "Este livro é muito bom."),
]

SITUATIONS = [
    SIT("t7l4-d1", "Domingo triste",
        "Domingo à tarde. A Bia encontra o Rafa quieto no sofá.",
        [
            L("t7l4-d1-1", "bia", "Rafa, why are you sad?", "Rafa, por que você está triste?"),
            L("t7l4-d1-2", "rafa", "Because it's Sunday! Sundays are boring.", "Porque é domingo! Domingo é chato.",
              note="O Rafa quase disse *Because is Sunday*. Depois de *because* vem uma frase completa, com sujeito: *because **it's** Sunday*."),
            L("t7l4-d1-3", "bia", "I think you're tired. You work a lot.", "Eu acho que você está cansado. Você trabalha muito."),
            L("t7l4-d1-4", "rafa", "Yes, but I like my job. It's interesting.", "É, mas eu gosto do meu trabalho. É interessante."),
            L("t7l4-d1-5", "bia", "And English? Is it difficult for you?", "E o inglês? É difícil para você?"),
            L("t7l4-d1-6", "rafa", "Yes, it's difficult, but it's fun!", "É, é difícil, mas é divertido!"),
        ], 2),
    SIT("t7l4-d2", "Beisebol é chato?",
        "Segunda de manhã, no escritório. O Tom fala do jogo de beisebol do fim de semana.",
        [
            L("t7l4-d2-1", "tom", "Bia, do you like baseball?", "Bia, você gosta de beisebol?"),
            L("t7l4-d2-2", "bia", "I don't know. Is it fun?", "Não sei. É divertido?"),
            L("t7l4-d2-3", "tom", "It's great! But the games are really long.", "É ótimo! Mas os jogos são bem longos."),
            L("t7l4-d2-4", "emma", "I think baseball is boring.", "Eu acho beisebol chato."),
            L("t7l4-d2-5", "tom", "Why?", "Por quê?"),
            L("t7l4-d2-6", "emma", "Because the games are really long!", "Porque os jogos são bem longos!"),
            L("t7l4-d2-7", "tom", "Ha! Emma, you're funny.", "Rá! Emma, você é engraçada."),
        ], 2),
]

VOCAB = [
    V("v-good", "good", "bom, boa", "adjetivo", "ɡʊd", "t7l4-s14", note="O *oo* é curto: \"gud\". O contrário é *bad*."),
    V("v-bad", "bad", "ruim, mau", "adjetivo", "bæd", "t7l4-s9", note="Vogal aberta /æ/: \"bééd\". Não confunda com *bed* (cama)."),
    V("v-great", "great", "ótimo; grande (importante)", "adjetivo", "ɡreɪt", "t7l4-s7", note="Soa \"grêit\", não \"griit\"."),
    V("v-fun", "fun", "divertido; diversão", "adjetivo / substantivo", "fʌn", "t7l4-s1", note="*Fun* = divertido (a atividade). *Funny* = engraçado (a piada, a pessoa)."),
    V("v-funny", "funny", "engraçado", "adjetivo", "ˈfʌni", "t7l4-s6", note="*Tom is funny* = o Tom faz rir. *Tom is fun* = é divertido estar com o Tom."),
    V("v-boring", "boring", "chato, entediante", "adjetivo", "ˈbɔːrɪŋ", "t7l4-s1", note="*The game is boring* = o jogo é chato. Para a pessoa entediada, o inglês usa outra palavra (*bored*), que fica para o A2."),
    V("v-easy", "easy", "fácil", "adjetivo", "ˈiːzi", "t7l4-s10", note="O *s* soa /z/: \"Í-zi\"."),
    V("v-difficult", "difficult", "difícil", "adjetivo", "ˈdɪfɪkəlt", "t7l4-s5", note="Sílaba forte no começo: \"DÍ-fi-kəlt\"."),
    V("v-interesting", "interesting", "interessante", "adjetivo", "ˈɪntrəstɪŋ", "t7l4-s8", note="Três sílabas no americano: \"ÍN-trəs-tin\"."),
    V("v-beautiful", "beautiful", "bonito, lindo", "adjetivo", "ˈbjuːɾɪfəl", "t7l4-s3", note="Para lugares e pessoas. \"BIÚ-di-fəl\"."),
    V("v-think", "think", "achar, pensar", "verbo", "θɪŋk", "t7l4-s5", note="*I think…* = eu acho que… (sem *that* obrigatório). Começa com /θ/: língua entre os dentes."),
    V("v-different", "different", "diferente", "adjetivo", "ˈdɪfrənt", "t7l4-s13", note="Duas sílabas na fala: \"DÍF-rənt\"."),
]

GRAMMAR = [
    G("g-and-but-or", "And, but e or", 5, [
        T("Os conectivos juntam duas ideias numa frase só:\n\n"
          "- **and** (e): soma. *Sam is a student, **and** he works at the café.*\n"
          "- **but** (mas): contraste. *Soccer is fun, **but** tennis is boring.*\n"
          "- **or** (ou): escolha, muito comum em perguntas. *Tea **or** coffee?*\n\n"
          "Antes de *but*, costuma vir vírgula. Quando o sujeito se repete depois de *and* ou *but*, ele pode continuar: *Rafa likes Chicago, but **he** hates Mondays.*"),
        EX("t7l4-s12"), EX("t7l4-s1"), EX("t7l4-s11"), EX("t7l4-s2"),
    ], practice=["e1", "e2", "e3"]),
    G("g-why-because", "Why…? Because…", 6, [
        T("O português escreve \"por que\" na pergunta e \"porque\" na resposta. O inglês usa duas palavras diferentes: **Why…?** pergunta, **Because…** responde.\n\n"
          "Depois de *because* vem uma **frase completa**, com sujeito e verbo: *Because **it's** beautiful.* *Because **I work** a lot.*"),
        PAT("Pergunta", "Why", "<do you / are you / is it…>", "<…>?"),
        PAT("Resposta", "Because", "<sujeito + verbo…>."),
        EX("t7l4-s3"), EX("t7l4-s4"),
        WARN("- ✗ *Because is Sunday.* → ✓ *Because **it's** Sunday.* (o sujeito não some)\n- ✗ *Because yes.* (\"porque sim\") → em inglês, dê o motivo ou diga *I don't know.*\n- ✗ *Why you are sad?* → ✓ *Why **are you** sad?*"),
        TIP("**Pronúncia:** *because* soa \"bi-CÂZ\" /bɪˈkʌz/; na fala rápida, vira \"cuz\". *Why* começa com som de \"u\": \"uái\"."),
    ], practice=["e4", "e5", "e6"]),
    G("g-opiniao", "Dar opinião: I think…; fun × funny", 4, [
        T("Para dar opinião, comece com **I think** + frase: *I think English is difficult.* Para dizer que não acha, use *I don't think…*\n\n"
          "Atenção a dois adjetivos parecidos: **fun** = divertido (uma atividade, um lugar); **funny** = engraçado (faz rir)."),
        EX("t7l4-s5"), EX("t7l4-s6"), EX("t7l4-s13"),
        WARN("- ✗ *The party is funny.* (= a festa é cômica) → ✓ *The party is **fun**.*\n- ✗ *I am boring.* (= eu sou chato!) quando você quer dizer \"estou entediado\". Por enquanto, diga *This is boring.*"),
        CULT("Nos EUA, opiniões negativas costumam vir suavizadas: em vez de *It's bad*, é comum ouvir *It's not great* ou *I don't really like it*. *Great!* e *Interesting!* aparecem o tempo todo, às vezes só por educação."),
    ], practice=["e7", "e8", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete com o conectivo certo.", "Soccer is fun, ___ tennis is boring.", ["but", "and", "or"], 0, "Contraste → *but*."),
    MC("e2", "grammar", "Complete a pergunta.", "Would you like tea ___ coffee?", ["or", "but", "because"], 0),
    FB("e3", "grammar", "Complete: \"O Sam é estudante e trabalha no café.\"", "Sam is a student, [[1]] he works at the café.", [["and"]]),
    FB("e4", "grammar", "Complete a pergunta: \"Por que você está cansado?\"", "[[1]] are you tired?", [["Why"]]),
    MC("e5", "grammar", "Qual resposta está correta?", "Why are you sad?", ["Because it's Sunday.", "Because is Sunday.", "Why it's Sunday."], 0),
    MC("e6", "grammar", "Qual pergunta está correta?", "Escolha a pergunta certa.", ["Why do you like Chicago?", "Why you like Chicago?", "Because do you like Chicago?"], 0),
    MC("e7", "vocabulary", "A festa foi divertida. Qual palavra usar?", "The party is ___.", ["fun", "funny", "boring"], 0, "*Fun* = divertido; *funny* = engraçado."),
    MC("e8", "vocabulary", "Qual é o contrário de *easy*?", "easy ≠ ___", ["difficult", "different", "interesting"], 0),
    FB("e9", "vocabulary", "Complete: \"Eu acho o inglês difícil.\"", "I [[1]] English is difficult.", [["think"]]),
    LS("e10", "Qual frase você ouviu?", "t7l4-s11", "choose_text",
       ["Rafa likes Chicago, but he hates Mondays.", "Rafa likes Chicago, and he loves Mondays.", "Rafa hates Chicago, but he likes Mondays."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t7l4-s4", "choose_translation",
       ["Por que você está cansado? Porque eu trabalho muito.", "Você está cansado? Sim, eu trabalho muito.", "Por que você trabalha muito? Porque estou cansado."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t7l4-s6", "dictation", accept=["Tom is really funny."]),
    ORD("e13", "Monte a frase: \"A vida em Chicago é diferente.\"", sentence="t7l4-s13", use=P),
]

LESSON = lesson(
    "basico-t7-l4", TOPIC, "Por quê?",
    "And, but e or para ligar ideias, Why…? e Because…, I think… para dar opinião e adjetivos como fun, funny, boring e interesting.",
    ["Ligar ideias com and, but e or", "Perguntar com Why…? e responder com Because + frase completa", "Dar opinião com I think… e adjetivos"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
