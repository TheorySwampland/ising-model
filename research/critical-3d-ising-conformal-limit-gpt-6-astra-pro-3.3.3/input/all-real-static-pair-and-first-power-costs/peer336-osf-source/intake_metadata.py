"""Self-written bounded file/JSON/hash/literal metadata, never mathematical code."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
KEYS = ("bytes", "LF", "CR", "sha256", "git_blob")
NOW = lambda: datetime.now(timezone.utc).isoformat()

def identity(path):
    path = Path(path).resolve()
    data = path.read_bytes()
    return {
        "path": str(path),
        "bytes": len(data),
        "LF": data.count(b"\n"),
        "CR": data.count(b"\r"),
        "final_LF": data.endswith(b"\n"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
    }

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def write_new(name, value):
    dest = HERE / name
    if dest.exists():
        raise RuntimeError("Refusing to overwrite " + str(dest))
    # One complete JSON array element per line keeps finite custody records legible.
    lines = ["{"]
    items = list(value.items())
    for index, (key, val) in enumerate(items):
        comma = "," if index < len(items) - 1 else ""
        if isinstance(val, list):
            lines.append("  " + json.dumps(key) + ": [")
            for j, row in enumerate(val):
                lines.append("    " + json.dumps(row, ensure_ascii=False) + ("," if j + 1 < len(val) else ""))
            lines.append("  ]" + comma)
        else:
            lines.append("  " + json.dumps(key) + ": " + json.dumps(val, ensure_ascii=False) + comma)
    lines.append("}")
    dest.write_text("\n".join(lines) + "\n", encoding="utf-8")

def walk(value, pointer=""):
    if isinstance(value, dict):
        if all(k in value for k in ("path",) + KEYS):
            yield pointer or "/", value
        for key, val in value.items():
            yield from walk(val, pointer + "/" + key.replace("~", "~0").replace("/", "~1"))
    elif isinstance(value, list):
        for i, val in enumerate(value):
            yield from walk(val, pointer + "/" + str(i))

def compare(expected, actual):
    bad = [k for k in KEYS if expected[k] != actual[k]]
    if bad:
        raise AssertionError({"expected": expected.get("path"), "actual": actual["path"], "different_fields": bad})

def receive():
    acq = read_json(HERE / "remote-source-acquisition.json")
    spec = read_json(HERE / "own-source-reuse-spec.json")
    direct, external, by_id = [], [], {}
    for source in acq["files"]:
        actual = identity(HERE / source["local_path"])
        assert actual["git_blob"] == source["plugin_returned_git_blob"] == source["commit_changed_file_git_blob"]
        assert actual["CR"] == 0 and actual["final_LF"]
        row = {"id": source["id"], **actual, "remote_ref": source["ref"], "remote_path": source["path"],
               "plugin_and_fixed_commit_blob_equal": True}
        direct.append(row)
        by_id[row["id"]] = row
    for source in spec["external_bindings"]:
        actual = identity(ROOT / source["path"])
        assert actual["sha256"] == source["expected_sha256"], source["id"]
        row = {"id": source["id"], **actual, "reading_mode": source["reading_mode"]}
        external.append(row)
        by_id[row["id"]] = row
    native = {
        "original-scalar-floor-investigation/checkpoint-01-exterior-coalescence.md": "OSF-main",
        "original-scalar-floor-investigation/checkpoint-receipt.json": "OSF-author-receipt",
        "original-scalar-floor-investigation/source-manifest.json": "OSF-author-manifest",
        "original-scalar-floor-investigation/source-reading-ledger.md": "OSF-author-ledger",
        "original-scalar-floor-investigation/author-review-acceptance.md": "OSF-acceptance",
        "original-scalar-floor-review/independent-review.md": "OSF-review",
        "original-scalar-floor-review/review-receipt.json": "OSF-review-receipt",
        "original-scalar-floor-review/source-reading-ledger.md": "OSF-review-ledger",
        "all-real-root-pool-moments-investigation/author-review-acceptance.md": "GRM-acceptance",
    }
    manifest = read_json(HERE / "sources/OSF-author-manifest.json")
    for row in manifest["source_copy_relations"]:
        source_id = row["id"].replace("rpf", "RPF").replace("irm", "IRM").replace("grm", "GRM").replace("cmu", "CMU")
        for field in ("origin", "copy", "exact_prior_PMS_copy"):
            if field in row:
                native[row[field]["path"]] = source_id
    for row in manifest["selected_source_locator_records"]:
        old = row["selected_complete_prior_source_record"]
        target = row["source_id"].upper() if "-" not in row["source_id"] else row["source_id"].split("-")[0].upper() + "-review"
        if target in ("RPF", "IRM", "CMU"):
            target += "-main"
        native[old["path"] if "path" in old else old["canonical_request"]["path"]] = target
    checks, excluded = [], []
    container_names = ("OSF-author-receipt", "OSF-author-manifest", "OSF-review-receipt", "OSF-acceptance-identity")
    for name in container_names:
        for pointer, obj in walk(read_json(HERE / ("sources/" + name + ".json"))):
            source_id = native.get(obj["path"])
            if source_id:
                compare(obj, by_id[source_id])
                checks.append({"container": name, "pointer": pointer, "target_id": source_id, "all_five_declared_fields_equal": True})
            else:
                excluded.append({"container": name, "pointer": pointer, "declared": obj,
                                 "scope": "Read declaration only; original object not received or independently checked in this finite intake."})
    literals = []
    for main_id, review_id in (("OSF-main", "OSF-review"), ("RPF-main", "RPF-review"),
                              ("IRM-main", "IRM-review"), ("GRM-main", "GRM-review"), ("CMU-main", "CMU-review")):
        text = Path(by_id[review_id]["path"]).read_text(encoding="utf-8")
        for field in ("sha256", "git_blob"):
            assert by_id[main_id][field] in text, (main_id, review_id, field)
        literals.append({"main_id": main_id, "target_text": review_id, "sha256_and_blob_literal": True})
    for target_id in ("OSF-main", "OSF-review", "OSF-review-receipt"):
        text = Path(by_id["OSF-acceptance"]["path"]).read_text(encoding="utf-8")
        for field in ("sha256", "git_blob"):
            assert by_id[target_id][field] in text
        literals.append({"main_id": target_id, "target_text": "OSF-acceptance", "sha256_and_blob_literal": True})
    for source_id, acceptance_id in (("GRM-main", "GRM-acceptance"), ("GRM-review", "GRM-acceptance")):
        text = Path(by_id[acceptance_id]["path"]).read_text(encoding="utf-8")
        for field in ("sha256", "git_blob"):
            assert by_id[source_id][field] in text
        literals.append({"main_id": source_id, "target_text": acceptance_id, "sha256_and_blob_literal": True})
    receipt = read_json(HERE / "sources/OSF-author-receipt.json")
    hist = receipt["one_prefreeze_notation_clarification"]
    final = Path(by_id["OSF-main"]["path"]).read_text(encoding="utf-8")
    old, new = hist["old_literal"], hist["new_literal"]
    assert final.count(new) == 1 and old not in final
    first = final.replace(new, old)
    assert hashlib.sha256(first.encode()).hexdigest() == hist["first_checkpoint_sha256"]
    assert len(first.encode()) == hist["first_checkpoint_bytes"] and first.count("\n") == hist["first_checkpoint_LF"]
    assert first.replace(old, new) == final
    acceptance_meta = read_json(HERE / "sources/OSF-acceptance-identity.json")
    hist2 = acceptance_meta["reception_record_only_prefreeze_rendering_history"]
    final2 = Path(by_id["OSF-acceptance"]["path"]).read_text(encoding="utf-8")
    first2 = final2
    for operation in reversed(hist2["one_text_pass_operations"]):
        assert first2.count(operation["new"]) == operation["occurrences"]
        first2 = first2.replace(operation["new"], operation["old"])
    assert hashlib.sha256(first2.encode()).hexdigest() == hist2["first_saved_sha256"]
    assert len(first2.encode()) == hist2["first_saved_bytes"] and first2.count("\n") == hist2["first_saved_LF"]
    replay2 = first2
    for operation in hist2["one_text_pass_operations"]:
        assert replay2.count(operation["old"]) == operation["occurrences"]
        replay2 = replay2.replace(operation["old"], operation["new"])
    assert replay2 == final2
    replay = [{"kind": "author_main_one_literal", "first_sha256": hist["first_checkpoint_sha256"],
               "final_sha256": by_id["OSF-main"]["sha256"], "reverse_forward_exact": True},
              {"kind": "acceptance_five_text_operations", "first_sha256": hist2["first_saved_sha256"],
               "final_sha256": by_id["OSF-acceptance"]["sha256"], "reverse_forward_exact": True}]
    result = {"schema": "OSF-bounded-direct-identities-v1", "checked_utc": NOW(),
              "scope": "Finite source receipt, zero new mathematics or review votes; exclusions are explicit and no recursive ancestor audit is claimed.",
              "direct_fixed_ref_bodies": direct, "external_bindings": external,
              "native_to_actual_mapping": [{"declared_path": p, "target_id": i} for p, i in sorted(native.items())],
              "checked_declared_occurrences": checks, "unverified_ancestor_declarations": excluded,
              "literal_target_relations": literals, "literal_history_replays": replay, "differences": [],
              "counts": {"remote_bodies": len(direct), "external_bindings": len(external), "declared_occurrences": len(checks),
                         "excluded_occurrences": len(excluded), "literal_relations": len(literals), "text_history_replays": len(replay)}}
    write_new("source-identities.json", result)
    print(json.dumps({"checked_utc": result["checked_utc"], "counts": result["counts"], "differences": 0,
                      "metadata_output": identity(HERE / "source-identities.json")}, ensure_ascii=False))

def freeze():
    data = read_json(HERE / "source-identities.json")
    for row in data["direct_fixed_ref_bodies"] + data["external_bindings"]:
        compare(row, identity(row["path"]))
    names = sorted(p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file())
    assert "intake-freeze.json" not in names
    members = [{"relative_path": name, **identity(HERE / name)} for name in names]
    value = {"schema": "OSF-source-intake-freeze-v1", "formed_utc": NOW(), "actor": "/root/p70_source_recovery",
             "unit": "Ising 3.3.3", "fixed_ref": "6069f7595c7159faa5e6ecb01a9dc85e15da49ba",
             "scope": "Completed bounded source intake only; 0 new proofs, 0 new independent votes.",
             "members": members, "external_bindings": data["external_bindings"],
             "counts": {"members_excluding_this_freeze": len(members), "files_including_this_freeze": len(members) + 1,
                        "external_bindings": len(data["external_bindings"])},
             "own_readback_protocol": "All earlier written prose and metadata are saved and fully read before this freeze. This freeze's actual whole readback and final hash check follow its creation and are reported only in the external handoff.",
             "execution": "Only this newly written, saved and fully read metadata program through uv; no received code or mathematical program; old objects unchanged.",
             "open": "Uniform original weighted macro floor, positive-mass IRM collapse-family construction and original 3D critical nonGaussian conformal full limit remain open."}
    write_new("intake-freeze.json", value)
    print(json.dumps({"freeze": identity(HERE / "intake-freeze.json"), "counts": value["counts"]}, ensure_ascii=False))

def check():
    value = read_json(HERE / "intake-freeze.json")
    expected = {r["relative_path"] for r in value["members"]} | {"intake-freeze.json"}
    actual = {p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file()}
    assert expected == actual, {"unexpected": sorted(actual - expected), "missing": sorted(expected - actual)}
    for row in value["members"] + value["external_bindings"]:
        compare(row, identity(row["path"]))
    print(json.dumps({"checked_utc": NOW(), "files_including_freeze": len(actual),
                      "external_bindings": len(value["external_bindings"]), "differences": 0,
                      "freeze": identity(HERE / "intake-freeze.json")}, ensure_ascii=False))

if __name__ == "__main__":
    {"receive": receive, "freeze": freeze, "check": check}[sys.argv[1]]()
