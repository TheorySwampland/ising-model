"""Root-owned direct byte/JSON acceptance reception; no mathematical execution."""
from pathlib import Path
import argparse
import hashlib
import json
from datetime import datetime, timezone

BASE = Path("/workspace/scratch/028fc82c1e64")
KEYS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
SEEDS = {
    "fep": (
        "oct11-source-response-route/fep-review-author-response/acceptance-freeze.json",
        "c0e5292e6995ff3d6d2318f3aec330988cbdd5040bcf2785a6435b86defc9712",
        "oct11-root-continuation/fep-root-intake/acceptance-verification.json",
    ),
    "cmu": (
        "oct11-main-frontier-audit/cmu-review-author-response/response-freeze.json",
        "23e1c7d79fa9c31850df9c09b22afbf2bec44d60599faafded96758707d433bf",
        "oct11-root-continuation/cmu-root-intake/acceptance-verification.json",
    ),
}
observed = {}
checks = []

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def measure(path):
    path = str(Path(path).resolve())
    if path not in observed:
        b = Path(path).read_bytes()
        b.decode("utf-8")
        observed[path] = {
            "bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"),
            "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest(),
        }
    return observed[path]

def check(label, actual, expected):
    checks.append({"label": label, "equal": actual == expected,
                   "actual": actual, "expected": expected})

def identity(item):
    obj = item.get("identity", item)
    return {k: obj[k] for k in KEYS}

def members(obj):
    for key in ("bound_files", "bound_objects", "bindings"):
        if key in obj:
            return obj[key]
    raise KeyError("No documented direct binding array")

def path_for(item, folder):
    p = Path(item["path"])
    return p if p.is_absolute() else folder / p

def resident(item):
    return item.get("location", item.get("kind", item.get("binding_kind"))) == "resident"

def inspect_package(fp, label):
    obj = read(fp)
    folder = fp.parent
    rows = members(obj)
    check(label + ":bound-count", len(rows), obj["bound_count"])
    current = {}
    for item in rows:
        path = path_for(item, folder)
        expect = identity(item)
        check(label + ":byte:" + str(path), measure(path), expect)
        current[str(path.resolve())] = expect
    named = sorted(str(path_for(r, folder).relative_to(folder))
                   for r in rows if resident(r))
    wanted = sorted(named + [fp.name])
    actual = sorted(str(p.relative_to(folder)) for p in folder.rglob("*") if p.is_file())
    check(label + ":exact-resident-file-set", actual, wanted)
    check(label + ":resident-count", len(named), obj["resident_bound_count"])
    return obj, current

