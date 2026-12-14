#!/usr/bin/env python3
"""Check local links, recursively included TeX, labels and bibliography, not proofs."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
errors = []
for source in ROOT.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', source.read_text(encoding='utf-8')):
        if '://' in link or link.startswith('#'):
            continue
        path = link.split('#', 1)[0]
        if path and not (source.parent / path).exists():
            errors.append(f'{source.relative_to(ROOT)}: missing {path}')

seen = set()
def read_tex(path):
    if path in seen:
        errors.append(f'repeated or cyclic TeX inclusion: {path}')
        return ''
    seen.add(path)
    if not path.exists():
        errors.append(f'missing TeX input: {path}')
        return ''
    text = path.read_text(encoding='utf-8')
    for name in re.findall(r'\\(?:input|include)\{([^}]+)\}', text):
        target = ROOT / 'papers' / name
        if not target.suffix:target = target.with_suffix('.tex')
        text += '\n' + read_tex(target.resolve())
    return text

tex = read_tex((ROOT / 'papers/catres-ai.tex').resolve())
bib = (ROOT / 'papers/references.bib').read_text(encoding='utf-8')
keys = set(re.findall(r'@\w+\{([^,]+),', bib))
for chunk in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}', tex):
    for key in chunk.split(','):
        if key.strip() not in keys:errors.append(f'missing citation {key}')
labels = re.findall(r'\\label\{([^}]+)\}', tex)
if len(labels) != len(set(labels)):errors.append('duplicate TeX labels')
for label in re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', tex):
    if label not in labels:errors.append(f'missing TeX label {label}')
if '\\documentclass[a4paper,11pt]{ltjsarticle}' not in tex:
    errors.append('main document must remain Japanese LuaLaTeX')
if errors:raise SystemExit('\n'.join(errors))
print(f'Local links, {len(seen)} TeX sources, citations and labels: OK (not a proof check).')
