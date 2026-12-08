from alpha import *

TOPIC = "basico-t8"

SENTENCES = [
    S("t8l3-s1", "Write your last name first, please.", "Escreva o seu sobrenome primeiro, por favor."),
    S("t8l3-s2", "My date of birth is May 5, 2000.", "A minha data de nascimento é 5 de maio de 2000.", tts="My date of birth is May fifth, two thousand."),
    S("t8l3-s3", "What's your nationality? I'm Brazilian.", "Qual é a sua nacionalidade? Sou brasileira."),
    S("t8l3-s4", "Sign here, please.", "Assine aqui, por favor."),
    S("t8l3-s5", "Can you sign the form, please?", "Você pode assinar o formulário, por favor?"),
    S("t8l3-s6", "Write your signature here.", "Faça a sua assinatura aqui.", literal="Escreva a sua assinatura aqui."),
    S("t8l3-s7", "What city are you from? I'm from Belo Horizonte.", "De que cidade você é? Sou de Belo Horizonte."),
    S("t8l3-s8", "Chicago is in the state of Illinois.", "Chicago fica no estado de Illinois."),
    S("t8l3-s9", "What's your zip code? It's 60610.", "Qual é o seu CEP? É 60610.", tts="What's your zip code? It's six oh six one oh."),
    S("t8l3-s10", "What country are you from? I'm from Brazil.", "De que país você é? Sou do Brasil."),
    S("t8l3-s11", "I have a message for you.", "Tenho um recado para você."),
    S("t8l3-s12", "Bia's first name is Beatriz.", "O primeiro nome da Bia é Beatriz."),
]

EMAIL = ("Dear Ms. Park,\n\nThe light in my kitchen doesn't work. Can you help me, please? I'm at home every evening.\n\n"
         "Best,\nBia Martins\nApartment 3")
REPLY = "Hi, Bia,\n\nNo problem! I can come on Tuesday at six.\n\nThanks,\nLinda"

SITUATIONS = [
    SIT("t8l3-d1", "A carteirinha da biblioteca",
        "Sábado à tarde, na biblioteca do bairro. O Rafa preenche o formulário para tirar a carteirinha, com a ajuda da Bia.",
        [
            L("t8l3-d1-1", "bia", "Rafa, it's easy. Write your last name first.", "Rafa, é fácil. Escreva o sobrenome primeiro."),
            L("t8l3-d1-2", "rafa", "My last name? Costa. And then my first name, Rafael.", "O meu sobrenome? Costa. E depois o meu primeiro nome, Rafael.",
              note="O Rafa quase escreveu *Rafael Costa* na linha de *Last name*. Nos formulários americanos, o sobrenome costuma vir antes do primeiro nome."),
            L("t8l3-d1-3", "bia", "Good. What's your date of birth?", "Isso. Qual é a sua data de nascimento?"),
            L("t8l3-d1-4", "rafa", "December 12, 1998.", "12 de dezembro de 1998.", tts="December twelfth, nineteen ninety-eight."),
            L("t8l3-d1-5", "bia", "In the United States, the month comes first.", "Nos Estados Unidos, o mês vem primeiro."),
            L("t8l3-d1-6", "rafa", "OK. And my address?", "Beleza. E o meu endereço?"),
            L("t8l3-d1-7", "bia", "12 Clark Street, Apartment 3, Chicago. The zip code is 60610.", "Clark Street, 12, apartamento 3, Chicago. O CEP é 60610.",
              tts="Twelve Clark Street, apartment three, Chicago. The zip code is six oh six one oh."),
            L("t8l3-d1-8", "rafa", "And here? My signature?", "E aqui? A minha assinatura?"),
            L("t8l3-d1-9", "bia", "Yes. Sign here, please.", "Isso. Assine aqui, por favor."),
        ], 3),
]

