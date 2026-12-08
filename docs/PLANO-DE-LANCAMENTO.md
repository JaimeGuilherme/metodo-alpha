# Plano de Lançamento — Plataforma Gamificada de Idiomas

Status em 28/11/2026: **motor do app concluído (Chat 1)**. Este documento guia os próximos chats. A arquitetura técnica está em `ARQUITETURA-CORE.md`.

---

## 1. Posicionamento: Método > Guru

- **Quem assina:** Jaime, Engenheiro Cartográfico formado pelo IME.
- **Visão de longo prazo:** a mesma plataforma, depois, para Matemática, Física e Química. **Agora: 100% idiomas.**
- **O que NÃO fazer:**
  - não divulgar o próprio nível de proficiência;
  - não se vender como "professor nativo" nem como guru do idioma.
- **O ângulo:** **engenharia de aprendizado.** Um método estruturado que acelera o estudo bem mais que cursinhos tradicionais, porque controla as variáveis que realmente importam:

  | Pilar do método | Como o app entrega |
  | --- | --- |
  | Carga cognitiva controlada | Máx. ~12 itens novos por lição e 20 por dia (regra validada no build e respeitada pelo Cronograma) |
  | Repetição espaçada (SRS) | Exportação para o Anki em 2 subbaralhos (Frases e Vocabulário), com tutorial do zero |
  | Foco e tempo real | Pomodoro embutido + medição do tempo ativo de cada lição |
  | Planejamento adaptativo | Cronograma semanal que recalcula pelo ritmo real e replaneja dias perdidos |
  | Prática ativa | Exercícios em toda lição, Desafios sorteados, Exames e Simulados no formato oficial |
  | Diagnóstico honesto | Teste de Proficiência (Audição e Leitura) que posiciona ou manda revisar |

- **Tom:** objetivo, técnico e acessível. Prova = o próprio app funcionando (prints e gravações reais), não promessas.

---

## 2. Ordem de execução (meta: janeiro de 2027)

| Chat | Escopo | Pronto quando |
| --- | --- | --- |
| **1 — Motor** ✅ | PWA, trilha, exercícios, avaliações, Cronograma + Pomodoro, Anki, Simulados, Teste de Proficiência, reset, builds | Entregue em 28/11/2026 |
| **2 — Japonês** | **100% das Séries Básico (N5) e Pré-Intermediário (N4)**: hiragana e katakana completos, conjugações, estruturas, situações, Desafios, Exames de Progressão e Simulados oficiais (N5 e N4) | ver checklist abaixo |
| **3 — Inglês** | **100% das Séries Básico (A1) e Pré-Intermediário (A2)** + Simulados oficiais (A1 e A2) | mesmo checklist |
| **4 — Vendas, Proteção de Acesso & Marketing** (só depois dos Chats 2 e 3) | Landing estática (`apps/landing`), preços (individual + combo), entrega na Hotmart (Pessoa Física), **trava de acesso para compradores**, estratégia e roteiros do Instagram profissional | Checkout → acesso liberado sozinho, testado ponta a ponta |

**Checklist de "Série 100% pronta"** (Chats 2 e 3):
- Todos os Tópicos com lições publicadas, cada lição dentro da regra de carga cognitiva (sem avisos).
- Cada lição com: explicação direta, várias frases por estrutura, áudio, exercícios `practice` e `quiz`, situações e flashcards.
- Desafio de cada Tópico com banco suficiente para sortear sem repetir em 2–3 tentativas.
- Exame de Progressão da Série.
- Simulado oficial do nível, **só com texto e áudio** (seção 12 do `ARQUITETURA-CORE.md`).
- `pnpm content:validate --strict`: 0 erros e 0 avisos nessas Séries.
- Teste ponta a ponta com o aluno-robô passando pela Série inteira.

**Risco de prazo (registro honesto):** pela regra de carga cognitiva, N5 + N4 somam ~130 lições e A1 + A2 ~80. É muito conteúdo para ~5 semanas.
- Plano B, se faltar tempo: lançar com **N5 e A1 completos** e liberar **N4 e A2 como atualização automática** (`git push`) logo depois.
- O aluno recebe sem reinstalar nada e sem perder progresso.

---

## 3. Proteção de acesso (implementar no Chat 4, custo R$ 0)

