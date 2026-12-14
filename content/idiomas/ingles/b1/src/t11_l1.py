from alpha import *

TOPIC = "intermediario-t11"
LEX = []

SENTENCES = [
    S("t11l1-s1", "Remember to log in before nine.", "Lembre-se de entrar no sistema antes das nove.", highlight=["Remember to log in"]),
    S("t11l1-s2", "I remember meeting her at the airport.", "Eu me lembro de ter conhecido ela no aeroporto.", highlight=["remember meeting"]),
    S("t11l1-s3", "Don't forget to charge your phone.", "Não esqueça de carregar o celular.", highlight=["forget to charge"]),
    S("t11l1-s4", "I'll never forget seeing the app for the first time.", "Nunca vou esquecer de ter visto o aplicativo pela primeira vez.", highlight=["forget seeing"]),
    S("t11l1-s5", "I stopped checking my phone at night.", "Parei de olhar o celular à noite.", highlight=["stopped checking"]),
    S("t11l1-s6", "He stopped to answer a message.", "Ele parou para responder uma mensagem.", highlight=["stopped to answer"]),
    S("t11l1-s7", "Try turning it off and on again.", "Tente desligar e ligar de novo.", highlight=["Try turning"]),
    S("t11l1-s8", "I tried to log in, but I forgot my password.", "Tentei entrar, mas esqueci a minha senha.", highlight=["tried to log in"]),
    S("t11l1-s9", "I regret buying such an expensive phone.", "Me arrependo de ter comprado um celular tão caro.", highlight=["regret buying"]),
    S("t11l1-s10", "I get too many notifications.", "Recebo notificações demais."),
    S("t11l1-s11", "This app works on any device.", "Este aplicativo funciona em qualquer aparelho."),
    S("t11l1-s12", "I scroll on my phone for hours.", "Fico rolando a tela do celular por horas."),
    S("t11l1-s13", "What's your username?", "Qual é o seu nome de usuário?"),
    S("t11l1-s14", "My inbox is full. I need to delete some emails.", "A minha caixa de entrada está cheia. Preciso apagar alguns e-mails."),
    S("t11l1-s15", "I set an alarm and a reminder for the meeting.", "Coloquei um alarme e um lembrete para a reunião."),
    S("t11l1-s16", "On Sundays I try to stay offline the whole day.", "Aos domingos eu tento ficar off-line o dia inteiro."),
]

SITUATIONS = [
    SIT("t11l1-d1", "Detox digital",
        "Terça-feira, 26 de setembro. A Emma e o Rafa conversam no café sobre o tempo que passam no celular.",
        [
            L("t11l1-d1-1", "emma", "Rafa, you've checked your phone ten times in five minutes!", "Rafa, você olhou o celular dez vezes em cinco minutos!"),
            L("t11l1-d1-2", "rafa", "I know. I get too many notifications. And at night I scroll for hours.", "Eu sei. Recebo notificações demais. E à noite fico rolando a tela por horas."),
            L("t11l1-d1-3", "emma", "Try turning them off. I stopped checking my phone at night in May.", "Tenta desligar. Eu parei de olhar o celular à noite em maio."),
            L("t11l1-d1-4", "rafa", "Really? And how do you wake up? I use my phone as an alarm.", "Sério? E como você acorda? Eu uso o celular como despertador."),
            L("t11l1-d1-5", "emma", "I bought an old alarm. And on Sundays I try to stay offline.", "Comprei um despertador antigo. E aos domingos eu tento ficar off-line."),
            L("t11l1-d1-6", "rafa", "The whole day? I don't think I can.", "O dia inteiro? Acho que não consigo.", note="*Whole* = inteiro."),
            L("t11l1-d1-7", "emma", "You'll never regret trying. Remember to tell me next week!", "Você nunca vai se arrepender de tentar. Lembra de me contar semana que vem!"),
        ], 3),
    SIT("t11l1-d2", "A senha esquecida",
        "Quarta-feira, 27 de setembro, às 8h50. O sistema novo da empresa abre às nove, e o Tom não consegue entrar.",
        [
            L("t11l1-d2-1", "tom", "Bia, I tried to log in, but I forgot my password.", "Bia, tentei entrar, mas esqueci a minha senha."),
            L("t11l1-d2-2", "bia", "Again? What's your username?", "De novo? Qual é o seu nome de usuário?"),
            L("t11l1-d2-3", "tom", "Just Tom. I remember writing the password on a small note, but I can't find it.", "Só Tom. Eu me lembro de ter escrito a senha num papelzinho, mas não acho."),
            L("t11l1-d2-4", "bia", "Tom! Don't write passwords on notes. Go to \"Forgot password\", and check your inbox.", "Tom! Não escreve senha em papel. Vai em \"Esqueci a senha\" e olha a sua caixa de entrada."),
            L("t11l1-d2-5", "tom", "My inbox is so full. OK, here it is. Done!", "A minha caixa de entrada está tão cheia. Tá, aqui está. Pronto!"),
            L("t11l1-d2-6", "bia", "Great. And remember to log in before nine tomorrow. The meeting about the app starts early.", "Ótimo. E lembra de entrar antes das nove amanhã. A reunião sobre o aplicativo começa cedo."),
            L("t11l1-d2-7", "tom", "I'll set a reminder. Thanks, Bia. I'll never forget doing this with you!", "Vou colocar um lembrete. Valeu, Bia. Nunca vou esquecer de ter feito isso com você!"),
        ], 3),
]

