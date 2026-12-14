from alpha import *

TOPIC = "intermediario-t3"
LEX = ["whether"]

SENTENCES = [
    S("t3l3-s1", "Could you tell me where the elevator is?", "Você poderia me dizer onde fica o elevador?", highlight=["where the elevator is"]),
    S("t3l3-s2", "Do you know if there's a pharmacy nearby?", "Você sabe se tem uma farmácia aqui perto?", highlight=["if there's"]),
    S("t3l3-s3", "Can you tell me how much a double room costs?", "Você pode me dizer quanto custa um quarto de casal?", highlight=["how much a double room costs"]),
    S("t3l3-s4", "Do you know what time the museum opens?", "Você sabe a que horas o museu abre?", highlight=["what time the museum opens"]),
    S("t3l3-s5", "I wonder if the rooms have a view of the lake.", "Será que os quartos têm vista para o lago?", highlight=["I wonder if"]),
    S("t3l3-s6", "Could you tell me when breakfast is?", "Você poderia me dizer qual é o horário do café da manhã?"),
    S("t3l3-s7", "Does the price include breakfast?", "O preço inclui o café da manhã?"),
    S("t3l3-s8", "Are there any rooms available in June?", "Tem algum quarto disponível em junho?"),
    S("t3l3-s9", "The entrance is on the corner.", "A entrada fica na esquina."),
    S("t3l3-s10", "Excuse me, I need some information about the city tours.", "Com licença, eu preciso de umas informações sobre os passeios pela cidade."),
    S("t3l3-s11", "Can I pay in cash?", "Posso pagar em dinheiro?"),
    S("t3l3-s12", "Could I have a receipt, please?", "Você poderia me dar um recibo, por favor?"),
    S("t3l3-s13", "Do you have a discount for students?", "Vocês têm desconto para estudantes?"),
    S("t3l3-s14", "Some questions can be a little rude in English.", "Algumas perguntas podem soar um pouco grosseiras em inglês."),
    S("t3l3-s15", "Can you give me directions to the train station?", "Você pode me explicar como chegar à estação de trem?"),
    S("t3l3-s16", "Do you know where Rafa is?", "Você sabe onde o Rafa está?", highlight=["where Rafa is"]),
]

SITUATIONS = [
    SIT("t3l3-d1", "Perdido no centro",
        "Quarta-feira, 8 de março, 9h30. A segunda entrevista do Rafa é às dez, e ele liga para o Sam, que está no hotel, no centro.",
        [
            L("t3l3-d1-1", "rafa", "Sam, are you at the hotel? I need help.", "Sam, você está no hotel? Eu preciso de ajuda."),
            L("t3l3-d1-2", "sam", "Yes. What's wrong?", "Estou. O que houve?"),
            L("t3l3-d1-3", "rafa", "My interview is at ten, and I'm lost downtown. Do you know where the Lincoln Building is?",
              "A minha entrevista é às dez, e eu estou perdido no centro. Você sabe onde fica o Lincoln Building?"),
            L("t3l3-d1-4", "sam", "Sure. It's on Clark Street, two blocks from the hotel.", "Claro. Fica na Clark Street, a duas quadras do hotel."),
            L("t3l3-d1-5", "rafa", "Can you give me directions? The map on my phone isn't working.", "Você pode me explicar como chegar? O mapa do meu celular não está funcionando."),
            L("t3l3-d1-6", "sam", "Walk to the river and turn left. The entrance is on the corner.", "Vá até o rio e vire à esquerda. A entrada fica na esquina."),
            L("t3l3-d1-7", "rafa", "Thanks! Do you know if there's a café nearby? I need coffee!", "Valeu! Você sabe se tem um café aqui perto? Eu preciso de café!"),
            L("t3l3-d1-8", "sam", "There's one next to the entrance. But hurry! It's nine thirty.", "Tem um do lado da entrada. Mas corre! São nove e meia."),
            L("t3l3-d1-9", "rafa", "I know! Wish me luck!", "Eu sei! Me deseja sorte!"),
            L("t3l3-d1-10", "sam", "Good luck! You can do it!", "Boa sorte! Você consegue!"),
        ], 3),
    SIT("t3l3-d2", "Um quarto para junho",
        "Quinta-feira, 9 de março. A Linda vai ao hotel do Sam pedir informações: o filho dela vem visitá-la em junho com a família.",
        [
            L("t3l3-d2-1", "sam", "Linda! What a nice surprise! How can I help you?", "Linda! Que surpresa boa! Como posso te ajudar?"),
            L("t3l3-d2-2", "linda", "Hello, dear. My son and his family are visiting in June. Could you tell me if you have any rooms available?",
              "Olá, querido. O meu filho e a família dele vêm me visitar em junho. Você poderia me dizer se vocês têm quartos disponíveis?"),
            L("t3l3-d2-3", "sam", "Let me check. What dates?", "Deixa eu ver. Quais datas?"),
            L("t3l3-d2-4", "linda", "From June 16 to June 19.", "De 16 a 19 de junho.", tts="From June sixteenth to June nineteenth."),
            L("t3l3-d2-5", "sam", "Yes, we have a big room for four people.", "Sim, temos um quarto grande para quatro pessoas."),
            L("t3l3-d2-6", "linda", "Wonderful. Do you know how much it costs?", "Que ótimo. Você sabe quanto custa?"),
            L("t3l3-d2-7", "sam", "It's 189 dollars a night.", "São 189 dólares por noite.", tts="It's one hundred eighty-nine dollars a night."),
            L("t3l3-d2-8", "linda", "And could you tell me whether the price includes breakfast?", "E você poderia me dizer se o preço inclui o café da manhã?"),
            L("t3l3-d2-9", "sam", "Yes, it does. Breakfast is from six to ten in the lobby.", "Inclui, sim. O café da manhã é das seis às dez, no saguão."),
            L("t3l3-d2-10", "linda", "Perfect. Do you know if the kids can use the pool?", "Perfeito. Você sabe se as crianças podem usar a piscina?"),
            L("t3l3-d2-11", "sam", "Of course they can. The pool is on the fifth floor.", "Claro que podem. A piscina fica no quinto andar."),
            L("t3l3-d2-12", "linda", "Thank you, Sam. You're so polite with your guests!", "Obrigada, Sam. Você é tão educado com os seus hóspedes!"),
        ], 3),
]

