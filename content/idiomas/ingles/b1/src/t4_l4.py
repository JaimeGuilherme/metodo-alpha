from alpha import *

TOPIC = "intermediario-t4"
LEX = []

SENTENCES = [
    S("t4l4-s1", "I lost a small black leather bag.", "Eu perdi uma bolsa pequena de couro preta.", highlight=["small black leather bag"]),
    S("t4l4-s2", "It's a beautiful old wooden table.", "É uma mesa de madeira antiga linda.", highlight=["beautiful old wooden table"]),
    S("t4l4-s3", "She has a big round silver watch.", "Ela tem um relógio grande, redondo, prateado."),
    S("t4l4-s4", "He was wearing a striped cotton shirt.", "Ele estava usando uma camisa listrada de algodão."),
    S("t4l4-s5", "I bought a warm wool sweater.", "Eu comprei um suéter de lã quentinho."),
    S("t4l4-s6", "My new phone is tiny!", "O meu celular novo é minúsculo!"),
    S("t4l4-s7", "Lily made up a story about a huge green cat.", "A Lily inventou uma história sobre um gato verde enorme.", highlight=["made up"]),
    S("t4l4-s8", "Don't make up excuses. Just say sorry.", "Não invente desculpas. Só peça desculpas."),
    S("t4l4-s9", "Can you describe your bag?", "Você pode descrever a sua bolsa?"),
    S("t4l4-s10", "My laptop bag is in the car.", "A minha bolsa de notebook está no carro.", highlight=["laptop bag"]),
    S("t4l4-s11", "We need a new coffee table.", "A gente precisa de uma mesa de centro nova."),
    S("t4l4-s12", "Is the box metal or plastic?", "A caixa é de metal ou de plástico?"),
    S("t4l4-s13", "There's a nice little Mexican restaurant on my street.", "Tem um restaurantezinho mexicano bom na minha rua."),
    S("t4l4-s14", "Rafa made up a song for Bia's birthday.", "O Rafa inventou uma música para o aniversário da Bia."),
    S("t4l4-s15", "I found my keys in my jacket pocket.", "Eu achei as minhas chaves no bolso da jaqueta."),
    S("t4l4-s16", "The new sofa is huge!", "O sofá novo é enorme!"),
]

SITUATIONS = [
    SIT("t4l4-d1", "A bolsa perdida",
        "Quarta-feira, 15 de março, à noite. A Bia esqueceu a bolsa no trem e liga para o Rafa enquanto preenche o formulário de achados e perdidos.",
        [
            L("t4l4-d1-1", "bia", "Rafa, I left my bag on the train!", "Rafa, eu esqueci a minha bolsa no trem!"),
            L("t4l4-d1-2", "rafa", "Oh no! Did you call the lost and found?", "Ah, não! Você ligou para os achados e perdidos?"),
            L("t4l4-d1-3", "bia", "I'm doing their online form now. Can you help me?", "Estou preenchendo o formulário deles na internet. Você me ajuda?"),
            L("t4l4-d1-4", "rafa", "Sure. What do they want you to write?", "Claro. O que eles querem que você escreva?"),
            L("t4l4-d1-5", "bia", "Size and color. OK: a small black leather bag.", "Tamanho e cor. Tá: uma bolsa pequena de couro preta."),
            L("t4l4-d1-6", "rafa", "Is it your favorite bag, the one from Brazil?", "É a sua bolsa favorita, a do Brasil?"),
            L("t4l4-d1-7", "bia", "Yes! And it has a tiny pocket for my phone.", "É! E ela tem um bolsinho minúsculo para o celular."),
            L("t4l4-d1-8", "rafa", "What's inside?", "O que tem dentro?"),
            L("t4l4-d1-9", "bia", "My wallet, my keys and a striped cotton scarf.", "A minha carteira, as minhas chaves e um cachecol listrado de algodão."),
            L("t4l4-d1-10", "rafa", "Don't panic. People find bags on the train every day.", "Não entre em pânico. As pessoas acham bolsas no trem todo dia."),
            L("t4l4-d1-11", "bia", "I hope so. That bag was a gift from my mother.", "Espero que sim. Essa bolsa foi presente da minha mãe."),
        ], 3),
    SIT("t4l4-d2", "Histórias inventadas",
        "Quinta-feira, 16 de março. No escritório, a Emma e o Tom querem notícias da bolsa da Bia.",
        [
            L("t4l4-d2-1", "emma", "Bia! Any news about your bag?", "Bia! Alguma notícia da sua bolsa?"),
            L("t4l4-d2-2", "bia", "Yes! A man found it on the train, and everything was inside.", "Sim! Um homem achou no trem, e estava tudo dentro."),
            L("t4l4-d2-3", "tom", "Great news. Lily lost her hat yesterday, and she made up a funny story.", "Ótima notícia. A Lily perdeu o chapéu ontem e inventou uma história engraçada."),
            L("t4l4-d2-4", "emma", "What story?", "Que história?"),
            L("t4l4-d2-5", "tom", "A huge green cat took it and ran away.", "Um gato verde enorme pegou o chapéu e fugiu."),
            L("t4l4-d2-6", "bia", "That's a great story! Lily is so creative.", "Que história ótima! A Lily é tão criativa."),
            L("t4l4-d2-7", "tom", "She makes up stories every day. Yesterday she made up a song about our old wooden table.",
              "Ela inventa histórias todo dia. Ontem ela inventou uma música sobre a nossa mesa velha de madeira."),
            L("t4l4-d2-8", "emma", "Maybe she'll be an artist one day.", "Talvez ela vire artista um dia."),
            L("t4l4-d2-9", "tom", "Or a lawyer. She's very good at making up excuses!", "Ou advogada. Ela é muito boa em inventar desculpas!"),
        ], 3),
]

