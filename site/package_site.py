"""Overlay the public catalog on a verified existing site archive.

Usage: python site/package_site.py <existing.zip> <output.zip>
Retains every existing resource, including original signed software downloads.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import sys

source, target = map(Path, sys.argv[1:])
if source.resolve() == target.resolve():
    raise SystemExit('Use a new output path to preserve the existing deployment archive.')
root = Path(__file__).resolve().parent
overlays = {str(p.relative_to(root)).replace('\\', '/'): p.read_bytes()
            for p in root.rglob('*') if p.is_file() and p.suffix in {'.html', '.css', '.png', '.webp', '.js'}}
with ZipFile(source) as old:
    files = {name: old.read(name) for name in old.namelist() if not name.endswith('/')}
original = dict(files)
files.update(overlays)
target.parent.mkdir(parents=True, exist_ok=True)
with ZipFile(target, 'w', ZIP_DEFLATED) as out:
    for name, data in sorted(files.items()):
        out.writestr(name, data)
with ZipFile(target) as out:
    assert out.testzip() is None
    for name, data in original.items():
        if name not in overlays:
            assert out.read(name) == data, name
print(f'Packaged {len(files)} files; retained all resources outside {len(overlays)} public page assets: {target}')