VOCAB = [
    V("v3-wonder", "wonder", "perguntar-se, imaginar (\"será que…?\")", "verbo", "ˈwʌndɚ", "t3l3-s5",
      note="*I wonder if…* = Será que…? Pronúncia: \"UÂN-der\", igual a *wander* não é (esse é \"vaguear\")."),
    V("v3-information", "information", "informação, informações", "substantivo", "ˌɪnfɚˈmeɪʃən", "t3l3-s10",
      note="Incontável: *some information*, *a piece of information*. ✗ *informations*."),
    V("v3-available", "available", "disponível", "adjetivo", "əˈveɪləbəl", "t3l3-s8"),
    V("v3-include", "include", "incluir", "verbo", "ɪnˈkluːd", "t3l3-s7"),
    V("v3-nearby", "nearby", "por perto, aqui perto", "advérbio", "ˌnɪrˈbaɪ", "t3l3-s2", note="Vem depois do substantivo: *a pharmacy nearby*."),
    V("v3-entrance", "entrance", "entrada", "substantivo", "ˈentrəns", "t3l3-s9", note="O contrário é *exit* (A2)."),
    V("v3-directions", "directions", "instruções de como chegar", "substantivo", "dəˈrekʃənz", "t3l3-s15",
      note="*Give someone directions* = explicar o caminho. *Ask for directions* = pedir informação de caminho."),
    V("v3-cash", "cash", "dinheiro (em espécie)", "substantivo", "kæʃ", "t3l3-s11", note="*Pay in cash* × *pay by card*."),
    V("v3-receipt", "receipt", "recibo, nota fiscal", "substantivo", "rɪˈsiːt", "t3l3-s12", note="O **p** é mudo: \"ri-SSÍT\"."),
    V("v3-discount", "discount", "desconto", "substantivo", "ˈdɪskaʊnt", "t3l3-s13"),
    V("v3-rude", "rude", "grosseiro, mal-educado", "adjetivo", "ruːd", "t3l3-s14", note="O contrário é *polite* (A2)."),
]