VOCAB = [
    V("v3-make-up", "make up", "inventar (história, desculpa, música)", "phrasal verb", "ˌmeɪk ˈʌp", "t4l4-s7",
      note="*Make up a story / an excuse*. Outros sentidos: *make up* (fazer as pazes) e *makeup* (maquiagem, substantivo).", tags=["phrasal-verb"]),
    V("v3-leather", "leather", "couro", "substantivo", "ˈleðɚ", "t4l4-s1", note="Como material, vem antes do substantivo: *a leather bag*."),
    V("v3-metal", "metal", "metal", "substantivo", "ˈmet̬əl", "t4l4-s12"),
    V("v3-cotton", "cotton", "algodão", "substantivo", "ˈkɑːtən", "t4l4-s4"),
    V("v3-wool", "wool", "lã", "substantivo", "wʊl", "t4l4-s5", note="Pronúncia: \"wul\", como em *wood*."),
    V("v3-silver", "silver", "prata; prateado", "substantivo", "ˈsɪlvɚ", "t4l4-s3", note="O ouro: *gold*."),
    V("v3-round", "round", "redondo", "adjetivo", "raʊnd", "t4l4-s3"),
    V("v3-striped", "striped", "listrado", "adjetivo", "straɪpt", "t4l4-s4", note="*Stripes* = listras."),
    V("v3-pocket", "pocket", "bolso", "substantivo", "ˈpɑːkɪt", "t4l4-s15"),
    V("v3-tiny", "tiny", "minúsculo, pequenininho", "adjetivo", "ˈtaɪni", "t4l4-s6", note="Adjetivo extremo: *very small* → *tiny*."),
    V("v3-huge", "huge", "enorme", "adjetivo", "hjuːdʒ", "t4l4-s16", note="Adjetivo extremo: *very big* → *huge*. ✗ *very huge*."),
    V("v3-describe", "describe", "descrever", "verbo", "dɪˈskraɪb", "t4l4-s9"),
]

