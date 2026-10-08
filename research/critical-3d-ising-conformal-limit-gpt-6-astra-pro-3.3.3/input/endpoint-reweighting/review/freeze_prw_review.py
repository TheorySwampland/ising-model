from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parent
AUTHOR = ROOT.parent / "source-pair-reweighting-endpoint"

def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "raw_LF": data.count(b"\n"),
        "raw_CR": data.count(b"\r"), "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    }

verification = json.loads((ROOT / "identity-verification.json").read_text())
for item in verification["objects"]:
    source, copy = Path(item["original"]), Path(item["copy"])
    assert source.read_bytes() == copy.read_bytes(), item["file"]
    assert identity(source) == item["identity"], item["file"]
author_freeze = json.loads((AUTHOR / "freeze.json").read_text())
for item in author_freeze["files"]:
    assert identity(AUTHOR / item["file"]) == item["identity"], item["file"]
manifest = json.loads((AUTHOR / "source-manifest.json").read_text())
for item in manifest["sources"]:
    assert identity(AUTHOR / item["file"]) == item["identity"], item["file"]
    assert (AUTHOR / item["file"]).read_bytes() == Path(item["original_local_path"]).read_bytes(), item["file"]

source_scopes = []
for item in manifest["sources"]:
    source_scopes.append({
        "file": item["file"], "identity": item["identity"],
        "reviewer_current_read": "Complete raw text freshly displayed and read.",
        "reviewer_read_ranges_raw_LF": [[1, item["identity"]["raw_LF"]]],
        "source_provenance": {
            "ref": item.get("ref"),
            "repository_path": item.get("repository_path"),
            "original_local_path": item["original_local_path"]
        },
        "scope_limit": "Adopted repository input or existing review. This is not an additional independent review vote or an inherited claim to have read all its ancestors."
    })
evidence = {
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "reviewer": "/root/transport_review",
    "decision": "PASS; no mandatory correction",
    "review_object": "Complete PRW v1, PRW1-PRW21 and all surrounding boundary and limit prose.",
    "roles": {
        "root": "Author-side near/far endpoint and product/Gamma contribution.",
        "new_unit_intake": "Successor author, including bounded-observable and hidden-density proof.",
        "transport_review": "Complete nonauthor reviewer; no pre-freeze mathematical contribution.",
        "PR_v1_history": "new_unit_intake's earlier PR v1 independent review remains earlier immutable work, not a PRW independent review.",
        "REC_materials_audit": "Separate read-only publication-scope audit; not a mathematical review vote."
    },
    "main_and_metadata_full_read": [
        "source-pair-endpoint-reweighting-on-h-scales.md: 318 LF",
        "source-manifest.json: 79 LF",
        "freeze.json: 93 LF",
        "verify_endpoint_sources.py: 14 LF",
        "source-identity-verification.json: 51 LF"
    ],
    "source_read_scope": source_scopes,
    "identity_work": {
        "author_frozen_objects_checked": 8,
        "manifest_sources_checked": 4,
        "exact_preserved_objects_including_freeze": 9,
        "final_original_copy_and_historical_source_equality": True,
        "details": "identity-verification.json"
    },
    "mathematical_execution": {
        "new_numerical_program_runs": 0,
        "new_symbolic_program_runs": 0,
        "enumeration_or_simulation_runs": 0,
        "ancestor_checker_runs": 0,
        "author_mathematical_checker_present": False,
        "method": "Analytic reconstruction of the complete proof; identity operations only were executed.",
        "identity_code_is_not_a_mathematical_test": True
    },
    "source_limits": [
        "No new remote ref fetch; fixed provenance is retained from captured source metadata.",
        "P25 IM and the complete existing P25 review were read. The other two P25 primary manuscripts were not newly fully read for PRW.",
        "No fresh whole-paper ADC or other critical-primary audit. Existing reviewers' cited primary reads are not inherited.",
        "No global priority claim, no additional PR/P25 independent review votes.",
        "H-envelope family unchanged; original source and all physical marks retained; conditional kernels identical.",
        "No critical mean capacity, late response, source-pairing kernel comparison or original conformal-limit completion."
    ],
    "mutations": "Only this independent scratch review directory written; author, predecessor, unit and remote objects unchanged."
}
ev = ROOT / "source-pair-endpoint-review-evidence.json"
ev.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
names = [
    "review-source-pair-endpoint-reweighting-on-h-scales.md",
    "source-pair-endpoint-review-evidence.json",
    "identity-verification.json", "freeze_prw_review.py"
]
objects = [{"file": name, **identity(ROOT / name)} for name in names]
assert all(item["raw_CR"] == 0 for item in objects)
freeze = {
    "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
    "reviewer": "/root/transport_review",
    "decision": "PASS; no mandatory correction",
    "scope": "One complete nonauthor PRW v1 mathematical review; all endpoint, product, hidden-density and actual-law limits.",
    "mathematical_program_executions": 0,
    "author_archive": "author-packet",
    "objects": objects
}
f = ROOT / "review-source-pair-endpoint-reweighting-on-h-scales.freeze.json"
f.write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + "\n")
for item in objects + [{"file": f.name, **identity(f)}]:
    print(json.dumps(item))
