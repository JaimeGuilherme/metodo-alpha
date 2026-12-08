from alpha import *

TOPIC = "pre-intermediario-t2"
LEX = ["grew", "became"]

SENTENCES = [
    S("t2l4-s1", "I grew up in Belo Horizonte.", "Eu cresci em Belo Horizonte.", highlight=["grew up"]),
    S("t2l4-s2", "Bia was born on May 5, 2000.", "A Bia nasceu em 5 de maio de 2000.", tts="Bia was born on May fifth, two thousand."),
    S("t2l4-s3", "Linda was born in New York in the 1960s.", "A Linda nasceu em Nova York nos anos 1960.",
      tts="Linda was born in New York in the nineteen sixties."),
    S("t2l4-s4", "She grew up in Brooklyn, in New York.", "Ela cresceu no Brooklyn, em Nova York.", highlight=["grew up"]),
    S("t2l4-s5", "Linda went to college in New York.", "A Linda fez faculdade em Nova York.", highlight=["went to college"]),
    S("t2l4-s6", "She became a teacher in 1988.", "Ela se tornou professora em 1988.", tts="She became a teacher in nineteen eighty-eight.",
      highlight=["became"]),
    S("t2l4-s7", "Linda moved to Chicago in the 1990s.", "A Linda se mudou para Chicago nos anos 1990.",
      tts="Linda moved to Chicago in the nineteen nineties."),
    S("t2l4-s8", "My sister Carol got married in 2024.", "A minha irmã Carol se casou em 2024.",
      tts="My sister Carol got married in twenty twenty-four.", highlight=["got married"]),
    S("t2l4-s9", "Rafa went to university in Belo Horizonte.", "O Rafa fez faculdade em Belo Horizonte."),
    S("t2l4-s10", "Sam was a teenager when his family moved to Chicago.", "O Sam era adolescente quando a família dele se mudou para Chicago.",
      highlight=["was a teenager when"]),
    S("t2l4-s11", "When Sam was a kid, he lived in a village in Mexico.", "Quando o Sam era criança, ele morava num vilarejo no México.",
      highlight=["When", "was a kid"]),
    S("t2l4-s12", "Bia wants to become a famous designer.", "A Bia quer se tornar uma designer famosa.", highlight=["become", "famous"]),
    S("t2l4-s13", "Where did you grow up?", "Onde você cresceu?", highlight=["grow up"]),
    S("t2l4-s14", "Davi was born in 2007.", "O Davi nasceu em 2007.", tts="Davi was born in two thousand seven."),
    S("t2l4-s15", "Tom and Kate got married in a small town.", "O Tom e a Kate se casaram numa cidade pequena.", highlight=["got married", "town"]),
]

SITUATIONS = [
    SIT("t2l4-d1", "A biografia da Linda",
        "Sábado, 6 de fevereiro. A Bia precisa escrever uma biografia para a lição de casa de inglês e entrevista a Linda.",
        [
            L("t2l4-d1-1", "bia", "Linda, can I ask you some questions? It's for my English homework.", "Linda, posso te fazer umas perguntas? É para a minha lição de casa de inglês."),
            L("t2l4-d1-2", "linda", "Of course! What do you want to know?", "Claro! O que você quer saber?"),
            L("t2l4-d1-3", "bia", "Where were you born?", "Onde você nasceu?"),
            L("t2l4-d1-4", "linda", "I was born in New York, in Brooklyn.", "Eu nasci em Nova York, no Brooklyn."),
            L("t2l4-d1-5", "bia", "Did you grow up there too?", "Você cresceu lá também?"),
            L("t2l4-d1-6", "linda", "Yes, I did. I went to college in New York, and I became a teacher there.", "Cresci, sim. Fiz faculdade em Nova York e virei professora lá."),
            L("t2l4-d1-7", "bia", "When did you move to Chicago?", "Quando você se mudou para Chicago?"),
            L("t2l4-d1-8", "linda", "In the 1990s. My son Daniel was a baby.", "Nos anos 1990. O meu filho Daniel era bebê.",
              tts="In the nineteen nineties. My son Daniel was a baby."),
            L("t2l4-d1-9", "bia", "Was it difficult?", "Foi difícil?"),
            L("t2l4-d1-10", "linda", "Yes, a little. But now Chicago is my home.", "Foi, um pouco. Mas agora Chicago é a minha casa."),
        ], 2),
    SIT("t2l4-d2", "Aniversário em dezembro",
        "Na academia, a Emma e o Rafa conversam no intervalo do treino.",
        [
            L("t2l4-d2-1", "emma", "Rafa, when is your birthday?", "Rafa, quando é o seu aniversário?"),
            L("t2l4-d2-2", "rafa", "I was born on December 12, 1998.", "Eu nasci em 12 de dezembro de 1998.",
              tts="I was born on December twelfth, nineteen ninety-eight.",
              note="O Rafa quase disse *I was born in 1998, December* (✗). Em inglês: *on December 12, 1998* ou *in December 1998*."),
            L("t2l4-d2-3", "emma", "You're twenty-eight now!", "Você está com vinte e oito agora!"),
            L("t2l4-d2-4", "rafa", "Yes. I grew up in Belo Horizonte, like Bia.", "É. Eu cresci em Belo Horizonte, como a Bia."),
            L("t2l4-d2-5", "emma", "Did you know Bia when you were kids?", "Você conhecia a Bia quando vocês eram crianças?"),
            L("t2l4-d2-6", "rafa", "No. We met when we were teenagers. It's a long story!", "Não. A gente se conheceu quando éramos adolescentes. É uma longa história!"),
            L("t2l4-d2-7", "emma", "I love stories! Tell me!", "Eu adoro histórias! Me conta!"),
            L("t2l4-d2-8", "rafa", "Next time. Now let's run!", "Da próxima vez. Agora vamos correr!"),
        ], 2),
]