VOCAB = [
    V("v-form", "form", "formulário", "substantivo", "fɔːrm", "t8l3-s5", note="Preencher um formulário: *fill out a form* (só para reconhecer)."),
    V("v-date-of-birth", "date of birth", "data de nascimento", "expressão", "ˌdeɪt əv ˈbɝːθ", "t8l3-s2", note="Nos formulários, às vezes abreviado: *DOB*."),
    V("v-nationality", "nationality", "nacionalidade", "substantivo", "ˌnæʃəˈnæləɾi", "t8l3-s3", note="A resposta é o adjetivo (*Brazilian*), com maiúscula."),
    V("v-signature", "signature", "assinatura", "substantivo", "ˈsɪɡnətʃɚ", "t8l3-s6", note="\"SÍG-nə-tchər\": aqui o *g* soa."),
    V("v-sign", "sign", "assinar; placa", "verbo / substantivo", "saɪn", "t8l3-s4", note="O *g* é mudo: \"sáin\". Também é placa: *a street sign*."),
    V("v-country", "country", "país", "substantivo", "ˈkʌntri", "t8l3-s10", note="\"KÂN-tri\". *The country* também é o campo (fora da cidade)."),
    V("v-city", "city", "cidade", "substantivo", "ˈsɪɾi", "t8l3-s7", note="Plural: *cities*. O *t* vira *r* rápido: \"SÍ-di\"."),
    V("v-state", "state", "estado", "substantivo", "steɪt", "t8l3-s8", note="Nos endereços, a sigla de duas letras: Illinois = *IL*."),
    V("v-zip-code", "zip code", "CEP", "substantivo", "ˈzɪp koʊd", "t8l3-s9", note="Cinco dígitos, lidos um a um: *60610* = \"six oh six one oh\"."),
    V("v-message", "message", "mensagem, recado", "substantivo", "ˈmesɪdʒ", "t8l3-s11", note="\"MÉ-sidj\", duas sílabas."),
]

GRAMMAR = [
    G("g-formulario", "O formulário americano", 6, [
        T("Os formulários dos EUA seguem uma ordem que surpreende o brasileiro: o **sobrenome vem antes** do primeiro nome, a data é **mês/dia/ano** (T4) e o endereço vai do número da casa até o CEP. "
          "Use o nome de documento: a Bia escreve *Beatriz*, e o Rafa escreve *Rafael*."),
        TB(["Campo", "O que escrever", "Exemplo"], [["Last name", "sobrenome", "Costa"], ["First name", "primeiro nome", "Rafael"], ["Date of birth", "mês/dia/ano", "12/12/1998"],
                                                    ["Nationality", "nacionalidade (com maiúscula)", "Brazilian"], ["Address", "número, rua, apartamento", "12 Clark Street, Apt. 3"],
                                                    ["City, State, Zip code", "cidade, sigla do estado, CEP", "Chicago, IL 60610"], ["Signature", "assinatura", "R. Costa"]]),
        EX("t8l3-s1"), EX("t8l3-s2"), EX("t8l3-s12"), EX("t8l3-s9"),
        WARN("- ✗ *Last name: Rafael Costa* → ✓ *Last name: Costa / First name: Rafael*\n- ✗ *Date of birth: 05/12/1998* para 5 de dezembro → ✓ *12/05/1998* (o mês vem primeiro)"),
    ], practice=["e1", "e2", "e3"]),
    G("g-maiusculas", "Maiúsculas e pontuação", 4, [
        T("Em inglês, levam **maiúscula** mais palavras do que em português: o pronome **I**, nomes, cidades, estados, países, **nacionalidades e línguas** (*Brazilian*, *Portuguese*), **dias e meses** (*Monday*, *May*). "
          "Toda frase começa com maiúscula e termina com ponto, interrogação ou exclamação."),
        EX("t8l3-s10"), EX("t8l3-s3"), EX("t8l3-s8"),
        TIP("**Pronúncia:** *sign* tem o *g* mudo (\"sáin\"), mas *signature* pronuncia o *g* (\"SÍG-nə-tchər\"). E *nationality* tem a força no *NA* do meio: \"na-chə-NÉ-li-di\"."),
    ], practice=["e4", "e9"]),
    G("g-mensagens", "Mensagens curtas: Dear… / Best,", 5, [
        T("E-mails e recados curtos têm três partes:\n\n"
          "1. **Saudação** com vírgula: *Dear Ms. Park,* (formal) ou *Hi, Bia,* (informal)\n"
          "2. **A mensagem**, em poucas frases, com o pedido claro (*Can you help me, please?*)\n"
          "3. **Fecho** com vírgula e o nome na linha de baixo: *Best,* (o mais comum no trabalho) ou *Thanks,*\n\n"
          "*Dear* vem com título e sobrenome (*Dear Ms. Park*) quando a mensagem é formal, e com o primeiro nome entre colegas (*Dear Emma*)."),
        EX("t8l3-s11"),
        WARN("- ✗ *Dear Linda Park, how are you? I hope…* (rodeios longos) → nos EUA, as mensagens vão direto ao ponto\n- ✗ *Kisses,* no trabalho → ✓ *Best,* ou *Thanks,*"),
        CULT("Nos EUA, o CEP (*zip code*) tem 5 dígitos, e o estado vai abreviado em 2 letras (*IL* para Illinois, *NY* para Nova York). E-mails de trabalho são curtos e diretos: *Best,* é o fecho neutro do dia a dia."),
    ], practice=["e5", "e6", "e7", "e8"]),
]

