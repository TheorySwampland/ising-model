from pathlib import Path
import hashlib
import json

BASE = Path('/workspace/scratch/028fc82c1e64')
OUT = BASE / 'native-interface-checkpoint-review-handoff'
AUTHOR = BASE / 'minimal-source-hit-native-information-followup'
PREP = BASE / 'native-interface-checkpoint-review/source-preparation'

def identity(path):
    b = path.read_bytes()
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

def verify_packet(folder, expected):
    f = folder / 'freeze.json'
    assert identity(f)['sha256'] == expected
    obj = json.loads(f.read_text())
    expected_paths = {'freeze.json'}
    records = obj['objects'] if 'objects' in obj else obj['files']
    for row in records:
        p = row['path']
        expected_paths.add(p)
        actual = identity(folder / p)
        for k in actual:
            if k in row:
                assert row[k] == actual[k], (folder, p, k)
    actual_paths = {str(p.relative_to(folder)) for p in folder.rglob('*') if p.is_file()}
    assert expected_paths == actual_paths, (folder, expected_paths ^ actual_paths)
    return dict(path=str(folder), total_files=len(actual_paths), bound_count=len(records), freeze=identity(f))

author = verify_packet(AUTHOR, 'dd7f49dbf1ee0d972527640ecc207385273931604f66fcc7f809f5ddcf4f3b3e')
prep = verify_packet(PREP, '1c32b65139721853556577d44ec8ffc6c01a845774b0741d7c1d5fdd632c02c8')
main = identity(AUTHOR / 'conditional-completion-and-unpaid-prediction-contrast.md')
assert main['sha256'] == '5f5b127e8b9d82972e53cb8f3fa684f20477fc88c52a360e7988698e298be653'
binding = dict(author_packet=author, reviewer_preparation=prep,
               author_main=dict(path=str(AUTHOR / 'conditional-completion-and-unpaid-prediction-contrast.md'), **main),
               status='formal handoff of unchanged bounded checkpoint; no new payment; not yet independently reviewed',
               timing='Reviewer announced independent preparation frozen and zero candidate access before this additive request.',
               roles=dict(author='transport_review', reviewer='new_unit_intake', root='question and scope coordination; zero proof contribution'),
               mathematical_programs=0, received_helpers=0, remote_GETs=0,
               this_additive_handoff_self_written_uv_metadata_successes=1,
               this_additive_handoff_self_written_uv_metadata_failures=1,
               failed_invocation='First invocation verified author packet then stopped with KeyError objects on reviewer freeze, which uses files. No generated binding or freeze was written. The initial script is preserved separately; schema handling was corrected before the successful invocation.',
               original_author_execution_history='Retained unchanged in original execution.json; no new proof check claimed.')
(OUT / 'handoff-identities-and-execution.json').write_text(json.dumps(binding, ensure_ascii=False, indent=2)+'\n')
rows=[]
for p in sorted(OUT.rglob('*')):
    if p.is_file() and p.name != 'freeze.json':
        rows.append(dict(path=str(p.relative_to(OUT)), **identity(p)))
freeze=dict(unit='Ising 3.3.3', status='additive formal review handoff, not mathematical verdict', bound_count=len(rows), total_files=len(rows)+1, objects=rows)
(OUT / 'freeze.json').write_text(json.dumps(freeze, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(author=author, reviewer_preparation=prep, handoff_freeze=identity(OUT/'freeze.json'), total_files=len(rows)+1), indent=2))
