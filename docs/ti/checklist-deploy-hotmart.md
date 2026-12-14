# Checklist técnico — Deploy de LP + integração Hotmart

Uso: copiar este checklist por produto (ex.: Matemática ENEM, Inglês A1–B1) e marcar cada item. Status: **standby, nada publicado.**
Itens com ⚠️ dependem de tela/regra da Hotmart que deve ser conferida no painel no dia (a interface muda com frequência).

## 0. Pré-requisitos
- [ ] Produto cadastrado e **aprovado** na Hotmart (conta CPF), com área de membros (Hotmart Club) montada e ao menos o módulo 1 liberado.
- [ ] Preço, oferta(s), parcelamento e formas de pagamento (cartão, Pix, boleto) definidos.
- [ ] Garantia configurada (mínimo de 7 dias) e texto da LP batendo com ela.
- [ ] Copy final do Marketing entregue no JSON do produto (sem `[PREENCHER`).
- [ ] Domínio definido (próprio ou subdomínio gratuito do host) e e-mail de suporte ativo.

## 1. Checkout
- [ ] Copiar o link de pagamento da oferta (`https://pay.hotmart.com/<CODIGO>?off=<oferta>`) para `checkout_url`.
- [ ] Build passa sem erro (`python3 build.py produtos/<produto>.json`).
- [ ] Todos os botões (topo, hero, oferta, final, fixo mobile) abrem o checkout certo.
- [ ] Abrir a LP com `?utm_source=teste&utm_campaign=t&utm_content=c` e confirmar que o link do checkout recebe `src=teste&sck=t_c_<botão>`.
- [ ] ⚠️ Personalizar o checkout na Hotmart (logo, cor, imagem do produto, depoimentos/selo de garantia, campos pedidos: e-mail, nome, CPF, telefone).
- [ ] ⚠️ Decidir se ativa order bump / upsell (deixar desligado no primeiro lançamento é o mais simples).
- [ ] Preço e parcelas exibidos no checkout = preço e parcelas escritos na LP.

## 2. Página de obrigado
- [ ] Publicar `dist/<slug>/obrigado.html` junto com a LP (ela é `noindex`).
- [ ] ⚠️ No produto da Hotmart, configurar a URL de página de obrigado/agradecimento personalizada apontando para `https://<dominio>/<slug>/obrigado.html` (cartão aprovado; checar se há URL separada para boleto/Pix pendente).
- [ ] `area_membros_url` aponta para a área de membros correta.
- [ ] Texto de "boleto/Pix: acesso liberado após confirmação" está presente.

## 3. Pixel / Analytics
- [ ] Criar propriedade **GA4** e preencher `ga4_id` (G-XXXX). Conferir `page_view` e `begin_checkout` em Tempo real.
- [ ] Criar **Meta Pixel** (Gerenciador de Eventos) e preencher `meta_pixel_id`. Conferir `PageView` e `InitiateCheckout` com a extensão Meta Pixel Helper.
- [ ] ⚠️ Na Hotmart, cadastrar os mesmos IDs na área de pixels/rastreamento do produto para que **Purchase** seja disparado pelo checkout (a LP não dispara compra, evitando duplicidade).
- [ ] ⚠️ Verificar o domínio no Meta Business (necessário para otimizar campanhas por compra).
- [ ] Padrão de UTMs combinado com o Marketing: `utm_source` (ig, ig_stories, bio, wa), `utm_campaign` (nome do lançamento), `utm_content` (id do post/reel).
- [ ] Link da bio do Instagram já sai com UTMs (ex.: `?utm_source=bio&utm_campaign=lanc-mat`).
- [ ] Aviso de cookies/privacidade: avaliar exigência da LGPD antes de rodar anúncios pagos (link para política de privacidade no rodapé).

## 4. Validação mobile e performance
- [ ] Testar em Android (Chrome) e iPhone (Safari) reais: leitura, botões ≥ 48px, CTA fixo aparece após o hero e não cobre o rodapé.
- [ ] Testar abrindo pelo navegador interno do Instagram (link na bio e em stories), que é onde virá a maior parte do tráfego.
- [ ] PageSpeed Insights (mobile): Performance ≥ 90, Acessibilidade ≥ 90. Imagens em WebP/AVIF com `width`/`height`.
- [ ] `og_imagem` (1200×630) aparece ao colar o link no WhatsApp.
- [ ] Sem erros no console; links de FAQ, rodapé e obrigado funcionando.

## 5. Teste ponta a ponta (antes de divulgar)
- [ ] ⚠️ Fazer uma compra real de baixo valor ou usar o modo de teste disponível na Hotmart; conferir:
  - [ ] redirecionamento para `obrigado.html`;
  - [ ] e-mail de acesso recebido e login na área de membros;
  - [ ] venda aparece na Hotmart com `src`/`sck` preenchidos;
  - [ ] evento Purchase registrado no Meta e no GA4 (quando configurado).
- [ ] Solicitar reembolso da compra de teste e confirmar que o acesso é revogado.
- [ ] Exportar o CSV de vendas e repassar ao Financeiro para validar o script de apuração.

## 6. Deploy (somente com autorização do Jaime)
- [ ] Escolher host estático (GitHub Pages, Netlify, Vercel ou Cloudflare Pages) e publicar só `dist/<slug>/`.
- [ ] HTTPS ativo e domínio apontado; testar URL final + `/obrigado.html`.
- [ ] Commit cirúrgico da pasta da LP (sem tocar `content/`, `docs/grades/`, `staging/`); **push e deploy apenas após o ok.**
- [ ] Atualizar `ESTADO_GERAL.md` (marco: LP do produto no ar) e avisar Marketing para liberar o link.

## Pós-lançamento (primeiras 48h)
- [ ] Monitorar vendas, abandono de checkout e reembolsos na Hotmart.
- [ ] Comparar cliques em CTA (GA4) × checkouts iniciados × vendas para achar gargalos.
