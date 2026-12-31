from pathlib import Path
import datetime
import hashlib
import json
import re

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-selected-moment')
OLD = BASE.parent
REF = '10ca00b79a25321da9d5e850f9a72963e11e7dde'


def identity(path):
    data = path.read_bytes()
    return {
        'bytes': len(data), 'LF': data.count(b'\n'), 'CR': data.count(b'\r'),
        'sha256': hashlib.sha256(data).hexdigest(),
        'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
    }


def require(path, sha256=None, blob=None):
    item = identity(path)
    if sha256 is not None:
        assert item['sha256'] == sha256, str(path)
    if blob is not None:
        assert item['git_blob'] == blob, str(path)
    return item


prep_path = OLD / 'preparation-freeze.json'
ssg_freeze_path = OLD / 'candidate-freeze.json'
prep_id = require(prep_path, '5d97b7bb72a6f7d739c57ed82dd6a694e37040b1abd37eb71e6e2b7668026630')
ssg_freeze_id = require(ssg_freeze_path, '4d6dc803306d6cfb89b36951f99f6a196eaf8199b1819e59dc97fcd43b95e4aa')
prep = json.loads(prep_path.read_text())
ssg = json.loads(ssg_freeze_path.read_text())
unchanged_old_sources = []
for row in prep['sources']:
    path = OLD / 'sources' / row['path']
    ident = require(path, row['sha256'], row['git_blob'])
    unchanged_old_sources.append({'path': str(path), **ident, 'unchanged': True})
unchanged_ssg_objects = []
for row in ssg['bound_files']:
    path = OLD / row['path']
    ident = require(path, row['sha256'], row['git_blob'])
    unchanged_ssg_objects.append({'path': str(path), **ident, 'unchanged': True})

main_name = 'component-square-and-ordinary-bubble.md'
main = require(BASE / main_name,
               '6b4905608f2c4859db3b7ef9e0aad7f4ccb620dece4609cbfd40471b363531a1',
               '35a1cf2825faa94ceb346fdced4add152fdf8364')
tags = re.findall(r'\\tag\{(CMS\d+)\}', (BASE / main_name).read_text())
assert tags == [f'CMS{i}' for i in range(1, 20)], tags
request_name = 'cms-complete-review-request.md'
groups = re.findall(r'(?m)^(\d+)\. \*\*', (BASE / request_name).read_text())
assert groups == [str(i) for i in range(1, 11)], groups
cw = require(BASE / 'current-source-cw.md',
             '5dfd56657e479d5ab355bf2db014538213fd335bd6e4831226ed9588b808f0d8',
             'c546e16008819c70effb2ab6a4465b3b19c7fdd1')

own_prefix = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/'
peer_prefix = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/'
source_specs = [
    ('original-input-retention-on-sq-corridors.md', own_prefix,
     'e86988b406fc453ad27b7d0ed054ed9d427b6dad', 'full 198 LF; completion and fixed-sector contract used'),
    ('review-original-input-retention-on-sq-corridors.md', own_prefix,
     '0eee27c546f34d20fe66818bc534dd237f3349e1', 'full 95 LF; old review, no new vote'),
    ('gaussian-detection-repair.md', peer_prefix,
     'c8033128742b87b2667aa6690c7bfe916492bdbe', 'full 174 LF; separate anti-concentration contract only, unused in CMS'),
    ('review-gaussian-detection-repair.md', peer_prefix,
     'a7e079101125c811a99444452979824f955c9ec1', 'full 224 LF; unused in CMS; no inherited primary reading'),
    ('fixed-odd-degree-binder-budget.md', own_prefix,
     '86757448b5cd6219ddf1c062a62f7247c12813b3', 'navigation and LF195-232 only; scalar-repair locator'),
    ('critical-fourth-lower-bound-attempt.md', own_prefix,
     '93cab85a1f115e4af4f5e263c8646bd757e7d915', 'navigation matches only; mathematically unused'),
]
source_reads = []
for name, prefix, blob, scope in source_specs:
    path = BASE / 'old-sources' / name
    ident = require(path, blob=blob)
    source_reads.append({
        'local_path': str(path.relative_to(BASE)), 'repository_path': prefix + name,
        'read_ref': REF, 'url': 'https://github.com/TheorySwampland/ising-model/blob/' + REF + '/' + prefix + name,
        **ident, 'actual_reading_scope': scope,
    })

bound_names = [main_name, request_name, 'cms-provenance-and-reading.md',
               'current-source-cw.md', 'freeze_cms.py', 'history/incomplete-critical-fourth-copy.md']
bound_names += [row['local_path'] for row in source_reads]
bound = [{'path': name, **identity(BASE / name)} for name in bound_names]
record = {
    'unit': 'Ising3.3.3', 'version': 'CMS-v1',
    'authors': ['/root/selected_spin_route', '/root'],
    'frozen_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'author-frozen; complete independent review pending; no votes',
    'original_problem_status': 'OPEN', 'repository_read_ref': REF,
    'root_only_publication': True,
    'main': {'path': main_name, **main}, 'formula_tags': tags,
    'complete_review_groups': len(groups), 'review_verdicts': [],
    'current_cw_source': {'path': 'current-source-cw.md', **cw, 'role': 'root coauthor contribution; not reviewed'},
    'old_preparation_identity': prep_id, 'unchanged_ssg_freeze_identity': ssg_freeze_id,
    'old_full_mathematical_bodies': prep['full_mathematical_bodies'],
    'old_full_mathematical_LF': prep['full_mathematical_LF'],
    'new_old_source_reads': source_reads,
    'bound_files': bound,
    'old_sources_unchanged': unchanged_old_sources,
    'ssg_bound_objects_unchanged': unchanged_ssg_objects,
    'execution': {
        'mathematical_programs': [], 'received_helpers_executed': [],
        'metadata_program_only': 'freeze_cms.py; self-authored; uv run --no-project python',
        'earlier_failed_metadata_gate': 'One identity assertion stopped before freeze output; incomplete unused critical-fourth navigation copy preserved and explicitly repaired from the exact fixed blob. Main unchanged.',
        'repository_mutations': [], 'external_publications': [],
    },
}
out = BASE / 'cms-freeze.json'
with out.open('x') as f:
    json.dump(record, f, ensure_ascii=False, indent=2)
    f.write('\n')
print(json.dumps({'main': record['main'], 'freeze': identity(out),
                  'bound_files': len(bound), 'formula_tags': len(tags), 'review_groups': len(groups),
                  'old_sources_unchanged': len(unchanged_old_sources),
                  'ssg_bound_objects_unchanged': len(unchanged_ssg_objects),
                  'status': record['status']}, ensure_ascii=False, indent=2))
