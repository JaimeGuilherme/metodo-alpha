from alpha import *

TOPIC = "pre-intermediario-t6"
# particípios irregulares mais frequentes (os iguais ao passado, como made e bought, já estavam liberados)
LEX = ["been", "gone", "seen", "eaten", "done", "taken", "written", "flown", "heard"]

SENTENCES = [
    S("t6l2-s1", "Have you ever been to New York?", "Você já foi a Nova York?", highlight=["been to"]),
    S("t6l2-s2", "Linda has been to New York many times.", "A Linda já foi a Nova York muitas vezes.", highlight=["has been to"]),
    S("t6l2-s3", "Rafa isn't here. He's gone to the gym.", "O Rafa não está. Ele foi para a academia.", highlight=["He's gone to"]),
    S("t6l2-s4", "I've seen the Statue of Liberty from a boat.", "Eu já vi a Estátua da Liberdade de um barco.", highlight=["I've seen"]),
    S("t6l2-s5", "Have you ever eaten a hot dog in Chicago?", "Você já comeu cachorro-quente em Chicago?", highlight=["eaten"]),
    S("t6l2-s6", "I've never flown on a big plane.", "Eu nunca voei num avião grande.", highlight=["flown"]),
    S("t6l2-s7", "We took a boat tour on the river.", "Nós fizemos um passeio de barco no rio."),
    S("t6l2-s8", "My grandfather worked on a ship.", "O meu avô trabalhava num navio."),
    S("t6l2-s9", "There's a small island in the lake.", "Tem uma ilhazinha no lago."),
    S("t6l2-s10", "Times Square is the most famous square in New York.", "A Times Square é a praça mais famosa de Nova York."),
    S("t6l2-s11", "There's a big statue in the park.", "Tem uma estátua grande no parque."),
    S("t6l2-s12", "My grandmother loved jazz.", "A minha avó adorava jazz."),
    S("t6l2-s13", "We heard great music at a jazz club.", "Nós ouvimos música ótima num clube de jazz."),
    S("t6l2-s14", "I've taken a lot of photos today.", "Eu tirei muitas fotos hoje.", highlight=["I've taken"]),
]

SITUATIONS = [
    SIT("t6l2-d1", "Histórias de Nova York",
        "Terça-feira, 4 de maio. A Linda convida a Helena e a Bia para um café. A Helena quer saber da viagem de novembro.",
        [
            L("t6l2-d1-1", "helena", "Linda, Bia and Rafa are going to New York in November. Have you ever been there?", "Linda, a Bia e o Rafa vão a Nova York em novembro. Você já foi lá?"),
            L("t6l2-d1-2", "linda", "Of course! I grew up in Brooklyn. I've been to New York many times.", "Claro! Eu cresci no Brooklyn. Já fui a Nova York muitas vezes."),
            L("t6l2-d1-3", "bia", "Have you seen the Statue of Liberty?", "Você já viu a Estátua da Liberdade?"),
            L("t6l2-d1-4", "linda", "Yes, I've seen it from a boat. My grandfather worked on a ship there.", "Já, eu vi de um barco. O meu avô trabalhava num navio lá."),
            L("t6l2-d1-5", "helena", "And Times Square?", "E a Times Square?"),
            L("t6l2-d1-6", "linda", "It's the most famous square in New York. But I love the jazz clubs more.", "É a praça mais famosa de Nova York. Mas eu gosto mais dos clubes de jazz."),
            L("t6l2-d1-7", "bia", "Where's Rafa? He has a lot of questions for you, Linda.", "Cadê o Rafa? Ele tem um monte de perguntas para você, Linda."),
            L("t6l2-d1-8", "linda", "He isn't here. He's gone to the gym with Emma.", "Ele não está. Ele foi para a academia com a Emma.",
              note="*He's gone to the gym* = ele foi e **ainda está lá**. *He's been to the gym* = ele foi e já voltou."),
        ], 2),
    SIT("t6l2-d2", "O passeio de barco",
        "No dia seguinte, a Helena conta para o Rafa o passeio de barco pelo rio.",
        [
            L("t6l2-d2-1", "rafa", "Helena, have you done the river tour?", "Helena, você já fez o passeio do rio?",
              note="O Rafa quase disse *Have you went…?* (✗). O particípio de *go* é **gone** (ou **been**, para experiência)."),
            L("t6l2-d2-2", "helena", "Yes! We took a boat tour yesterday. I've taken a lot of photos!", "Já! A gente fez um passeio de barco ontem. Tirei um monte de fotos!"),
            L("t6l2-d2-3", "rafa", "Have you ever eaten a hot dog in Chicago?", "Você já comeu cachorro-quente em Chicago?"),
            L("t6l2-d2-4", "helena", "No, I haven't. Is it good?", "Não. É bom?"),
            L("t6l2-d2-5", "rafa", "It's the best! Let's eat one today!", "É o melhor! Vamos comer um hoje!"),
        ], 2),
]

