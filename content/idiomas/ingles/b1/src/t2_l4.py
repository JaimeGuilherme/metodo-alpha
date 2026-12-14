from alpha import *

TOPIC = "intermediario-t2"
LEX = ["rebuilt"]

SENTENCES = [
    S("t2l4-s1", "The Great Chicago Fire started on Sunday, October 8, 1871.", "O Grande Incêndio de Chicago começou no domingo, 8 de outubro de 1871.",
      tts="The Great Chicago Fire started on Sunday, October eighth, eighteen seventy-one."),
    S("t2l4-s2", "In those days, most buildings in Chicago were wooden.", "Naquela época, a maioria dos prédios de Chicago era de madeira.", highlight=["In those days"]),
    S("t2l4-s3", "It was very windy, and the fire spread quickly.", "Ventava muito, e o fogo se espalhou rápido.", highlight=["spread"]),
    S("t2l4-s4", "The fire burned down a big part of the city.", "O fogo destruiu uma grande parte da cidade.", literal="O fogo queimou até o chão…",
      highlight=["burned down"]),
    S("t2l4-s5", "The firefighters couldn't put out the fire.", "Os bombeiros não conseguiram apagar o incêndio.", highlight=["put out"]),
    S("t2l4-s6", "At that time, the city had only a few firefighters.", "Naquele tempo, a cidade tinha só alguns bombeiros.", highlight=["At that time"]),
    S("t2l4-s7", "Eventually, the rain helped them put out the fire.", "No fim, a chuva ajudou os bombeiros a apagar o fogo."),
    S("t2l4-s8", "About three hundred people didn't survive.", "Cerca de trezentas pessoas não sobreviveram."),
    S("t2l4-s9", "The Water Tower survived the fire, and it's still there today.", "A Water Tower sobreviveu ao incêndio e continua lá até hoje."),
    S("t2l4-s10", "After the fire, Chicago rebuilt the city quickly.", "Depois do incêndio, Chicago reconstruiu a cidade rápido.", highlight=["rebuilt"]),
    S("t2l4-s11", "A century ago, there were no cars on this street.", "Um século atrás, não havia carros nesta rua.", highlight=["A century ago"]),
    S("t2l4-s12", "People say that a cow broke a lantern and started the fire.", "Dizem que uma vaca quebrou uma lanterna e começou o incêndio."),
    S("t2l4-s13", "Back then, Chicago was a young city.", "Naquela época, Chicago era uma cidade jovem.", highlight=["Back then"]),
    S("t2l4-s14", "The fire destroyed thousands of buildings.", "O fogo destruiu milhares de prédios."),
    S("t2l4-s15", "A fire burned down the old school on our street.", "Um incêndio destruiu a escola antiga da nossa rua."),
    S("t2l4-s16", "Put out the candles before you go to bed.", "Apague as velas antes de ir dormir."),
]

SITUATIONS = [
    SIT("t2l4-d1", "Na Water Tower",
        "Sábado, 19 de fevereiro. A Emma, que é de Chicago, leva a Bia e o Rafa para ver a Water Tower, na Michigan Avenue.",
        [
            L("t2l4-d1-1", "emma", "This is the Water Tower. It survived the Great Fire of 1871.", "Esta é a Water Tower. Ela sobreviveu ao Grande Incêndio de 1871.",
              tts="This is the Water Tower. It survived the Great Fire of eighteen seventy-one."),
            L("t2l4-d1-2", "rafa", "How did the fire start?", "Como o incêndio começou?"),
            L("t2l4-d1-3", "emma", "People say that a cow broke a lantern near a small house.", "Dizem que uma vaca quebrou um lampião perto de uma casinha."),
            L("t2l4-d1-4", "bia", "A cow? Is that true?", "Uma vaca? Isso é verdade?"),
            L("t2l4-d1-5", "emma", "Probably not. But in those days, most buildings were wooden, and it was very dry.", "Provavelmente não. Mas naquela época, a maioria dos prédios era de madeira, e estava muito seco."),
            L("t2l4-d1-6", "rafa", "So the fire spread quickly.", "Então o fogo se espalhou rápido."),
            L("t2l4-d1-7", "emma", "Yes. It burned for two days, and the firefighters couldn't put out the fire.", "É. Queimou por dois dias, e os bombeiros não conseguiram apagar o fogo."),
            L("t2l4-d1-8", "bia", "And then?", "E aí?"),
            L("t2l4-d1-9", "emma", "Then the rain came. After the fire, Chicago rebuilt the city quickly.", "Aí veio a chuva. Depois do incêndio, Chicago reconstruiu a cidade rápido."),
        ], 3),
    SIT("t2l4-d2", "Um incêndio no Brooklyn",
        "Domingo, 20 de fevereiro. No café, a Linda conta ao Sam um incêndio que ela viu quando era jovem.",
        [
            L("t2l4-d2-1", "sam", "Did you ever see a big fire, Ms. Park?", "A senhora já viu um incêndio grande, Ms. Park?"),
            L("t2l4-d2-2", "linda", "Yes, in Brooklyn, back then. A fire burned down the old school on our street.", "Sim, no Brooklyn, naquela época. Um incêndio destruiu a escola antiga da nossa rua."),
            L("t2l4-d2-3", "sam", "Was anybody inside?", "Tinha alguém lá dentro?"),
            L("t2l4-d2-4", "linda", "No. Luckily, the students had gone home.", "Não. Por sorte, os alunos já tinham ido para casa."),
            L("t2l4-d2-5", "sam", "How did it start?", "Como começou?"),
            L("t2l4-d2-6", "linda", "Somebody had left a candle on a table. The firefighters worked all night.", "Alguém tinha deixado uma vela em cima de uma mesa. Os bombeiros trabalharam a noite toda."),
            L("t2l4-d2-7", "sam", "That's why you always put out the candles at the café!", "É por isso que a senhora sempre apaga as velas no café!"),
            L("t2l4-d2-8", "linda", "That's right. I never go to bed before I put out every candle.", "Isso mesmo. Eu nunca vou dormir antes de apagar todas as velas."),
        ], 3),
]

