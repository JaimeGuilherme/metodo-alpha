from common import *

FORMS = "don doña señor señora"

vocabulary = [
    V("v-treinta", "treinta", "trinta", "num.", "/ˈtɾejnta/", ["s1"]),
    V("v-cuarenta", "cuarenta", "quarenta", "num.", "/kwaˈɾenta/", ["s1"]),
    V("v-cincuenta", "cincuenta", "cinquenta", "num.", "/θinˈkwenta/", ["s1"]),
    V("v-sesenta", "sesenta", "sessenta", "num.", "/seˈsenta/", ["s1"],
      note="Cuidado na escuta: se**s**enta (60) × se**t**enta (70)."),
    V("v-setenta", "setenta", "setenta", "num.", "/seˈtenta/", ["s2"]),
    V("v-ochenta", "ochenta", "oitenta", "num.", "/oˈtʃenta/", ["s2"]),
    V("v-noventa", "noventa", "noventa", "num.", "/noˈbenta/", ["s2"], note="O **v** soa /b/: /noˈbenta/."),
    V("v-novio", "el novio, la novia", "o namorado, a namorada", "subst.", "/el ˈnobjo, la ˈnobja/", ["s7"],
      note="Falso amigo: **novio** = namorado ≠ **noivo** do português. Só no casamento os novios são os noivos.",
      tags=FALSO_AMIGO),
]

grammar = [
    G("g1", "Dezenas e números até 99", [
        TAB(["Número", "Em espanhol"], [
            ["30", "treinta"], ["31", "treinta y uno"], ["40", "cuarenta"], ["45", "cuarenta y cinco"],
            ["50", "cincuenta"], ["60", "sesenta"], ["70", "setenta"], ["72", "setenta y dos"],
            ["80", "ochenta"], ["90", "noventa"], ["99", "noventa y nueve"],
        ]),
        TXT("A partir de 31, o número se escreve em três palavras, com **y** entre a dezena e a unidade: "
            "**treinta y uno**, **cuarenta y cinco**. Só até 29 é tudo junto (veintiséis)."),
        EX("s1"), EX("s2"), EX("s8"),
        WARN("✗ treintiuno → ✓ treinta y uno.\n\n"
             "✗ sessenta, oitenta → ✓ sesenta, ochenta."),
        TIP("Pronúncia: na escuta, **sesenta** (60) e **setenta** (70) só se diferenciam por uma consoante. E o "
            "**v** de **noventa** soa /b/."),
    ], practice=["e1", "e2", "e3", "e4", "e5"], minutes=5),
    G("g2", "Usted, ustedes, don, doña, señor e señora", [
        TXT("Com **usted** e **ustedes**, o verbo vai na 3ª pessoa: **usted tiene**, **ustedes son**."),
        EX("s5"), EX("s6"),
        TXT("Para tratar com respeito:\n\n"
            "- **don** e **doña** + **nome**: respeito e carinho com pessoas mais velhas, como **doña Carmen**.\n"
            "- **señor** e **señora** + **sobrenome**: **el señor Ortega**, **la señora Ruiz**. Falando diretamente "
            "com a pessoa, sem artigo: **Buenas tardes, señora Ruiz.**"),
        EX("s3"), EX("s4"), EX("s9"),
        WARN("✗ Señora Carmen → ✓ doña Carmen ou señora Ruiz.\n\n"
             "✗ Dona Carmen → ✓ doña Carmen.\n\n"
             "Don e doña vão com o nome; señor e señora, com o sobrenome."),
        CULT("Na Espanha, os mais jovens costumam chamar os vizinhos idosos de **don** e **doña** + nome. Na América, "
             "**don** e **doña** também são muito usados, por exemplo com os donos de uma loja do bairro."),
    ], practice=["e7", "e8", "e13"], minutes=5),
]

