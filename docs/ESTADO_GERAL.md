# ESTADO GERAL — MÉTODO ALPHA

_Atualizado em 14/12/2026._

## Modelo de Operação
- Fase atual: venda de cursos individuais no CPF (Hotmart) com 1 conta central no Instagram (Método Alpha).
- Evolução futura: CNPJ + Plataforma Alpha unificada concentrando Idiomas, ENEM e linha ITA/IME/Olímpica.
- Status operacional: pré-lançamento. A infraestrutura de lançamento está pronta em standby; os agentes `ti-devops`, `marketing` e `financeiro` só entram em execução quando o primeiro pacote completo for liberado para venda.

## Fábrica de Conteúdo (em andamento)
- **Idiomas (Claude):** Inglês A1, A2 e B1 concluídos (commitados) | Inglês B2 em proposta de grade, aguardando aprovação. Fila: Inglês até C2 → Espanhol → Japonês.
- **Exatas (Antigravity):** Matemática N1, N2 e N3 concluídos (commitados) | Física N1 concluído (commitado), Física N2 em andamento. Fila: Física → Química → Biologia.
- **Linguagens/Humanas (Codex):** Português N1, N2 e N3 concluídos, matéria homologada (commitado). Fila: História → Geografia → Artes → Filosofia → Sociologia.

## Infraestrutura de Lançamento — CONCLUÍDA (standby)
Auditada e aprovada nas 3 frentes. Aguardando a finalização dos primeiros cursos para entrar em operação.

- **Financeiro** (`docs/financeiro/`): script local `apuracao_hotmart.py` + `config_apuracao.json` que leem o CSV de vendas da Hotmart e apuram, por produto e por mês, receita bruta, reembolsos, taxas, comissões e lucro líquido real no CPF, com IR Carnê-Leão mensal + reserva adicional para o ajuste anual. Inclui CSV fictício de teste e exemplo de saída.
- **TI / DevOps** (`docs/ti/`): template de Landing Page condicional (`lp-template/`, gerado por `build.py` a partir de um JSON por produto; exemplos Inglês A1–B1 e Matemática ENEM), páginas legais (termos, privacidade, obrigado) e `checklist-deploy-hotmart.md`. Deploy só com autorização do Jaime.
- **Marketing** (`docs/marketing/`): estrutura da conta central do Instagram, roteiros dos primeiros 14 dias, copy das LPs (Inglês A1–B1 e Matemática ENEM) e sequência de e-mails de onboarding da Hotmart.

## Próximos gatilhos
- Primeiro pacote completo liberado para venda → preencher o JSON do produto, gerar a LP, rodar o checklist Hotmart e iniciar o calendário de 14 dias.
- Primeiras vendas → rodar a apuração mensal com o CSV real da Hotmart.
