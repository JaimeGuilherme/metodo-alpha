from alpha import *

TOPIC = "intermediario-t1"
LEX = ["hasn't"]

SENTENCES = [
    S("t1l2-s1", "I've been studying English for three years.", "Eu estudo inglês há três anos.",
      literal="Eu tenho estado estudando inglês por três anos.", highlight=["'ve been studying"],
      note="Em português, usamos o **presente** (*estudo há três anos*). Em inglês, o que começou no passado e continua até agora pede o *present perfect continuous*."),
    S("t1l2-s2", "How long have you been working here?", "Há quanto tempo você trabalha aqui?", highlight=["How long", "been working"]),
    S("t1l2-s3", "I've been working here since 2026.", "Eu trabalho aqui desde 2026.", tts="I've been working here since twenty twenty-six.",
      highlight=["since"]),
    S("t1l2-s4", "Emma has been training for the triathlon since January.", "A Emma está treinando para o triatlo desde janeiro.",
      highlight=["has been training"]),
    S("t1l2-s5", "It's been snowing all morning.", "Está nevando a manhã inteira.", highlight=["'s been snowing"],
      note="*It's been* = *It has been*. O contexto mostra que o *'s* é *has*."),
    S("t1l2-s6", "Rafa hasn't been sleeping well lately.", "O Rafa não anda dormindo bem ultimamente.", highlight=["hasn't been sleeping"]),
    S("t1l2-s7", "I'm exhausted. I've been running in the snow.", "Estou exausta. Eu estava correndo na neve.",
      note="Atividade que acabou de terminar e deixou um resultado visível (o cansaço): *present perfect continuous*."),
    S("t1l2-s8", "Bia has a big deadline on Friday.", "A Bia tem um prazo importante na sexta."),
    S("t1l2-s9", "Have you been waiting long?", "Você está esperando há muito tempo?"),
    S("t1l2-s10", "Please go on. I'm listening.", "Pode continuar. Estou ouvindo.", highlight=["go on"]),
    S("t1l2-s11", "The meeting went on for three hours.", "A reunião durou três horas.", literal="A reunião continuou por três horas."),
    S("t1l2-s12", "I haven't seen Sam for ages.", "Faz séculos que eu não vejo o Sam."),
    S("t1l2-s13", "Sam is fluent in Spanish and English.", "O Sam é fluente em espanhol e inglês."),
    S("t1l2-s14", "I can't concentrate with this noise.", "Não consigo me concentrar com este barulho."),
    S("t1l2-s15", "I've been listening to a podcast in English every day.", "Eu ando ouvindo um podcast em inglês todo dia."),
    S("t1l2-s16", "You've made a lot of progress!", "Você progrediu muito!", literal="Você fez muito progresso!"),
    S("t1l2-s17", "Recently, Rafa has been looking for a new job.", "Recentemente, o Rafa anda procurando um emprego novo."),
]

SITUATIONS = [
    SIT("t1l2-d1", "Segunda-feira no escritório",
        "Segunda-feira, 10 de janeiro de 2028. O Tom passa pela mesa da Bia. A Emma chega do almoço sem fôlego.",
        [
            L("t1l2-d1-1", "tom", "You look tired, Bia. Are you OK?", "Você parece cansada, Bia. Está tudo bem?"),
            L("t1l2-d1-2", "bia", "I'm fine, thanks. I've been working on the new app all morning.", "Estou bem, obrigada. Estou trabalhando no app novo a manhã inteira."),
            L("t1l2-d1-3", "tom", "How long have you been working on it?", "Há quanto tempo você está trabalhando nele?"),
            L("t1l2-d1-4", "bia", "Since Monday. The deadline is on Friday.", "Desde segunda. O prazo é na sexta."),
            L("t1l2-d1-5", "emma", "Hi, everyone! Sorry, I'm exhausted.", "Oi, gente! Desculpa, estou exausta."),
            L("t1l2-d1-6", "tom", "What have you been doing?", "O que você estava fazendo?"),
            L("t1l2-d1-7", "emma", "I've been running by the lake. It's been snowing all day!", "Eu estava correndo perto do lago. Está nevando o dia inteiro!"),
            L("t1l2-d1-8", "bia", "In the snow? Really, Emma?", "Na neve? Sério, Emma?"),
            L("t1l2-d1-9", "emma", "I've been training for the triathlon since January first.", "Eu estou treinando para o triatlo desde 1º de janeiro."),
        ], 3),
    SIT("t1l2-d2", "O Rafa procura emprego",
        "Sábado, 15 de janeiro. No café do Sam, o Rafa conta que está procurando um emprego novo.",
        [
            L("t1l2-d2-1", "sam", "Rafa! I haven't seen you for ages. How are you?", "Rafa! Faz séculos que eu não te vejo. Como você está?"),
            L("t1l2-d2-2", "rafa", "Busy. I've been looking for a new job.", "Ocupado. Eu ando procurando um emprego novo."),
            L("t1l2-d2-3", "sam", "Really? How long have you been looking?", "Sério? Há quanto tempo você está procurando?"),
            L("t1l2-d2-4", "rafa", "Since December. I've been sending my résumé every day.", "Desde dezembro. Eu ando mandando o meu currículo todo dia.",
              note="O Rafa quase disse *I'm sending my résumé since December* (✗). Algo que começou no passado e continua pede *I've been sending*."),
            L("t1l2-d2-5", "sam", "And? Go on!", "E aí? Continua!"),
            L("t1l2-d2-6", "rafa", "I have an interview next week. I haven't been sleeping well.", "Eu tenho uma entrevista semana que vem. Eu não ando dormindo bem."),
            L("t1l2-d2-7", "sam", "Don't be nervous. Your English is great. You've made a lot of progress!", "Não fique nervoso. O seu inglês está ótimo. Você progrediu muito!"),
            L("t1l2-d2-8", "rafa", "Thanks. I've been listening to a podcast every day.", "Valeu. Eu ando ouvindo um podcast todo dia."),
        ], 3),
]

