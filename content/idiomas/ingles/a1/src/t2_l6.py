from alpha import *

TOPIC = "basico-t2"

SENTENCES = [
    S("t2l6-s1", "Look at this photo.", "Olhe esta foto."),
    S("t2l6-s2", "He's married, and his wife is a nurse.", "Ele é casado, e a esposa dele é enfermeira."),
    S("t2l6-s3", "I'm young in this photo.", "Eu estou jovem nesta foto."),
    S("t2l6-s4", "Who is this man?", "Quem é este homem?"),
    S("t2l6-s5", "And this woman? Is she his wife?", "E esta mulher? Ela é a esposa dele?"),
    S("t2l6-s6", "Good morning, Mr. Wilson.", "Bom dia, senhor Wilson."),
    S("t2l6-s7", "Mrs. Wilson is a doctor.", "A senhora Wilson é médica."),
    S("t2l6-s8", "Linda isn't married. She's Ms. Park.", "A Linda não é casada. Ela é a Ms. Park."),
    S("t2l6-s9", "Two men and three women are in the photo.", "Dois homens e três mulheres estão na foto."),
    S("t2l6-s10", "These photos are old.", "Estas fotos são antigas."),
]

SITUATIONS = [
    SIT("t2l6-d1", "As fotos da Linda",
        "Domingo à tarde. A Linda convida a Bia para entrar no apartamento dela e mostra um álbum de fotos.",
        [
            L("t2l6-d1-1", "linda", "Bia, come in, please! Sit down.", "Bia, entre, por favor! Sente-se."),
            L("t2l6-d1-2", "bia", "Thank you, Linda.", "Obrigada, Linda."),
            L("t2l6-d1-3", "linda", "Look at this photo. This is my family.", "Olhe esta foto. Esta é a minha família."),
            L("t2l6-d1-4", "bia", "Who is this man?", "Quem é este homem?"),
            L("t2l6-d1-5", "linda", "He's my son, Daniel. He's a doctor. He's married.", "É o meu filho, o Daniel. Ele é médico. Ele é casado."),
            L("t2l6-d1-6", "bia", "And this woman? Is she his wife?", "E esta mulher? Ela é a esposa dele?"),
            L("t2l6-d1-7", "linda", "Yes, she is. Her name is Grace. She's a nurse.", "Sim, é. O nome dela é Grace. Ela é enfermeira."),
            L("t2l6-d1-8", "bia", "And these children?", "E estas crianças?"),
            L("t2l6-d1-9", "linda", "They're their children, Leo and Mia. Leo is ten, and Mia is seven.",
              "São os filhos deles, o Leo e a Mia. O Leo tem dez anos, e a Mia tem sete.",
              note="*They're* (= *they are*) e *their* (deles) têm o mesmo som /ðer/. Só a escrita muda."),
            L("t2l6-d1-10", "bia", "Oh, nice! And this photo? Is that you?", "Ah, que legal! E esta foto? É você?"),
            L("t2l6-d1-11", "linda", "Yes! I'm young in this photo. I'm twenty.", "Sim! Estou jovem nesta foto. Tenho vinte anos."),
            L("t2l6-d1-12", "bia", "Linda, are you married?", "Linda, você é casada?"),
            L("t2l6-d1-13", "linda", "No, I'm not.", "Não, não sou."),
        ], 3),
    SIT("t2l6-d2", "Mrs. ou Ms.?",
        "Na segunda de manhã, no café, o Sam separa os pedidos com os nomes escritos nos copos.",
        [
            L("t2l6-d2-1", "sam", "Good morning, Bia! Is this Mrs. Park's cup?", "Bom dia, Bia! Este copo é da senhora Park?"),
            L("t2l6-d2-2", "bia", "Linda's cup? Yes, it is. She isn't married. She's Ms. Park.",
              "O copo da Linda? Sim, é. Ela não é casada. Ela é a Ms. Park."),
            L("t2l6-d2-3", "sam", "Oh, sorry! Ms. Park. And Mr. Wilson? Is he married?", "Ah, desculpe! Ms. Park. E o senhor Wilson? Ele é casado?"),
            L("t2l6-d2-4", "bia", "Yes, he is. His wife is Kate.", "Sim, é. A esposa dele é a Kate."),
        ], 1),
]

VOCAB = [
    V("v-photo", "photo", "foto", "substantivo", "ˈfoʊtoʊ", "t2l6-s1", note="Forma completa: *photograph*. Plural: *photos*."),
    V("v-married", "married", "casado, casada", "adjetivo", "ˈmerid", "t2l6-s2",
      note="Com *to be*: *He's married.* O contrário é *single* (solteiro)."),
    V("v-young", "young", "jovem, novo (de idade)", "adjetivo", "jʌŋ", "t2l6-s3",
      note="Para pessoas, o contrário de *old*. Para coisas, \"novo\" é *new*."),
    V("v-man", "man", "homem", "substantivo", "mæn", "t2l6-s4", note="Plural irregular: *men* /men/."),
    V("v-woman", "woman", "mulher", "substantivo", "ˈwʊmən", "t2l6-s5",
      note="Plural irregular: *women* /ˈwɪmɪn/. A pronúncia muda na primeira sílaba: \"UÚ-mən\" → \"UÍ-min\"."),
    V("v-mr", "Mr.", "senhor (antes do sobrenome)", "título", "ˈmɪstɚ", "t2l6-s6", note="Para homens: *Mr. Wilson*."),
    V("v-mrs", "Mrs.", "senhora (mulher casada, antes do sobrenome)", "título", "ˈmɪsɪz", "t2l6-s7",
      note="Para mulher casada que usa o sobrenome do marido: *Mrs. Wilson* (a Kate, esposa do Tom)."),
    V("v-ms", "Ms.", "senhora (para qualquer mulher, antes do sobrenome)", "título", "mɪz", "t2l6-s8",
      note="Neutro: não indica se a mulher é casada. É o mais seguro no trabalho."),
]

