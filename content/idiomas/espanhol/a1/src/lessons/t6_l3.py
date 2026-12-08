from common import *

FORMS = (forms(irregular("costar", "o>ue"))
         + " ciento doscientos doscientas trescientos trescientas cuatrocientos cuatrocientas seiscientos seiscientas"
         + " ochocientos ochocientas")

vocabulary = [
    V("v-cien", "cien", "cem", "num.", "/ˈθjen/", ["s9"],
      note="Cien sozinho ou antes de substantivo e de mil (cien euros, cien mil); ciento antes de outro número "
           "(ciento uno, ciento veinte)."),
    V("v-quinientos", "quinientos, quinientas", "quinhentos, quinhentas", "num.", "/kiˈnjentos, kiˈnjentas/", ["s10"],
      note="Irregular: quinientos (e não cinco + cientos). Concorda com o substantivo: quinientas personas."),
    V("v-setecientos", "setecientos, setecientas", "setecentos, setecentas", "num.", "/seteˈθjentos, seteˈθjentas/",
      ["s16"], note="Irregular: sete-, sem o i de siete."),
    V("v-novecientos", "novecientos, novecientas", "novecentos, novecentas", "num.", "/nobeˈθjentos, nobeˈθjentas/",
      ["s7"], note="Irregular: nove-, sem o ue de nueve."),
    V("v-mil", "mil", "mil", "num.", "/ˈmil/", ["s11"],
      note="Sem un (mil euros) e invariável (dos mil, tres mil)."),
    V("v-euro", "el euro", "o euro", "subst. m.", "/el ˈewɾo/", ["s14"],
      note="Un euro, veintiún euros (uno vira un antes do substantivo masculino)."),
    V("v-centimo", "el céntimo", "o centavo (de euro)", "subst. m.", "/el ˈθentimo/", ["s15"],
      note="Cem céntimos = um euro. Na leitura do preço: tres euros con cincuenta (céntimos)."),
    V("v-precio", "el precio", "o preço", "subst. m.", "/el ˈpɾeθjo/", ["s13"]),
    V("v-costar", "costar (o>ue)", "custar", "verbo", "/kosˈtaɾ/", ["s1"],
      note=f"Presente: {conj('costar', 'o>ue')}. Quase sempre na 3ª pessoa: ¿Cuánto cuesta? ¿Cuánto cuestan?"),
    V("v-caro", "caro, cara", "caro, cara", "adj.", "/ˈkaɾo, ˈkaɾa/", ["s6"],
      note="Muy caro, nunca ✗ mucho caro: antes de adjetivo, muy."),
    V("v-barato", "barato, barata", "barato, barata", "adj.", "/baˈɾato, baˈɾata/", ["d2-6"]),
]

grammar = [
    G("g1", "As centenas", [
        TXT("**Cien** é o 100 exato e o 100 antes de substantivo (cien euros). Antes de outro número, vira **ciento** "
            "(ciento uno, ciento veinte). De 200 a 900, a centena tem masculino e feminino, e concorda com o substantivo "
            "(doscientos euros, doscientas personas). Três são irregulares: **quinientos, setecientos, novecientos**."),
        TAB(["Número", "Em espanhol"], [
            ["100", "cien"],
            ["101 / 120", "ciento uno / ciento veinte"],
            ["200", "doscientos, doscientas"],
            ["300", "trescientos, trescientas"],
            ["400", "cuatrocientos, cuatrocientas"],
            ["500", "quinientos, quinientas"],
            ["600", "seiscientos, seiscientas"],
            ["700", "setecientos, setecientas"],
            ["800", "ochocientos, ochocientas"],
            ["900", "novecientos, novecientas"],
        ]),
        TXT("Entre a centena e o resto não há **y**: ciento veinte, trescientos cincuenta. O **y** só aparece entre "
            "dezena e unidade: trescientos cincuenta y cinco."),
        EX("s9"), EX("s10"), EX("s16"),
        WARN("✗ Cincocientos. → ✓ Quinientos.\n\n"
             "✗ Ciento euros. → ✓ Cien euros.\n\n"
             "✗ Cien veinte. → ✓ Ciento veinte.\n\n"
             "✗ Quinientos personas. → ✓ Quinientas personas."),
        TIP("Pronúncia: **cien** e **-cientos** têm o /θ/ peninsular: /ˈθjen/, /seteˈθjentos/. E nenhuma vogal fica "
            "nasal: cien termina num n limpo."),
    ], practice=["e1", "e2", "e3", "e6"], minutes=6),
    G("g2", "Mil", [
        TXT("**Mil** não leva un e não vai para o plural: mil, dos mil, tres mil. Depois dele, o número segue sem y: "
            "mil quinientos, mil doscientos."),
        EX("s11"),
        WARN("✗ Un mil euros. → ✓ Mil euros.\n\n"
             "✗ Dos miles. → ✓ Dos mil.\n\n"
             "✗ Mil y quinientos. → ✓ Mil quinientos."),
    ], practice=["e4", "e13", "e14"], minutes=3),
    G("g3", "Preços e costar", [
        TXT("Para perguntar o preço: **¿Cuánto cuesta?** (uma coisa) e **¿Cuánto cuestan?** (várias). Costar é o > ue. "
            "Para o total da conta: **¿Cuánto es?**\n\n"
            "Na escrita, o preço vem com vírgula decimal e o € depois, separado por um espaço: **3,50 €**. Na fala: "
            "**tres euros con cincuenta**. Com 1 e 21, o uno vira **un**: un euro, veintiún euros."),
        PAT("¿Cuánto cuesta(n) + coisa?", ("¿Cuánto", None), ("cuestan", "costar conjugado"), ("los huevos?", "a coisa")),
        EX("s1"), EX("s2"), EX("s3"), EX("s4"), EX("s14"),
        WARN("✗ ¿Cuánto cuesta los huevos? → ✓ ¿Cuánto cuestan los huevos?\n\n"
             "✗ ¿Cuántos cuesta? → ✓ ¿Cuánto cuesta?\n\n"
             "✗ € 3.50 → ✓ 3,50 €\n\n"
             "✗ Uno euro. → ✓ Un euro."),
        CULT("Em Madrid, um café no bar custa por volta de 1,50 €, e um quarto num apartamento compartilhado no centro "
             "passa fácil dos 450 € por mês. Os preços nas lojas já incluem o imposto (IVA)."),
        EX("s5"), EX("s6"), EX("s7"), EX("s12"), EX("s13"),
    ], practice=["e5", "e7", "e8", "e9"], minutes=5),
]

