"""Root-authored direct RCE candidate/old-source metadata reception only."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json
import re

W = Path("/workspace/scratch/028fc82c1e64")
P = W / "oct11-main-frontier-audit/post-cmu-positive-pool-response-route"
R = W / "oct11-root-continuation/rce-root-intake"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
checks = []

def ident(path):
    b = Path(path).read_bytes()
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def fields(row):
    d = row.get("identity", row)
    return {k: d[k] for k in KEYS if k in d}

def check(group, label, actual, expected):
    checks.append({"group": group, "label": label, "actual": actual, "expected": expected, "equal": actual == expected})

def old_member(freeze_path, location):
    m = re.fullmatch(r"\$\.(bound_files|bound_objects)\[(\d+)\]", location)
    if not m:
        raise ValueError("Unsupported explicit old member pointer: " + location)
    member = read(freeze_path)[m[1]][int(m[2])]
    path = Path(member["path"])
    if not path.is_absolute():
        path = Path(freeze_path).parent / path
    return str(path), fields(member)

f = read(P / "candidate-freeze.json")
s = read(P / "source-reading-register.json")
v = read(P / "source-identity-verification.json")
loc = read(P / "old-source-locators.json")
pre = read(P / "prefreeze-verification.json")
opening = read(P / "opening-contact.json")
context = read(P / "additional-context.json")
check("pins", "candidate SHA256", ident(P / "candidate-freeze.json")["sha256"],
      "41b7e29f91685198720d0b4a74dd2bcd5bfd2c183a7b13f1ce11dc56f92e47fd")
check("pins", "candidate Git blob", ident(P / "candidate-freeze.json")["git_blob"],
      "f254b488d44a9b302e6d499ec946d27f4eb49034")
check("pins", "main SHA256", ident(f["main_path"])["sha256"],
      "62cce17b104853339b9d007e6c985bf3ecfe6cdbfd029bfe4a78f84fd34bbd15")
check("pins", "pure locator SHA256", ident(P / "old-source-locators.json")["sha256"],
      "c756f5812baf6ef7e7778a6ac7cab92932f33ebf3be34df76c97b5a086b26920")
for b in f["bound_objects"]:
    check("direct candidate bytes", b["path"], ident(b["path"]), b["identity"])
res = [b for b in f["bound_objects"] if b["residency"] == "resident"]
ext = [b for b in f["bound_objects"] if b["residency"] == "external"]
actual_files = sorted(str(q.relative_to(P)) for q in P.rglob("*") if q.is_file())
check("file set", "exact15", actual_files, sorted(f["resident_files_including_freeze"]))
check("file set", "50/14/36/15", [len(f["bound_objects"]), len(res), len(ext), len(actual_files)], [50,14,36,15])
check("file set", "resident members exactly14", sorted(str(Path(q["path"]).relative_to(P)) for q in res),
      sorted(x for x in actual_files if x != "candidate-freeze.json"))
check("roles", "sole author/no independent vote", [f["author"], s["actor"], f["complete_independent_RCE_reviews"], f["original_problem"]],
      ["/root/main_frontier_audit", "/root/main_frontier_audit", 0, "OPEN"])
sm = {x["id"]: x for x in s["source_records"]}
lm = {x["id"]: x for x in loc["source_objects"]}
jm = {x["id"]: x for x in v["source_joins"]}
check("source set", "26 exact identifiers", [len(sm), sorted(sm), sorted(jm)], [26, sorted(lm), sorted(lm)])
for x in s["source_records"]:
    y, join = lm[x["id"]], jm[x["id"]]
    check("source bytes", x["id"], ident(x["absolute_path"]), x["identity"])
    check("complete locator relation", x["id"],
          [x["absolute_path"], x["identity"], x["old_identity_authority"], x["locator"]],
          [y["absolute_path"], fields(y), y["old_identity_authority"], y["locator"]])
    check("source reading declaration", x["id"], [
        x["full_body_scope"], x["current_remote_GET"], x["new_review_votes"], x["other_actor_reading_inherited"]],
        ["All " + str(x["identity"]["LF"]) + " LF; no unread remainder.", 0, 0, False])
    check("join identifiers", x["id"], [join["path"], join["authority"], join["differences"]],
          [x["absolute_path"], x["old_identity_authority"], 0])
    for ptr in join["explicit_member_locations"]:
        got = old_member(join["authority"], ptr)
        check("direct old source member", x["id"] + " " + ptr, list(got), [x["absolute_path"], x["identity"]])
for a in loc["old_identity_anchors"]:
    check("old authority bytes", a["id"], ident(a["absolute_path"]), fields(a))
    declared = next(z for z in v["anchors"] if z["id"] == a["id"])
    check("old authority exact declaration", a["id"], a, declared)
    doc = read(a["absolute_path"])
    check("old authority same actor", a["id"],
          any(doc.get(k) == "/root/main_frontier_audit" for k in ("actor", "preparer", "reviewer")), True)
check("evidence records", "same two complete declarations", s["own_prior_evidence"], v["own_provenance_inputs"])
for e in s["own_prior_evidence"]:
    check("personal evidence bytes", e["path"], ident(e["path"]), e["identity"])
    for ptr in e["selected_member_locations"]:
        check("personal evidence member", e["path"], list(old_member(e["authority"], ptr)), [e["path"], e["identity"]])
    doc = read(e["path"])
    check("personal evidence same actor", e["path"], any(doc.get(k) == "/root/main_frontier_audit" for k in ("actor", "preparer", "reviewer")), True)
old_scope_path = W / "oct11-main-frontier-audit/rpf-review-preparation/source-reading-coverage.json"
old_scope = read(old_scope_path)
reuse = [x for x in s["source_records"] if x["actual_reading_mode"] == "same-actor full reading reused"]
for x in reuse:
    if x["old_identity_authority"].endswith("rpf-review-preparation/freeze.json"):
        entries = [y for y in old_scope["records"] if y["git_blob"] == x["identity"]["git_blob"]]
        check("eight personal old scopes", x["id"], [
            len(entries), fields(entries[0]), entries[0]["cumulative_personal_complete_body"], entries[0]["new_review_vote"]],
            [1, x["identity"], True, False])
    else:
        old_freeze = read(x["old_identity_authority"])
        check("three own old review roles", x["id"], any(old_freeze.get(k) == "/root/main_frontier_audit" for k in ("actor", "reviewer")), True)
peer_scope = read(W / "oct11-main-frontier-audit/post-lts-peer-response-intake/source-reading-coverage.json")
for name in ("bcr-main", "bcr-review", "rpc-main", "rpc-review"):
    entries = [x for x in peer_scope["current_remote_source_records"] if x["label"] == name]
    x = entries[0]
    check("four prior peer scope records", name,
          [len(entries), x["identity"], x["current_full_semantic_read"], x["new_ancestor_or_candidate_vote"], x["other_actor_reading_inherited"]],
          [1, sm[name]["identity"], True, 0, False])
for x in context["objects"]:
    check("additional context bytes", x["id"], ident(x["path"]), x["identity"])
check("CMU old locator", "direct bytes", ident(v["input_locator"]["path"]), v["input_locator"]["identity"])
check("CMU old candidate boundary", "SHA256/Git blob", [
    ident(opening["prior_candidate"]["path"])["sha256"], ident(opening["prior_candidate"]["path"])["git_blob"]],
    [opening["prior_candidate"]["sha256"], opening["prior_candidate"]["git_blob"]])
expected_ext = {x["absolute_path"] for x in s["source_records"]}
expected_ext.update(x["absolute_path"] for x in loc["old_identity_anchors"])
expected_ext.update(x["path"] for x in s["own_prior_evidence"])
expected_ext.update(x["path"] for x in context["objects"])
expected_ext.update([v["input_locator"]["path"], opening["prior_candidate"]["path"]])
check("external exact coverage", "36 actual paths", sorted(x["path"] for x in ext), sorted(expected_ext))
current = [x for x in s["source_records"] if x["actual_reading_mode"].startswith("full current reread")]
check("declared source reading totals", "15/3295 and11/2470",
      [len(current), sum(x["identity"]["LF"] for x in current), len(reuse), sum(x["identity"]["LF"] for x in reuse)], [15,3295,11,2470])
body = Path(f["main_path"]).read_text(encoding="utf-8")
tags = re.findall(r"\\tag\{(RCE\d+)(?:[^}]*)\}", body)
check("text labels", "23 literal displays", tags, ["RCE"+str(n) for n in range(1,24)])
request = (P / "complete-independent-review-request.md").read_text(encoding="utf-8")
check("text labels", "ten complete request labels", re.findall(r"(?m)^(\d+)\. ", request), [str(n) for n in range(1,11)])
check("final main identity", "three declarations", [ident(f["main_path"]), pre["main"], f["source_summary"]["main"]],
      [f["main_identity"], f["main_identity"], f["main_identity"]])
check("author recorded differences", "source/prefreeze/freeze", [v["differences"], pre["differences"], f["source_summary"]["differences"]], [0,0,0])
bad = [x for x in checks if not x["equal"]]
result = {"kind": "Root RCE-v1 complete candidate metadata reception", "actor": "/root", "unit": "Ising 3.3.3",
          "verified_utc": datetime.now(timezone.utc).isoformat(),
          "candidate_freeze": {"path": str(P / "candidate-freeze.json"), "identity": ident(P / "candidate-freeze.json")},
          "check_count": len(checks), "differences": len(bad), "groups": dict(Counter(x["group"] for x in checks)),
          "checks": checks, "mathematical_programs": 0, "received_helper_execution_import_source_or_adaptation": 0,
          "whole_unselected_old_ancestor_audit": False, "root_new_proof": False, "root_new_independent_vote": 0, "original_problem": "OPEN"}
out = R / "candidate-verification.json"
with out.open("x", encoding="utf-8") as handle:
    handle.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"verified_utc": result["verified_utc"], "check_count": len(checks), "differences": len(bad), "groups": result["groups"]}, ensure_ascii=False))
print(json.dumps({"output": str(out), "identity": ident(out)}, ensure_ascii=False))
if bad:
    print(json.dumps(bad, ensure_ascii=False))
    raise SystemExit(1)
