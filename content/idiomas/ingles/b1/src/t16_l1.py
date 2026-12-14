"""T16 — Reta Final B1 (orientação). Os marcos são CALCULADOS das lições de estudo (T1–T15) e dos registros do A1 e do A2;
o validador confere se os números do texto batem com o pacote."""
import importlib, json, os
from alpha import *

HERE = os.path.dirname(os.path.abspath(__file__))
STUDY = [f"t{t}_l{l}" for t in range(1, 16) for l in range(1, 7)]
_lessons = [importlib.import_module(m).LESSON for m in STUDY]
_reg = lambda lvl: len(json.load(open(os.path.join(HERE, "..", "..", lvl, "content", "en", "_producao", f"registro-{lvl}.json"), encoding="utf-8")))
BEFORE = _reg("a1") + _reg("a2")

M = {
    "lessons": len(_lessons),
    "vocab": sum(len(l["vocabulary"]) for l in _lessons),
    "pv": sum(1 for l in _lessons for v in l["vocabulary"] if v["pos"] == "phrasal verb"),
    "grammar": sum(len(l["grammar"]) for l in _lessons),
    "dialogues": sum(len(l["situations"]) for l in _lessons),
    "sentences": sum(len(l["sentences"]) for l in _lessons),
}
M["total"] = BEFORE + M["vocab"]

