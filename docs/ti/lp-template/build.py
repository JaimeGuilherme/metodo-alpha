#!/usr/bin/env python3
"""Gera a LP de um produto a partir de um JSON de copy.

Uso:
    python3 build.py produtos/matematica-enem.json
    python3 build.py produtos/*.json          # gera todas
    python3 build.py produtos/x.json --rascunho   # permite placeholders (preview)

Saída: dist/<slug>/{index,obrigado,privacidade,termos}.html + dist/<slug>/assets/
Só usa a biblioteca padrão do Python 3.8+. Não publica nada.
"""
import html, json, re, shutil, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SRC, DIST = RAIZ / "src", RAIZ / "dist"
CHECKOUT_RE = re.compile(r"^https://pay\.hotmart\.com/[A-Z0-9]+(\?.*)?$")
PENDENTE = "[PREENCHER"
PAGINAS = ("index.html", "obrigado.html", "privacidade.html", "termos.html")
CAMPOS_LEGAIS = ("titular_nome", "titular_documento", "email_contato", "data_atualizacao",
                 "prazo_acesso", "garantia_dias")

e = lambda s: html.escape(str(s), quote=True)


def lista(itens):
    return "".join(f"<li>{e(i)}</li>" for i in itens)


def beneficios(itens):
    return "".join(f"<li><strong>{e(b['titulo'])}</strong>{e(b['texto'])}</li>" for b in itens)


def modulos(itens):
    return "".join(f"<li><h3>{e(m['titulo'])}</h3><p>{e(m['descricao'])}</p></li>" for m in itens)


def faq(itens):
    return "".join(f"<details><summary>{e(f['pergunta'])}</summary><p>{e(f['resposta'])}</p></details>" for f in itens)


def passos(itens):
    return "".join(f"<li><strong>{e(x['titulo'])}</strong>{e(x.get('texto', ''))}</li>" for x in itens)


def depoimentos(itens):
    out = []
    for d in itens:
        det = f" <span>· {e(d['detalhe'])}</span>" if d.get("detalhe") else ""
        out.append(f"<blockquote><p>{e(d['texto'])}</p><cite>{e(d['nome'])}{det}</cite></blockquote>")
    return "".join(out)


BLOCO_RE = re.compile(r"[ \t]*<!--SE:(\w+)-->(.*?)<!--FIM:\1-->[ \t]*\n?", re.S)


def condicionais(html_txt, cond):
    """Remove (sem deixar linha em branco) os blocos <!--SE:x-->...<!--FIM:x--> cujo cond[x] é falso.
    Mantém o conteúdo, sem os marcadores, quando é verdadeiro. Aceita blocos aninhados."""
    anterior = None
    while anterior != html_txt:
        anterior = html_txt
        html_txt = BLOCO_RE.sub(lambda m: m.group(2).lstrip("\n") if cond.get(m.group(1)) else "", html_txt)
    return re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", html_txt)  # sem linhas em branco sobrando


def tem(x):
    """Vazio = None, "", [], {} ou só espaços."""
    if isinstance(x, str):
        return bool(x.strip())
    return bool(x)


def analytics(a):
    head, body = [], []
    ga4, meta = a.get("ga4_id", "").strip(), a.get("meta_pixel_id", "").strip()
    if ga4:
        head.append(
            f'<script async src="https://www.googletagmanager.com/gtag/js?id={e(ga4)}"></script>'
            "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
            f"gtag('js',new Date());gtag('config','{e(ga4)}');</script>")
    if meta:
        head.append(
            "<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?"
            "n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;"
            "n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;"
            "s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script',"
            f"'https://connect.facebook.net/en_US/fbevents.js');fbq('init','{e(meta)}');fbq('track','PageView');</script>")
        body.append(f'<noscript><img height="1" width="1" style="display:none" alt="" '
                    f'src="https://www.facebook.com/tr?id={e(meta)}&ev=PageView&noscript=1"></noscript>')
    return "\n".join(head), "\n".join(body)