sentences = [
    S("s1", "Treinta, cuarenta, cincuenta, sesenta.", "Trinta, quarenta, cinquenta, sessenta."),
    S("s2", "Setenta, ochenta, noventa.", "Setenta, oitenta, noventa."),
    S("s3", "Buenos días, doña Carmen.", "Bom dia, dona Carmen."),
    S("s4", "Buenas tardes, señora Ruiz.", "Boa tarde, senhora Ruiz."),
    S("s5", "¿Usted tiene nietos?", "A senhora tem netos?"),
    S("s6", "¿Ustedes son de Toledo?", "Os senhores são de Toledo?"),
    S("s7", "¿Tienes novio o novia?", "Você tem namorado ou namorada?"),
    S("s8", "Tengo cuarenta y cinco años.", "Tenho quarenta e cinco anos."),
    S("s9", "El señor Ortega tiene cuarenta y cinco años.", "O senhor Ortega tem quarenta e cinco anos."),
]

situations = [
    SIT("d1", "As fotos de doña Carmen",
        "Júlia leva o aluguel à casa de doña Carmen, que aproveita para mostrar o álbum de fotos da família.",
        ["julia", "carmen"], [
            L("d1-1", "julia", "Buenas tardes, doña Carmen. ¿Qué tal?", "Boa tarde, dona Carmen. Tudo bem?"),
            L("d1-2", "carmen", "Muy bien, gracias. Esta es mi familia.", "Muito bem, obrigada. Esta é a minha família."),
            L("d1-3", "julia", "¿Quién es este señor?", "Quem é este senhor?"),
            L("d1-4", "carmen", "Es mi marido, Antonio. Tiene setenta y dos años.", "É o meu marido, Antonio. Tem setenta e dois anos."),
            L("d1-5", "carmen", "Y yo tengo setenta. ¡Somos mayores!", "E eu tenho setenta. Somos idosos!",
              note="Doña Carmen mesma conta a idade. Perguntar a idade de uma senhora pode soar indiscreto."),
            L("d1-6", "julia", "¿Y esta señora? ¿Es su hija?", "E esta senhora? É a sua filha?"),
            L("d1-7", "carmen", "Sí, es mi hija, Elena. Tiene cuarenta y cinco años.", "É, é a minha filha, Elena. Tem quarenta e cinco anos."),
            L("d1-8", "julia", "¿Y estos chicos?", "E estes jovens?"),
            L("d1-9", "carmen", "Son mis nietos, Pablo y Marta. Pablo tiene diecinueve años y Marta, quince.",
              "São os meus netos, Pablo e Marta. Pablo tem dezenove anos e Marta, quinze."),
            L("d1-10", "julia", "¿Y este chico?", "E este rapaz?"),
            L("d1-11", "carmen", "Es el novio de Marta. Tiene dieciséis años.", "É o namorado da Marta. Tem dezesseis anos."),
            L("d1-12", "julia", "¿El novio? ¿Con quince años?", "O namorado? Com quinze anos?",
              note="Júlia se espanta porque caiu no falso amigo: entendeu noivo (casamento). Novio é namorado."),
            L("d1-13", "carmen", "Sí, su novio. No es su marido. ¡Son muy jóvenes!", "Sim, o namorado dela. Não é marido. São muito jovens!"),
        ], minutes=4),
    SIT("d2", "Texto: o Javier se apresenta",
        "Na página do escritório de arquitetura, cada pessoa da equipe tem um texto curto. Este é o do Javier.",
        ["javier"], [
            L("d2-1", "javier", "Me llamo Javier Ortega y tengo cuarenta y cinco años.", "Eu me chamo Javier Ortega e tenho quarenta e cinco anos."),
            L("d2-2", "javier", "Soy arquitecto y soy de Madrid.", "Sou arquiteto e sou de Madrid."),
            L("d2-3", "javier", "Mi mujer, Ana, es periodista.", "Minha esposa, Ana, é jornalista."),
            L("d2-4", "javier", "Tenemos dos hijos: Diego, de doce años, y Lucas, de ocho.",
              "Temos dois filhos: Diego, de doze anos, e Lucas, de oito."),
            L("d2-5", "javier", "Mi madre tiene setenta y cinco años y es de Toledo.", "Minha mãe tem setenta e cinco anos e é de Toledo."),
        ], minutes=2),
]

