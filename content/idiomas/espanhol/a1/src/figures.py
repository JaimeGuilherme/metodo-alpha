"""Figuras SVG dos Simulados no formato do DELE A1 — desenhadas por código (sem bitmap, sem fonte embutida).

Padrão da seção 12 do ARQUITETURA-CORE.md: viewBox 0 0 120 120, traço e texto em currentColor, destaque em
var(--fig-accent), secundário em var(--fig-muted), sem fundo, até 5 KB, com descrição (alt) em português.
FIGURES[chave] = (corpo SVG, alt). O build grava cada uma como exams/mock/figures/<simulado>-<chave>.svg.
"""
import math

ACC = 'style="fill:var(--fig-accent)"'
MUT = 'style="fill:var(--fig-muted)"'
ACC_STROKE = 'style="stroke:var(--fig-accent)"'
INK = 'fill="currentColor" stroke="none"'


def svg(body: str) -> str:
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" fill="none" stroke="currentColor" '
            'stroke-width="3" stroke-linecap="round" stroke-linejoin="round">' + body + '</svg>\n')


def text(x, y, s, size=12, weight="bold"):
    return (f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="middle" {INK}>{s}</text>')


def clock(h: int, m: int) -> str:
    out = ['<circle cx="60" cy="60" r="48" stroke-width="4"/>']
    for i in range(12):
        a = math.radians(i * 30)
        r1 = 38 if i % 3 else 34
        out.append(f'<line x1="{60 + r1 * math.sin(a):.1f}" y1="{60 - r1 * math.cos(a):.1f}" '
                   f'x2="{60 + 43 * math.sin(a):.1f}" y2="{60 - 43 * math.cos(a):.1f}"/>')
    for n, (x, y) in {12: (60, 31), 3: (90, 64), 6: (60, 96), 9: (30, 64)}.items():
        out.append(text(x, y, n, 11))
    ah = math.radians((h % 12) * 30 + m * 0.5)
    am = math.radians(m * 6)
    out.append(f'<line x1="60" y1="60" x2="{60 + 22 * math.sin(ah):.1f}" y2="{60 - 22 * math.cos(ah):.1f}" stroke-width="6"/>')
    out.append(f'<line x1="60" y1="60" x2="{60 + 36 * math.sin(am):.1f}" y2="{60 - 36 * math.cos(am):.1f}" '
               f'stroke-width="4" {ACC_STROKE}/>')
    out.append(f'<circle cx="60" cy="60" r="4" {INK}/>')
    return "".join(out)


CLOUD = 'M30 70 Q16 70 16 57 Q16 44 32 44 Q34 28 54 28 Q70 28 74 41 Q80 35 90 39 Q104 43 102 57 Q102 70 88 70 Z'


def cloud(dy=0, extra=""):
    return f'<path d="{CLOUD}" transform="translate(0 {dy})" {MUT}/>{extra}'


def person(highlight: str) -> str:
    head = f'<circle cx="60" cy="20" r="12" {ACC if highlight == "head" else ""}/>'
    body = '<rect x="44" y="36" width="32" height="42" rx="9"/>'
    belly = f'<ellipse cx="60" cy="62" rx="10" ry="8" {ACC}/>' if highlight == "belly" else ""
    arms = '<path d="M44 44 L30 76 M76 44 L90 76" stroke-width="6"/>'
    left_leg = '<path d="M52 78 L48 112" stroke-width="7"/>'
    right_leg = (f'<path d="M68 78 L72 112" stroke-width="10" {ACC_STROKE}/>' if highlight == "leg"
                 else '<path d="M68 78 L72 112" stroke-width="7"/>')
    marks = {"head": "M82 8 L90 4 M84 18 L94 18 M82 28 L90 32",
             "belly": "M84 56 L94 52 M86 64 L96 64 M84 72 L94 76",
             "leg": "M80 94 L90 90 M82 102 L92 102 M80 110 L90 114"}[highlight]
    return head + body + belly + arms + left_leg + right_leg + f'<path d="{marks}" stroke-width="2.5" {ACC_STROKE}/>'


def apple(cx, cy, k):
    p = (f"M{cx} {cy - 16 * k} C{cx - 10 * k} {cy - 26 * k} {cx - 30 * k} {cy - 22 * k} {cx - 30 * k} {cy} "
         f"C{cx - 30 * k} {cy + 24 * k} {cx - 14 * k} {cy + 34 * k} {cx} {cy + 28 * k} "
         f"C{cx + 14 * k} {cy + 34 * k} {cx + 30 * k} {cy + 24 * k} {cx + 30 * k} {cy} "
         f"C{cx + 30 * k} {cy - 22 * k} {cx + 10 * k} {cy - 26 * k} {cx} {cy - 16 * k} Z")
    leaf = (f"M{cx + 2 * k} {cy - 22 * k} Q{cx + 14 * k} {cy - 36 * k} {cx + 24 * k} {cy - 30 * k} "
            f"Q{cx + 14 * k} {cy - 18 * k} {cx + 2 * k} {cy - 22 * k} Z")
    return (f'<path d="{p}" {ACC}/><path d="M{cx} {cy - 16 * k} Q{cx - 2 * k} {cy - 30 * k} {cx + 4 * k} '
            f'{cy - 38 * k}"/><path d="{leaf}" {MUT}/>')


def orange(cx, cy, r, leaf=True):
    dots = "".join(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="1.3" {INK}/>'
                   for dx, dy in ((-r * .4, -r * .2), (r * .3, -r * .35), (r * .1, r * .3), (-r * .3, r * .45), (r * .5, r * .2)))
    lf = (f'<path d="M{cx} {cy - r} Q{cx + 8} {cy - r - 12} {cx + 18} {cy - r - 8} Q{cx + 10} {cy - r + 2} {cx} {cy - r} Z" {MUT}/>'
          if leaf else "")
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" {ACC}/>{dots}{lf}'


def tomato(cx, cy, rx, ry):
    star = " ".join(f"M{cx} {cy - ry + 2} L{cx + 12 * math.cos(a):.1f} {cy - ry + 2 + 6 * math.sin(a):.1f}"
                    for a in (math.radians(d) for d in (-160, -110, -70, -20, 90)))
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" {ACC}/>'
            f'<path d="{star}" stroke-width="3.5"/><path d="M{cx} {cy - ry + 2} L{cx + 2} {cy - ry - 8}"/>')


