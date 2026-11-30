"""Genera los conceptos de imagotipo de Zen Travel Medellín.

Uso:
    python3 herramientas/generar_conceptos.py <carpeta_fuentes>

<carpeta_fuentes> es node_modules/@fontsource (npm install @fontsource/cormorant-garamond
@fontsource/montserrat @fontsource/quicksand). El texto se convierte en trazos, así los SVG
no dependen de fuentes instaladas.
"""
import math
import os
import sys

import cairosvg
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FUENTES = sys.argv[1] if len(sys.argv) > 1 else "node_modules/@fontsource"
RAIZ = os.path.join(os.path.dirname(__file__), "..", "zentravelmed", "conceptos")

# Paleta del sitio zentravelmed.com
VERDE = "#0a4834"
DORADO = "#d3c511"
ROSA = "#ebcad0"
BLANCO = "#ffffff"


def fuente(familia, peso):
    return os.path.join(FUENTES, familia, "files", f"{familia}-latin-{peso}-normal.woff")


_cache = {}


def texto(archivo, cadena, tam, x, y, color, espaciado=0.0, ancla="start"):
    """Devuelve (<path>, ancho) con el texto convertido a trazos. espaciado en em."""
    if archivo not in _cache:
        f = TTFont(archivo)
        _cache[archivo] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm, f["hmtx"])
    gs, cmap, upm, hmtx = _cache[archivo]
    esc = tam / upm
    extra = espaciado * tam
    nombres = [cmap[ord(c)] for c in cadena]
    ancho = sum(hmtx[n][0] * esc for n in nombres) + extra * (len(nombres) - 1)
    x0 = x - ancho / 2 if ancla == "middle" else x - ancho if ancla == "end" else x
    pen = SVGPathPen(gs)
    cx = x0
    for n in nombres:
        gs[n].draw(TransformPen(pen, (esc, 0, 0, -esc, cx, y)))
        cx += hmtx[n][0] * esc + extra
    return f'<path fill="{color}" d="{pen.getCommands()}"/>', ancho


# ---------------------------------------------------------------- símbolos (caja 200x200)

def simbolo_zen(c):
    """A. Sol dorado con silueta en meditación y reflejo en el agua."""
    p, a = c["principal"], c["acento"]
    # El sol se dibuja ya cortado en franjas (reflejo en el agua). Los huecos son transparentes
    # y no se usa <mask>, que muchos programas no soportan.
    cx, cy, r = 100, 100, 86
    hw = lambda y: math.sqrt(max(r * r - (y - cy) ** 2, 0))
    franjas = [(150, 157), (164, 170), (176, 181)]  # huecos (y arriba, y abajo)
    d = f"M{cx - hw(franjas[0][0]):.2f} {franjas[0][0]} A{r} {r} 0 1 1 {cx + hw(franjas[0][0]):.2f} {franjas[0][0]} Z "
    arribas = [f[1] for f in franjas]                      # 157, 170, 181
    abajos = [f[0] for f in franjas[1:]] + [cy + r]        # 164, 176, 186
    for yt, yb in zip(arribas, abajos):
        d += (f"M{cx - hw(yt):.2f} {yt} L{cx + hw(yt):.2f} {yt} A{r} {r} 0 0 1 {cx + hw(yb):.2f} {yb} "
              f"L{cx - hw(yb):.2f} {yb} A{r} {r} 0 0 1 {cx - hw(yt):.2f} {yt} Z ")
    return f"""
  <path fill="{a}" d="{d.strip()}"/>
  <circle cx="100" cy="47" r="13" fill="{p}"/>
  <path fill="{p}" d="M100 65 C91 65 85 69 81 76 L66 109 C63 116 67 121 74 119 L84 115 L86 132 L114 132 L116 115 L126 119 C133 121 137 116 134 109 L119 76 C115 69 109 65 100 65 Z"/>
  <path fill="{p}" d="M42 138 C58 118 84 118 100 124 C116 118 142 118 158 138 C138 146 118 147 100 145 C82 147 62 146 42 138 Z"/>"""


def simbolo_montanas(c):
    """B. Montañas de Antioquia, sol naciente y camino que sube."""
    p, a, f = c["principal"], c["acento"], c["fondo"]
    return f"""
  <circle cx="128" cy="78" r="44" fill="{a}"/>
  <path fill="{p}" d="M8 182 L82 52 Q86 45 90 52 L164 182 Z"/>
  <path fill="{p}" stroke="{f}" stroke-width="7" stroke-linejoin="round" d="M100 182 L146 100 Q150 93 154 100 L196 182 Z"/>
  <path fill="none" stroke="{f}" stroke-width="7" stroke-linecap="round" d="M70 182 C70 160 104 158 98 138 C93 122 72 124 76 104 C79 90 86 84 86 74"/>
  <rect x="0" y="182" width="200" height="8" rx="4" fill="{p}"/>"""


