#!/usr/bin/env python3
"""Check that index.html carries the current gitar-tour and stays self-contained.

Decodes GITAR_TOUR from index.html and fails if:
- it differs from what tools/embed-gitar-tour.py would produce now (stale embed),
- the embedded tour still references a local file (src/href/url() that is not
  http(s), data:, blob:, a #fragment, about:, mailto: or javascript: URL),
- index.html itself references a local file outside the embedded tour.
"""
import base64
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
PAGE = ROOT / 'index.html'

REF = re.compile(r'''(?:\b(?:src|href)\s*=\s*["']|url\(\s*["']?)([^"')\s]+)''')
OK = re.compile(r'^(?:https?:|data:|blob:|#|javascript:|mailto:|about:|\$\{)')


def local_refs(text):
    return sorted({m.group(1) for m in REF.finditer(text) if not OK.match(m.group(1))})


page = PAGE.read_text(encoding='utf-8')
m = re.search(r"^const GITAR_TOUR = '([^']*)';$", page, flags=re.M)
if not m:
    sys.exit('no GITAR_TOUR line in index.html')
tour = base64.b64decode(m.group(1)).decode('utf-8')

errors = []
if refs := local_refs(tour):
    errors.append(f'embedded tour references local files: {refs}')
if refs := local_refs(page.replace(m.group(1), '')):
    errors.append(f'index.html references local files: {refs}')

# Re-run the embedder on a scratch copy of the page and compare.
before = page
subprocess.run([sys.executable, str(ROOT / 'tools/embed-gitar-tour.py')], check=True,
               stdout=subprocess.DEVNULL)
after = PAGE.read_text(encoding='utf-8')
if after != before:
    PAGE.write_text(before, encoding='utf-8')
    errors.append('GITAR_TOUR is stale: rerun tools/embed-gitar-tour.py')

if errors:
    sys.exit('\n'.join(errors))
print(f'ok: GITAR_TOUR matches gitar-tour/ ({len(tour)} bytes), no local file references')
