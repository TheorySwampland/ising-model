"""Self-authored metadata only. No mathematics, helpers, repo writes or network."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

B = Path(__file__).resolve().parent
W = B.parent
REF = "c453b9ea08b3dc3d18f73d3d2fb1251e45fee5ff"
TREE = "8ffb74194b19ba8d5d46834d9f339b4b093f2926"
U = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/"
P = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/"

def identity(data):
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}

def put(rel, data):
    p = B / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        assert p.read_bytes() == data, f"Existing different bytes: {rel}"
    else:
        p.write_bytes(data)

def js(rel, value):
    put(rel, (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode())

assert not (B / "freeze.json").exists(), "Frozen packet must never be rerun or changed."
snapshot_path = W / "native-occupation-navigation-race-parent.json"
snapshot = json.loads(snapshot_path.read_bytes())
assert snapshot["head"] == REF
assert snapshot["commit"]["tree"]["sha"] == TREE == snapshot["tree"]["sha"]
assert snapshot["tree"]["truncated"] is False
tree = {o["path"]: o for o in snapshot["tree"]["tree"]}

gets = []
for name in ("acquisition-metadata.json", "additional-acquisition-metadata.json",
             "qab-acquisition-metadata.json"):
    m = json.loads((B / name).read_bytes())
    assert m["fixed_ref"] == REF
    gets.extend(m["GETs"])
assert len(gets) == 13

rows = []
evidence = []
for g in gets:
    path = g["path"] if g["path"].startswith("research/") else U + g["path"]
    rel = path.removeprefix(U)
    if path == U + "input/squared-source-odd-allocation-intake/source-identities.json":
        local = "source-identities-upstream.json"
        scope = {"kind": "fresh_selected_metadata", "detail": "Top-level keys, canonical maps, used identities only; oversized display truncated; not full metadata reading."}
    elif path.startswith(P):
        local = "sources/peer336/" + path.removeprefix(P)
        scope = {"kind": "fresh_full"}
    elif "squared-source" in rel:
        local = "sources/" + rel
        scope = {"kind": "fresh_full"}
    else:
        local = "sources/own/" + rel
        scope = {"kind": "fresh_full"}
    if rel == "work/complete-physical-quotient-small-squared-dose.md":
        scope = {"kind": "fresh_selected", "LF_ranges": [[1, 86]],
                 "detail": "QAB1-7 and old small-J contract; no fresh reading of remaining 151 LF or review."}
    data = (B / local).read_bytes()
    ident = identity(data)
    obj = tree[path]
    assert obj["type"] == "blob"
    assert ident["git_blob"] == obj["sha"] == g["sha"], path
    assert ident["bytes"] == obj["size"], path
    if scope["kind"] == "fresh_full":
        scope["LF_ranges"] = [[1, ident["LF"]]]
    rows.append({"local_path": local, "repo_path": path, "ref": REF, "tree": TREE,
                 "identity": ident, "reading": scope, "GET": g})
    evidence.append({"path": path, **{k: obj[k] for k in ("mode", "type", "sha", "size")}})

upstream = json.loads((B / "source-identities-upstream.json").read_bytes())
restorations = []
for m in upstream["canonical_maps"]:
    p = B / "sources" / m["canonical_path"].removeprefix(U)
    data = p.read_bytes()
    text = data.decode()
    ins = m["inserted_exact"]
    assert text.count(ins) == 1
    pos = text.index(ins)
    assert len(text[:pos].encode("utf-16-le")) // 2 == m["offset"]
    raw = (text[:pos] + text[pos + len(ins):]).encode()
    ident = identity(raw)
    for key, val in m["raw_identity"].items():
        assert ident[key] == val
    assert ident["git_blob"] == m["raw_blob"]
    assert (raw.decode()[:pos] + ins + raw.decode()[pos:]).encode() == data
    local = "restored-raw/" + p.name
    put(local, raw)
    restorations.append({"canonical_local": str(p.relative_to(B)),
                         "restored_local": local, "identity": ident,
                         "mapping": m, "duplicate_reading_not_counted": True})

retained = [
    ("NC", "near-complete-hessian-followup", "near-complete-windows-and-centered-hessian.md",
     "c5d967b5492f65a9a04d77bb568b68784a1f9fc21d8a82b4cff8952907ad14ec"),
    ("NQ", "near-complete-quadratic-followup", "supported-source-quadratics-in-near-complete-records.md",
     "68d2d5aeea6661e84f9124c6d9a18e2c1406069f022e782901d33d4dbdf9251c"),
    ("AE", "all-strength-even-followup", "all-strength-even-quadratic-prediction.md",
     "d4d13349a6a5b51f2ac2a12702a672446cd151fa2db4f7cd2aa6cee8341b06be"),
    ("MF", "mixed-field-followup", "mixed-field-source-interface.md",
     "97de557f20104b23900c64dc56320aba0c0c50e2f4e01a4d9b7ecf1e8599fc03"),
    ("WS", "near-complete-quadratic-followup", "sources/WS.md",
     "0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939"),
    ("WS-review", "near-complete-quadratic-followup", "sources/WS-review.md",
     "9f716f2aa443b06befd520da0cdf11da5aa355d69c7453b791b64223445186e8"),
]
for label, directory, main, expected in retained:
    orig = W / directory / main
    data = orig.read_bytes()
    ident = identity(data)
    assert ident["sha256"] == expected, label
    original_freeze = W / directory / "freeze.json"
    fr = json.loads(original_freeze.read_bytes())
    objects = fr.get("objects", fr.get("files"))
    matching = [o for o in objects if o.get("path", o.get("file")) == main]
    assert len(matching) == 1, (label, "freeze match")
    assert matching[0]["sha256"] == expected, label
    local = "retained/" + label + ".md"
    put(local, data)
    provenance = "provenance/" + directory + "-freeze.json"
    put(provenance, original_freeze.read_bytes())
    rows.append({"local_path": local, "original_local_path": str(orig),
                 "identity": ident,
                 "reading": {"kind": "retained_full", "LF_ranges": [[1, ident["LF"]]],
                             "detail": "Earlier complete author/reviewer reading retained; no fresh full-read claim."},
                 "freeze_copy": provenance, "freeze_identity": identity(original_freeze.read_bytes())})

totals = {
    "fresh_full_LF": sum(r["identity"]["LF"] for r in rows if r["reading"]["kind"] == "fresh_full"),
    "fresh_selected_LF": sum(b - a + 1 for r in rows if r["reading"]["kind"] == "fresh_selected"
                             for a, b in r["reading"]["LF_ranges"]),
    "retained_full_LF": sum(r["identity"]["LF"] for r in rows if r["reading"]["kind"] == "retained_full"),
    "fresh_full_mathematical_main_and_review_LF": 1827,
    "fresh_full_report_and_audit_LF": 198,
}
assert totals["fresh_full_LF"] == 2025
assert totals["fresh_selected_LF"] == 86
assert totals["retained_full_LF"] == 1193
js("tree-path-evidence.json", {"ref": REF, "true_tree": TREE,
   "snapshot_local_path": str(snapshot_path), "snapshot_identity": identity(snapshot_path.read_bytes()),
   "actual_scope": "Metadata only; extract only fetched paths. No Forum body read.",
   "selected_tree_entries": evidence})
js("source-manifest.json", {"unit": "Ising 3.3.3", "fixed_ref": REF, "true_tree": TREE,
   "new_independent_review_votes": 0, "new_ancestor_review_votes": 0,
   "sources": rows, "restorations": restorations, "reading_totals": totals})
js("execution-ledger.json", {
   "fixed_ref_GET_calls": 13, "GET_successes": 13,
   "fresh_Markdown_GET_objects": 12, "upstream_metadata_GET_objects": 1,
   "mathematical_programs": 0, "received_helper_executions": 0,
   "remote_mutations": 0, "forum_body_reads": 0, "external_messages": 0,
   "metadata_python": "Three inline uv metadata invocations, then this self-authored uv prepare_and_freeze run.",
   "nonmathematical_failures": [
       "Oversized upstream identity JSON display truncated: recorded as selected metadata only.",
       "One JavaScript String.raw template quoting syntax error before apply_patch execution; no file written."
   ],
   "scope": "All writes under this fresh packet only; original packets and repository unchanged."
})
objects = [{"path": str(p.relative_to(B)), **identity(p.read_bytes())}
           for p in sorted(B.rglob("*")) if p.is_file() and p.name != "freeze.json"]
freeze = {"unit": "Ising 3.3.3", "packet": "own109-squared-source-intake-v1",
          "status": "FROZEN_READ_ONLY_SOURCE_INTAKE_NO_NEW_REVIEW_VOTE",
          "created_utc": datetime.now(timezone.utc).isoformat(),
          "fixed_ref": REF, "true_tree": TREE,
          "new_independent_review_votes": 0, "new_ancestor_review_votes": 0,
          "mathematical_programs": 0, "received_helper_executions": 0,
          "bound_files": len(objects), "total_files_including_freeze": len(objects) + 1,
          "reading_totals": totals, "objects": objects}
js("freeze.json", freeze)
print(json.dumps({"files": len(objects)+1, "bound": len(objects),
                  "main": identity((B/"intake.md").read_bytes()),
                  "freeze": identity((B/"freeze.json").read_bytes()),
                  "reading": totals}, ensure_ascii=False, indent=2))
