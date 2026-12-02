#!/usr/bin/env python3
"""Gera Cores/Paleta Cromática.pdf (1 slide 1920x1080, padrão de entrega da skill).

Uso:
    python3 palette_pdf.py "Marca" /path/Cores/ --colors colors.json

colors.json: lista ordenada de objetos:
    {"name": "Azul Base", "hex": "#2F5BEA", "rgb": "47, 91, 234",
     "cmyk": "80, 61, 0, 8", "pantone": "2728 C", "role": "principal"}
roles: principal | secundaria | realce | fundo | escura
Layout: principal e secundária em cards altos, realces em grid, fundo e
escura em barras largas na base. Requer google-chrome.
"""
import argparse
import os
import shutil
import json
import subprocess
import tempfile
from pathlib import Path


def luminance(hexcolor: str) -> float:
    h = hexcolor.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def card(c: dict, cls: str) -> str:
    text = "#1c1c1c" if luminance(c["hex"]) > 0.45 else "#ffffff"
    rows = "".join(
        f"<div class='row'><span>{k.upper()}</span><b>{c[k]}</b></div>"
        for k in ("hex", "rgb", "cmyk", "pantone") if c.get(k))
    return (f"<div class='card {cls}' style='background:{c['hex']};color:{text}'>"
            f"<h2>{c['name']}</h2><div class='meta'>{rows}</div></div>")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("brand")
    ap.add_argument("dest")
    ap.add_argument("--colors", required=True, help="path do JSON")
    ap.add_argument("--font-file", help="TTF/OTF da fonte de texto da marca (opcional)")
    args = ap.parse_args()
    browser = os.environ.get("CHROME_BIN") or shutil.which("google-chrome") or shutil.which("chromium")
    if not browser:
        ap.error("Instale Chrome ou Chromium, ou defina CHROME_BIN com o caminho do executável.")

    font_css = ""
    family = "Arial, sans-serif"
    if args.font_file:
        fp = Path(args.font_file).resolve()
        font_css = ("@font-face { font-family: 'BrandText'; "
                    f"src: url('file://{fp}'); }}\n")
        family = "'BrandText', Arial, sans-serif"

    colors = json.loads(Path(args.colors).read_text())
    tall = [c for c in colors if c["role"] in ("principal", "secundaria")]
    grid = [c for c in colors if c["role"] == "realce"]
    bars = [c for c in colors if c["role"] in ("fundo", "escura")]

    html = f"""<!doctype html><meta charset="utf-8"><style>
{font_css}@page {{ size: 1920px 1080px; margin: 0 }}
* {{ margin:0; box-sizing:border-box; font-family: {family} }}
body {{ width:1920px; height:1080px; background:#fff; padding:60px; display:flex;
       flex-direction:column; gap:16px }}
.top {{ flex:1; display:flex; gap:16px }}
.tall-wrap {{ flex:2; display:flex; gap:16px }}
.grid {{ flex:1.6; display:grid; grid-template-columns:1fr 1fr; gap:16px }}
.card {{ border-radius:24px; padding:36px; display:flex; flex-direction:column;
        justify-content:flex-end }}
.card.tall {{ flex:1 }}
.card h2 {{ font-size:34px; font-weight:600; margin-bottom:14px }}
.row {{ display:flex; gap:18px; font-size:16px; line-height:1.7 }}
.row span {{ width:90px; opacity:.75 }}
.bars {{ display:flex; gap:16px; height:120px }}
.bars .card {{ flex:1; flex-direction:row; align-items:center; gap:40px;
              padding:0 40px; border-radius:20px }}
.bars h2 {{ margin:0 }}
.bars .meta {{ display:grid; grid-template-columns:1fr 1fr; column-gap:36px }}
</style><body>
<div class="top">
  <div class="tall-wrap">{"".join(card(c, "tall") for c in tall)}</div>
  <div class="grid">{"".join(card(c, "") for c in grid)}</div>
</div>
<div class="bars">{"".join(card(c, "") for c in bars)}</div>
</body>"""

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html)
        tmp = f.name
    out = Path(args.dest)
    out.mkdir(parents=True, exist_ok=True)
    pdf = out / "Paleta Cromática.pdf"
    subprocess.run([
        browser, "--headless", "--no-sandbox", "--no-pdf-header-footer",
        f"--print-to-pdf={pdf}", f"file://{tmp}"], check=True, capture_output=True)
    Path(tmp).unlink()
    print(f"OK: {pdf}")


if __name__ == "__main__":
    main()
