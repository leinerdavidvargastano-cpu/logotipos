"""Bocetos v2 del rediseño de Zen Travel Medellín: tres direcciones nuevas.

Uso:
    python3 herramientas/bocetos_v2.py <carpeta_fuentes>   (node_modules/@fontsource)

Reutiliza texto() y la paleta de generar_conceptos.py.
"""
import base64
import math
import os

import cairosvg

from generar_conceptos import BLANCO, DORADO, ROSA, VERDE, fuente, texto

RAIZ = os.path.join(os.path.dirname(__file__), "..", "zentravelmed", "bocetos-v2")


# ---------------------------------------------------------------- símbolos (caja 200x200)

def simbolo_z(c):
    """1. Monograma Z: horizonte arriba, ruta en diagonal y ola abajo; sol naciente."""
    p, a = c["principal"], c["acento"]
    return f"""
  <circle cx="128" cy="44" r="24" fill="{a}"/>
  <path fill="none" stroke="{p}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"
        d="M40 66 H160 L46 150 C66 134 84 134 102 146 C120 158 140 158 160 144"/>"""


def simbolo_hamaca(c):
    """2. Hamaca entre dos palmas, con sol al centro: descanso y Caribe."""
    p, a = c["principal"], c["acento"]

    def corona(x, y, lado):
        # hojas largas que caen hacia los lados, como una palma real
        hojas = ""
        for ang in (-170, -135, -45, -10, 25, 155):
            hojas += (f'<path fill="{p}" transform="translate({x} {y}) rotate({ang})" '
                      f'd="M0 0 C10 -9 26 -8 36 4 C24 0 12 2 0 0 Z"/>')
        return hojas

    return f"""
  <circle cx="100" cy="70" r="22" fill="{a}"/>
  <path fill="none" stroke="{p}" stroke-width="9" stroke-linecap="round" d="M34 178 C38 140 40 104 52 62"/>
  <path fill="none" stroke="{p}" stroke-width="9" stroke-linecap="round" d="M166 178 C162 140 160 104 148 62"/>
  {corona(52, 62, 1)}{corona(148, 62, -1)}
  <path fill="{a}" d="M44 104 Q100 168 156 104 Q100 146 44 104 Z"/>
  <path fill="none" stroke="{p}" stroke-width="7" stroke-linecap="round" d="M20 186 C50 176 70 196 100 186 C130 176 150 196 180 186"/>"""


def simbolo_horizonte(c):
    """3. Ensō (círculo zen) que enmarca el viaje: montañas de Medellín, sol y mar."""
    p, a = c["principal"], c["acento"]
    cx, cy, R, W = 100, 100, 82, 14
    a0, barrido = -60, 320
    ext, inte = [], []
    for i in range(121):
        u = i / 120
        t = math.radians(a0 + barrido * u)
        w = W * (0.6 + 0.4 * math.sin(math.pi * min(u * 1.5, 1) / 2)) * (1 - 0.75 * u ** 4)
        ext.append((cx + (R + w / 2) * math.cos(t), cy + (R + w / 2) * math.sin(t)))
        inte.append((cx + (R - w / 2) * math.cos(t), cy + (R - w / 2) * math.sin(t)))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in ext + inte[::-1]) + " Z"
    return f"""
  <path fill="{p}" d="{d}"/>
  <path fill="{a}" d="M90 118 A34 34 0 0 1 158 118 Z"/>
  <path fill="{p}" d="M38 118 L64 78 Q67 74 70 78 L84 98 L94 88 Q97 84 100 88 L122 118 Z"/>
  <rect x="36" y="124" width="128" height="7" rx="3.5" fill="{p}"/>
  <path fill="none" stroke="{p}" stroke-width="6" stroke-linecap="round" d="M54 144 C70 136 84 152 100 144 C116 136 130 152 146 144"/>
  <path fill="none" stroke="{p}" stroke-width="5" stroke-linecap="round" d="M76 160 C86 155 94 165 104 160 C114 155 120 162 126 160"/>"""


# ---------------------------------------------------------------- tipografía

