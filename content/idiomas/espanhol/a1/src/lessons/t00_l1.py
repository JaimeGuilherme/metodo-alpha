from common import *

FORMS = ""  # orientação: sem espanhol para o aluno produzir

grammar = [
    G("g1", "O que é o Método Alpha", [
        TXT("O Método Alpha é um **guia autodidata**: não há vídeos nem tira-dúvidas. Você conduz o próprio estudo, "
            "e a trilha, o Cronograma, o Pomodoro, o Anki e as provas mostram o caminho, do zero até o Nível A1."),
        TXT("Cada lição segue a mesma ordem:\n\n"
            "1. **Vocabulário**: até 12 palavras ou expressões novas, com áudio e transcrição.\n"
            "2. **Gramática**: a estrutura explicada em português, com várias frases de exemplo.\n"
            "3. **Situações**: diálogos com o elenco fixo, em Madrid.\n"
            "4. **Prática**: exercícios que concluem a lição."),
        TIP("O áudio é do **espanhol da Espanha**, a mesma norma das provas DELE. Ouça cada frase a **0,75×** "
            "e depois a **1,0×**, repetindo em voz alta. As diferenças da América Latina aparecem nas notas "
            "\"América\"."),
        TXT("A transcrição de cada palavra usa o **Alfabeto Fonético Internacional (IPA)**, com a sílaba forte "
            "marcada por ˈ. Os símbolos aparecem aos poucos, nas dicas de pronúncia; você não precisa decorar "
            "uma tabela. O espanhol se escreve quase como se fala, então o IPA serve sobretudo para mostrar a "
            "sílaba forte e os sons que o português não tem."),
    ], minutes=3),
    G("g2", "Sua rotina diária", [
        TXT("Uma sessão típica, em blocos de **Pomodoro (25 min de foco + 5 de pausa)**:"),
        TAB(["Passo", "O que fazer"], [
            ["1. Anki", "Revise os cartões do dia antes de tudo."],
            ["2. Lição", "Vocabulário, Gramática e Situações, com o áudio."],
            ["3. Prática", "Faça os exercícios até concluir a lição."],
            ["4. Cartões", "Exporte os cartões da lição para o Anki."],
        ]),
        TXT("O **Cronograma** usa as horas que você define para cada dia da semana e se ajusta sozinho ao seu "
            "ritmo real. O teto é de **20 itens novos por dia**: o app não agenda num mesmo dia lições que "
            "passem disso, e o Anki deve usar o mesmo limite em \"Novos cartões/dia\"."),
        TXT("Os cartões vão para **2 subbaralhos**:\n\n"
            "- **Espanhol::Frases**: frases das lições e falas dos diálogos com 3 palavras ou mais, sem repetir.\n"
            "- **Espanhol::Vocabulario**: palavras e expressões, com significado, transcrição, nota de uso e "
            "frase de exemplo."),
        TIP("Nas respostas digitadas, **acentos e ñ contam**: tú (você) e tu (teu) são palavras diferentes. "
            "No celular, segure a tecla **n** para achar o **ñ** e a vogal para achar o acento. Os sinais "
            "¿ e ¡ não precisam ser digitados."),
    ], minutes=3),
    G("g3", "Provas, trilha e armadilhas do portunhol", [
        TXT("- **Desafio do Tópico**: 20 questões sorteadas de todas as lições do Tópico; com 70%, o próximo "
            "Tópico é liberado.\n"
            "- **Exame de Progressão**: conclui o Nível A1 (ou permite pulá-lo se você já sabe).\n"
            "- **Simulados no formato do DELE A1**: as provas de Leitura e de Audição em tamanho real. São "
            "simulados não oficiais, sem vínculo com o Instituto Cervantes.\n"
            "- **Teste de Proficiência**: mostra onde você está e de onde retomar."),
        TXT("Para quem fala português, o espanhol parece fácil, e é aí que mora o perigo: o **portunhol**. "
            "A trilha **Falsos Amigos** reúne as palavras que enganam (como *apellido*, que é **sobrenome**) e as "
            "expressões que mudam (como *tener hambre*, \"ter fome\")."),
        WARN("Os erros típicos aparecem marcados com ✗ e a forma certa com ✓, sempre nestes avisos, "
             "nunca nas frases que viram cartão ou áudio. Exemplo: ✗ Mi apelido es Ferreira. → "
             "✓ Mi apellido es Ferreira."),
        CULT("Personagens que você vai acompanhar: **Júlia**, arquiteta brasileira recém-chegada a Madrid; "
             "**Lucía**, a colega de apartamento madrilenha; **Javier**, o chefe da Júlia; **doña Carmen**, a "
             "vizinha e dona do apartamento; **Mateo**, colombiano, garçom do bar da esquina; e **Thiago**, um "
             "amigo da Júlia que acha que espanhol é igual a português."),
    ], minutes=3),
]

exercises = [
    MC("e1", "reading", "Fixação do guia.", "Qual é a ordem de uma lição?",
       ["Vocabulário → Gramática → Situações → Prática",
        "Prática → Vocabulário → Situações → Gramática",
        "Situações → Prática → Gramática → Vocabulário"], 0,
       "A lição começa pelas palavras, passa pela estrutura, mostra tudo em diálogos e termina na Prática.",
       use=PRACTICE),
    MC("e2", "reading", "Fixação do guia.", "Qual é o teto de itens novos por dia?",
       ["20 itens", "50 itens", "Não há limite"], 0,
       "O Cronograma e o Anki usam o mesmo teto: 20 itens novos por dia.", use=PRACTICE),
    MC("e3", "reading", "Fixação do guia.", "Para qual subbaralho vão as palavras e expressões?",
       ["Espanhol::Vocabulario", "Espanhol::Frases", "Um subbaralho para cada lição"], 0,
       "Palavras e expressões vão para Espanhol::Vocabulario; frases e falas, para Espanhol::Frases.",
       use=PRACTICE),
    MC("e4", "reading", "Fixação do guia.", "Numa resposta digitada, \"tu\" no lugar de \"tú\" é aceito?",
       ["Não: acentos e ñ contam", "Sim: acentos são ignorados"], 0,
       "Tú (você) e tu (teu, tua) são palavras diferentes. Já os sinais ¿ e ¡ podem ficar de fora.",
       use=PRACTICE),
    MC("e5", "reading", "Fixação do guia.", "De qual variante é o áudio do Método Alpha?",
       ["Espanhol da Espanha, com notas sobre a América", "Espanhol do México, com notas sobre a Espanha",
        "Uma mistura de vozes de vários países"], 0,
       "O áudio segue a norma da Espanha, a mesma das provas DELE; as notas \"América\" mostram as diferenças.",
       use=PRACTICE),
]

LESSON = LESSON(
    "basico-t00-l1", "basico-t00", "Como estudar pelo Método Alpha",
    "Guia rápido: a ordem da lição, a rotina diária, o Anki, as provas e a trilha Falsos Amigos.",
    ["Entender a ordem de cada lição", "Montar a rotina diária com Pomodoro e Anki",
     "Conhecer as provas e a trilha Falsos Amigos"],
    5, 20, [], grammar, [], [], exercises)
