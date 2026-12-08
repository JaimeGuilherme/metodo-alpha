from alpha import *

TOPIC = "basico-t2"

SENTENCES = [
    S("t2l1-s1", "What do you do?", "O que você faz? (Qual é a sua profissão?)", literal="O que você faz?",
      note="Pergunta sobre **trabalho**, não sobre o que a pessoa está fazendo agora."),
    S("t2l1-s2", "I'm a designer.", "Eu sou designer.", highlight=["a"]),
    S("t2l1-s3", "Emma is an engineer.", "A Emma é engenheira.", highlight=["an"]),
    S("t2l1-s4", "Tom is a manager.", "O Tom é gerente."),
    S("t2l1-s5", "Linda is a teacher.", "A Linda é professora."),
    S("t2l1-s6", "Sam is a barista.", "O Sam é barista."),
    S("t2l1-s7", "Are you a student?", "Você é estudante?"),
    S("t2l1-s8", "No, I'm not. I'm a doctor.", "Não, não sou. Sou médica."),
    S("t2l1-s9", "She's a nurse, and he's a driver.", "Ela é enfermeira, e ele é motorista."),
    S("t2l1-s10", "He isn't a waiter. He's a student.", "Ele não é garçom. Ele é estudante."),
    S("t2l1-s11", "Is she an engineer?", "Ela é engenheira?"),
    S("t2l1-s12", "Is he a doctor? Yes, he is.", "Ele é médico? Sim, é."),
    S("t2l1-s13", "It's a new job.", "É um emprego novo."),
    S("t2l1-s14", "I'm an engineer, and you're a designer.", "Eu sou engenheira, e você é designer."),
]

SITUATIONS = [
    SIT("t2l1-d1", "O que você faz?",
        "Almoço no escritório. A Emma e a Bia conversam sobre trabalho.",
        [
            L("t2l1-d1-1", "emma", "Bia, what do you do?", "Bia, o que você faz?"),
            L("t2l1-d1-2", "bia", "I'm a designer. And you?", "Sou designer. E você?"),
            L("t2l1-d1-3", "emma", "I'm an engineer.", "Sou engenheira."),
            L("t2l1-d1-4", "bia", "And Tom? Is he an engineer, too?", "E o Tom? Ele também é engenheiro?"),
            L("t2l1-d1-5", "emma", "No, he isn't. He's a manager.", "Não, não é. Ele é gerente."),
            L("t2l1-d1-6", "bia", "Is Linda a manager?", "A Linda é gerente?"),
            L("t2l1-d1-7", "emma", "No, she isn't. She's a teacher.", "Não, não é. Ela é professora."),
            L("t2l1-d1-8", "bia", "And Sam is a barista.", "E o Sam é barista."),
            L("t2l1-d1-9", "emma", "Yes! He's a student, too.", "Isso! Ele é estudante também."),
        ], 2),
    SIT("t2l1-d2", "Um emprego novo",
        "No café, o Sam pergunta à Bia sobre o trabalho dela.",
        [
            L("t2l1-d2-1", "sam", "Bia, is it a new job?", "Bia, é um emprego novo?"),
            L("t2l1-d2-2", "bia", "Yes, it is. I'm a designer.", "Sim, é. Sou designer."),
            L("t2l1-d2-3", "sam", "Nice! I'm a barista, and I'm a student.", "Legal! Eu sou barista, e sou estudante.",
              note="*Nice!* = Legal! Que bom! (o mesmo *nice* de *Nice to meet you*)."),
            L("t2l1-d2-4", "bia", "Oh, a student! Are you a teacher, too?", "Ah, estudante! Você também é professor?"),
            L("t2l1-d2-5", "sam", "No, I'm not!", "Não, não sou!"),
        ], 1),
]

VOCAB = [
    V("v-what-do-you-do", "What do you do?", "O que você faz? (profissão)", "expressão", "ˌwʌt də jə ˈduː", "t2l1-s1",
      note="Pergunta sobre trabalho. Responda com *I'm a…* / *I'm an…*. Não é \"o que você está fazendo?\"."),
    V("v-job", "job", "emprego, trabalho", "substantivo", "dʒɑːb", "t2l1-s13"),
    V("v-teacher", "teacher", "professor, professora", "substantivo", "ˈtiːtʃɚ", "t2l1-s5",
      note="Profissões não têm gênero em inglês: *teacher* serve para homem e mulher."),
    V("v-student", "student", "estudante, aluno, aluna", "substantivo", "ˈstuːdənt", "t2l1-s7",
      note="Começa direto no *s*: \"STUU-dənt\", não \"istudent\"."),
    V("v-doctor", "doctor", "médico, médica", "substantivo", "ˈdɑːktɚ", "t2l1-s8",
      note="Como título, vira *Dr.*: *Dr. Patel*."),
    V("v-nurse", "nurse", "enfermeiro, enfermeira", "substantivo", "nɝːs", "t2l1-s9",
      note="/ɝː/ é um \"êr\" fechado, com o *r* americano: \"nêrs\"."),
    V("v-engineer", "engineer", "engenheiro, engenheira", "substantivo", "ˌendʒɪˈnɪr", "t2l1-s3",
      note="Sílaba forte no fim: \"en-dji-NÍR\". Começa com vogal → *an engineer*."),
    V("v-designer", "designer", "designer", "substantivo", "dɪˈzaɪnɚ", "t2l1-s2",
      note="O *g* é mudo e o *s* soa /z/: \"di-ZÁI-nər\"."),
    V("v-manager", "manager", "gerente", "substantivo", "ˈmænɪdʒɚ", "t2l1-s4", note="Sílaba forte na primeira: \"MÉ-ni-djər\"."),
    V("v-waiter", "waiter", "garçom", "substantivo", "ˈweɪtɚ", "t2l1-s10",
      note="Para mulheres, também se usa *waitress*; hoje muita gente diz *server* para os dois."),
    V("v-driver", "driver", "motorista", "substantivo", "ˈdraɪvɚ", "t2l1-s9"),
    V("v-barista", "barista", "barista", "substantivo", "bəˈriːstə", "t2l1-s6", note="Sílaba forte no meio: \"bə-RÍIS-tə\"."),
]

