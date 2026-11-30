"""Logo antiguo de Zen Travel Medellín redibujado en vector: misma composición, menos detalles,
paleta del sitio web.

Se conserva: medallón con "ZEN TRAVEL: MUNDO DE EXPERIENCIAS" en arco, árboles en bóveda,
sol, figura en meditación, hamaca, mar y las cuatro experiencias con su nombre.
Se quita: degradados, texturas, adornos del marco y la segunda persona (la figura se sienta
en la hamaca).

Uso:
    python3 herramientas/logo_antiguo_simplificado.py <carpeta_fuentes>   (node_modules/@fontsource)
"""
import math
import os

import cairosvg

from bocetos_v2 import svg
from bocetos_v3 import texto_arco
from generar_conceptos import fuente, texto

RAIZ = os.path.join(os.path.dirname(__file__), "..", "zentravelmed", "logo-antiguo-simplificado")

# Paleta del sitio zentravelmed.com (+ un tono claro del mismo verde)
VERDE = "#0a4834"
VERDE_CLARO = "#4f8a72"
DORADO = "#d3c511"
ROSA = "#ebcad0"
BLANCO = "#ffffff"

CX, CY = 500, 400      # centro del medallón
R_EXT, R_INT = 322, 262


def segmento_inferior(y, r=R_INT):
    """Parte del círculo interior por debajo de la línea y."""
    dx = math.sqrt(r * r - (y - CY) ** 2)
    return f"M{CX + dx:.1f} {y} A{r} {r} 0 0 1 {CX - dx:.1f} {y} Z"


def bóveda():
    """Copa de los árboles: franja curva arriba del círculo con hojas hacia adentro."""
    s = ""
    r = 228
    a0, a1 = math.radians(192), math.radians(348)
    x0, y0 = CX + r * math.cos(a0), CY + r * math.sin(a0)
    x1, y1 = CX + r * math.cos(a1), CY + r * math.sin(a1)
    s += (f'<path fill="none" stroke="{VERDE}" stroke-width="58" stroke-linecap="round" '
          f'd="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}"/>')
    for i, grados in enumerate(range(196, 346, 11)):
        t = math.radians(grados)
        rr = 196 + (8 if i % 2 else 0)
        x, y = CX + rr * math.cos(t), CY + rr * math.sin(t)
        rot = grados + 90 + (35 if i % 2 else -35)
        color = VERDE_CLARO if i % 2 else VERDE
        s += f'<ellipse cx="0" cy="0" rx="30" ry="11" fill="{color}" transform="translate({x:.1f} {y:.1f}) rotate({rot})"/>'
    return s


def escena():
    figura = (f'<g transform="translate({CX} 566) scale(1.3) translate(-100 -145)" fill="{VERDE}">'
              '<circle cx="100" cy="47" r="13"/>'
              '<path d="M100 65 C91 65 85 69 81 76 L66 109 C63 116 67 121 74 119 L84 115 L86 132 L114 132 '
              'L116 115 L126 119 C133 121 137 116 134 109 L119 76 C115 69 109 65 100 65 Z"/>'
              '<path d="M42 138 C58 118 84 118 100 124 C116 118 142 118 158 138 C138 146 118 147 100 145 '
              'C82 147 62 146 42 138 Z"/></g>')
    s = f'<circle cx="{CX}" cy="{CY}" r="{R_INT}" fill="{ROSA}"/>'
    s += f'<circle cx="{CX}" cy="432" r="74" fill="{DORADO}"/>'                       # sol detrás de la figura
    s += f'<path fill="{VERDE_CLARO}" d="{segmento_inferior(598)}"/>'                   # mar
    s += (f'<path fill="none" stroke="{BLANCO}" stroke-width="7" stroke-linecap="round" '
          f'd="M380 626 C405 614 425 636 450 624 M540 640 C565 628 585 650 610 638"/>')
    # troncos
    s += (f'<path fill="none" stroke="{VERDE}" stroke-width="24" stroke-linecap="round" '
          f'd="M336 612 C330 560 300 500 300 430 C300 380 312 330 330 290"/>'
          f'<path fill="none" stroke="{VERDE}" stroke-width="24" stroke-linecap="round" '
          f'd="M664 612 C670 560 700 500 700 430 C700 380 688 330 670 290"/>')
    s += bóveda()
    # cuerdas, figura y hamaca
    s += (f'<path fill="none" stroke="{DORADO}" stroke-width="5" d="M306 500 L340 524 M694 500 L660 524"/>'
          + figura +
          f'<path fill="{DORADO}" d="M334 520 Q{CX} 640 666 520 Q{CX} 600 334 520 Z"/>')
    return s


def marco():
    s = f'<circle cx="{CX}" cy="{CY}" r="{R_EXT}" fill="{BLANCO}" stroke="{DORADO}" stroke-width="7"/>'
    s += f'<path fill="{DORADO}" d="M{CX} {CY - R_EXT - 34} L{CX + 16} {CY - R_EXT - 8} L{CX} {CY - R_EXT + 8} L{CX - 16} {CY - R_EXT - 8} Z"/>'
    s += texto_arco(fuente("montserrat", 700), "ZEN TRAVEL: MUNDO DE EXPERIENCIAS", 34, CX, CY, 292, True, VERDE,
                    espaciado=0.08)
    s += f'<circle cx="{CX}" cy="{CY}" r="{R_INT + 4}" fill="none" stroke="{DORADO}" stroke-width="5"/>'
    return s


