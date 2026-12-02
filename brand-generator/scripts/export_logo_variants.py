#!/usr/bin/env python3
"""Gera PNG/JPG (e usos incorretos) a partir dos 4 SVGs mestres do logo.

Uso:
    python3 export_logo_variants.py <pasta-Logo> --brand "#2F5BEA" \
        --dark "#333252" --light "#F2EEE2" [--misuse]

Espera <pasta-Logo>/SVG/logo_*.svg com fill único na cor da marca (--brand).
Gera:
  PNG/<base>_1.png  cor da marca   (transparente)
  PNG/<base>_2.png  escuro (--dark)
  PNG/<base>_3.png  branco #FFFFFF
  JPG/<base>_1.jpg  cor da marca sobre fundo --light
  JPG/<base>_2.jpg  escuro sobre fundo --light
  Misuse/ (com --misuse): esticado, cor errada, sombra, rotacionado

Nomes de saída seguem a convenção legada da skill:
  logo_1 -> logo_lockup1 · logo_2 -> logo_lockup2 · logo_3 -> logotipo · logo_4 -> simbolo

Rasteriza via Chrome headless (fiel ao SVG). Requer google-chrome e PIL.
"""
import argparse
import os
import shutil
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageFilter

BASENAMES = {"logo_1": "logo_lockup1", "logo_2": "logo_lockup2",
             "logo_3": "logotipo", "logo_4": "simbolo"}
TARGET = 1500  # px no lado maior


def svg_dims(svg: str) -> tuple[float, float]:
    m = re.search(r'viewBox="[\d.\-]+\s+[\d.\-]+\s+([\d.]+)\s+([\d.]+)"', svg)
    if m:
        return float(m.group(1)), float(m.group(2))
    w = re.search(r'width="([\d.]+)', svg)
    h = re.search(r'height="([\d.]+)', svg)
    if w and h:
        return float(w.group(1)), float(h.group(1))
    raise SystemExit("SVG sem viewBox/width/height detectável")


def recolor(svg: str, src: str, dst: str) -> str:
    out, n = re.subn(re.escape(src), dst, svg, flags=re.IGNORECASE)
    if n == 0:
        print(f"  AVISO: cor {src} não encontrada no SVG (fills atuais: "
              f"{sorted(set(re.findall(r'fill=.([#a-zA-Z0-9]+)', svg)))})", file=sys.stderr)
    return out


def rasterize(browser: str, svg: str, w: int, h: int, out_png: Path) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(f"<!doctype html><style>*{{margin:0}}body{{background:transparent}}"
                f"svg{{display:block;width:{w}px;height:{h}px}}</style>{svg}")
        html = f.name
    subprocess.run(
        [browser, "--headless", "--no-sandbox", "--hide-scrollbars",
         "--default-background-color=00000000",
         f"--window-size={w},{h}", f"--screenshot={out_png}", f"file://{html}"],
        check=True, capture_output=True)
    Path(html).unlink()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("logo_dir")
    ap.add_argument("--brand", required=True)
    ap.add_argument("--dark", required=True)
    ap.add_argument("--light", required=True)
    ap.add_argument("--misuse", action="store_true")
    args = ap.parse_args()
    browser = os.environ.get("CHROME_BIN") or shutil.which("google-chrome") or shutil.which("chromium")
    if not browser:
        ap.error("Instale Chrome ou Chromium, ou defina CHROME_BIN com o caminho do executável.")

    root = Path(args.logo_dir)
    svgs = sorted((root / "SVG").glob("logo_*.svg"))
    if not svgs:
        raise SystemExit(f"nenhum SVG em {root/'SVG'}")
    (root / "PNG").mkdir(exist_ok=True)
    (root / "JPG").mkdir(exist_ok=True)

    for path in svgs:
        svg = path.read_text()
        w0, h0 = svg_dims(svg)
        scale = TARGET / max(w0, h0)
        w, h = round(w0 * scale), round(h0 * scale)
        base = BASENAMES.get(path.stem, path.stem)

        variants = {1: args.brand, 2: args.dark, 3: "#FFFFFF"}
        for i, color in variants.items():
            png = root / "PNG" / f"{base}_{i}.png"
            cur_svg = svg
            if i == 2:
                # Todo escuro: substitui cor da marca por dark
                cur_svg = recolor(cur_svg, args.brand, args.dark)
            elif i == 3:
                # Todo branco: substitui tanto a marca quanto o dark por branco
                cur_svg = recolor(cur_svg, args.brand, "#FFFFFF")
                cur_svg = recolor(cur_svg, args.dark, "#FFFFFF")
            rasterize(browser, cur_svg, w, h, png)
            print(f"  {png.name} {w}x{h}")

        # JPGs sobre fundo claro (variantes 1 e 2, com margem)
        for i in (1, 2):
            img = Image.open(root / "PNG" / f"{base}_{i}.png").convert("RGBA")
            pad = round(max(w, h) * 0.08)
            bg = Image.new("RGB", (w + 2 * pad, h + 2 * pad), args.light)
            bg.paste(img, (pad, pad), img)
            jpg = root / "JPG" / f"{base}_{i}.jpg"
            bg.save(jpg, quality=92)
            print(f"  {jpg.name}")

    if args.misuse:
        mis = root / "Misuse"
        mis.mkdir(exist_ok=True)
        main_png = root / "PNG" / "logo_lockup1_1.png"
        if not main_png.exists():
            main_png = root / "PNG" / sorted(p.name for p in (root / "PNG").glob("*_1.png"))[0]
        img = Image.open(main_png).convert("RGBA")
        w, h = img.size
        img.resize((round(w * 1.45), h)).save(mis / "esticado.png")
        img.rotate(12, expand=True).save(mis / "rotacionado.png")
        r, g, b, a = img.split()
        red = Image.merge("RGBA", (a.point(lambda v: 226), a.point(lambda v: 61),
                                   a.point(lambda v: 45), a))
        red.save(mis / "cor_errada.png")
        shadow = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
        sh = Image.new("RGBA", img.size, (0, 0, 0, 160))
        shadow.paste(sh, (28, 28), a)
        shadow = shadow.filter(ImageFilter.GaussianBlur(8))
        shadow.paste(img, (10, 10), img)
        shadow.save(mis / "sombra.png")
        print("  Misuse/: esticado, rotacionado, cor_errada, sombra")

    print("OK")


if __name__ == "__main__":
    main()
