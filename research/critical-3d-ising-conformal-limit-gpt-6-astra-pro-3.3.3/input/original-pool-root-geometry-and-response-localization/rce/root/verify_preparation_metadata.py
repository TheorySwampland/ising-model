#!/usr/bin/env python3
"""Root metadata reception of the separately frozen RCE old-source preparation.
Received programs are inert bytes. This checks current files and declared direct
relations, not mathematical proofs or unselected ancestor sets.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path("/workspace/scratch/028fc82c1e64")
PREP = ROOT / "oct11-selected-spin-route/rce-review-preparation"
OUT = ROOT / "oct11-root-continuation/rce-root-intake/preparation-verification.json"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
checks, observed = [], {}

def identity(path):
    path = Path(path).resolve()
    raw = path.read_bytes()
    raw.decode("utf-8")
    result = dict(bytes=len(raw), LF=raw.count(b"\n"), CR=raw.count(b"\r"),
                  final_LF=raw.endswith(b"\n"), sha256=hashlib.sha256(raw).hexdigest(),
                  git_blob=hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest())
    observed[str(path)] = result
    return result

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def check(label, actual, expected):
    row = dict(check=label, equal=actual == expected)
    if not row["equal"]:
        row.update(actual=actual, expected=expected)
    checks.append(row)

freeze = read(PREP / "preparation-freeze.json")
check("formal preparation freeze SHA-256", identity(PREP / "preparation-freeze.json")["sha256"],
      "9c9628afc7f17296ee2d1c242cb96457f29418112249fa5cfd786ecc13b38e59")
bindings = freeze["bound_files"]
check("binding count", len(bindings), 70)
check("unique binding paths", len({row["path"] for row in bindings}), 70)
for row in bindings:
    check("frozen current object " + row["path"], identity(row["path"]), row["identity"])
check("resident/external counts",
      [sum(row["location"] == kind for row in bindings) for kind in ("resident", "external")], [12, 58])
check("exact thirteen-file set", sorted(str(p.relative_to(PREP)) for p in PREP.rglob("*") if p.is_file()),
      sorted(freeze["resident_files_including_freeze"]))
check("source preparation status",
      [freeze["candidate_body_request_freeze_formation_contact"], freeze["candidate_verdict"],
       freeze["fresh_complete_core_reads"], freeze["exact_personal_complete_reading_reuses"],
       freeze["new_proofs"], freeze["new_review_votes"], freeze["original_problem"]],
      [False, None, 12, 14, 0, 0, "OPEN"])
locator = read(PREP / "old-source-locators.json")
direct = read(PREP / "locator-verification.json")
personal = read(PREP / "personal-evidence-verification.json")
check("old locator identity", identity(PREP / "old-source-locators.json")["sha256"],
      "c756f5812baf6ef7e7778a6ac7cab92932f33ebf3be34df76c97b5a086b26920")
offered = {row["id"]: row for row in locator["source_objects"]}
check("all twenty-six direct source names", sorted(row["id"] for row in direct["source_objects"]), sorted(offered))
for row in direct["source_objects"]:
    old = offered[row["id"]]
    check("exact offered source relation " + row["id"],
          [row["path"], row["identity"], row["locator"], row["old_identity_authority"], row["reading_requirement"]],
          [old["absolute_path"], {key: old[key] for key in FIELDS}, old["locator"],
           old["old_identity_authority"], old["reading_requirement"]])
    check("recorded selected member identity " + row["id"],
          len(row["matching_member"]) > 0 and all(x["identity"] == row["identity"] for x in row["matching_member"]), True)
for row in direct["anchor_headers"]:
    actual = read(row["path"])
    check("exact selected anchor header " + row["id"],
          {key: actual[key] for key in row["header"]}, row["header"])
for row in direct["personal_evidence"]:
    check("personal evidence current identity " + Path(row["path"]).name, identity(row["path"]), row["identity"])
for row in direct["personal_reuse_relations"]:
    check("same-person old source current bytes " + row["id"], identity(row["old_path"]), row["identity"])
for row in personal["evidence_members"]:
    check("personal evidence member current bytes " + Path(row["path"]).name, identity(row["path"]), row["identity"])
    check("personal evidence recorded member relation " + Path(row["path"]).name,
          row["equal"] and all(x["identity"] == row["identity"] for x in row["matching_member"]), True)
for row in personal["source_reuse"]:
    check("own old source offered bytes " + row["id"], identity(row["offered_path"]), row["identity"])
    for member in row["matching_own_member"]:
        check("own acceptance source bytes " + row["id"], identity(member["path"]), row["identity"])
for name, report, count in [("direct", direct, 84), ("personal", personal, 22)]:
    check(name + " separately reported check status",
          [report["check_count"], len(report["checks"]), report["differences"],
           all(row["equal"] is True for row in report["checks"])], [count, count, [], True])
result = dict(actor="/root", unit="Ising 3.3.3", verified_utc=datetime.now(timezone.utc).isoformat(),
              kind="Direct immutable RCE preparation reception; scope is stated in the root reception note",
              check_count=len(checks), differences=[row for row in checks if not row["equal"]],
              checks=checks, observed_identities=observed,
              received_helper_execution_import_source_adaptation=0, mathematical_programs=0,
              fresh_GET=0, remote_writes=0, new_proofs=0, new_review_votes=0,
              full_preparer_reading_inherited=False, full_ancestor_audits_replayed=False)
with OUT.open("x", encoding="utf-8", newline="\n") as stream:
    json.dump(result, stream, ensure_ascii=False, indent=2)
    stream.write("\n")
print(json.dumps(dict(check_count=len(checks), differences=len(result["differences"]),
                      verified_utc=result["verified_utc"], identity=identity(OUT))))
if result["differences"]:
    raise SystemExit(1)