VOCAB = [
    V("v2-grow-up", "grow up", "crescer (ser criado)", "phrasal verb", "ˌɡroʊ ˈʌp", "t2l4-s1",
      note="Item 24 da trilha. Irregular: *grow – grew – grown*. *Grow up* é crescer como pessoa, num lugar: *I grew up in Belo Horizonte*.",
      tags=["phrasal-verb"]),
    V("v2-university", "university", "universidade", "substantivo", "ˌjuːnɪˈvɝːsəti", "t2l4-s9",
      note="Começa com som de *y*: *a university* (não *an*)."),
    V("v2-college", "college", "faculdade", "substantivo", "ˈkɑːlɪdʒ", "t2l4-s5",
      note="Falso amigo: nos EUA, *college* é a faculdade, não o colégio. *Go to college* = fazer faculdade."),
    V("v2-kid", "kid", "criança, filho (informal)", "substantivo", "kɪd", "t2l4-s11",
      note="Informal para *child*. *When I was a kid* = quando eu era criança."),
    V("v2-teenager", "teenager", "adolescente", "substantivo", "ˈtiːneɪdʒər", "t2l4-s10",
      note="De *thirteen* a *nineteen*: as idades com *-teen*."),
    V("v2-village", "village", "vilarejo, aldeia", "substantivo", "ˈvɪlɪdʒ", "t2l4-s11", note="Menor que *town*."),
    V("v2-town", "town", "cidade pequena", "substantivo", "taʊn", "t2l4-s15",
      note="*Town* é menor que *city*. *Downtown* (T1) é o centro da cidade."),
    V("v2-get-married", "get married", "casar-se", "expressão", "ˌɡet ˈmerid", "t2l4-s8",
      note="*Get married* = o ato de casar (*got married in 2024*). *Be married* = ser casado (A1)."),
    V("v2-become", "become", "tornar-se, virar", "verbo", "bɪˈkʌm", "t2l4-s12",
      note="Irregular: *become – became – become*. *Become a teacher* = virar professor."),
    V("v2-famous", "famous", "famoso", "adjetivo", "ˈfeɪməs", "t2l4-s12", note="*Famous for* = famoso por: *Chicago is famous for pizza*."),
]

