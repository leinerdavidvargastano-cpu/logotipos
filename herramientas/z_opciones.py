"""Compara variantes de la Z para que el símbolo represente toda la agencia, no solo cruceros.

Uso:
    python3 herramientas/z_opciones.py <carpeta_fuentes>   (node_modules/@fontsource)
"""
import base64
import os

import cairosvg

from bocetos_v2 import letras_1, simbolo_z, svg
from generar_conceptos import BLANCO, DORADO, ROSA, VERDE, fuente, texto
from z_crucero import simbolo as simbolo_crucero

RAIZ = os.path.join(os.path.dirname(__file__), "..", "zentravelmed", "z-ruta")


def simbolo_ruta(c):
    """Z ruta: pin de origen (Medellín) arriba a la izquierda, trayecto, ola y sol de destino.

    El agujero del pin se hace con fill-rule evenodd: queda transparente sobre cualquier fondo.
    """
    p, a = c["principal"], c["acento"]
    pin = ("M48 12 C62 12 72 22 72 36 C72 52 56 64 48 80 C40 64 24 52 24 36 C24 22 34 12 48 12 Z "
           "M48 27 A9 9 0 1 0 48 45 A9 9 0 1 0 48 27 Z")
    return f"""
  <circle cx="150" cy="40" r="20" fill="{a}"/>
  <path fill="none" stroke="{p}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"
        d="M60 72 H160 L46 152 C66 136 84 136 102 148 C120 160 140 160 160 146"/>
  <path fill="{p}" fill-rule="evenodd" d="{pin}"/>"""


COLOR = dict(principal=VERDE, acento=DORADO, texto=VERDE, texto2=VERDE)
NEGATIVO = dict(principal=BLANCO, acento=DORADO, texto=BLANCO, texto2=ROSA)

OPCIONES = [
    ("A · Z RUTA (RECOMENDADA): ORIGEN, TRAYECTO, MAR Y DESTINO", simbolo_ruta),
    ("B · Z HORIZONTE (BOCETO 1): HORIZONTE, RUTA Y OLA", simbolo_z),
    ("C · Z CRUCERO: SOLO PARA LA LÍNEA DE CRUCEROS", simbolo_crucero),
]


def imagotipo(simb, c):
    pad = 30
    cuerpo_letras, w = letras_1(c, pad + 200 + 44, pad + 52)
    ancho = pad + 200 + 44 + w + pad + 10
    return svg(ancho, 260, f'<g transform="translate({pad} {pad})">{simb(c)}</g>{cuerpo_letras}'), ancho


def main():
    os.makedirs(RAIZ, exist_ok=True)
    # archivos de la opción A
    for ver, c in (("color", COLOR), ("negativo", NEGATIVO)):
        logo, _ = imagotipo(simbolo_ruta, c)
        for nombre, contenido, w in ((f"imagotipo-{ver}.svg", logo, 1600),
                                     (f"isotipo-{ver}.svg", svg(200, 200, simbolo_ruta(c)), 800)):
            ruta = os.path.join(RAIZ, nombre)
            with open(ruta, "w", encoding="utf-8") as fh:
                fh.write(contenido)
            cairosvg.svg2png(bytestring=contenido.encode(), write_to=ruta[:-4] + ".png", output_width=w)

    # hoja comparativa
    uri = lambda s: "data:image/svg+xml;base64," + base64.b64encode(s.encode()).decode()
    img = lambda s, x, y, w, h: f'<image href="{uri(s)}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
    W, fila = 1500, 320
    s = f'<rect width="{W}" height="{fila * 3 + 20}" fill="#ffffff"/>'
    for i, (titulo, simb) in enumerate(OPCIONES):
        y = 20 + i * fila
        if i:
            s += f'<rect x="40" y="{y - 8}" width="{W - 80}" height="1" fill="#e2e6e4"/>'
        rot, _ = texto(fuente("montserrat", 600), titulo, 18, 40, y + 26, "#7a8a84", espaciado=0.1)
        logo, ancho = imagotipo(simb, COLOR)
        s += rot + img(logo, 30, y + 40, 800, 800 * 260 / ancho)
        x = 900
        for tam in (120, 48, 28):
            s += img(svg(200, 200, simb(COLOR)), x, y + 160 - tam / 2, tam, tam)
            x += tam + 24
        s += f'<rect x="{x + 6}" y="{y + 85}" width="150" height="150" rx="34" fill="{VERDE}"/>'
        s += img(svg(200, 200, simb(NEGATIVO)), x + 26, y + 105, 110, 110)
    destino = os.path.join(RAIZ, "hoja-opciones-z.png")
    cairosvg.svg2png(bytestring=svg(W, fila * 3 + 20, s).encode(), write_to=destino)
    print(destino)


if __name__ == "__main__":
    main()
