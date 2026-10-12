from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "oct11-root-continuation/pgr-root-intake"
ACCEPT = BASE / "oct11-selected-spin-route/pgr-review-author-acceptance"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
checks = []

def read(path):
    return json.loads(Path(path).read_text())

def identity(path):
    data = Path(path).read_bytes()
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def check(label, actual, expected):
    checks.append({"label": label, "actual": actual, "expected": expected, "equal": actual == expected})

def check_identity(label, path, rec):
    check(label, identity(path), {k: rec[k] for k in FIELDS})

freeze = read(ACCEPT / "acceptance-freeze.json")
check("acceptance freeze SHA256", identity(ACCEPT / "acceptance-freeze.json")["sha256"],
      "c2993663448657a0338222c30a784bfe07ec9828256440a54d3478b4ce03758e")
check("bound count", len(freeze["bound_objects"]), 33)
expected_residents = {str(ACCEPT / "acceptance-freeze.json")}
for n, row in enumerate(freeze["bound_objects"]):
    path = Path(row["path"])
    if not path.is_absolute():
        path = ACCEPT / path
    check_identity("acceptance binding " + str(n), path, row)
    if path.is_relative_to(ACCEPT):
        expected_residents.add(str(path))
actual_residents = {str(p) for p in ACCEPT.rglob("*") if p.is_file()}
check("exact acceptance resident set", sorted(actual_residents), sorted(expected_residents))
check("acceptance resident count", len(actual_residents), 9)
audit = read(ACCEPT / "metadata/author-verification.json")
for n, row in enumerate(audit["guarded_objects"]):
    check_identity("actual unchanged prior guarded object " + str(n), row["path"], row["identity"])
check("guarded file count", len(audit["guarded_objects"]), 134)
check("author audit declared checks", audit["summary"]["checks"], 1261)
check("author audit preserved equality declarations", all(row["equal"] for row in audit["checks"]), True)
pins = {
 "oct11-selected-spin-route/next-actual-contact-growth-comparison/pgr-freeze.json": "97817cd16de3edf165f212c67aae173dd346caf89830a2cb7b10440abba51107",
 "oct11-main-frontier-audit/pgr-review/review-freeze.json": "3c33cbcd6fcaeff3c27ce2f90e5fdcd24451209feca5ae3ee77963026fdb5bfc",
 "oct11-main-frontier-audit/pgr-review-preparation/preparation-freeze.json": "2185f3b30a89c902cfa1bbece8ea94741ee7186214110799d38903135621e167",
 "oct11-root-continuation/pgr-root-intake/review-verification.json": "70c9a3e5172a3950ba2e8e632d807cdcc020d9b6af8812c4b4f4631ce592dd8d",
}
for name, digest in pins.items():
    check("exact previous accepted object " + name, identity(BASE / name)["sha256"], digest)
check("one existing review", freeze["existing_PGR_nonauthor_votes"], 1)
check("zero acceptance votes", freeze["new_independent_votes"], 0)
check("no candidate modification", freeze["candidate_modified"], False)
result = {"actor": "/root", "verified_utc": datetime.now(timezone.utc).isoformat(),
          "kind": "Root separate PGR author-acceptance metadata reception",
          "checks_count": len(checks), "differences": [r for r in checks if not r["equal"]],
          "checks": checks, "mathematical_programs": 0, "received_helper_execution_import_source": 0,
          "new_independent_votes": 0,
          "scope": "33 acceptance bindings and exact9-file set; all134 previously guarded raw objects; exact prior root review verification and candidate/review/preparation pins. Author1261 relation declarations are preserved, not presented as1261 new root relation executions."}
(OUT / "acceptance-verification.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"checks": len(checks), "differences": len(result["differences"]),
                  "result": identity(OUT / "acceptance-verification.json")}, ensure_ascii=False))
if result["differences"]:
    raise SystemExit(1)
