from pathlib import Path
import datetime
import hashlib
import json

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "averaged-current-return-followup"
if (OUT / "freeze.json").exists():
    raise RuntimeError("Frozen packet already exists; do not rewrite.")
(OUT / "sources").mkdir(exist_ok=True)

def identity(p):
    b = p.read_bytes()
    return {
        "bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
        "sha256": hashlib.sha256(b).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest(),
    }

def load(rel):
    return json.loads((BASE / rel).read_text())

old_pcc = load("pcc-component-amplitude-source-preparation/source-ledger.json")
old_gw = load("native-unweighted-review/source-preparation/read-scope.json")
old_rm = load("proper-q-root-moment-followup-v2/freeze.json")
old_rmr = load("proper-q-root-moment-continuation-review/freeze.json")
prior = {}
for o in old_pcc["sources"]:
    prior[Path(o["local_path"]).name] = o
for o in old_gw["sources"]:
    if Path(o["path"]).name.startswith("GW"):
        prior[Path(o["path"]).name] = o
prior["RM-v2.md"] = old_rm["main"]
prior["RM-review.md"] = old_rmr["main"]

U = "ising-model/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/"
specs = [
    ("FE.md", "pcc-component-amplitude-source-preparation/sources/FE.md",
     [[1,215]], [], "Proof input FE4, FE11; fresh full.", "PCC-source-preparation fixed source binding"),
    ("FE-review.md", "pcc-component-amplitude-source-preparation/sources/FE-review.md",
     [[1,139]], [], "Fresh full old independent review; no new ancestor vote.", "PCC-source-preparation fixed source binding"),
    ("CT.md", "pcc-component-amplitude-source-preparation/sources/CT.md",
     [[1,243]], [], "Fresh full; CT4 proof input, CT14-15 scope comparison.", "PCC-source-preparation fixed source binding"),
    ("CT-review.md", "pcc-component-amplitude-source-preparation/sources/CT-review.md",
     [], [[1,296]], "Retained complete prior reading; current rg snippets are not counted as fresh full.", "PCC-source-preparation full reading"),
    ("GW.md", "full-target-linear-ui-review/source-preparation/sources/GW.md",
     [[70,205]], [[1,1018]], "Selected fresh GW4/GW4b; retained full from native-unweighted source preparation.", "native-unweighted prior read-scope"),
    ("GW-review.md", "full-target-linear-ui-review/source-preparation/sources/GW-review.md",
     [], [[1,189]], "Retained full; no fresh full rereading.", "native-unweighted prior read-scope"),
    ("RM-v2.md", "proper-q-root-moment-followup-v2/proper-q-root-mass-second-moment.md",
     [[1,267]], [], "Fresh full v2, scope comparison only, no pair-law substitution.", "RM-v2 immutable author freeze"),
    ("RM-review.md", "proper-q-root-moment-continuation-review/review-proper-q-root-mass-second-moment.md",
     [], [[1,126]], "Retained complete reading from logarithmic-target source preparation; comparison only.", "RM-v2 complete nonauthor review freeze"),
    ("PCC.md", "pcc-component-amplitude-source-preparation/sources/PCC.md",
     [[155,195]], [[1,384]], "Selected fresh PCC18; retained full own110 intake.", "PCC-source-preparation retained own110 binding"),
    ("PCC-review.md", "pcc-component-amplitude-source-preparation/sources/PCC-review.md",
     [], [[1,137]], "Retained full own110 intake; comparison only.", "PCC-source-preparation retained own110 binding"),
    ("odd-source-total-current-mixing.md", U + "odd-source-total-current-mixing.md",
     [[90,118],[315,332]], [], "Selected fresh original bounded-total switch and fixed-source passage only; not a full-source audit.", "local exact old source; no new remote fetch"),
    ("local-odd-cluster-source-channel.md", U + "local-odd-cluster-source-channel.md",
     [[170,214]], [], "Selected fresh auxiliary-vacuum estimate with original total retained. Earlier broad cat truncated; no full reading claimed here.", "local exact old source; no new remote fetch"),
]

ledger = []
for name, rel, fresh, retained, scope, binding_scope in specs:
    src = BASE / rel
    dst = OUT / "sources" / name
    data = src.read_bytes()
    dst.write_bytes(data)
    assert dst.read_bytes() == data
    ident = identity(dst)
    ancestor = prior.get(name)
    if ancestor:
        for key in ("bytes", "sha256", "git_blob"):
            assert ancestor[key] == ident[key], (name, key)
    n = ident["LF"]
    fresh_set = {i for lo, hi in fresh for i in range(lo, hi + 1)}
    retained_set = {i for lo, hi in retained for i in range(lo, hi + 1)}
    assert all(1 <= i <= n for i in fresh_set | retained_set)
    ledger.append({
        "path": "sources/" + name, "copied_from": str(src), **ident,
        "fresh_ranges": fresh, "retained_ranges": retained,
        "fresh_LF": len(fresh_set), "retained_disjoint_LF": len(retained_set - fresh_set),
        "scope": scope, "binding_scope": binding_scope, "ancestor_binding": ancestor,
    })

def write_json(name, obj):
    (OUT / name).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

write_json("source-ledger.json", {
    "author": "/root/transport_review", "sources": ledger,
    "fresh_full_sources_LF": 215 + 139 + 243 + 267,
    "fresh_selected_sources_LF": 136 + 41 + 47 + 45,
    "retained_disjoint_sources_LF": sum(x["retained_disjoint_LF"] for x in ledger),
    "source_copies": len(ledger),
    "ID_scope": "ID contract credited through CT; no standalone ID body read or copied in this task. Fixed-source mixture passage is spelled out in main.",
    "not_a_remote_refresh": True,
    "source_novelty_scope": "Bounded local work-path text search plus two targeted primary queries; no exhaustive novelty claim.",
})
write_json("execution.json", {
    "created_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "mathematical_programs": 0, "received_helpers_executed": 0,
    "successful_self_written_uv_metadata_invocations": 1,
    "new_review_votes": 0, "repository_mutations": 0, "remote_mutations": 0,
    "old_packet_mutations": 0, "external_messages": 0, "Forum_bodies_read": 0,
    "notes": "Static source hashes/copies only. File-not-found reads and truncated broad search outputs are described in contribution-and-execution.md; they are not mathematical tests.",
})
objects = []
for p in sorted(OUT.rglob("*")):
    if p.is_file() and p.name != "freeze.json":
        objects.append({"path": str(p.relative_to(OUT)), **identity(p)})
main = OUT / "short-source-switching-and-gaussian-return.md"
freeze = {
    "schema": "AR-v1-author-freeze",
    "author": "/root/transport_review",
    "status": "AUTHOR_FROZEN_AWAITING_COMPLETE_NONAUTHOR_REVIEW",
    "unit": "Ising 3.3.3", "mathematical_programs": 0,
    "main": {"path": main.name, **identity(main)},
    "bound_count": len(objects), "packet_count": len(objects) + 1,
    "objects": objects,
}
write_json("freeze.json", freeze)
print(json.dumps({"main": freeze["main"], "freeze": identity(OUT / "freeze.json"),
                  "bound_count": len(objects), "packet_count": len(objects) + 1,
                  "fresh_full_LF": 864, "fresh_selected_LF": 269}, indent=2))
