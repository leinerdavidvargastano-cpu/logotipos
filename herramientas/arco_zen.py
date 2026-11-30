"""Arco Zen: rediseño que recupera elementos del logo antiguo de Zen Travel Medellín.

Del logo antiguo: el arco ornamental dorado, los árboles que forman la bóveda, la figura
en meditación, la hamaca, el agua, la frase "Mundo de experiencias" y las cuatro
experiencias (aventura, cultura, costa y cruceros) como íconos aparte.

Uso:
    python3 herramientas/arco_zen.py <carpeta_fuentes>   (node_modules/@fontsource)
"""
import base64
import math
import os

import cairosvg

from bocetos_v2 import svg
from generar_conceptos import fuente, texto

RAIZ = os.path.join(os.path.dirname(__file__), "..", "zentravelmed", "arco-zen")

# Paleta tomada del logo antiguo
VERDE = "#0d4943"
VERDE_MEDIO = "#2b896d"
TURQUESA = "#3fbfb3"
CIELO = "#a8e3d3"
DORADO = "#b08a4c"
ARENA = "#e4ce96"
CREMA = "#fbf8ec"


def arco(x0=30, x1=170, y_base=212, y_hombro=104, y_punta=14):
    cx = (x0 + x1) / 2
    return (f"M{x0} {y_base} L{x0} {y_hombro} C{x0} {y_hombro - 44} {x0 + 28} {y_punta + 18} {cx} {y_punta} "
            f"C{x1 - 28} {y_punta + 18} {x1} {y_hombro - 44} {x1} {y_hombro} L{x1} {y_base} Z")


def bezier(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3))


def hojas_bóveda(lado):
    """Hojas a lo largo de la rama que sube por un lado del arco hasta el centro."""
    s = ""
    p0, p1, p2, p3 = (44, 120), (44, 84), (66, 58), (100, 46)
    if lado < 0:
        p0, p1, p2, p3 = [(200 - x, y) for x, y in (p0, p1, p2, p3)]
    for i in range(11):
        t = 0.05 + i * 0.09
        x, y = bezier(p0, p1, p2, p3, t)
        # tangente aproximada para orientar la hoja hacia adentro y hacia abajo
        x2, y2 = bezier(p0, p1, p2, p3, min(t + 0.02, 1))
        ang = math.degrees(math.atan2(y2 - y, x2 - x))
        inclinacion = ang + (55 if lado > 0 else -55) + (18 if i % 2 else -10) * lado
        color = VERDE if i % 3 else VERDE_MEDIO
        s += (f'<ellipse cx="0" cy="0" rx="11" ry="4.6" fill="{color}" '
              f'transform="translate({x:.1f} {y:.1f}) rotate({inclinacion:.1f}) translate(9 0)"/>')
    return s


def simbolo(fondo_marco=None):
    """Caja 200x220."""
    figura = (f'<g transform="translate(100 158) scale(0.5) translate(-100 -145)" fill="{DORADO}">'
              '<circle cx="100" cy="47" r="13"/>'
              '<path d="M100 65 C91 65 85 69 81 76 L66 109 C63 116 67 121 74 119 L84 115 L86 132 L114 132 '
              'L116 115 L126 119 C133 121 137 116 134 109 L119 76 C115 69 109 65 100 65 Z"/>'
              '<path d="M42 138 C58 118 84 118 100 124 C116 118 142 118 158 138 C138 146 118 147 100 145 '
              'C82 147 62 146 42 138 Z"/></g>')
    s = f'<path fill="{CIELO}" d="{arco()}"/>'
    # agua
    s += (f'<path fill="{TURQUESA}" d="M30 182 C52 174 74 190 100 182 C126 174 148 190 170 182 L170 212 L30 212 Z"/>'
          f'<path fill="none" stroke="{CREMA}" stroke-width="3" stroke-linecap="round" '
          f'd="M58 198 C70 193 80 202 92 198 M110 202 C122 197 132 206 144 202"/>')
    # troncos y ramas de la bóveda
    s += (f'<path fill="none" stroke="{VERDE}" stroke-width="9" stroke-linecap="round" '
          f'd="M46 190 C48 160 40 138 44 120 C44 84 66 58 100 46"/>'
          f'<path fill="none" stroke="{VERDE}" stroke-width="9" stroke-linecap="round" '
          f'd="M154 190 C152 160 160 138 156 120 C156 84 134 58 100 46"/>')
    s += hojas_bóveda(1) + hojas_bóveda(-1)
    # cuerdas, figura y hamaca (la hamaca va delante de las piernas)
    s += (f'<path fill="none" stroke="{DORADO}" stroke-width="2.5" d="M47 128 L58 136 M153 128 L142 136"/>'
          + figura +
          f'<path fill="{DORADO}" d="M56 134 Q100 184 144 134 Q100 166 56 134 Z"/>')
    # marco dorado y remate
    s += f'<path fill="none" stroke="{DORADO}" stroke-width="6" stroke-linejoin="round" d="{arco()}"/>'
    s += f'<path fill="{DORADO}" d="M100 0 L106 9 L100 16 L94 9 Z"/>'
    if fondo_marco:
        s = f'<path fill="{fondo_marco}" d="{arco(24, 176, 218, 104, 8)}"/>' + s
    return s


