#!/usr/bin/env python3
"""Build the AirHand Open Graph image (1200x630 JPEG) via HTML + headless Chrome.

Sources (on Rob's box):
  icon:       /workspace/airhand/_branding/appicon_1024.png
  screenshot: /workspace/store-screenshots/airhand/ios-6.7in-1290x2796/01-main-screen-control.png (phone cropped)
Colours: bg #0A1118 (icon background), accent #2CD6F7 (icon arc), warm #FF8A3D (Heat badge).
"""
import base64, io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
ICON = pathlib.Path("/workspace/airhand/_branding/appicon_1024.png")
SHOT = pathlib.Path("/workspace/store-screenshots/airhand/ios-6.7in-1290x2796/01-main-screen-control.png")
OUT = HERE.parent / "assets" / "og-image.jpg"
FONT = "/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"
BG, ACCENT = "#0A1118", "#2CD6F7"

def uri(img):
    b = io.BytesIO(); img.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

icon = Image.open(ICON).convert("RGB").resize((256, 256), Image.LANCZOS)
phone = Image.open(SHOT).convert("RGB").crop((150, 680, 1140, 2100))

HTML = f"""<!doctype html><html><head><style>
@font-face {{ font-family:'InterOG'; src:url('file://{FONT}'); font-weight:100 900; }}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1200px;height:630px;overflow:hidden;background:{BG}}}
body{{font-family:'InterOG','Inter','DejaVu Sans',sans-serif;color:#F4F8FB;position:relative}}
.glow{{position:absolute;right:-140px;top:-80px;width:780px;height:780px;background:radial-gradient(circle,rgba(44,214,247,.18) 0%,rgba(44,214,247,0) 62%)}}
.warm{{position:absolute;left:-200px;bottom:-260px;width:640px;height:640px;background:radial-gradient(circle,rgba(255,138,61,.12) 0%,rgba(255,138,61,0) 65%)}}
.left{{position:absolute;left:64px;top:60px;bottom:60px;width:620px;display:flex;flex-direction:column;justify-content:center}}
.brand{{display:flex;align-items:center;gap:22px;margin-bottom:34px}}
.brand img{{width:104px;height:104px;border-radius:24px;box-shadow:0 0 0 1px rgba(44,214,247,.4),0 10px 30px rgba(0,0,0,.5)}}
.brand span{{font-size:46px;font-weight:800;letter-spacing:-.01em}}
h1{{font-size:58px;line-height:1.08;font-weight:800;letter-spacing:-.025em}}
h1 em{{font-style:normal;color:{ACCENT}}}
.sub{{margin-top:26px;font-size:26px;font-weight:500;color:#B3C2CF}}
.phone{{position:absolute;left:760px;top:60px;width:380px;border-radius:44px;overflow:hidden;box-shadow:0 0 0 2px #243241,0 30px 80px rgba(0,0,0,.6)}}
.phone img{{width:100%;display:block}}
</style></head><body><div class="glow"></div><div class="warm"></div>
<div class="left"><div class="brand"><img src="{uri(icon)}"><span>AirHand</span></div>
<h1>Every aircon in the house, <em>one&nbsp;screen</em></h1>
<div class="sub">A local remote for Mitsubishi Heavy air conditioners. iPhone and Android.</div></div>
<div class="phone"><img src="{uri(phone)}"></div></body></html>"""

def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=2)
        pg.set_content(HTML); pg.wait_for_timeout(400)
        png = pg.screenshot(); b.close()
    im = Image.open(io.BytesIO(png)).convert("RGB").resize((1200, 630), Image.LANCZOS)
    im.save(OUT, "JPEG", quality=88, optimize=True)
    print("wrote", OUT)

if __name__ == "__main__":
    main()