VOCAB = [
    V("v3-put-out", "put out", "apagar (fogo, vela, cigarro)", "phrasal verb", "ˌpʊt ˈaʊt", "t2l4-s16",
      note="*Put out the fire*, *put out a candle*. *Put* não muda no passado. Para luz elétrica, use *turn off* (A1).", tags=["phrasal-verb"]),
    V("v3-burn-down", "burn down", "destruir pelo fogo, queimar por completo", "phrasal verb", "ˌbɝːn ˈdaʊn", "t2l4-s4",
      note="Para prédios e casas: *The fire burned down the school* / *The school burned down*. Passado *burned* (ou *burnt*, menos comum nos EUA).",
      tags=["phrasal-verb"]),
    V("v3-firefighter", "firefighter", "bombeiro", "substantivo", "ˈfaɪɚfaɪt̬ɚ", "t2l4-s5", note="Forma neutra e atual; *fireman* é antiga."),
    V("v3-spread", "spread", "espalhar-se", "verbo", "spred", "t2l4-s3", note="Irregular sem mudança: *spread, spread, spread*."),
    V("v3-destroy", "destroy", "destruir", "verbo", "dɪˈstrɔɪ", "t2l4-s14"),
    V("v3-rebuild", "rebuild", "reconstruir", "verbo", "ˌriːˈbɪld", "t2l4-s10", note="Irregular: *rebuild, rebuilt, rebuilt*. O *re-* é \"de novo\"."),
    V("v3-wooden", "wooden", "de madeira", "adjetivo", "ˈwʊdən", "t2l4-s2", note="*Wood* é a madeira (substantivo); *wooden* é o adjetivo: *a wooden house*."),
    V("v3-survive", "survive", "sobreviver (a)", "verbo", "sɚˈvaɪv", "t2l4-s9", note="Sem preposição: *survive the fire* (sobreviver **ao** incêndio)."),
    V("v3-century", "century", "século", "substantivo", "ˈsentʃɚi", "t2l4-s11", note="*A century ago* = um século atrás. *The 19th century* = o século XIX."),
    V("v3-building", "building", "prédio, edifício", "substantivo", "ˈbɪldɪŋ", "t2l4-s2"),
    V("v3-cow", "cow", "vaca", "substantivo", "kaʊ", "t2l4-s12"),
    V("v3-lantern", "lantern", "lampião, lanterna antiga (de chama)", "substantivo", "ˈlæntɚn", "t2l4-s12",
      note="Lampião de vela ou querosene. A lanterna de pilha é *flashlight*."),
]