GRAMMAR = [
    G("g-a-an", "A e an: o artigo \"um, uma\"", 6, [
        T("**A** e **an** significam \"um\" ou \"uma\" e vêm antes de um substantivo no **singular**. A escolha depende do **som** da palavra seguinte:\n\n"
          "- **a** antes de som de consoante: *a designer*, *a teacher*, *a job*;\n"
          "- **an** antes de som de vogal: *an engineer*, *an office*."),
        EX("t2l1-s2"), EX("t2l1-s3"), EX("t2l1-s13"),
        WARN("Em português, a profissão vem sem artigo (\"Sou engenheira\"). Em inglês, o artigo é **obrigatório**:\n\n"
             "- ✗ *I'm engineer.* → ✓ *I'm an engineer.*\n"
             "- ✗ *She's teacher.* → ✓ *She's a teacher.*"),
        TIP("**Pronúncia:** *a* e *an* são fracos, com o som /ə/ (schwa), um \"â\" bem curto e relaxado: *a teacher* = /ə ˈtiːtʃɚ/, *an engineer* = /ən ˌendʒɪˈnɪr/."),
    ], practice=["e2", "e3", "e7"], variations=[
        VAR("var-a-an", "Mesma estrutura, artigos diferentes", "Artigo", [
            ("a + consoante", "t2l1-s4"), ("an + vogal", "t2l1-s3"), ("a + consoante", "t2l1-s5"), ("an + vogal", "t2l1-s11")]),
    ]),
    G("g-profissao", "Perguntar e dizer a profissão", 5, [
        PAT("Pergunta", "What do you do?"),
        PAT("Resposta", "I'm", "a / an", "<profissão>."),
        EX("t2l1-s1"), EX("t2l1-s9"), EX("t2l1-s10"),
        T("Para confirmar uma profissão, use as perguntas com *to be* do Tópico 1: *Are you a student?* → *Yes, I am.* / *No, I'm not.*"),
        EX("t2l1-s7"), EX("t2l1-s8"), EX("t2l1-s11"),
        CULT("*What do you do?* é uma das primeiras perguntas numa conversa nos EUA, logo depois do nome. Tenha a sua resposta pronta."),
    ], practice=["e5", "e9"]),
]

EXERCISES = [
    MC("e1", "vocabulary", "Qual profissão é \"enfermeira\"?", "enfermeira", ["nurse", "doctor", "waiter"], 0),
    MC("e2", "grammar", "Complete com o artigo certo.", "Emma is ___ engineer.", ["an", "a", "—"], 0,
       "*Engineer* começa com som de vogal → **an**."),
    MC("e3", "grammar", "Complete com o artigo certo.", "Tom is ___ manager.", ["a", "an", "—"], 0,
       "*Manager* começa com som de consoante → **a**."),
    FB("e4", "grammar", "Complete: \"Ela é professora.\"", "She's [[1]] teacher.", [["a"]]),
    MC("e5", "grammar", "Alguém pergunta: *What do you do?* Qual é a resposta certa?", "What do you do?",
       ["I'm a designer.", "I'm designer.", "I'm fine, thank you."], 0,
       "*What do you do?* pergunta a profissão, e a profissão leva artigo: *I'm a designer.*"),
    ORD("e6", "Monte a frase: \"Ela é enfermeira, e ele é motorista.\"", sentence="t2l1-s9"),
    MC("e7", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I'm an engineer.", "I'm engineer.", "I'm a engineer."], 0,
       "Profissão sempre com artigo, e antes de vogal o artigo é *an*."),
    LS("e8", "Qual frase você ouviu?", "t2l1-s10", "choose_text",
       ["He isn't a waiter. He's a student.", "He's a waiter. He isn't a student.", "He isn't a driver. He's a student."], 0),
    LS("e9", "O que significa a pergunta que você ouviu?", "t2l1-s1", "choose_translation",
       ["O que você faz? (Qual é a sua profissão?)", "O que você está fazendo agora?", "Como você está?"], 0),
    FB("e10", "grammar", "Complete: \"Ela é engenheira?\"", "Is she [[1]] engineer?", [["an"]]),
    LS("e11", "Escreva a frase que você ouviu.", "t2l1-s4", "dictation", accept=["Tom is a manager."]),
    MC("e12", "vocabulary", "Como se diz \"motorista\"?", "motorista", ["driver", "waiter", "student"], 0),
    ORD("e13", "Monte a frase: \"Eu sou designer.\"", sentence="t2l1-s2", distractors=["an"], use=P),
]

LESSON = lesson(
    "basico-t2-l1", TOPIC, "Profissões e a/an",
    "What do you do?, as profissões mais comuns e o artigo a/an, obrigatório antes da profissão.",
    ["Perguntar e dizer a profissão", "Usar a e an pelo som da palavra seguinte", "Nunca esquecer o artigo antes da profissão"],
    20, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
