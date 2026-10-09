"""Independent, self-authored source-preparation metadata only."""
from pathlib import Path
from datetime import datetime, timezone
import json
import hashlib

B = Path(__file__).resolve().parent
W = B.parents[1]
assert W.name == "028fc82c1e64"
assert not (B / "freeze.json").exists()

def ident(b):
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()}

def put(rel, b):
    p = B / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if p.exists():
        assert p.read_bytes() == b, rel
    else:
        p.write_bytes(b)

def js(rel, x):
    put(rel, (json.dumps(x, ensure_ascii=False, indent=2)+"\n").encode())

source_specs = [
    ("OQ", "core-tail-followup/original-query-occupation-and-polynomial-core-cost.md",
     "9635c93c3c9b855ee8ef9eb42ad56d8fd0046ffec8933602226b1cce67744d6e", None),
    ("OQ-review", "original-q-occupation-continuation-review/review-original-query-occupation-and-polynomial-core-cost.md",
     "a190b1dfb4bcb4c0cf1f3733f400d9a9667a66a8417b8d4d6dc1b528fe0b4e5c", None),
    ("NS", "core-tail-followup/sources/NS.md",
     "495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911", None),
    ("NS-review", "core-tail-followup/sources/NS-review.md",
     "ef336da1e5a801e98a03048a8e586a4ac675908eda4d9893ecb57ba7f9ca2229", None),
    ("FRA", "core-tail-followup/sources/FRA.md",
     "4d7ca766d80c371cb57b139bc56eca8c49d608f2fcc8bc5fc20fda01288ba195", None),
    ("FRA-review", "core-tail-followup/sources/FRA-review.md",
     "a35a81fbf1c0ca879fbce811dcb315e76900bc8ddee06f48c594dac18f7ecf31", None),
    ("WS", "core-tail-followup/sources/WS.md",
     "0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939", None),
    ("WS-review", "core-tail-followup/sources/WS-review.md",
     "9f716f2aa443b06befd520da0cdf11da5aa355d69c7453b791b64223445186e8", None),
    ("OE", "core-tail-followup/sources/OE.md",
     "48a484b479d04f8e34ab3583ae5bfbb758fb9053df11f0818a6f087f7006c986", [[1,145],[253,297]]),
    ("LCN", "core-tail-followup/sources/LCN.md",
     "e44da8db8934dba05ec7cbc3b71b410fcdff91d2d0accccc17e7f494f4ea38ed", [[1,180]]),
    ("GW", "native-unweighted-review/source-preparation/sources/GW.md",
     "45f1206c384a526d29ca36b25b23be9799b6f3da8bc97fb89f28d0ce3fdb8814", [[1,205]]),
    ("GW-review", "native-unweighted-review/source-preparation/sources/GW-review.md",
     None, [[1,78]]),
]
bound_packets = [
    "core-tail-followup/freeze.json",
    "original-q-occupation-continuation-review/freeze.json",
    "native-unweighted-review/source-preparation/freeze.json",
]
frozens = []
for p in bound_packets:
    data = (W/p).read_bytes()
    f = json.loads(data)
    frozens.append((W/Path(p).parent, f, p))
    put("provenance/"+p.replace("/", "__"), data)

ledger_path = W/"core-tail-followup/sources-and-scope.json"
ledger = json.loads(ledger_path.read_bytes())
put("provenance/OQ-original-source-ledger.json", ledger_path.read_bytes())
gw_binding_path = W/"native-unweighted-review/source-preparation/snapshot-binding.json"
gw_binding = json.loads(gw_binding_path.read_bytes())
put("provenance/GW-original-snapshot-binding.json", gw_binding_path.read_bytes())

