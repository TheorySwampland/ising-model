"""Root-authored CMU preparation reception: metadata only, no received code."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
P = W / "oct11-source-response-route/cmu-review-preparation"
R = W / "oct11-root-continuation/cmu-root-intake"
L = W / "oct11-main-frontier-audit/post-qsr-original-pool-response-route/old-source-locators.json"
C = L.parent / "candidate-freeze.json"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
checks = []

def ident(path):
    b = Path(path).read_bytes()
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def fields(row):
    x = row.get("identity", row)
    return {k: x[k] for k in FIELDS if k in x}

def check(group, label, actual, expected):
    checks.append({"group": group, "label": label, "actual": actual,
                   "expected": expected, "equal": actual == expected})

def member_path(freeze_path, member):
    path = Path(member["path"])
    return path if path.is_absolute() else Path(freeze_path).parent / path

def digest(row):
    b = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(b).hexdigest()

def pointer(document, ptr):
    value = document
    for part in ptr.strip("/").split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value

f = read(P / "preparation-freeze.json")
s = read(P / "source-scope.json")
p = read(P / "personal-reading-projection.json")
i = read(P / "initial-intake.json")
loc = read(L)
o = read(P / "opening.json")
check("pins", "preparation SHA256", ident(P / "preparation-freeze.json")["sha256"],
      "d12a688118d874cb39c930e2750213ecc8718821952ca1fc0d814cd36c3d8235")
check("pins", "preparation Git blob", ident(P / "preparation-freeze.json")["git_blob"],
      "c4b7803e7db7d8b8d1bfa649c5904f1ba9ede01f")
check("pins", "pure locator SHA256", ident(L)["sha256"],
      "23f6eb123634ed8f8f61afdf892513e1a7a058cf36b857697cb39b6903648996")
check("pins", "CMU unchanged author candidate", ident(C)["sha256"],
      "701239da61f62792c7fac5063afd94c59cdf39ca6e3fe23a2b484ff63866e2cd")
check("locator", "entire original/copy bytes", (P / "old-source-locators.json").read_bytes() == L.read_bytes(), True)
for x in f["bound_files"]:
    check("direct preparation bytes", x["path"], ident(x["path"]), x["identity"])
residents = [x for x in f["bound_files"] if x["location"] == "resident"]
external = [x for x in f["bound_files"] if x["location"] == "external"]
actual_set = sorted(str(x) for x in P.rglob("*") if x.is_file())
expected_set = sorted([x["path"] for x in residents] + [str(P / "preparation-freeze.json")])
check("file set", "exact complete resident files", actual_set, expected_set)
check("file set", "89/19/70/20", [len(f["bound_files"]), len(residents), len(external), len(actual_set)], [89, 19, 70, 20])
check("roles", "independent preparation only", [
    f["actor"], f["CMU_new_proof_author"], f["CMU_body_formula_roles_request_or_formation_contact"],
    f["new_CMU_proof_contributions"], f["new_CMU_complete_nonauthor_votes"], f["CMU_verdict"]],
    ["/root/source_response_route", "/root/main_frontier_audit", False, 0, 0, None])
check("roles", "scope before new candidate", [
    s["actor"], s["CMU_candidate_body_formula_roles_request_contact"], s["new_CMU_review_votes"],
    s["new_CMU_proof_contributions"], s["CMU_verdict"], p["actor"]],
    ["/root/source_response_route", False, 0, 0, None, "/root/source_response_route"])
check("chronology", "preparation after FEP freeze",
      datetime.fromisoformat(o["created_utc"]) > datetime.fromisoformat(read(W / "oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate/candidate-freeze.json")["frozen_utc"]), True)
check("source set", "30 / 26 / 4 / 5 / 4", [len(s["records"]), len(p["records"]),
      sum(x["personal_anchor"] is None for x in s["records"]), len(i["authorities"]), len(s["personal_reading_anchors"])],
      [30, 26, 4, 5, 4])
lm = {x["id"]: x for x in loc["source_objects"]}
im = {x["id"]: x for x in i["sources"]}
sm = {x["id"]: x for x in s["records"]}
check("source set", "identical source identifiers", sorted(sm), sorted(lm))
authorities = {x["path"]: x for x in i["authorities"]}
old = {}
for a in i["authorities"]:
    check("handed authority", a["id"], ident(a["path"]), a["identity"])
    old[a["path"]] = read(a["path"])
    declared = next(x for x in loc["old_authority_objects"] if x["absolute_path"] == a["path"])
    check("authority locator", a["id"], fields(declared), a["identity"])
for x in s["records"]:
    z, init = lm[x["id"]], im[x["id"]]
    check("original source bytes", x["id"], ident(x["original_path"]), x["identity"])
    check("complete locator semantics", x["id"],
          [x["original_path"], x["identity"], x["handed_locator"], x["authority"]],
          [z["absolute_path"], fields(z), z["locator"], z["old_identity_authority"]])
    check("initial source mapping", x["id"],
          [init["original_path"], init["identity"], init["locator"], init["handed_authority"], init["reading_requirement"]],
          [x["original_path"], x["identity"], x["handed_locator"], x["authority"], z["reading_requirement"]])
    a = authorities[x["authority"]]
    m = old[x["authority"]][a["member_key"]][x["direct_authority_member_index"] - x["direct_authority_member_index_base"]]
    check("direct old source member", x["id"],
          [str(member_path(a["path"], m)), fields(m)], [x["original_path"], x["identity"]])
    check("complete personal scope and no inheritance", x["id"],
          [x["complete_personal_scope"], x["other_actor_reading_inherited"], x["new_source_review_vote"]],
          [[[1, x["identity"]["LF"]]], False, 0])
    if x["new_local_copy"]:
        check("new prior-source copy", x["id"], ident(x["new_local_copy"]), x["identity"])
        ranges = x["current_complete_read"]["ranges"]
        check("new complete displayed intervals", x["id"],
              [ranges[0][0], ranges[-1][1], all(ranges[k][1] + 1 == ranges[k+1][0] for k in range(len(ranges)-1))],
              [1, x["identity"]["LF"], True])
anchors = {x["id"]: x for x in s["personal_reading_anchors"]}
for a in anchors.values():
    af, scope = read(a["freeze_path"]), read(a["scope_path"])
    check("personal authority bytes", a["id"], ident(a["freeze_path"]), a["freeze_identity"])
    check("personal scope bytes", a["id"], ident(a["scope_path"]), a["scope_identity"])
    check("personal scope ownership", a["id"], any(scope.get(k) == "/root/source_response_route" for k in ("actor", "reader", "reviewer")), True)
    check("personal authority ownership", a["id"], any(af.get(k) == "/root/source_response_route" for k in ("actor", "reader", "reviewer", "proof_author")), True)
    m = af[a["scope_direct_member_key"]][a["scope_direct_member_index"] - a["scope_direct_member_index_base"]]
    check("personal scope old member", a["id"], [str(member_path(a["freeze_path"], m)), fields(m)],
          [a["scope_path"], a["scope_identity"]])
    old[a["scope_path"]] = scope
for x in p["records"]:
    a, current = anchors[x["anchor_id"]], sm[x["id"]]
    prior = pointer(old[a["scope_path"]], x["pointer"])
    check("exact complete personal record", x["id"], x["record"], prior)
    check("personal record digest", x["id"], digest(prior), x["canonical_record_sha256"])
    check("personal source identity in record", x["id"], fields(prior), current["identity"])
    pa = current["personal_anchor"]
    check("personal relation", x["id"],
          [x["scope_path"], x["pointer"], x["canonical_record_sha256"], x["anchor_id"]],
          [pa["scope_path"], pa["pointer"], pa["canonical_record_sha256"], pa["id"]])
    check("personal old body counterpart", x["id"], ident(pa["exact_prior_copy"]), current["identity"])
expected_external = {str(L)}
expected_external.update(x["original_path"] for x in s["records"])
expected_external.update(x["path"] for x in i["authorities"])
for a in anchors.values():
    expected_external.update([a["scope_path"], a["freeze_path"]])
expected_external.update(x["personal_anchor"]["exact_prior_copy"] for x in s["records"] if x["personal_anchor"])
check("external coverage", "exact70 independently derived paths", sorted(x["path"] for x in external), sorted(expected_external))
check("external coverage", "scope agrees with freeze", sorted(x["path"] for x in s["external_bindings"]), sorted(expected_external))
for x in s["external_bindings"]:
    check("scope external declaration", x["path"], x["identity"], next(y["identity"] for y in external if y["path"] == x["path"]))
for name, count in [("initial-intake.json", 69), ("preparation-verification.json", 127), ("pre-readback-verification.json", 137), ("final-verification.json", 137)]:
    q = read(P / name)
    check("preparer recorded checks", name, [q["check_count"], len(q["checks"]), q["differences"], all(z["equal"] for z in q["checks"])], [count, count, [], True])
final = read(P / "final-verification.json")
for key, name in [("current_preparation_identity", "preparation.md"), ("current_contact_identity", "execution-and-contact.md"),
                  ("current_scope_identity", "source-scope.json"), ("current_projection_identity", "personal-reading-projection.json")]:
    check("final text declaration", name, ident(P / name), final[key])
check("historical pre-readback checks", "same137 check entries retained", read(P / "pre-readback-verification.json")["checks"], final["checks"])
failed = [x for x in checks if not x["equal"]]
result = {"kind": "Root reception of CMU independent old-source preparation", "actor": "/root", "unit": "Ising 3.3.3",
          "verified_utc": datetime.now(timezone.utc).isoformat(), "preparation_freeze": {"path": str(P / "preparation-freeze.json"), "identity": ident(P / "preparation-freeze.json")},
          "check_count": len(checks), "differences": len(failed), "groups": dict(Counter(x["group"] for x in checks)),
          "checks": checks, "root_new_CMU_proof": False, "root_new_independent_vote": 0,
          "whole_old_transitive_sets_rechecked": False, "mathematical_programs": 0,
          "received_helper_execution_import_source_or_adaptation": 0, "original_problem": "OPEN"}
out = R / "preparation-verification.json"
with out.open("x", encoding="utf-8") as handle:
    handle.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"verified_utc": result["verified_utc"], "check_count": len(checks), "differences": len(failed), "groups": result["groups"]}, ensure_ascii=False))
print(json.dumps({"output": str(out), "identity": ident(out)}, ensure_ascii=False))
if failed:
    print(json.dumps(failed, ensure_ascii=False))
    raise SystemExit(1)