def cup(liquid_accent: bool):
    return (f'<path d="M26 50 L86 50 L80 92 Q78 102 68 102 L44 102 Q34 102 32 92 Z"/>'
            f'<path d="M30 58 L82 58 L80 70 L32 70 Z" {ACC if liquid_accent else MUT} stroke="none"/>'
            '<path d="M85 60 Q104 60 102 74 Q100 88 80 86"/><path d="M14 108 L98 108"/>')


def tshirt(extra=""):
    return ('<path d="M38 24 L50 18 Q60 30 70 18 L82 24 L104 42 L94 58 L84 52 L84 106 L36 106 L36 52 L26 58 L16 42 Z" '
            f'{ACC}/><path d="M50 18 Q60 30 70 18"/>{extra}')


def umbrella_open():
    return (f'<path d="M12 62 Q60 0 108 62 Q96 54 84 62 Q72 54 60 62 Q48 54 36 62 Q24 54 12 62 Z" {ACC}/>'
            '<path d="M60 14 L60 8 M60 62 L60 100 Q60 112 50 112 Q42 112 42 104"/>'
            '<path d="M36 62 Q46 30 60 18 M84 62 Q74 30 60 18" stroke-width="2"/>')


def car():
    return (f'<path d="M12 82 L16 64 L36 58 L48 42 L82 42 L96 58 L108 64 L108 82 Z" {ACC}/>'
            f'<path d="M52 47 L66 47 L66 58 L44 58 Z M70 47 L80 47 L90 58 L70 58 Z" {MUT}/>'
            '<circle cx="36" cy="84" r="11"/><circle cx="88" cy="84" r="11"/>'
            f'<circle cx="36" cy="84" r="4" {INK}/><circle cx="88" cy="84" r="4" {INK}/>')


