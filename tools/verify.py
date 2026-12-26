"""Verify release contents against the bundled digest list. Run from the matching release checkout."""
from pathlib import Path
import hashlib
root=Path(__file__).resolve().parents[1]
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(4194304),b''):h.update(b)
 return h.hexdigest()
rows=(root/'SHA256SUMS').read_text(encoding='utf8').splitlines()
import sys
if '--source-only' in sys.argv:rows=[r for r in rows if '  models/' not in r]
for row in rows:
 h,name=row.split('  ',1)
 p=(root/name).resolve()
 if not p.is_file():raise FileNotFoundError(f'{name} missing. Download matching files from Releases and place both .blend files in models/.')
 if root not in p.parents or digest(p)!=h:raise ValueError(name)
print('Verified',len(rows),'files')
