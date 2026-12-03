#!/usr/bin/env python3
"""Build the standalone page; no runtime dependencies or requests."""
from pathlib import Path
import base64

ROOT = Path(__file__).resolve().parent


def build():
    template = (ROOT / 'template.html').read_text()
    scripts = '\n\n'.join((ROOT / name).read_text() for name in ('bot.js', 'engine.js', 'presentation.js', 'ui.js'))
    assert '</script' not in scripts.lower()
    font = lambda name: base64.b64encode((ROOT / 'fonts' / name).read_bytes()).decode()
    licenses = ''.join('/* '+(ROOT / 'fonts' / n).read_text()+' */\n' for n in ('LICENSE.txt', 'LICENSE-VT323.txt', 'LICENSE-IBMPlexMono.txt'))
    css = (licenses + (ROOT / 'style.css').read_text())
    for key, name in (('INTER_FONT_DATA', 'InterVariable.woff2'), ('VT323_DATA', 'VT323-Regular.woff2'), ('PLEX400_DATA', 'IBMPlexMono-400.woff2'), ('PLEX500_DATA', 'IBMPlexMono-500.woff2'), ('PLEX600_DATA', 'IBMPlexMono-600.woff2')):
        css = css.replace(key, font(name))
    output = template.replace('/* INLINE_GAME */', scripts).replace('/* INLINE_STYLES */', css)
    (ROOT / 'index.html').write_text(output)
    print(f'Built demo/index.html ({len(output.encode()):,} bytes)')


if __name__ == '__main__':
    build()
