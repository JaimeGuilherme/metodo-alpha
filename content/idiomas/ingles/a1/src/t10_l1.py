"""T10 — Reta Final A1 (orientação). Os marcos são calculados das lições de estudo T1–T9, não digitados à mão."""
import glob, importlib, os, re
from alpha import *

HERE = os.path.dirname(os.path.abspath(__file__))
MODS = sorted((os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "t[1-9]_l*.py"))),
              key=lambda m: tuple(int(x) for x in re.findall(r"\d+", m)))
STUDY = [importlib.import_module(m).LESSON for m in MODS]

N_LESSONS = len(STUDY)
N_VOCAB = sum(len(l["vocabulary"]) for l in STUDY)
N_PV = sum(1 for l in STUDY for v in l["vocabulary"] if v.get("pos") == "phrasal verb")
N_GRAMMAR = sum(len(l["grammar"]) for l in STUDY)
N_DIALOGUES = sum(len(l["situations"]) for l in STUDY)
N_SENTENCES = sum(len(l["sentences"]) for l in STUDY) + sum(len(s["lines"]) for l in STUDY for s in l["situations"])

LESSON = orientation(
    "basico-t10-l1", "basico-t10",
    "Parabéns e estratégia de prova",
    "Guia de 3 minutos: o que você conquistou no A1, como fazer o Exame e os Simulados e o que vem no A2.",
    [
        "Ver os marcos do A1 que você completou",
        "Aplicar a estratégia de prova: tempo por parte, nada em branco, ler antes de ouvir",
        "Saber o que o A2 traz: o passado, o futuro e as comparações",
    ],
    3, 20,
    [
        G("g-marcos", "Você chegou ao fim do A1", 1, [
            T(f"Parabéns! Nas **{N_LESSONS} lições** do Nível Básico, você estudou:\n\n"
              f"- **{N_VOCAB} palavras e expressões**, entre elas **{N_PV} phrasal verbs**;\n"
              f"- **{N_GRAMMAR} pontos de gramática**, do *to be* ao present continuous;\n"
              f"- **{N_DIALOGUES} diálogos** e textos com a Bia, o Rafa, a Emma, o Tom, a Linda e o Sam, num total de **{f"{N_SENTENCES:,}".replace(",", ".")} frases** com áudio.\n\n"
              "Se você exportou os cartões de cada lição, todo esse material já está no seu Anki, nos subbaralhos *Ingles::Frases* e *Ingles::Vocabulario*."),
            TB(["No A1, você consegue…", "Onde aprendeu"], [
                ["Cumprimentar, se apresentar e soletrar o nome", "Tópico 1"],
                ["Falar da família, do trabalho e dos objetos do dia a dia", "Tópicos 2 e 5"],
                ["Descrever a casa, o bairro e pedir direções", "Tópico 3"],
                ["Contar a rotina, as horas, os dias e as datas", "Tópicos 4 e 5"],
                ["Pedir num café ou restaurante, perguntar preços e fazer compras", "Tópico 6"],
                ["Falar de gostos, esportes e planos, e dar opinião", "Tópico 7"],
                ["Dizer o que sabe fazer, pedir favores e preencher formulários", "Tópico 8"],
                ["Contar o que está acontecendo agora, falar do tempo e das roupas", "Tópico 9"],
            ]),
        ]),
        G("g-estrategia", "Estratégia para o Exame e os Simulados", 1, [
            T("O **Exame de Progressão** conclui o Nível: são 55 questões em 60 minutos, em 3 partes com cronômetro próprio "
              "(**Vocabulary** 15 min, **Grammar & Reading** 25 min, **Listening** 20 min). Para passar, você precisa de 60 de 100 pontos **e** do mínimo de cada parte. "
              "Os **Simulados CEFR A1** seguem a mesma lógica, com 2 partes.\n\n"
              "1. **Divida o tempo.** Dá cerca de 45 segundos por questão de vocabulário e pouco mais de 1 minuto nas de leitura. Travou? Marque um palpite e siga.\n"
              "2. **Nada em branco.** Questão em branco vale o mesmo que erro. Elimine as alternativas absurdas e escolha entre as que sobraram.\n"
              "3. **Leia a pergunta antes do áudio.** Na escuta, olhe a pergunta e as alternativas primeiro: você vai saber o que procurar.\n"
              "4. **Escute duas vezes.** Nos Simulados, cada áudio toca até 2 vezes. Use a primeira para entender a ideia e a segunda para confirmar o detalhe.\n"
              "5. **Na leitura, procure palavras-chave** (nomes, números, dias, horários) no texto, em vez de ler tudo de novo."),
            TIP("**Antes da prova:** faça as revisões do Anki do dia e refaça o Desafio do Tópico em que você foi pior. No dia, um Pomodoro de aquecimento basta."),
            WARN("O Exame **não corrige a cada questão**: o resultado e a revisão dos erros aparecem só no final. Se o tempo de uma parte acabar, ela é entregue como está."),
        ]),
        G("g-ponte-a2", "O que vem no A2", 1, [
            T("No A1, tudo ficou no **presente**. O Nível A2 abre três portas novas, usando os mesmos personagens:"),
            TB(["No A1 (presente)", "No A2"], [
                ["I work in Chicago.", "O passado: I worked in Brazil. I was tired."],
                ["Let's go to the zoo!", "O futuro: I'm going to visit Mexico. It will rain."],
                ["Chicago is cold.", "As comparações: Chicago is colder than Belo Horizonte."],
            ]),
            CULT("A trilha de **Phrasal Verbs** continua no A2, a partir do item 21. Os 20 do A1 já estão no seu Anki, sempre com uma frase de contexto."),
        ]),
    ],
    [
        MC("e1", "vocabulary", "No Exame, uma questão deixada em branco vale…", "Escolha a resposta.",
           ["o mesmo que um erro", "meio ponto", "nada: ela é ignorada na nota"], 0,
           "Branco conta como erro. Sempre marque um palpite.", use=P),
        MC("e2", "listening", "Na parte de escuta, o que fazer antes de dar o play?", "Escolha a resposta.",
           ["Ler a pergunta e as alternativas", "Pular para a próxima questão", "Escrever tudo o que ouvir"], 0,
           "Lendo antes, você sabe o que procurar no áudio.", use=P),
        MC("e3", "grammar", "Qual destes assuntos é novidade do A2?", "Escolha a resposta.",
           ["O passado (I worked, I was)", "O present continuous (I'm working)", "Can e can't"], 0,
           "O present continuous e o *can* já são do A1.", use=P),
    ])
