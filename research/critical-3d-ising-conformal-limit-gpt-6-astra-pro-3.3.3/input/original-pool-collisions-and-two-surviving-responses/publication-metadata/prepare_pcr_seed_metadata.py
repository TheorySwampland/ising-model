"""Root-owned PCR exact additive staging configuration; metadata only."""
from pathlib import Path
import hashlib
import json

W = Path('/workspace/scratch/028fc82c1e64')
D = W/'oct11-root-continuation'
U = 'research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3'
P = 'input/original-pool-collisions-and-two-surviving-responses'
REPORT = 'continuation-original-pool-collisions-and-two-surviving-responses-2026-10-12.md'
mapping = json.loads((D/'pcr-root-intake/original-binding-publication-map.json').read_bytes())
assert mapping['original_binding_count'] == 333 and mapping['resident_extras_count'] == 88
assert mapping['all_identity_and_fileset_differences'] == 0

def identity(path):
    b = Path(path).read_bytes()
    b.decode('utf-8', errors='strict')
    return dict(bytes=len(b), LF=b.count(b'\n'), CR=b.count(b'\r'), final_LF=b.endswith(b'\n'),
                sha256=hashlib.sha256(b).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())

root_id = identity(D/'pcr-root-intake/reception-freeze.json')
assert root_id['sha256'] == 'e9d274b13b1d226a8e041b408f87d674236fe0db5abe9d6aefbd8c9c7c8e8be0'
root_freeze = json.loads((D/'pcr-root-intake/reception-freeze.json').read_bytes())
assert root_freeze['bound_count'] == 28 and root_freeze['resident_files_including_freeze'] == 29
groups = [dict(source_directory='oct11-root-continuation/pcr-root-intake',
               freeze='reception-freeze.json', expected_sha256=root_id['sha256'],
               destination=P+'/root',
               role='Complete root PCR reception and333-binding map;28 bound/29 files; no new proof or vote')]
extras = list(mapping['publication_extra_files'])

def extra(source, destination, role):
    extras.append(dict(source=source, destination=destination, role=role, expected=identity(W/source)))

extra('oct11-source-response-route/qpf-geometric-response-route/original-unit-pool-collisions-and-two-surviving-responses.md',
      'work/original-unit-pool-collisions-and-two-surviving-responses.md',
      'Exact PCR310 LF sole-author main;27 formulas, all unnumbered arguments and original formation retained')
extra('oct11-main-frontier-audit/pcr-review/complete-independent-review.md',
      'work/review-original-unit-pool-collisions-and-two-surviving-responses.md',
      'Exact complete PCR158 LF nonauthor review;one scoped PASS and0 candidate repairs')
extra('oct11-root-continuation/pcr-continuation-report.md', 'output/'+REPORT,
      'Complete PCR adoption, paid original-unit collision error, two surviving responses and remaining original gap')
extra('oct11-root-continuation/pcr-package-index.md', P+'/index.md',
      'Complete original packets, precise source scopes and exact333-binding map entry')
for name in ('prepare_additive_batch.py', 'assemble_batch.py'):
    extra('oct11-root-continuation/plb-tools/'+name, P+'/publication-metadata/'+name,
          'Root-owned staging metadata helper completely read before use')
for name in ('prepare_pcr_seed_metadata.py', 'discover_pcr_mapping_metadata.py',
             'finalize_pcr_mapping_metadata.py', 'verify_pcr_preparation_metadata.py',
             'pcr-packet-specs.json', 'pcr-report-draft-failure.json'):
    extra('oct11-root-continuation/'+name, P+'/publication-metadata/'+name,
          'Root-owned PCR publication metadata source, configuration or actual draft-recovery record')
assert len(extras) == 100

