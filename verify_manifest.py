#!/usr/bin/env python3
"""Read-only SHA-256 verification; run from package root: python verify_manifest.py"""
from pathlib import Path
import csv, hashlib, sys
base = Path(__file__).resolve().parent
manifest = base / 'audit' / 'SHA256_MANIFEST.csv'
if not manifest.is_file():
    sys.exit(f'Missing manifest: {manifest}')
problems = []
with manifest.open(encoding='utf-8-sig', newline='') as fh:
    for row in csv.DictReader(fh):
        path = base / row['relative_path']
        if not path.is_file():
            problems.append(f'MISSING {row["relative_path"]}')
            continue
        h=hashlib.sha256()
        with path.open('rb') as f:
            for block in iter(lambda: f.read(1024*1024),b''):
                h.update(block)
        if h.hexdigest() != row['sha256']:
            problems.append(f'MISMATCH {row["relative_path"]}')
print(f'Manifest checked. Issues: {len(problems)}')
for e in problems:
    print(e)
sys.exit(1 if problems else 0)