rows = []
for label, original, expected, ranges in source_specs:
    data = (W/original).read_bytes()
    identity = ident(data)
    if expected:
        assert identity["sha256"] == expected, label
    matches = []
    for root, freeze, fp in frozens:
        for o in freeze.get("objects", freeze.get("files", [])):
            if o.get("sha256") == identity["sha256"]:
                assert o.get("bytes", identity["bytes"]) == identity["bytes"]
                matches.append({"freeze_local_path": fp, "object": o})
    assert matches, (label, "not bound in original source packets")
    if label == "GW-review":
        assert identity["git_blob"] == "50f149191ad837b89111fa9426e215e42f3665d5"
    readpath = W/original
    if label == "OQ":
        readpath = W/"original-q-occupation-continuation-review/author/original-query-occupation-and-polynomial-core-cost.md"
    elif label in ("NS","NS-review","FRA","FRA-review"):
        readpath = W/f"original-q-occupation-continuation-review/source-preparation/sources/{label}.md"
    elif label in ("OE","LCN"):
        readpath = W/f"original-q-occupation-continuation-review/author/sources/{label}.md"
    elif label in ("WS","WS-review"):
        readpath = W/f"native-unweighted-review/source-preparation/sources/{label}.md"
    assert readpath.read_bytes() == data, label
    local = "sources/"+label+".md"
    put(local, data)
    if ranges is None:
        scope = {"kind": "fresh_full", "LF_ranges": [[1, identity["LF"]]]}
    else:
        assert all(1<=a<=b<=identity["LF"] for a,b in ranges)
        scope = {"kind": "fresh_selected", "LF_ranges": ranges}
    related = [o for o in ledger["objects"] if o.get("git_blob") == identity["git_blob"]]
    if related:
        remote = {"fixed_ref": ledger["fixed_ref"], "true_tree": ledger["true_tree"],
                  "original_ledger_matches": related[0].get("remote_same_blob_matches", [])}
    elif label.startswith("GW"):
        remote = {"fixed_ref": gw_binding["head"], "true_tree": gw_binding["true_tree"],
                  "original_ledger_matches": [o for o in gw_binding["matched_exact_objects"]
                                              if o["sha"] == identity["git_blob"]]}
    else:
        remote = {"scope": "Exact immutable local original freeze, not a fresh GET or canonical text claim."}
    rows.append({"label": label, "original_local_path": str(W/original),
                 "actually_read_copy": str(readpath), "local_path": local,
                 "identity": identity, "reading": scope, "original_freeze_matches": matches,
                 "remote_provenance": remote})
totals = {
    "fresh_full_repo_LF": sum(r["identity"]["LF"] for r in rows if r["reading"]["kind"]=="fresh_full"),
    "fresh_selected_repo_LF": sum(b-a+1 for r in rows if r["reading"]["kind"]=="fresh_selected"
                                  for a,b in r["reading"]["LF_ranges"]),
    "primary_selected_parse_lines": 83,
}
assert totals["fresh_full_repo_LF"] == 1440, totals
assert totals["fresh_selected_repo_LF"] == 653, totals
js("source-identities-and-reading.json", {"unit": "Ising 3.3.3",
   "purpose": "Independent old-source preparation before candidate access; no new proof review vote",
   "sources": rows, "reading_totals": totals,
   "primary": {"url": "https://arxiv.org/html/1912.07973v4",
               "returned_parse_range": [1404,1486], "ref": "turn97view0",
               "local": "primary/adc-v4-appendix-returned-parse.txt"}})
js("execution-and-role-ledger.json", {
    "candidate_main_opened": False, "candidate_request_opened": False,
    "candidate_ledger_opened": False, "new_proof_formula_requested": False,
    "new_proof_contribution_to_candidate": False,
    "new_review_votes": 0, "ancestor_review_votes": 0,
    "mathematical_programs": 0, "received_helper_executions": 0,
    "remote_mutations": 0,
    "python": "One self-authored uv run metadata copy/hash/freeze invocation.",
    "web": "Official ADC fixed-v4 open, find and relevant appendix open only; no whole-paper reading.",
    "nonmathematical_errors": [
        "Overbroad rg filename/heading output truncated; relevant bodies separately read at precise ranges.",
        "Nonexistent original-q-occupation-followup directory during rg; used verified old frozen core-tail-followup instead.",
        "Nonexistent source-identities.json path under native-unweighted sourceprep; actual snapshot-binding.json located.",
        "First ADC page display truncated; required complete Appendix A.1/A.2 retrieved separately."
    ],
    "roles": "Foundation authored DH/CO/CK/DG, coauthored UG, reviewed CP and raw posterior successors; no new candidate contribution. OQ author transport and its prior reviewer/current candidate author new_unit remain distinct."
})
objects = [{"path": str(p.relative_to(B)), **ident(p.read_bytes())}
           for p in sorted(B.rglob("*")) if p.is_file() and p.name != "freeze.json"]
js("freeze.json", {"unit": "Ising 3.3.3", "packet": "proper-q-root-moment-independent-source-preparation-v1",
   "created_utc": datetime.now(timezone.utc).isoformat(),
   "status": "FROZEN_BEFORE_CANDIDATE_ACCESS", "new_review_votes": 0, "ancestor_review_votes": 0,
   "mathematical_programs": 0, "received_helper_executions": 0,
   "bound_files": len(objects), "total_files_including_freeze": len(objects)+1,
   "reading_totals": totals, "objects": objects})
print(json.dumps({"files": len(objects)+1, "bound": len(objects),
    "main": ident((B/"source-preparation.md").read_bytes()),
    "freeze": ident((B/"freeze.json").read_bytes()),
    "GW_review_LF": next(r["identity"]["LF"] for r in rows if r["label"]=="GW-review"),
    "totals": totals}, ensure_ascii=False, indent=2))
