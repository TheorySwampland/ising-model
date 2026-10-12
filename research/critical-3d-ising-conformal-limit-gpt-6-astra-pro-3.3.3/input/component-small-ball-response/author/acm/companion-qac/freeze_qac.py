from pathlib import Path
import datetime
import hashlib
import json
import re

BASE = Path('/workspace/scratch/028fc82c1e64/oct11-selected-spin-route/next-selected-moment/next-quantitative-small-ball')
CMS = BASE.parent
OLD = CMS.parent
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


def verify_bound(root, rows):
    checked = []
    for row in rows:
        path = root / row['path']
        item = require(path, row['sha256'], row['git_blob'])
        checked.append({'path': str(path), **item, 'unchanged': True})
    return checked


prep_path = OLD / 'preparation-freeze.json'
ssg_path = OLD / 'candidate-freeze.json'
cms_path = CMS / 'cms-freeze.json'
prep_id = require(prep_path, '5d97b7bb72a6f7d739c57ed82dd6a694e37040b1abd37eb71e6e2b7668026630')
ssg_id = require(ssg_path, '4d6dc803306d6cfb89b36951f99f6a196eaf8199b1819e59dc97fcd43b95e4aa')
cms_id = require(cms_path, 'c3bca6df4a40f6b659123d8dea4921503a2633c237ecd11ac41de848f3500711')
prep = json.loads(prep_path.read_text())
ssg = json.loads(ssg_path.read_text())
cms = json.loads(cms_path.read_text())
old_sources = verify_bound(OLD / 'sources', prep['sources'])
ssg_objects = verify_bound(OLD, ssg['bound_files'])
cms_objects = verify_bound(CMS, cms['bound_files'])
assert len(old_sources) == 22
assert len(ssg_objects) == 14
assert len(cms_objects) == 12

main_name = 'quantitative-lee-yang-small-ball-and-selected-moment.md'
main_id = require(BASE / main_name,
                  '68476a3be63fcea85c0e18fc28e4d5d09c59c5e5934cffed9f17b6a9f982a2b2',
                  'bff35ef7dab03813f9ad13ed05cd2139bf6d837d')
assert (main_id['bytes'], main_id['LF'], main_id['CR']) == (16017, 170, 0)
tags = re.findall(r'\\tag\{(QAC\d+)\}', (BASE / main_name).read_text())
assert tags == [f'QAC{i}' for i in range(1, 15)], tags
request_name = 'qac-complete-independent-review-request.md'
groups = re.findall(r'(?m)^(\d+)\. \*\*', (BASE / request_name).read_text())
assert groups == [str(i) for i in range(1, 11)], groups

gap_id = require(BASE / 'old-gap-scope.md',
                 '3fbcd864ec488069242ae258f1c1496f85d0c14e220ee1064aa886841b44e610',
                 '3e8ec88a2efe92e003b86a47ae82cfa10f7588bd')
gap_repo_path = ('research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/'
                 'input/primary-intakes/lee-yang-gap-scope-2026-10-09/'
                 'lee-yang-gap-primary-and-mr23-scope.md')

dependency_names = {
    'original-input-retention-on-sq-corridors.md',
    'review-original-input-retention-on-sq-corridors.md',
    'gaussian-detection-repair.md',
    'review-gaussian-detection-repair.md',
}
old_dependency_copies = []
for row in cms['new_old_source_reads']:
    if Path(row['local_path']).name in dependency_names:
        path = CMS / row['local_path']
        item = require(path, row['sha256'], row['git_blob'])
        old_dependency_copies.append({
            'path': str(path), 'repository_path': row['repository_path'],
            'read_ref': REF, **item,
            'actual_reading_scope': row['actual_reading_scope'].replace(
                'separate anti-concentration contract only, unused in CMS',
                'full scalar repair; QAC input; unused in CMS').replace(
                'unused in CMS; no inherited primary reading',
                'full old scalar review; QAC source check; no inherited primary reading'),
            'intake_order': 'full current-task read after root anti-concentration disclosure; not retrospective independent preparation',
        })
assert len(old_dependency_copies) == 4