GRAMMAR = [
    G("g-indiretas-wh", "Perguntas indiretas com where, what, how much…", 7, [
        T("Para perguntar algo a um desconhecido com educação, comece com **Could you tell me…?**, **Can you tell me…?** ou **Do you know…?**. "
          "Depois disso, a pergunta volta para a **ordem de frase afirmativa**: sujeito + verbo."),
        TB(["Pergunta direta", "Pergunta indireta (ordem direta)"],
           [["Where is the elevator?", "Could you tell me where the elevator is?"],
            ["How much does a double room cost?", "Can you tell me how much a double room costs?"],
            ["What time does the museum open?", "Do you know what time the museum opens?"],
            ["Where is Rafa?", "Do you know where Rafa is?"]]),
        T("Repare: **do/does/did somem** e o verbo volta a ter a forma normal (*opens*, *costs*)."),
        EX("t3l3-s1"), EX("t3l3-s3"), EX("t3l3-s4"), EX("t3l3-s16"),
        WARN("✗ *Can you tell me where is the station?* → ✓ *Can you tell me where the station is?*\n\n✗ *Do you know what time does the museum open?* → ✓ *Do you know what time the museum opens?*"),
    ], practice=["e1", "e2", "e3", "e4"]),
    G("g-indiretas-if", "Perguntas de sim ou não: if / whether", 6, [
        T("Quando a pergunta direta é de **sim ou não**, a pergunta indireta usa **if** ou **whether** (\"se\"), também na ordem direta:\n\n"
          "- *Is there a pharmacy nearby?* → *Do you know **if** there's a pharmacy nearby?*\n"
          "- *Does the price include breakfast?* → *Could you tell me **whether** the price includes breakfast?*\n\n"
          "*Whether* é um pouco mais formal. **I wonder if…** é o nosso \"Será que…?\": *I wonder if the rooms have a view of the lake.*"),
        EX("t3l3-s2"), EX("t3l3-s5"), EX("t3l3-s7"),
        WARN("✗ *Do you know is there a pharmacy nearby?* → ✓ *Do you know if there's a pharmacy nearby?*"),
        CULT("Nos EUA e no Reino Unido, perguntas diretas a desconhecidos (*Where's the station?*) podem soar secas ou até grosseiras (*rude*). Em hotéis, lojas e no telefone, comece com *Excuse me, could you tell me…?* ou *Do you know…?*. No Speaking do B1 Preliminary, isso também mostra que você domina o registro educado."),
    ], practice=["e5", "e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a pergunta indireta.", "Could you tell me where ___?", ["the elevator is", "is the elevator", "does the elevator"], 0,
       "Depois de *Could you tell me*, ordem direta: sujeito + verbo."),
    MC("e2", "grammar", "Complete a pergunta indireta.", "Do you know what time ___?", ["the museum opens", "does the museum open", "opens the museum"], 0,
       "Sem *does*, e o verbo volta com -s: *the museum opens*."),
    MC("e3", "grammar", "Qual frase está correta?", "Escolha a opção certa.",
       ["Can you tell me how much this room costs?", "Can you tell me how much does this room cost?", "Can you tell me how much costs this room?"], 0,
       "Ordem direta: *how much this room costs*."),
    FB("e4", "grammar", "Complete: \"Você sabe onde o Rafa está?\"", "Do you know where Rafa [[1]]?", [["is"]], "Ordem direta: *where Rafa is*."),
    MC("e5", "grammar", "Complete a pergunta indireta.", "Do you know ___ there's a pharmacy nearby?", ["if", "is", "what"], 0,
       "Pergunta de sim ou não: *if* (ou *whether*)."),
    MC("e6", "grammar", "Como fica \"Does the price include breakfast?\" como pergunta indireta?", "Could you tell me…",
       ["…whether the price includes breakfast?", "…does the price include breakfast?", "…whether does the price include breakfast?"], 0,
       "*Whether* + ordem direta; *does* some e o verbo ganha -s."),
    MC("e7", "vocabulary", "O que significa *receipt*?", "Could I have a receipt, please?", ["recibo", "receita", "recepção"], 0,
       "*Receipt* = recibo (o **p** é mudo). Receita culinária é *recipe* (A2)."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "Are there any rooms ___ in June?", ["available", "nearby", "rude"], 0,
       "*Available* = disponível."),
    ORD("e9", "Monte a pergunta: \"Você sabe se tem uma farmácia aqui perto?\"", sentence="t3l3-s2", distractors=["is"]),
    LS("e10", "Qual frase você ouviu?", "t3l3-s6", "choose_text",
       ["Could you tell me when breakfast is?", "Could you tell me when is breakfast?", "Could you tell me where breakfast is?"], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t3l3-s15", "choose_translation",
       ["Você pode me explicar como chegar à estação de trem?", "Você pode me levar até a estação de trem?", "Você sabe a que horas sai o trem?"], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t3l3-s11", "dictation", accept=["Can I pay in cash?"], use=P),
]

LESSON = lesson(
    "intermediario-t3-l3", TOPIC, "Perguntas indiretas",
    "Perguntar com educação (Could you tell me…?, Do you know…?, I wonder if…) mantendo a ordem direta, e o vocabulário de informações e serviços.",
    ["Fazer perguntas indiretas com where, what, how much e when", "Usar if e whether em perguntas de sim ou não",
     "Pedir informações num hotel, numa loja ou na rua", "Evitar perguntas diretas que soam grosseiras"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