GRAMMAR = [
    G("g-ordem-adjetivos", "A ordem dos adjetivos", 7, [
        T("Em inglês, **todos os adjetivos vêm antes do substantivo**, numa ordem bem fixa. Você não precisa decorar tudo: na prática, quase sempre bastam três ou quatro."),
        TB(["Opinião", "Tamanho", "Idade", "Formato", "Cor", "Origem", "Material", "Substantivo"],
           [["beautiful", "—", "old", "—", "—", "—", "wooden", "table"],
            ["—", "small", "—", "—", "black", "—", "leather", "bag"],
            ["—", "big", "—", "round", "silver", "—", "—", "watch"],
            ["nice", "little", "—", "—", "—", "Mexican", "—", "restaurant"]]),
        T("Dica para memorizar: **opinião → tamanho → idade → formato → cor → origem → material**. A opinião (*beautiful, nice*) vem primeiro; o material fica colado no substantivo."),
        EX("t4l4-s1"), EX("t4l4-s2"), EX("t4l4-s3"), EX("t4l4-s13"),
        WARN("✗ *a bag black leather* → ✓ *a black leather bag*\n\n✗ *a leather black small bag* → ✓ *a small black leather bag*"),
    ], practice=["e1", "e2", "e3"]),
    G("g-compostos", "Substantivos compostos: laptop bag, coffee table", 5, [
        T("Em inglês, um substantivo pode funcionar como adjetivo de outro. O **segundo** é o principal; o primeiro diz de que tipo é:\n\n"
          "- *a laptop bag* = uma bolsa **de** notebook\n- *a coffee table* = uma mesa **de** centro\n- *a jacket pocket* = um bolso **de** jaqueta\n\n"
          "O primeiro substantivo **não vai para o plural**: *a shoe store* (loja de sapatos), *a two-hour trip*."),
        EX("t4l4-s10"), EX("t4l4-s11"), EX("t4l4-s15"),
        WARN("✗ *a bag of laptop* → ✓ *a laptop bag*\n\n✗ *a shoes store* → ✓ *a shoe store*"),
        TIP("*Make up* também é ótimo para quem conta histórias: *Lily made up a story* (inventou). Com o substantivo depois, fica sempre claro: *make up an excuse*, *make up a song*."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Qual é a ordem certa?", "Escolha a opção certa.", ["a small black leather bag", "a black small leather bag", "a bag small black leather"], 0,
       "Tamanho → cor → material → substantivo."),
    MC("e2", "grammar", "Qual é a ordem certa?", "Escolha a opção certa.", ["a beautiful old wooden table", "a wooden old beautiful table", "an old beautiful wooden table"], 0,
       "Opinião → idade → material."),
    MC("e3", "grammar", "Qual é a ordem certa?", "Escolha a opção certa.", ["a big round silver watch", "a silver round big watch", "a round big silver watch"], 0,
       "Tamanho → formato → cor."),
    MC("e4", "grammar", "Como se diz \"uma bolsa de notebook\"?", "Escolha a opção certa.", ["a laptop bag", "a bag of laptop", "a laptops bag"], 0,
       "Substantivo composto: *laptop bag*."),
    FB("e5", "grammar", "Complete: \"A gente precisa de uma mesa de centro nova.\"", "We need a new coffee [[1]].", [["table"]], "*Coffee table* = mesa de centro."),
    MC("e6", "vocabulary", "O que significa *make up* nesta frase?", "Lily made up a story about a huge green cat.", ["inventou", "contou de novo", "esqueceu"], 0,
       "*Make up a story* = inventar uma história."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "I bought a warm ___ sweater.", ["wool", "leather", "metal"], 0, "*Wool* = lã."),
    MC("e8", "vocabulary", "Qual é o adjetivo extremo de *very big*?", "The new sofa is ___!", ["huge", "tiny", "round"], 0, "*Huge* = enorme."),
    ORD("e9", "Monte a frase: \"Eu perdi uma bolsa pequena de couro preta.\"", sentence="t4l4-s1", distractors=["of"]),
    LS("e10", "Qual frase você ouviu?", "t4l4-s4", "choose_text",
       ["He was wearing a striped cotton shirt.", "He was wearing a striped wool shirt.", "He is wearing a striped cotton shirt."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t4l4-s8", "choose_translation",
       ["Não invente desculpas. Só peça desculpas.", "Não aceite desculpas.", "Invente uma desculpa boa."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t4l4-s9", "dictation", accept=["Can you describe your bag?"], use=P),
]

LESSON = lesson(
    "intermediario-t4-l4", TOPIC, "Descrevendo objetos",
    "A ordem dos adjetivos antes do substantivo, substantivos compostos, materiais, formatos e tamanhos, e o phrasal verb make up.",
    ["Descrever objetos com vários adjetivos na ordem certa", "Formar substantivos compostos como laptop bag",
     "Falar de materiais, formatos e tamanhos", "Usar make up para inventar histórias e desculpas"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
