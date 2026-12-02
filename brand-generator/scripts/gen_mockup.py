#!/usr/bin/env python3
"""Gera mockup fotorrealista via Gemini (image gen) com referências da marca.

Uso:
    python3 gen_mockup.py --prompt-file prompt.txt --out mockup_ooh.png \
        --refs Logo/PNG/logo_lockup1_1.png arte_peca.png --aspect 16:9 [--temp 0.55] [--model X]

- Descreva câmera, iluminação, superfícies e restrições no arquivo de prompt.
- refs: imagens anexadas ANTES do texto (ordem importa; a 1ª é a âncora principal:
  use a arte/lockup que o Gemini deve reproduzir fielmente na cena).
- Configure GEMINI_API_KEY no ambiente.
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_MODEL = "nano-banana-pro-preview"


def api_key() -> str:
    k = os.environ.get("GEMINI_API_KEY")
    if not k:
        sys.exit("GEMINI_API_KEY não encontrada no ambiente")
    return k


def inline(path: str) -> dict:
    mime = "image/png" if path.lower().endswith(".png") else "image/jpeg"
    data = base64.standard_b64encode(Path(path).read_bytes()).decode()
    return {"inline_data": {"mime_type": mime, "data": data}}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt-file", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--refs", nargs="*", default=[])
    ap.add_argument("--aspect", default="16:9")
    ap.add_argument("--size", default="2K", choices=["1K", "2K", "4K"])
    ap.add_argument("--temp", type=float, default=0.55)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    args = ap.parse_args()

    prompt = Path(args.prompt_file).read_text()
    parts = [inline(r) for r in args.refs]
    parts.append({"text": prompt})

    payload = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "responseModalities": ["IMAGE"],
            "temperature": args.temp,
            "imageConfig": {"aspectRatio": args.aspect, "imageSize": args.size},
        },
    }
    url = (f"https://generativelanguage.googleapis.com/v1beta/models/"
           f"{args.model}:generateContent?key={api_key()}")
    req = urllib.request.Request(url, data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=360) as resp:
            data = json.loads(resp.read())
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code} {e.reason}: {e.read().decode()[:600]}")

    for cand in data.get("candidates", []):
        for part in cand.get("content", {}).get("parts", []):
            il = part.get("inlineData") or part.get("inline_data")
            if il and il.get("data"):
                out = Path(args.out)
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(base64.b64decode(il["data"]))
                print(f"OK: {out} ({out.stat().st_size // 1024}KB)")
                return
            if part.get("text"):
                print(f"TEXT: {part['text'][:300]}", file=sys.stderr)
    sys.exit("nenhuma imagem no retorno")


if __name__ == "__main__":
    main()