def building_map(main_x, neighbor_x=None, neighbor=None, park=False):
    """Mapa simples: prédios em cima, rua no meio e, embaixo, o parque. O banco fica em destaque."""
    out = ['<path d="M2 58 L118 58 M2 76 L118 76" stroke-width="2"/>',
           '<path d="M8 67 L20 67 M32 67 L44 67 M56 67 L68 67 M80 67 L92 67 M104 67 L116 67" stroke-width="2"/>',
           f'<rect x="{main_x}" y="8" width="50" height="44" rx="3" {ACC}/>',
           text(main_x + 25, 20, "BANCO", 8), text(main_x + 25, 44, "€", 18)]
    if neighbor == "farmacia":
        out += [f'<rect x="{neighbor_x}" y="8" width="50" height="44" rx="3"/>', text(neighbor_x + 25, 20, "FARMACIA", 7),
                f'<path d="M{neighbor_x + 25} 27 L{neighbor_x + 25} 45 M{neighbor_x + 16} 36 L{neighbor_x + 34} 36" stroke-width="6"/>']
    if neighbor == "super":
        x = neighbor_x
        out += [f'<rect x="{x}" y="8" width="50" height="44" rx="3"/>', text(x + 25, 20, "SUPERMERCADO", 5.5),
                f'<path d="M{x + 13} 28 L{x + 17} 28 L{x + 21} 41 L{x + 35} 41 L{x + 37} 31 L{x + 19} 31"/>',
                f'<circle cx="{x + 22}" cy="46" r="2" {INK}/><circle cx="{x + 33}" cy="46" r="2" {INK}/>']
    if park:
        cx = main_x + 25
        out += [f'<path d="M{cx - 34} 106 L{cx + 34} 106" stroke-width="2"/>']
        for dx in (-22, 0, 22):
            out += [f'<circle cx="{cx + dx}" cy="91" r="8" {MUT}/>', f'<path d="M{cx + dx} 99 L{cx + dx} 106"/>']
        out.append(text(cx, 117, "PARQUE", 8))
    return "".join(out)


SHOE = ('<path d="M8 70 L8 50 Q8 42 18 42 L38 44 Q50 52 64 54 Q92 58 98 72 L98 80 L8 80 Z"/>'
        '<path d="M8 80 L98 80 L98 86 L8 86 Z"/>')


def calendar(day: str):
    return ('<rect x="20" y="20" width="80" height="88" rx="6"/>'
            f'<path d="M20 26 Q20 20 26 20 L94 20 Q100 20 100 26 L100 42 L20 42 Z" {ACC}/>'
            '<path d="M40 12 L40 28 M80 12 L80 28" stroke-width="5"/>' + text(60, 82, day, 15))


