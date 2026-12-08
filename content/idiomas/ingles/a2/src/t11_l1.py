"""T11 — Reta Final A2 (orientação). Os marcos são CALCULADOS das lições de estudo (T1–T10) e do registro do A1;
o validador confere se os números do texto batem com o pacote."""
import importlib, json, os
from alpha import *

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = [f"t{t}_l{l}" for t, n in [(1, 5), (2, 6), (3, 6), (4, 5), (5, 5), (6, 5), (7, 6), (8, 6), (9, 5), (10, 4)] for l in range(1, n + 1)]
_lessons = [importlib.import_module(m).LESSON for m in STUDY]
A1_TOTAL = len(json.load(open(os.path.join(HERE, "..", "..", "a1", "content", "en", "_producao", "registro-a1.json"), encoding="utf-8")))

M = {
    "lessons": len(_lessons),
    "vocab": sum(len(l["vocabulary"]) for l in _lessons),
    "pv": sum(1 for l in _lessons for v in l["vocabulary"] if v["pos"] == "phrasal verb"),
    "grammar": sum(len(l["grammar"]) for l in _lessons),
    "dialogues": sum(len(l["situations"]) for l in _lessons),
    "sentences": sum(len(l["sentences"]) for l in _lessons),
}
M["total"] = A1_TOTAL + M["vocab"]

