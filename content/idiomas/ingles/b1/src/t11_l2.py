from alpha import *

TOPIC = "intermediario-t11"
LEX = ["without"]

SENTENCES = [
    S("t11l2-s1", "He left the meeting without saying anything.", "Ele saiu da reunião sem dizer nada.", highlight=["without saying"]),
    S("t11l2-s2", "Instead of buying a new laptop, I fixed the old one.", "Em vez de comprar um notebook novo, consertei o velho.", highlight=["Instead of buying"]),
    S("t11l2-s3", "Read the rules before signing up.", "Leia as regras antes de se cadastrar.", highlight=["before signing up"]),
    S("t11l2-s4", "You can save money by using the free version.", "Você pode economizar usando a versão grátis.", highlight=["by using"]),
    S("t11l2-s5", "After downloading the app, open it.", "Depois de baixar o aplicativo, abra.", highlight=["After downloading"]),
    S("t11l2-s6", "I'm tired of getting emails from this store.", "Estou cansado de receber e-mails desta loja.", highlight=["tired of getting"]),
    S("t11l2-s7", "Bia is responsible for the design of the app.", "A Bia é responsável pelo design do aplicativo.", highlight=["responsible for"]),
    S("t11l2-s8", "Are you interested in trying the new version?", "Você tem interesse em testar a versão nova?", highlight=["interested in trying"]),
    S("t11l2-s9", "Sign up today and get a month for free.", "Cadastre-se hoje e ganhe um mês grátis.", highlight=["Sign up"]),
    S("t11l2-s10", "I signed up for a free trial.", "Me cadastrei num teste grátis."),
    S("t11l2-s11", "I canceled my subscription.", "Cancelei a minha assinatura."),
    S("t11l2-s12", "Upload your photo here.", "Envie a sua foto aqui."),
    S("t11l2-s13", "Change the language in the settings.", "Mude o idioma nas configurações."),
    S("t11l2-s14", "My son reads books on a tablet.", "O meu filho lê livros num tablet."),
    S("t11l2-s15", "These wireless headphones are great.", "Estes fones sem fio são ótimos."),
    S("t11l2-s16", "My smartwatch counts my steps.", "O meu relógio inteligente conta os meus passos."),
]

SITUATIONS = [
    SIT("t11l2-d1", "O teste grátis",
        "Quarta-feira, 27 de setembro. O Sam reclama com a Bia de um aplicativo de música.",
        [
            L("t11l2-d1-1", "sam", "Bia, this music app took thirty dollars from my account without asking me!", "Bia, este aplicativo de música tirou trinta dólares da minha conta sem me perguntar!", tts="Bia, this music app took thirty dollars from my account without asking me!"),
            L("t11l2-d1-2", "bia", "Did you sign up for a free trial?", "Você se cadastrou num teste grátis?"),
            L("t11l2-d1-3", "sam", "Yes, last month. I signed up without reading the rules.", "Sim, no mês passado. Me cadastrei sem ler as regras."),
            L("t11l2-d1-4", "bia", "That's the problem. After a month, the free trial becomes a subscription.", "Esse é o problema. Depois de um mês, o teste grátis vira assinatura."),
            L("t11l2-d1-5", "sam", "I'm so tired of paying for things I don't use.", "Estou tão cansado de pagar por coisas que não uso."),
            L("t11l2-d1-6", "bia", "Go to the settings and cancel it. And next time, read the rules before signing up.", "Vai nas configurações e cancela. E da próxima vez, lê as regras antes de se cadastrar."),
            L("t11l2-d1-7", "sam", "OK. Instead of paying for music, I'll sing in the kitchen like my mother!", "Tá. Em vez de pagar por música, vou cantar na cozinha como a minha mãe!"),
        ], 3),
    SIT("t11l2-d2", "O app da Bia",
        "Quinta-feira, 28 de setembro. O aplicativo da Bia vai para as lojas amanhã. O Rafa quer testar.",
        [
            L("t11l2-d2-1", "rafa", "So, your app comes out tomorrow! Can I try it?", "Então, o seu aplicativo sai amanhã! Posso testar?"),
            L("t11l2-d2-2", "bia", "Yes! Are you interested in trying the new version before everybody?", "Pode! Você tem interesse em testar a versão nova antes de todo mundo?"),
            L("t11l2-d2-3", "rafa", "Of course. What does it do again?", "Claro. O que ele faz mesmo?"),
            L("t11l2-d2-4", "bia", "It helps people find local stores. You can save money by using the discounts.", "Ajuda as pessoas a encontrar lojas do bairro. Você economiza usando os descontos."),
            L("t11l2-d2-5", "rafa", "Nice. Does it work on a tablet or only on phones?", "Legal. Funciona em tablet ou só no celular?"),
            L("t11l2-d2-6", "bia", "On any device, and on a smartwatch too. I'm responsible for the design, so I tested everything.", "Em qualquer aparelho, e em relógio inteligente também. Eu sou responsável pelo design, então testei tudo."),
            L("t11l2-d2-7", "rafa", "OK. After downloading it, I upload a photo, right?", "Tá. Depois de baixar, eu envio uma foto, né?"),
            L("t11l2-d2-8", "bia", "Exactly. And you can change the language in the settings. There's Portuguese too!", "Exatamente. E dá para mudar o idioma nas configurações. Tem português também!"),
        ], 3),
]

