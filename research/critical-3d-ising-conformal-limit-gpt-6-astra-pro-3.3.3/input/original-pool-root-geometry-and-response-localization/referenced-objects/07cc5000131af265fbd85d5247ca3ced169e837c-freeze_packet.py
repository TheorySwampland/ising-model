"""Root-owned immutable reception sealing; byte identities and file sets only."""
import datetime
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path('/workspace/scratch/028fc82c1e64/oct11-root-continuation')
packet, mode = sys.argv[1:]
assert packet in ('rce', 'bpt', 'blc') and mode in ('seal', 'check')
folder = ROOT / (packet + '-root-intake')
target = folder / 'reception-freeze.json'

def identity(path):
    data = Path(path).read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest())

def files():
    return sorted(path for path in folder.rglob('*') if path.is_file())

if mode == 'seal':
    assert not target.exists()
    accepted = folder / 'acceptance-verification.json'
    value = json.loads(accepted.read_text(encoding='utf-8'))
    assert value['difference_count'] == 0 and value['differences'] == []
    assert (folder / 'acceptance-reception.md').is_file()
    resident = files()
    rows = [dict(path=str(path.relative_to(folder)), kind='resident', identity=identity(path))
            for path in resident]
    rows.append(dict(path=str(Path(__file__).resolve()), kind='external root-owned sealing helper',
                     identity=identity(__file__)))
    doc = dict(actor='/root', unit='Ising 3.3.3', packet=packet,
               frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
               kind='Immutable root reception; no new proof, repair or independent vote',
               bound_count=len(rows), resident_bound_count=len(resident), external_bound_count=1,
               resident_files_including_freeze=len(resident) + 1, bound_objects=rows,
               operative_verification='acceptance-verification.json',
               reading_scope='Actual body and structured-field readings, exclusions and incidents are specified in the immutable reception notes. Byte hashing does not enlarge those scopes.',
               mathematical_programs=0, received_helper_execution_import_source_adaptation=0,
               new_independent_votes=0, original_problem='OPEN', freeze_excludes_itself=True)
    with target.open('x', encoding='utf-8') as stream:
        json.dump(doc, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    print(json.dumps(dict(path=str(target), identity=identity(target),
                         frozen_utc=doc['frozen_utc'], bound_count=len(rows),
                         resident_files_including_freeze=len(resident) + 1), ensure_ascii=False))
else:
    doc = json.loads(target.read_text(encoding='utf-8'))
    expected = {str(target.resolve())}
    differences = []
    for row in doc['bound_objects']:
        path = Path(row['path'])
        if not path.is_absolute():
            path = folder / path
        if identity(path) != row['identity']:
            differences.append(str(path))
        if path.resolve().is_relative_to(folder.resolve()):
            expected.add(str(path.resolve()))
    if expected != {str(path.resolve()) for path in files()}:
        differences.append('resident file set')
    print(json.dumps(dict(path=str(target), identity=identity(target),
                         checked_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                         bound_count=len(doc['bound_objects']), resident_file_count=len(expected),
                         differences=differences), ensure_ascii=False))
    sys.exit(bool(differences))
