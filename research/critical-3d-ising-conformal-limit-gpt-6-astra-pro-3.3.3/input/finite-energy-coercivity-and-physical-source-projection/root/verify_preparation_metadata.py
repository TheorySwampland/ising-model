"""Root-authored FEP preparation identity and provenance checks only."""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import hashlib
import json

W = Path("/workspace/scratch/028fc82c1e64")
P = W / "oct11-selected-spin-route/fep-review-preparation"
R = W / "oct11-root-continuation/fep-root-intake"
OLD = W / "oct11-source-response-route/original-positive-response-route/source-completion-after-lqp/old-source-locators.json"
CAND = W / "oct11-source-response-route/original-positive-response-route/finite-energy-projection-candidate/candidate-freeze.json"
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
checks = []


def readj(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def ident_bytes(b):
    return {
        "bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
        "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest(),
    }


def ident(path):
    return ident_bytes(Path(path).read_bytes())


def check(group, label, actual, expected):
    checks.append({"group": group, "label": label, "actual": actual,
                   "expected": expected, "matched": actual == expected})


def provided(row):
    src = row.get("identity", row)
    result = {k: src[k] for k in KEYS if k in src}
    for lower, upper in (("lf", "LF"), ("cr", "CR")):
        if lower in src:
            result[upper] = src[lower]
    return result


def path_at(base, path):
    p = Path(path)
    return str(p if p.is_absolute() else Path(base) / p)


def members(path):
    obj = readj(path)
    rows = obj.get("bound_objects", obj.get("bound_files", obj.get("bound", [])))
    return {path_at(Path(path).parent, x["path"]): provided(x) for x in rows}


def member_check(group, label, manifest, path, expected):
    actual = members(manifest).get(str(path))
    check(group, label, actual,
          {k: expected[k] for k in actual} if actual is not None else expected)


f = readj(P / "preparation-freeze.json")
s = readj(P / "source-reading-records.json")
spec = readj(P / "source-reading-specification.json")
p = readj(P / "personal-evidence-verification.json")
loc = readj(OLD)
fin = readj(P / "final-object-verification.json")
check("pins", "preparation SHA256", ident(P / "preparation-freeze.json")["sha256"],
      "c01991b704b3dcea3c247c360b74e014576337d1003e92378fe1b957de94f70a")
check("pins", "preparation blob", ident(P / "preparation-freeze.json")["git_blob"],
      "6f17e7441eba47748064ea72c8c8f433037d1267")
check("pins", "original locator", ident(OLD)["sha256"],
      "b66f86e7b29f4dc32b2122f6a4307797aa0992fabfdfd781cec07e156019c35c")
check("pins", "candidate remains unchanged", ident(CAND)["sha256"],
      "5a265fbc88ceeb5200ae3d7eff412c4a8dc1ea898d0d7f1e73bffd6ab298ff81")
check("locator copy", "complete bytes", (P / "old-source-locators.json").read_bytes() == OLD.read_bytes(), True)
bound = {path_at(P, x["path"]): x for x in f["bound_objects"]}
for path, row in bound.items():
    check("direct preparation bytes", path, ident(path), provided(row))
resident = sorted(str(x.relative_to(P)) for x in P.rglob("*") if x.is_file())
check("file set", "complete 20 files", resident, sorted(f["resident_files"]))
check("file set", "counts", [len(bound), len(resident),
      sum(x["binding_kind"] == "external" for x in bound.values())], [102, 20, 83])
check("role", "preparer", f["actor"], "/root/selected_spin_route")
check("role", "candidate contact/verdict/votes",
      [f["candidate_contact"], f["candidate_verdict"], f["new_votes"]], [False, None, 0])
check("source set", "30 core, six extra", [len(s["sources"]), len(s["additional_old_sources"])], [30, 6])
check("source set", "23 own relations, 12 evidence, ten authorities",
      [len(p["personal_source_relations"]), len(p["personal_reading_evidence"]),
       len(p["authorities"])], [23, 12, 10])
for i, row in enumerate(s["sources"]):
    check("source locator exact row", row["label"], row["locator_fields"], loc["objects"][i])
    check("source specification exact row", row["label"], row["personal_reading_scope"], spec["sources"][i])
    check("source identity", row["label"], ident(row["path"]), row["identity"])
    check("personal full scope/no inheritance", row["label"],
          [row["personal_reading_scope"]["complete_personal_body_reading"],
           row["source_author_reading_not_inherited"]], [True, True])
for row in p["authorities"]:
    check("old authority identity", row["label"], ident(row["path"]), row["identity"])
    old = readj(row["path"])
    owners = [old[k] for k in ("actor", "preparer", "reviewer", "proof_author",
              "author", "accepting_coauthor", "reader") if k in old]
    check("old authority same reader", row["label"], "/root/selected_spin_route" in owners, True)
for row in p["personal_source_relations"]:
    member_check("personal old member", row["label"], row["personal_manifest"],
                 row["personal_path"], row["identity"])
    check("personal counterpart bytes", row["label"],
          [ident(row["personal_path"]), ident(row["offered_path"])],
          [row["identity"], row["identity"]])
    check("personal relation exact row", row["label"],
          s["sources"][row["index"]]["personal_exact_relation"], row)
for group in ("personal_reading_evidence", "peer_fixed_frame_members"):
    for row in p[group]:
        member_check(group, row["path"], row["manifest"], row["path"], row["identity"])
        check(group + " bytes", row["path"], ident(row["path"]), row["identity"])
for row in s["additional_old_sources"]:
    member_check("additional old member", row["label"], row["old_freeze"],
                 row["path"], row["identity"])
    check("additional identity", row["label"], ident(row["path"]), row["identity"])
    check("additional semantic specification", row["label"],
          row["personal_scope"] in spec["additional_old_source_pairs"], True)

frame_rows = p["peer_fixed_frame_members"]
frames = [readj(x["path"]) for x in frame_rows]
commit, root, research, unit = frames
peer = "critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8"
check("fixed peer chain", "actual fixed commit", commit["sha"],
      "241a5006ad5373d692c0702909e8e7b290e57b0d")
check("fixed peer chain", "commit to root", commit["tree"]["sha"], root["sha"])
check("fixed peer chain", "root to research",
      next(x["sha"] for x in root["tree"] if x["path"] == "research"), research["sha"])
check("fixed peer chain", "research to peer",
      next(x["sha"] for x in research["tree"] if x["path"] == peer), unit["sha"])
check("fixed peer chain", "tree responses complete",
      [x["truncated"] for x in frames[1:]], [False, False, False])
for row in p["peer_exact_leaf_relations"]:
    leaf = row["exact_actual_leaf"]
    found = next(x for x in unit["tree"] if x["path"] == leaf["path"])
    check("six peer leaves", row["label"], found, leaf)
    source = next(x for x in s["sources"] if x["label"] == row["label"])
    check("peer leaf source identity", row["label"],
          [found["sha"], found["size"]], [source["identity"]["git_blob"], source["identity"]["bytes"]])
for row in p["historical_formations"]:
    source = next(x for x in s["sources"] if x["label"] == row["label"])
    prefix = b"".join(Path(source["path"]).read_bytes().splitlines(keepends=True)
                      [:row["historical_prefix_identity"]["LF"]])
    check("historical prefix", row["label"], ident_bytes(prefix), row["historical_prefix_identity"])

wrap = readj(P / "lts-acceptance-fixed-get.json")
sc = wrap["structuredContent"]
lts = next(x for x in s["sources"] if x["label"] == "lts-author-acceptance")
check("LTS fixed GET", "complete decoded bytes",
      ident_bytes(sc["content"].encode("utf-8")), lts["identity"])
check("LTS fixed GET", "returned blob and immutable ref",
      [sc["sha"], "33f1a21128df788b4565e30ffba1ba7dfd3957b1" in sc["display_url"],
       wrap.get("isError", False)], [lts["identity"]["git_blob"], True, False])

extra_scope = readj(s["personal_evidence_paths"][-1])
for row in s["additional_old_sources"]:
    found = [x for x in extra_scope["current"] + extra_scope["reused_and_evidence"]
             if x["identity"]["sha256"] == row["identity"]["sha256"]]
    check("prior supplemental reading record", row["label"],
          len(found) == 1 and found[0]["identity"] == row["identity"], True)
    if found:
        reading = found[0].get("read", found[0].get("previous_read_scope", ""))
        check("prior supplemental complete wording", row["label"], reading.startswith("Complete"), True)
check("source owner", "old supplemental reader", extra_scope["actor"], "/root/selected_spin_route")
check("final old audit", "same 83 direct paths", sorted(x["path"] for x in fin["checks"]),
      sorted(path for path, x in bound.items() if x["binding_kind"] == "external"))
check("preparer reports", "reported zero differences",
      [p["mismatches"], fin["identity_mismatches"]], [0, 0])

report = {
    "kind": "Root reception of FEP independent old-source preparation",
    "actor": "/root", "unit": "Ising 3.3.3",
    "verified_utc": datetime.now(timezone.utc).isoformat(),
    "preparation_freeze": {"path": str(P / "preparation-freeze.json"),
                           "identity": ident(P / "preparation-freeze.json")},
    "check_count": len(checks), "differences": sum(not x["matched"] for x in checks),
    "groups": dict(Counter(x["group"] for x in checks)), "checks": checks,
    "old_metadata_missing_final_LF_policy": "Compare only fields actually provided in each old member; no fabricated final-LF field.",
    "whole_old_transitive_sets_rechecked": False, "mathematical_programs": 0,
    "received_helper_execution_import_source": 0, "root_new_proof": False,
    "root_new_independent_vote": 0, "original_problem": "OPEN",
}
dest = R / "preparation-verification.json"
assert not dest.exists(), "Refuse to replace a previous root record."
dest.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({k: report[k] for k in ("verified_utc", "check_count", "differences", "groups")}))
print(json.dumps({"output": str(dest), "identity": ident(dest)}))
if report["differences"]:
    raise SystemExit(1)