ssg_review_path = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route/ssg-review/complete-independent-review.md')
ssg_review_id = require(ssg_review_path,
    '3b92cd170dcd642d126bf001fb3acae5c2e4d08d86e67019bb0a1c12975c1088',
    '73f402f612cca607eded085a40a31e9600db883c')
assert (ssg_review_id['bytes'], ssg_review_id['LF']) == (41439, 261)

bound_names = [main_name, request_name, 'qac-source-reading-and-contributions.md',
               'old-gap-scope.md', 'freeze_qac.py']
bound = [{'path': name, **identity(BASE / name)} for name in bound_names]
assert all(row['CR'] == 0 for row in bound)
record = {
    'unit': 'Ising3.3.3', 'version': 'QAC-v1',
    'authors': ['/root/selected_spin_route', '/root'],
    'frozen_at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'author-frozen; complete independent nonauthor review pending; no QAC votes',
    'original_problem_status': 'OPEN', 'repository_read_ref': REF,
    'root_only_publication': True,
    'main': {'path': main_name, **main_id},
    'formula_tags': tags, 'complete_review_groups': len(groups),
    'review_verdicts': [], 'bound_files': bound,
    'primary_source_read': {
        'author': 'Charles M. Newman',
        'title': 'Inequalities for Ising Models and Field Theories which Obey the Lee-Yang Theorem',
        'publication': 'Communications in Mathematical Physics 41 (1975), 1-9',
        'doi': '10.1007/BF01608542',
        'actual_opened_url': 'https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf',
        'actual_reading_scope': 'parsed PDF P0-2 / renderer LF0-150; Theorem 1, Proposition 2 and Theorems 3-5 with displayed arguments; not whole-paper or visual read',
        'primary_binary_saved': False, 'raw_primary_text_saved': False,
        'primary_image_saved': False, 'primary_file_checksum_claimed': False,
        'own_screenshot_calls': 0,
        'role': 'old weighted Lee-Yang/product input; current band/kernel/payment proof is in the main',
    },
    'old_preparation_identity': prep_id,
    'old_full_mathematical_bodies': prep['full_mathematical_bodies'],
    'old_full_mathematical_LF': prep['full_mathematical_LF'],
    'unchanged_ssg_freeze_identity': ssg_id,
    'unchanged_cms_freeze_identity': cms_id,
    'post_disclosure_old_dependency_reads': old_dependency_copies,
    'new_old_scope_note': {
        'path': 'old-gap-scope.md', 'repository_path': gap_repo_path,
        'read_ref': REF, **gap_id,
        'actual_reading_scope': 'full 27 LF; mathematically unused scope provenance',
        'historical_primary_read_inherited': False,
    },
    'separate_ssg_review_intake': {
        'path': str(ssg_review_path), **ssg_review_id,
        'actual_read': 'full 261 LF and role boundary',
        'author_response': 'accepted SSG stated-scope PASS / zero required changes / zero blockers; no new author vote',
        'QAC_review': False,
    },
    'old_sources_unchanged': old_sources,
    'ssg_bound_objects_unchanged': ssg_objects,
    'cms_bound_objects_unchanged': cms_objects,
    'execution': {
        'mathematical_programs': [], 'received_helpers_executed': [],
        'metadata_program_only': 'freeze_qac.py and inline identity reads; self-authored; uv run --no-project python',
        'repository_mutations': [], 'external_publications': [],
        'new_qac_gate_failures_before_this_freeze': [],
    },
}
out = BASE / 'qac-freeze.json'
with out.open('x') as stream:
    json.dump(record, stream, ensure_ascii=False, indent=2)
    stream.write('\n')
print(json.dumps({
    'main': record['main'], 'freeze': identity(out),
    'bound_files': len(bound), 'formula_tags': len(tags), 'review_groups': len(groups),
    'old_sources_unchanged': len(old_sources),
    'ssg_bound_objects_unchanged': len(ssg_objects),
    'cms_bound_objects_unchanged': len(cms_objects),
    'status': record['status'],
}, ensure_ascii=False, indent=2))
