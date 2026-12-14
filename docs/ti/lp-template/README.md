# Template base de Landing Page — Método Alpha

HTML/CSS/JS puro, mobile-first, sem frameworks e sem web fonts. Peso total por página ≈ 12 KB (HTML + CSS + JS), antes de imagens.

## Estrutura
```
lp-template/
├── build.py              # gera a LP de um produto a partir do JSON (Python 3.8+, só stdlib)
├── produtos/
│   ├── _exemplo.json         # molde vazio
│   ├── matematica_enem.json  # copy do Marketing já aplicada; pendências = [PREENCHER ...]
│   └── ingles_a1_b1.json     # idem
├── src/
│   ├── index.html        # LP com marcadores {{...}}
│   ├── obrigado.html     # página de obrigado (noindex)
│   ├── privacidade.html  # política de privacidade (LGPD), modelo-base
│   ├── termos.html       # termos de uso (garantia, licença, CDC), modelo-base
│   └── assets/ styles.css · main.js
└── dist/<slug>/          # saída gerada (não editar à mão)
```

## Seções da LP (ordem)
Topo fixo com CTA → Hero → **Dor**\* → Promessa + benefícios → Módulos → Para quem é / **Não é para você**\* → **Como funciona**\* (com checklist opcional, ex.: "Qual é meu nível?") → **Prova social**\* (depoimentos e/ou aula grátis em vídeo) → **Sobre**\* (com link opcional) → Oferta → FAQ → CTA final → Rodapé (Privacidade, Termos e aviso Hotmart). No mobile aparece um CTA fixo depois que o hero sai da tela.

\* **Seções condicionais.** No `index.html` ficam entre `<!--SE:nome-->` e `<!--FIM:nome-->`. O `build.py` remove o bloco inteiro (sem deixar linha nem espaço) quando o dado correspondente está vazio (`""`, `[]`, `{}` ou ausente):

| Seção | Some quando |
|---|---|
| Dor | `copy.dor.itens` vazio (o `fechamento` vazio some só a frase final) |
| Não é para você | `copy.nao_e_para` vazio |
| Como funciona | `copy.como_funciona.passos` vazio (`checklist` vazio some só a caixa) |
| Prova social | `copy.prova_social.depoimentos` **e** `amostra_url` vazios (estado do lançamento) |
| Sobre | `copy.sobre.texto` vazio (`link_url` vazio some só o link) |

O fundo cinza/branco alterna automaticamente pelo CSS, então remover uma seção não deixa duas seções iguais coladas. Prova social: só depoimentos reais com autorização escrita; `amostra_url` deve ser uma URL de embed `https://` (YouTube nocookie, Vimeo ou player da Hotmart).

## Fluxo de uso
1. Matemática e Inglês já têm JSON pronto (`matematica_enem.json`, `ingles_a1_b1.json`). Para um produto novo: `cp produtos/_exemplo.json produtos/<produto>.json`.
2. **Marketing** preenche tudo dentro de `copy` (cada `[PREENCHER ...]`). Os campos de `copy` batem 1:1 com a estrutura pedida: headline, promessa, módulos, FAQ e CTAs. Listas (`beneficios`, `publico`, `modulos`, `oferta_inclui`, `faq`) aceitam quantos itens forem necessários.
3. **TI/Jaime** preenchem: `checkout_url` (link do checkout, pode ter `?off=`), `valor_numerico` (número, ex.: `197.0`), `url_canonica`, `og_imagem`, `area_membros_url`, `analytics`, e o bloco `legal` (titular, CPF/CNPJ, e-mail, data, prazo de acesso, dias de garantia), usado em `privacidade.html` e `termos.html`. `copy.cta_texto_topo` é o texto curto do botão do topo (se faltar, usa `cta_texto`).
4. Preview com placeholders: `python3 build.py produtos/matematica-enem.json --rascunho`
5. Build final: `python3 build.py produtos/matematica_enem.json` (falha se sobrar `[PREENCHER`, marcador `{{...}}`, checkout fora de `https://pay.hotmart.com/...` ou `valor_numerico` que não seja número > 0). Gera 4 páginas: `index`, `obrigado`, `privacidade`, `termos`.
6. Abrir `dist/<slug>/index.html` no navegador e seguir o [checklist de deploy](../checklist-deploy-hotmart.md).

Todo texto do JSON é escapado (HTML não é interpretado), então a copy pode conter aspas, `&`, `<` sem quebrar a página.

## Rastreamento embutido
- **UTMs → checkout:** `main.js` usa `URL`/`URLSearchParams` e acrescenta à query que o link já tem (`?off=...` é preservado e nunca sobrescrito, assim como `offDiscount` e `checkoutMode`). Repassa `utm_*`, `src` (= `src` da URL ou `utm_source`), `sck` (= `sck` da URL ou `utm_campaign_utm_content_<botão>`) e `xcod` (= `xcod` da URL ou, na falta, o mesmo valor do `sck`). Ex.: LP com `?utm_source=ig&utm_campaign=lanc&utm_content=reel1` → `https://pay.hotmart.com/A123?off=abc&utm_source=ig&utm_campaign=lanc&utm_content=reel1&src=ig&sck=lanc_reel1_hero&xcod=lanc_reel1_hero`.
- **GA4 / Meta Pixel:** opcionais; só são injetados se `ga4_id` / `meta_pixel_id` estiverem preenchidos. A LP dispara `PageView` e, no clique do CTA, `InitiateCheckout` (Meta) e `begin_checkout` (GA4).
- **Compra (Purchase):** NÃO é disparada pela LP. Configure os pixels no painel da Hotmart (ver checklist) para não contar compra em dobro.

## Deploy (quando autorizado)
`dist/<slug>/` é um site estático: serve em GitHub Pages, Netlify, Vercel ou Cloudflare Pages sem build no servidor. Nada foi publicado; o deploy depende de autorização do Jaime.

## Observações
`privacidade.html` e `termos.html` são modelos-base: revisar com profissional antes de publicar.
