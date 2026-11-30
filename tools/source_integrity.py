"""Compare data bytes to the trusted template commit with Git checkout filters."""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
INITIAL='4bc2a5054531e155f72d836ab63169f16b49b911'

def digest(data): return hashlib.sha256(data).hexdigest()

def verify(create=False):
    records=[]
    for path in sorted((ROOT/'data').rglob('*')):
        if not path.is_file(): continue
        name=path.relative_to(ROOT).as_posix()
        blob=subprocess.check_output(['git','show',f'{INITIAL}:{name}'],cwd=ROOT)
        checkout=subprocess.check_output(['git','cat-file','--filters',f'{INITIAL}:{name}'],cwd=ROOT)
        actual=path.read_bytes()
        assert actual==checkout,f'Source differs from original checkout: {name}'
        records.append(dict(path=name,git_blob_sha256=digest(blob),checkout_sha256=digest(checkout)))
    manifest=ROOT/'docs/source_checksums.txt'
    content=json.dumps(dict(template_commit=INITIAL,files=records),indent=2)+'\n'
    if create: manifest.write_text(content,encoding='utf-8')
    else:
        saved=json.loads(manifest.read_text())
        # The immutable git-blob digest is portable; checkout hashes also document this host.
        assert [(r['path'],r['git_blob_sha256']) for r in saved['files']]==[(r['path'],r['git_blob_sha256']) for r in records]
    assert not subprocess.check_output(['git','diff',INITIAL,'HEAD','--','data/'],cwd=ROOT)
    print(f'SOURCE PASS: {len(records)} files match original template checkout bytes.')
    return records

if __name__=='__main__':
    import sys
    verify('--create' in sys.argv)