EXERCISES = [
    MC("e1", "grammar", "Num formulário americano, o que vai em *Last name*?", "Last name: ___", ["o sobrenome", "o primeiro nome", "o apelido"], 0),
    MC("e2", "grammar", "Como se escreve 3 de outubro de 1997 num formulário americano?", "Date of birth: ___", ["10/03/1997", "03/10/1997", "1997/03/10"], 0, "O mês vem primeiro."),
    FB("e3", "vocabulary", "Complete: \"Qual é a sua nacionalidade? Sou brasileira.\"", "What's your [[1]]? I'm Brazilian.", [["nationality"]]),
    MC("e4", "grammar", "Qual frase está com as maiúsculas certas?", "Escolha a frase certa.",
       ["I'm from Brazil, and I speak Portuguese.", "i'm from brazil, and i speak portuguese.", "I'm from Brazil, and I speak portuguese."], 0,
       "Em inglês, *I*, países e línguas levam maiúscula."),
    MC("e5", "reading", "Leia o e-mail da Bia e responda.", "What's the problem in Bia's apartment?",
       ["The kitchen light doesn't work.", "The TV doesn't work.", "The door doesn't open."], 0, passage=EMAIL),
    MC("e6", "reading", "Leia o e-mail da Bia e responda.", "Who is Ms. Park?", ["Linda.", "Emma.", "Bia."], 0, passage=EMAIL),
    MC("e7", "reading", "Leia a resposta e responda.", "When can Linda come?", ["On Tuesday at six.", "On Monday at six.", "On Tuesday at seven."], 0, passage=REPLY),
    MC("e8", "grammar", "Qual é o fecho mais comum de um e-mail de trabalho curto?", "___\nBia Martins", ["Best,", "Kisses,", "Dear,"], 0),
    MC("e9", "vocabulary", "O que significa *sign* em *Sign here, please*?", "Sign here, please.", ["assinar", "escrever o nome", "marcar"], 0),
    LS("e10", "Qual frase você ouviu?", "t8l3-s9", "choose_text",
       ["What's your zip code? It's 60610.", "What's your zip code? It's 60601.", "What's your phone number? It's 60610."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t8l3-s8", "choose_translation",
       ["Chicago fica no estado de Illinois.", "Chicago é a capital de Illinois.", "Chicago fica perto de Illinois."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t8l3-s4", "dictation", accept=["Sign here, please."]),
    ORD("e13", "Monte a frase: \"Escreva o seu sobrenome primeiro, por favor.\"", sentence="t8l3-s1", use=P),
]

LESSON = lesson(
    "basico-t8-l3", TOPIC, "Formulários e mensagens curtas",
    "O formulário americano (sobrenome primeiro, data mês/dia/ano, endereço e CEP), maiúsculas e pontuação, e e-mails curtos com Dear… e Best,.",
    ["Preencher um formulário no padrão americano", "Usar maiúsculas e pontuação como em inglês",
     "Ler e escrever mensagens curtas com Dear… / Hi… e Best, / Thanks,"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