GRAMMAR = [
    G("g-biografia", "Contar uma vida: born, grew up, moved, got married", 6, [
        T("As expressões de uma biografia:\n\n"
          "- **was born** (nasceu): sempre com *was/were*;\n"
          "- **grew up** (cresceu, foi criado);\n"
          "- **went to college / university** (fez faculdade);\n"
          "- **became** + profissão (virou, tornou-se);\n"
          "- **moved to** + lugar (mudou-se para);\n"
          "- **got married** (casou-se)."),
        TB(["Base", "Passado", "Exemplo"],
           [["grow up", "grew up", "She grew up in Brooklyn."], ["become", "became", "She became a teacher."],
            ["get married", "got married", "Carol got married in 2024."]]),
        EX("t2l4-s1"), EX("t2l4-s6"), EX("t2l4-s8"),
        WARN("✗ *I born in Brazil.* → ✓ *I was born in Brazil.*\n\n✗ *She married in 2024.* sozinho soa formal → ✓ *She got married in 2024.*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-datas-anos", "Anos, décadas e datas: in e on", 6, [
        T("Como se leem os anos:\n\n"
          "- até 1999, em pares: *1988* = *nineteen eighty-eight*;\n"
          "- de 2000 a 2009: *2000* = *two thousand*, *2007* = *two thousand seven*;\n"
          "- de 2010 em diante, em pares: *2024* = *twenty twenty-four*.\n\n"
          "Décadas: *the 1990s* = *the nineteen nineties* (os anos 90).\n\n"
          "**in** + ano, mês ou década: *in 1998*, *in May 2000*, *in the 1990s*. **on** + data completa: *on May 5, 2000*."),
        TB(["Use", "Com", "Exemplo"],
           [["in", "ano, mês ou década", "in 2024, in May 2000, in the 1990s"], ["on", "data com dia", "on May 5, 2000"]]),
        EX("t2l4-s2"), EX("t2l4-s7"), EX("t2l4-s14"),
        WARN("✗ *I was born in 1998, December.* → ✓ *I was born in December 1998.* ou *on December 12, 1998.*"),
    ], practice=["e4", "e5", "e6"]),
    G("g-when-i-was", "When I was a kid…", 4, [
        T("Para falar de uma fase da vida, use **when** + passado de *be*: *When I was a kid* (quando eu era criança), "
          "*when we were teenagers* (quando éramos adolescentes). A frase com *when* pode vir antes (com vírgula) ou depois."),
        EX("t2l4-s11"), EX("t2l4-s10"),
        TIP("No português, \"era criança\" e \"morava\" são imperfeito. Em inglês, o past simple resolve: *When I was a kid, I lived in a village.*"),
        CULT("Nos EUA, *college* é qualquer faculdade, e a pergunta *Where did you go to college?* é comum entre adultos. *School* costuma ser a escola até o fim do ensino médio."),
    ], practice=["e7"]),
]

EXERCISES = [
    FB("e1", "grammar", "Complete com o passado de *grow up*.", "I [[1]] up in Belo Horizonte.", [["grew"]], "*Grow → grew*."),
    MC("e2", "grammar", "Complete a frase.", "Bia ___ born on May 5, 2000.", ["was", "is", "did"], 0, "*Nascer* em inglês é **was born**."),
    MC("e3", "vocabulary", "Complete: \"Ela se tornou professora em 1988.\"", "She ___ a teacher in 1988.", ["became", "become", "got"], 0,
       "*Become → became*."),
    MC("e4", "grammar", "Complete com a preposição.", "Linda moved to Chicago ___ the 1990s.", ["in", "on", "at"], 0,
       "Década pede **in**."),
    MC("e5", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I was born on December 12, 1998.", "I was born in 1998, December.", "I was born at December 12, 1998."], 0,
       "Data completa pede **on**, com o mês antes do dia."),
    MC("e6", "phonetic", "Como se lê *1988*?", "She became a teacher in 1988.",
       ["nineteen eighty-eight", "one thousand nine hundred eighty-eight", "nineteen eight eight"], 0, "Até 1999, os anos são lidos em pares."),
    MC("e7", "vocabulary", "O que é *college* nos EUA?", "Linda went to college in New York.", ["faculdade", "colégio", "escola de idiomas"], 0,
       "Falso amigo: *college* é a faculdade."),
    MC("e8", "vocabulary", "Qual é a menor?", "Escolha a palavra.", ["village", "town", "city"], 0, "*Village* < *town* < *city*."),
    ORD("e9", "Monte a pergunta: \"Onde você cresceu?\"", sentence="t2l4-s13", distractors=["grew"]),
    LS("e10", "Qual frase você ouviu?", "t2l4-s8", "choose_text",
       ["My sister Carol got married in 2024.", "My sister Carol gets married in 2024.", "My sister Carol got married in 2014."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l4-s10", "choose_translation",
       ["O Sam era adolescente quando a família dele se mudou para Chicago.", "O Sam se mudou para Chicago quando era criança.",
        "A família do Sam visitou Chicago quando ele era adolescente."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l4-s1", "dictation", accept=["I grew up in Belo Horizonte."], use=P),
]

LESSON = lesson(
    "pre-intermediario-t2-l4", TOPIC, "Uma vida em datas",
    "Biografias com was born, grew up, moved to, got married e became; anos, décadas e datas com in e on; when I was a kid.",
    ["Contar a história de uma vida", "Ler anos e décadas em inglês", "Usar in e on com datas", "Falar de fases da vida com when I was…"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