sentences = [
    S("s1", "¿Cuánto cuesta el café?", "Quanto custa o café?"),
    S("s2", "El café cuesta 1,50 €.", "O café custa 1,50 €.", tts="El café cuesta un euro con cincuenta."),
    S("s3", "¿Cuánto cuestan los huevos?", "Quanto custam os ovos?"),
    S("s4", "Los huevos cuestan 2,20 €.", "Os ovos custam 2,20 €.", tts="Los huevos cuestan dos euros con veinte."),
    S("s5", "Este móvil cuesta 350 €.", "Este celular custa 350 €.", tts="Este móvil cuesta trescientos cincuenta euros."),
    S("s6", "Es muy caro.", "É muito caro."),
    S("s7", "Un piso en Lavapiés cuesta 900 € al mes.", "Um apartamento em Lavapiés custa 900 € por mês.",
      tts="Un piso en Lavapiés cuesta novecientos euros al mes."),
    S("s9", "Tengo cien euros.", "Tenho cem euros."),
    S("s10", "Hay quinientas personas en la plaza.", "Tem quinhentas pessoas na praça."),
    S("s11", "El billete de avión cuesta 1.200 €.", "A passagem de avião custa 1.200 €.",
      tts="El billete de avión cuesta mil doscientos euros."),
    S("s12", "La mochila cuesta 120 €.", "A mochila custa 120 €.", tts="La mochila cuesta ciento veinte euros."),
    S("s13", "El precio es 21 €.", "O preço é 21 €.", tts="El precio es veintiún euros."),
    S("s14", "Una caña cuesta 2 €.", "Um chope custa 2 €.", tts="Una caña cuesta dos euros."),
    S("s15", "El pan cuesta 80 céntimos.", "O pão custa 80 centavos.", tts="El pan cuesta ochenta céntimos."),
    S("s16", "El ordenador cuesta 700 €.", "O computador custa 700 €.", tts="El ordenador cuesta setecientos euros."),
]

