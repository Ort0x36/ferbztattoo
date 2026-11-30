"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
import sys; sys.path.insert(0, str(HERE))
from marca import WORD
ARCO = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100' preserveAspectRatio='none'%3E%3Cpath d='M0 100V44C0 20 36 12 50 0C64 12 100 20 100 44V100Z'/%3E%3C/svg%3E\")"
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Grenze+Gotisch:wght@700&family=Schibsted+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:radial-gradient(60% 70% at 78% 40%,rgba(196,22,28,.28),transparent 70%),#0e0c0b;color:#efe6d8;font-family:"Schibsted Grotesk",sans-serif;position:relative}}
.txt{{position:absolute;left:70px;top:70px;width:600px}}
.ey{{color:#d9a441;font-weight:700;letter-spacing:.16em;text-transform:uppercase;font-size:24px}}
.marca{{width:470px;height:auto;color:#efe6d8;margin:26px 0 22px;display:block}}
.marca-st{{fill:#d9a441}}
h2{{font-size:40px;line-height:1.2;font-weight:500;max-width:15em}} h2 em{{font-style:normal;color:#f0c46a}}
.selos{{display:flex;gap:12px;margin-top:34px}}
.selo{{border:2px solid rgba(239,230,216,.35);border-radius:999px;padding:10px 20px;font-size:22px;font-weight:700}}
.arco{{position:absolute;right:70px;top:40px;width:400px;height:560px;-webkit-mask:{ARCO} center/100% 100% no-repeat;mask:{ARCO} center/100% 100% no-repeat;background:url('{IMG}/rosto.jpg') 50% 30%/cover}}
.mold{{position:absolute;right:56px;top:26px;width:428px;height:588px}}
.mold path{{fill:none;stroke:#d9a441;stroke-width:2;vector-effect:non-scaling-stroke}}
</style></head><body>
<div class="txt"><div class="ey">Tattoo artist · Dublin 8</div>{WORD}
<h2>Exclusive designs, tattooed at <em>Sphynx Tattoo</em>, Usher's Quay</h2>
<div class="selos"><span class="selo">Traditional</span><span class="selo">Ornamental</span><span class="selo">Blackwork</span></div></div>
<svg class="mold" viewBox="0 0 100 100" preserveAspectRatio="none"><path d="M0 100V44C0 20 36 12 50 0C64 12 100 20 100 44V100Z"/></svg>
<div class="arco"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
