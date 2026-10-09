from pathlib import Path
import json, hashlib

ROOT = Path('/workspace/scratch/028fc82c1e64/critical-3d-primary-frontier-check')
CACHE = Path('/workspace/scratch/028fc82c1e64/external-primary-cache/critical-3d-frontier-2026-10-09')

def identity(p):
    b = p.read_bytes()
    return {'path': str(p), 'bytes': len(b), 'LF': b.count(b'\n'), 'CR': b.count(b'\r'), 'sha256': hashlib.sha256(b).hexdigest(), 'git_blob': hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()}

def write(name, data):
    p = ROOT / name
    if p.exists():
        raise RuntimeError('Refuse to replace existing generated object: ' + name)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

receipts = []
for p in sorted(CACHE.glob('cf_*.json')):
    obj = json.loads(p.read_text())
    record = identity(p)
    record['request'] = obj['request']
    record['identity_scope'] = 'Exact cached tool-response envelope, NOT a PDF or full-paper checksum.'
    record['included_in_public_packet'] = False
    receipts.append(record)
assert len(receipts) == 8
write('external-receipt-identities.json', {'cache_outside_packet': str(CACHE), 'receipt_count': len(receipts), 'receipts': receipts, 'first_search_return_missing': True})
write('execution-ledger.json', {'date': '2026-10-09', 'mathematical_programs': 0, 'received_helpers': 0, 'new_review_votes': 0, 'remote_mutations': 0, 'python_invocations': [{'kind': 'self-written metadata', 'command': 'uv run --no-project python /workspace/scratch/028fc82c1e64/critical-3d-primary-frontier-check/freeze-metadata.py', 'status': 'success when final freeze and stdout are produced'}], 'prior_inventory': {'shell_exit': 2, 'reason': 'New packet/cache directories absent at initial rg inventory; no content mutation or mathematical test.'}, 'display_limitations': ['Initial search1 raw return not saved.', 'Combined search2 plus abstract display was truncated; exact later selected replays recorded in sources.json.', 'No PDF screenshots or visual reads.']})
objects = []
for p in sorted(ROOT.iterdir()):
    if p.is_file() and p.name != 'freeze.json':
        d = identity(p)
        d['path'] = p.name
        objects.append(d)
write('freeze.json', {'kind': 'bounded-primary-literature-check', 'date': '2026-10-09', 'unit': 'Ising 3.3.3', 'original_problem': 'OPEN', 'mathematical_programs': 0, 'new_review_votes': 0, 'objects': objects, 'external_full_receipts_excluded': True})
print(json.dumps({'main': identity(ROOT/'memo.md'), 'freeze': identity(ROOT/'freeze.json'), 'files': len(objects)+1, 'bound': len(objects), 'external_receipts': len(receipts)}, indent=2))
