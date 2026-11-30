"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://ferbztattoo.vercel.app/"
OG_VER = 2
PREVIEW = True   # noindex enquanto for prévia
# Prévia nova do estúdio onde ela é residente (trocar aqui quando o domínio da Sphynx mudar)
SPHYNX_URL = "https://sphynxtattoodublin.vercel.app/"

# A Ferbz não tem logo: a marca pessoal (fraktur como a frase da bio + estrela de 4 pontas) sai de marca.py.
import sys; sys.path.insert(0, str(HERE))
from marca import WORD as MARCA, MONO

# Filigrana: meia peça desenhada à mão (eixo em x=0), espelhada no SVG como o ornamental na pele
MEIA = ("M0 26C38 34 70 72 60 122C52 160 18 160 22 130C25 108 50 112 46 130"
        "M0 172C55 166 96 206 80 256C68 292 28 286 34 258C38 238 62 242 58 260"
        "M0 300C32 300 54 322 44 354C36 334 18 324 0 324"
        "M60 122C78 140 92 150 98 168M80 256C90 268 94 280 92 296"
        "M0 26C10 10 28 6 32 16C35 24 26 28 22 21")
PONTOS = '<circle cx="112" cy="172" r="2.6"/><circle cx="88" cy="172" r="2.6"/><circle cx="118" cy="226" r="2"/><circle cx="82" cy="226" r="2"/>'
def filigrana(cls):
    return (f'<svg class="{cls}" viewBox="0 0 200 400" preserveAspectRatio="{"none" if "fil-g" in cls else "xMidYMid meet"}" aria-hidden="true">'
            f'<g class="fl"><path pathLength="1" d="M100 40V372"/>'
            f'<g transform="translate(100 0)"><path pathLength="1" d="{MEIA}"/></g>'
            f'<g transform="translate(100 0) scale(-1 1)"><path pathLength="1" d="{MEIA}"/></g>'
            f'<path pathLength="1" d="M100 0L109 16L100 32L91 16Z"/><path pathLength="1" d="M100 340C112 356 112 374 100 394C88 374 88 356 100 340Z"/></g>'
            f'<g class="fp">{PONTOS}</g></svg>')
LADO = (f'<svg class="lado" viewBox="0 0 100 400" aria-hidden="true"><g class="fl"><path pathLength="1" d="M2 0V400"/>'
        f'<path pathLength="1" d="{MEIA}"/></g></svg>')
FITA = ('<svg class="fita" viewBox="0 0 640 124" role="img" aria-label="Os encontros são raros e nunca se repetem">'
        '<path class="f-cauda" d="M74 42L8 48L34 72L8 98L88 92Z"/><path class="f-cauda" d="M566 42L632 48L606 72L632 98L552 92Z"/>'
        '<path class="f-dobra" d="M74 42L88 56L88 92Z"/><path class="f-dobra" d="M566 42L552 56L552 92Z"/>'
        '<path class="f-faixa" d="M74 32Q320 -4 566 32L566 82Q320 46 74 82Z"/>'
        '<path id="fita-t" d="M92 64Q320 30 548 64" fill="none"/>'
        '<text class="f-txt"><textPath href="#fita-t" startOffset="50%" text-anchor="middle">Os encontros são raros e nunca se repetem</textPath></text></svg>')
OLHO = ('<svg class="carimbo" viewBox="0 0 200 200" aria-hidden="true"><defs><path id="circ" d="M100 100m-74 0a74 74 0 1 1 148 0a74 74 0 1 1-148 0"/></defs>'
        '<circle cx="100" cy="100" r="94" class="c1"/><circle cx="100" cy="100" r="58" class="c1"/>'
        '<text class="c-txt"><textPath href="#circ">RESIDENT ARTIST · SPHYNX TATTOO · 40 USHER\'S QUAY ·</textPath></text>'
        '<path class="c1" d="M100 62L136 124H64Z"/><path class="c1" d="M76 104Q100 84 124 104Q100 124 76 104Z"/><circle cx="100" cy="104" r="7" class="c2"/></svg>')

I = {
 "SPHYNX_URL": SPHYNX_URL, "FIL": filigrana("fil"), "FIL2": filigrana("fil fil-g"), "LADO": LADO, "FITA": FITA, "CARIMBO": OLHO,
 "MARCA": MARCA,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(MONO.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
