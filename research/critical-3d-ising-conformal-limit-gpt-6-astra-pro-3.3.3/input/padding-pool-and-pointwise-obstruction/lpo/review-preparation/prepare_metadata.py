"""Self-authored identity/copy/source-history metadata only; never executes received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent
WORKSPACE = AUDIT.parent
ALLOWED_OLD = WORKSPACE / "oct11-selected-spin-route/next-completed-unit-noise-response/sources"
PPD = WORKSPACE / "oct11-selected-spin-route/next-four-component-pool"
FIXED = "10ca00b79a25321da9d5e850f9a72963e11e7dde"

def identity(p):
    b = p.read_bytes()
    b.decode("utf-8")
    return {"bytes":len(b), "LF":b.count(b"\n"), "CR":b.count(b"\r"),
            "final_LF":b.endswith(b"\n"), "sha256":hashlib.sha256(b).hexdigest(),
            "git_blob":hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def compare(row, p):
    got = identity(p)
    names = {"LF_bytes":"LF", "CR_bytes":"CR"}
    for key, value in row.items():
        field = names.get(key, key)
        if field in got:
            assert value == got[field], (str(p), key, value, got[field])
    return got

def exact_copy(src, target):
    assert not target.exists(), str(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(src.read_bytes())
    assert target.read_bytes() == src.read_bytes()

initial = json.loads((AUDIT/"review-preparation/source-manifest.json").read_bytes())
supplement = json.loads((AUDIT/"antic-preparation/contract-supplement-manifest.json").read_bytes())
fcc = json.loads((AUDIT/"fcc-preparation/source-reading-coverage.json").read_bytes())
fcc_records = {row["id"]:row for row in fcc["records"]}

prefix_own = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/"
prefix_native = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/"
old_initial = {
    "LH-main":(prefix_own+"minimal-source-hit-lift-of-the-original-late-chi.md","lh-main.md"),
    "LH-review":(prefix_own+"review-minimal-source-hit-lift-of-the-original-late-chi.md","lh-review.md"),
    "IRM-main":(prefix_own+"original-input-retention-on-sq-corridors.md","irm-main.md"),
    "IRM-review":(prefix_own+"review-original-input-retention-on-sq-corridors.md","irm-review.md"),
    "OC-main":(prefix_native+"ns-original-completion-energy-audit.md","oc-main.md"),
    "CD-main":(prefix_own+"capped-original-completion-and-terminal-variance.md","cd-main.md"),
    "CD-review":(prefix_own+"review-capped-original-completion-and-terminal-variance.md","review-capped-original-completion-and-terminal-variance.md"),
}
rows=[]
for sid,(repository_path,allowed_name) in old_initial.items():
    previous = next(row for row in initial["actual_gets"] if row["repository_path"]==repository_path)
    original = AUDIT/"review-preparation"/previous["copy_relative_path"]
    got=identity(original)
    assert got["git_blob"]==previous["returned_sha"]==previous["tree_blob_sha"]
    assert got["bytes"]==previous["tree_bytes"] and got["LF"]==previous["lf_count"]
    assert original.read_bytes()==(ALLOWED_OLD/allowed_name).read_bytes()
    target=HERE/"sources"/(sid+".md");exact_copy(original,target)
    rows.append({"id":sid, "retained_copy":str(target.relative_to(HERE)),**got,
                 "source_kind":"personally_complete_old_source", "repository_ref":FIXED,
                 "repository_path":repository_path, "own_previous_source":str(original),
                 "own_scope_manifest":str(AUDIT/"review-preparation/source-manifest.json"),
                 "exact_previous_scope_record":previous,
                 "old_read_range_convention":"Earlier split-line arrays may include the terminal empty split item. Semantic body stops at the actual LF EOF given here; no extra body line is inferred.",
                 "allowed_LPO_old_copy_byte_comparison":str(ALLOWED_OLD/allowed_name),
                 "LPO_new_body_read":False,"current_semantic_reading_claim_from_copy":False})

ih=next(row for row in supplement["sources"] if row["repository_path"]==prefix_native+"ns-predictable-prefix-information.md")
original=AUDIT/"antic-preparation"/ih["copy_path"]
got=identity(original);assert got["git_blob"]==ih["returned_sha"]==ih["tree_blob_sha"]
assert original.read_bytes()==(ALLOWED_OLD/"ih-main.md").read_bytes()
target=HERE/"sources/IH-main.md";exact_copy(original,target)
rows.append({"id":"IH-main","retained_copy":str(target.relative_to(HERE)),**got,
             "source_kind":"personally_complete_old_source","repository_ref":FIXED,
             "repository_path":ih["repository_path"],"own_previous_source":str(original),
             "own_scope_manifest":str(AUDIT/"antic-preparation/contract-supplement-manifest.json"),
             "exact_previous_scope_record":ih,"allowed_LPO_old_copy_byte_comparison":str(ALLOWED_OLD/"ih-main.md"),
             "LPO_new_body_read":False,"current_semantic_reading_claim_from_copy":False})

for sid in ["CFK-main","CFK-review","NFK-main","NFK-review","SSG-main","SSG-review","SSG-role-ledger","MPC-main","MPC-review","SG-main","SG-review","GM-main","GM-review"]:
    previous=fcc_records[sid];original=AUDIT/"fcc-preparation"/previous["retained_copy"]
    got=compare(previous,original)
    assert previous["cumulative_complete_body_understanding"]
    allowed_name="ssg-ledger.md" if sid=="SSG-role-ledger" else sid.lower()+".md"
    allowed=ALLOWED_OLD/allowed_name
    if allowed.is_file():assert original.read_bytes()==allowed.read_bytes()
    target=HERE/"sources"/(sid+".md");exact_copy(original,target)
    rows.append({"id":sid,"retained_copy":str(target.relative_to(HERE)),**got,
                 "source_kind":"personally_complete_old_source" if sid!="SSG-role-ledger" else "personally_complete_author_role_ledger",
                 "own_previous_source":str(original),"own_scope_manifest":str(AUDIT/"fcc-preparation/source-reading-coverage.json"),
                 "exact_previous_scope_record":previous,"fixed_source_binding":previous["fixed_source_binding"],
                 "allowed_LPO_old_copy_byte_comparison":str(allowed) if allowed.is_file() else None,
                 "LPO_new_body_read":False,"current_semantic_reading_claim_from_copy":False})

for sid,name in [("FCC-main","received-fcc/augmentation-certificate-decay-and-four-component-pool-response.md"),("FCC-own-review","complete-independent-review.md")]:
    original=AUDIT/"fcc-review"/name;target=HERE/"sources"/(sid+".md")
    exact_copy(original,target)
    rows.append({"id":sid,"retained_copy":str(target.relative_to(HERE)),**identity(original),
                 "source_kind":"personally_complete_FCC_author_body_or_own_review",
                 "own_previous_source":str(original),"own_scope_manifest":str(AUDIT/"fcc-review/review-freeze.json"),
                 "prior_personal_role":"Full independent nonauthor FCC reviewer; completed one FCC review, not an author or a new vote in this preparation.",
                 "LPO_new_body_read":False,"current_semantic_reading_claim_from_copy":False})

for sid,basename in [("CGP-main","completed-geometry-and-pinned-response-interface.md"),("CGP-review","review-completed-geometry-and-pinned-response-interface.md")]:
    target=HERE/"sources"/(sid.lower()+".md")
    got=identity(target)
    if sid=="CGP-main":assert target.read_bytes()==(ALLOWED_OLD/"cgp-main.md").read_bytes()
    rows.append({"id":sid,"retained_copy":str(target.relative_to(HERE)),**got,
                 "source_kind":"new_own_fixed_10ca_whole_file_GET","repository_ref":FIXED,
                 "repository_path":prefix_own+basename,"old_personal_full_reading":False,
                 "LPO_new_body_read":False,"current_semantic_reading_claim_from_GET":False})

for sid,src in [("AGENTS",AUDIT/"fcc-review/received-fcc/sources/root-agents.md"),("original-problem",AUDIT/"fcc-review/received-fcc/sources/own-problem.md")]:
    target=HERE/"sources"/(sid+".md");exact_copy(src,target)
    rows.append({"id":sid,"retained_copy":str(target.relative_to(HERE)),**identity(src),"source_kind":"old_instruction_or_original_problem","own_previous_source":str(src)})

evidence=[]
for rel in ["review-preparation/source-manifest.json","review-preparation/freeze.json","antic-preparation/contract-supplement-manifest.json","antic-preparation/fixed-source-manifest.json","antic-preparation/freeze.json","fcc-preparation/source-reading-coverage.json","fcc-preparation/primary-source-provenance.json","fcc-preparation/freeze.json","fcc-review/review-freeze.json","fcc-review/source-object-coverage.json","mpc-review/review-freeze.json"]:
    src=AUDIT/rel;target=HERE/"own-prior-evidence"/rel;exact_copy(src,target)
    evidence.append({"original_absolute_path":str(src),"retained_copy":str(target.relative_to(HERE)),**identity(src),"copy_is_new_semantic_reading":False})

parent_checks=[]
for rel in ["review-preparation/freeze.json","antic-preparation/freeze.json","fcc-preparation/freeze.json","fcc-review/review-freeze.json","mpc-review/review-freeze.json"]:
    p=AUDIT/rel;freeze=json.loads(p.read_bytes())
    for row in freeze["files"]:
        target=Path(row["path"])
        if not target.is_absolute():target=p.parent/target
        compare(row,target)
    parent_checks.append({"manifest":str(p),**identity(p),"bound_files_checked":len(freeze["files"]),"mismatches":0})

ppd=json.loads((PPD/"ppd-freeze.json").read_bytes())
assert len(ppd["bound_objects"])==48
for row in ppd["bound_objects"]:
    p=Path(row["path"]);assert p.is_relative_to(PPD);compare(row,p)
ppd_copies=[]
for name in ["genuine-padding-pool-mass-and-response-certificate-decay.md","ppd-source-reading-and-contributions.md","ppd-complete-independent-review-request.md","ppd-author-readback.md","ppd-freeze.json"]:
    src=PPD/name;target=HERE/"received-PPD"/name;exact_copy(src,target)
    ppd_copies.append({"original_absolute_path":str(src),"retained_copy":str(target.relative_to(HERE)),**identity(src),"source_status":"Formally permitted predecessor candidate, not yet an independently reviewed premise; no PPD vote supplied by this preparer."})

report={"preparer":"/root/main_frontier_audit","created_utc":datetime.now(timezone.utc).isoformat(),
        "LPO_candidate_body_formulas_roles_request_received_or_read":False,"topic_blind_claim":False,
        "new_source_copies":rows,"own_prior_evidence_copies":evidence,"old_parent_freezes_checked":parent_checks,
        "PPD_bound_checked":48,"PPD_freeze_identity":identity(PPD/"ppd-freeze.json"),"PPD_retained_objects":ppd_copies,
        "PPD_current_independent_review_received":False,"new_independent_votes":0,
        "received_helpers_executed":False,"mathematical_programs_executed":False,
        "source_or_candidate_objects_modified":False,"mismatches":0,
        "scope_qualification":"Exact scope records are this same preparer's earlier records, with phase-relative wording preserved; current reading coverage is compiled separately. No source author's or root's reading is inherited."}
p=HERE/"source-identity-and-reuse.json";assert not p.exists();p.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"manifest":identity(p),"sources":len(rows),"old_evidence":len(evidence),"PPD_copies":len(ppd_copies),"old_bound_checked":sum(row["bound_files_checked"] for row in parent_checks),"PPD_bound_checked":48,"mismatches":0},ensure_ascii=False))