VOCAB = [
    V("v2-boat", "boat", "barco", "substantivo", "boʊt", "t6l2-s7", note="*By boat* = de barco. *A boat tour* = um passeio de barco."),
    V("v2-ship", "ship", "navio", "substantivo", "ʃɪp", "t6l2-s8", note="Bem maior que *boat*. Vogal curta: não confunda com *sheep* (ovelha)."),
    V("v2-island", "island", "ilha", "substantivo", "ˈaɪlənd", "t6l2-s9", note="O *s* é mudo: \"ÁI-land\"."),
    V("v2-square", "square", "praça; quadrado", "substantivo", "skwer", "t6l2-s10", note="Com nome, vira maiúscula: *Times Square*."),
    V("v2-statue", "statue", "estátua", "substantivo", "ˈstætʃuː", "t6l2-s11", note="*The Statue of Liberty* = a Estátua da Liberdade."),
    V("v2-grandmother", "grandmother", "avó", "substantivo", "ˈɡrænˌmʌðər", "t6l2-s12", note="O *d* quase some: \"GRÉN-mâ-dher\". Informal: *grandma*."),
    V("v2-grandfather", "grandfather", "avô", "substantivo", "ˈɡrænˌfɑːðər", "t6l2-s8", note="Informal: *grandpa*. Avós = *grandparents*."),
    V("v2-jazz", "jazz", "jazz", "substantivo", "dʒæz", "t6l2-s12", note="Chicago é uma das capitais do jazz e do blues."),
    V("v2-club", "club", "clube; casa noturna", "substantivo", "klʌb", "t6l2-s13", note="*A jazz club* = uma casa de jazz."),
]

GRAMMAR = [
    G("g-participios", "Particípios irregulares: been, seen, eaten…", 7, [
        T("Nos verbos irregulares, o particípio tem forma própria. Alguns são iguais ao passado, outros não:\n\n"
          "- iguais ao passado: *buy → bought → bought*, *make → made → made*, *have → had → had*;\n"
          "- diferentes: *see → saw → seen*, *eat → ate → eaten*, *go → went → gone*, *take → took → taken*, *fly → flew → flown*."),
        TB(["Verbo", "Passado", "Particípio"],
           [["be", "was / were", "been"], ["go", "went", "gone"], ["see", "saw", "seen"], ["eat", "ate", "eaten"], ["do", "did", "done"],
            ["take", "took", "taken"], ["write", "wrote", "written"], ["fly", "flew", "flown"], ["hear", "heard", "heard"]]),
        EX("t6l2-s4"), EX("t6l2-s5"), EX("t6l2-s6"), EX("t6l2-s14"),
        WARN("✗ *I have went to New York.* → ✓ *I have been to New York.*\n\n✗ *Have you ever ate…?* → ✓ *Have you ever eaten…?*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-been-gone", "Been to × gone to", 5, [
        T("O verbo *go* tem dois particípios no present perfect:\n\n"
          "- **been to** = foi e **voltou** (experiência): *Linda has been to New York many times.*\n"
          "- **gone to** = foi e **ainda está lá**: *Rafa isn't here. He's gone to the gym.*"),
        TB(["Forma", "Sentido", "Exemplo"],
           [["has been to", "foi e voltou", "She has been to New York."], ["has gone to", "foi e está lá", "He has gone to the gym."]]),
        EX("t6l2-s1"), EX("t6l2-s2"), EX("t6l2-s3"),
        WARN("✗ *She's gone to New York twice.* → ✓ *She's been to New York twice.*"),
        CULT("O cachorro-quente de Chicago leva mostarda, cebola, picles, tomate e pimenta, mas nunca ketchup. E os passeios de barco pela arquitetura do rio são o programa preferido dos visitantes a partir de maio."),
    ], practice=["e5", "e6", "e7"]),
]

EXERCISES = [
    FB("e1", "grammar", "Escreva o particípio de *see*.", "I've [[1]] the Statue of Liberty from a boat.", [["seen"]], "*See – saw – seen*."),
    FB("e2", "grammar", "Escreva o particípio de *eat*.", "Have you ever [[1]] a hot dog in Chicago?", [["eaten"]], "*Eat – ate – eaten*."),
    MC("e3", "grammar", "Complete.", "I've never ___ on a big plane.", ["flown", "flew", "flied"], 0, "*Fly – flew – flown*."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.", ["I have been to New York.", "I have went to New York.", "I have go to New York."], 0,
       "*Have* + particípio: *been*."),
    MC("e5", "grammar", "A Linda foi e voltou várias vezes. Complete.", "Linda has ___ to New York many times.", ["been", "gone", "went"], 0,
       "Foi e voltou: **been to**."),
    MC("e6", "grammar", "O Rafa está na academia agora. Complete.", "Rafa isn't here. He's ___ to the gym.", ["gone", "been", "went"], 0,
       "Foi e ainda está lá: **gone to**."),
    MC("e7", "grammar", "O que a frase quer dizer?", "He's been to the gym.", ["Ele foi à academia e já voltou.", "Ele está na academia agora.", "Ele nunca foi à academia."], 0,
       "*Been to* = foi e voltou."),
    MC("e8", "vocabulary", "Qual é maior?", "My grandfather worked on a ___.", ["ship", "boat", "island"], 0, "*Ship* = navio; *boat* = barco."),
    MC("e9", "vocabulary", "O que significa *grandmother*?", "My grandmother loved jazz.", ["avó", "avô", "mãe"], 0, "*Grandmother* = avó."),
    ORD("e10", "Monte a frase: \"O Rafa não está. Ele foi para a academia.\"", sentence="t6l2-s3", distractors=["been"]),
    LS("e11", "Qual frase você ouviu?", "t6l2-s2", "choose_text",
       ["Linda has been to New York many times.", "Linda has gone to New York many times.", "Linda went to New York many times."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t6l2-s1", "dictation", accept=["Have you ever been to New York?"], use=P),
]

LESSON = lesson(
    "pre-intermediario-t6-l2", TOPIC, "Já esteve em Nova York?",
    "Particípios irregulares (been, gone, seen, eaten, taken, flown…) e a diferença entre been to e gone to, com histórias de Nova York.",
    ["Usar os particípios irregulares mais comuns", "Diferenciar been to e gone to",
     "Contar experiências de viagem", "Evitar I have went"],
    25, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
