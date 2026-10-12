"""Root-only FEP review reception metadata. No received code is run or reused."""
from pathlib import Path
import hashlib
import json
import re
from datetime import datetime, timezone

W = Path("/workspace/scratch/028fc82c1e64")
O = W / "oct11-root-continuation/fep-root-intake"
R = W / "oct11-selected-spin-route/fep-review"
N = W / "oct11-selected-spin-route/fep-review-postfreeze-reading-note"
P = W / "oct11-selected-spin-route/fep-review-preparation"
checks = []
observed = {}

def identity(path):
    p = Path(path)
    raw = p.read_bytes()
    raw.decode("utf-8")
    ans = {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "final_LF": raw.endswith(b"\n"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest(),
    }
    observed[str(p)] = ans
    return ans

def check(label, actual, expected):
    checks.append({"label": label, "actual": actual, "expected": expected, "equal": actual == expected})

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def exact(path, expected, label):
    check(label, identity(path), expected)

def manifest(path, binding_key):
    data = read_json(path)
    rows = data[binding_key]
    check(str(path) + " binding count", len(rows), data["bound_count"])
    check(str(path) + " distinct paths", len({r["path"] for r in rows}), len(rows))
    for row in rows:
        exact(row["path"], row["identity"], "direct immutable member " + row["path"])
    actual_files = sorted(str(p.relative_to(path.parent)) for p in path.parent.rglob("*") if p.is_file())
    check(str(path) + " resident inventory", actual_files, sorted(data["resident_files_including_freeze"]))
    return data

out_path = O / "review-verification.json"
if out_path.exists():
    raise SystemExit("Refusing to replace existing root review verification")
review = manifest(R / "review-freeze.json", "bound_files")
note = manifest(N / "note-freeze.json", "bindings")
check("review freeze SHA256", identity(R / "review-freeze.json")["sha256"],
      "6d23d0192deb4726a4af7ae17f22aa8aee776630635de0bee5319525da85937e")
check("note freeze SHA256", identity(N / "note-freeze.json")["sha256"],
      "211aa53a868724ada764e3764acd3e26b83bfc2d5a107fb3e38124f1a8a72865")
for name in ("main", "target_candidate", "old_independent_preparation"):
    row = review[name]
    exact(row["path"], row["identity"], "review explicit target " + name)
check("review verdict", review["verdict"], "PASS within stated scope")
check("review nonauthor votes", review["new_complete_nonauthor_votes"], 1)
for key in ("mandatory_changes", "mathematical_blockers", "unresolved_objections",
            "reviewer_candidate_repairs", "root_proof_steps_or_prescribed_verdict"):
    check("review disposition " + key, review[key], 0)
check("sole new proof author", review["candidate_proof_author"], "/root/source_response_route")
check("original problem remains open", review["original_problem"], "OPEN")
for key in ("review_verdict_changed", "new_vote", "candidate_repairs"):
    check("postfreeze note scope " + key, note[key], False if key == "review_verdict_changed" else 0)
external = {r["path"]: r["identity"] for r in review["bound_files"] if r["location"] == "external"}
ledger = read_json(R / "object-reading-ledger.json")
check("complete object ledger count", len(ledger["records"]), 78)
check("ledger unique path count", len({r["path"] for r in ledger["records"]}), 78)
check("ledger equals all external identities",
      {r["path"]: r["identity"] for r in ledger["records"]}, external)
reuse = read_json(R / "own-source-reuse.json")
prepared = read_json(P / "source-reading-records.json")
prepared_rows = {r["index"]: r for r in prepared["sources"]}
ledger_by_path = {r["path"]: r for r in ledger["records"]}
check("personal reuse records", len(reuse["records"]), 30)
check("personal reuse distinct indices", len({r["own_preparation_record_index"] for r in reuse["records"]}), 30)
exact(reuse["preparation_freeze"]["path"], reuse["preparation_freeze"]["identity"], "reuse exact own preparation")
relations = []
for row in reuse["records"]:
    old = prepared_rows[row["own_preparation_record_index"]]
    label = row["label"]
    check(label + " offered path", row["candidate_path"], old["path"])
    check(label + " offered identity", row["identity"], old["identity"])
    check(label + " exact personal semantic scope", row["personal_reading_scope"], old["personal_reading_scope"])
    check(label + " exact personal relation", row["personal_exact_relation"], old["personal_exact_relation"])
    check(label + " ledger semantic scope", ledger_by_path[row["candidate_path"]]["actual_reading"],
          row["personal_reading_scope"])
    check(label + " ledger identity", ledger_by_path[row["candidate_path"]]["identity"], row["identity"])
    relations.append({"label": label, "candidate_path": row["candidate_path"],
                      "own_preparation_record_index": row["own_preparation_record_index"],
                      "identity": row["identity"], "semantic_scope_equal": checks[-4]["equal"],
                      "personal_relation_equal": checks[-3]["equal"]})
report_summaries = []
for filename, number in (("direct-object-verification.json", 266),
                         ("source-relation-verification.json", 340),
                         ("final-object-verification.json", 81)):
    data = read_json(R / filename)
    check(filename + " recorded number", data["check_count"], number)
    check(filename + " actual check rows", len(data["checks"]), number)
    check(filename + " all check results", all(r["equal"] is True for r in data["checks"]), True)
    check(filename + " differences", data["differences"], [])
    report_summaries.append({"file": filename, "identity": identity(R / filename),
                             "actor": data["actor"], "checked_utc": data["checked_utc"],
                             "checks": number, "differences": len(data["differences"]),
                             "execution_not_inherited": True})
coverage = (R / "formula-and-request-coverage.md").read_text(encoding="utf-8")
formulas = [int(s) for s in re.findall(r"^\| FEP(\d+) \|", coverage, re.M)]
blocks = [(int(a), int(b), int(c)) for a, b, c in
          re.findall(r"^\| B(\d+) \| (\d+)–(\d+) \|", coverage, re.M)]
requests = [int(s) for s in re.findall(r"^### R(\d+) ", coverage, re.M)]
check("28 formula text rows", formulas, list(range(1, 29)))
check("16 block labels", [x[0] for x in blocks], list(range(1, 17)))
check("337 line inventory", [line for _, start, end in blocks for line in range(start, end + 1)], list(range(1, 338)))
check("10 request text headings", requests, list(range(1, 11)))
check("actual review opening length", identity(R / "opening-contact.md")["LF"], 11)
check("candidate opening is a separate 13 LF object",
      identity(W / "oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate/opening-and-formation.json")["LF"], 13)
check("own preparation opening is another 13 LF object", identity(P / "opening-contact.md")["LF"], 13)
check("original frozen readback preserves its reported 13 LF phrase",
      "opening13 LF" in (R / "final-readback.md").read_text(encoding="utf-8"), True)
for name in ("candidate-verification.json", "preparation-verification.json"):
    identity(O / name)
differences = [r for r in checks if not r["equal"]]
result = {
    "actor": "/root", "checked_utc": datetime.now(timezone.utc).isoformat(),
    "kind": "Direct immutable FEP review and independent postfreeze note reception metadata",
    "review_manifest": {"path": str(R / "review-freeze.json"), "identity": identity(R / "review-freeze.json")},
    "note_manifest": {"path": str(N / "note-freeze.json"), "identity": identity(N / "note-freeze.json")},
    "review_binding_count": 92, "note_binding_count": 6,
    "review_object_reading_records": 78, "own_preparation_reuse_records": 30,
    "personal_relations": relations, "reviewer_report_metadata_only": report_summaries,
    "formula_text_inventory": formulas, "continuous_body_text_inventory": blocks,
    "request_text_inventory": requests, "observed_identities": observed,
    "checks": checks, "check_count": len(checks), "differences": differences,
    "root_nonauthor_votes": 0, "root_proof_or_repair_steps": 0,
    "source_mathematical_body_reading_not_inferred": True,
    "reviewer_execution_or_primary_reading_not_inherited": True,
    "received_helpers_executed_imported_sourced_or_adapted": 0,
    "mathematical_programs": 0, "remote_writes": 0,
    "current_root_outer_output_clips": 1,
    "clip_recovery": "Combined initial prose output was clipped inside coverage; entire LF1-64 and65-111 redisplayed and read separately.",
}
out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"output": str(out_path), "identity": identity(out_path),
                  "checks": len(checks), "differences": differences,
                  "checked_utc": result["checked_utc"]}, ensure_ascii=False))
if differences:
    raise SystemExit(1)

