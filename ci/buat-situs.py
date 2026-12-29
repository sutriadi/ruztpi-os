#!/usr/bin/env python3
"""Build site/index.html (Indonesian) and site/en/index.html (English).

The text and the app lists are in site/data/id.json and site/data/en.json; the page layout is
ci/templat-situs.html. The pages are written out whole, so they also work without JavaScript (Ruztpi
Browser). In a browser with JavaScript, site/situs.js loads the JSON again and fills the page from it.
The address of the JSON (and of the script) carries a hash of its content as its version, so a changed
file is never read from an old cache. Both languages must have the same keys and the same apps.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / 'site'
OUTPUT = {'id': SITE / 'index.html', 'en': SITE / 'en' / 'index.html'}


def versioned(address):
    """The address of a file in site/, with a hash of its content as the version."""
    return f'{address}?v={hashlib.sha256((SITE / address).read_bytes()).hexdigest()[:10]}'


def shape(data):
    """What must be equal between the languages: the keys, and each app's icon and package."""
    if isinstance(data, list):
        return [(app['ikon'], app.get('paket')) for app in data]
    if isinstance(data, dict):
        return {key: shape(value) for key, value in data.items()}
    return None


def app_item(app):
    package = f'<span><code>{app["paket"]}</code></span>' if 'paket' in app else ''
    return (f'      <li><img src="ikon/{app["ikon"]}.png" width="48" height="48" alt="">'
            f'<div><b>{app["nama"]}</b><span>{app["ket"]}</span>{package}</div></li>')


def build(data, template):
    page = re.sub(r'\{\{#(\w+)\}\}', lambda m: '\n'.join(map(app_item, data[m[1]])), template)

    def text(match):
        value = data[match[1]][match[2]]
        return value.replace('{jumlah}', str(len(data['bawaan'])))

    page = re.sub(r'\{\{(\w+)\.([\w-]+)\}\}', text, page)
    page = re.sub(r'\{\{(skrip|json|akar)\}\}', r'@@\1@@', page)
    if '{{' in page:
        sys.exit('unfilled field in the page: ' + page[page.index('{{'):][:60])
    return page


def main():
    template = (ROOT / 'ci' / 'templat-situs.html').read_text(encoding='utf-8')
    data = {code: json.loads((SITE / 'data' / f'{code}.json').read_text(encoding='utf-8')) for code in OUTPUT}
    if shape(data['id']) != shape(data['en']):
        sys.exit('site/data/id.json and en.json differ in their keys or apps')
    for code, path in OUTPUT.items():
        root = '' if path.parent == SITE else '../'
        page = build(data[code], template)
        if root:
            page = re.sub(r'\b(src|href)="(?=(?:ikon|gambar|browser|video)/|gaya\.css")', r'\1="' + root, page)
        for field, value in (('skrip', root + versioned('situs.js')),
                             ('json', root + versioned(f'data/{code}.json')), ('akar', root)):
            page = page.replace('@@%s@@' % field, value)
        path.parent.mkdir(exist_ok=True)
        path.write_text(page, encoding='utf-8')


if __name__ == '__main__':
    main()