VOCAB = [
    V("v3-log-in", "log in", "entrar (num sistema), fazer login", "phrasal verb", "ˌlɑːɡ ˈɪn", "t11l1-s1",
      note="Também *log on*. Sair: *log out*. *Log in to the app*.", tags=["phrasal-verb"]),
    V("v3-notification", "notification", "notificação", "substantivo", "ˌnoʊtɪfɪˈkeɪʃən", "t11l1-s10"),
    V("v3-device", "device", "aparelho, dispositivo", "substantivo", "dɪˈvaɪs", "t11l1-s11"),
    V("v3-scroll", "scroll", "rolar (a tela)", "verbo", "skroʊl", "t11l1-s12"),
    V("v3-username", "username", "nome de usuário", "substantivo", "ˈjuːzɚneɪm", "t11l1-s13"),
    V("v3-inbox", "inbox", "caixa de entrada", "substantivo", "ˈɪnbɑːks", "t11l1-s14"),
    V("v3-delete", "delete", "apagar, excluir", "verbo", "dɪˈliːt", "t11l1-s14"),
    V("v3-reminder", "reminder", "lembrete", "substantivo", "rɪˈmaɪndɚ", "t11l1-s15", note="Verbo: *remind* (T3-l2)."),
    V("v3-offline", "offline", "off-line, desconectado", "adjetivo", "ˌɔːfˈlaɪn", "t11l1-s16"),
    V("v3-alarm", "alarm", "despertador; alarme", "substantivo", "əˈlɑːrm", "t11l1-s15", note="*Alarm clock* = despertador. *Set an alarm* = pôr o despertador."),
    V("v3-whole", "whole", "inteiro, todo", "adjetivo", "hoʊl", "t11l1-s16", note="*The whole day* = o dia inteiro. O *w* é mudo: \"RÔUL\"."),
]

