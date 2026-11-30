"""Dirección 1 refinada: la Z cuyo trazo superior es un crucero que navega hacia el sol.

Uso:
    python3 herramientas/z_crucero.py <carpeta_fuentes>   (node_modules/@fontsource)
"""
import base64
import os

import cairosvg

from bocetos_v2 import letras_1, svg
from generar_conceptos import BLANCO, DORADO, ROSA, VERDE, fuente, texto

RAIZ = os.path.join(os.path.dirname(__file__), "..", "zentravelmed", "z-crucero")


def simbolo(c, variante="completo"):
    """Caja 200x200.

    - Casco: el trazo superior de la Z; la popa redondeada a la izquierda y la proa
      afilada y levantada a la derecha (la punta de la Z).
    - Cubiertas: dos niveles escalonados y una chimenea, separados del casco por una
      franja transparente (se leen como la línea de ventanas).
    - Sol: el punto dorado delante de la proa.
    - Diagonal y ola: el resto de la Z, igual que en el boceto 1.
    """
    p, a = c["principal"], c["acento"]
    casco = "M30 62 L178 54 Q174 72 166 84 L42 84 Q30 84 30 72 Z"
    cubiertas = ('<path fill="{p}" d="M50 54 L50 46 Q50 41 55 41 L136 41 Q142 41 145 46 L148 53 Z"/>'
                 '<path fill="{p}" d="M64 37 L64 31 Q64 27 68 27 L118 27 Q123 27 125 31 L127 36 Z"/>'
                 ).format(p=p)
    chimenea = f'<path fill="{p}" d="M84 23 L87 10 Q88 7 91 7 L101 7 Q104 7 103 10 L100 23 Z"/>'
    if variante == "simple":  # para tamaños muy pequeños: sin chimenea y una sola cubierta
        cubiertas = f'<path fill="{p}" d="M52 54 L52 44 Q52 38 58 38 L132 38 Q140 38 143 44 L148 53 Z"/>'
        chimenea = ""
    return f"""
  <circle cx="170" cy="26" r="16" fill="{a}"/>
  {chimenea}{cubiertas}
  <path fill="{p}" d="{casco}"/>
  <path fill="none" stroke="{p}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"
        d="M152 72 L46 152 C66 136 84 136 102 148 C120 160 140 160 160 146"/>"""


COLOR = dict(principal=VERDE, acento=DORADO, texto=VERDE, texto2=VERDE)
NEGATIVO = dict(principal=BLANCO, acento=DORADO, texto=BLANCO, texto2=ROSA)
SOBRE_ROSA = dict(principal=VERDE, acento=DORADO, texto=VERDE, texto2=VERDE)


def imagotipo(c):
    pad = 30
    cuerpo_letras, w = letras_1(c, pad + 200 + 44, pad + 52)
    ancho = pad + 200 + 44 + w + pad + 10
    return svg(ancho, 260, f'<g transform="translate({pad} {pad})">{simbolo(c)}</g>{cuerpo_letras}'), ancho


def guardar(nombre, contenido, png_ancho):
    ruta = os.path.join(RAIZ, nombre)
    with open(ruta, "w", encoding="utf-8") as fh:
        fh.write(contenido)
    cairosvg.svg2png(bytestring=contenido.encode(), write_to=ruta[:-4] + ".png", output_width=png_ancho)


def main():
    os.makedirs(RAIZ, exist_ok=True)
    versiones = {"color": COLOR, "negativo": NEGATIVO}
    logos = {}
    for ver, c in versiones.items():
        logo, ancho = imagotipo(c)
        logos[ver] = (logo, ancho)
        guardar(f"imagotipo-{ver}.svg", logo, 1600)
        guardar(f"isotipo-{ver}.svg", svg(200, 200, simbolo(c)), 800)
        guardar(f"isotipo-simple-{ver}.svg", svg(200, 200, simbolo(c, "simple")), 400)

    # hoja de presentación
    uri = lambda s: "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()
    img = lambda s, x, y, w, h: f'<image href="{uri(s)}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    W, H = 1500, 1000
    s = f'<rect width="{W}" height="{H}" fill="#ffffff"/>'
    logo, ancho = logos["color"]
    s += img(logo, 40, 30, 940, 940 * 260 / ancho)
    s += img(svg(200, 200, simbolo(COLOR)), 1060, 40, 300, 300)
    s += f'<rect x="0" y="380" width="{W}" height="300" fill="{VERDE}"/>'
    logo, ancho = logos["negativo"]
    s += img(logo, 40, 400, 940, 940 * 260 / ancho)
    s += img(svg(200, 200, simbolo(NEGATIVO)), 1100, 420, 220, 220)
    s += f'<rect x="0" y="680" width="{W}" height="320" fill="{ROSA}"/>'
    x = 60
    etiqueta, _ = texto(fuente("montserrat", 600), "TAMAÑOS PEQUEÑOS", 18, 60, 725, VERDE, espaciado=0.12)
    s += etiqueta
    for tam, var in ((160, "completo"), (96, "completo"), (64, "completo"), (48, "simple"), (32, "simple"), (24, "simple")):
        s += img(svg(200, 200, simbolo(SOBRE_ROSA, var)), x, 870 - tam / 2, tam, tam)
        x += tam + 40
    # ícono de app / foto de perfil
    s += f'<rect x="{x + 20}" y="770" width="180" height="180" rx="40" fill="{VERDE}"/>'
    s += img(svg(200, 200, simbolo(NEGATIVO)), x + 40, 790, 140, 140)
    s += f'<circle cx="{x + 330}" cy="860" r="90" fill="#ffffff"/>'
    s += img(svg(200, 200, simbolo(COLOR)), x + 265, 795, 130, 130)
    destino = os.path.join(RAIZ, "hoja-z-crucero.png")
    cairosvg.svg2png(bytestring=svg(W, H, s).encode(), write_to=destino)
    print(destino)


if __name__ == "__main__":
    main()
