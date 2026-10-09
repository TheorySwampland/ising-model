"""Independent FF reviewer metadata; never execute author/received helpers."""
from pathlib import Path
import hashlib
import json

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
AUTHOR=ROOT/"finite-fault-correlation-followup"
PREP=ROOT/"finite-fault-correlation-review/source-preparation"

def identity(data):
    return {"bytes":len(data),"LF":data.count(b"\n"),"CR":data.count(b"\r"),
            "sha256":hashlib.sha256(data).hexdigest(),
            "git_blob":hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()}

def save(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists(): assert path.read_bytes()==data, f"existing difference: {path}"
    else: path.write_bytes(data)

def json_bytes(x): return (json.dumps(x,indent=2,ensure_ascii=False)+"\n").encode()

def verify_packet(origin,target,expected_sha):
    freeze_data=(origin/"freeze.json").read_bytes()
    assert identity(freeze_data)["sha256"]==expected_sha
    frozen=json.loads(freeze_data)
    records=frozen["objects"]
    actual={str(p.relative_to(origin)) for p in origin.rglob("*") if p.is_file()}
    declared={r["path"] for r in records}|{"freeze.json"}
    assert actual==declared,(str(origin),actual-declared,declared-actual)
    checks=[]
    for row in records:
        path=origin/row["path"]; b=path.read_bytes(); ident=identity(b)
        for k,v in ident.items(): assert row[k]==v,(str(path),k)
        save(target/row["path"],b)
        checks.append({"path":row["path"],**ident})
    save(target/"freeze.json",freeze_data)
    return {"origin":str(origin),"freeze":identity(freeze_data),
            "copied_files":len(actual),"bound_files":len(records),"checks":checks}

author=verify_packet(AUTHOR,BASE/"author-packet","45d3eba882bacf3e23f2e4442234cfb03a50e55e04d35b3205c3254e75370ed7")
prep=verify_packet(PREP,BASE/"source-preparation","81f13039c3655966d4c73ae9b44d1ae0cae555f5775f22cdfc313045271f567b")
snapshot_path=ROOT/"posterior-strength-initial-parent.json"
snapshot_data=snapshot_path.read_bytes(); snapshot=json.loads(snapshot_data)
assert snapshot["head"]=="55e2fb6a2596d20b074687b479f93416bb4322b5"
tree=snapshot["tree"]
assert tree["sha"]=="d9a1062e11cfbd7f5e6841b952116a2ae526d000" and not tree.get("truncated",False)
entries={r["path"]:r for r in tree["tree"]}
scope=json.loads((AUTHOR/"sources-and-scope.json").read_text())
source_checks=[]
for row in scope["source_records"]:
    b=(AUTHOR/row["packet_path"]).read_bytes(); ident=identity(b)
    assert b==Path(row["original_local_path"]).read_bytes()
    for k,v in ident.items(): assert row[k]==v
    for match in row["fixed_remote_matches"]:
        exact=entries[match["path"]]
        assert exact["sha"]==ident["git_blob"] and exact["size"]==ident["bytes"]
    prep_source=PREP/"sources"/(row["label"]+".md")
    if prep_source.exists(): assert prep_source.read_bytes()==b
    source_checks.append({"label":row["label"],**ident,
                          "original_local_bytes_equal":True,
                          "matches_preparation_source":prep_source.exists(),
                          "fixed_source_paths":[r["path"] for r in row["fixed_remote_matches"]]})
audit=json.loads((AUTHOR/"fixed-remote-path-audit.json").read_text())
assert identity(snapshot_data)==audit["snapshot_identity"]
diff_path=Path(audit["concurrency_diff_path"])
assert identity(diff_path.read_bytes())==audit["concurrency_diff_identity"]
diff=json.loads(diff_path.read_text())
assert [r["path"] for r in diff]==audit["changed_paths"]
assert not [r for r in diff if r["path"].startswith("research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/")]
evidence={"kind":"Independent identity evidence, not a mathematical program",
          "author_packet":author,"source_preparation":prep,"source_checks":source_checks,
          "fixed_snapshot":{"path":str(snapshot_path),**identity(snapshot_data),
                            "head":snapshot["head"],"true_tree":tree["sha"],
                            "entries":len(entries),"changed_paths":len(diff),
                            "own_unit_changed_paths":0,
                            "scope":"Locally supplied immutable snapshot parsed for declared exact source paths and diff identities; no new network or whole-repository semantic census"},
          "reading":{"new_main_LF":230,"fresh_preparation_source_LF":1795,
                     "fresh_after_freeze_source_LF":303,"total_fresh_source_LF":2098,
                     "retained_GI_complete_review_LF":132,
                     "SD":"locator only, not a premise and not read",
                     "candidate_first_read":"After author final freeze and after source-preparation freeze"},
          "mathematical_program_runs":0,"received_helpers_executed":0,
          "reviewer_contributed_to_new_proof":False}
save(BASE/"identity-and-reading-evidence.json",json_bytes(evidence))
print(json.dumps({"author_files":author["copied_files"],"prep_files":prep["copied_files"],
                  "sources":len(source_checks),"metadata_status":"PASS",
                  "fresh_source_LF":2098,"math_programs":0},indent=2))
