from alpha import *

LESSON = orientation(
    "basico-t00-l1", "basico-t00",
    "Como estudar pelo Método Alpha",
    "Guia de 5 minutos: o ritmo diário, o Pomodoro, o Anki e as provas do Nível Básico.",
    [
        "Entender como funciona um guia autodidata, sem vídeos",
        "Montar o ritmo diário: Anki, lição nova, Prática e cartões",
        "Saber o que liberam os Desafios, o Exame de Progressão e os Simulados",
    ],
    5, 20,
    [
        G("g-metodo", "O que é o Método Alpha", 2, [
            T("O Método Alpha é um **guia autodidata**: não há vídeos nem plantão de dúvidas. Quem conduz é você, e o app organiza o caminho, mede o seu ritmo e diz o que fazer em seguida.\n\n"
              "Cada lição segue a mesma ordem:\n\n"
              "1. **Vocabulário**: palavras e expressões novas (no máximo 12 por lição).\n"
              "2. **Gramática**: a estrutura explicada em português, com várias frases de exemplo.\n"
              "3. **Situações**: diálogos curtos com o mesmo grupo de personagens, em Chicago.\n"
              "4. **Prática**: exercícios que concluem a lição."),
            TIP("**Ouça tudo.** Toda frase tem áudio. Comece em **0,75×** e passe para **1,0×** quando entender sem ler. Repita as frases em voz alta, imitando o ritmo."),
            T("O inglês deste Nível é o **americano**. Cada palavra traz a pronúncia em **IPA** entre barras, como em /heˈloʊ/. Você não precisa decorar os símbolos: os mais difíceis para brasileiros aparecem aos poucos, nas notas de pronúncia."),
        ]),
        G("g-ritmo", "Seu ritmo diário", 2, [
            T("Um dia de estudo bem feito tem 4 passos:\n\n"
              "1. **Anki**: faça as revisões do dia antes de qualquer coisa nova.\n"
              "2. **Lição nova** com o **Pomodoro**: 25 minutos de foco e 5 de pausa (a cada 4 focos, uma pausa de 15).\n"
              "3. **Prática** da lição, até o fim.\n"
              "4. **Exportar os cartões** da lição para o Anki.\n\n"
              "No **Cronograma**, você informa quanto tempo tem em cada dia da semana. O app mede o seu ritmo real e replaneja sozinho quando um dia não sai como o previsto."),
            WARN("**Não acumule novidades.** O teto saudável é de **20 itens novos por dia** (lições + Anki). O Cronograma respeita esse limite; no Anki, use o mesmo número em \"Novos cartões/dia\"."),
        ]),
        G("g-anki-provas", "Anki, Desafios e provas", 1, [
            T("**Anki.** Os cartões vão para 2 subbaralhos:\n\n"
              "- **Ingles::Frases**: frases completas, para fixar a estrutura;\n"
              "- **Ingles::Vocabulario**: palavras, expressões e *phrasal verbs*, com IPA e nota de uso.\n\n"
              "O tutorial \"Anki do zero\", na aba Revisão, mostra a importação passo a passo."),
            T("**Provas.**\n\n"
              "- **Desafio do Tópico**: 20 questões sorteadas, 70% para aprovar. Libera o Tópico seguinte.\n"
              "- **Exame de Progressão**: conclui o Nível Básico. Se você já sabe inglês, pode fazê-lo antes e pular o Nível.\n"
              "- **Simulados CEFR A1**: provas completas de 60 minutos, para treinar tempo e escuta.\n\n"
              "Já estudou inglês antes? Faça o **Teste de Proficiência** para saber de onde começar."),
        ]),
    ],
    [
        MC("e1", "vocabulary", "Qual é a ordem certa de um dia de estudo?",
           "Escolha a sequência recomendada.",
           ["Anki → lição nova → Prática → exportar cartões",
            "Lição nova → Prática → Anki no fim de semana",
            "Exportar cartões → lição nova → Anki → Prática"], 0,
           "As revisões do Anki vêm **primeiro**, enquanto a memória está fresca; depois, a lição nova, a Prática e os cartões novos.", use=P),
        MC("e2", "vocabulary", "Como funciona o Pomodoro padrão?",
           "Escolha a opção certa.",
           ["25 min de foco e 5 de pausa", "50 min de foco e 2 de pausa", "10 min de foco e 10 de pausa"], 0,
           "Padrão **25/5**, com uma pausa longa de 15 min a cada 4 focos.", use=P),
        MC("e3", "vocabulary", "Para qual subbaralho do Anki vai uma frase completa, como \"Nice to meet you, Emma.\"?",
           "Escolha o subbaralho.",
           ["Ingles::Frases", "Ingles::Vocabulario"], 0,
           "Frases completas vão para **Ingles::Frases**; palavras e expressões soltas vão para **Ingles::Vocabulario**.", use=P),
        MC("e4", "vocabulary", "O que o Desafio do Tópico faz?",
           "Escolha a opção certa.",
           ["Libera o Tópico seguinte quando você acerta 70% ou mais",
            "Conclui o Nível Básico inteiro",
            "Só serve de revisão e não libera nada"], 0,
           "O Desafio libera o próximo Tópico. Quem conclui o Nível é o **Exame de Progressão**.", use=P),
        MC("e5", "vocabulary", "Qual é o teto saudável de itens novos por dia?",
           "Escolha a opção certa.",
           ["20 itens", "50 itens", "Não há limite"], 0,
           "Com **20 itens novos por dia**, as revisões do Anki continuam leves e a memória de longo prazo agradece.", use=P),
    ],
)
