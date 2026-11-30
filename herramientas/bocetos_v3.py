"""Bocetos v3 de Zen Travel Medellín: tres direcciones nuevas.

1. Rosa de los vientos en flor  2. Avión de papel  3. Sello de pasaporte

Uso:
    python3 herramientas/bocetos_v3.py <carpeta_fuentes>   (node_modules/@fontsource)
"""
import base64
import math
import os

import cairosvg
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from bocetos_v2 import svg
from generar_conceptos import BLANCO, DORADO, ROSA, VERDE, fuente, texto

RAIZ = os.path.join(os.path.dirname(__file__), "..", "zentravelmed", "bocetos-v3")


# ---------------------------------------------------------------- utilidades

def petalo(cx, cy, ang, largo, ancho, color):
    """Pétalo en punta desde (cx, cy) hacia el ángulo dado (0 = arriba)."""
    L, w = largo, ancho
    d = f"M0 0 C{w} {-L * 0.3:.1f} {w * 0.8:.1f} {-L * 0.72:.1f} 0 {-L} C{-w * 0.8:.1f} {-L * 0.72:.1f} {-w} {-L * 0.3:.1f} 0 0 Z"
    return f'<path fill="{color}" transform="translate({cx} {cy}) rotate({ang})" d="{d}"/>'


_fuentes = {}


def texto_arco(archivo, cadena, tam, cx, cy, r, arriba, color, espaciado=0.0):
    """Texto centrado sobre un arco. arriba=True: lee en el arco superior; False: en el inferior."""
    if archivo not in _fuentes:
        f = TTFont(archivo)
        _fuentes[archivo] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm, f["hmtx"],
                             f["OS/2"].sCapHeight)
    gs, cmap, upm, hmtx, cap = _fuentes[archivo]
    esc = tam / upm
    nombres = [cmap[ord(ch)] for ch in cadena]
    avances = [hmtx[n][0] * esc for n in nombres]
    extra = espaciado * tam
    total = sum(avances) + extra * (len(nombres) - 1)
    alto_cap = cap * esc
    salida = ""
    pos = -total / 2
    for n, adv in zip(nombres, avances):
        centro = pos + adv / 2
        if arriba:
            base = r - alto_cap / 2
            th = -math.pi / 2 + centro / base
            rot = math.degrees(th) + 90
        else:
            base = r + alto_cap / 2
            th = math.pi / 2 - centro / base
            rot = math.degrees(th) - 90
        x, y = cx + base * math.cos(th), cy + base * math.sin(th)
        pen = SVGPathPen(gs)
        gs[n].draw(TransformPen(pen, (esc, 0, 0, -esc, -adv / 2, 0)))
        salida += f'<path fill="{color}" transform="translate({x:.2f} {y:.2f}) rotate({rot:.2f})" d="{pen.getCommands()}"/>'
        pos += adv + extra
    return salida


AVION = ("M0 -22 C3 -22 4 -18 4 -14 L4 -4 L22 7 L22 12 L4 6 L4 14 L10 19 L10 22 L0 19 "
         "L-10 22 L-10 19 L-4 14 L-4 6 L-22 12 L-22 7 L-4 -4 L-4 -14 C-4 -18 -3 -22 0 -22 Z")


# ---------------------------------------------------------------- símbolos (caja 200x200)

def simbolo_brujula(c):
    """1. Rosa de los vientos hecha de pétalos: el norte más largo, el centro es el sol."""
    p, a = c["principal"], c["acento"]
    cx, cy = 100, 106
    s = ""
    for ang in (45, 135, 225, 315):
        s += petalo(cx, cy, ang, 52, 13, a)
    for ang, largo in ((90, 66), (180, 62), (270, 66)):
        s += petalo(cx, cy, ang, largo, 15, p)
    s += petalo(cx, cy, 0, 96, 17, p)
    s += f'<circle cx="{cx}" cy="{cy}" r="15" fill="{a}"/>'
    return s


def simbolo_avion_papel(c):
    """2. Avión de papel que sube; su ruta punteada pasa por el sol."""
    p, a = c["principal"], c["acento"]
    return f"""
  <circle cx="56" cy="62" r="22" fill="{a}"/>
  <path fill="none" stroke="{p}" stroke-width="7" stroke-linecap="round" stroke-dasharray="0.1 15"
        d="M18 182 C40 150 30 118 56 106 C82 94 86 118 92 120"/>
  <path fill="{p}" d="M182 24 L64 96 L104 106 Z"/>
  <path fill="{p}" d="M182 24 L110 110 L124 158 Z"/>
  <path fill="{a}" d="M104 106 L110 110 L124 158 L102 116 Z"/>"""


