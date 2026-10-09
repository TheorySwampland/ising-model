"""Self-written identity/projection packaging only. No mathematical calculation."""
from pathlib import Path
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "own-lfr-vq-intake"
assert not (OUT / "freeze.json").exists()
def identity_bytes(b):
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}
def ident(p):
    return identity_bytes(p.read_bytes())
def write_json(p, j):
    p.parent.mkdir(parents=True, exist_ok=True)
    assert not p.exists(), p
    p.write_text(json.dumps(j, indent=2, ensure_ascii=False) + "\n")
def write_bytes(p, b):
    p.parent.mkdir(parents=True, exist_ok=True)
    assert not p.exists(), p
    p.write_bytes(b)
def verify_freeze(folder):
    f = json.loads((folder / "freeze.json").read_text())
    for x in f["objects"]:
        a = ident(folder / x["path"])
        for k in ("bytes", "LF", "CR", "sha256", "git_blob"):
            if k in x:
                assert a[k] == x[k], (folder, x["path"], k)
    return {"folder": str(folder), "bound": len(f["objects"]), "freeze": ident(folder / "freeze.json")}

old = [
 ("FUI", "full-target-linear-ui-followup", "full-target-predictor-fourth-moment-budget.md"),
 ("BW", "bounded-window-linear-ui-followup", "spatial-budget-for-full-target-predictor.md"),
 ("SX", "signed-source-extension-followup-v2", "signed-source-budgets-and-countable-observers.md"),
 ("RM", "proper-q-root-moment-followup-v2", "proper-q-root-mass-second-moment.md"),
 ("NC", "near-complete-hessian-followup", "near-complete-windows-and-centered-hessian.md"),
 ("RS", "regression-sign-and-relative-mgf-followup", "regression-sign-and-relative-mgf-checkpoint.md"),
]
guard_folders = [BASE / x[1] for x in old] + [BASE / "pairwise-five-spin-inverse-followup"]
before = [verify_freeze(x) for x in guard_folders]
index = json.loads((OUT / "get-index.json").read_text())
snapshot_path = BASE / "iic-regression-preparation-parent.json"
snapshot = json.loads(snapshot_path.read_text())
assert snapshot["head"] == index["ref"] == snapshot["commit"]["sha"]
assert snapshot["tree"]["sha"] == snapshot["commit"]["tree"]["sha"] == index["tree"]
assert snapshot["tree"]["truncated"] is False
leaves = {x["path"]: x for x in snapshot["tree"]["tree"] if x["type"] == "blob"}
checks = []
selected = []
for item in index["requests"]:
    response_path = OUT / "responses" / (item["id"] + ".json")
    response = json.loads(response_path.read_text())
    s = response["structuredContent"]
    local = OUT / item["local"]
    assert not response.get("isError")
    assert local.read_bytes() == s["content"].encode("utf-8")
    a = ident(local)
    leaf = leaves[item["path"]]
    assert a["git_blob"] == s["sha"] == item["sha"] == leaf["sha"]
    assert a["bytes"] == leaf["size"]
    assert leaf["mode"] == "100644"
    checks.append({**item, **a, "whole_get_equal": True, "tree_leaf_equal": True})
    selected.append(leaf)
write_json(OUT / "provenance" / "selected-tree-binding.json",
           {"snapshot_original": str(snapshot_path), "snapshot_identity": ident(snapshot_path),
            "head": snapshot["head"], "commit_tree": snapshot["commit"]["tree"],
            "recursive_tree_sha": snapshot["tree"]["sha"], "truncated": False,
            "recursive_entries": len(snapshot["tree"]["tree"]), "selected_leaves": selected})

raw_checks = []
mapping_checks = []
projections = {}
for group in ("LFR", "VQ"):
    raw = json.loads((OUT / "sources" / (group + "-frozen-manuscripts.json")).read_text())
    ledger = json.loads((OUT / "sources" / (group + "-source-identities.json")).read_text())
    by_blob = {}
    for o in raw["objects"]:
        b = o["content"].encode("utf-8")
        a = identity_bytes(b)
        assert a["git_blob"] == o["blob_sha"]
        for k in ("bytes", "LF", "sha256"):
            assert a[k] == o[k], (group, o["key"], k)
        suffix = ".json" if o["content"].lstrip().startswith("{") else ".md"
        target = OUT / "originals" / (o["key"] + suffix)
        write_bytes(target, b)
        by_blob[o["blob_sha"]] = b
        raw_checks.append({"group": group, "key": o["key"], "path": str(target.relative_to(OUT)),
                           **a, "archive_content_equal": True,
                           "semantic_read": "main/review exact equivalent to canonical reading; metadata selected projections only"
                           if suffix == ".md" else "identity extraction only; not whole semantic reading"})
    for m in ledger["canonical_maps"]:
        req = next(x for x in index["requests"] if x["path"] == m["canonical_path"])
        canonical = (OUT / req["local"]).read_text()
        cb = canonical.encode("utf-16-le")
        insertion = m["inserted_exact"].encode("utf-16-le")
        offset = 2 * m["offset"]
        assert m["offset_units"] == "JavaScript UTF-16 string offset"
        assert cb[offset:offset+len(insertion)] == insertion
        recovered = (cb[:offset] + cb[offset+len(insertion):]).decode("utf-16-le").encode("utf-8")
        assert recovered == by_blob[m["raw_blob"]]
        assert identity_bytes(m["inserted_exact"].encode())["sha256"] == m["inserted_identity"]["sha256"]
        mapping_checks.append({"group": group, "canonical_path": m["canonical_path"],
                               "raw_blob": m["raw_blob"], "exact_insert_from_ledger": True,
                               "whole_inverse_byte_equal": True})
    projections[group] = {k: ledger[k] for k in ("canonical_maps", "roles", "reading", "theorem_domain")}
    projections[group]["read_boundary"] = "Only these selected semantic fields and object identities read; not the full embedded source corpus"