FIGURES = {
    # ── Simulado #1 ──
    "abrigo": ('<path d="M40 22 L52 16 L60 28 L68 16 L80 22 L98 36 L92 62 L82 58 L82 106 L38 106 L38 58 L28 62 L22 36 Z" '
               f'{ACC}/><path d="M52 16 L60 42 L68 16 M60 42 L60 106 M44 84 L54 84 M66 84 L76 84"/>'
               f'<circle cx="65" cy="54" r="2.5" {INK}/><circle cx="65" cy="68" r="2.5" {INK}/>'
               f'<circle cx="65" cy="96" r="2.5" {INK}/>', "Um casaco comprido de inverno"),
    "paraguas": (umbrella_open(), "Um guarda-chuva aberto"),
    "gafas": (f'<rect x="16" y="46" width="38" height="30" rx="11" {MUT}/><rect x="66" y="46" width="38" height="30" rx="11" {MUT}/>'
              '<path d="M54 56 Q60 50 66 56 M16 54 L6 46 M104 54 L114 46"/>', "Um par de óculos"),
    "naranjas": (orange(38, 80, 24) + orange(84, 80, 24, False) + orange(60, 48, 22), "Três laranjas"),
    "manzanas": (apple(38, 70, 0.9) + apple(84, 74, 0.8), "Duas maçãs"),
    "tomates": (tomato(38, 76, 26, 22) + tomato(86, 74, 22, 19), "Dois tomates"),
    "reloj-1015": (clock(10, 15), "Um relógio marcando 10h15"),
    "reloj-0900": (clock(9, 0), "Um relógio marcando 9h"),
    "reloj-1000": (clock(10, 0), "Um relógio marcando 10h"),
    "nublado-viento": (cloud(-12, '<path d="M14 80 L70 80 Q82 80 82 72 M24 92 L88 92 Q100 92 100 84 M10 104 L60 104 Q72 104 72 112" '
                                  f'{ACC_STROKE}/>'), "Uma nuvem e linhas de vento"),
    "sol": (f'<circle cx="60" cy="60" r="22" {ACC}/>' + "".join(
        f'<line x1="{60 + 30 * math.cos(math.radians(a)):.1f}" y1="{60 + 30 * math.sin(math.radians(a)):.1f}" '
        f'x2="{60 + 44 * math.cos(math.radians(a)):.1f}" y2="{60 + 44 * math.sin(math.radians(a)):.1f}"/>'
        for a in range(0, 360, 45)), "Um sol"),
    "lluvia": (cloud(-10, '<path d="M34 76 L28 92 M54 76 L48 92 M74 76 L68 92 M44 96 L38 112 M64 96 L58 112 M84 96 L78 112" '
                          f'stroke-width="4" {ACC_STROKE}/>'), "Uma nuvem com chuva"),
    "pierna": (person("leg"), "Uma pessoa com uma das pernas em destaque"),
    "cabeza": (person("head"), "Uma pessoa com a cabeça em destaque"),
    "estomago": (person("belly"), "Uma pessoa com a barriga em destaque"),
    "a-pie": (f'<circle cx="64" cy="18" r="10" {ACC}/><path d="M62 30 L58 66 M61 38 L78 54 M61 38 L44 54" stroke-width="6"/>'
              '<path d="M58 66 L74 88 L80 106 M58 66 L48 90 L34 102" stroke-width="7"/><path d="M14 112 L106 112"/>',
              "Uma pessoa caminhando"),
    "coche": (car(), "Um carro"),
    "metro": ('<path d="M12 112 L12 54 Q12 10 60 10 Q108 10 108 54 L108 112"/>'
              f'<rect x="32" y="30" width="56" height="70" rx="12" {ACC}/><rect x="40" y="40" width="40" height="24" rx="4" {MUT}/>'
              f'<circle cx="46" cy="82" r="5" {INK}/><circle cx="74" cy="82" r="5" {INK}/><path d="M26 112 L94 112"/>'
              + text(60, 27, "M", 14), "Um trem de metrô saindo do túnel"),
    "caja-naranjas": (orange(36, 52, 16, False) + orange(64, 48, 17) + orange(90, 54, 15, False)
                      + '<rect x="16" y="64" width="88" height="42" rx="3"/><path d="M16 78 L104 78 M16 92 L104 92"/>',
                      "Uma caixa cheia de laranjas"),
    "autobus": (f'<rect x="8" y="30" width="104" height="58" rx="10" {ACC}/>'
                + "".join(f'<rect x="{x}" y="40" width="18" height="18" rx="3" {MUT}/>' for x in (16, 40, 64))
                + f'<rect x="88" y="40" width="16" height="40" rx="3" {MUT}/>'
                '<circle cx="32" cy="90" r="10"/><circle cx="88" cy="90" r="10"/>'
                f'<circle cx="32" cy="90" r="4" {INK}/><circle cx="88" cy="90" r="4" {INK}/>', "Um ônibus"),
    "museo": (f'<path d="M12 44 L60 14 L108 44 Z" {ACC}/><rect x="16" y="44" width="88" height="8"/>'
              + "".join(f'<rect x="{x}" y="56" width="10" height="34"/>' for x in (24, 44, 66, 86))
              + '<rect x="14" y="92" width="92" height="8"/><rect x="8" y="102" width="104" height="8"/>',
              "Um museu com colunas"),
    "tren": (f'<path d="M8 44 L84 44 Q108 44 112 74 L112 84 L8 84 Z" {ACC}/>'
             + "".join(f'<rect x="{x}" y="52" width="16" height="14" rx="2" {MUT}/>' for x in (16, 40, 64))
             + f'<path d="M88 52 Q100 54 104 66 L88 66 Z" {MUT}/>'
             + "".join(f'<circle cx="{x}" cy="90" r="6"/>' for x in (24, 46, 74, 96))
             + '<path d="M4 100 L116 100"/>', "Um trem"),
    "balon": ('<circle cx="60" cy="60" r="44" stroke-width="4"/>'
              f'<path d="M60 44 L75 55 L69 73 L51 73 L45 55 Z" {ACC}/>'
              '<path d="M60 44 L60 18 M75 55 L99 46 M69 73 L84 94 M51 73 L36 94 M45 55 L21 46"/>'
              f'<path d="M52 16 L68 16 L72 24 L60 18 L48 24 Z" {INK}/>', "Uma bola de futebol"),
    "farmacia": ('<rect x="20" y="44" width="80" height="64" rx="3"/><path d="M14 44 L106 44"/>'
                 '<rect x="50" y="78" width="20" height="30"/><rect x="28" y="56" width="16" height="16"/><rect x="76" y="56" width="16" height="16"/>'
                 f'<path d="M54 8 L66 8 L66 18 L76 18 L76 30 L66 30 L66 40 L54 40 L54 30 L44 30 L44 18 L54 18 Z" {ACC}/>',
                 "Uma farmácia com a cruz na fachada"),
    "guitarra": ('<g transform="rotate(-25 60 60)">'
                 f'<circle cx="60" cy="88" r="24" {ACC}/><circle cx="60" cy="58" r="17" {ACC}/>'
                 '<circle cx="60" cy="74" r="7"/><rect x="56" y="6" width="8" height="46"/><rect x="53" y="0" width="14" height="10" rx="2"/>'
                 '<path d="M58 10 L58 96 M62 10 L62 96" stroke-width="1"/><path d="M50 98 L70 98" stroke-width="4"/></g>',
                 "Um violão"),
    "tarta": (f'<rect x="20" y="62" width="80" height="38" rx="4" {ACC}/><rect x="30" y="42" width="60" height="20" rx="3" {MUT}/>'
              '<path d="M46 26 L46 42 M60 24 L60 42 M74 26 L74 42"/>'
              + "".join(f'<ellipse cx="{x}" cy="{y}" rx="3" ry="5" {ACC}/>' for x, y in ((46, 18), (60, 16), (74, 18)))
              + '<path d="M12 106 L108 106"/>', "Um bolo de aniversário com velas"),
    # ── Simulado #2 ──
    "cafe-paquete": (f'<path d="M32 26 L88 26 L94 106 L26 106 Z" {ACC}/><path d="M32 26 L38 18 L44 26 L50 18 L56 26 L62 18 L68 26 L74 18 L80 26 L86 18 L88 26"/>'
                     f'<circle cx="60" cy="68" r="20" {MUT}/><ellipse cx="60" cy="68" rx="8" ry="12" {INK}/>'
                     '<path d="M60 56 Q54 68 60 80" stroke-width="2.5" style="stroke:var(--fig-muted)"/>', "Um pacote de café em grãos"),
    "camiseta": (tshirt(), "Uma camiseta"),
    "libro": (f'<rect x="28" y="16" width="62" height="88" rx="4" {ACC}/><rect x="28" y="16" width="12" height="88" rx="3" {MUT}/>'
              '<path d="M90 22 L96 26 L96 108 L36 108 L34 104 M50 40 L78 40 M50 52 L72 52"/>', "Um livro"),
    "te": (cup(False) + '<path d="M62 54 Q66 28 90 34 L94 64" stroke-width="2"/>'
           f'<rect x="88" y="64" width="14" height="16" rx="2" {ACC}/>', "Uma xícara de chá, com o saquinho"),
    "cafe": (cup(True) + '<path d="M44 40 Q38 30 46 22 Q52 14 46 6 M62 40 Q56 30 64 22 Q70 14 64 6" stroke-width="2.5"/>',
             "Uma xícara de café quente"),
    "zumo": ('<path d="M36 26 L84 26 L76 108 L44 108 Z"/>'
             f'<path d="M38 46 L82 46 L76 104 L44 104 Z" {ACC} stroke="none"/><path d="M70 6 L62 96" stroke-width="4"/>'
             f'<path d="M76 26 A14 14 0 0 1 104 26 Z" {ACC}/><path d="M90 26 L90 14 M90 26 L80 16 M90 26 L100 16" stroke-width="1.5"/>',
             "Um copo de suco de laranja"),
    "banco-parque": (building_map(35, park=True), "Mapa: o banco em frente ao parque, do outro lado da rua"),
    "banco-farmacia": (building_map(62, 8, "farmacia"), "Mapa: o banco ao lado da farmácia"),
    "banco-supermercado": (building_map(8, 62, "super"), "Mapa: o banco ao lado do supermercado"),
    "cal-jueves": (calendar("jueves"), "Uma folha de calendário com o dia jueves (quinta-feira)"),
    "cal-martes": (calendar("martes"), "Uma folha de calendário com o dia martes (terça-feira)"),
    "cal-miercoles": (calendar("miércoles"), "Uma folha de calendário com o dia miércoles (quarta-feira)"),
    "pantalones": (f'<path d="M34 16 L86 16 L92 108 L66 108 L60 48 L54 108 L28 108 Z" {ACC}/>'
                   '<path d="M34 26 L86 26 M60 26 L60 48 M40 34 Q46 40 52 34 M68 34 Q74 40 80 34"/>', "Uma calça comprida"),
    "camiseta-tienda": (tshirt('<path d="M60 18 L60 8 Q60 2 66 4" /><path d="M40 22 L60 10 L80 22" stroke-width="2"/>'),
                        "Uma camiseta num cabide"),
    "zapatos": (f'<g transform="translate(14 -26) scale(.86)" {MUT}>{SHOE}</g><g transform="translate(0 14)" {ACC}>{SHOE}</g>'
                '<path d="M30 72 L38 80 M38 72 L46 80 M46 74 L54 82" stroke-width="2.5"/>', "Um par de sapatos"),
    "reloj-1045": (clock(10, 45), "Um relógio marcando 10h45"),
    "reloj-1030": (clock(10, 30), "Um relógio marcando 10h30"),
    "reloj-1115": (clock(11, 15), "Um relógio marcando 11h15"),
    "avion": (f'<path d="M10 64 Q10 54 24 54 L92 54 Q112 54 112 62 Q112 70 92 70 L24 70 Q10 70 10 64 Z" {ACC}/>'
              f'<path d="M54 54 L74 22 L84 22 L74 54 Z M54 70 L74 102 L84 102 L74 70 Z M20 54 L14 34 L24 34 L36 54 Z" {MUT}/>'
              + "".join(f'<circle cx="{x}" cy="61" r="2.5" {INK}/>' for x in (40, 50, 60, 70, 80)), "Um avião"),
    "pollo": (f'<path d="M80 14 Q112 18 108 50 Q104 78 74 82 L52 86 Q38 80 40 64 L44 48 Q54 14 80 14 Z" {ACC}/>'
              '<path d="M60 30 Q74 22 88 28" stroke-width="2.5"/><path d="M46 82 L26 102" stroke-width="10"/>'
              f'<circle cx="18" cy="100" r="8" {INK}/><circle cx="28" cy="110" r="8" {INK}/>', "Uma coxa de frango assado"),
    "huevos": (f'<ellipse cx="38" cy="70" rx="18" ry="24" {ACC}/><ellipse cx="80" cy="70" rx="18" ry="24" {MUT}/>'
               f'<ellipse cx="60" cy="56" rx="17" ry="23" {ACC}/><path d="M12 96 L108 96"/>', "Três ovos"),
    "pesa": ('<path d="M24 60 L96 60" stroke-width="7"/>'
             f'<rect x="10" y="34" width="12" height="52" rx="3" {ACC}/><rect x="98" y="34" width="12" height="52" rx="3" {ACC}/>'
             f'<rect x="24" y="42" width="10" height="36" rx="3" {MUT}/><rect x="86" y="42" width="10" height="36" rx="3" {MUT}/>',
             "Um haltere de academia de ginástica"),
    "pescado": (f'<path d="M16 60 Q40 26 78 48 L104 30 L98 60 L104 90 L78 72 Q40 94 16 60 Z" {ACC}/>'
                f'<circle cx="34" cy="56" r="4" {INK}/><path d="M50 46 Q56 60 50 74"/>', "Um peixe"),
    "paraguas-gris": (f'<path d="M58 10 L70 10 L80 86 L48 86 Z" {MUT}/><path d="M64 10 L64 4 M64 86 L64 100 Q64 112 54 112 Q46 112 46 104"/>'
                      '<path d="M58 30 L74 34 M54 50 L76 56 M52 70 L78 76" stroke-width="2"/>', "Um guarda-chuva fechado"),
    "cine": ('<rect x="16" y="50" width="88" height="56" rx="4"/>'
             f'<path d="M16 50 L104 50 L104 38 L16 38 Z" {ACC}/>'
             '<path d="M30 38 L38 50 M50 38 L58 50 M70 38 L78 50 M90 38 L98 50"/>'
             f'<path d="M14 34 L96 14 L99 26 L17 46 Z" {MUT}/>'
             '<path d="M32 66 L88 66 M32 78 L76 78 M32 90 L82 90" stroke-width="2"/>', "Uma claquete de cinema"),
}