def sello(c, con_texto=True):
    """3. Sello de pasaporte: doble anillo, nombre en el borde, sol con avión al centro."""
    p, a = c["principal"], c["acento"]
    cx, cy = 100, 100
    s = f'<circle cx="{cx}" cy="{cy}" r="93" fill="none" stroke="{p}" stroke-width="5"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="63" fill="none" stroke="{p}" stroke-width="2.5"/>'
    if con_texto:
        s += texto_arco(fuente("montserrat", 700), "ZEN TRAVEL", 19, cx, cy, 78, True, p, espaciado=0.22)
        s += texto_arco(fuente("montserrat", 600), "MEDELLÍN", 15, cx, cy, 78, False, p, espaciado=0.42)
        for lado in (-1, 1):
            s += f'<circle cx="{cx + lado * 78}" cy="{cy}" r="3.5" fill="{a}"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="34" fill="{a}"/>'
    s += f'<path fill="none" stroke="{p}" stroke-width="3" stroke-linecap="round" d="M52 124 C70 118 80 128 100 122 C120 116 132 126 148 120"/>'
    s += f'<path fill="{p}" transform="translate(106 92) rotate(55) scale(1.35)" d="{AVION}"/>'
    return f'<g transform="rotate(-8 100 100)">{s}</g>'


# ---------------------------------------------------------------- tipografía

def letras_brujula(c, x, y):
    t1, w1 = texto(fuente("cormorant-garamond", 600), "Zen Travel", 104, x, y + 78, c["texto"])
    t2, w2 = texto(fuente("montserrat", 500), "MEDELLÍN", 26, x + 6, y + 122, c["texto2"], espaciado=0.62)
    return t1 + t2, max(w1, w2)


def letras_avion(c, x, y):
    t1, w1 = texto(fuente("quicksand", 700), "zen travel", 100, x, y + 78, c["texto"])
    t2, w2 = texto(fuente("quicksand", 700), "medellín", 34, x + 6, y + 122, c["acento_texto"], espaciado=0.18)
    return t1 + t2, max(w1, w2)


COLOR = dict(principal=VERDE, acento=DORADO, texto=VERDE, texto2=VERDE, acento_texto=VERDE)
NEGATIVO = dict(principal=BLANCO, acento=DORADO, texto=BLANCO, texto2=ROSA, acento_texto=DORADO)


def imagotipo(simb, letras, c):
    pad = 30
    cuerpo, w = letras(c, pad + 200 + 40, pad + 52)
    ancho = pad + 200 + 40 + w + pad + 10
    return svg(ancho, 260, f'<g transform="translate({pad} {pad})">{simb(c)}</g>{cuerpo}'), ancho


def main():
    os.makedirs(RAIZ, exist_ok=True)
    uri = lambda s: "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()
    img = lambda s, x, y, w, h: f'<image href="{uri(s)}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    W, fila = 1500, 330
    s = f'<rect width="{W}" height="{fila * 3 + 30}" fill="#ffffff"/>'
    filas = [
        ("1-brujula", "1 · ROSA DE LOS VIENTOS EN FLOR", simbolo_brujula, letras_brujula),
        ("2-avion-papel", "2 · AVIÓN DE PAPEL", simbolo_avion_papel, letras_avion),
        ("3-sello", "3 · SELLO DE PASAPORTE", sello, None),
    ]
    for i, (nombre, titulo, simb, letras) in enumerate(filas):
        y = 20 + i * fila
        if i:
            s += f'<rect x="40" y="{y - 8}" width="{W - 80}" height="1" fill="#e2e6e4"/>'
        rot, _ = texto(fuente("montserrat", 600), titulo, 18, 40, y + 26, "#7a8a84", espaciado=0.1)
        s += rot
        if letras:
            logo, ancho = imagotipo(simb, letras, COLOR)
            s += img(logo, 30, y + 40, 800, 800 * 260 / ancho)
        else:
            logo = svg(200, 200, simb(COLOR))
            s += img(logo, 70, y + 40, 270, 270)
            s += f'<rect x="420" y="{y + 50}" width="250" height="250" rx="10" fill="{VERDE}"/>'
            s += img(svg(200, 200, simb(NEGATIVO)), 440, y + 70, 210, 210)
            nota, _ = texto(fuente("montserrat", 500), "En pequeño: solo el centro", 16, 740, y + 290, "#7a8a84")
            s += nota
        with open(os.path.join(RAIZ, f"{nombre}.svg"), "w", encoding="utf-8") as fh:
            fh.write(logo)
        pequeno = (lambda c: sello(c, con_texto=False)) if not letras else simb
        x = 900
        for tam in (120, 48, 28):
            s += img(svg(200, 200, pequeno(COLOR)), x, y + 165 - tam / 2, tam, tam)
            x += tam + 24
        s += f'<rect x="{x + 6}" y="{y + 90}" width="150" height="150" rx="34" fill="{VERDE}"/>'
        s += img(svg(200, 200, pequeno(NEGATIVO)), x + 26, y + 110, 110, 110)
    destino = os.path.join(RAIZ, "hoja-bocetos-v3.png")
    cairosvg.svg2png(bytestring=svg(W, fila * 3 + 30, s).encode(), write_to=destino)
    print(destino)


if __name__ == "__main__":
    main()
