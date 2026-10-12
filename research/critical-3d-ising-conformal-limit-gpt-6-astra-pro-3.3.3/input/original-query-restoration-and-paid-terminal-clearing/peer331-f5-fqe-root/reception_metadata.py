"""Root-authored finite UTF-8 file/JSON/identity administration; no proof code."""
from pathlib import Path
import datetime
import hashlib
import json
import sys

ROOT = Path('/workspace/scratch/028fc82c1e64')
HERE = ROOT / 'oct12-p70-root-intake'
SOURCE = ROOT / 'oct12-p70-source-recovery'
KEYS = ('bytes', 'LF', 'CR', 'final_LF', 'sha256', 'git_blob')

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                final_LF=b.endswith(b'\n'), sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest())

def read_json(path):
    return json.loads(Path(path).read_bytes().decode('utf-8'))

def save(path, value):
    with Path(path).open('x', encoding='utf-8', newline='') as f:
        f.write(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def verify():
    freeze_path = SOURCE / 'intake-freeze.json'
    f = read_json(freeze_path)
    reg_path = SOURCE / 'source-register.json'
    reg = read_json(reg_path)
    checks = []
    def check(label, condition):
        checks.append(dict(label=label, equal=bool(condition)))
    check('handed freeze SHA256', identity(freeze_path)['sha256'] == '548d33b72a6046566e36bd9045a0c6ad3f5313d5710aa52d4803ce15a3d25d0e')
    check('handed register SHA256', identity(reg_path)['sha256'] == 'c48cf31f526dd9c856229eb29917be2d6205b13dad8b365d521d30618e62b909')
    for row in f['resident_files']:
        check('resident: ' + row['path'], identity(SOURCE / row['path']) == {k: row[k] for k in KEYS})
    for row in f['external_read_only_bindings']:
        check('external: ' + row['id'], identity(row['path']) == row['identity'])
    for row in reg['source_rows']:
        got = identity(row['path'])
        check('source register: ' + row['id'], got == row['identity'])
        if row.get('returned_blob'):
            check('returned blob: ' + row['id'], got['git_blob'] == row['returned_blob'])
        if row.get('fixed_leaf'):
            check('fixed leaf: ' + row['id'], got['git_blob'] == row['fixed_leaf']['sha'])
    expected = {r['path'] for r in f['resident_files']} | {'intake-freeze.json'}
    actual = {str(p.relative_to(SOURCE)) for p in SOURCE.rglob('*') if p.is_file()}
    check('exact resident set including freeze', actual == expected)
    check('declared resident members exclude freeze', len(f['resident_files']) == f['resident_file_count'] == 63)
    check('56 registered source objects', len(reg['source_rows']) == f['source_rows_rechecked'] == 56)
    complete = [r for r in reg['source_rows'] if r['this_actor_complete_semantic_read']]
    check('declared actor complete-body count', len(complete) == reg['complete_body_count'] == 37)
    check('declared actor complete-body LF', sum(r['identity']['LF'] for r in complete) == reg['complete_body_LF'] == 9236)
    check('no new peer vote', reg['new_independent_review_votes'] == 0)
    result = dict(actor='/root', checked_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  freeze_identity=identity(freeze_path), register_identity=identity(reg_path),
                  resident_members=63, resident_files_including_freeze=len(actual), external_bindings=10,
                  source_rows=56, checks=checks, check_count=len(checks),
                  differences=[r for r in checks if not r['equal']],
                  scope='Direct file identities, supplied fixed-blob identities and declared reading-count arithmetic only. Reading and historical proof review remain separately attributed.',
                  mathematical_programs=0, received_helper_operations=0, original_problem='OPEN')
    out = HERE / 'direct-source-reception.json'
    save(out, result)
    print(json.dumps(dict(path=str(out), identity=identity(out), checks=len(checks), differences=len(result['differences']))))
    if result['differences']:
        raise SystemExit(1)

def seal():
    report = read_json(HERE / 'direct-source-reception.json')
    if report['differences']:
        raise ValueError('Unresolved direct identity difference')
    files = sorted(p for p in HERE.rglob('*') if p.is_file())
    bindings = [dict(path=str(p), identity=identity(p), residency='resident') for p in files]
    bindings.append(dict(path=str(SOURCE / 'intake-freeze.json'), identity=identity(SOURCE / 'intake-freeze.json'), residency='external'))
    value = dict(schema='Ising-3.3.3-P70-P71-root-reception-freeze-v1', actor='/root', unit='Ising 3.3.3',
                 frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), bound_objects=bindings,
                 resident_files=[str(p.relative_to(HERE)) for p in files], resident_files_including_freeze=len(files)+1,
                 new_review_votes=0, original_problem='OPEN')
    out = HERE / 'root-reception-freeze.json'
    save(out, value)
    print(json.dumps(dict(path=str(out), identity=identity(out), bindings=len(bindings))))

if sys.argv[1:] == ['verify']:
    verify()
elif sys.argv[1:] == ['seal']:
    seal()
else:
    raise SystemExit('Use verify or seal')