VOCAB = [
    V("v3-go-on", "go on", "continuar; durar; (Go on!) continua!", "phrasal verb", "ˌɡoʊ ˈɑːn", "t1l2-s10",
      note="Intransitivo. *Go on* + -ing = continuar fazendo: *She went on talking*. *The meeting went on for hours* = durou horas.",
      tags=["phrasal-verb"]),
    V("v3-lately", "lately", "ultimamente", "advérbio", "ˈleɪtli", "t1l2-s6",
      note="Combina com o *present perfect* (simples ou contínuo). Vai no fim da frase."),
    V("v3-recently", "recently", "recentemente", "advérbio", "ˈriːsəntli", "t1l2-s17"),
    V("v3-for-ages", "for ages", "há séculos, há muito tempo", "expressão", "fər ˈeɪdʒɪz", "t1l2-s12",
      note="Informal. *I haven't seen her for ages* = faz séculos que não a vejo."),
    V("v3-deadline", "deadline", "prazo final", "substantivo", "ˈdedlaɪn", "t1l2-s8",
      note="*Meet a deadline* = cumprir o prazo. *Miss a deadline* = perder o prazo."),
    V("v3-concentrate", "concentrate", "concentrar-se", "verbo", "ˈkɑːnsəntreɪt", "t1l2-s14",
      note="Sem *myself*: *I can't concentrate*. Com objeto: *concentrate on your work*."),
    V("v3-fluent", "fluent", "fluente", "adjetivo", "ˈfluːənt", "t1l2-s13", note="*Fluent in Spanish* (com *in*)."),
    V("v3-progress", "progress", "progresso", "substantivo", "ˈprɑːɡres", "t1l2-s16",
      note="Incontável: *a lot of progress*, nunca *a progress* nem *progresses*. *Make progress* = progredir."),
    V("v3-exhausted", "exhausted", "exausto", "adjetivo", "ɪɡˈzɑːstɪd", "t1l2-s7",
      note="Já é \"muito cansado\": diga *really exhausted* ou *completely exhausted*, não *very exhausted*."),
    V("v3-triathlon", "triathlon", "triatlo", "substantivo", "traɪˈæθlɑːn", "t1l2-s4",
      note="Natação, ciclismo e corrida. O de Chicago é no fim de agosto."),
    V("v3-podcast", "podcast", "podcast", "substantivo", "ˈpɑːdkæst", "t1l2-s15", note="*Listen to a podcast* (com *to*)."),
]