PASSAGE = ("Me llamo Javier Ortega y tengo cuarenta y cinco años. Soy arquitecto y soy de Madrid. Mi mujer, Ana, "
           "es periodista. Tenemos dos hijos: Diego, de doce años, y Lucas, de ocho. Mi madre tiene setenta y cinco "
           "años y es de Toledo.")

exercises = [
    MC("e1", "vocabulary", "Qual é o número 70?", "70", ["setenta", "sesenta", "sietenta"], 0,
       "70 = setenta; 60 = sesenta."),
    MC("e2", "vocabulary", "Qual é o número 60?", "60", ["sesenta", "setenta", "seisenta"], 0),
    MC("e3", "vocabulary", "Como se escreve 31?", "31", ["treinta y uno", "treintiuno", "treinta e uno"], 0,
       "A partir de 31: dezena + y + unidade."),
    FB("e4", "vocabulary", "Complete: \"Antonio tem 72 anos.\"", "Antonio tiene setenta y [[a]] años.", {"a": ["dos"]}),
    LIS("e5", "Ouça e escolha o que foi dito.", "d1-4", "choose_text",
        ["Es mi marido, Antonio. Tiene setenta y dos años.", "Es mi marido, Antonio. Tiene sesenta y dos años.",
         "Es mi hijo, Antonio. Tiene setenta y dos años."], 0),
    LIS("e6", "Ouça e escreva a frase.", "s8", "dictation",
        accept=["Tengo cuarenta y cinco años.", "Tengo 45 años."]),
    MC("e7", "grammar", "Como a Júlia chama a vizinha idosa, com respeito e carinho?", "a vizinha Carmen Ruiz",
       ["doña Carmen", "señora Carmen", "dona Carmen"], 0, "Doña vai com o nome; señora, com o sobrenome."),
    MC("e8", "grammar", "Você cumprimenta a senhora Ruiz. O que diz?", "Boa tarde!",
       ["Buenas tardes, señora Ruiz.", "Buenas tardes, la señora Ruiz.", "Buenas tardes, doña Ruiz."], 0,
       "Falando com a pessoa, sem artigo; doña não vai com o sobrenome."),
    MC("e9", "vocabulary", "Marta tem 15 anos e tiene novio. Isso quer dizer que ela…", "Marta tiene novio.",
       ["tem namorado", "vai se casar", "tem um noivo"], 0, "Novio = namorado."),
    MC("e10", "reading", "Leia o texto do Javier e responda.", "Quantos anos tem o Diego?",
       ["12", "8", "45"], 0, "Diego, de doce años.", passage=PASSAGE),
    MC("e11", "reading", "Leia o texto do Javier e responda.", "Qual é a profissão da Ana?",
       ["Jornalista", "Arquiteta", "Médica"], 0, "Mi mujer, Ana, es periodista.", passage=PASSAGE),
    ORD("e12", "Monte a frase.", "s9"),
    MC("e13", "grammar", "Com usted e ustedes, o verbo vai em qual pessoa?", "usted / ustedes",
       ["Na 3ª pessoa, como ele e eles", "Na 2ª pessoa, como tú e vosotros"], 0,
       "Usted tiene, ustedes son: 3ª pessoa."),
]

LESSON = LESSON(
    "basico-t2-l6", "basico-t2", "Integração: as fotos de doña Carmen",
    "O álbum de fotos de doña Carmen: dezenas até 99, usted e ustedes, don, doña, señor, señora e o falso amigo novio.",
    ["Contar até 99", "Tratar com respeito: usted, ustedes, don, doña, señor, señora",
     "Não confundir novio e noivo", "Entender um diálogo longo e um texto de apresentação"],
    30, 60, vocabulary, grammar, sentences, situations, exercises)
