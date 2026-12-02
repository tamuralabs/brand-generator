#!/usr/bin/env python3
"""Compile a DESIGN.md from captured tokens + prose blocks.

Reads a JSON payload (tokens: colors / typography / rounded / spacing /
components, plus a `prose` map keyed by body-section title), fills the
canonical skeleton in assets/DESIGN.template.md in section order, and emits
the finished DESIGN.md.

It enforces the anti-patterns the design-builder skill lists:
  1. every hex that appears in prose must own a named `colors.*` token;
  2. every component field must reference a `{token}`, never a literal hex.
Em-dash (U+2014) anywhere in the payload is a hard error, per the brand rule.

Usage:
  python3 compile_design_md.py payload.json -o DESIGN.md
  python3 compile_design_md.py payload.json            # writes to stdout
  python3 compile_design_md.py payload.json --check-only

Input JSON shape (all keys optional except what you want rendered):
  {
    "version": "alpha", "name": "Brand", "description": "one to four lines",
    "colors": {"ink": "#111111", ...},
    "typography": {"body-md": {"fontFamily": "Inter", "fontSize": "16px", ...}},
    "rounded": {"none": "0px", "sm": "4px", ...},
    "spacing": {"xxs": "2px", ..., "section": "64px"},
    "components": {"button-primary": {"backgroundColor": "{colors.ink}", ...}},
    "prose": {"Overview": "...", "Colors": "...", ...}
  }
"""
import argparse
import json
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_TEMPLATE = SCRIPT_DIR.parent / "assets" / "DESIGN.template.md"

HEX_RE = re.compile(r"#[0-9A-Fa-f]{3,8}\b")
HEX_FULL_RE = re.compile(r"^#[0-9A-Fa-f]{3,8}$")
TOKEN_REF_RE = re.compile(r"\{(colors|typography|rounded|spacing)\.([A-Za-z0-9\-]+)\}")
EM_DASH = "\u2014"  # the em-dash character (U+2014), banned by the brand rule


def split_front_matter(text):
    """Return the markdown body (everything after the front-matter fence)."""
    lines = text.split("\n")
    fences = [i for i, ln in enumerate(lines) if ln.strip() == "---"]
    if len(fences) >= 2:
        return "\n".join(lines[fences[1] + 1:])
    return text


def canonical_section_order(template_text):
    body = split_front_matter(template_text)
    return [ln[3:].strip() for ln in body.split("\n") if ln.startswith("## ")]


def validate(data):
    """Return (errors, warnings). errors abort compilation."""
    errors, warnings = [], []

    colors = data.get("colors", {}) or {}
    color_values = {str(v).lower() for v in colors.values()}
    prose = data.get("prose", {}) or {}
    components = data.get("components", {}) or {}

    # Anti-pattern 1: hex in prose without a named colors.* token.
    for section, block in prose.items():
        if not isinstance(block, str):
            continue
        for m in HEX_RE.finditer(block):
            if m.group(0).lower() not in color_values:
                errors.append(
                    "[prose.%s] hex %s appears in prose but no colors.* token holds it"
                    % (section, m.group(0))
                )

    # Anti-pattern 2: component field carries a literal hex instead of a token.
    for name, fields in components.items():
        for key, val in (fields or {}).items():
            if not isinstance(val, str):
                continue
            stripped = val.strip()
            if HEX_FULL_RE.match(stripped):
                errors.append(
                    "[components.%s.%s] literal hex %s; use a {colors.<token>} reference"
                    % (name, key, stripped)
                )
            elif HEX_RE.search(val):
                errors.append(
                    "[components.%s.%s] contains a literal hex; use a {token} reference"
                    % (name, key)
                )

    # Reference integrity: {ns.token} must resolve to a defined token (warning).
    known = {
        "colors": set(colors),
        "typography": set(data.get("typography", {}) or {}),
        "rounded": set(data.get("rounded", {}) or {}),
        "spacing": set(data.get("spacing", {}) or {}),
    }

    def check_refs(text, where):
        for m in TOKEN_REF_RE.finditer(text or ""):
            ns, key = m.group(1), m.group(2)
            if key not in known.get(ns, set()):
                warnings.append("[%s] unresolved token reference {%s.%s}" % (where, ns, key))

    for name, fields in components.items():
        for key, val in (fields or {}).items():
            if isinstance(val, str):
                check_refs(val, "components.%s.%s" % (name, key))
    for section, block in prose.items():
        if isinstance(block, str):
            check_refs(block, "prose.%s" % section)

    # Brand rule: no em-dash anywhere in emitted text.
    def scan_em(text, where):
        if isinstance(text, str) and EM_DASH in text:
            errors.append("[%s] contains em-dash (U+2014); banned by the brand rule" % where)

    scan_em(data.get("description", ""), "description")
    for section, block in prose.items():
        scan_em(block, "prose.%s" % section)

    return errors, warnings


