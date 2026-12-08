from alpha import *

TOPIC = "pre-intermediario-t9"
# ao telefone e on-line: Can I speak to…? / This is… / Can I take a message? · call back
LEX = []

TEXT = [
    ("t9l4-d3-1", "Hi, Rafa! Tom gave me your message.", "Oi, Rafa! O Tom me deu o seu recado.", None),
    ("t9l4-d3-2", "I downloaded the hotel app, and our room keys are on my phone now.", "Baixei o aplicativo do hotel, e as chaves dos nossos quartos já estão no meu celular.", None),
    ("t9l4-d3-3", "There's a link to a map of Brooklyn in the app, too.", "Também tem um link para um mapa do Brooklyn no aplicativo.", None),
    ("t9l4-d3-4", "Linda wants to give us some tips for the trip.", "A Linda quer nos dar umas dicas para a viagem.", None),
    ("t9l4-d3-5", "Let's talk tonight. Call me after eight! Bia.", "Vamos conversar hoje à noite. Me liga depois das oito! Bia.", None),
]
PASSAGE_TEXT = " ".join(t for _, t, _, _ in TEXT)

SENTENCES = [
    S("t9l4-s1", "I'll call back later.", "Eu ligo de novo mais tarde.", highlight=["call back"]),
    S("t9l4-s2", "Can I speak to Bia, please?", "Posso falar com a Bia, por favor?", highlight=["Can I speak to"]),
    S("t9l4-s3", "Hi, Tom. This is Rafa.", "Oi, Tom. Aqui é o Rafa.", highlight=["This is"]),
    S("t9l4-s4", "Can I take a message?", "Quer deixar recado?", literal="Posso anotar um recado?"),
    S("t9l4-s5", "Who's calling?", "Quem está falando?", literal="Quem está ligando?"),
    S("t9l4-s6", "Sorry, wrong number!", "Desculpa, foi engano!"),
    S("t9l4-s7", "Is this your cell phone number?", "Este é o número do seu celular?"),
    S("t9l4-s8", "Please download the hotel app.", "Por favor, baixe o aplicativo do hotel."),
    S("t9l4-s9", "Linda isn't on social media.", "A Linda não está nas redes sociais."),
    S("t9l4-s10", "Open this link.", "Abra este link."),
    S("t9l4-s11", "What's the subject of the email?", "Qual é o assunto do e-mail?"),
    S("t9l4-s12", "She's in a meeting right now.", "Ela está numa reunião agora."),
]

