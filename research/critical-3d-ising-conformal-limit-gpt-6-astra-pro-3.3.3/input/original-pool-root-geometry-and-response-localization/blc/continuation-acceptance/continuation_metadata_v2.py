"""Own BLC continuation metadata v2; source-path repair, no mathematics or received code."""
import datetime
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def ident(data):
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


def get_json(path):
    return json.loads(Path(path).read_bytes().decode("utf-8"))


def put_new(relative, data):
    target = HERE / relative
    assert target.resolve().is_relative_to(HERE)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as stream:
        stream.write(data)


def put_json(relative, doc):
    put_new(relative, (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def list_files(directory):
    directory = Path(directory)
    return sorted(str(p.relative_to(directory)) for p in directory.rglob("*") if p.is_file())


def prepare():
    spec = get_json(HERE / "receive-specification-v2.json")
    assert not (HERE / "direct-verification-v2.json").exists()
    expected = {}
    def add(path, identity, authority):
        pure = {k: identity[k] for k in FIELDS}
        if path in expected:
            assert expected[path]["expected_identity"] == pure, path
            expected[path]["authorities"].append(authority)
        else:
            expected[path] = {"path": path, "expected_identity": pure, "authorities": [authority]}
    for item in spec["refs"]:
        add(item["path"], item["expected_identity"], "receive-specification:" + item["id"])
    file_sets = []
    for key in ("candidate_package", "review_package"):
        packet = spec[key]
        directory = Path(packet["directory"])
        anchor = next(r for r in spec["refs"] if r["id"] == packet["freeze_id"])
        freeze = get_json(anchor["path"])
        names = []
        for row in freeze[packet["binding_key"]]:
            path = Path(row[packet["path_key"]])
            if path.is_relative_to(directory):
                identity = row if packet["identity_style"] == "flat" else row["identity"]
                add(str(path), identity, packet["freeze_id"] + ":resident")
                names.append(str(path.relative_to(directory)))
        names.append(str(Path(anchor["path"]).relative_to(directory)))
        file_sets.append({"packet": key, "expected": sorted(names), "actual": list_files(directory),
                          "declared_count": packet["resident_expected_count"]})
    objects = []
    checks = []
    for path, item in sorted(expected.items()):
        current = ident(Path(path).read_bytes())
        equal = current == item["expected_identity"]
        objects.append({**item, "identity": current, "equal": equal})
        checks.append({"label": "direct object: " + path, "equal": equal})
    for row in file_sets:
        checks.append({"label": "exact resident set: " + row["packet"],
                       "equal": row["actual"] == row["expected"] and len(row["actual"]) == row["declared_count"]})
    incomplete_before = list_files(spec["incomplete_author_directory"])
    checks.append({"label": "incomplete author inventory before snapshots",
                   "equal": incomplete_before == spec["incomplete_expected_members"]})
    snapshots = []
    for item in spec["snapshot_sources"]:
        raw = Path(item["source"]).read_bytes()
        target = HERE / item["destination"]
        retained = target.exists()
        if not retained:
            put_new(item["destination"], raw)
        copied = target.read_bytes()
        after = Path(item["source"]).read_bytes()
        equal = raw == copied == after
        if retained:
            prior = get_json(HERE / "direct-verification.json")
            old = next(s for s in prior["snapshots"] if s["id"] == item["id"])
            equal = equal and ident(copied) == old["identity"]
        if "expected_identity" in item:
            equal = equal and ident(copied) == item["expected_identity"]
        snapshots.append({**item, "identity": ident(copied),
                          "same_source_and_copy_at_current_check": equal,
                          "retained_original_snapshot_without_rewriting": retained})
        checks.append({"label": "exact snapshot and immediate source recheck: " + item["id"], "equal": equal})
    incomplete_after = list_files(spec["incomplete_author_directory"])
    checks.append({"label": "incomplete author inventory after snapshots",
                   "equal": incomplete_after == spec["incomplete_expected_members"]})
    old_summary = get_json(HERE / "snapshots/incomplete-author-response/reception-verification.json")
    doc = {"kind": "New-actor BLC continuation direct byte verification and immutable capture",
           "actor": spec["actor"], "checked_utc": utc(), "recovery": spec["recovery"],
           "objects": objects, "file_sets": file_sets,
           "snapshots": snapshots, "incomplete_inventory_before": incomplete_before,
           "incomplete_inventory_after": incomplete_after,
           "original_author_partial_verification_header": {k: old_summary[k] for k in
               ("kind", "actor", "checked_utc", "additional_review_votes", "check_count", "differences", "scope")},
           "checks": checks, "check_count": len(checks),
           "differences": [c for c in checks if not c["equal"]],
           "scope": spec["scope"], "original_problem": "OPEN"}
    doc["difference_count"] = len(doc["differences"])
    put_json("direct-verification-v2.json", doc)
    print(json.dumps({"checked_utc": doc["checked_utc"], "direct_objects": len(objects),
                      "snapshots": len(snapshots), "checks": len(checks),
                      "differences": doc["differences"],
                      "report_identity": ident((HERE / "direct-verification-v2.json").read_bytes())}))
    if doc["differences"]:
        raise SystemExit(1)


def seal():
    report = get_json(HERE / "direct-verification-v2.json")
    assert report["difference_count"] == 0 and not report["differences"]
    for name in ("continuation-acceptance.md", "source-reading-and-scope.md",
                 "execution-and-readback.md", "opening-and-role.md"):
        assert (HERE / name).is_file(), name
    assert not (HERE / "continuation-freeze.json").exists()
    bound = []
    for row in report["objects"]:
        current = ident(Path(row["path"]).read_bytes())
        assert current == row["identity"] == row["expected_identity"], row["path"]
        bound.append({"path": row["path"], "identity": current, "residency": "external"})
    names = list_files(HERE)
    for name in names:
        path = HERE / name
        bound.append({"path": str(path), "identity": ident(path.read_bytes()), "residency": "resident"})
    doc = {"kind": "BLC continuation/integrator acceptance; not an original-author response",
           "actor": "/root/blc_adoption_recovery", "unit": "Ising 3.3.3", "frozen_utc": utc(),
           "disposition": "Accept unchanged BLC-v1 within the recorded scope for unit continuation and publication",
           "new_proof_author": "/root/main_frontier_audit",
           "existing_nonauthor_reviewer": "/root/selected_spin_route",
           "existing_independent_review_votes": 1, "additional_independent_review_votes": 0,
           "new_actor_proof_repairs": 0, "original_author_final_response_delivered": False,
           "old_backend_completely_stopped": "UNKNOWN", "original_problem": "OPEN",
           "bound_count": len(bound), "resident_bound_count": len(names),
           "external_bound_count": len(report["objects"]),
           "resident_files_including_freeze": sorted(names + ["continuation-freeze.json"]),
           "resident_file_count_including_freeze": len(names) + 1,
           "bound_objects": bound, "freeze_excludes_itself": True,
           "scope": "Whole candidate/review/coverage and seven necessary old mains read by this new actor; no inherited reading or vote. Incomplete originals retained as exact capture-time snapshots; their future state is not assumed."}
    put_json("continuation-freeze.json", doc)
    print(json.dumps({"frozen_utc": doc["frozen_utc"], "bound_count": len(bound),
                      "resident_count": len(names) + 1, "external_count": len(report["objects"]),
                      "identity": ident((HERE / "continuation-freeze.json").read_bytes())}))


def check():
    freeze = get_json(HERE / "continuation-freeze.json")
    differences = [r["path"] for r in freeze["bound_objects"]
                   if ident(Path(r["path"]).read_bytes()) != r["identity"]]
    if list_files(HERE) != freeze["resident_files_including_freeze"]:
        differences.append("resident fileset")
    print(json.dumps({"checked_utc": utc(), "bound_count": freeze["bound_count"],
                      "resident_count": len(freeze["resident_files_including_freeze"]),
                      "differences": differences}))
    if differences:
        raise SystemExit(1)


if __name__ == "__main__":
    mode = sys.argv[1]
    {"prepare": prepare, "seal": seal, "check": check}[mode]()
