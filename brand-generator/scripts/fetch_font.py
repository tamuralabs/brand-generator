#!/usr/bin/env python3
"""Baixa arquivos de fonte (TTF/OTF) do Fontsource ou Fontshare.

Uso:
    python3 fetch_font.py "Instrument Sans" /path/Tipografia/
    python3 fetch_font.py zodiak /path/Tipografia/ --weights 400,700

Tenta Fontsource (Google Fonts + open source) primeiro; se não achar,
tenta Fontshare (ITF: Satoshi, Zodiak, General Sans...). Sai com código 1
se nada foi baixado, para a skill saber que a fonte não está disponível.
"""
import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"}


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def try_fontsource(family: str, dest: Path, weights: list[int]) -> int:
    fid = slugify(family)
    try:
        meta = json.loads(get(f"https://api.fontsource.org/v1/fonts/{fid}"))
    except Exception:
        return 0
    variants = meta.get("variants", {})
    saved = 0
    for w in weights:
        for style in ("normal", "italic"):
            url = (
                variants.get(str(w), {})
                .get(style, {})
                .get("latin", {})
                .get("url", {})
                .get("ttf")
            )
            if not url:
                continue
            suffix = "Italic" if style == "italic" else ""
            out = dest / f"{meta.get('family', family).replace(' ', '')}-{w}{suffix}.ttf"
            try:
                data = get(url)
                if len(data) > 10_000:
                    out.write_bytes(data)
                    saved += 1
                    print(f"  fontsource: {out.name} ({len(data)//1024}KB)")
            except Exception as e:
                print(f"  aviso: falhou {url}: {e}", file=sys.stderr)
    return saved


def try_fontshare(family: str, dest: Path, weights: list[int]) -> int:
    fid = slugify(family)
    spec = ",".join(str(w) for w in weights)
    try:
        css = get(f"https://api.fontshare.com/v2/css?f[]={fid}@{spec}").decode()
    except Exception:
        return 0
    saved = 0
    for block in re.findall(r"@font-face\s*{[^}]+}", css):
        wm = re.search(r"font-weight:\s*(\d+)", block)
        sm = re.search(r"font-style:\s*(\w+)", block)
        urls = re.findall(r"url\(['\"]?((?:https:)?//[^)'\"]+\.(?:ttf|otf|woff2))['\"]?\)", block)
        if not (wm and urls):
            continue
        # preferir ttf/otf; woff2 como último recurso
        urls.sort(key=lambda u: 0 if u.endswith((".ttf", ".otf")) else 1)
        url = urls[0] if urls[0].startswith("https:") else "https:" + urls[0]
        ext = Path(url).suffix
        suffix = "Italic" if sm and sm.group(1) == "italic" else ""
        out = dest / f"{family.replace(' ', '')}-{wm.group(1)}{suffix}{ext}"
        try:
            data = get(url)
            if len(data) > 10_000:
                out.write_bytes(data)
                saved += 1
                print(f"  fontshare: {out.name} ({len(data)//1024}KB)")
        except Exception as e:
            print(f"  aviso: falhou {url}: {e}", file=sys.stderr)
    return saved


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("family")
    ap.add_argument("dest")
    ap.add_argument("--weights", default="400,500,700")
    args = ap.parse_args()

    weights = [int(w) for w in args.weights.split(",")]
    dest = Path(args.dest) / args.family.title().replace(" ", "_")
    dest.mkdir(parents=True, exist_ok=True)

    print(f"Baixando '{args.family}' pesos {weights} -> {dest}")
    n = try_fontsource(args.family, dest, weights)
    if n == 0:
        n = try_fontshare(args.family, dest, weights)
    if n == 0:
        print(f"ERRO: nenhum arquivo baixado para '{args.family}'. Escolha outra fonte.", file=sys.stderr)
        sys.exit(1)
    print(f"OK: {n} arquivos em {dest}")


if __name__ == "__main__":
    main()