GRAMMAR = [
    G("g-titulos", "Mr., Mrs. e Ms.", 4, [
        T("Os títulos vêm **antes do sobrenome**, nunca antes do primeiro nome:\n\n"
          "- **Mr.** /ˈmɪstɚ/: homens;\n"
          "- **Mrs.** /ˈmɪsɪz/: mulher casada;\n"
          "- **Ms.** /mɪz/: qualquer mulher, sem indicar o estado civil."),
        EX("t2l6-s6"), EX("t2l6-s7"), EX("t2l6-s8"),
        WARN("✗ *Mrs. Linda* → ✓ *Mrs. Park*, *Ms. Park* ou simplesmente *Linda*. Diferente de \"Dona Linda\" em português, o título não combina com o primeiro nome."),
        CULT("Na dúvida sobre uma mulher, use **Ms.**: é neutro e é o padrão no trabalho. Entre colegas e vizinhos, o normal é o primeiro nome."),
    ], practice=["e5", "e6"]),
    G("g-revisao-t2", "Descrever pessoas numa foto", 5, [
        T("Tudo do Tópico 2 numa foto: **This is / These are**, possessivos, **'s**, **a/an** com profissão, idade com **to be** e estado civil."),
        EX("t2l6-s1"), EX("t2l6-s2"), EX("t2l6-s9"), EX("t2l6-s10"),
        TIP("Plurais irregulares desta lição: *man → men*, *woman → women* /ˈwɪmɪn/, *child → children*."),
    ], practice=["e1", "e3"]),
]

PASSAGE = ("This is Linda's family. Her son is Daniel. He's a doctor, and he's married. "
           "His wife is Grace. She's a nurse. Their children are Leo and Mia. Leo is ten, and Mia is seven.")

EXERCISES = [
    MC("e1", "vocabulary", "Qual é o plural de *woman*?", "one woman, two…", ["women", "womans", "womens"], 0),
    MC("e2", "vocabulary", "O que significa *married*?", "He's married.", ["casado", "solteiro", "jovem"], 0),
    FB("e3", "grammar", "Complete: \"Dois homens e três mulheres.\"", "Two [[1]] and three [[2]].", [["men"], ["women"]]),
    MC("e4", "vocabulary", "A Linda tem 20 anos na foto antiga. Ela está…", "In this photo, Linda is…", ["young", "old", "married"], 0),
    MC("e5", "grammar", "Como chamar a Linda Park de forma educada e neutra?", "Escolha a forma certa.",
       ["Ms. Park", "Mrs. Linda", "Mr. Park"], 0, "O título vai com o **sobrenome**, e *Ms.* serve para qualquer mulher."),
    MC("e6", "grammar", "Como se cumprimenta o Tom Wilson de forma formal?", "Good morning, ___.", ["Mr. Wilson", "Mr. Tom", "Mrs. Wilson"], 0),
    MC("e7", "reading", "Leia o texto e responda.", "Who is Grace?", ["Daniel's wife.", "Linda's daughter.", "Leo's sister."], 0,
       passage=PASSAGE),
    MC("e8", "reading", "Leia o texto e responda.", "How old is Mia?", ["She's seven.", "She's ten.", "She's twenty."], 0, passage=PASSAGE),
    LS("e9", "Qual frase você ouviu?", "t2l6-d1-9", "choose_text",
       ["They're their children, Leo and Mia. Leo is ten, and Mia is seven.",
        "They're their children, Leo and Mia. Leo is seven, and Mia is ten.",
        "They're her children, Leo and Mia. Leo is ten, and Mia is seven."], 0),
    LS("e10", "O que significa a frase que você ouviu?", "t2l6-s2", "choose_translation",
       ["Ele é casado, e a esposa dele é enfermeira.", "Ele não é casado, e a irmã dele é enfermeira.", "Ela é casada, e o marido dela é enfermeiro."], 0),
    ORD("e11", "Monte a pergunta: \"Quem é este homem?\"", sentence="t2l6-s4"),
    LS("e12", "Escreva a frase que você ouviu.", "t2l6-s1", "dictation", accept=["Look at this photo."], use=P),
]

LESSON = lesson(
    "basico-t2-l6", TOPIC, "Integração: as fotos de família da Linda",
    "Um álbum de fotos e uma conversa no café: tudo do Tópico 2, com Mr., Mrs. e Ms.",
    ["Descrever pessoas numa foto: parentesco, profissão, idade e estado civil", "Usar Mr., Mrs. e Ms. com o sobrenome",
     "Ler um texto curto sobre uma família"],
    25, 50, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