# ---------------------------------------------------------------- íconos (caja 100x100)

def icono_aventura():
    return (f'<path fill="{VERDE}" d="M4 84 L38 28 Q40 25 42 28 L62 60 L72 46 Q74 43 76 46 L96 84 Z"/>'
            f'<path fill="{VERDE_CLARO}" d="M80 84 L80 72 L70 72 L80 58 L74 58 L84 42 L94 58 L88 58 L98 72 L88 72 L88 84 Z"/>'
            f'<path fill="none" stroke="{VERDE_CLARO}" stroke-width="5" stroke-linecap="round" d="M8 93 C30 87 60 97 92 91"/>')


def icono_cultura():
    s = ""
    for i, (w, h) in enumerate(((84, 13), (66, 13), (48, 13), (30, 13))):
        y = 90 - (i + 1) * h
        s += f'<rect x="{50 - w / 2}" y="{y}" width="{w}" height="{h - 2}" rx="1.5" fill="{VERDE if i % 2 == 0 else VERDE_CLARO}"/>'
    s += f'<rect x="40" y="22" width="20" height="14" rx="2" fill="{DORADO}"/>'
    return s


def icono_costa():
    return (f'<circle cx="34" cy="38" r="18" fill="{DORADO}"/>'
            f'<path fill="{VERDE_CLARO}" d="M4 70 C20 52 44 56 50 72 C40 66 30 70 30 80 C46 76 70 64 96 74 L96 92 L4 92 Z"/>'
            f'<path fill="none" stroke="{VERDE}" stroke-width="4" stroke-linecap="round" d="M78 72 C78 52 74 36 68 24"/>'
            + "".join(f'<path fill="{VERDE}" transform="translate(68 24) rotate({a})" d="M0 0 C8 -7 20 -6 26 3 C18 0 9 1 0 0 Z"/>'
                      for a in (-170, -120, -40, 10, 40)))


def icono_cruceros():
    return (f'<path fill="{VERDE}" d="M6 58 L96 52 Q92 68 82 76 L14 76 Q6 76 6 68 Z"/>'
            f'<path fill="{VERDE}" d="M18 50 L18 44 Q18 40 22 40 L70 40 Q74 40 76 44 L78 49 Z"/>'
            f'<path fill="{VERDE}" d="M28 37 L28 32 Q28 29 31 29 L60 29 Q63 29 64 32 L65 36 Z"/>'
            f'<path fill="{DORADO}" d="M40 26 L42 16 L50 16 L49 26 Z"/>'
            f'<path fill="none" stroke="{VERDE_CLARO}" stroke-width="5" stroke-linecap="round" d="M4 88 C20 82 34 94 50 88 C66 82 80 94 96 88"/>'
            + "".join(f'<path fill="{DORADO}" transform="translate({x} {y}) scale({k})" d="M0 -6 L1.8 -1.8 L6 0 L1.8 1.8 L0 6 L-1.8 1.8 L-6 0 L-1.8 -1.8 Z"/>'
                      for x, y, k in ((78, 14, 1.3), (90, 28, 0.9), (68, 8, 0.8))))


EXPERIENCIAS = [
    (("AVENTURA", "NATURAL"), icono_aventura),
    (("CULTURA", "MILENARIA"), icono_cultura),
    (("RELAJACIÓN", "COSTERA"), icono_costa),
    (("DIVERSIÓN", "& CRUCEROS"), icono_cruceros),
]


def experiencias():
    s = ""
    posiciones = [140, 380, 620, 860]
    # nubes blancas detrás de los íconos (como en el original) y base blanca
    for x in posiciones:
        s += f'<circle cx="{x}" cy="790" r="112" fill="{BLANCO}"/>'
    s += f'<rect x="20" y="700" width="960" height="300" fill="{BLANCO}"/>'
    for x, ((l1, l2), icono) in zip(posiciones, EXPERIENCIAS):
        s += f'<g transform="translate({x - 75} 700) scale(1.5)">{icono()}</g>'
        for k, linea in enumerate((l1, l2)):
            t, _ = texto(fuente("montserrat", 700), linea, 28, x, 900 + k * 36, VERDE, espaciado=0.02, ancla="middle")
            s += t
    return s


def logo(fondo=None):
    cuerpo = (f'<rect width="1000" height="1000" fill="{fondo}"/>' if fondo else "") + marco() + escena() + experiencias()
    return svg(1000, 1000, cuerpo)


def main():
    os.makedirs(RAIZ, exist_ok=True)
    contenido = logo()
    ruta = os.path.join(RAIZ, "logo-simplificado.svg")
    with open(ruta, "w", encoding="utf-8") as fh:
        fh.write(contenido)
    cairosvg.svg2png(bytestring=contenido.encode(), write_to=ruta[:-4] + ".png", output_width=1000)
    cairosvg.svg2png(bytestring=logo(BLANCO).encode(), write_to=os.path.join(RAIZ, "logo-simplificado-fondo-blanco.png"),
                     output_width=1000)
    print(ruta)


if __name__ == "__main__":
    main()
