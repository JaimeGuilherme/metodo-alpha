from common import *

FORMS = ""  # orientação: sem espanhol para o aluno produzir

# Os marcos ⟪…⟫ são preenchidos pelo build.py com os números reais das lições T1–T9 (o validador confere).
grammar = [
    G("g1", "Seu A1 em números", [
        TXT("Parabéns: você chegou ao fim do Nível Básico. Nas lições de estudo, você viu:\n\n"
            "- **⟪licoes⟫ lições** em **⟪topicos⟫ Tópicos**;\n"
            "- **⟪vocab⟫ vocábulos** (palavras e expressões, todos no Espanhol::Vocabulario);\n"
            "- **⟪gramatica⟫ pontos de gramática**, só no presente, como pede o A1;\n"
            "- **⟪frases⟫ cartões de frases** no Espanhol::Frases, sem repetição;\n"
            "- **⟪dialogos⟫ diálogos e textos** com o elenco, em **⟪falas⟫ falas**;\n"
            "- **⟪trilha⟫ itens da trilha Falsos Amigos** (⟪falsos⟫ falsos amigos e ⟪expressoes⟫ expressões)."),
        TXT("Com isso, você já se apresenta, fala da família, da casa, da rotina e dos gostos, pede no bar, "
            "compra no mercado, descreve pessoas e o tempo, combina planos e escreve uma mensagem curta. É o que o "
            "DELE A1 pede."),
    ]),
    G("g2", "Estratégia para o Exame e os Simulados", [
        TXT("O **Exame de Progressão** conclui o Nível: Vocabulario (20 questões, 15 min, mínimo 12 de 30), "
            "Gramática y Lectura (20 questões, 25 min, mínimo 16 de 40) e Comprensión Auditiva (15 questões, 20 min, "
            "mínimo 12 de 30). A aprovação pede **60 de 100** e o mínimo de cada seção. Os **Simulados no formato do "
            "DELE A1** trazem a Leitura (45 min) e a Audição (25 min) em tamanho real."),
        TXT("- **Nada em branco**: questão em branco vale erro, e o erro não tira pontos. Na dúvida, escolha.\n"
            "- **Leia a pergunta antes do áudio**: você sabe o que procurar (uma hora, um lugar, um preço).\n"
            "- **Escute duas vezes**: na primeira, a ideia geral; na segunda, o detalhe.\n"
            "- **Controle o tempo**: cada seção tem cronômetro próprio; não fique preso numa questão."),
        TIP("Antes do Exame, refaça os Desafios em que você teve menos de 80% e revise no Anki os cartões "
            "marcados como difíceis."),
    ], minutes=1),
    G("g3", "Escrita e fala: roteiro de autoavaliação", [
        TXT("O app não corrige escrita nem fala. Para as provas 3 e 4 do DELE A1, use este roteiro, grave-se e "
            "compare com os modelos."),
        TXT("**Prova 3, Escrita (25 min, 2 tarefas):**\n\n"
            "- **Tarefa 1**: preencher um formulário com dados pessoais, em respostas curtas (**15 a 25 palavras**). "
            "Confira nome, sobrenomes, nacionalidade, data de nascimento, endereço e e-mail.\n"
            "- **Tarefa 2**: um texto curto em forma de carta, postal ou e-mail (**30 a 40 palavras**). Confira a "
            "saudação com dois-pontos (Querida Bruna:), uma pergunta, os pontos pedidos e a despedida (Besos, Un "
            "abrazo).\n\n"
            "Modelo da Tarefa 2 (38 palavras): Querida Bruna: ¿Qué tal? Estoy muy bien en Madrid. Vivo con Lucía en "
            "un piso pequeño en Lavapiés. Trabajo en una oficina de arquitectos y me gusta mucho. Los domingos paseo "
            "por el Retiro. ¿Cuándo vienes? Besos, Júlia."),
        TXT("**Prova 4, Fala (10 min, mais 10 de preparação, 3 tarefas):**\n\n"
            "- **Tarefa 1** (1 a 2 min): apresentar-se: nome, idade, nacionalidade, onde mora, idiomas, profissão.\n"
            "- **Tarefa 2** (2 a 3 min): falar de você e do seu entorno: rotina, família, casa, tempo livre.\n"
            "- **Tarefa 3** (3 a 4 min): conversar com o examinador sobre as tarefas anteriores e **fazer duas "
            "perguntas** a ele.\n\n"
            "Grave cada tarefa no celular com o cronômetro ligado. Depois, ouça e marque: falei no tempo? Usei ser e "
            "estar certo? Caí em algum falso amigo?"),
        WARN("Na autoavaliação, procure os erros da trilha: ✗ Estoy con hambre → ✓ Tengo hambre; ✗ Me gusta los "
             "conciertos → ✓ Me gustan los conciertos; ✗ Querida Bruna, → ✓ Querida Bruna:"),
    ], minutes=1),
    G("g4", "Ponte para o A2", [
        TXT("No Nível A2, o espanhol sai do presente:\n\n"
            "- **pretérito perfecto** (hoy he comido) e **pretérito indefinido** (ayer comí), para contar o que "
            "aconteceu;\n"
            "- **pretérito imperfecto** (de niño comía), para descrever o passado;\n"
            "- **estar + gerundio** (estoy comiendo), para o que está acontecendo agora;\n"
            "- **imperativo** (come, coma), para dar instruções e conselhos;\n"
            "- **comparativos** (más alto que, tan grande como).\n\n"
            "A trilha Falsos Amigos continua a partir do item 31, com reservas como *exquisito* (delicioso) e *el "
            "rato* (o momento)."),
    ], minutes=1),
]

exercises = [
    MC("e1", "reading", "Fixação do guia.", "Quantas palavras pede a Tarefa 2 da prova escrita do DELE A1?",
       ["De 30 a 40", "De 15 a 25", "De 100 a 120"], 0,
       "A Tarefa 2 é um texto curto em forma de carta: 30 a 40 palavras. A Tarefa 1, o formulário, pede 15 a 25.",
       use=PRACTICE),
    MC("e2", "reading", "Fixação do guia.", "No Exame de Progressão, o que vale uma questão em branco?",
       ["Vale como erro", "Não entra na conta", "Vale meio ponto"], 0,
       "Em branco é erro, e errar não tira pontos: nunca deixe questão sem resposta.", use=PRACTICE),
    MC("e3", "reading", "Fixação do guia.", "Qual tempo verbal do A2 serve para contar o que você fez ontem?",
       ["O pretérito indefinido (ayer comí)", "O presente (como)", "Ir a + infinitivo (voy a comer)"], 0,
       "Ayer comí: o pretérito indefinido conta uma ação terminada no passado.", use=PRACTICE),
]

LESSON = LESSON(
    "basico-t10-l1", "basico-t10", "Parabéns e estratégia de prova",
    "Os marcos do seu A1, a estratégia para o Exame e os Simulados, o roteiro de autoavaliação da escrita e da fala "
    "e a ponte para o A2.",
    ["Ver o que você conquistou no A1", "Preparar-se para o Exame de Progressão e os Simulados",
     "Autoavaliar a escrita e a fala no formato do DELE A1", "Saber o que vem no A2"],
    3, 20, [], grammar, [], [], exercises)
