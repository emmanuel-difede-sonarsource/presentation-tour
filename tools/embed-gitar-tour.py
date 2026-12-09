#!/usr/bin/env python3
"""Embed the Gitar tour (git submodule gitar-tour/) into index.html as one base64 page.

The tour links design/gitar/tokens.css and its SVG logos by relative path. This script
inlines the stylesheet as a <style> block and each SVG as a data URI, checks that no
design/gitar/ reference is left, then writes the result as GITAR_TOUR in index.html, so
index.html stays a single self-contained file. Rerun it after updating the submodule:

    git submodule update --remote gitar-tour && python3 tools/embed-gitar-tour.py
"""
import base64
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOUR = ROOT / 'gitar-tour'
PAGE = ROOT / 'index.html'

html = (TOUR / 'index.html').read_text(encoding='utf-8')

css_link = '<link rel="stylesheet" href="design/gitar/tokens.css">'
if css_link not in html:
    sys.exit(f'gitar-tour/index.html no longer contains {css_link!r}: update this script')
css = (TOUR / 'design/gitar/tokens.css').read_text(encoding='utf-8')
html = html.replace(css_link, f'<style>\n{css}</style>')


def svg_uri(m):
    data = (TOUR / m.group(0)).read_bytes()
    return 'data:image/svg+xml;base64,' + base64.b64encode(data).decode()


html = re.sub(r'design/gitar/[\w./-]+\.svg', svg_uri, html)
# Glob patterns (e.g. gitar-icon-*.svg in a code comment) are prose, not loadable paths.
left = [r for r in re.findall(r'design/gitar/[^"\'\s)]*', html) if '*' not in r]
if left:
    sys.exit(f'unresolved design/gitar references: {sorted(set(left))}')

blob = base64.b64encode(html.encode('utf-8')).decode()
page = PAGE.read_text(encoding='utf-8')
page, n = re.subn(r"^const GITAR_TOUR = '[^']*';$", f"const GITAR_TOUR = '{blob}';", page, flags=re.M)
if n != 1:
    sys.exit(f"expected one `const GITAR_TOUR = '...';` line in index.html, found {n}")
PAGE.write_text(page, encoding='utf-8')
print(f'embedded gitar-tour {len(html)} bytes ({len(blob)} base64) into index.html')
