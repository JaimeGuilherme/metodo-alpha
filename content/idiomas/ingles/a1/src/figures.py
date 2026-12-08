"""Figuras SVG dos Simulados (só Simulados usam figura). Padrão do projeto: traço e texto em currentColor,
destaque em var(--fig-accent), sem fundo, sem bitmap, sem fonte embutida, com viewBox, meta ≤ 5 KB."""
import math

STROKE = 'fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
TXT = 'fill="currentColor" stroke="none" font-family="sans-serif" text-anchor="middle"'


def svg(body, w=120, h=100):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><g {STROKE}>{body}</g></svg>\n'


def clock(h, m):
    cx, cy, r = 60, 50, 40
    ticks = "".join(
        f'<line x1="{cx + (r - 6) * math.sin(math.radians(a)):.1f}" y1="{cy - (r - 6) * math.cos(math.radians(a)):.1f}" '
        f'x2="{cx + r * math.sin(math.radians(a)):.1f}" y2="{cy - r * math.cos(math.radians(a)):.1f}"/>' for a in range(0, 360, 30))
    ha, ma = math.radians(((h % 12) + m / 60) * 30), math.radians(m * 6)
    hand = lambda a, l: f'<line x1="{cx}" y1="{cy}" x2="{cx + l * math.sin(a):.1f}" y2="{cy - l * math.cos(a):.1f}"/>'
    return svg(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>{ticks}{hand(ha, 20)}{hand(ma, 31)}'
               f'<circle cx="{cx}" cy="{cy}" r="2.5" style="fill: var(--fig-accent)"/>')


def tag(text):
    return svg('<path d="M14 30 H84 L106 50 L84 70 H14 Z"/><circle cx="92" cy="50" r="3.5"/>'
               f'<text x="50" y="58" font-size="22" {TXT}>{text}</text>')


CLOUD = '<path d="M30 62 Q22 62 22 52 Q22 42 33 43 Q36 30 50 30 Q63 30 67 41 Q80 38 84 49 Q94 50 94 58 Q94 64 86 64 H32"/>'


def weather(kind):
    if kind == "sun":
        rays = "".join(f'<line x1="{60 + 22 * math.cos(math.radians(a)):.1f}" y1="{50 + 22 * math.sin(math.radians(a)):.1f}" '
                       f'x2="{60 + 32 * math.cos(math.radians(a)):.1f}" y2="{50 + 32 * math.sin(math.radians(a)):.1f}"/>' for a in range(0, 360, 45))
        return svg(f'<circle cx="60" cy="50" r="15" style="fill: var(--fig-accent)"/>{rays}')
    if kind == "rain":
        return svg(CLOUD + "".join(f'<line x1="{x}" y1="72" x2="{x - 5}" y2="86"/>' for x in (40, 56, 72, 88)))
    if kind == "snow":
        flakes = ""
        for x, y in ((40, 78), (60, 84), (80, 78)):
            flakes += (f'<line x1="{x - 5}" y1="{y}" x2="{x + 5}" y2="{y}"/><line x1="{x}" y1="{y - 5}" x2="{x}" y2="{y + 5}"/>'
                       f'<line x1="{x - 3.5}" y1="{y - 3.5}" x2="{x + 3.5}" y2="{y + 3.5}"/><line x1="{x - 3.5}" y1="{y + 3.5}" x2="{x + 3.5}" y2="{y - 3.5}"/>')
        return svg(CLOUD + flakes)
    raise ValueError(kind)


def person(hair, glasses=False):
    body = '<circle cx="60" cy="36" r="15"/><path d="M32 96 Q32 62 60 62 Q88 62 88 96"/>'
    if hair == "short":
        body += '<path d="M45 33 Q46 16 60 16 Q74 16 75 33" stroke-width="5"/>'
    else:
        body += '<path d="M45 34 Q45 16 60 16 Q75 16 75 34 L78 64 M45 34 L42 64" stroke-width="5"/>'
    if glasses:
        body += '<circle cx="54" cy="38" r="4.5"/><circle cx="66" cy="38" r="4.5"/><line x1="58.5" y1="38" x2="61.5" y2="38"/>'
    return svg(body)


