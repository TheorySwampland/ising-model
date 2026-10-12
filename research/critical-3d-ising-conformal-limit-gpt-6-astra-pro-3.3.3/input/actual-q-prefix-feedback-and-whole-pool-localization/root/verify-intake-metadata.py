"""Root-authored direct QPF package metadata intake; no mathematics or received code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import re

ROOT = Path("/workspace/scratch/028fc82c1e64")
OUT = ROOT / "oct11-root-continuation/qpf-root-intake"
CAND = ROOT / "oct11-selected-spin-route/next-actual-fk-feedback-comparison"
PREP = ROOT / "oct11-source-response-route/qpf-review-preparation"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
actual_checks = []

def read(path):
    return json.loads(Path(path).read_bytes().decode("utf-8"))

def ident(path):
    b = Path(path).read_bytes()
    b.decode("utf-8")
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def check(path, expected, label):
    a = ident(path)
    e = expected.get("identity", expected)
    compared = [k for k in FIELDS if k in e]
    assert "sha256" in compared and "git_blob" in compared, (label, "missing identity")
    assert all(a[k] == e[k] for k in compared), (label, str(path), a, e)
    actual_checks.append({"label": label, "path": str(path), "identity": a, "compared_fields": compared})
    return a

def point(d, pointer):
    for raw in pointer.split("/")[1:]:
        k = raw.replace("~1", "/").replace("~0", "~")
        d = d[int(k)] if isinstance(d, list) else d[k]
    return d

def resolved(base, raw):
    p = Path(raw)
    return p if p.is_absolute() else base / p

def bindings(d):
    for key in ("bound_objects", "bound_files", "files"):
        if key in d and isinstance(d[key], list):
            return d[key]
    raise KeyError("No observed direct-member array in this manifest")

def package(freeze, expected_sha, count, resident_total):
    fid = ident(freeze)
    assert fid["sha256"] == expected_sha
    d = read(freeze)
    rows = bindings(d)
    assert len(rows) == count
    resident = []
    checks_start = len(actual_checks)
    for i, row in enumerate(rows):
        p = resolved(freeze.parent, row["path"])
        check(p, row, f"{freeze.name} direct binding {i}")
        if p.is_relative_to(freeze.parent):
            resident.append(str(p))
    actual = sorted(str(p) for p in freeze.parent.rglob("*") if p.is_file())
    expected = sorted(resident + [str(freeze)])
    assert actual == expected and len(actual) == resident_total
    return {"freeze_path": str(freeze), "freeze_identity": fid,
            "direct_bound_count": count, "resident_bound": len(resident),
            "external_bound": count-len(resident), "resident_including_freeze": len(actual),
            "all_direct_identities_and_file_sets_match": True,
            "direct_checks": actual_checks[checks_start:]}

utc = datetime.now(timezone.utc).isoformat()
prep_result = package(PREP/"preparation-freeze.json",
    "389137f40ac50797595f16aaba6cec02de677197193a041eab9be243aaaa3260", 120, 52)
scope = read(PREP/"source-scope.json")
initial = read(PREP/"initial-intake.json")
locator = read(PREP/"old-source-locators.json")
projection = read(PREP/"prior-reading-projection.json")
verification = read(PREP/"identity-verification.json")
assert len(scope["records"]) == len(initial["rows"]) == len(locator["old_objects"]) == 35
assert Path(initial["locator_original"]).read_bytes() == Path(initial["locator_copy"]).read_bytes()
check(initial["locator_original"], initial["locator_identity"], "pure locator original")
check(initial["locator_copy"], initial["locator_identity"], "pure locator retained")
rows = {r["index"]: r for r in scope["records"]}
triple_checks = []
for s, i, l in zip(scope["records"], initial["rows"], locator["old_objects"]):
    assert s["index"] == i["index"]
    assert s["authorized_original"] == i["authorized_original"] == l["absolute_retained_path"]
    assert s["retained_copy"] == i["own_copy"]
    a = check(s["authorized_original"], s["identity"], f"prep source original {s['index']}")
    check(s["retained_copy"], i["identity"], f"prep source retained {s['index']}")
    assert all(a[k] == l[k] for k in FIELDS if k in l)
    assert Path(s["authorized_original"]).read_bytes() == Path(s["retained_copy"]).read_bytes()
    assert i["original_readonly_path_locator_only"] == l["original_readonly_path"]
    assert i["authority_freeze_locator_only_not_traversed"] == l["authority_freeze"]
    triple_checks.append({"index": s["index"], "path": s["retained_copy"], "identity": a,
                          "scope_initial_locator_and_bytes_match": True})
anchor_checks = []
for a in projection["old_anchors"]:
    check(a["path"], a["identity"], "prep own source-scope anchor")
    check(a["own_freeze_path"], a["own_freeze_identity"], "prep own anchor freeze")
    f = read(a["own_freeze_path"])
    for member in a["exact_freeze_member_records"]:
        assert point(f, member["pointer"]) == member["record"]
        assert resolved(Path(a["own_freeze_path"]).parent, member["record"]["path"]) == Path(a["path"])
    anchor_checks.append({"path": a["path"], "freeze": a["own_freeze_path"],
                          "exact_direct_member_records": a["exact_freeze_member_records"]})
project_checks = []
for r in projection["records"]:
    p = r["selected_same_reader_record"]
    assert point(read(p["anchor_path"]), p["json_pointer"]) == p["exact_record"]
    check(r["current_copy"], r["identity"], "prep current projected source")
    e = p["exact_record"].get("identity", p["exact_record"])
    assert all(r["identity"][k] == e[k] for k in FIELDS if k in e)
    s = rows[r["source_index"]]
    prior = s["earlier_exact_record"]
    assert prior["anchor_path"] == p["anchor_path"] and prior["json_pointer"] == p["json_pointer"]
    assert prior["source_index"] == r["source_index"]
    project_checks.append({"source_index": r["source_index"], "anchor": p["anchor_path"],
                           "pointer": p["json_pointer"], "exact_record_equal": True})
prior_body_checks = []
for r in verification["selected_personal_record_checks"]:
    b = r["own_prior_body_recheck"]
    check(b["path"], b["identity"], "prep prior personally read body")
    member = point(read(b["freeze_path"]), b["member_pointer"])
    assert resolved(Path(b["freeze_path"]).parent, member["path"]) == Path(b["path"])
    check(b["path"], member, "prep prior body direct freeze member")
    assert b["identity"] == rows[r["source_index"]]["identity"]
    prior_body_checks.append({"source_index": r["source_index"], "body": b["path"],
                              "freeze": b["freeze_path"], "pointer": b["member_pointer"], "matches": True})
ledger_checks = []
for r in verification["new_peer_ledger_direct_source_members"]:
    ledger = rows[r["ledger_index"]]["retained_copy"]
    member = point(read(ledger), r["json_pointer"])
    check(rows[r["source_index"]]["retained_copy"], member, "prep direct peer ledger source")
    ledger_checks.append({**r, "root_actual_recheck": True})
review_relations = []
for r in scope["main_and_complete_review_relationships"]:
    a = check(rows[r["main_index"]]["retained_copy"], r["main_identity"], "prep main/review main")
    check(rows[r["review_index"]]["retained_copy"], r["review_identity"], "prep main/review review")
    body = Path(rows[r["review_index"]]["retained_copy"]).read_text()
    assert (a["sha256"] in body) == r["current_main_sha256_literal_in_review_text"]
    if r["source"] == "MH":
        assert "1d7991b20cb543b5c60fc9b87f65d490e873ef8d22e06cb7efa646f60fda1294" in body
    review_relations.append({"source": r["source"], "current_main_sha_literal": a["sha256"] in body,
                             "special_scope": r["special_scope"]})
assert len(anchor_checks) == 7 and len(project_checks) == len(prior_body_checks) == 19
assert len(ledger_checks) == len(review_relations) == 14
assert scope["contact"]["QPF_verdict"] is None and not scope["contact"]["QPF_main_opened"]
prep_result.update({"kind": "Root actual QPF old-source preparation reception",
    "actor": "/root", "verified_utc": utc, "source_triples": triple_checks,
    "seven_direct_own_anchor_members": anchor_checks, "nineteen_exact_personal_projections": project_checks,
    "nineteen_actual_prior_body_members": prior_body_checks, "fourteen_peer_ledger_members": ledger_checks,
    "fourteen_main_review_relations": review_relations, "all_differences": [],
    "scope": "Direct current identities and exact selected records only; no all-ancestor rerun or inherited mathematical reading.",
    "candidate_body_contact_by_preparing_agent_at_its_freeze": False, "new_proof_or_review_votes": 0,
    "received_helpers_executed_imported_sourced": 0, "mathematical_programs": 0, "original_problem": "OPEN"})

candidate_result = package(CAND/"qpf-freeze.json",
    "9365a7fbf2d5fcc443e64dd1b84cf21dce2cd5599a008db9145720cf2e8c11ee", 109, 85)
sources = read(CAND/"source-identities.json")
final = read(CAND/"source-final-verification.json")
remote_checks = []
for r in sources["remote_copies"]:
    p = CAND/r["copied_path"]
    a = check(p, r, "candidate saved remote source")
    response = read(CAND/r["get_evidence"])
    d = response["structuredContent"]
    assert not response.get("isError") and d["content"].encode("utf-8") == p.read_bytes()
    assert d["sha"] == r["returned_blob"] == a["git_blob"]
    remote_checks.append({"path": str(p), "saved_get": r["get_evidence"],
                          "returned_blob": d["sha"], "complete_saved_UTF8_equal": True})
old_checks = []
for r in sources["old_copies"]:
    p = Path(r["original_path"])
    a = check(p, r, "candidate old original source")
    check(CAND/r["copied_path"], r, "candidate old retained copy")
    assert p.read_bytes() == (CAND/r["copied_path"]).read_bytes()
    f = Path(r["authority_freeze"])
    matches = [x for x in bindings(read(f)) if resolved(f.parent, x["path"]) == p]
    assert matches, (str(p), str(f))
    for member in matches:
        check(p, member, "candidate old exact authority member")
    old_checks.append({"path": str(p), "authority_freeze": str(f),
                       "copied_path": r["copied_path"], "direct_member_matches": len(matches)})
for r in sources["old_authority_freeze_identities"]:
    check(r["path"], r, "candidate old authority freeze identity")
for r in final["remote_body_checks"] + final["old_member_and_copy_checks"] + final["old_authority_identity_checks"]:
    check(r["path"], r, "candidate final source-verification relation")
check(final["pre_B17_checkpoint"]["path"], final["pre_B17_checkpoint"], "candidate pre-B17 checkpoint")
assert len(remote_checks) == 20 and len(old_checks) == 19
assert len(sources["old_authority_freeze_identities"]) == 5
f = read(CAND/"qpf-freeze.json")
main = (CAND/f["main"]["path"]).read_text()
tags = re.findall(r"\\tag\{(QPF[0-9]+)\}", main)
assert tags == f["main_tags"] and len(tags) == 33
candidate_result.update({"kind": "Root actual QPF candidate direct reception",
    "actor": "/root", "verified_utc": utc, "twenty_saved_remote_body_and_returned_blob_checks": remote_checks,
    "nineteen_old_source_copy_and_direct_member_checks": old_checks, "authority_freeze_identities": 5,
    "final_source_verification_relations": 44, "pre_B17_checkpoint_identity": final["pre_B17_checkpoint"],
    "exact_main_formula_tags": tags, "all_differences": [],
    "scope": "Current direct bindings, saved GET bodies and exact old members; no new remote GET, all-ancestor audit, proof or review vote.",
    "received_helpers_executed_imported_sourced": 0, "mathematical_programs": 0, "original_problem": "OPEN"})
OUT.mkdir(exist_ok=True)
for name, data in [("preparation-verification.json", prep_result), ("candidate-verification.json", candidate_result)]:
    path = OUT/name
    assert not path.exists(), str(path)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"path": str(path), "identity": ident(path), "verified_utc": utc}, ensure_ascii=False))
print(json.dumps({"prep": [120, 52, 35, 7, 19, 19, 14, 14],
                  "candidate": [109, 85, 20, 19, 5, 33], "differences": 0}))
