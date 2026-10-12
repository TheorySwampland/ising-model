"""New actor's byte copying and provenance extraction. No source code execution."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def identity(data):
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


def write_bytes(relative, data):
    path = (ROOT / relative).resolve()
    assert path.is_relative_to(ROOT)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)
    assert path.read_bytes() == data
    return str(path)


def write_json(relative, value):
    return write_bytes(relative, (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())


def check_declared(data, declared):
    actual = identity(data)
    aliases = {"lf_count": "LF"}
    for key, value in declared.items():
        target = aliases.get(key, key)
        if target in actual:
            assert actual[target] == value, (key, actual[target], value)
    return actual


def leaf(tree, path, sha=None):
    assert tree.get("truncated") is False
    matches = [x for x in tree["tree"] if x["path"] == path]
    assert len(matches) == 1, path
    if sha is not None:
        assert matches[0]["sha"] == sha, path
    return matches[0]


def mapped_pair(row, members, canonical_path):
    matches = [x for x in members if x["scratch_path_at_freeze"].endswith("/" + row["raw"])]
    assert len(matches) == 1, row["raw"]
    member = matches[0]
    raw = member["content_utf8"].encode("utf-8")
    actual_raw = check_declared(raw, member)
    check_declared(raw, row["raw_identity"])
    mapped = raw
    for mapping in row.get("literal_mappings", []):
        before, after = mapping["old"].encode(), mapping["new"].encode()
        assert mapped.count(before) == mapping["occurrences"]
        mapped = mapped.replace(before, after)
    canonical = Path(canonical_path).read_bytes()
    assert mapped == canonical
    check_declared(canonical, row["canonical_identity"])
    recovered = canonical
    for mapping in reversed(row.get("literal_mappings", [])):
        before, after = mapping["old"].encode(), mapping["new"].encode()
        assert recovered.count(after) == mapping["occurrences"]
        recovered = recovered.replace(after, before)
    assert recovered == raw
    assert row["byte_identical"] == (raw == canonical)
    return {"raw_locator": member["scratch_path_at_freeze"], "raw_identity": actual_raw,
            "canonical_path": str(canonical_path), "canonical_identity": identity(canonical),
            "literal_mappings": row.get("literal_mappings", []), "exact_inverse_checked": True}


def materialize():
    spec = json.loads((ROOT / "metadata/completion-input.json").read_bytes())
    records, mappings = [], []
    for item in spec["captured_sources"]:
        data = item["content_utf8"].encode("utf-8")
        actual = identity(data)
        assert actual["git_blob"] == item["returned_blob"], item["id"]
        if "fixed_leaf" in item:
            assert item["fixed_leaf"]["sha"] == actual["git_blob"]
            assert item["fixed_leaf"]["size"] == actual["bytes"]
        target = write_bytes(item["relative_path"], data)
        records.append({**{k: v for k, v in item.items() if k != "content_utf8"},
                        "path": target, "identity": actual})
    anchor = spec["p70_formation_anchor"]
    formation_bytes = Path(anchor["path"]).read_bytes()
    assert identity(formation_bytes) == anchor["identity"]
    trees = {}
    for item in spec["p70_old_metadata"]:
        data = Path(item["path"]).read_bytes()
        assert identity(data) == item["identity"]
        if item["id"].endswith("tree"):
            trees[item["id"]] = json.loads(data)
    for step in anchor["tree_chain"]:
        tree = trees[step["tree_id"]]
        assert tree["sha"] == step["tree_sha"]
        assert leaf(tree, step["component"], step["sha"])["type"] == step["type"]
    assert anchor["tree_chain"][-1]["sha"] == anchor["identity"]["git_blob"]
    form = json.loads(formation_bytes)
    roles, selected_members = {}, []
    destinations = {}
    for subject in ("FTD", "F5", "QEC", "PLF"):
        history = form["exact_histories"][subject]
        roles[subject] = {k: v for k, v in history.items() if k != "exact_utf8_members"}
        selected_members.extend(history["exact_utf8_members"])
        for member in history["exact_utf8_members"]:
            name = Path(member["scratch_path_at_freeze"]).name
            if name in ("author-source-ledger.json", "author-acceptance.json", "author-freeze.json"):
                data = member["content_utf8"].encode("utf-8")
                actual = check_declared(data, member)
                path = write_bytes("provenance/" + subject.lower() + "-" + name, data)
                records.append({"id": subject.lower() + "-" + name[:-5], "path": path,
                                "identity": actual, "formation_path": anchor["path"],
                                "original_locator": member["scratch_path_at_freeze"]})
                destinations[member["scratch_path_at_freeze"]] = path
    for row in form["canonical_copy_records"]:
        raw_matches = [x for x in selected_members if x["scratch_path_at_freeze"].endswith("/" + row["raw"])]
        if not raw_matches:
            continue
        raw_locator = raw_matches[0]["scratch_path_at_freeze"]
        if raw_locator in destinations:
            canonical_path = destinations[raw_locator]
        else:
            matches = [x for x in json.loads((ROOT / "metadata/source-identity-verification.json").read_bytes())["source_records"]
                       if x.get("repository_path", "").endswith("/" + row["canonical"])]
            assert len(matches) == 1, row["canonical"]
            canonical_path = matches[0]["path"]
        mappings.append(mapped_pair(row, selected_members, canonical_path))
    fqe = spec["fqe_formation"]
    for member in fqe["exact_utf8_members"]:
        name = Path(member["scratch_path_at_freeze"]).name
        data = member["content_utf8"].encode("utf-8")
        actual = check_declared(data, member)
        if name in ("author-acceptance.json", "author-freeze.json", "review-freeze.json", "source-ledger.json"):
            path = write_bytes("provenance/fqe-" + name, data)
            records.append({"id": "fqe-" + name[:-5], "path": path, "identity": actual,
                            "original_locator": member["scratch_path_at_freeze"],
                            "formation_returned_blob": fqe["returned_blob"]})
    fqe_paths = {"work/fifth-current-moment-and-all-real-quadratic-prediction.md": ROOT / "sources/fqe-main.md",
                 "work/review-p71-fifth-current-moment-and-all-real-quadratic-prediction.md": ROOT / "sources/fqe-review.md",
                 "input/sources/fifth-current-moment-and-all-real-quadratic-prediction.json": ROOT / "provenance/fqe-author-source-ledger.json"}
    for row in fqe["canonical_copy_records"]:
        mappings.append(mapped_pair(row, fqe["exact_utf8_members"], fqe_paths[row["canonical"]]))
    new = spec["later_trees"]
    assert new["commit"]["sha"] == "8349ed84188ebcb93e17beaa57fd9a6627b8887b"
    assert new["commit"]["tree"]["sha"] == new["root"]["sha"]
    leaf(new["root"], "research", new["research"]["sha"])
    leaf(new["research"], "critical-3d-ising-conformal-limit-gpt-6-astra-pro", new["unit"]["sha"])
    for name in ("work", "input", "output"):
        leaf(new["unit"], name, new[name]["sha"])
    leaf(new["input"], "sources", new["sources"]["sha"])
    leaf(new["unit"], "ENTRY.md", spec["later_entry"]["returned_blob"])
    leaf(new["output"], "continuation-p71-original-core-entropy-and-fifth-moment-prediction-2026-10-12.json", fqe["returned_blob"])
    for item in spec["local_blc"]:
        actual = identity(Path(item["path"]).read_bytes())
        if "expected_sha256" in item:
            assert actual["sha256"] == item["expected_sha256"]
            assert actual["git_blob"] == item["expected_blob"]
        records.append({**item, "identity": actual, "scope": "Read-only local complete interface; no original-author acceptance presumed"})
    scope = {"P70_formation_anchor": anchor, "P70_roles": roles,
             "P70_root_adoption": {k: form["root_adoption"][k] for k in ("reader", "recorded_at_UTC", "accepted_subjects", "review_votes", "historical_boundaries")},
             "P70_source_boundary": form["source_boundary"], "P70_original_obligations": form["original_obligations"],
             "P70_all_outer_formation_bytes_checked": True, "P71_outer_formation_bytes_rehashed": False,
             "P71_returned_blob_and_fixed_leaf_checked": True, "P71_selected_members_independently_rehashed": True,
             "P71_source_scope": fqe["scope_record"], "later_entry": spec["later_entry"]}
    write_json("metadata/formation-selection.json", scope)
    write_json("metadata/literal-mapping-verification.json", mappings)
    write_json("metadata/completion-verification.json", {"actor": spec["actor"], "completed_utc": datetime.now(timezone.utc).isoformat(),
               "records": records, "mapping_pairs": len(mappings), "differences": [], "difference_count": 0,
               "scope": "Actual byte/identity/selected-provenance checks only; no proof, source-reading or independent-review certificate."})
    print(json.dumps({"records": len(records), "mapping_pairs": len(mappings), "differences": 0}))


if __name__ == "__main__":
    assert sys.argv[1] == "materialize"
    materialize()