def _yaml_scalar(value):
    """Quote hex and token-reference scalars; leave the rest bare."""
    s = str(value)
    if s.startswith("#") or s.startswith("{"):
        return '"%s"' % s
    return s


def emit_front_matter(data):
    out = ["---"]
    out.append("version: %s" % data.get("version", "alpha"))
    out.append("name: %s" % data.get("name", ""))

    desc = str(data.get("description", "")).strip()
    out.append("description: |")
    for line in desc.split("\n"):
        out.append("  " + line if line else "")

    out.append("")
    out.append("colors:")
    for token, hexv in (data.get("colors", {}) or {}).items():
        out.append('  %s: "%s"' % (token, hexv))

    out.append("")
    out.append("typography:")
    for role, props in (data.get("typography", {}) or {}).items():
        out.append("  %s:" % role)
        for pk, pv in (props or {}).items():
            out.append("    %s: %s" % (pk, pv))

    out.append("")
    out.append("rounded:")
    for token, value in (data.get("rounded", {}) or {}).items():
        out.append("  %s: %s" % (token, value))

    out.append("")
    out.append("spacing:")
    for token, value in (data.get("spacing", {}) or {}).items():
        out.append("  %s: %s" % (token, value))

    out.append("")
    out.append("components:")
    for name, fields in (data.get("components", {}) or {}).items():
        out.append("  %s:" % name)
        for fk, fv in (fields or {}).items():
            out.append("    %s: %s" % (fk, _yaml_scalar(fv)))

    out.append("---")
    return "\n".join(out)


def emit_body(data, section_order):
    prose = data.get("prose", {}) or {}
    out = []
    for section in section_order:
        out.append("## %s" % section)
        out.append("")
        block = prose.get(section)
        if isinstance(block, str) and block.strip():
            out.append(block.rstrip("\n"))
        else:
            out.append("> _TODO: capture the %s section during the interview._" % section)
        out.append("")
    return "\n".join(out).rstrip("\n") + "\n"


def compile_design(data, template_text):
    order = canonical_section_order(template_text)
    return emit_front_matter(data) + "\n\n" + emit_body(data, order)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Compile a DESIGN.md from tokens + prose JSON.")
    ap.add_argument("input_json", help="path to the JSON payload")
    ap.add_argument("-o", "--output", help="write DESIGN.md here (default: stdout)")
    ap.add_argument("--template", default=str(DEFAULT_TEMPLATE), help="path to DESIGN.template.md")
    ap.add_argument("--check-only", action="store_true", help="validate only, do not emit")
    args = ap.parse_args(argv)

    data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    errors, warnings = validate(data)

    for w in warnings:
        print("WARN  " + w, file=sys.stderr)
    if errors:
        for e in errors:
            print("ERROR " + e, file=sys.stderr)
        print("\nvalidation failed: %d error(s)" % len(errors), file=sys.stderr)
        return 1

    if args.check_only:
        print("validation passed", file=sys.stderr)
        return 0

    template_text = Path(args.template).read_text(encoding="utf-8")
    doc = compile_design(data, template_text)

    if args.output:
        Path(args.output).write_text(doc, encoding="utf-8")
        print("wrote %s" % args.output, file=sys.stderr)
    else:
        sys.stdout.write(doc)
    return 0


if __name__ == "__main__":
    sys.exit(main())
