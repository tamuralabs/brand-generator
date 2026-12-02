---
version: <alpha | v1 | v2 | …>
name: <Brand Name>
description: |
  <2–4 sentence prose description of the system signature, the same one you use as Section 1's opener.>

colors:
  <token-name>: "<#hex>"
  …

typography:
  <token-name>:
    fontFamily: <Font Name>
    fontSize: <Npx>
    fontWeight: <weight>
    lineHeight: <ratio>
    letterSpacing: <em or 0>
    textTransform: <uppercase | none>  # only if applicable
  …

rounded:
  none: 0px
  sm: <Npx>
  md: <Npx>
  lg: <Npx>
  full: 9999px

spacing:
  xxs: 2px
  xs: 4px
  sm: 8px
  md: 12px
  lg: 18px
  xl: 24px
  xxl: 30px
  section: <Npx>

components:
  <component-name>:
    backgroundColor: "{colors.<token>}"
    textColor: "{colors.<token>}"
    typography: "{typography.<token>}"
    rounded: "{rounded.<token>}"
    padding: <e.g. 16px 32px>
    height: <Npx>      # if applicable
    size: <Npx>        # if applicable (icon-circular, swatch-dot)
  …
---

## Overview

<1–3 paragraph signature description, ending with **Key Characteristics:** list>

## Colors

> **Source pages / sources of truth:** <where the palette was extracted from>

### Brand & Accent
- **<Name>** (`{colors.<token>}` · `#hex`): <role and rationale>
…

### Surface
…

### Text
…

### Semantic
…

### Category Accents
…

## Typography

### Font Family
- **<Font>** (<role>) <description, fallback chain>

### Hierarchy

| Token | Size | Weight | Line Height | Letter Spacing | Use |
|---|---|---|---|---|---|
| `{typography.display-campaign}` | … | … | … | … | … |
…

### Principles
<paragraph>

### Note on Font Substitutes
<paragraph>

## Layout

### Spacing System
- **Base unit:** <4 | 8>px
- **Tokens:** `{spacing.xxs}` (2px) · … · `{spacing.section}` (Npx)
- **Universal rhythm:** <paragraph>
- **Card internal padding:** <rule>

### Grid & Container
- **Max width:** …
- **Column patterns:** …
- **Filter sidebar:** …

### Whitespace Philosophy
<paragraph>

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| 0 · Flat | … | … |
| 1 · Hairline divider | … | … |
| 2 · Inset bottom-line | … | … |

### Decorative Depth
<paragraph>

## Shapes

### Border Radius Scale

| Token | Value | Use |
|---|---|---|
| `{rounded.none}` | 0px | … |
| `{rounded.sm}` | … | … |
| `{rounded.md}` | … | … |
| `{rounded.lg}` | … | … |
| `{rounded.full}` | 9999px | … |

### Photography Geometry
<paragraph: aspect ratios, full-bleed rules, thumbnail rail patterns>

## Components

> **Hover states policy:** <documented | not documented per system policy>. Each spec covers Default and Active/Pressed only; variants live as separate `components:` entries in the front matter.

### Buttons
**`button-primary`**: <role>
- <bullet describing tokens, dimensions, behavior>
…

### Inputs & Forms
…

### Cards & Containers
…

### Navigation
…

### Signature Components
…

## Do's and Don'ts

### Do
- ✅ <token-referencing rule>
…

### Don't
- ❌ <token-referencing rule>
…

## Responsive Behavior

### Breakpoints

| Name | Width | Key Changes |
|---|---|---|
| ultrawide | 1920px+ | … |
| desktop-large | 1440px | … |
| desktop | 1200px | … |
| desktop-small | 1024px | … |
| tablet | 1023–961px | … |
| tablet-narrow | 960–640px | … |
| mobile-landscape | 639–600px | … |
| mobile | 599–320px | … |

### Touch Targets
<paragraph>

### Collapsing Strategy
- <bullet>
…

### Image Behavior
- <bullet>
…

## Iteration Guide

1. <bullet>
…

## Known Gaps

- <bullet>
…