def verify(which):
    rel, digest, out = SEEDS[which]
    fp = BASE / rel
    check("formal-acceptance-freeze-sha256", measure(fp)["sha256"], digest)
    acceptance, current = inspect_package(fp, which + "-acceptance")
    folder = fp.parent
    if which == "fep":
        union = {}
        for pack in acceptance["received_packages"]:
            pf = Path(pack["freeze_path"])
            check("declared-received-freeze:" + pack["label"], measure(pf), pack["freeze_identity"])
            po = read(pf)
            for row in members(po):
                union[str(path_for(row, pf.parent).resolve())] = identity(row)
            union[str(pf.resolve())] = measure(pf)
            if pack["label"] in ("review", "note"):
                paths = [path_for(r, pf.parent) for r in members(po) if resident(r)] + [pf]
                for original in paths:
                    copied = folder / "received" / pack["label"] / original.relative_to(pf.parent)
                    check("unchanged-received-copy:" + str(copied), measure(copied), measure(original))
        external = {str(path_for(r, folder).resolve()): identity(r)
                    for r in members(acceptance) if not resident(r)}
        check("three-received-packages-exact-external-union", external, union)
        scope = read(folder / "author-source-scope.json")
        orig = read(scope["author_scope_object"]["path"])
        check("own-source-record-count", len(scope["records"]), 30)
        check("own-candidate-scope-identity", measure(scope["author_scope_object"]["path"]),
              scope["author_scope_object"]["identity"])
        mapping = {
            "label": "label", "path": "path", "identity": "identity",
            "author_old_scope": "exact_old_actual_read_scope",
            "author_old_stage": "old_stage", "personal_anchor": "personal_anchor",
            "personal_anchor_pointer": "personal_anchor_pointer",
            "author_prior_candidate_additional_ranges": "additional_current_direct_ranges",
            "role_and_credit": "roles", "retained_use": "current_use",
        }
        for now, old in zip(scope["records"], orig["records"], strict=True):
            canonical = json.dumps(old, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
            check("own-source-canonical-record:" + str(now["index"]),
                  hashlib.sha256(canonical).hexdigest(), now["exact_candidate_record_sha256"])
            check("own-source-byte:" + now["label"], measure(now["path"]), now["identity"])
            check("own-source-semantic-fields:" + now["label"],
                  {k: now[k] for k in mapping}, {k: old[v] for k, v in mapping.items()})
            check("own-source-no-transfer-or-new-vote:" + now["label"],
                  [now["reviewer_reading_transferred_to_author"], now["new_source_vote"]], [False, 0])
        names = [("direct-intake-verification.json", 303),
                 ("source-relation-verification.json", 305), ("final-verification.json", 164)]
    else:
        names = [("received-binding-verification.json", 332)]
        decision = read(folder / "author-decision.json")
        check("author-decision-ten-requests", decision["request_groups_accepted"], list(range(1, 11)))
        check("author-decision-original-main", decision["original_main_sha256"],
              "20dc507f687c4f4af6f3132ac1b58de68460a3e35dae6be264364dbc12cef2f3")
    summaries = []
    for filename, number in names:
        data = read(folder / filename)
        rows = data["checks"]
        flags = [r.get("equal", r.get("matched", r.get("match", r.get("ok")))) for r in rows]
        check("author-report-number:" + filename, len(rows), number)
        check("author-report-structural-success:" + filename, all(v is True for v in flags), True)
        summaries.append({"path": str(folder / filename), "identity": measure(folder / filename),
                          "array_count": len(rows),
                          "noncontainer_fields": {k: v for k, v in data.items()
                                                  if not isinstance(v, (dict, list))}})
    result = {
        "actor": "/root", "stage": which + " author-acceptance reception",
        "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "received_freeze": {"path": str(fp), "identity": measure(fp)},
        "source_report_summaries": summaries,
        "check_count": len(checks),
        "difference_count": sum(not x["equal"] for x in checks),
        "checks": checks,
        "observed_objects": [{"path": p, "identity": i} for p, i in sorted(observed.items())],
        "mathematical_programs": 0, "received_helper_execution_import_source_adaptation": 0,
        "new_independent_votes": 0, "original_problem": "OPEN",
        "scope_limit": "Direct immutable byte/JSON relations only; no deeper ancestor execution or transfer of personal source reading.",
    }
    with (BASE / out).open("x", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(json.dumps({"report": str(BASE / out), "identity": measure(BASE / out),
                      "checks": result["check_count"], "differences": result["difference_count"],
                      "observed": len(result["observed_objects"]), "time": result["recorded_utc"]}))
    if result["difference_count"]:
        raise SystemExit(1)

def show(path, field):
    obj = read(path)
    if field:
        for key in field.split("."):
            obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    else:
        obj = {k: ({"length": len(v), "keys": list(v)[:30]} if isinstance(v, dict)
                   else {"length": len(v), "first_keys": list(v[0]) if v and isinstance(v[0], dict) else None}
                   if isinstance(v, list) else v) for k, v in obj.items()}
    print(json.dumps(obj, ensure_ascii=False, indent=2))

parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=("verify", "show"))
parser.add_argument("target")
parser.add_argument("--field")
args = parser.parse_args()
if args.mode == "verify":
    verify(args.target)
else:
    show(Path(args.target), args.field)

