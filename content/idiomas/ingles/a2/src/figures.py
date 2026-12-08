"""Figuras SVG dos Simulados A2 Key (só Simulados usam figura; base herdada do A1, com figuras novas no fim). Padrão do projeto: traço e texto em currentColor,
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




# ───────────────────────── figuras novas do A2 (Listening Parte 1)
def sweater():
    return svg('<path d="M44 14 L22 24 L12 72 L24 74 L30 44 V88 H90 V44 L96 74 L108 72 L98 24 L76 14 Q60 26 44 14 Z"/>'
               '<path d="M30 80 H90 M38 80 V88 M52 80 V88 M68 80 V88 M82 80 V88"/>')


def calendar(day):
    """Folha de calendário com o dia da semana (MON, TUE…)."""
    return svg('<rect x="22" y="18" width="76" height="70" rx="6"/><line x1="22" y1="38" x2="98" y2="38"/>'
               '<line x1="42" y1="10" x2="42" y2="24"/><line x1="78" y1="10" x2="78" y2="24"/>'
               f'<text x="60" y="74" font-size="24" font-weight="bold" {TXT}>{day}</text>')


WHEEL = lambda x, y, r=7: f'<circle cx="{x}" cy="{y}" r="{r}"/>'


def transport(kind):
    if kind == "bus":
        return svg('<rect x="14" y="26" width="92" height="46" rx="6"/><path d="M22 34 H44 V50 H22 Z M50 34 H72 V50 H50 Z M78 34 H98 V50 H78 Z"/>'
                   + WHEEL(34, 76) + WHEEL(86, 76))
    if kind == "train":
        return svg('<path d="M20 70 V34 Q20 22 32 22 H98 V70 Z"/><path d="M30 32 H48 V48 H30 Z M56 32 H74 V48 H56 Z M80 32 H96 V48 H80 Z"/>'
                   '<line x1="8" y1="88" x2="112" y2="88"/>' + WHEEL(38, 76, 6) + WHEEL(82, 76, 6))
    if kind == "taxi":
        return svg('<path d="M12 70 V56 L28 54 L40 38 H80 L94 54 L108 56 V70 Z"/><path d="M44 42 H58 V54 H34 Z M62 42 H78 L88 54 H62 Z"/>'
                   '<rect x="48" y="24" width="24" height="12" rx="2" style="fill: var(--fig-accent)"/>' + WHEEL(34, 72) + WHEEL(86, 72))
    if kind == "bike":
        return svg(WHEEL(30, 66, 18) + WHEEL(90, 66, 18) + '<path d="M30 66 L50 40 H80 L90 66 M50 40 L62 66 L80 40 M46 32 H58 M80 40 L76 28 H86"/>')
    raise ValueError(kind)


def activity(kind):
    if kind == "bowling":
        pins = "".join(f'<path d="M{x} 86 Q{x - 7} 70 {x - 3} 58 Q{x - 6} 50 {x} 44 Q{x + 6} 50 {x + 3} 58 Q{x + 7} 70 {x} 86 Z"/>' for x in (70, 86, 102))
        return svg('<circle cx="34" cy="68" r="18"/><circle cx="30" cy="62" r="2"/><circle cx="38" cy="62" r="2"/><circle cx="34" cy="70" r="2"/>' + pins)
    if kind == "camping":
        return svg('<path d="M10 86 L60 18 L110 86 Z"/><path d="M60 18 V86 M48 86 L60 56 L72 86"/><line x1="4" y1="86" x2="116" y2="86"/>')
    if kind == "swimming":
        waves = "".join(f'<path d="M8 {y} Q22 {y - 8} 36 {y} T64 {y} T92 {y} T120 {y}"/>' for y in (66, 82))
        return svg('<circle cx="54" cy="44" r="10"/><path d="M66 50 Q84 30 100 40"/>' + waves)
    raise ValueError(kind)


def thing2(kind):
    if kind == "umbrella":
        return svg('<path d="M14 52 Q60 0 106 52 Q94 44 83 52 Q71 44 60 52 Q49 44 37 52 Q26 44 14 52 Z"/><path d="M60 52 V84 Q60 92 52 92 Q46 92 46 86"/>')
    if kind == "camera":
        return svg('<rect x="14" y="32" width="92" height="56" rx="7"/><path d="M40 32 L46 20 H74 L80 32"/><circle cx="60" cy="60" r="16"/>'
                   '<circle cx="60" cy="60" r="6" style="fill: var(--fig-accent)"/>')
    if kind == "backpack":
        return svg('<path d="M34 30 Q34 14 60 14 Q86 14 86 30 V92 H34 Z"/><path d="M46 14 Q46 6 60 6 Q74 6 74 14"/><rect x="44" y="56" width="32" height="24" rx="4"/>')
    raise ValueError(kind)
