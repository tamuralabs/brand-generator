#!/usr/bin/env python3
"""WCAG contrast checker for DESIGN.md text-on-surface pairs.

Computes the WCAG 2.x relative-luminance contrast ratio for each
(text_hex, surface_hex) pair and reports PASS / FAIL against:
  - body text: needs >= 4.5:1
  - large text (>=18px bold, or >=24px regular): needs >= 3.0:1

Usage:
  # flat pairs on the command line (body tier is assumed):
  python3 check_contrast.py "#111111" "#ffffff"
  python3 check_contrast.py "#111111" "#ffffff" "#999999" "#ffffff"

  # richer input from JSON (lets you mark large text):
  python3 check_contrast.py --json pairs.json

JSON shape (a list, or an object with a "pairs" list):
  [
    {"label": "ink on canvas", "text": "#111111", "surface": "#ffffff"},
    {"label": "hero title", "text": "#ffffff", "surface": "#c9c9c9",
     "size": 48, "bold": true}
  ]

Exit code is 1 if any pair FAILS, else 0.
"""
import argparse
import json
import sys
from pathlib import Path

BODY_MIN = 4.5
LARGE_MIN = 3.0


def hex_to_rgb(value):
    h = str(value).strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError("invalid hex color: %r" % value)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def relative_luminance(rgb):
    def channel(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (channel(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg_hex, bg_hex):
    l1 = relative_luminance(hex_to_rgb(fg_hex))
    l2 = relative_luminance(hex_to_rgb(bg_hex))
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def is_large(size, bold, explicit):
    if explicit is not None:
        return bool(explicit)
    size = size or 0
    return (bold and size >= 18) or (size >= 24)


def evaluate(text, surface, size=None, bold=False, large=None, label=None):
    ratio = contrast_ratio(text, surface)
    large_tier = is_large(size, bold, large)
    threshold = LARGE_MIN if large_tier else BODY_MIN
    return {
        "label": label,
        "text": text,
        "surface": surface,
        "ratio": round(ratio, 2),
        "tier": "large" if large_tier else "body",
        "threshold": threshold,
        "result": "PASS" if ratio >= threshold else "FAIL",
    }


def load_pairs_from_json(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    items = data.get("pairs", []) if isinstance(data, dict) else data
    results = []
    for it in items:
        text = it.get("text") or it.get("fg")
        surface = it.get("surface") or it.get("bg")
        if not text or not surface:
            raise ValueError("each pair needs text/fg and surface/bg: %r" % it)
        results.append(
            evaluate(text, surface, it.get("size"), it.get("bold", False),
                     it.get("large"), it.get("label"))
        )
    return results


def main(argv=None):
    ap = argparse.ArgumentParser(description="WCAG contrast checker for DESIGN.md pairs.")
    ap.add_argument("--json", help="path to a JSON file of pairs")
    ap.add_argument("pairs", nargs="*", help="flat list: text_hex surface_hex [text_hex surface_hex ...]")
    args = ap.parse_args(argv)

    if args.json:
        results = load_pairs_from_json(args.json)
    elif args.pairs:
        if len(args.pairs) % 2 != 0:
            ap.error("provide pairs as text_hex surface_hex couples (even number of args)")
        results = [
            evaluate(args.pairs[i], args.pairs[i + 1])
            for i in range(0, len(args.pairs), 2)
        ]
    else:
        ap.error("provide pairs as positional args or via --json FILE")

    any_fail = False
    for r in results:
        any_fail = any_fail or r["result"] == "FAIL"
        label = "%s: " % r["label"] if r["label"] else ""
        print(
            "%-4s %s%s on %s  ratio %.2f:1  (need >= %s:1, %s)"
            % (r["result"], label, r["text"], r["surface"], r["ratio"], r["threshold"], r["tier"])
        )
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