write_json(OUT / "semantic-projections.json", projections)

old_copies = []
for label, folder, name in old:
    p = BASE / folder / name
    dst = OUT / "comparison-sources" / (label + ".md")
    write_bytes(dst, p.read_bytes())
    freeze_path = BASE / folder / "freeze.json"
    write_bytes(OUT / "comparison-bindings" / (label + "-freeze.json"), freeze_path.read_bytes())
    old_copies.append({"label": label, "original": str(p), "copy": str(dst.relative_to(OUT)), **ident(dst)})
after = [verify_freeze(x) for x in guard_folders]
assert before == after
read_scope = {
    "full_fresh_canonical": {x["id"]: x["LF"] for x in checks if x["local"].endswith(".md")},
    "full_fresh_canonical_LF": sum(x["LF"] for x in checks if x["local"].endswith(".md")),
    "fresh_old_selected": {
        "FUI": "LF1–145 (normal-equation, Riesz, true absolute-coefficient proxy, square contract)",
        "SX": "LF109–169 (signed actual omitted source, countable row and strength contracts)",
        "BW": "LF147–211 (row bound, both source slots, prior A>1 geometry and limits)",
        "RM": "LF1–24,96–123,173–243 (proper Q, true second mass moment, PCC deficit conversion and high-core boundary)"
    },
    "fresh_old_selected_LF": 394,
    "retained": "Prior complete author/reviewer reading of FUI/BW/SX/RM/NC/RS; current NC and RS copies identity-bound, not fresh whole readings",
    "primary_new_reading": "None. DSS/LOM and KS/MC deep primary scopes are not inherited from concurrent authors.",
    "large_json": "Selected semantic projections only; all bytes and extracted originals identity checked.",
    "roles": "Foundation: AE/NQ/BW author, NC coauthor, FUI/SX/RM-v2/RS reviewer. No LFR/QVL author/reviewer role.",
    "P5_notice": "During intake NI sent complete independent PASS/0 correction notice. P5 old packet unchanged; no fresh P5 review-body reading claimed.",
    "new_independent_review_votes": 0,
    "mathematical_programs": 0, "received_helper_executions": 0,
    "uv_invocations_this_intake": "Five self-written metadata-only invocations including this packaging step",
    "failed_nonmath_operations": [
        "One apply_patch end-marker assembly failed while saving new GET copies, then retried from stored exact responses.",
        "One functions JS parse failed before execution because a Markdown backtick occurred inside a raw template string."
    ]
}
assert read_scope["full_fresh_canonical_LF"] == 1153
write_json(OUT / "read-scope-and-execution.json", read_scope)
write_json(OUT / "acquisition-identities.json",
           {"commit": index["ref"], "tree": index["tree"], "fresh_GET": checks,
            "raw_archived_objects": raw_checks, "canonical_inverse_maps": mapping_checks,
            "comparison_sources": old_copies, "old_packets_unchanged_before_after": before})
objects = [{"path": str(p.relative_to(OUT)), **ident(p)} for p in sorted(OUT.rglob("*")) if p.is_file()]
write_json(OUT / "freeze.json",
           {"schema": "bounded-own-lfr-qvl-intake-v1", "status": "Read-only source intake, zero new theorem/review votes",
            "objects": objects, "bound_objects": len(objects), "total_files": len(objects)+1})
print(json.dumps({"intake": ident(OUT/"intake.md"), "freeze": ident(OUT/"freeze.json"),
                  "total_files": len(objects)+1, "bound_objects": len(objects),
                  "fixed_get_objects": len(checks), "raw_objects": len(raw_checks),
                  "navigation_maps": len(mapping_checks), "fresh_full_LF": 1153,
                  "mathematical_programs": 0}, indent=2))
