#!/usr/bin/env python3
"""
Apuração financeira de vendas Hotmart no CPF (Método Alpha).

Lê o CSV de vendas exportado da Hotmart e calcula, por produto e por mês:
  - Receita Bruta
  - Reembolsos (reembolso + chargeback)
  - Taxas Hotmart e comissões (afiliados/coprodução)
  - IR Carnê-Leão Mensal (tabela progressiva mensal, com redutor da Lei 15.270/2025)
  - Reserva Adicional Ajuste Anual (diferença até a alíquota marginal, p/ quem tem outra renda tributável)
  - Reserva Total de IR = (1) + (2)
  - Lucro Líquido Real = líquido recebido - Reserva Total de IR

Uso rápido:
    python3 apuracao_hotmart.py vendas.csv
    python3 apuracao_hotmart.py vendas.csv --mes 2026-11 --saida relatorios/

Só usa a biblioteca padrão do Python 3.9+. Tudo roda local: nada é enviado para fora.
Não substitui contador: é uma estimativa para reservar caixa.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

PASTA_SCRIPT = Path(__file__).resolve().parent
CONFIG_PADRAO = PASTA_SCRIPT / "config_apuracao.json"
CENTAVO = Decimal("0.01")
ZERO = Decimal("0")


# --------------------------------------------------------------------------- utilidades

def normalizar(txt: str) -> str:
    """minúsculas, sem acento, sem espaços extras (para comparar nomes de colunas/status)."""
    txt = unicodedata.normalize("NFKD", str(txt)).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", txt).strip().lower()


def dinheiro(v: Decimal) -> Decimal:
    return v.quantize(CENTAVO, rounding=ROUND_HALF_UP)


def brl(v: Decimal) -> str:
    """Formata 1234.5 -> 'R$ 1.234,50'."""
    s = f"{dinheiro(v):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {s}"


def num_br(v: Decimal) -> str:
    """Número para CSV brasileiro (vírgula decimal, sem milhar)."""
    return f"{dinheiro(v):.2f}".replace(".", ",")


def parse_valor(bruto: str, decimal: str = "auto") -> Decimal:
    """Converte 'R$ 1.234,56', '1234.56', '1,234.56', '-97,00' em Decimal."""
    if bruto is None:
        return ZERO
    s = re.sub(r"[^\d,.\-]", "", str(bruto))
    if s in ("", "-", ".", ","):
        return ZERO
    if decimal == "virgula":
        s = s.replace(".", "").replace(",", ".")
    elif decimal == "ponto":
        s = s.replace(",", "")
    else:  # auto: o último separador que aparece é o decimal
        if "," in s and "." in s:
            if s.rfind(",") > s.rfind("."):
                s = s.replace(".", "").replace(",", ".")
            else:
                s = s.replace(",", "")
        elif "," in s:
            s = s.replace(".", "").replace(",", ".") if s.count(",") == 1 else s.replace(",", "")
        elif s.count(".") > 1:
            s = s.replace(".", "")
    try:
        return Decimal(s)
    except Exception:
        raise ValueError(f"valor monetário não reconhecido: {bruto!r}")


FORMATOS_DATA = (
    "%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%Y",
    "%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d",
    "%d-%m-%Y %H:%M:%S", "%d-%m-%Y",
)


def parse_mes(bruto: str) -> str:
    """Devolve 'AAAA-MM' a partir da data da venda."""
    s = (bruto or "").strip()
    if not s:
        raise ValueError("data vazia")
    s = re.sub(r"(\.\d+)?(Z|[+-]\d{2}:?\d{2})$", "", s)  # tira fuso/milissegundos
    for fmt in FORMATOS_DATA:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m")
        except ValueError:
            continue
    raise ValueError(f"data não reconhecida: {bruto!r}")


# --------------------------------------------------------------------------- imposto

def imposto_tabela(base: Decimal, tabela: dict) -> Decimal:
    """Aplica a tabela progressiva mensal: base * alíquota - parcela a deduzir."""
    if base <= 0:
        return ZERO
    for faixa in tabela["faixas"]:
        teto = faixa["ate"]
        if teto is None or base <= Decimal(str(teto)):
            ir = base * Decimal(str(faixa["aliquota"])) - Decimal(str(faixa["deducao"]))
            return max(ZERO, ir)
    return ZERO


def redutor_mensal(rendimentos: Decimal, imposto: Decimal, tabela: dict) -> Decimal:
    """Redução mensal da Lei 15.270/2025, limitada ao imposto calculado."""
    r = tabela.get("redutor") or {}
    if not r.get("ativo"):
        return ZERO
    if rendimentos <= Decimal(str(r["limite_isencao"])):
        reducao = Decimal(str(r["reducao_maxima"]))
    elif rendimentos <= Decimal(str(r["limite_final"])):
        reducao = Decimal(str(r["constante"])) - Decimal(str(r["coeficiente"])) * rendimentos
    else:
        reducao = ZERO
    return max(ZERO, min(imposto, reducao))


def calcular_imposto_mes(rend_hotmart: Decimal, cfg: dict) -> dict:
    """
    Imposto mensal do carnê-leão estimado.
    rendimentos = parte Hotmart + outros rendimentos do mês (config)
    base = rendimentos - (desconto simplificado OU deduções legais)
    imposto = tabela(base) - redutor(rendimentos)
    """
    tabela = cfg["tabela_irpf_mensal"]
    imp = cfg["imposto"]
    outros = Decimal(str(imp.get("outros_rendimentos_mensais", 0)))
    rendimentos = max(ZERO, rend_hotmart) + outros

    if imp.get("usar_desconto_simplificado", True):
        deducoes = min(rendimentos, Decimal(str(tabela["desconto_simplificado_mensal"])))
        tipo = "desconto simplificado"
    else:
        deducoes = sum((Decimal(str(v)) for v in imp.get("deducoes_mensais", {}).values()), ZERO)
        tipo = "deduções legais"

    base = max(ZERO, rendimentos - deducoes)
    ir_tabela = imposto_tabela(base, tabela)
    reducao = redutor_mensal(rendimentos, ir_tabela, tabela)
    ir_total = max(ZERO, ir_tabela - reducao)

    # rateia o imposto total só para a parcela Hotmart (proporcional aos rendimentos)
    parcela = (max(ZERO, rend_hotmart) / rendimentos) if rendimentos > 0 else ZERO
    ir_hotmart = ir_total * parcela

    return {
        "rendimentos": rendimentos, "outros": outros, "deducoes": deducoes, "tipo_deducao": tipo,
        "base": base, "ir_tabela": ir_tabela, "redutor": reducao,
        "ir_total": ir_total, "ir_hotmart": ir_hotmart,
        "aliquota_efetiva": (ir_total / rendimentos) if rendimentos > 0 else ZERO,
    }


def aliquota_marginal(cfg: dict) -> Decimal:
    """Alíquota marginal do ajuste anual, ou 0 se a reserva adicional estiver desligada."""
    aj = cfg.get("ajuste_anual") or {}
    if not aj.get("ativo", False):
        return ZERO
    return Decimal(str(aj.get("aliquota_marginal_ajuste_anual", "0.275")))


# --------------------------------------------------------------------------- leitura do CSV

def ler_texto(caminho: Path) -> str:
    dados = caminho.read_bytes()
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return dados.decode(enc)
        except UnicodeDecodeError:
            continue
    raise ValueError("não consegui decodificar o arquivo (tente salvar como UTF-8)")


def achar_colunas(cabecalho: list[str], apelidos: dict) -> dict:
    norm = {normalizar(c): c for c in cabecalho}
    mapa = {}
    for campo, nomes in apelidos.items():
        for nome in nomes:
            if normalizar(nome) in norm:
                mapa[campo] = norm[normalizar(nome)]
                break
    faltando = [c for c in ("produto", "status", "data", "valor") if c not in mapa]
    if faltando:
        raise SystemExit(
            "ERRO: colunas obrigatórias não encontradas: " + ", ".join(faltando)
            + "\nColunas do arquivo: " + " | ".join(cabecalho)
            + "\nAjuste os apelidos em config_apuracao.json > csv > colunas."
        )
    return mapa


def ler_vendas(caminho: Path, cfg: dict):
    ccsv = cfg["csv"]
    texto = ler_texto(caminho)
    sep = ccsv.get("separador", "auto")
    if sep == "auto":
        try:
            sep = csv.Sniffer().sniff(texto[:5000], delimiters=";,\t").delimiter
        except csv.Error:
            sep = ";"
    leitor = csv.DictReader(io.StringIO(texto), delimiter=sep)
    mapa = achar_colunas(leitor.fieldnames or [], ccsv["colunas"])

    efetivos = {normalizar(s) for s in ccsv["status_venda_efetiva"]}
    reemb = {normalizar(s) for s in ccsv["status_reembolso"]}
    dec = ccsv.get("decimal", "auto")

    vendas, ignorados, avisos = [], defaultdict(int), []
    for n, linha in enumerate(leitor, start=2):
        status = normalizar(linha.get(mapa["status"], ""))
        if status in efetivos:
            tipo = "efetiva"
        elif status in reemb:
            tipo = "reembolso"
        else:
            ignorados[linha.get(mapa["status"], "").strip() or "(vazio)"] += 1
            continue
        try:
            mes = parse_mes(linha.get(mapa["data"], ""))
            valor = abs(parse_valor(linha.get(mapa["valor"], ""), dec))
            taxa = abs(parse_valor(linha.get(mapa["taxa"], ""), dec)) if "taxa" in mapa else ZERO
            comissao = abs(parse_valor(linha.get(mapa["comissao"], ""), dec)) if "comissao" in mapa else ZERO
        except ValueError as e:
            avisos.append(f"linha {n}: {e} (ignorada)")
            continue
        moeda = (linha.get(mapa.get("moeda", ""), "") or "BRL").strip().upper()
        if moeda not in ("BRL", "R$", ""):
            avisos.append(f"linha {n}: moeda {moeda} somada sem conversão (confira)")
        vendas.append({
            "produto": (linha.get(mapa["produto"]) or "(sem nome)").strip(),
            "mes": mes, "tipo": tipo, "valor": valor, "taxa": taxa, "comissao": comissao,
        })
    if "taxa" not in mapa:
        avisos.append("coluna de taxa não encontrada: taxas = 0 (confira o CSV)")
    return vendas, dict(ignorados), avisos, mapa


# --------------------------------------------------------------------------- apuração

def apurar(vendas: list[dict], cfg: dict) -> tuple[list[dict], list[dict]]:
    """
    Regras (ver README):
      receita_bruta  = valor de toda venda paga (efetiva + reembolsada)
      reembolsos     = valor das vendas reembolsadas/chargeback
      taxas/comissão = só das vendas efetivas (supõe que a Hotmart estorna a taxa no reembolso)
      liquido_recebido = bruta - reembolsos - taxas - comissões
      ir_carne_leao  = imposto do mês rateado entre produtos pela base de cada um
      reserva_ajuste_anual = max(0, base * aliquota_marginal - ir_carne_leao)
      reserva_total_ir     = ir_carne_leao + reserva_ajuste_anual
      lucro_liquido  = liquido_recebido - reserva_total_ir
    """
    acc = defaultdict(lambda: defaultdict(lambda: ZERO))
    qtd = defaultdict(lambda: defaultdict(int))
    for v in vendas:
        k = (v["mes"], v["produto"])
        acc[k]["receita_bruta"] += v["valor"]
        if v["tipo"] == "reembolso":
            acc[k]["reembolsos"] += v["valor"]
            qtd[k]["reembolsos"] += 1
        else:
            acc[k]["taxas"] += v["taxa"]
            acc[k]["comissoes"] += v["comissao"]
            qtd[k]["vendas"] += 1

    base_tipo = cfg["imposto"].get("base_tributavel", "receita_menos_reembolsos")
    linhas = []
    for (mes, prod), a in acc.items():
        receita_liq = a["receita_bruta"] - a["reembolsos"]
        liquido = receita_liq - a["taxas"] - a["comissoes"]
        base = liquido if base_tipo == "liquido_recebido" else receita_liq
        linhas.append({
            "mes": mes, "produto": prod,
            "vendas": qtd[(mes, prod)]["vendas"], "qtd_reembolsos": qtd[(mes, prod)]["reembolsos"],
            "receita_bruta": a["receita_bruta"], "reembolsos": a["reembolsos"],
            "taxas": a["taxas"], "comissoes": a["comissoes"],
            "liquido_recebido": liquido, "base_ir": max(ZERO, base),
        })

    aliq_marg = aliquota_marginal(cfg)
    resumo = []
    for mes in sorted({l["mes"] for l in linhas}):
        do_mes = [l for l in linhas if l["mes"] == mes]
        base_mes = sum((l["base_ir"] for l in do_mes), ZERO)
        ir = calcular_imposto_mes(base_mes, cfg)
        for l in do_mes:
            share = (l["base_ir"] / base_mes) if base_mes > 0 else ZERO
            l["ir_carne_leao"] = ir["ir_hotmart"] * share
            # (2) diferença até a alíquota marginal, a pagar na Declaração de Ajuste Anual
            l["reserva_ajuste_anual"] = max(ZERO, l["base_ir"] * aliq_marg - l["ir_carne_leao"])
            # (3) reserva total usada no lucro
            l["reserva_total_ir"] = l["ir_carne_leao"] + l["reserva_ajuste_anual"]
            l["lucro_liquido"] = l["liquido_recebido"] - l["reserva_total_ir"]
        tot = lambda c: sum((l[c] for l in do_mes), ZERO)
        resumo.append({
            "mes": mes,
            "receita_bruta": tot("receita_bruta"), "reembolsos": tot("reembolsos"),
            "taxas": tot("taxas"), "comissoes": tot("comissoes"),
            "liquido_recebido": tot("liquido_recebido"),
            "base_hotmart": base_mes, **ir,
            "ir_carne_leao": tot("ir_carne_leao"),
            "aliquota_marginal": aliq_marg,
            "reserva_ajuste_anual": tot("reserva_ajuste_anual"),
            "reserva_total_ir": tot("reserva_total_ir"),
            "lucro_liquido": tot("lucro_liquido"),
        })
    linhas.sort(key=lambda l: (l["mes"], -l["receita_bruta"], l["produto"]))
    return linhas, resumo


# --------------------------------------------------------------------------- saídas

COLS_PROD = ["mes", "produto", "vendas", "qtd_reembolsos", "receita_bruta", "reembolsos",
             "taxas", "comissoes", "liquido_recebido", "base_ir", "ir_carne_leao", "reserva_ajuste_anual",
             "reserva_total_ir", "lucro_liquido"]
COLS_MES = ["mes", "receita_bruta", "reembolsos", "taxas", "comissoes", "liquido_recebido",
            "outros", "rendimentos", "tipo_deducao", "deducoes", "base", "ir_tabela", "redutor",
            "ir_total", "ir_hotmart", "aliquota_efetiva", "ir_carne_leao", "aliquota_marginal",
            "reserva_ajuste_anual", "reserva_total_ir", "lucro_liquido"]


def salvar_csv(caminho: Path, linhas: list[dict], colunas: list[str]):
    with caminho.open("w", newline="", encoding="utf-8-sig") as f:  # BOM: abre certo no Excel
        w = csv.writer(f, delimiter=";")
        w.writerow(colunas)
        for l in linhas:
            linha = []
            for c in colunas:
                v = l[c]
                if c in ("aliquota_efetiva", "aliquota_marginal"):
                    linha.append(f"{(v * 100):.2f}".replace(".", ",") + "%")
                elif isinstance(v, Decimal):
                    linha.append(num_br(v))
                else:
                    linha.append(v)
            w.writerow(linha)


def gerar_markdown(linhas, resumo, cfg, origem: str, ignorados, avisos) -> str:
    aliq = aliquota_marginal(cfg)
    ajuste = (f"Reserva adicional do ajuste anual: alíquota marginal {aliq * 100:.1f}%."
              if aliq > 0 else "Reserva adicional do ajuste anual: desativada.")
    out = [f"# Apuração Hotmart (CPF): {origem}", "",
           f"Gerado em {datetime.now():%d/%m/%Y %H:%M}. Base do imposto: "
           f"`{cfg['imposto'].get('base_tributavel')}`. {ajuste} "
           "Estimativa para reserva de caixa; confirme com contador.", ""]
    for r in resumo:
        out += [f"## {r['mes']}", "",
                "| Produto | Vendas | Receita Bruta | Reembolsos | Taxas | Comissões | (1) IR Carnê-Leão | (2) Reserva Ajuste Anual | (3) Reserva Total IR | Lucro Líquido Real |",
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
        for l in (l for l in linhas if l["mes"] == r["mes"]):
            out.append(f"| {l['produto']} | {l['vendas']} | {brl(l['receita_bruta'])} | {brl(l['reembolsos'])} | "
                       f"{brl(l['taxas'])} | {brl(l['comissoes'])} | {brl(l['ir_carne_leao'])} | {brl(l['reserva_ajuste_anual'])} | "
                       f"{brl(l['reserva_total_ir'])} | {brl(l['lucro_liquido'])} |")
        out.append(f"| **Total** | | **{brl(r['receita_bruta'])}** | **{brl(r['reembolsos'])}** | **{brl(r['taxas'])}** | "
                   f"**{brl(r['comissoes'])}** | **{brl(r['ir_carne_leao'])}** | **{brl(r['reserva_ajuste_anual'])}** | "
                   f"**{brl(r['reserva_total_ir'])}** | **{brl(r['lucro_liquido'])}** |")
        out += ["", f"Carnê-leão do mês: rendimentos {brl(r['rendimentos'])} (outros: {brl(r['outros'])}), "
                    f"{r['tipo_deducao']} {brl(r['deducoes'])}, base {brl(r['base'])}, IR pela tabela {brl(r['ir_tabela'])}, "
                    f"redutor {brl(r['redutor'])}, **IR a pagar {brl(r['ir_total'])}** "
                    f"(alíquota efetiva {r['aliquota_efetiva'] * 100:.2f}%). DARF vence no último dia útil do mês seguinte.", "",
                f"Ajuste anual: base Hotmart {brl(r['base_hotmart'])} × {r['aliquota_marginal'] * 100:.1f}% "
                f"− carnê-leão {brl(r['ir_carne_leao'])} = **reserva adicional {brl(r['reserva_ajuste_anual'])}** "
                f"(guardar até a declaração; não entra no DARF mensal). "
                f"**Reserva Total de IR do mês: {brl(r['reserva_total_ir'])}.**", ""]
    if ignorados:
        out += ["### Linhas ignoradas por status", ""] + [f"- {s}: {n}" for s, n in sorted(ignorados.items())] + [""]
    if avisos:
        out += ["### Avisos", ""] + [f"- {a}" for a in avisos] + [""]
    return "\n".join(out)


def imprimir(linhas, resumo):
    for r in resumo:
        print(f"\n=== {r['mes']} ===")
        print(f"{'Produto':<28}{'Bruta':>14}{'Reemb.':>12}{'Taxas+Com.':>13}{'(1)IR C-Leão':>14}"
              f"{'(2)Aj.Anual':>13}{'(3)Total IR':>13}{'Lucro Real':>14}")
        for l in (l for l in linhas if l["mes"] == r["mes"]):
            print(f"{l['produto'][:27]:<28}{brl(l['receita_bruta']):>14}{brl(l['reembolsos']):>12}"
                  f"{brl(l['taxas'] + l['comissoes']):>13}{brl(l['ir_carne_leao']):>14}"
                  f"{brl(l['reserva_ajuste_anual']):>13}{brl(l['reserva_total_ir']):>13}{brl(l['lucro_liquido']):>14}")
        print(f"{'TOTAL':<28}{brl(r['receita_bruta']):>14}{brl(r['reembolsos']):>12}"
              f"{brl(r['taxas'] + r['comissoes']):>13}{brl(r['ir_carne_leao']):>14}"
              f"{brl(r['reserva_ajuste_anual']):>13}{brl(r['reserva_total_ir']):>13}{brl(r['lucro_liquido']):>14}")
        print(f"  (1) Carnê-leão: base {brl(r['base'])} | IR tabela {brl(r['ir_tabela'])} | redutor {brl(r['redutor'])}"
              f" | DARF do mês {brl(r['ir_total'])} ({r['aliquota_efetiva'] * 100:.2f}%)")
        print(f"  (2) Ajuste anual: {brl(r['base_hotmart'])} x {r['aliquota_marginal'] * 100:.1f}% - (1)"
              f" = {brl(r['reserva_ajuste_anual'])}  |  (3) Reserva total: {brl(r['reserva_total_ir'])}")


# --------------------------------------------------------------------------- main

def main(argv=None):
    p = argparse.ArgumentParser(description="Apuração de vendas Hotmart no CPF (receita, taxas, reembolsos, IR, lucro).")
    p.add_argument("csv", type=Path, help="CSV de vendas exportado da Hotmart")
    p.add_argument("--config", type=Path, default=CONFIG_PADRAO, help="arquivo JSON de configuração")
    p.add_argument("--mes", help="filtra um mês (AAAA-MM)")
    p.add_argument("--saida", type=Path, help="pasta para salvar CSVs e relatório .md (padrão: ao lado do CSV)")
    p.add_argument("--outros-rendimentos", type=str,
                   help="outros rendimentos tributáveis do mês para o carnê-leão (sobrepõe o config)")
    p.add_argument("--aliquota-marginal", type=str,
                   help="alíquota marginal do ajuste anual (ex.: 0.275 ou 27,5); sobrepõe o config")
    p.add_argument("--sem-ajuste-anual", action="store_true",
                   help="desliga a Reserva Adicional do Ajuste Anual")
    a = p.parse_args(argv)

    cfg = json.loads(a.config.read_text(encoding="utf-8"))
    if a.outros_rendimentos is not None:
        cfg["imposto"]["outros_rendimentos_mensais"] = str(parse_valor(a.outros_rendimentos))

    aj = cfg.setdefault("ajuste_anual", {"ativo": False, "aliquota_marginal_ajuste_anual": 0.275})
    if a.aliquota_marginal is not None:
        v = parse_valor(a.aliquota_marginal)
        aj["aliquota_marginal_ajuste_anual"] = str(v / 100 if v > 1 else v)
        aj["ativo"] = True
    if a.sem_ajuste_anual:
        aj["ativo"] = False

    vendas, ignorados, avisos, mapa = ler_vendas(a.csv, cfg)
    if a.mes:
        vendas = [v for v in vendas if v["mes"] == a.mes]
    if not vendas:
        sys.exit("Nenhuma venda aprovada/reembolsada encontrada (confira status, datas e --mes).")

    linhas, resumo = apurar(vendas, cfg)
    imprimir(linhas, resumo)

    pasta = a.saida or a.csv.resolve().parent
    pasta.mkdir(parents=True, exist_ok=True)
    sufixo = a.mes or "completo"
    salvar_csv(pasta / f"apuracao_produtos_{sufixo}.csv", linhas, COLS_PROD)
    salvar_csv(pasta / f"apuracao_mensal_{sufixo}.csv", resumo, COLS_MES)
    (pasta / f"apuracao_{sufixo}.md").write_text(
        gerar_markdown(linhas, resumo, cfg, a.csv.name, ignorados, avisos), encoding="utf-8")

    print(f"\nColunas usadas: {mapa}")
    if ignorados:
        print("Ignoradas por status: " + ", ".join(f"{s}={n}" for s, n in ignorados.items()))
    for av in avisos:
        print("AVISO:", av)
    print(f"Relatórios salvos em {pasta}/ (apuracao_*_{sufixo}.*)")


if __name__ == "__main__":
    main()