LESSON = orientation(
    "pre-intermediario-t11-l1", "pre-intermediario-t11",
    "Parabéns e estratégia para o A2 Key",
    "Guia de 5 minutos: os seus marcos no A2, a estratégia do Exame e dos Simulados, o roteiro de escrita e fala e a ponte para o B1.",
    [
        "Ver tudo o que você conquistou no Nível Pré-Intermediário",
        "Usar a estratégia certa em cada parte do Exame e dos Simulados",
        "Treinar Writing e Speaking com o roteiro de autoavaliação",
        "Saber o que vem no B1",
    ],
    5, 20,
    [
        G("g-marcos", "Seus marcos no A2", 1, [
            T(f"**Parabéns!** Você chegou ao fim das lições do Nível Pré-Intermediário. Os números são das suas lições:\n\n"
              f"- **{M['lessons']} lições de estudo** em 10 Tópicos;\n"
              f"- **{M['vocab']} palavras e expressões novas** (somadas às {A1_TOTAL} do A1, são **{M['total']}**);\n"
              f"- **{M['pv']} phrasal verbs** (itens 21 a 45 da trilha);\n"
              f"- **{M['grammar']} pontos de gramática**;\n"
              f"- **{M['dialogues']} diálogos** e **{M['sentences']} frases de exemplo**, todos com áudio."),
            TB(["Tópico", "O que você consegue fazer agora"], [
                ["T1–T2", "Contar como foram as férias e histórias do passado, com verbos regulares e irregulares"],
                ["T3", "Falar de planos, compromissos e previsões (going to, will, might)"],
                ["T4–T5", "Comparar opções e falar de quantidades, lugares e uma mudança de casa"],
                ["T6", "Falar de experiências com o present perfect (ever, never, just, already, yet, for, since)"],
                ["T7", "Entender regras e dar conselhos (have to, must, should, could) e falar de saúde"],
                ["T8", "Descrever pessoas e sentimentos, e dizer do que gosta de fazer"],
                ["T9", "Convidar, pedir desculpas, viajar de avião, ficar num hotel e falar ao telefone"],
                ["T10", "Contar o seu ano e fazer planos com o 1º condicional (If it rains, I'll stay home)"],
            ]),
        ]),
        G("g-estrategia", "Estratégia para o Exame e os Simulados", 1, [
            T("**Exame de Progressão:** 55 questões em 60 minutos (Vocabulary, Grammar & Reading e Listening). Aprovação com 60 de 100 "
              "e o mínimo de cada parte. Ele conclui o Nível.\n\n"
              "**2 Simulados no formato do A2 Key:** Reading com 5 partes (30 questões, 40 min) e Listening com 5 partes "
              "(25 questões, 30 min). São não oficiais e sem vínculo com a Cambridge."),
            T("**Na hora da prova:**\n\n"
              "1. **Leia a pergunta antes do áudio** e olhe as figuras da Parte 1: você sabe o que procurar.\n"
              "2. **Cada áudio toca duas vezes.** Na primeira, escolha. Na segunda, confirme.\n"
              "3. **Cuidado com a pegadinha:** o áudio costuma citar as três alternativas. A certa é a que responde à pergunta.\n"
              "4. **Nada em branco:** questão em branco vale erro. Na dúvida, escolha a mais provável e siga.\n"
              "5. **Controle o tempo:** no Reading, são cerca de 8 minutos por parte. Se travar numa questão, pule e volte no fim."),
            TIP("Na **Reading Parte 5**, a lacuna pede uma palavra gramatical (*for, to, a, the, than, have, will, on, how*). "
                "Leia a frase inteira antes de escrever."),
        ]),
        G("g-escrita-fala", "Roteiro de autoavaliação: Writing e Speaking", 2, [
            T("O A2 Key oficial também tem **Writing** e **Speaking**. O app não corrige texto livre nem fala, então treine assim, "
              "com cronômetro, usando este roteiro de autoavaliação e o checklist abaixo."),
            T("**Writing, Parte 6 (e-mail, 25 palavras ou mais).** Exemplo de tarefa: *Escreva para a Emma. Convide para o cinema, "
              "diga o dia e a hora e onde vocês se encontram.* Modelo:\n\n"
              "*Hi Emma! Why don't we go to the movies on Saturday? The movie starts at seven, so let's meet at the café on Clark "
              "Street at six thirty. See you there! Bia*"),
            T("**Writing, Parte 7 (história, 35 palavras ou mais, a partir de 3 cenas).** Cenas: 1) o Sam espera o ônibus na neve; "
              "2) o ônibus não vem e ele vai a pé; 3) ele chega atrasado ao hotel, mas o chefe também se atrasou. Modelo:\n\n"
              "*Last Monday, Sam waited for the bus in the snow for twenty minutes. The bus didn't come, so he walked to the "
              "hotel. He was late and very cold, but his boss was late, too, because of the snow!*"),
            T("**Speaking, Parte 1 (perguntas pessoais).** Responda em voz alta, com 2 ou 3 frases cada: *Where do you live? "
              "What do you do in your free time? What did you do last weekend? What are you going to do next summer?*\n\n"
              "**Speaking, Parte 2 (conversa a partir de figuras).** Escolha duas atividades (por exemplo, acampar e ir ao cinema) e "
              "fale por 1 minuto: qual você prefere, por quê, quando fez pela última vez. Grave no celular e ouça depois."),
            T("**Checklist (marque cada item):**\n\n"
              "- ☐ Respondi a **todas as partes** da tarefa (no e-mail, os 3 pontos pedidos).\n"
              "- ☐ Passei do **número mínimo de palavras** (25 e 35).\n"
              "- ☐ Usei o **tempo certo**: passado para o que aconteceu, *going to* e *will* para o futuro.\n"
              "- ☐ Liguei as ideias com *and, but, so, because, then*.\n"
              "- ☐ Na fala, respondi com **frases completas** e sem pausas longas.\n"
              "- ☐ Revisei: *-s* da 3ª pessoa, *did* + verbo na forma base, *a/an* e pontuação."),
        ]),
        G("g-ponte-b1", "A ponte para o B1", 1, [
            T("Depois do Exame e dos Simulados, o próximo passo é o **B1 (Intermediário)**. Lá chegam o *used to*, o *past perfect*, "
              "a voz passiva, o *would* condicional (*If I had…, I would…*), o discurso indireto e as orações com *who* e *which*.\n\n"
              "A trilha **Phrasal Verbs** continua do **item 46**: *get together* e *go on* (as 2 reservas do A2) abrem o trecho B1."),
            WARN("**Não pare o Anki.** Os cartões do A1 e do A2 continuam na revisão. É a revisão diária que segura as "
                 f"{M['total']} palavras enquanto você começa o B1."),
        ]),
    ],
    [
        MC("e1", "vocabulary", "Na Listening dos Simulados, o que fazer antes de dar o play?",
           "Escolha a opção recomendada.",
           ["Ler a pergunta e olhar as alternativas ou figuras", "Fechar os olhos e esperar o áudio",
            "Escrever a resposta antes de ouvir"], 0,
           "Quem lê a pergunta antes sabe **o que procurar** no áudio, e a segunda escuta serve para confirmar.", use=P),
        MC("e2", "vocabulary", "Você não sabe a resposta de uma questão. O que fazer?",
           "Escolha a opção recomendada.",
           ["Marcar a mais provável e seguir", "Deixar em branco", "Parar a prova e voltar ao Tópico"], 0,
           "Questão em branco **vale erro**. Escolha a alternativa mais provável e não perca tempo.", use=P),
        MC("e3", "vocabulary", "Como treinar a Writing e a Speaking do A2 Key no Método Alpha?",
           "Escolha a opção certa.",
           ["Com o roteiro de autoavaliação e o checklist desta lição", "O app corrige a redação automaticamente",
            "Elas valem nota nos Simulados"], 0,
           "O app corrige **leitura e escuta**. Escrita livre e fala ficam no **roteiro de autoavaliação**, fora da nota.", use=P),
        MC("e4", "vocabulary", "De qual item continua a trilha Phrasal Verbs no B1?",
           "Escolha a opção certa.",
           ["Do item 46", "Do item 21", "Do item 1"], 0,
           "O A2 fechou os itens **21 a 45**. O B1 começa no **46**, com as duas reservas: *get together* e *go on*.", use=P),
    ],
)