def montar(cfg):
    c = cfg["copy"]
    ah, ab = analytics(cfg.get("analytics", {}))
    simples = {
        "PRODUTO_NOME": cfg["produto_nome"], "CHECKOUT_URL": cfg["checkout_url"],
        "URL_CANONICA": cfg.get("url_canonica", ""), "OG_IMAGEM": cfg.get("og_imagem", ""),
        "COR_PRIMARIA": cfg.get("cores", {}).get("primaria", "#12355b"),
        "COR_DESTAQUE": cfg.get("cores", {}).get("destaque", "#ffc83d"),
        "AREA_MEMBROS_URL": cfg.get("area_membros_url", "https://hotmart.com/pt-br/club"),
        "SUPORTE_CONTATO": cfg.get("suporte_contato", ""), "INSTAGRAM_URL": cfg.get("instagram_url", ""),
    }
    simples.update({k.upper(): v for k, v in c.items() if isinstance(v, str)})
    simples.setdefault("CTA_TEXTO_TOPO", c.get("cta_texto", ""))
    legal = cfg.get("legal", {})
    simples.update({"LEGAL_" + k.upper(): str(legal.get(k, "[PREENCHER %s]" % k)) for k in CAMPOS_LEGAIS})
    dor, cf = c.get("dor") or {}, c.get("como_funciona") or {}
    ps, sobre = c.get("prova_social") or {}, c.get("sobre") or {}
    cond = {
        "dor": tem(dor.get("itens")), "dor_fechamento": tem(dor.get("fechamento")),
        "nao_e_para": tem(c.get("nao_e_para")),
        "como_funciona": tem(cf.get("passos")), "como_checklist": tem(cf.get("checklist")),
        "depoimentos": tem(ps.get("depoimentos")), "amostra": tem(ps.get("amostra_url")),
        "ps_chamada": tem(ps.get("chamada")),
        "sobre": tem(sobre.get("texto")), "sobre_link": tem(sobre.get("link_url")),
    }
    cond["prova_social"] = cond["depoimentos"] or cond["amostra"]
    simples.update({
        "DOR_TITULO": dor.get("titulo", ""), "DOR_FECHAMENTO": dor.get("fechamento", ""),
        "NAO_E_PARA_TITULO": c.get("nao_e_para_titulo", "Não é para você se:"),
        "COMO_FUNCIONA_TITULO": cf.get("titulo", "Como funciona"),
        "COMO_CHECKLIST_TITULO": cf.get("checklist_titulo", ""),
        "PROVA_SOCIAL_TITULO": ps.get("titulo", ""), "PROVA_SOCIAL_CHAMADA": ps.get("chamada", ""),
        "AMOSTRA_TITULO": ps.get("amostra_titulo", "Assista a uma aula grátis"),
        "AMOSTRA_URL": ps.get("amostra_url", ""),
        "SOBRE_TITULO": sobre.get("titulo", "Sobre o Método Alpha"), "SOBRE_TEXTO": sobre.get("texto", ""),
        "SOBRE_LINK_TEXTO": sobre.get("link_texto", ""), "SOBRE_LINK_URL": sobre.get("link_url", ""),
    })
    blocos = {
        "DOR_HTML": lista(dor.get("itens") or []), "NAO_E_PARA_HTML": lista(c.get("nao_e_para") or []),
        "COMO_FUNCIONA_HTML": passos(cf.get("passos") or []),
        "COMO_CHECKLIST_HTML": lista(cf.get("checklist") or []),
        "DEPOIMENTOS_HTML": depoimentos(ps.get("depoimentos") or []),
        "BENEFICIOS_HTML": beneficios(c["beneficios"]), "PUBLICO_HTML": lista(c["publico"]),
        "MODULOS_HTML": modulos(c["modulos"]), "OFERTA_INCLUI_HTML": lista(c["oferta_inclui"]),
        "FAQ_HTML": faq(c["faq"]), "ANALYTICS_HEAD": ah, "ANALYTICS_BODY": ab,
        "CONFIG_JSON": json.dumps({"produto": cfg["produto_nome"], "valor": cfg.get("valor_numerico", 0)},
                                  ensure_ascii=False).replace("<", "\\u003c"),
    }
    def render(tpl):
        out = condicionais(tpl, cond)
        for k, v in blocos.items():
            out = out.replace("{{%s}}" % k, v)
        for k, v in simples.items():
            out = out.replace("{{%s}}" % k, e(v))
        return out
    return render


def validar(cfg, paginas, rascunho):
    erros = []
    if not CHECKOUT_RE.match(cfg.get("checkout_url", "")):
        erros.append("checkout_url precisa ser https://pay.hotmart.com/<CODIGO> (pode ter ?off=...)")
    amostra = ((cfg.get("copy") or {}).get("prova_social") or {}).get("amostra_url", "")
    if amostra.strip() and not amostra.startswith("https://") and PENDENTE not in amostra:
        erros.append("prova_social.amostra_url precisa começar com https:// (URL de embed do vídeo)")
    v = cfg.get("valor_numerico")
    if isinstance(v, bool) or not isinstance(v, (int, float)) or v <= 0:
        erros.append("valor_numerico precisa ser um número > 0 (ex.: 197.0)")
    for nome, txt in paginas.items():
        for m in sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", txt))):
            erros.append(f"{nome}: marcador sem valor {m}")
        if "<!--SE:" in txt or "<!--FIM:" in txt:
            erros.append(f"{nome}: marcador de bloco condicional mal fechado")
        n = txt.count(PENDENTE)
        if n:
            erros.append(f"{nome}: {n} campo(s) '{PENDENTE} ...]' pendente(s)")
    if rascunho:
        for x in erros:
            print("  aviso:", x)
        return True
    for x in erros:
        print("  ERRO:", x)
    return not erros


def main(args):
    rascunho = "--rascunho" in args
    arquivos = [a for a in args if not a.startswith("--")]
    if not arquivos:
        print(__doc__); return 2
    ok = True
    for arq in arquivos:
        cfg = json.loads(Path(arq).read_text(encoding="utf-8"))
        render = montar(cfg)
        paginas = {n: render((SRC / n).read_text(encoding="utf-8")) for n in PAGINAS}
        print(f"[{cfg['slug']}]")
        if not validar(cfg, paginas, rascunho):
            ok = False; continue
        destino = DIST / cfg["slug"]
        if destino.exists():
            shutil.rmtree(destino)
        shutil.copytree(SRC / "assets", destino / "assets")
        for n, txt in paginas.items():
            (destino / n).write_text(txt, encoding="utf-8")
        print(f"  ok -> {destino.relative_to(RAIZ)}/")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