def simbolo_enso(c):
    """C. Ensō (círculo zen de pincel) que se convierte en la ruta de un avión."""
    p, a = c["principal"], c["acento"]
    cx, cy, R, W = 100, 100, 74, 22
    a0, barrido = -40, 292  # grados, sentido horario
    ext, inte = [], []
    pasos = 120
    for i in range(pasos + 1):
        u = i / pasos
        t = math.radians(a0 + barrido * u)
        w = W * (0.55 + 0.45 * math.sin(math.pi * min(u * 1.6, 1) / 2)) * (1 - 0.82 * u ** 3)
        r = R + 2.5 * math.sin(3 * t)
        ext.append((cx + (r + w / 2) * math.cos(t), cy + (r + w / 2) * math.sin(t)))
        inte.append((cx + (r - w / 2) * math.cos(t), cy + (r - w / 2) * math.sin(t)))
    pts = ext + inte[::-1]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    # avión al final del trazo, tangente al círculo
    t = math.radians(a0 + barrido + 30)
    px, py = cx + R * math.cos(t), cy + R * math.sin(t)
    rot = math.degrees(t) + 180  # la nariz (0,-1) apunta en la dirección del trazo
    avion = ("M0 -22 C3 -22 4 -18 4 -14 L4 -4 L22 7 L22 12 L4 6 L4 14 L10 19 L10 22 L0 19 "
             "L-10 22 L-10 19 L-4 14 L-4 6 L-22 12 L-22 7 L-4 -4 L-4 -14 C-4 -18 -3 -22 0 -22 Z")
    return f"""
  <path fill="{p}" d="{d}"/>
  <circle cx="100" cy="100" r="22" fill="{a}"/>
  <path fill="{a}" transform="translate({px:.1f} {py:.1f}) rotate({rot:.1f}) scale(1.05)" d="{avion}"/>"""


# ---------------------------------------------------------------- tipografía por concepto

def letras_a(c, x, y):
    t1, w1 = texto(fuente("cormorant-garamond", 600), "Zen Travel", 104, x, y + 78, c["texto"])
    t2, w2 = texto(fuente("montserrat", 500), "MEDELLÍN", 27, x + 4, y + 124, c["texto2"], espaciado=0.42)
    linea = f'<rect x="{x + 4}" y="{y + 94}" width="{w1 - 8:.0f}" height="2.5" fill="{c["acento"]}"/>'
    return t1 + linea + t2, max(w1, w2)


def letras_b(c, x, y):
    t1, w1 = texto(fuente("montserrat", 700), "ZEN TRAVEL", 66, x, y + 70, c["texto"], espaciado=0.04)
    t2, w2 = texto(fuente("montserrat", 500), "MEDELLÍN", 30, x + 2, y + 118, c["texto2"], espaciado=0.62)
    return t1 + t2, max(w1, w2)


def letras_c(c, x, y):
    t1, w1 = texto(fuente("quicksand", 700), "zen travel", 96, x, y + 76, c["texto"])
    t2, w2 = texto(fuente("quicksand", 600), "MEDELLÍN", 28, x + 6, y + 122, c["texto2"], espaciado=0.5)
    return t1 + t2, max(w1, w2)


CONCEPTOS = {
    "a-zen": (simbolo_zen, letras_a),
    "b-montanas": (simbolo_montanas, letras_b),
    "c-enso": (simbolo_enso, letras_c),
}

VERSIONES = {
    # texto2 en verde: el dorado sobre blanco no tiene contraste suficiente para texto pequeño
    "color": dict(principal=VERDE, acento=DORADO, fondo=BLANCO, texto=VERDE, texto2=VERDE),
    "negativo": dict(principal=BLANCO, acento=DORADO, fondo=VERDE, texto=BLANCO, texto2=ROSA),
    "rosa": dict(principal=VERDE, acento=DORADO, fondo=ROSA, texto=VERDE, texto2=VERDE),
}


def svg(ancho, alto, cuerpo, fondo=None):
    bg = f'<rect width="{ancho}" height="{alto}" fill="{fondo}"/>' if fondo else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho:.0f} {alto:.0f}" '
            f'width="{ancho:.0f}" height="{alto:.0f}">{bg}{cuerpo}</svg>\n')


def guardar(ruta, contenido, png_ancho=None):
    with open(ruta, "w", encoding="utf-8") as fh:
        fh.write(contenido)
    cairosvg.svg2png(bytestring=contenido.encode(), write_to=ruta[:-4] + ".png",
                     output_width=png_ancho)


def main():
    for nombre, (simb, letras) in CONCEPTOS.items():
        carpeta = os.path.join(RAIZ, nombre)
        os.makedirs(carpeta, exist_ok=True)
        for ver, c in VERSIONES.items():
            fondo = None if ver == "color" else c["fondo"]
            # símbolo solo (isotipo)
            iso = svg(200, 200, f'<g>{simb(c)}</g>', fondo)
            guardar(os.path.join(carpeta, f"isotipo-{ver}.svg"), iso, 800)
            # horizontal: símbolo + nombre
            pad, alto = 30, 200 + 60
            cuerpo_letras, w = letras(c, pad + 200 + 44, pad + 52)
            ancho = pad + 200 + 44 + w + pad + 10
            cuerpo = f'<g transform="translate({pad} {pad})">{simb(c)}</g>{cuerpo_letras}'
            guardar(os.path.join(carpeta, f"imagotipo-{ver}.svg"), svg(ancho, alto, cuerpo, fondo), 1600)
        print("ok", nombre)


if __name__ == "__main__":
    main()
