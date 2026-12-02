#!/usr/bin/env python3
"""Exporta mestres prontos de logo conforme um manifesto JSON, sem recoloração.

Uso: python3 export_logo_package.py /caminho/Logo --manifest exports.json
O manifesto contém `exports`: source/output relativos à pasta Logo, width,
height opcional, background opcional, inset opcional (fração por lado),
opaque opcional (remove alpha) e ico_sizes opcional. SVG, PNG, JPG, PDF e ICO.
"""
import argparse
import copy
import io
import json
import os
from pathlib import Path
import tempfile
import xml.etree.ElementTree as ET
import cairosvg
from PIL import Image

NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)

def inside(root, value):
    path = (root / value).resolve()
    if not path.is_relative_to(root):
        raise ValueError(f'Caminho fora da pasta Logo: {value}')
    return path

def prepare(root, item):
    source = inside(root, item['source'])
    output = inside(root, item['output'])
    if source == output:
        raise ValueError('Exportação não pode substituir o mestre.')
    svg = ET.parse(source).getroot()
    if svg.tag != f'{{{NS}}}svg':
        raise ValueError(f'Mestre não é SVG: {source.name}')
    for element in svg.iter():
        if element.tag in {f'{{{NS}}}text', f'{{{NS}}}image', f'{{{NS}}}foreignObject'}:
            raise ValueError(f'Mestre deve usar contornos e geometria: {source.name}')
        for key, value in element.attrib.items():
            if key.endswith('href') and not value.startswith('#'):
                raise ValueError(f'Recurso externo no mestre: {source.name}')
    x, y, sw, sh = map(float, svg.attrib['viewBox'].replace(',', ' ').split())
    if sw <= 0 or sh <= 0:
        raise ValueError('viewBox inválido.')
    width = int(item['width'])
    height = int(item.get('height', round(width * sh / sw)))
    inset = float(item.get('inset', 0))
    if min(width, height) < 1 or max(width, height) > 16384 or not 0 <= inset < .5:
        raise ValueError('Dimensão ou margem inválida.')
    fmt = output.suffix.lower().removeprefix('.')
    if fmt not in {'svg', 'png', 'jpg', 'jpeg', 'pdf', 'ico'}:
        raise ValueError(f'Formato não suportado: {fmt}')
    bg = item.get('background')
    if fmt in {'jpg', 'jpeg'} and not bg:
        raise ValueError('JPG precisa de fundo explícito.')
    if item.get('opaque') and not bg:
        raise ValueError('Exportação opaca precisa de fundo explícito.')
    outer = ET.Element(f'{{{NS}}}svg', {'viewBox': f'0 0 {width} {height}',
                                         'width': str(width), 'height': str(height)})
    if bg:
        ET.SubElement(outer, f'{{{NS}}}rect', {'width': str(width), 'height': str(height), 'fill': bg})
    scale = min(width * (1 - 2 * inset) / sw, height * (1 - 2 * inset) / sh)
    dx = (width - sw * scale) / 2 - x * scale
    dy = (height - sh * scale) / 2 - y * scale
    group = ET.SubElement(outer, f'{{{NS}}}g', {'transform': f'translate({dx} {dy}) scale({scale})'})
    for element in svg:
        group.append(copy.deepcopy(element))
    return output, fmt, ET.tostring(outer), width, height

def render(fmt, svg, width, height, item):
    if fmt == 'svg':
        return svg
    if fmt == 'pdf':
        return cairosvg.svg2pdf(bytestring=svg)
    png = cairosvg.svg2png(bytestring=svg, output_width=width, output_height=height)
    if fmt == 'png' and not item.get('opaque'):
        return png
    image = Image.open(io.BytesIO(png))
    buf = io.BytesIO()
    if fmt == 'png':
        if image.convert('RGBA').getchannel('A').getextrema() != (255, 255):
            raise ValueError('Fundo não cobre toda a imagem opaca.')
        image.convert('RGB').save(buf, format='PNG')
    elif fmt in {'jpg', 'jpeg'}:
        image.convert('RGB').save(buf, format='JPEG', quality=95)
    else:
        sizes = [int(s) for s in item.get('ico_sizes', [16, 32, 48])]
        if width != height or not sizes or min(sizes) < 1 or max(sizes) > min(width, 256):
            raise ValueError('ICO requer base quadrada e tamanhos até 256 px.')
        image.save(buf, format='ICO', sizes=[(s, s) for s in sizes])
    return buf.getvalue()

def export(root, manifest):
    root = Path(root).resolve()
    items = json.loads(Path(manifest).read_text(encoding='utf-8'))['exports']
    prepared = [prepare(root, item) for item in items]
    outputs = [entry[0] for entry in prepared]
    if len(outputs) != len(set(outputs)):
        raise ValueError('Saídas duplicadas no manifesto.')
    for item, (output, fmt, svg, width, height) in zip(items, prepared):
        data = render(fmt, svg, width, height, item)
        output.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as temp:
            temp.write(data)
            name = temp.name
        try:
            os.replace(name, output)
        finally:
            Path(name).unlink(missing_ok=True)
    return len(prepared)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('logo_dir')
    parser.add_argument('--manifest', required=True)
    args = parser.parse_args()
    count = export(args.logo_dir, args.manifest)
    print(f'{count} arquivos exportados sem alterar os mestres.')

if __name__ == '__main__':
    main()
