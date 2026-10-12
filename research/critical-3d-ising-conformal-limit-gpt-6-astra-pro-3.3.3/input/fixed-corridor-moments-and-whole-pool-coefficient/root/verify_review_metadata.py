"""Fresh root CMU review reception: bytes, JSON relations and literal text only."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

W = Path("/workspace/scratch/028fc82c1e64")
R = W / "oct11-source-response-route/cmu-review"
O = W / "oct11-root-continuation/cmu-root-intake"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
checks = []
seen = {}
cache = {}

def read_json(path):
    p = str(Path(path))
    if p not in cache:
        cache[p] = json.loads(Path(p).read_text(encoding="utf-8"))
    return cache[p]

def ident(path):
    p = Path(path)
    b = p.read_bytes()
    b.decode("utf-8")
    d = dict(bytes=len(b), LF=b.count(b"\n"), CR=b.count(b"\r"), final_LF=b.endswith(b"\n"),
             sha256=hashlib.sha256(b).hexdigest(),
             git_blob=hashlib.sha1(b"blob " + str(len(b)).encode("ascii") + b"\0" + b).hexdigest())
    seen[str(p)] = d
    return d

def fields(row):
    x = row.get("identity", row)
    return {k: x[k] for k in FIELDS}

def check(label, actual, expected):
    checks.append(dict(label=label, equal=actual == expected, actual=actual, expected=expected))

def verify(path, expected, label):
    check(label, ident(path), fields(expected))

def canonical(value):
    b = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(b).hexdigest()

def pointer(value, locator):
    for part in locator.strip("/").split("/"):
        key = part.replace("~1", "/").replace("~0", "~")
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value

target = O / "review-verification.json"
if target.exists():
    raise SystemExit("Refusing to replace an existing root CMU review verification")
freeze = read_json(R / "review-freeze.json")
check("fixed review freeze SHA256", ident(R / "review-freeze.json")["sha256"],
      "cca7bbe6b03f1b0f924f0fb2642798943381bf845e42b60b1038d95b584619d5")
check("fixed full review SHA256", ident(freeze["review_main"])["sha256"],
      "ec5962c8f04728bdd62c86def02219c51c521018b4bb303136600b65faff6d2c")
rows = freeze["bound_objects"]
check("106 direct review members", len(rows), 106)
check("106 distinct review paths", len({r["path"] for r in rows}), 106)
for row in rows:
    verify(row["path"], row, "immutable review member " + row["path"])
resident = [r for r in rows if r["kind"] == "resident"]
external = [r for r in rows if r["kind"] != "resident"]
check("resident/external counts", [len(resident), len(external)], [32, 74])
actual_files = sorted(str(p.relative_to(R)) for p in R.rglob("*") if p.is_file())
expected_files = sorted([str(Path(r["path"]).relative_to(R)) for r in resident] + ["review-freeze.json"])
check("exact 33 review files", actual_files, expected_files)
check("resident file count", len(actual_files), freeze["resident_files_including_freeze"])
for key in ("required", "optional", "blocking", "unresolved", "reviewer_repairs",
            "new_ancestor_votes", "root_new_proof_or_repair"):
    check("scoped disposition " + key, freeze[key], 0)
check("one complete independent CMU vote", freeze["new_CMU_independent_votes"], 1)
check("review scope", freeze["verdict"], "PASS within stated scope")
check("sole CMU author", freeze["new_proof_author"], "/root/main_frontier_audit")
check("original problem", freeze["original_problem"], "OPEN")
coverage = read_json(R / "formula-prose-request-coverage.json")
scope = read_json(R / "source-and-object-coverage.json")
relations = read_json(R / "source-relation-verification.json")
final = read_json(R / "final-verification.json")
verify(coverage["main_path"], coverage["main_identity"], "literal coverage main")
main_lines = Path(coverage["main_path"]).read_text(encoding="utf-8").splitlines()
check("27 literal tags", [r["tag"] for r in coverage["formulas"]],
      ["CMU" + str(i) for i in range(1, 28)])
for row in coverage["formulas"]:
    a, b = row["display_lines"]
    check("literal display " + row["tag"], "\n".join(main_lines[a-1:b]), row["exact_display_text"])
covered_lines = [i for g in coverage["continuous_main_groups"] for i in range(g["lines"][0], g["lines"][1] + 1)]
check("all 280 main lines once", covered_lines, list(range(1, 281)))
check("30 main groups", len(coverage["continuous_main_groups"]), 30)
check("10 original requests", [r["number"] for r in coverage["requests"]], list(range(1, 11)))
request_path = Path(freeze["reviewed_author_main"]).parent / "complete-independent-review-request.md"
check("complete original request text", request_path.read_text(encoding="utf-8"),
      coverage["complete_original_request_text"])
old_scope = read_json(scope["own_preparation_scope"]["path"])
verify(scope["own_preparation_scope"]["path"], scope["own_preparation_scope"], "exact own prepared scope")
verify(scope["own_preparation_freeze"]["path"], scope["own_preparation_freeze"], "exact own preparation freeze")
old_fields = {"path": "original_path", "identity": "identity",
              "personal_complete_scope": "complete_personal_scope",
              "prior_stage_category": "current_category", "retained_contract": "retained_contract",
              "exact_role_boundary": "exact_role_boundary", "personal_anchor": "personal_anchor",
              "other_actor_reading_inherited": "other_actor_reading_inherited"}
base_projection = {r["id"]: r for r in relations["30_personal_source_projections"]}
check("30 personal scopes", len(scope["source_records"]), 30)
for row in scope["source_records"]:
    old = pointer(old_scope, row["own_preparation_record_pointer"])
    check("canonical own source record " + row["id"], canonical(old), row["own_preparation_complete_record_sha256"])
    check("exact own semantic fields " + row["id"], {k: row[k] for k in old_fields},
          {k: old[v] for k, v in old_fields.items()})
    check("review coverage preserves base projection " + row["id"],
          {k: row[k] for k in base_projection[row["id"]]}, base_projection[row["id"]])
    check("current ranges within exact source " + row["id"],
          all(1 <= a <= b <= row["identity"]["LF"] for a, b in row["current_review_complete_displayed_ranges"]), True)
author_objects = scope["author_objects"]
check("67 complete author object scopes", len(author_objects), 67)
check("67 distinct author object paths", len({r["path"] for r in author_objects}), 67)
external_map = {r["path"]: fields(r) for r in external}
expected_external = {r["path"]: r["identity"] for r in author_objects}
expected_external.update({r["path"]: fields(r) for r in final["checked_external_objects"]})
check("exact author-plus-preparation external union", external_map, expected_external)
copied_names = []
for row in author_objects:
    check("author object bound identity " + str(row["index"]), external_map[row["path"]], row["identity"])
    if row["copy_path"] is not None:
        verify(row["copy_path"], row["identity"], "exact received author copy " + str(row["index"]))
        copied_names.append(Path(row["copy_path"]).name)
check("17 exact author copies", len(copied_names), 17)
author_dir = Path(freeze["reviewed_author_main"]).parent
check("author and received exact file names",
      sorted(str(p.relative_to(author_dir)) for p in author_dir.rglob("*") if p.is_file()),
      sorted(str(p.relative_to(R / "received")) for p in (R / "received").rglob("*") if p.is_file()))
authorities = {r["path"]: r for r in relations["7_authority_headers_and_identities"]}
for path, row in authorities.items():
    data = read_json(path)
    verify(path, row["identity"], "direct authority " + path)
    check("authority offered header " + path, {k: data[k] for k in row["header"]}, row["header"])
    check("authority declared member count " + path, len(data[row["member_key"]]), row["declared_member_count"])
for i, row in enumerate(relations["39_source_and_context_direct_relations"] + relations["4_old_evidence_direct_members"]):
    data = read_json(row["authority"])
    key = authorities[row["authority"]]["member_key"]
    selected = data[key][row["direct_member"]["index_base_one"] - 1]
    check("exact selected direct member " + str(i), selected, row["direct_member"]["member"])
    path = Path(selected["path"])
    if not path.is_absolute():
        path = Path(row["authority"]).parent / path
    check("selected direct member path " + str(i), str(path), row["path"])
    check("selected direct member identity " + str(i), fields(selected), row["identity"])
evidence = read_json(R / "author-reading-evidence-projection.json")
check("23 bounded author evidence projections", len(evidence["records"]), 23)
for i, row in enumerate(evidence["records"]):
    original = pointer(read_json(row["evidence_path"]), row["pointer"])
    check("exact bounded author evidence record " + str(i), original, row["whole_selected_record"])
check("reviewer source report actual check count", len(relations["checks"]), 300)
check("reviewer source report all matched", all(c["matched"] for c in relations["checks"]), True)
check("reviewer source report differences", relations["differences"], [])
check("reviewer final categories total", sum(final["group_counts"].values()), 308)
check("reviewer final reported count", final["check_count"], 308)
check("reviewer final differences", final["differences"], [])
for name in ("candidate-verification.json", "preparation-verification.json"):
    ident(O / name)
differences = [c for c in checks if not c["equal"]]
result = dict(
    actor="/root", checked_utc=datetime.now(timezone.utc).isoformat(),
    kind="Fresh direct CMU complete-review reception metadata; no proof computation",
    review_freeze_identity=ident(R / "review-freeze.json"),
    review_main_identity=ident(freeze["review_main"]),
    exact_review_binding_count=106, exact_review_file_count=33,
    complete_source_records=30, complete_author_objects=67, literal_displays=27,
    body_groups=30, original_requests=10, direct_authorities=7, selected_direct_relations=43,
    bounded_author_evidence_records_checked=23,
    observed_identities=seen, checks=checks, check_count=len(checks), differences=differences,
    root_new_proof_or_repair=0, root_new_independent_votes=0,
    source_primary_or_other_actor_reading_not_inherited=True,
    old_full_binding_collections_rerun=False, received_helpers_executed_imported_sourced_or_adapted=0,
    mathematical_programs=0, current_root_reception_display_clips=0, remote_writes=0)
target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(dict(output=str(target), identity=ident(target), checks=len(checks),
                     differences=differences, checked_utc=result["checked_utc"]), ensure_ascii=False))
if differences:
    raise SystemExit(1)

