# Zen Travel Medellín: nuevo imagotipo

**Concepto elegido: A (Zen)** → `conceptos/a-zen/`

Un sol dorado con una figura en meditación y el reflejo en el agua, más el nombre "Zen Travel / Medellín".
Mantiene la esencia del logo anterior (figura zen, sol, agua y dorado/verde), pero simplificado para que se lea en tamaño pequeño.

## Archivos (`conceptos/a-zen/`)

| Archivo | Uso |
|---|---|
| `imagotipo-color.svg/.png` | Versión principal, fondo transparente para fondos claros |
| `imagotipo-negativo.svg/.png` | Sobre fondo verde |
| `imagotipo-rosa.svg/.png` | Sobre fondo rosa |
| `isotipo-*.svg/.png` | Solo el símbolo: favicon, foto de perfil, sellos |
| `hoja-de-prueba.png` | Todas las versiones y tamaños de 16 a 120 px |

El texto de los SVG ya está convertido a trazos, así que no hace falta instalar fuentes.

## Paleta

| Color | Hex | Uso |
|---|---|---|
| Verde | `#0a4834` | Figura y texto |
| Dorado | `#d3c511` | Sol y línea decorativa (no se usa para texto pequeño: poco contraste sobre blanco) |
| Rosa | `#ebcad0` | Fondo alternativo, "MEDELLÍN" en la versión negativa |

## Tipografías

- "Zen Travel": Cormorant Garamond SemiBold
- "MEDELLÍN": Montserrat Medium, con espaciado amplio

Ambas son gratuitas (Google Fonts, licencia OFL).

## Regenerar

```bash
npm install @fontsource/cormorant-garamond @fontsource/montserrat @fontsource/quicksand
pip install fonttools cairosvg
python3 herramientas/generar_conceptos.py node_modules/@fontsource
```

`conceptos/b-montanas/` y `conceptos/c-enso/` son las alternativas descartadas, guardadas como referencia.