GRAMMAR = [
    G("g-expressoes-epoca", "Naquela época: expressões de tempo da história", 6, [
        T("Para situar uma história no passado distante:\n\n"
          "- **in those days** / **back then** = naquela época;\n- **at that time** = naquele tempo, naquele momento;\n"
          "- **a century ago** / **150 years ago** = um século atrás;\n- **in 1871**, **in the 19th century** = em 1871, no século XIX.\n\n"
          "Elas combinam com os tempos do passado que você já conhece: *In those days, most buildings were wooden.*"),
        TB(["Expressão", "Tradução", "Exemplo"],
           [["in those days", "naquela época", "In those days, most buildings were wooden."], ["back then", "naquela época (informal)", "Back then, Chicago was a young city."],
            ["at that time", "naquele tempo", "At that time, the city had only a few firefighters."], ["a century ago", "um século atrás", "A century ago, there were no cars here."]]),
        EX("t2l4-s2"), EX("t2l4-s13"), EX("t2l4-s6"), EX("t2l4-s11"),
        WARN("✗ *In that days* → ✓ *In those days* (plural: *those days*).\n\n✗ *A century before* para contar a partir de hoje → ✓ *A century ago*."),
    ], practice=["e1", "e2", "e3"]),
    G("g-narrativa-historica", "Narrativa histórica com quem faz a ação", 7, [
        T("Num texto histórico, conte **quem fez o quê**: *The fire destroyed thousands of buildings*, *Chicago rebuilt the city*. "
          "O sujeito é quem faz a ação (o fogo, a cidade, os bombeiros). Outra forma de contar, com foco no que sofreu a ação, é a **voz passiva**, que chega no T5.\n\n"
          "Para a ordem dos fatos, use o que você viu no Tópico: *past simple* para a sequência, *past continuous* para o cenário e *past perfect* para o que veio antes."),
        EX("t2l4-s1"), EX("t2l4-s3"), EX("t2l4-s14"), EX("t2l4-s10"),
        TIP("**Burn down** e **put out**: *The fire burned down the school* (destruiu) × *The firefighters put out the fire* (apagaram). Por enquanto, o objeto vem **depois** do *phrasal verb*: *put out the fire*."),
        CULT("A lenda diz que a vaca da senhora O'Leary derrubou um lampião no celeiro da família. Em 1997, a Câmara de Chicago declarou oficialmente a família inocente. "
             "A Water Tower, de pedra, é um dos poucos prédios que sobreviveram, e virou símbolo da cidade."),
    ], practice=["e4", "e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "___, most buildings in Chicago were wooden.", ["In those days", "In that days", "These days"], 0,
       "Naquela época: *In those days* (*these days* = hoje em dia)."),
    MC("e2", "grammar", "Complete a frase.", "A century ___, there were no cars on this street.", ["ago", "before", "past"], 0,
       "Contando a partir de hoje: **ago**."),
    FB("e3", "grammar", "Complete: \"Naquela época, Chicago era uma cidade jovem.\"", "[[1]] then, Chicago was a young city.", [["Back", "back"]],
       "*Back then* = naquela época."),
    MC("e4", "grammar", "Complete a frase.", "The fire ___ thousands of buildings.", ["destroyed", "was destroy", "had destroy"], 0,
       "Quem fez a ação (o fogo) + *past simple*: *destroyed*."),
    MC("e5", "vocabulary", "O que significa *put out* na frase?", "The firefighters couldn't put out the fire.", ["apagar", "começar", "espalhar"], 0,
       "*Put out* = apagar (fogo, vela)."),
    MC("e6", "vocabulary", "Complete com o phrasal verb certo.", "A fire ___ the old school on our street.", ["burned down", "put out", "broke down"], 0,
       "*Burn down* = destruir pelo fogo."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "It was very windy, and the fire ___ quickly.", ["spread", "survived", "rebuilt"], 0,
       "*Spread* = espalhar-se."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "The ___ couldn't put out the fire.", ["firefighters", "lanterns", "cows"], 0, "*Firefighter* = bombeiro."),
    ORD("e9", "Monte a frase: \"Depois do incêndio, Chicago reconstruiu a cidade rápido.\"", sentence="t2l4-s10", distractors=["was"]),
    LS("e10", "Qual frase você ouviu?", "t2l4-s9", "choose_text",
       ["The Water Tower survived the fire, and it's still there today.", "The Water Tower didn't survive the fire.",
        "The Water Tower survived the fire, but it isn't there today."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t2l4-s16", "choose_translation",
       ["Apague as velas antes de ir dormir.", "Acenda as velas antes de ir dormir.", "Compre velas antes de ir dormir."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t2l4-s13", "dictation", accept=["Back then, Chicago was a young city.", "Back then Chicago was a young city."], use=P),
]

LESSON = lesson(
    "intermediario-t2-l4", TOPIC, "O Grande Incêndio de 1871",
    "A história do Grande Incêndio de Chicago: expressões de época (in those days, back then, a century ago), narrativa histórica com quem faz a ação, put out e burn down.",
    ["Situar uma história no passado distante", "Contar um fato histórico dizendo quem fez a ação",
     "Usar put out e burn down", "Conhecer a lenda e a história do incêndio de 1871"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
