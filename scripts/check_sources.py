#!/usr/bin/env python3
"""Check local references and bibliography; not a proof checker."""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
errors=[]
for source in ROOT.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',source.read_text(encoding='utf-8')):
        if '://' in link or link.startswith('#'):
            continue
        path=link.split('#',1)[0]
        if path and not (source.parent/path).exists():
            errors.append(f'{source.relative_to(ROOT)}: missing {path}')
tex=(ROOT/'papers/catres-ai.tex').read_text(encoding='utf-8')
bib=(ROOT/'papers/references.bib').read_text(encoding='utf-8')
keys=set(re.findall(r'@\w+\{([^,]+),',bib))
for chunk in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',tex):
    for key in chunk.split(','):
        if key.strip() not in keys:errors.append(f'missing citation {key}')
labels=re.findall(r'\\label\{([^}]+)\}',tex)
if len(labels)!=len(set(labels)):errors.append('duplicate TeX labels')
for label in re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',tex):
    if label not in labels:errors.append(f'missing TeX label {label}')
if '\\documentclass[a4paper,11pt]{ltjsarticle}' not in tex:
    errors.append('main document must remain Japanese LuaLaTeX')
if errors:
    raise SystemExit('\n'.join(errors))
print('Local links, citation keys and TeX labels: OK (not a proof check).')