situations = [
    SIT("d1", "Quanto custa morar em Lavapiés?",
        "Quinta, 22 de outubro, à noite. O Thiago ainda dorme no sofá e quer um lugar para ele. Ele pergunta os preços "
        "para a Lucía.",
        ["thiago", "lucia"], [
            L("d1-1", "thiago", "Lucía, ¿cuánto cuesta un piso en Lavapiés?", "Lucía, quanto custa um apartamento em Lavapiés?"),
            L("d1-2", "lucia", "Un piso pequeño cuesta 900 € al mes.", "Um apartamento pequeno custa 900 € por mês.",
              tts="Un piso pequeño cuesta novecientos euros al mes."),
            L("d1-3", "thiago", "¡Novecientos euros! Es muy caro.", "Novecentos euros! É muito caro.",
              note="O Thiago quase disse ✗ Es mucho caro. Antes de adjetivo, muy."),
            L("d1-4", "lucia", "Sí. Una habitación cuesta 450 €.", "É. Um quarto custa 450 €.",
              tts="Sí. Una habitación cuesta cuatrocientos cincuenta euros."),
            L("d1-5", "thiago", "Prefiero una habitación.", "Prefiro um quarto."),
            L("d1-6", "lucia", "En el barrio hay muchas habitaciones.", "No bairro tem muitos quartos."),
            L("d1-7", "thiago", "¿Y cuánto cuesta el metro?", "E quanto custa o metrô?"),
            L("d1-8", "lucia", "Un billete cuesta 1,50 €.", "Uma passagem custa 1,50 €.",
              tts="Un billete cuesta un euro con cincuenta."),
        ], minutes=3),
    SIT("d2", "A mochila nova",
        "Sexta, 23 de outubro, sete da tarde, no centro. O Thiago e a Júlia olham as vitrines de uma loja de mochilas.",
        ["thiago", "julia"], [
            L("d2-1", "thiago", "Júlia, ¿cuánto cuesta esta mochila?", "Júlia, quanto custa esta mochila?"),
            L("d2-2", "julia", "Cuesta 120 €.", "Custa 120 €.", tts="Cuesta ciento veinte euros."),
            L("d2-3", "thiago", "¿Ciento veinte? ¡Es muy cara!", "Cento e vinte? É muito cara!",
              note="O Thiago quase disse ✗ ciento y veinte. Depois da centena não há y."),
            L("d2-4", "julia", "¿Y esta? Cuesta 35 €.", "E esta? Custa 35 €.", tts="¿Y esta? Cuesta treinta y cinco euros."),
            L("d2-5", "thiago", "¿Treinta y cinco euros? Muy bien.", "Trinta e cinco euros? Muito bem."),
            L("d2-6", "thiago", "Es barata. Prefiero esta mochila.", "É barata. Prefiro esta mochila."),
        ], minutes=2),
]

exercises = [
    MC("e1", "vocabulary", "Como se escreve 500 por extenso?", "500", ["quinientos", "cincocientos", "cinco cientos"], 0,
       "Irregular: quinientos."),
    MC("e2", "vocabulary", "Como se lê 100 €?", "100 €", ["cien euros", "ciento euros", "un ciento euros"], 0,
       "Antes de substantivo, cien."),
    FB("e3", "grammar", "Complete a leitura de 120 €.", "Cuesta [[a]] veinte euros.", {"a": ["ciento"]},
       "Antes de outro número, ciento."),
    MC("e4", "vocabulary", "Como se lê 1.000 €?", "1.000 €", ["mil euros", "un mil euros", "uno mil euros"], 0,
       "Mil não leva un."),
    MC("e5", "grammar", "Qual forma completa?", "¿Cuánto ___ los huevos?", ["cuestan", "cuesta", "costan"], 0,
       "Os huevos são o sujeito, no plural: cuestan."),
    MC("e6", "grammar", "Qual forma completa? (500 pessoas)", "Hay ___ personas en la plaza.",
       ["quinientas", "quinientos", "cincocientas"], 0, "Personas é feminino: quinientas."),
    FB("e7", "vocabulary", "Complete com o contrário de barato.", "Es muy [[a]].", {"a": ["caro"]}),
    MC("e8", "vocabulary", "Como se lê 1,50 €?", "1,50 €",
       ["un euro con cincuenta", "uno euro con cincuenta", "un euros con cincuenta"], 0,
       "Uno vira un antes de euro, e euro fica no singular."),
    LIS("e9", "Ouça e escolha o que foi dito.", "s5", "choose_text",
        ["Este móvil cuesta 350 €.", "Este móvil cuesta 250 €.", "Este móvil cuesta 530 €."], 0),
    LIS("e10", "Ouça e escolha a tradução.", "s3", "choose_translation",
        ["Quanto custam os ovos?", "Quanto custa o ovo?", "Quantos ovos tem?"], 0),
    ORD("e11", "Monte a pergunta.", "s1"),
    LIS("e12", "Ouça e escreva a frase.", "s6", "dictation", accept=["Es muy caro."]),
    MC("e13", "vocabulary", "Como se diz dois mil euros?", "2.000 €", ["dos mil euros", "dos miles euros", "dos mil de euros"], 0,
       "Mil é invariável."),
    MC("e14", "vocabulary", "Como se lê 1.500?", "1.500", ["mil quinientos", "mil y quinientos", "un mil quinientos"], 0,
       "Sem un e sem y."),
]

LESSON = LESSON(
    "basico-t6-l3", "basico-t6", "Números grandes e preços",
    "As centenas (cien, ciento, quinientos), mil, os preços em euro e o verbo costar.",
    ["Ler e dizer números até 9.999", "Perguntar e dizer preços com costar",
     "Escrever preços no formato espanhol (3,50 €)", "Usar caro e barato com muy"],
    30, 50, vocabulary, grammar, sentences, situations, exercises)
