"""Gera a marca pessoal da Ferbz em SVG: 'Ferbz' em fraktur (UnifrakturCook convertida em curvas),
como a frase gótica da bio dela, com a estrela de 4 pontas que ela usa como assinatura."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import pathlib, re
HERE = pathlib.Path(__file__).resolve().parent

def texto_em_curvas(txt, fonte, tamanho=100, track=0):
    f = TTFont(HERE / "fonts" / fonte); gs = f.getGlyphSet(); cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm; s = tamanho / upm; hmtx = f["hmtx"]
    pen = SVGPathPen(gs); bp = BoundsPen(gs); x = 0
    for ch in txt:
        g = cmap[ord(ch)]
        t = (s, 0, 0, -s, x, 0)
        gs[g].draw(TransformPen(pen, t)); gs[g].draw(TransformPen(bp, t))
        x += hmtx[g][0] * s + track
    d = pen.getCommands()
    d = re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group()):.1f}".rstrip("0").rstrip("."), d)
    return d, bp.bounds

def estrela(cx, cy, r, fino=0.18):
    k = r * fino
    return (f"M{cx} {cy-r}C{cx+k*0.3} {cy-k} {cx+k} {cy-k*0.3} {cx+r} {cy}"
            f"C{cx+k} {cy+k*0.3} {cx+k*0.3} {cy+k} {cx} {cy+r}"
            f"C{cx-k*0.3} {cy+k} {cx-k} {cy+k*0.3} {cx-r} {cy}"
            f"C{cx-k} {cy-k*0.3} {cx-k*0.3} {cy-k} {cx} {cy-r}Z")

d, (x0, y0, x1, y1) = texto_em_curvas("Ferbz", "UnifrakturCook.ttf", 100)
pad = 6
W = x1 - x0 + pad * 2 + 30; H = y1 - y0 + pad * 2
vb = f"{x0-pad:.0f} {y0-pad:.0f} {W:.0f} {H:.0f}"
st = estrela(x1 + 16, y0 + 14, 13) + estrela(x1 + 4, y0 + 36, 6)
WORD = (f'<svg class="marca" viewBox="{vb}" role="img" aria-label="Ferbz">'
        f'<path d="{d}" style="fill:currentColor"/><path class="marca-st" d="{st}" style="fill:var(--ouro,#d9a441)"/></svg>')

# Monograma: F fraktur dentro de um arco gótico (o arco é a forma do site inteiro)
dF, (a0, b0, a1, b1) = texto_em_curvas("F", "UnifrakturCook.ttf", 70)
cxF = (a0 + a1) / 2; cyF = (b0 + b1) / 2
arco = "M14 96V50C14 30 40 18 50 2C60 18 86 30 86 50V96Z"
MONO = (f'<svg viewBox="0 0 100 100" aria-hidden="true"><path d="{arco}" fill="#0e0c0b" stroke="#d9a441" stroke-width="4"/>'
        f'<g transform="translate({50-cxF:.1f} {60-cyF:.1f})"><path d="{dF}" fill="#efe6d8"/></g>'
        f'<path d="{estrela(70,26,7)}" fill="#d9a441"/></svg>')
if __name__ == "__main__":
    (HERE / "marca-preview.html").write_text(
        f'<body style="background:#0e0c0b;color:#efe6d8;padding:40px">'
        f'<div style="width:520px">{WORD}</div><div style="width:160px;margin-top:30px">{MONO}</div></body>')
    print(len(WORD), len(MONO))
