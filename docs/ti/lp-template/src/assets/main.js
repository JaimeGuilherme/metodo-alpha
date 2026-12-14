/* Método Alpha · LP base · JS mínimo, sem dependências.
   1) Repassa rastreio da URL da LP para o checkout Hotmart, preservando a query
      que o link já tem (ex.: ?off=xxxx): utm_*, src, sck e xcod
   2) Mostra o CTA fixo no mobile depois que o hero sai da tela
   3) Dispara InitiateCheckout (Meta) e begin_checkout (GA4) no clique, se configurados */
(function () {
  var cfg = window.LP_CONFIG || {};
  var qs = new URLSearchParams(location.search);
  var UTM = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"];
  // Parâmetros do checkout que a LP nunca sobrescreve (oferta, cupom, modo de checkout)
  var PROTEGIDOS = ["off", "offDiscount", "checkoutMode"];

  function rastreio(local) {
    var p = {};
    UTM.forEach(function (k) { if (qs.get(k)) p[k] = qs.get(k); });
    // src: origem do tráfego
    var src = qs.get("src") || qs.get("utm_source");
    if (src) p.src = src;
    // sck: rastreio fino (campanha_conteudo_botão)
    var sck = qs.get("sck") || [qs.get("utm_campaign"), qs.get("utm_content"), local].filter(Boolean).join("_");
    if (sck) p.sck = sck;
    // xcod: código de rastreio do produtor; usa o da URL da LP ou, na falta, o mesmo valor do sck
    var xcod = qs.get("xcod") || sck;
    if (xcod) p.xcod = xcod;
    return p;
  }

  function urlCheckout(href, local) {
    var u;
    try { u = new URL(href, location.href); } catch (e) { return href; }
    if (!/^https:$/.test(u.protocol)) return href;
    var p = rastreio(local);
    Object.keys(p).forEach(function (k) {
      if (PROTEGIDOS.indexOf(k) === -1) u.searchParams.set(k, p[k]); // set: não duplica, mantém off=...
    });
    return u.toString();
  }

  document.querySelectorAll(".js-checkout").forEach(function (a) {
    a.href = urlCheckout(a.getAttribute("href"), a.dataset.local);
    a.addEventListener("click", function () {
      if (window.fbq) fbq("track", "InitiateCheckout", { content_name: cfg.produto, currency: "BRL", value: cfg.valor });
      if (window.gtag) gtag("event", "begin_checkout", { currency: "BRL", value: cfg.valor, items: [{ item_name: cfg.produto }], cta_local: a.dataset.local });
    });
  });

  var fixo = document.querySelector(".cta-fixo");
  var hero = document.getElementById("hero");
  if (fixo && hero && "IntersectionObserver" in window) {
    new IntersectionObserver(function (e) {
      var vis = !e[0].isIntersecting;
      fixo.classList.toggle("is-visivel", vis);
      fixo.setAttribute("aria-hidden", vis ? "false" : "true");
      fixo.tabIndex = vis ? 0 : -1;
    }).observe(hero);
  }
})();