GRAMMAR = [
    G("g-to-ing-sentido", "remember, forget, stop, try, regret: to × -ing", 10, [
        T("Alguns verbos aceitam **to** + verbo ou **-ing**, mas o **sentido muda**:"),
        TB(["Verbo", "+ to (ação seguinte / objetivo)", "+ -ing (ação anterior / experiência)"],
           [["remember", "Remember to log in. (não esqueça de fazer)", "I remember meeting her. (lembro de ter feito)"],
            ["forget", "Don't forget to charge it. (não deixe de fazer)", "I'll never forget seeing it. (fato do passado)"],
            ["stop", "He stopped to answer. (parou para fazer)", "I stopped checking my phone. (parei de fazer)"],
            ["try", "I tried to log in. (fiz esforço, talvez sem sucesso)", "Try turning it off. (teste esta solução)"],
            ["regret", "(formal) We regret to say… (lamentamos informar)", "I regret buying it. (me arrependo de ter feito)"]]),
        EX("t11l1-s1"), EX("t11l1-s2"), EX("t11l1-s5"), EX("t11l1-s6"), EX("t11l1-s7"), EX("t11l1-s9"),
        WARN("✗ *I stopped to smoke last year.* (= parei para fumar) → ✓ *I stopped smoking last year.* (= parei de fumar)\n\n"
             "✗ *Remember locking the door when you leave.* → ✓ *Remember to lock the door when you leave.*"),
    ], practice=["e1", "e2", "e3", "e4", "e5"]),
    G("g-rotina-digital", "Rotina digital e log in", 4, [
        T("No dia a dia digital: *log in / log out*, *username*, *password*, *inbox*, *notification*, *delete*, *scroll*, *offline*."),
        EX("t11l1-s8"), EX("t11l1-s10"), EX("t11l1-s14"), EX("t11l1-s16"),
        CULT("Nos EUA, *digital detox* (desintoxicação digital) virou moda: aplicativos que bloqueiam outros aplicativos, celulares sem internet e até cafés que pedem para você guardar o celular."),
    ], practice=["e6", "e9"]),
]

EXERCISES = [
    MC("e1", "grammar", "Você quer lembrar alguém de fazer algo amanhã.", "Remember ___ before nine.", ["to log in", "logging in", "log in"], 0, "Ação seguinte: *remember to*."),
    MC("e2", "grammar", "Você parou de fumar. O que diz?", "Escolha a frase certa.",
       ["I stopped smoking.", "I stopped to smoke.", "I stopped smoke."], 0, "Parar de: *stop* + -ing."),
    MC("e3", "grammar", "Ele parou o carro para responder. Complete.", "He stopped ___ a message.", ["to answer", "answering", "answer"], 0, "Parar para: *stop to*."),
    FB("e4", "grammar", "Complete: \"Tente desligar e ligar de novo.\"", "Try [[1]] it off and on again.", [["turning"]], "Testar uma solução: *try* + -ing."),
    MC("e5", "grammar", "Complete: \"Me arrependo de ter comprado.\"", "I regret ___ such an expensive phone.", ["buying", "to buy", "buy"], 0, "Arrepender-se de algo feito: *regret* + -ing."),
    MC("e6", "vocabulary", "O que significa *log in*?", "I tried to log in, but I forgot my password.", ["entrar no sistema", "sair do sistema", "criar uma conta"], 0, "*Log in* = fazer login."),
    MC("e7", "vocabulary", "O que é *an inbox*?", "My inbox is full.", ["caixa de entrada", "lixeira", "senha"], 0, "*Inbox* = caixa de entrada."),
    MC("e8", "vocabulary", "Complete com a palavra certa.", "I set a ___ for the meeting.", ["reminder", "device", "username"], 0, "*Reminder* = lembrete."),
    ORD("e9", "Monte a frase: \"Parei de olhar o celular à noite.\"", sentence="t11l1-s5", distractors=["to"]),
    LS("e10", "Qual frase você ouviu?", "t11l1-s3", "choose_text",
       ["Don't forget to charge your phone.", "Don't forget charging your phone.", "I forgot to charge my phone."], 0),
    LS("e11", "O que significa a frase que você ouviu?", "t11l1-s2", "choose_translation",
       ["Eu me lembro de ter conhecido ela no aeroporto.", "Lembre-se de buscá-la no aeroporto.", "Eu não me lembro dela."], 0),
    LS("e12", "Escreva a frase que você ouviu.", "t11l1-s13", "dictation", accept=["What's your username?", "What is your username?"], use=P),
]

LESSON = lesson(
    "intermediario-t11-l1", TOPIC, "Lembrar de / lembrar que",
    "remember, forget, stop, try e regret com to ou -ing e a mudança de sentido, o vocabulário da rotina digital e o phrasal verb log in.",
    ["Diferenciar remember/forget + to e + -ing", "Diferenciar stop to e stop + -ing",
     "Usar try e regret com o sentido certo", "Falar da rotina digital e usar log in"],
    24, 40, VOCAB, GRAMMAR, SENTENCES, SITUATIONS, EXERCISES)