# ---------------------------------------------------------------- íconos de experiencias (caja 100x100)

def icono_aventura():
    return (f'<path fill="{VERDE}" d="M4 86 L38 30 Q40 27 42 30 L62 62 L72 48 Q74 45 76 48 L96 86 Z"/>'
            f'<path fill="{CREMA}" d="M32 40 L38 30 Q40 27 42 30 L48 40 L42 37 L38 42 Z"/>'
            f'<path fill="{VERDE_MEDIO}" d="M80 86 L80 74 L70 74 L80 60 L74 60 L84 44 L94 60 L88 60 L98 74 L88 74 L88 86 Z"/>'
            f'<path fill="none" stroke="{TURQUESA}" stroke-width="5" stroke-linecap="round" d="M8 94 C30 88 60 98 92 92"/>')


def icono_cultura():
    s = ""
    for i, (w, h) in enumerate(((84, 12), (66, 12), (48, 12), (30, 12))):
        y = 88 - (i + 1) * h
        s += f'<rect x="{50 - w / 2}" y="{y}" width="{w}" height="{h - 1.5}" rx="1.5" fill="{DORADO if i % 2 == 0 else ARENA}"/>'
    s += f'<rect x="40" y="26" width="20" height="14" rx="2" fill="{DORADO}"/>'
    s += f'<rect x="45" y="76" width="10" height="12" rx="1" fill="{VERDE}"/>'
    return s


def icono_costa():
    return (f'<circle cx="34" cy="38" r="18" fill="{DORADO}"/>'
            f'<path fill="{TURQUESA}" d="M4 70 C20 52 44 56 50 72 C40 66 30 70 30 80 C46 76 70 64 96 74 L96 92 L4 92 Z"/>'
            f'<path fill="none" stroke="{VERDE}" stroke-width="4" stroke-linecap="round" d="M78 72 C78 52 74 36 68 24"/>'
            + "".join(f'<path fill="{VERDE_MEDIO}" transform="translate(68 24) rotate({a})" d="M0 0 C8 -7 20 -6 26 3 C18 0 9 1 0 0 Z"/>'
                      for a in (-170, -120, -40, 10, 40)))


def icono_cruceros():
    return (f'<path fill="{VERDE}" d="M6 58 L96 52 Q92 68 82 76 L14 76 Q6 76 6 68 Z"/>'
            f'<path fill="{VERDE}" d="M18 50 L18 44 Q18 40 22 40 L70 40 Q74 40 76 44 L78 49 Z"/>'
            f'<path fill="{VERDE}" d="M28 37 L28 32 Q28 29 31 29 L60 29 Q63 29 64 32 L65 36 Z"/>'
            f'<path fill="{DORADO}" d="M40 26 L42 16 L50 16 L49 26 Z"/>'
            f'<path fill="none" stroke="{TURQUESA}" stroke-width="5" stroke-linecap="round" d="M4 88 C20 82 34 94 50 88 C66 82 80 94 96 88"/>'
            + "".join(f'<path fill="{DORADO}" transform="translate({x} {y}) scale({k})" d="M0 -6 L1.8 -1.8 L6 0 L1.8 1.8 L0 6 L-1.8 1.8 L-6 0 L-1.8 -1.8 Z"/>'
                      for x, y, k in ((78, 14, 1.3), (90, 28, 0.9), (68, 8, 0.8))))


EXPERIENCIAS = [
    ("AVENTURA NATURAL", icono_aventura),
    ("CULTURA MILENARIA", icono_cultura),
    ("RELAJACIÓN COSTERA", icono_costa),
    ("DIVERSIÓN Y CRUCEROS", icono_cruceros),
]


# ---------------------------------------------------------------- composiciones

def letras(x, y, color_nombre, color_lema, ancla="start"):
    t1, w1 = texto(fuente("cormorant-garamond", 700), "Zen Travel", 96, x, y, color_nombre, ancla=ancla)
    t2, w2 = texto(fuente("montserrat", 600), "MEDELLÍN · MUNDO DE EXPERIENCIAS", 17,
                   x + (4 if ancla == "start" else 0), y + 40, color_lema, espaciado=0.3, ancla=ancla)
    return t1 + t2, max(w1, w2)