**Arquitetura:** Cloudflare Worker + Cloudflare KV + Webhook da Hotmart.

```
Compra na Hotmart ──Webhook──► Worker /hotmart ──► KV: comprador (e-mail normalizado)
Reembolso/chargeback ─Webhook─► Worker /hotmart ──► KV: acesso revogado

1º acesso no app ──► tela "Informe o e-mail da compra" ──► Worker /activate
   └─ e-mail válido e ativações < limite → licença assinada → app liberado 100% offline
```

- **Webhook:**
  - Validar o **hottok** (token de verificação da conta) em toda chamada.
  - **Compra aprovada / completa** → adiciona o e-mail.
  - **Reembolso, chargeback e cancelamento** → revoga.
  - Usar o e-mail como chave (minúsculas, sem espaços), por produto (japonês, inglês ou combo).
- **Ativação:**
  - O app envia e-mail + id do aparelho.
  - O Worker confere no KV e aplica o **limite anti-rateio** (ex.: até 3 ativações por e-mail).
  - Devolve uma **licença assinada** (assinatura do Worker, verificada no app com chave pública via WebCrypto). Assim o app funciona **offline** depois de ativado.
- **Revalidação silenciosa:** quando houver internet (ex.: a cada 30 dias), o app revalida em segundo plano. Reembolso detectado bloqueia; sem internet, nunca bloqueia quem comprou.
- **Suporte:** rota de admin protegida para liberar ou trocar aparelhos (aluno trocou de celular).
- **Custo dentro do gratuito:**
  - Workers: 100 mil requisições/dia.
  - KV: 100 mil leituras e 1.000 gravações em chaves diferentes por dia.
  - Cada venda ou ativação gasta 1 gravação, o que sobra muito para o volume esperado.
- **LGPD:** guardar só o necessário (e-mail, produto, status, aparelhos ativados). Política de privacidade na landing.
- **Limite aceito, registrado com honestidade:** num PWA estático, a trava impede o compartilhamento casual do link, mas não um usuário técnico determinado, porque os arquivos do pacote ficam públicos no CDN.
  - Se for preciso endurecer depois, há duas opções: servir o conteúdo pelo Worker com token, ou cifrar os pacotes com chave entregue na ativação.
  - As duas têm custo de leitura e complexidade. Decidir no Chat 4.

---

## 4. Operação (custo R$ 0)

- **Hospedagem:** Cloudflare Pages ligado ao GitHub, **um projeto por flavor**.
  - Build: `pnpm --filter @lingua/learn build:ja` (ou `build:en`).
  - Saída: `apps/learn/dist/ja` (ou `dist/en`).
- **Domínio:**
  - O progresso do aluno fica no navegador **por endereço**: mudar o domínio depois equivale a começar do zero (o backup .json resolve, mas é atrito).
  - Por isso, definir o endereço definitivo **antes da primeira venda**: `*.pages.dev` (grátis) ou domínio próprio (único custo opcional).
- **Novos níveis (N3→N1, B1→C2):**
  1. Escrever o conteúdo.
  2. Rodar `pnpm content:validate --strict`.
  3. `git push`.
  4. O Cloudflare Pages publica sozinho.
  5. O PWA avisa "nova versão" e atualiza **sem perder progresso**.
- **Regras que todo conteúdo novo segue:**
  - carga cognitiva (seção 11 do `ARQUITETURA-CORE.md`);
  - provas só com texto e áudio (seção 12);
  - 2 subbaralhos no Anki;
  - nomes de ids estáveis (nunca renomear: o progresso é indexado por eles).
- **Teste rápido sem Git:** os zips de build (`dist-ja.zip`, `dist-en.zip`) via Direct Upload no Cloudflare Pages ou Netlify Drop.

---

## 5. Pendências que ficam para o Chat 4

- Preços: individual (japonês ou inglês) + combo; ancoragem e garantia da Hotmart.
- Landing: proposta de valor do método, prints e gravações reais do app, FAQ (offline, Anki, aparelhos), política de privacidade.
- Tela de ativação no app (e-mail da compra) + Worker + KV + Webhook.
- Instagram profissional: linha editorial "engenharia de aprendizado" (carga cognitiva, Anki, Pomodoro, cronograma, bastidores do app), roteiros de Reels com gravações de tela. Sem promessas de fluência em X dias e sem "professor nativo".