VOCAB = [
    V("v3-sign-up", "sign up", "cadastrar-se, inscrever-se", "phrasal verb", "ˌsaɪn ˈʌp", "t11l2-s9",
      note="*Sign up for* + coisa: *sign up for a free trial*.", tags=["phrasal-verb"]),
    V("v3-free-trial", "free trial", "teste grátis, período de avaliação", "substantivo", "ˌfriː ˈtraɪəl", "t11l2-s10"),
    V("v3-subscription", "subscription", "assinatura", "substantivo", "səbˈskrɪpʃən", "t11l2-s11"),
    V("v3-upload", "upload", "enviar (um arquivo), subir", "verbo", "ˌʌpˈloʊd", "t11l2-s12", note="O contrário de *download*."),
    V("v3-settings", "settings", "configurações", "substantivo", "ˈsetɪŋz", "t11l2-s13"),
    V("v3-tablet", "tablet", "tablet", "substantivo", "ˈtæblət", "t11l2-s14"),
    V("v3-wireless", "wireless", "sem fio", "adjetivo", "ˈwaɪɚləs", "t11l2-s15"),
    V("v3-smartwatch", "smartwatch", "relógio inteligente", "substantivo", "ˈsmɑːrtwɑːtʃ", "t11l2-s16"),
    V("v3-tired-of", "tired of", "cansado de (farto)", "expressão", "ˈtaɪɚd əv", "t11l2-s6"),
    V("v3-version", "version", "versão", "substantivo", "ˈvɝːʒən", "t11l2-s4"),
]

GRAMMAR = [
    G("g-prep-ing", "Preposição + -ing", 8, [
        T("Depois de uma **preposição**, o verbo vai para a forma **-ing** (nunca o infinitivo):\n\n"
          "- **without** + -ing (sem fazer) → *He left without saying anything.*\n"
          "- **instead of** + -ing (em vez de fazer) → *Instead of buying a new laptop, I fixed the old one.*\n"
          "- **before / after** + -ing → *Read the rules before signing up.*\n"
          "- **by** + -ing (fazendo, como meio) → *You can save money by using the free version.*"),
        EX("t11l2-s1"), EX("t11l2-s2"), EX("t11l2-s3"), EX("t11l2-s4"),
        WARN("✗ *He left without say anything.* → ✓ *He left without saying anything.*\n\n✗ *Instead of to buy* → ✓ *Instead of buying*\n\n✗ *before to sign up* → ✓ *before signing up*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-adj-prep", "Adjetivo + preposição (+ -ing)", 6, [
        T("Muitos adjetivos vêm com uma preposição fixa. Se vier um verbo depois, ele também vai para **-ing**:"),
        TB(["Adjetivo + preposição", "Exemplo"],
           [["interested in", "Are you interested in trying it?"], ["tired of", "I'm tired of getting emails."], ["responsible for", "Bia is responsible for the design."],
            ["good at", "She's good at drawing."], ["worried about", "I'm worried about losing my data."], ["afraid of", "He's afraid of flying."]]),
        EX("t11l2-s6"), EX("t11l2-s7"), EX("t11l2-s8"), EX("t11l2-s9"),
        CULT("Muitos aplicativos nos EUA oferecem *free trial* e depois cobram a assinatura automaticamente. Por lei, em vários estados, cancelar precisa ser tão fácil quanto se cadastrar."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "He left the meeting without ___ anything.", ["saying", "say", "to say"], 0, "Preposição + -ing."),
    MC("e2", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Instead of buying a new laptop, I fixed the old one.", "Instead of buy a new laptop, I fixed the old one.", "Instead to buy a new laptop, I fixed the old one."], 0, "*Instead of* + -ing."),
    FB("e3", "grammar", "Complete: \"Leia as regras antes de se cadastrar.\"", "Read the rules before [[1]] up.", [["signing"]], "*Before* + -ing."),
    MC("e4", "grammar", "Complete a frase.", "You can save money ___ using the free version.", ["by", "with", "for"], 0, "Meio: *by* + -ing."),
    MC("e5", "grammar", "Complete a frase.", "Are you interested ___ trying the new version?", ["in", "on", "for"], 0, "*Interested in*."),
    MC("e6", "vocabulary", "O que significa *sign up*?", "I signed up for a free trial.", ["cadastrar-se", "cancelar", "pagar"], 0, "*Sign up* = cadastrar-se."),
    MC("e7", "vocabulary", "O que é *a subscription*?", "I canceled my subscription.", ["uma assinatura", "uma senha", "um cupom"], 0, "*Subscription* = assinatura."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Change the language in the ___.", ["settings", "subscription", "tablet"], 0, "*Settings* = configurações."),
    ORD("e9", "Monte a frase: \"Ele saiu da reunião sem dizer nada.\"", sentence="t11l2-s1", distractors=["say"]),
    LS("e10", "Qual frase você ouviu?", "t11l2-s6", "choose_text",
       ["I'm tired of getting emails from this store.", "I'm tired of sending emails to this store.", "I'm interested in getting emails from this store."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t11l2-s15", "choose_translation",
       ["Estes fones sem fio são ótimos.", "Estes fones com fio são ótimos.", "Estes fones estão quebrados."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t11l2-s12", "dictation", accept=["Upload your photo here.", "Upload your photo here!"], use=P),
]

LESSON = lesson(
    "intermediario-t11-l2", TOPIC, "Sem dizer nada",
    "Preposição + -ing (without, instead of, before, after, by), adjetivo + preposição (interested in, tired of, responsible for), o vocabulário de aplicativos e dispositivos e o phrasal verb sign up.",
    ["Usar -ing depois de preposição", "Usar by + -ing para dizer o meio",
     "Combinar adjetivos com a preposição certa", "Falar de aplicativos e dispositivos e usar sign up"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