def horizontal(color_nombre=VERDE, color_lema=DORADO):
    cuerpo, w = letras(250, 160, color_nombre, color_lema)
    ancho = 250 + w + 40
    return svg(ancho, 260, f'<g transform="translate(20 20)">{simbolo()}</g>{cuerpo}'), ancho


def vertical(color_nombre=VERDE, color_lema=DORADO):
    cuerpo, w = letras(250, 360, color_nombre, color_lema, ancla="middle")
    return svg(500, 430, f'<g transform="translate(150 10)">{simbolo()}</g>{cuerpo}')


def fila_experiencias(color_texto=VERDE):
    s = ""
    for i, (etiqueta, icono) in enumerate(EXPERIENCIAS):
        x = i * 200
        s += f'<g transform="translate({x + 50} 0)">{icono()}</g>'
        t, _ = texto(fuente("montserrat", 600), etiqueta, 12, x + 100, 128, color_texto, espaciado=0.06, ancla="middle")
        s += t
    return svg(800, 140, s)


def main():
    os.makedirs(RAIZ, exist_ok=True)
    archivos = {
        "imagotipo-horizontal.svg": horizontal()[0],
        "imagotipo-vertical.svg": vertical(),
        "isotipo.svg": svg(200, 220, simbolo()),
        "experiencias.svg": fila_experiencias(),
    }
    for nombre, contenido in archivos.items():
        ruta = os.path.join(RAIZ, nombre)
        with open(ruta, "w", encoding="utf-8") as fh:
            fh.write(contenido)
        cairosvg.svg2png(bytestring=contenido.encode(), write_to=ruta[:-4] + ".png", scale=3)

    uri = lambda s: "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()
    img = lambda s, x, y, w, h: f'<image href="{uri(s)}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    W, H = 1500, 1150
    s = f'<rect width="{W}" height="{H}" fill="#ffffff"/>'
    # antiguo vs nuevo
    with open(os.path.join(RAIZ, "..", "..", "referencia", "zentravelmed-actual", "logo.png"), "rb") as fh:
        antiguo = "data:image/png;base64," + base64.b64encode(fh.read()).decode()
    s += f'<image href="{antiguo}" x="40" y="40" width="330" height="330"/>'
    t, _ = texto(fuente("montserrat", 600), "ANTES", 16, 205, 395, "#7a8a84", espaciado=0.2, ancla="middle")
    s += t + f'<path fill="none" stroke="#c9d3cf" stroke-width="3" stroke-linecap="round" d="M400 205 L450 205 M438 193 L450 205 L438 217"/>'
    s += img(vertical(), 470, 20, 500, 430)
    t, _ = texto(fuente("montserrat", 600), "DESPUÉS", 16, 720, 472, "#7a8a84", espaciado=0.2, ancla="middle")
    s += t
    # versión sobre verde e ícono
    s += f'<rect x="1030" y="40" width="430" height="390" rx="24" fill="{VERDE}"/>'
    s += img(svg(220, 240, f'<g transform="translate(10 10)">{simbolo(fondo_marco=CREMA)}</g>'), 1075, 70, 150, 164)
    s += f'<rect x="1270" y="80" width="150" height="150" rx="34" fill="{CREMA}"/>'
    s += img(svg(200, 220, simbolo()), 1300, 92, 90, 99)
    t, _ = texto(fuente("cormorant-garamond", 700), "Zen Travel", 64, 1245, 330, CREMA, ancla="middle")
    t2, _ = texto(fuente("montserrat", 600), "MUNDO DE EXPERIENCIAS", 14, 1245, 365, ARENA, espaciado=0.3, ancla="middle")
    s += t + t2
    # horizontal
    logo, ancho = horizontal()
    s += f'<rect x="0" y="500" width="{W}" height="1" fill="#e2e6e4"/>'
    s += img(logo, 60, 530, 1000, 1000 * 260 / ancho)
    x = 1120
    for tam in (110, 56, 32):
        s += img(svg(200, 220, simbolo()), x, 670 - tam * 1.1 / 2, tam, tam * 1.1)
        x += tam + 22
    # experiencias
    s += f'<rect x="0" y="850" width="{W}" height="300" fill="{CREMA}"/>'
    t, _ = texto(fuente("montserrat", 600), "LAS 4 EXPERIENCIAS (PARA WEB, REDES Y FOLLETOS)", 16, 60, 900, "#7a8a84", espaciado=0.15)
    s += t + img(fila_experiencias(), 150, 930, 1200, 210)
    destino = os.path.join(RAIZ, "hoja-arco-zen.png")
    cairosvg.svg2png(bytestring=svg(W, H, s).encode(), write_to=destino)
    print(destino)


if __name__ == "__main__":
    main()