SITUATIONS = [
    SIT("t9l4-d1", "Quer deixar recado?",
        "Segunda-feira, 15 de novembro. O Rafa liga para o escritório da Bia, e quem atende é o Tom.",
        [
            L("t9l4-d1-1", "tom", "Good morning. This is Tom Wilson.", "Bom dia. Aqui é o Tom Wilson."),
            L("t9l4-d1-2", "rafa", "Hi, Tom. This is Rafa. Can I speak to Bia, please?", "Oi, Tom. Aqui é o Rafa. Posso falar com a Bia, por favor?",
              note="Ao telefone, para dizer quem você é: **This is Rafa** (não *I am Rafa*)."),
            L("t9l4-d1-3", "tom", "I'm sorry, she's in a meeting right now. Can I take a message?", "Sinto muito, ela está numa reunião agora. Quer deixar recado?"),
            L("t9l4-d1-4", "rafa", "Yes, please. Please tell her to download the hotel app. It has our room keys.", "Sim, por favor. Diz para ela baixar o aplicativo do hotel. As chaves dos quartos estão nele."),
            L("t9l4-d1-5", "tom", "OK. Download the hotel app. Is that it?", "Certo. Baixar o aplicativo do hotel. É só isso?"),
            L("t9l4-d1-6", "rafa", "Yes, thanks. I'll call back later.", "É, obrigado. Eu ligo de novo mais tarde.",
              note="*I'll call back* = eu ligo de novo. Com o pronome no meio (*I'll call you back*), fica para o B1."),
            L("t9l4-d1-7", "tom", "No problem. Bye, Rafa.", "Sem problema. Tchau, Rafa."),
        ], 2),
    SIT("t9l4-d2", "Foi engano",
        "À tarde, a Linda tenta ligar para a Bia, mas liga para o número errado.",
        [
            L("t9l4-d2-1", "sam", "Hello?", "Alô?"),
            L("t9l4-d2-2", "linda", "Hello, is this Bia?", "Alô, é a Bia?"),
            L("t9l4-d2-3", "sam", "No, this is Sam. Who's calling?", "Não, aqui é o Sam. Quem está falando?",
              note="Para perguntar quem está ligando: **Who's calling?** ✗ *Who is speaking?*"),
            L("t9l4-d2-4", "linda", "It's Linda! Oh, sorry, wrong number! I wanted to call Bia.", "É a Linda! Ah, desculpa, foi engano! Eu queria ligar para a Bia."),
            L("t9l4-d2-5", "sam", "Linda! It's OK. Is Bia's cell phone number on your phone?", "Linda! Tudo bem. O número do celular da Bia está no seu telefone?"),
            L("t9l4-d2-6", "linda", "I think so, but I'm not very good with phones. And I'm not on social media!", "Acho que sim, mas não sou muito boa com telefone. E não estou nas redes sociais!"),
            L("t9l4-d2-7", "sam", "No problem. I can send you her number in a message.", "Sem problema. Posso te mandar o número dela numa mensagem."),
            L("t9l4-d2-8", "linda", "Thank you, Sam!", "Obrigada, Sam!"),
        ], 2),
    SIT("t9l4-d3", "A mensagem da Bia",
        "Depois da reunião, a Bia escreve uma mensagem de texto para o Rafa. Ouça a leitura.",
        [L(i, "bia", t, tr, tts=tts) for i, t, tr, tts in TEXT], 2),
]

VOCAB = [
    V("v2-call-back", "call back", "ligar de volta, ligar de novo", "phrasal verb", "ˌkɔːl ˈbæk", "t9l4-s1",
      note="Item 45, o último da trilha do A2. No A2, sem pronome no meio: *I'll call back later.*", tags=["phrasal-verb"]),
    V("v2-cell-phone", "cell phone", "celular", "substantivo", "ˈsel foʊn", "t9l4-s7", note="Americano. No britânico, *mobile phone*. No dia a dia, só *phone*."),
    V("v2-download", "download", "baixar (arquivo, aplicativo)", "verbo", "ˈdaʊnloʊd", "t9l4-s8", note="Regular. O contrário é *upload* (subir, enviar)."),
    V("v2-app", "app", "aplicativo", "substantivo", "æp", "t9l4-s8", note="Abreviação de *application*."),
    V("v2-social-media", "social media", "redes sociais", "substantivo", "ˌsoʊʃəl ˈmiːdiə", "t9l4-s9", note="Incontável: *on social media*."),
    V("v2-link", "link", "link", "substantivo", "lɪŋk", "t9l4-s10", note="*Open the link* / *send me the link*."),
    V("v2-subject", "subject", "assunto (de e-mail); matéria (escolar)", "substantivo", "ˈsʌbdʒɪkt", "t9l4-s11",
      note="No e-mail, é a linha do assunto. Na escola, é a matéria: *My favorite subject is math.*"),
    V("v2-wrong-number", "wrong number", "número errado, engano", "expressão", "ˌrɔːŋ ˈnʌmbər", "t9l4-s6", note="*Sorry, wrong number!* = desculpa, foi engano!"),
    V("v2-can-i-take-a-message", "Can I take a message?", "Quer deixar recado?", "expressão", "kən aɪ ˌteɪk ə ˈmesɪdʒ", "t9l4-s4",
      note="Para quem atende. Quem liga pode dizer: *Can I leave a message?*"),
]