entry = '**PCR 原池碰撞与两个保留响应接续（2026-10-12）**：'
entry += '[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。'
entry += '先保留池对角项，再以池质量平方控制碰撞误差；原随机池单位下，完整响应比较到根响应与四分量响应。根比较保留parity条件，统一正响应下界仍待证明。完整非作者PASS和作者接受，0候选修补；原题OPEN。\n\n'
heading = '## PCR 接续：原池碰撞与两个保留响应\n\n'
summary = '完成接收PCR310 LF/27式、所有未编号证明、整篇独审及作者完整回应。有限误差保留池质量平方，原律矩预算支付随机池分母；parity-measurable原j下有p²根项+原单位四分量项≤J≤p⁻¹根项+四分量项+epsilon。固定密度界时epsilon消失，归一化仍保留质量成本；统一正响应与原题仍未证明。单票PASS、0候选修补；原题OPEN。'
nav = []
for destination, blob, anchor, insertion in (
    ('ENTRY.md', '2c1fc2d1d20dffae9b37ddea79f7a99223c255b3',
     '**PGR 完成路径增长与原池 Gaussian 响应接续（2026-10-12）**：', entry),
    ('README.md', '5022344ce2d9d82c17e50d5fefa538676b72638e',
     '## PGR 接续：完成路径增长与原池 Gaussian 响应',
     heading+summary+'[报告](output/'+REPORT+') · [完整包]('+P+'/index.md)。\n\n'),
    ('output/status.md', '5dee7eb03c1a3bc3039c762452993919b4b9b856',
     '## PGR 接续：完成路径增长与原池 Gaussian 响应',
     heading+summary+'[报告]('+REPORT+') · [完整包](../'+P+'/index.md)。\n\n'),
):
    source = 'oct12-pgr-publication-v1/'+U+'/'+destination
    assert identity(W/source)['git_blob'] == blob
    assert (W/source).read_text().count(anchor) == 1
    nav.append(dict(destination=destination, baseline_source=source, expected_baseline_blob=blob,
                    anchor=anchor, insertion=insertion))

seed = dict(workspace=str(W), unit_prefix=U,
    batch='PCR-v1 original pool collision error and two surviving responses',
    fixed_research_commit='fd30ff03533c09904cedccfe17214e983ef4e95e',
    current_preparation_note='Actual fixed main, six complete nonrecursive tree frames and47 complete old UTF-8 responses checked; own75c12e20 unchanged from PGR receipt. Fresh parent and nonforce publication remain required; old backend full stop UNKNOWN.',
    roles_and_adoption=dict(
        PCR=dict(author='/root/source_response_route', reviewer='/root/main_frontier_audit',
                 independent_votes=1, complete_review='PASS within stated scope',
                 mandatory=0, optional_requested_revisions=0, blockers=0,
                 unresolved_mathematical_objections=0, candidate_repairs=0,
                 actual_complete_author_acceptance_received=True),
        root='Complete candidate/preparation/review/acceptance reception, direct identities and333-binding mapping, integration and sole publication; no new PCR proof or vote.',
        originals='Four unchanged packets:41+71+81+140=333 bindings;20+20+36+12=88 resident files. Root28 bindings/29 files. Author source checkpoint28/6 remains inside the original candidate.',
        mapping='201 current binding references,132 unchanged published references;47 exact old paths;6 standalone exact external copies. Original roles preserved.',
        scope='Full PCR310 LF,27 displays,all unnumbered arguments and10 requests;general bounded precolor density for finite/error estimates, parity measurability for diagonal/root comparison.',
        direct_sources='MPC/FCC mixed polynomial and four-component remainder;RPF fusion;SP/CFK actual complete record and original physical kernel;PPD/GM original-law pool/moment budgets;QPF feedback;WPV/ACW separate upper bounds.',
        history='Original formations, historical pending texts, source-role scopes and phase-specific errors retained. Review preparation interrupted for LTS; author response interrupted a separate positive-response exploration. Its two pause objects are history/identity-only, not an adopted new proof.',
        recovery='Root review metadata had one path-schema recovery; acceptance union omitted two pause objects in its first expected set and was corrected without received changes. New report template had one pre-execution JS parse failure; actual record preserved.0 candidate proof repairs.',
        consequence='Pool mass squared pays the original reciprocal-pool collision error. Under actual parity selectors the full original response retains both generating-root and correctly weighted four-component terms with vanishing fixed-cap error.',
        remaining='No same-law nondecaying positive response, positive selection mass, affordable allocation, small-variance family, optimal prediction upper bound, native surplus or full-real-mesh conformal-limit theorem is newly proved.',
        original_problem='OPEN'),
    generated_directory='oct11-root-continuation/pcr-generated',
    output_directory='oct12-pcr-publication-v1',
    remote_source_manifest=P+'/source-manifest.json',
    frozen_groups=groups, extra_files=extras, navigation=nav)
target = D/'pcr-publication-seed.json'
with target.open('x', encoding='utf-8') as stream:
    stream.write(json.dumps(seed, ensure_ascii=False, indent=2)+'\n')
print(json.dumps(dict(path=str(target), identity=identity(target),
                     frozen_groups=1, extras=len(extras), navigation=len(nav), differences=0)))
