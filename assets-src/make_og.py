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
<link href="https://fonts.googleapis.com/css2?family=Pirata+One&family=UnifrakturCook:wght@700&family=Spectral:ital,wght@0,500;1,500&family=DM+Mono:wght@500&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:radial-gradient(50% 70% at 78% 50%,rgba(91,71,201,.3),transparent 70%),#141110;color:#efe6d8;font-family:Spectral,serif;position:relative}}
.txt{{position:absolute;left:64px;top:56px;width:640px}}
.ey{{font-family:"DM Mono";color:#e2a93a;letter-spacing:.16em;text-transform:uppercase;font-size:21px}}
.marca{{width:430px;height:auto;color:#efe6d8;margin:18px 0 6px;display:block}} .marca-st{{fill:#e2a93a}}
.fita{{position:relative;width:600px;height:96px;margin:4px 0 16px}}
.fita .fx{{position:absolute;left:44px;right:44px;top:14px;height:56px;background:#c8231f;border:3px solid #141110;transform:perspective(400px) rotateX(8deg);display:grid;place-items:center;font-family:UnifrakturCook;font-size:27px;color:#fff1de}}
.fita .c{{position:absolute;top:30px;width:70px;height:52px;background:#8f1512;border:3px solid #141110}} .fita .c1{{left:0;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,30% 50%)}} .fita .c2{{right:0;clip-path:polygon(0 0,100% 0,70% 50%,100% 100%,0 100%)}}
h2{{font-size:31px;font-weight:500;line-height:1.25;color:#cdbfa9}} h2 em{{color:#e2a93a}}
.arco{{position:absolute;right:86px;top:40px;width:380px;height:550px;-webkit-mask:{ARCO} center/100% 100% no-repeat;mask:{ARCO} center/100% 100% no-repeat}}
.arco div{{position:absolute;inset:0;background-size:cover;background-position:50% 30%}}
.arco .e{{background-image:url('{IMG}/rosto-estencil.jpg');clip-path:inset(0 0 58% 0)}}
.arco .t{{background-image:url('{IMG}/rosto.jpg');clip-path:inset(42% 0 0 0)}}
.ag{{position:absolute;right:56px;width:440px;top:271px;height:3px;background:linear-gradient(90deg,transparent,#8a79ef 12%,#fff 50%,#8a79ef 88%,transparent);box-shadow:0 0 14px #8a79ef}}
.selo{{position:absolute;right:40px;bottom:30px;font-family:"DM Mono";font-size:17px;letter-spacing:.12em;text-transform:uppercase;background:#f1e6cf;color:#141110;padding:8px 14px;transform:rotate(-4deg)}}
</style></head><body>
<div class="txt"><div class="ey">Tattoo artist · Dublin 8</div>{WORD}
<div class="fita"><span class="c c1"></span><span class="c c2"></span><div class="fx">Os encontros são raros e nunca se repetem</div></div>
<h2>Ornamental, traditional and gothic lettering. Resident at <em>Sphynx Tattoo</em>, Usher's Quay.</h2></div>
<div class="arco"><div class="t"></div><div class="e"></div></div><div class="ag"></div>
<div class="selo">Books open · DM</div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