GRAMMAR = [
    G("g-telefone", "Ao telefone", 6, [
        T("Frases fixas para uma ligação:"),
        TB(["Situação", "Frase"],
           [["dizer quem você é", "This is Rafa."], ["pedir para falar com alguém", "Can I speak to Bia, please?"],
            ["perguntar quem é", "Who's calling?"], ["a pessoa não pode atender", "I'm sorry, she's in a meeting."],
            ["anotar recado", "Can I take a message?"], ["ligar de novo", "I'll call back later."], ["engano", "Sorry, wrong number!"]]),
        EX("t9l4-s1"), EX("t9l4-s2"), EX("t9l4-s3"), EX("t9l4-s4"), EX("t9l4-s5"),
        WARN("✗ *Who is speaking?* → ✓ *Who's calling?*\n\n✗ *I am Rafa.* (ao telefone) → ✓ *This is Rafa.*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-mensagem", "Uma mensagem curta (25 palavras ou mais)", 5, [
        T("Uma mensagem ou e-mail curto, como na prova *A2 Key*, tem quatro partes:\n\n"
          "1. **Saudação:** *Hi, Rafa!*\n"
          "2. **Informação:** *I downloaded the hotel app.*\n"
          "3. **Pedido ou plano:** *Let's talk tonight.*\n"
          "4. **Fechamento:** *Call me after eight! Bia.*\n\n"
          "No e-mail, comece pelo **subject** (assunto): curto e claro, como *Our trip*."),
        TIP("Responda a tudo o que a pergunta pede. Se a prova pede três informações, escreva as três."),
    ], practice=["e5", "e6"]),
]

EXERCISES = [
    MC("e1", "grammar", "Ao telefone, para dizer quem você é:", "Escolha a frase certa.", ["This is Rafa.", "I am Rafa.", "Here is Rafa."], 0,
       "Ao telefone: *This is…*"),
    MC("e2", "grammar", "Para perguntar quem está ligando:", "Escolha a frase certa.", ["Who's calling?", "Who is speaking?", "Who are you?"], 0,
       "*Who's calling?* é o educado."),
    FB("e3", "grammar", "Complete.", "I'll call [[1]] later.", [["back"]], "*Call back* = ligar de novo."),
    MC("e4", "grammar", "A pessoa não está. Você diz:", "I'm sorry, she's in a meeting. ___", ["Can I take a message?", "Can I take a photo?", "Can I speak a message?"], 0,
       "*Can I take a message?* = quer deixar recado?"),
    MC("e5", "reading", "Leia a mensagem da Bia e responda.", "Where are the room keys?", ["On Bia's phone.", "At the hotel.", "In Bia's backpack."], 0,
       passage=PASSAGE_TEXT, expl="*Our room keys are on my phone now.*"),
    MC("e6", "reading", "Leia a mensagem da Bia e responda.", "What does Bia want Rafa to do?", ["Call her after eight.", "Download the app.", "Call Linda."], 0,
       passage=PASSAGE_TEXT, expl="*Let's talk tonight. Call me after eight!*"),
    MC("e7", "vocabulary", "O que significa *Sorry, wrong number!*?", "Escolha o sentido.", ["Desculpa, foi engano!", "Desculpa, número errado no e-mail!", "Desculpa, estou ocupado!"], 0,
       "Para ligação errada."),
    MC("e8", "vocabulary", "O que é *the subject* de um e-mail?", "What's the subject of the email?", ["o assunto", "o sujeito", "o destinatário"], 0,
       "No e-mail, *subject* = assunto."),
    MC("e9", "vocabulary", "O que significa *download*?", "Please download the hotel app.", ["baixar", "descer", "desligar"], 0, "*Download* = baixar."),
    ORD("e10", "Monte a frase: \"Posso falar com a Bia, por favor?\"", sentence="t9l4-s2", distractors=["with"]),
    LS("e11", "Qual frase você ouviu?", "t9l4-s1", "choose_text", ["I'll call back later.", "I'll call you later.", "I'll come back later."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t9l4-s4", "dictation", accept=["Can I take a message?"], use=P),
]

LESSON = lesson(
    "pre-intermediario-t9-l4", TOPIC, "Ao telefone e on-line",
    "Frases de telefone (This is…, Can I speak to…?, Who's calling?, Can I take a message?), o phrasal verb call back e uma mensagem curta de 25+ palavras.",
    ["Fazer e atender uma ligação", "Deixar e anotar recado",
     "Usar call back", "Escrever uma mensagem curta"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
