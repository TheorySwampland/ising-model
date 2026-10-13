"""Root-authored finite exact publication plan; no mathematical computation."""
from pathlib import Path
import hashlib
import json
import posixpath
import re

BASE = Path('/workspace/scratch/028fc82c1e64').resolve()
PREP = BASE / 'oct13-static-pair-sum-publication-preparation'
ROOT = BASE / 'oct13-spl-osf-root-intake'

def safe(value):
    path = Path(value)
    if not path.is_absolute():
        path = BASE / path
    assert not path.is_symlink()
    path = path.resolve()
    assert path.is_relative_to(BASE) and path.is_file()
    assert not any('AGENTS2' in part for part in path.parts)
    assert 'oct12-peer337-sbr-source-intake' not in path.parts
    return path

def ident(value):
    data = safe(value).read_bytes()
    data.decode('utf-8')
    return dict(bytes=len(data), LF=data.count(b'\n'), CR=data.count(b'\r'),
                final_LF=data.endswith(b'\n'), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())

seed = json.loads((PREP / 'publication-build-input.json').read_bytes())
package = seed.pop('package')
mapping = json.loads((PREP / 'original-binding-publication-map.json').read_bytes())
assert ident(PREP / 'original-binding-publication-map.json')['sha256'] == '9a961152e0343ffd0056d572dad5bff46759f16b09850788f52c37410804dced'
attachment = json.loads((PREP / 'publication-map-attachment.json').read_bytes())
assert attachment['map_identity']['sha256'] == '9a961152e0343ffd0056d572dad5bff46759f16b09850788f52c37410804dced'
extras = mapping['publication_extra_files'] + attachment['files']

def add(source, destination, role, expected=None):
    source = safe(source)
    actual = ident(source)
    if expected is not None:
        assert all(actual[k] == v for k, v in expected.items())
    assert destination.startswith((package+'/', 'output/'))
    assert '..' not in Path(destination).parts
    extras.append(dict(source=source.relative_to(BASE).as_posix(), destination=destination,
                       role=role, expected=actual))

freeze = json.loads((ROOT / 'root-freeze.json').read_bytes())
assert ident(ROOT / 'root-freeze.json')['sha256'] == 'a1e1798c57168ae4cac6b816bd51ab657fc6c7e9ebc2dc91cd5be583572f6821'
expected_members = {r['relative_path'] for r in freeze['members']} | {'root-freeze.json'}
assert not any(p.is_symlink() for p in ROOT.rglob('*'))
assert {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()} == expected_members
for row in freeze['members']:
    add(ROOT / row['relative_path'], package+'/root/'+row['relative_path'],
        'Exact root reception member; no independent vote', row['identity'])
for row in freeze['source_freezes']:
    assert ident(row['path']) == row['identity']
add(ROOT / 'root-freeze.json', package+'/root/root-freeze.json', 'Exact root reception freeze')
add('oct13-ocf-receipt-publication-observation.json', package+'/root/previous-ocf-receipt-publication-observation.json',
    'Actual later observation of previous OCM/FPM receipt publication')
add(PREP / 'README.md', package+'/README.md', 'New source package index')
add(PREP / 'continuation-report.md', 'output/continuation-all-real-static-pair-and-first-power-costs-2026-10-13.md',
    'Research report with explicit proved scope and remaining original obligations')
for name in ['opening.json', 'original-packet-specification.json', 'root-seal-specification.json',
             'publication-map-attachment.json', 'publication-build-input.json',
             'inspect_publication_map.py', 'build_publication_seed.py']:
    add(PREP / name, package+'/publication-metadata/'+name, 'Root-owned finite preparation evidence')
for source in ['oct12-cwm-publication-preparation/map_frozen_packets_v4.py',
               'oct12-cwm-publication-preparation/seal_root_packets.py',
               'oct11-root-continuation/plb-tools/prepare_additive_batch.py',
               'oct11-root-continuation/plb-tools/assemble_batch.py',
               'oct12-geo-transport-recovery/read_staged_batch.py',
               'oct13-ordinary-completion-first-power-publication-preparation/receipt_metadata.py']:
    add(source, package+'/publication-metadata/root-programs/'+Path(source).name,
        'Personally authored root metadata helper; received helpers remain inert')
destinations = [r['destination'] for r in extras]
assert len(destinations) == len(set(destinations))
for row in extras:
    assert ident(row['source']) == row['expected']
targets = set(destinations) | {r['destination'] for r in seed['navigation']}
checks = []
for source, destination in [('README.md', package+'/README.md'),
                            ('continuation-report.md', 'output/continuation-all-real-static-pair-and-first-power-costs-2026-10-13.md')]:
    text = (PREP / source).read_text(encoding='utf-8')
    for target in re.findall(r'\]\(([^)]+)\)', text):
        assert not target.startswith(('http:', 'https:', '#'))
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(destination), target))
        assert resolved in targets, (destination, target)
        checks.append(dict(document=destination, target=target, resolved=resolved))
seed['frozen_groups'] = []
seed['extra_files'] = extras
output = PREP / 'publication-seed.json'
with output.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(seed, ensure_ascii=False, indent=2)+'\n')
report = dict(actor='/root', unit='Ising 3.3.3', root_freeze=ident(ROOT/'root-freeze.json'),
              root_members=len(expected_members), root_source_bindings=len(freeze['source_freezes']),
              complete_original_objects=mapping['original_objects'], extra_paths=len(extras),
              new_document_links_checked=checks, differences=0, seed_identity=ident(output),
              mathematical_programs=0, new_independent_votes=0, original_problem='OPEN')
report_path = PREP / 'seed-build-result.json'
with report_path.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(report, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(seed=str(output), identity=ident(output), extra_paths=len(extras),
                     links=len(checks), root_members=len(expected_members), differences=0)))