LESSON = orientation(
    "intermediario-t16-l1", "intermediario-t16",
    "Parabéns e estratégia para o B1 Preliminary",
    "Guia de 5 minutos: os seus marcos no B1, a estratégia do Exame e dos Simulados, o roteiro de Writing e Speaking e a ponte para o B2.",
    [
        "Ver tudo o que você conquistou no Nível Intermediário",
        "Usar a estratégia certa em cada parte do Exame e dos Simulados",
        "Treinar Writing e Speaking com o roteiro de autoavaliação",
        "Saber o que vem no B2",
    ],
    5, 20,
    [
        G("g-marcos", "Seus marcos no B1", 1, [
            T(f"**Parabéns!** Você chegou ao fim das lições do Nível Intermediário. Os números são das suas lições:\n\n"
              f"- **{M['lessons']} lições de estudo** em 15 Tópicos;\n"
              f"- **{M['vocab']} palavras e expressões novas** (somadas às {BEFORE} do A1 e do A2, são **{M['total']}**);\n"
              f"- **{M['pv']} phrasal verbs** (itens 46 a 90 da trilha);\n"
              f"- **{M['grammar']} pontos de gramática**;\n"
              f"- **{M['dialogues']} diálogos** e **{M['sentences']} frases de exemplo**, todos com áudio."),
            TB(["Tópico", "O que você consegue fazer agora"], [
                ["T1–T2", "Falar de hábitos antigos (used to) e contar histórias com o past perfect e os tempos narrativos"],
                ["T3", "Fazer uma entrevista de emprego, escrever um e-mail formal e fazer perguntas indiretas"],
                ["T4", "Descrever pessoas, coisas e lugares com who, which, that, where, whose e when"],
                ["T5", "Explicar como as coisas funcionam com a voz passiva"],
                ["T6", "Imaginar situações com o 2º condicional e fazer pedidos educados com would"],
                ["T7", "Contar o que outra pessoa disse, perguntou ou pediu (discurso indireto)"],
                ["T8", "Deduzir com must e can't, dar conselhos e falar de saúde física e mental"],
                ["T9", "Reclamar de um produto ou serviço e usar question tags e have something done"],
                ["T10", "Escrever e discutir resenhas de filmes, livros e músicas"],
                ["T11", "Falar de tecnologia e vida digital com verbo + to ou -ing e formação de palavras"],
                ["T12", "Falar do futuro e do meio ambiente com os futuros e a passiva com will"],
                ["T13", "Planejar uma viagem, resolver problemas e escrever um diário de viagem"],
                ["T14", "Dar opinião, concordar e discordar com educação e debater com although e however"],
                ["T15", "Juntar todos os tempos do B1 e escrever e-mails e artigos de cerca de 100 palavras"],
            ]),
        ]),
        G("g-estrategia", "Estratégia para o Exame e os Simulados", 1, [
            T("**Exame de Progressão:** 55 questões em 60 minutos (Vocabulary, Grammar & Reading e Listening). Aprovação com 60 de 100 "
              "e o mínimo de cada parte. Ele conclui o Nível.\n\n"
              "**2 Simulados no formato do B1 Preliminary:** Reading com 6 partes (32 questões, 45 min) e Listening com 4 partes "
              "(25 questões, 30 min). Aprovação com 70 de 100. São não oficiais e sem vínculo com a Cambridge."),
            T("**Na hora da prova:**\n\n"
              "1. **Reading Partes 2 e 4:** as 8 alternativas são as mesmas para todas as questões. Elimine as que você já usou.\n"
              "2. **Reading Parte 5:** a lacuna testa vocabulário. Leia a frase inteira e confira a preposição que vem depois (*interested in, depend on*).\n"
              "3. **Reading Parte 6:** a lacuna pede uma palavra gramatical (*which, been, than, if, to, the*). Escreva uma palavra só.\n"
              "4. **Listening:** leia a pergunta antes do áudio. Cada áudio toca duas vezes: na primeira, escolha; na segunda, confirme.\n"
              "5. **Pegadinha:** o áudio costuma citar as três alternativas, e alguém muda de ideia (*Actually, let's…*). A certa é a decisão final.\n"
              "6. **Nada em branco** e **controle o tempo:** cerca de 7 minutos por parte no Reading. Se travar, pule e volte no fim."),
            TIP("Na **Listening Parte 3**, você escreve a palavra que falta numa anotação. Cuidado com a grafia: o nome é soletrado no áudio "
                "quando for difícil, e números e datas costumam aparecer."),
        ]),
        G("g-escrita-fala", "Roteiro de autoavaliação: Writing e Speaking", 2, [
            T("O B1 Preliminary oficial também tem **Writing** e **Speaking**. O app não corrige texto livre nem fala, então treine assim, "
              "com cronômetro, usando este roteiro de autoavaliação e o checklist abaixo. Os modelos completos estão no T13-l6 (história) e no T15-l3 (e-mail e artigo)."),
            T("**Writing, Parte 1 (e-mail, cerca de 100 palavras).** Você responde a um e-mail com 3 ou 4 pontos marcados. Exemplo de tarefa: "
              "*A Linda escreveu: \"Want to come to my book club next month? Tell me which day is best for you and what kind of books you like. "
              "Can you bring something to eat?\"* Responda os 3 pontos, com cumprimento, conectores e despedida."),
            T("**Writing, Parte 2 (artigo ou história, cerca de 100 palavras).** No artigo, dê a sua opinião, mostre o outro lado e feche com "
              "*In conclusion* ou *All in all*. Na história, comece com a frase dada e use o *past perfect* pelo menos uma vez. "
              "Tema para treinar: *Is it better to live in a big city or in a small town?*"),
            T("**Speaking, Parte 1 (perguntas pessoais, 2 a 3 minutos).** Responda em voz alta, com 2 ou 3 frases cada: *How long have you studied English? "
              "What did you use to do when you were a child? What would you do if you had a year off?*\n\n"
              "**Speaking, Parte 2 (descrever uma foto, cerca de 1 minuto).** Escolha uma foto do seu celular e descreva: visão geral, *in the foreground, "
              "in the background*, ações no *present continuous* e dedução (*They seem…, It looks like…*). Grave e ouça depois.\n\n"
              "**Speaking, Parte 3 (tarefa em dupla, 2 a 3 minutos).** Com alguém ou sozinho em voz alta: discuta opções para um presente de despedida "
              "e cheguem a uma decisão (*What do you think? I'd rather… Let's decide together.*).\n\n"
              "**Speaking, Parte 4 (discussão, 3 minutos).** Responda e justifique: *Do you prefer celebrating with a big group or with a few friends? Why?* "
              "Use *Well, let me think* para ganhar tempo, sem silêncio. O T15-l4 treinou a descrição de foto (Parte 2) e a discussão (Parte 4)."),
            T("**Checklist (marque cada item):**\n\n"
              "- ☐ Respondi a **todos os pontos** da tarefa (no e-mail, os 3 ou 4 pontos).\n"
              "- ☐ Escrevi **cerca de 100 palavras** (entre 90 e 110), com parágrafos.\n"
              "- ☐ Usei pelo menos **dois tempos do B1** (*present perfect, past perfect, used to, 2º condicional*).\n"
              "- ☐ Liguei as ideias com *although, however, besides, in addition, as a result*.\n"
              "- ☐ Na fala, **respondi ao parceiro** e pedi a opinião dele, sem pausas longas.\n"
              "- ☐ Revisei as armadilhas do T15-l5: *for/since, want you to, told me, where the station is, looking forward to + -ing*."),
        ]),
        G("g-ponte-b2", "A ponte para o B2", 1, [
            T("Depois do Exame e dos Simulados, o próximo passo é o **B2 (Intermediário Superior)**. Lá chegam o 3º condicional (*If I had known…*), "
              "*in spite of* e *despite*, as relativas com vírgula (*my brother, who lives in Rio,…*), *be/get used to* e a passiva mais avançada.\n\n"
              "A trilha **Phrasal Verbs** continua do **item 91**: *carry on* e *log out* (as 2 reservas do B1) abrem o trecho B2."),
            WARN("**Não pare o Anki.** Os cartões do A1, do A2 e do B1 continuam na revisão. É a revisão diária que segura as "
                 f"{M['total']} palavras enquanto você começa o B2."),
        ]),
    ],
    [
        MC("e1", "vocabulary", "Nas Partes 2 e 4 do Reading dos Simulados, como usar as 8 alternativas?",
           "Escolha a opção recomendada.",
           ["Eliminar as que já usei, porque cada uma vale para uma questão só", "Usar a mesma alternativa em todas as questões",
            "Escolher sempre a primeira"], 0,
           "As 8 alternativas servem às 5 questões, e cada resposta é **diferente**. Eliminar as já usadas ajuda nas últimas.", use=P),
        MC("e2", "vocabulary", "No áudio, alguém diz \"Let's meet at six… Actually, let's make it seven.\" Qual é a resposta?",
           "Escolha a opção recomendada.",
           ["Sete, a decisão final", "Seis, a primeira hora citada", "As duas"], 0,
           "O áudio cita as alternativas e alguém **muda de ideia**. A resposta é a decisão final.", use=P),
        MC("e3", "vocabulary", "Como treinar a Writing e a Speaking do B1 Preliminary no Método Alpha?",
           "Escolha a opção certa.",
           ["Com o roteiro de autoavaliação e o checklist desta lição", "O app corrige a redação automaticamente",
            "Elas valem nota nos Simulados"], 0,
           "O app corrige **leitura e escuta**. Escrita livre e fala ficam no **roteiro de autoavaliação**, fora da nota.", use=P),
        MC("e4", "vocabulary", "De qual item continua a trilha Phrasal Verbs no B2?",
           "Escolha a opção certa.",
           ["Do item 91", "Do item 46", "Do item 1"], 0,
           "O B1 fechou os itens **46 a 90**. O B2 começa no **91**, com as duas reservas: *carry on* e *log out*.", use=P),
    ],
)