def clothes(kind):
    if kind == "dress":
        return svg('<path d="M48 14 L52 26 L45 42 L30 90 H90 L75 42 L68 26 L72 14"/><path d="M52 26 H68"/>')
    if kind == "shoes":
        return svg('<path d="M14 70 V50 H34 Q38 62 54 64 Q58 66 58 72 H14 Z"/><path d="M62 70 V50 H82 Q86 62 102 64 Q106 66 106 72 H62 Z"/>')
    if kind == "coat":
        return svg('<path d="M44 12 L22 22 L12 70 L24 72 L30 42 V92 H90 V42 L96 72 L108 70 L98 22 L76 12 L60 30 Z"/><line x1="60" y1="30" x2="60" y2="92"/>'
                   '<circle cx="66" cy="46" r="2"/><circle cx="66" cy="62" r="2"/><circle cx="66" cy="78" r="2"/>')
    raise ValueError(kind)


def thing(kind):
    if kind == "keys":
        return svg('<circle cx="36" cy="50" r="14"/><line x1="50" y1="50" x2="98" y2="50"/><path d="M84 50 V62 M94 50 V60"/>'
                   '<circle cx="36" cy="50" r="5" style="fill: var(--fig-accent)"/>')
    if kind == "wallet":
        return svg('<rect x="20" y="28" width="80" height="50" rx="6"/><path d="M70 44 H100 V62 H70 Z"/><circle cx="78" cy="53" r="3"/>')
    if kind == "phone":
        return svg('<rect x="40" y="10" width="40" height="80" rx="7"/><line x1="54" y1="18" x2="66" y2="18"/><circle cx="60" cy="80" r="3.5"/>')
    raise ValueError(kind)


def marker(n, x, y):
    return (f'<circle cx="{x}" cy="{y}" r="10" style="fill: var(--fig-muted)"/>'
            f'<text x="{x}" y="{y + 5}" font-size="13" font-weight="bold" {TXT}>{n}</text>')


def room():
    """Sala numerada (Simulado 1, Listening Parte 4): 1 na mesa, 2 debaixo da mesa, 3 ao lado do sofá,
    4 na estante, 5 na frente da porta, 6 no sofá."""
    body = (
        '<line x1="5" y1="172" x2="295" y2="172"/>'
        '<path d="M22 50 H92 M30 50 V58 M84 50 V58"/>'                                  # estante
        '<path d="M20 172 V128 Q20 120 28 120 H112 Q120 120 120 128 V172 M20 140 H120"/>'  # sofá
        '<rect x="150" y="26" width="50" height="46"/><path d="M175 26 V72 M150 49 H200"/>'  # janela
        '<path d="M148 124 H232 M156 124 V172 M224 124 V172"/>'                            # mesa
        '<rect x="246" y="62" width="42" height="110"/><circle cx="280" cy="118" r="2.5"/>'  # porta
    )
    body += marker(1, 190, 112) + marker(2, 190, 156) + marker(3, 134, 156) + marker(4, 57, 38) + marker(5, 267, 188) + marker(6, 70, 108)
    return svg(body, 300, 200)


def street_map():
    """Mapa numerado (Simulado 2, Listening Parte 4): Main Street (horizontal) × Clark Street (vertical)."""
    def bld(x, y, label=None, n=None):
        s = f'<rect x="{x}" y="{y}" width="40" height="40" rx="3"/>'
        if label:
            s += f'<text x="{x + 20}" y="{y + 25}" font-size="8" {TXT}>{label}</text>'
        if n:
            s += marker(n, x + 20, y + 20)
        return s
    body = ('<path d="M5 88 H145 M175 88 H295 M5 112 H145 M175 112 H295 M145 5 V88 M175 5 V88 M145 112 V195 M175 112 V195"/>'
            f'<text x="72" y="104" font-size="10" {TXT}>Main Street</text>'
            f'<text x="160" y="160" font-size="10" {TXT} transform="rotate(-90 160 160)">Clark Street</text>')
    # quadrante de cima: 3 · BANK · 1 (esquina) | 2 (esquina) · PARK · 6
    body += bld(12, 40, n=3) + bld(56, 40, label="BANK") + bld(100, 40, n=1)
    body += bld(180, 40, n=2) + bld(224, 40, label="PARK")
    body += '<rect x="268" y="40" width="26" height="40" rx="3"/>' + marker(6, 281, 60)  # 6: estreito, no fim da quadra
    # quadrante de baixo: 5 · CAFÉ · 4 (esquina) | LIBRARY · STATION
    body += bld(12, 120, n=5) + bld(56, 120, label="CAFÉ") + bld(100, 120, n=4)
    body += bld(180, 120, label="LIBRARY") + bld(224, 120, label="STATION")
    return svg(body, 300, 200)
