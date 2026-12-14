# E-mails de onboarding — Hotmart (pós-compra)

> Status: **standby**. Vale para os dois produtos. Trocar `{{curso}}` por "Matemática ENEM (N1–N3)" ou "Inglês (A1–B1)".
> Tom: técnico, direto, sem clichê. Remetente: `Método Alpha <[e-mail de suporte]>`.

## Onde configurar (TI)
- **Hotmart Send → Automações**, gatilho "Compra aprovada" do produto, com 3 envios: dia 0 (imediato), dia 1 e dia 5.
- Uma automação por produto (Matemática e Inglês), com o mesmo texto e os campos de curso trocados.
- A Hotmart já manda o e-mail padrão de acesso. O e-mail (a) **complementa** esse envio e não substitui. Só desligar o envio padrão se o (a) estiver testado e entregando o link de acesso (ver "Como gerenciar o envio de e-mails de acesso" na Central de Ajuda).
- Condição de saída: se houver reembolso, o contato sai da automação (para o e-mail (c) não chegar a quem já cancelou).
- Antes de ativar, testar cada envio com uma compra de teste e conferir os links no celular.

Variáveis: `{{nome}}` = primeiro nome do comprador | `[LINK ÁREA DE MEMBROS]` | `[LINK AULA 1]` | `[LINK SUPORTE]` | `[LINK FORMULÁRIO FEEDBACK]` | `[N] dias de garantia` (padrão 7).

---

## (a) Dia 0 — imediato: boas-vindas e acesso

**Assunto:** Seu acesso ao {{curso}} está liberado
**Pré-header:** Link de acesso e por onde começar.

```
Olá, {{nome}}.

Sua compra foi confirmada e o acesso ao {{curso}} já está ativo.

ACESSO
1. Entre em: [LINK ÁREA DE MEMBROS]
2. Use o e-mail desta compra. Se for seu primeiro acesso à Hotmart, clique em "Esqueci minha senha" para criar uma.
3. Pelo celular, instale o app da Hotmart e entre com o mesmo e-mail.

POR ONDE COMEÇAR
- Matemática: comece pelo N1, a não ser que você já domine fração, porcentagem e regra de três. Nesse caso, vá para o N2.
- Inglês: comece pelo A1 se você está no zero. Se já se apresenta e pede comida em inglês, vá para o A2.

Primeira aula: [LINK AULA 1]

Amanhã você recebe um plano para os 3 primeiros dias.

Problema com acesso ou pagamento: [LINK SUPORTE]

Método Alpha
```

---

## (b) Dia 1: guia dos 3 primeiros dias

**Assunto:** Plano dos seus 3 primeiros dias no {{curso}}
**Pré-header:** 45 minutos por dia. O que fazer em cada um.

```
{{nome}},

Quem abandona um curso online costuma parar na primeira semana, quase sempre por falta de rotina e não por dificuldade. Este plano serve para os primeiros 3 dias.

Regra: 45 minutos por dia, no mesmo horário. Coloque um alarme agora.

DIA 1
- Assista às 2 primeiras aulas do seu nível.
- Faça os exercícios de cada uma, sem consultar a aula.
- Anote num caderno (ou numa nota do celular) toda questão que você errou e o motivo do erro. Esse vai ser o seu caderno de erros.

DIA 2
- Releia o caderno de erros e refaça as questões erradas (10 min).
- Assista à aula seguinte e faça os exercícios.

DIA 3
- Revisão: refaça os exercícios dos dias 1 e 2 sem olhar o gabarito.
- Se acertou 70% ou mais, siga em frente. Se acertou menos, reveja só a aula do tema que mais errou.
- Inglês: ouça os áudios das 3 lições de novo e repita as frases em voz alta.

Errar no começo é esperado. Pular a revisão é o que faz o conteúdo não fixar.

Continuar de onde parou: [LINK ÁREA DE MEMBROS]

Método Alpha
```

---

## (c) Dia 5: check-in, feedback e suporte (antes do fim da garantia)

**Assunto:** {{nome}}, como estão os primeiros dias?
**Pré-header:** 2 perguntas rápidas e o canal de suporte.

```
{{nome}},

Você está há 5 dias no {{curso}}. Queremos saber como está sendo, para ajustar o que for preciso.

Responda este e-mail ou o formulário (1 minuto): [LINK FORMULÁRIO FEEDBACK]
1. Quantas aulas você já fez?
2. Alguma coisa travou o seu avanço (conteúdo, acesso, tempo, nível)?

Se algo não está funcionando, fale com a gente antes de desistir:
- Dúvida de conteúdo ou de qual nível seguir: [LINK SUPORTE]
- Problema de acesso ou pagamento: [LINK SUPORTE]
Respondemos em até [PRAZO, ex.: 1 dia útil].

Para sua informação: sua garantia de [N] dias vale até [N] dias após a compra. O reembolso é pedido direto na Hotmart, sem precisar de justificativa.

Método Alpha
```

> Nota: o (c) informa a garantia de forma transparente de propósito, porque esconder o prazo prejudica a confiança e a reputação na Hotmart. O objetivo é resolver o problema do aluno pelo suporte, não dificultar o reembolso.
> Se a garantia for maior que 7 dias, mover o (c) para 2 dias antes do fim do prazo.

---

## Checklist antes de ativar
- [ ] Links de área de membros, aula 1, suporte e formulário preenchidos
- [ ] Prazo de resposta do suporte definido (Jaime)
- [ ] Formulário de feedback criado (ex.: Google Forms, 2 perguntas)
- [ ] Automação com saída em caso de reembolso
- [ ] Compra de teste feita e os 3 e-mails recebidos no celular