def letras_1(c, x, y):
    t1, w1 = texto(fuente("montserrat", 700), "ZEN TRAVEL", 70, x, y + 72, c["texto"], espaciado=0.06)
    t2, w2 = texto(fuente("montserrat", 500), "MEDELLÍN", 28, x + 3, y + 120, c["texto2"], espaciado=0.78)
    return t1 + t2, max(w1, w2)


def letras_2(c, x, y):
    t1, w1 = texto(fuente("quicksand", 700), "Zen Travel", 96, x, y + 78, c["texto"])
    t2, w2 = texto(fuente("quicksand", 600), "MEDELLÍN", 28, x + 6, y + 124, c["texto2"], espaciado=0.62)
    return t1 + t2, max(w1, w2)


def letras_3(c, x, y):
    t1, w1 = texto(fuente("cormorant-garamond", 700), "ZEN TRAVEL", 84, x, y + 74, c["texto"], espaciado=0.08)
    t2, w2 = texto(fuente("montserrat", 500), "MEDELLÍN", 26, x + 4, y + 120, c["texto2"], espaciado=0.95)
    return t1 + t2, max(w1, w2)


DIRECCIONES = [
    ("1-monograma-z", "1 · MONOGRAMA Z", simbolo_z, letras_1),
    ("2-hamaca", "2 · HAMACA Y PALMAS", simbolo_hamaca, letras_2),
    ("3-horizonte", "3 · ENSO: MONTAÑA, SOL Y MAR", simbolo_horizonte, letras_3),
]

COLOR = dict(principal=VERDE, acento=DORADO, texto=VERDE, texto2=VERDE)
NEGATIVO = dict(principal=BLANCO, acento=DORADO, texto=BLANCO, texto2=ROSA)


def svg(ancho, alto, cuerpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho:.0f} {alto:.0f}" '
            f'width="{ancho:.0f}" height="{alto:.0f}">{cuerpo}</svg>\n')


def imagotipo(simb, letras, c):
    pad = 30
    cuerpo_letras, w = letras(c, pad + 200 + 44, pad + 52)
    ancho = pad + 200 + 44 + w + pad + 10
    return svg(ancho, 260, f'<g transform="translate({pad} {pad})">{simb(c)}</g>{cuerpo_letras}'), ancho


def main():
    os.makedirs(RAIZ, exist_ok=True)
    uri = lambda s: "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()
    img = lambda s, x, y, w, h: f'<image href="{uri(s)}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    fila_alto, ancho_hoja = 330, 1500
    hoja = f'<rect width="{ancho_hoja}" height="{fila_alto * 3 + 40}" fill="#ffffff"/>'
    for i, (nombre, titulo, simb, letras) in enumerate(DIRECCIONES):
        logo, ancho = imagotipo(simb, letras, COLOR)
        iso = svg(200, 200, simb(COLOR))
        iso_neg = svg(200, 200, simb(NEGATIVO))
        for archivo, contenido in ((f"{nombre}-imagotipo.svg", logo), (f"{nombre}-isotipo.svg", iso)):
            with open(os.path.join(RAIZ, archivo), "w", encoding="utf-8") as fh:
                fh.write(contenido)
        y = 20 + i * fila_alto
        rot, _ = texto(fuente("montserrat", 600), titulo, 20, 40, y + 30, "#7a8a84", espaciado=0.12)
        hoja += rot + img(logo, 30, y + 45, 860, 860 * 260 / ancho)
        x = 940
        for tam in (120, 48, 24):
            hoja += img(iso, x, y + 120 - tam / 2, tam, tam)
            x += tam + 24
        hoja += f'<rect x="{x + 6}" y="{y + 50}" width="140" height="140" rx="20" fill="{VERDE}"/>'
        hoja += img(iso_neg, x + 26, y + 70, 100, 100)
        if i:
            hoja += f'<rect x="40" y="{y - 6}" width="{ancho_hoja - 80}" height="1" fill="#e2e6e4"/>'
    destino = os.path.join(RAIZ, "hoja-bocetos-v2.png")
    cairosvg.svg2png(bytestring=svg(ancho_hoja, fila_alto * 3 + 40, hoja).encode(), write_to=destino)
    print(destino)


if __name__ == "__main__":
    main()
