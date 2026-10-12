"""Root-authored CMU identity/scope administration; no mathematical evaluation."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import re

W = Path("/workspace/scratch/028fc82c1e64")
A = W / "oct11-main-frontier-audit/post-qsr-original-pool-response-route"
R = W / "oct11-root-continuation/cmu-root-intake"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
checks = []
cache = {}


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def identity(path):
    path = str(Path(path))
    if path not in cache:
        b = Path(path).read_bytes()
        cache[path] = {
            "bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(
                b"blob " + str(len(b)).encode("ascii") + b"\0" + b
            ).hexdigest(),
        }
    return cache[path]


def selected_id(obj):
    src = obj.get("identity", obj)
    return {k: src[k] for k in KEYS}


def check(group, label, actual, expected):
    checks.append({
        "group": group, "label": label,
        "actual": actual, "expected": expected, "matched": actual == expected,
    })


def members(authority_path):
    obj = read_json(authority_path)
    raw = obj.get("bound_objects", obj.get("bound_files", []))
    out = {}
    for item in raw:
        p = Path(item["path"])
        if not p.is_absolute():
            p = Path(authority_path).parent / p
        out[str(p)] = selected_id(item)
    return out


f = read_json(A / "candidate-freeze.json")
reg = read_json(A / "source-register.json")
add = read_json(A / "additional-reading-context.json")
loc = read_json(A / "old-source-locators.json")
pre = read_json(A / "prefreeze-verification.json")
sv = read_json(A / "source-identity-verification.json")
check("pin", "candidate freeze SHA256",
      identity(A / "candidate-freeze.json")["sha256"],
      "701239da61f62792c7fac5063afd94c59cdf39ca6e3fe23a2b484ff63866e2cd")
check("pin", "candidate freeze Git blob",
      identity(A / "candidate-freeze.json")["git_blob"],
      "3186cef6cab5d7ea23c235a136ddf520037d9218")
check("pin", "main SHA256", identity(f["main_path"])["sha256"],
      "20dc507f687c4f4af6f3132ac1b58de68460a3e35dae6be264364dbc12cef2f3")
check("pin", "old pure locator SHA256",
      identity(A / "old-source-locators.json")["sha256"],
      "23f6eb123634ed8f8f61afdf892513e1a7a058cf36b857697cb39b6903648996")

bound = {x["path"]: x for x in f["bound_objects"]}
for p, row in bound.items():
    check("candidate direct bytes", p, identity(p), selected_id(row))
resident = {str(p) for p in A.rglob("*") if p.is_file()}
expected_resident = {p for p, row in bound.items() if row["kind"] == "resident"}
expected_resident.add(str(A / "candidate-freeze.json"))
check("candidate set", "unique bound entries", len(bound), 66)
check("candidate set", "complete resident set", sorted(resident), sorted(expected_resident))
check("candidate set", "resident including freeze", len(resident), 17)
check("candidate set", "external count", sum(x["kind"] != "resident" for x in bound.values()), 50)
check("candidate set", "record counts", [len(reg["source_records"]), len(add["records"])], [30, 9])
check("candidate role", "sole author", f["author"], "/root/main_frontier_audit")
check("candidate role", "new independent votes", f["independent_review_votes"], 0)
check("candidate role", "root new proof or repair", f["root_new_proof_or_repair"], False)

authority_ids = {}
for row in reg["direct_old_authorities"] + add["extra_authorities"]:
    authority_ids[row["absolute_path"]] = row["identity"]
for p, expected in authority_ids.items():
    check("old authority identity", p, identity(p), expected)

locator_by_id = {x["id"]: x for x in loc["source_objects"]}
check("pure locator set", "same 30 ids", sorted(locator_by_id),
      sorted(x["id"] for x in reg["source_records"]))
old_members = {p: members(p) for p in authority_ids}
for row in reg["source_records"]:
    label, p, expected = row["id"], row["absolute_path"], row["identity"]
    authority = row["old_identity_authority"]
    old = locator_by_id[label]
    check("source locator identity", label,
          [old["absolute_path"], selected_id(old), old["old_identity_authority"], old.get("locator")],
          [p, expected, authority, row.get("locator")])
    check("source direct old member", label, old_members[authority].get(p), expected)
    check("source current bound member", label, selected_id(bound[p]), expected)
    check("source own scope flags", label,
          [row["same_actor_prior_complete_body"], row["new_review_votes"],
           row["deeper_readings_or_checks_inherited"]],
          [True, 0, False])
    evidence = Path(row["prior_own_reading_evidence"])
    if evidence.suffix == ".md":
        text = evidence.read_text(encoding="utf-8")
        check("same actor evidence", label,
              ["/root/main_frontier_audit" in text, expected["git_blob"] in text],
              [True, True])
    else:
        obj = read_json(evidence)
        reader = obj.get("preparer", obj.get("actor", obj.get("reviewer")))
        check("same actor identity", label, reader, "/root/main_frontier_audit")
        if "records" in obj:
            found = [x for x in obj["records"] if x.get("git_blob") == expected["git_blob"]]
            check("same actor record", label,
                  any(selected_id(x) == expected and x["cumulative_personal_complete_body"]
                      for x in found), True)
        elif "current_remote_source_records" in obj:
            found = [x for x in obj["current_remote_source_records"]
                     if x["identity"]["git_blob"] == expected["git_blob"]]
            check("same actor record", label,
                  any(x["identity"] == expected and x["current_full_semantic_read"]
                      for x in found), True)
        else:
            check("same actor review membership", label, members(evidence).get(p), expected)
    if str(evidence) != authority:
        check("scope evidence old bound", label,
              old_members[authority].get(str(evidence)), identity(evidence))

for row in add["records"]:
    p, authority = row["absolute_path"], row["authority"]
    check("exploration direct old member", row["id"],
          old_members[authority].get(p), row["identity"])
    check("exploration role", row["id"],
          [row["same_actor_prior_complete"], row["new_premise_or_proof"]], [True, False])
    if "same_bytes_as_registered_path" in row:
        check("same byte alias", row["id"], identity(p),
              identity(row["same_bytes_as_registered_path"]))

expected_external = sorted((p, x["sha256"]) for p, x in bound.items()
                           if x["kind"] != "resident")
check("prefreeze direct set", "all 50 external identities",
      sorted((x["path"], x["sha256"]) for x in pre["external_objects"]), expected_external)
check("main identity", "freeze", identity(f["main_path"]), f["main_identity"])
check("main identity", "prefreeze", identity(f["main_path"]), pre["main_identity"])
check("locator identity", "prefreeze", identity(A / "old-source-locators.json"),
      pre["locator_identity"])
text = Path(f["main_path"]).read_text(encoding="utf-8")
tags = re.findall(r"\\tag\{(CMU\d+)\}", text)
check("text administration", "27 ordered labels", tags, ["CMU" + str(i) for i in range(1, 28)])
request = (A / "complete-independent-review-request.md").read_text(encoding="utf-8")
check("text administration", "ten request groups",
      re.findall(r"^(\d+)\. \*\*", request, re.M), [str(i) for i in range(1, 11)])
check("author check report", "author reported differences", [pre["differences"], sv["differences"]], [0, 0])
check("author check report", "author exact 30 current identities",
      sorted((x["id"], x["actual_identity"]["sha256"]) for x in sv["source_objects"]),
      sorted((x["id"], x["identity"]["sha256"]) for x in reg["source_records"]))

report = {
    "kind": "Root CMU independent metadata reception; no mathematical verdict",
    "actor": "/root", "unit": "Ising 3.3.3",
    "verified_utc": datetime.now(timezone.utc).isoformat(),
    "candidate_freeze": {"path": str(A / "candidate-freeze.json"),
                         "identity": identity(A / "candidate-freeze.json")},
    "main": {"path": f["main_path"], "identity": identity(f["main_path"])},
    "check_count": len(checks),
    "differences": sum(not c["matched"] for c in checks),
    "groups": dict(Counter(c["group"] for c in checks)),
    "checks": checks,
    "all_old_transitive_binding_sets_rechecked": False,
    "old_reading_scope": "Direct relevant own-reader fields and matching old members only.",
    "received_helper_execution_import_source": 0,
    "mathematical_programs": 0,
    "root_new_candidate_proof": False,
    "root_new_independent_vote": 0,
    "original_problem": "OPEN",
}
dest = R / "candidate-verification.json"
assert not dest.exists(), "Refuse to replace an existing root verification."
dest.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({k: report[k] for k in ("verified_utc", "check_count", "differences", "groups")}))
print(json.dumps({"output": str(dest), "identity": identity(dest)}))
if report["differences"]:
    raise SystemExit(1)

