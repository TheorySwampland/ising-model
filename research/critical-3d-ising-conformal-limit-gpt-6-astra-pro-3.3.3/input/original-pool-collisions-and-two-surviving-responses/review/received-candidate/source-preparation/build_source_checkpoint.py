"""Self-written metadata only. Never executes or imports any received helper."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

base = Path('/workspace/scratch/028fc82c1e64/oct11-source-response-route')
out = base / 'qpf-geometric-response-route/source-preparation'
assert out.is_dir()
assert not (out / 'source-scope.json').exists()

def identity(path):
    data = path.read_bytes()
    data.decode('utf-8')
    return {'path': str(path), 'bytes': len(data), 'LF': data.count(b'\n'),
            'CR': data.count(b'\r'), 'final_LF': data.endswith(b'\n'),
            'sha256': hashlib.sha256(data).hexdigest(),
            'git_blob': hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()}

authorities = {
    'QPF': base/'qpf-review/review-freeze.json',
    'ACW': base/'acw-review/review-freeze.json',
    'PPD-prep': base/'ppd-review-preparation/preparation-freeze.json',
}
indexes = {}
for key, path in authorities.items():
    obj = json.loads(path.read_text())
    members = obj.get('bound_objects', obj.get('bound_files'))
    assert isinstance(members, list)
    indexes[key] = {}
    for row in members:
        p = Path(row['path'])
        if not p.is_absolute():
            p = path.parent/p
        indexes[key][str(p)] = row

q = 'qpf-review/candidate/'
s = q + 'sources/'
records = [
 ('root instruction',s+'root-agents.md','QPF','current full','30 LF','governance; original AGENTS2 and Forum unopened'),
 ('original problem','ppd-review-preparation/received-fcc/sources/own-problem.md','PPD-prep','current full','18 LF','actual original all-real fixed-power conformal problem'),
 ('QPF main',q+'actual-q-prefix-feedback-and-whole-pool-localization.md','QPF','prior personal complete plus current targeted','prior 1–371; current 1–165','selected sole proof author; this actor full nonauthor reviewer'),
 ('QPF own review','qpf-review/complete-independent-review.md','QPF','prior personal complete','1–185','own exact one QPF vote, not a vote on this route'),
 ('QPF own source scope','qpf-review/source-reading-and-scope.md','QPF','current full','1–93','own prior full-reading relationships; not inherited actor history'),
 ('CFK main',s+'cfk-main.md','QPF','prior personal complete','1–350','original natural joint and complete critical passage'),
 ('CFK complete review',s+'cfk-review.md','QPF','prior personal complete','1–211','old complete review scope only; not this actor new vote'),
 ('FCC main',s+'fcc-main.md','QPF','current full','1–301','selected proof author; mixed positivity retains MPC ancestry'),
 ('FCC complete review',s+'fcc-review.md','QPF','prior personal complete','1–288','main_frontier old nonauthor review'),
 ('PPD main',s+'ppd-main.md','QPF','current full','1–296','selected proof author; actual padding and original units'),
 ('PPD own review',s+'ppd-review.md','QPF','prior personal complete','1–197','own one PPD review; not proof authorship'),
 ('RPF main',s+'rpf-main.md','QPF','current full','1–294','selected proof author; root fusion and genuine padding'),
 ('RPF complete review',s+'rpf-review.md','QPF','prior personal complete','1–200','main_frontier old review; late-stage pending history preserved'),
 ('WPV main',s+'wpv-main.md','QPF','current full','1–393','root and selected proof authors; this actor reader only'),
 ('WPV complete review',s+'wpv-review.md','QPF','prior personal complete','1–143','main_frontier old review, fully read in this actor ACW prep'),
 ('ACW main','acw-review/received-author/actual-attachment-cost-and-whole-pool-variance.md','ACW','prior personal complete','1–310','main_frontier sole proof author; root direction only'),
 ('ACW own review','acw-review/complete-independent-review.md','ACW','current full','actual EOF','own one full ACW review, no new vote'),
 ('SP main','ppd-review-preparation/source-reuse/SP.md','PPD-prep','current full','1–278','historical p21_retention author, not current actor'),
 ('SP complete combined review','ppd-review-preparation/source-reuse/SP-review.md','PPD-prep','current full','1–239','historical p21_peer_intake reviewer; other EJ/SR mains not read here'),
]
scope = []
for name, relative, auth, reading, ranges, role in records:
    path = base/relative
    actual = identity(path)
    member = indexes[auth][str(path)]
    for k in ('bytes','LF','CR','final_LF','sha256','git_blob'):
        assert actual[k] == member[k], (name,k)
    if name == 'SP main':
        assert actual['git_blob'] == '53f06f1a5b5438ac2f6aaa1c2048e9e0642ecbb5'
    if name == 'SP complete combined review':
        assert actual['git_blob'] == 'fed141c144440dab2c29f080e5b66b1e5bd5b086'
    scope.append({'name':name, 'identity':actual, 'personal_reading':reading,
                  'actual_range':ranges,'role_and_use':role,
                  'own_direct_authority':str(authorities[auth]),
                  'direct_member_equal':True,
                  'new_ancestor_vote':False})

doc = {
 'kind':'author-route old-source checkpoint; not candidate-blind review preparation',
 'actor':'/root/source_response_route',
 'checked_utc':datetime.now(timezone.utc).isoformat(),
 'original_problem':'OPEN',
 'source_objects':scope,
 'authorities':[identity(p) for p in authorities.values()],
 'authority_scope':'Full identities and only the 19 selected direct members checked; no whole ancestor recheck.',
 'formation_precision':'Informal new algebra began during actual old-source rereads before this checkpoint; see formation-start.md.',
 'excluded':'No unhanded PGR/LTS/P62/P63 or other candidate body; indirect PGR prep summary disclosed, not adopted.',
 'execution':{'self_written_UV_metadata_ordinal':1,'mathematical_programs':0,'received_helper_execution_import_source':0,'new_GET':0,'remote_writes':0,'old_writes':0,'missing_path_failures_before_operation':1,'display_clipping_before_operation':0},
 'differences':[]
}
(out/'source-scope.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'scope':identity(out/'source-scope.json'),'objects':len(scope),'authority_count':len(authorities),'differences':[]},ensure_ascii=False))