GRAMMAR = [
    G("g-ppc-forma", "Present perfect continuous: há quanto tempo", 7, [
        T("Para algo que **começou no passado e continua até agora**, o inglês usa o *present perfect continuous*: "
          "**have/has been** + verbo com **-ing**. Em português, muitas vezes usamos o presente: *estudo inglês há três anos*.\n\n"
          "A pergunta típica é **How long have you been…?** (Há quanto tempo você…?), e a resposta vem com *for* (duração) ou *since* (ponto de partida)."),
        TB(["Forma", "Exemplo"],
           [["afirmativa", "I've been working here since 2026."], ["negativa", "He hasn't been sleeping well."],
            ["pergunta", "How long have you been working here?"], ["resposta curta", "Yes, I have. / No, she hasn't."]]),
        PAT("Afirmativa", "<sujeito>", "have / has", "been", "<verbo + -ing>"),
        EX("t1l2-s1"), EX("t1l2-s2"), EX("t1l2-s3"), EX("t1l2-s6"),
        WARN("✗ *I'm studying English for three years.* → ✓ *I've been studying English for three years.*\n\n"
             "✗ *I work here since 2026.* → ✓ *I've been working here since 2026.*\n\n"
             "O presente simples ou contínuo + *for/since* é o erro mais comum de brasileiro nesse ponto."),
        TIP("**For** + duração (*for three years*, *for ages*); **since** + ponto de partida (*since 2026*, *since January*, *since Monday*). No A2 você usou os dois com o *present perfect* simples; agora eles valem para qualquer verbo de ação."),
    ], practice=["e1", "e2", "e3", "e8"], variations=[
        VAR("var-ppc", "Há quanto tempo, com pessoas diferentes", "Pessoa", [
            ("I", "t1l2-s1"), ("Emma (she)", "t1l2-s4"), ("it (o tempo)", "t1l2-s5"), ("Rafa (negativa)", "t1l2-s6")]),
    ]),
    G("g-ppc-resultado", "O que você andou fazendo? Resultado visível e ultimamente", 5, [
        T("O *present perfect continuous* também explica um **resultado visível agora** de uma atividade recente: "
          "*I'm exhausted. I've been running.* (o cansaço é a prova).\n\n"
          "E fala do que você **anda fazendo** nos últimos tempos, com *lately* e *recently*: *Rafa hasn't been sleeping well lately.*"),
        EX("t1l2-s7"), EX("t1l2-s15"), EX("t1l2-s17"),
        WARN("✗ *I've been knowing Emma for two years.* → ✓ *I've known Emma for two years.*\n\n"
             "Verbos de estado (*know, like, want, need, believe*) não vão para -ing, nem aqui. Isso fica para a lição 3."),
        CULT("Nos EUA, *What have you been up to?* é um jeito comum de perguntar \"o que você tem feito?\" a quem você não vê há tempos. A resposta costuma vir no *present perfect continuous*: *I've been working a lot.*"),
    ], practice=["e4", "e5", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Complete a frase.", "___ English for three years.",
       ["I've been studying", "I'm studying", "I study"], 0, "Começou no passado e continua: *I've been studying*."),
    FB("e2", "grammar", "Complete: \"A Emma está treinando desde janeiro.\"", "Emma [[1]] been training since January.", [["has"]],
       "*Emma* = *she*: **has** been + -ing."),
    MC("e3", "grammar", "Complete com for ou since.", "I've been working here ___ 2026.",
       ["since", "for", "during"], 0, "*Since* + ponto de partida (um ano, um dia, um mês)."),
    MC("e4", "grammar", "Qual frase está correta?", "Escolha a frase certa.",
       ["I've known Emma for two years.", "I've been knowing Emma for two years.", "I'm knowing Emma for two years."], 0,
       "*Know* é verbo de estado: não vai para -ing."),
    MC("e5", "grammar", "Complete a frase.", "I'm exhausted. ___ in the snow.",
       ["I've been running", "I'm running", "I run"], 0, "Atividade recente com resultado visível: *I've been running*."),
    MC("e6", "vocabulary", "O que significa *go on* na frase?", "The meeting went on for three hours.",
       ["durou", "começou", "foi cancelada"], 0, "*Go on* = continuar, durar."),
    MC("e7", "vocabulary", "Complete com a palavra certa.", "I can't ___ with this noise.",
       ["concentrate", "progress", "deadline"], 0, "*Concentrate* = concentrar-se (verbo)."),
    ORD("e8", "Monte a pergunta: \"Há quanto tempo você trabalha aqui?\"", sentence="t1l2-s2", distractors=["since"]),
    ORD("e9", "Monte a frase: \"O Rafa não anda dormindo bem ultimamente.\"", sentence="t1l2-s6", distractors=["isn't"]),
    LS("e10", "Qual frase você ouviu?", "t1l2-s5", "choose_text",
       ["It's been snowing all morning.", "It was snowing all morning.", "It's snowing every morning."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t1l2-s12", "choose_translation",
       ["Faz séculos que eu não vejo o Sam.", "Eu vi o Sam há pouco tempo.", "Eu nunca vi o Sam."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t1l2-s10", "dictation", accept=["Please go on. I'm listening."], use=P),
]

LESSON = lesson(
    "intermediario-t1-l2", TOPIC, "Há quanto tempo você está…?",
    "Present perfect continuous: há quanto tempo, for e since com qualquer verbo, resultado visível, lately e recently.",
    ["Dizer há quanto tempo você faz algo com have been + -ing", "Perguntar How long have you been…?",
     "Usar for e since com verbos de ação", "Explicar um resultado visível: I'm exhausted. I've been running."],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
