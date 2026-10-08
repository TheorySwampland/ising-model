from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parent
AUTHOR = ROOT.parent / "original-allocation-capacity"

def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "raw_LF": data.count(b"\n"),
        "raw_CR": data.count(b"\r"), "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    }

verified = json.loads((ROOT / "identity-verified-inputs.json").read_text())
for item in verified["copied_objects"]:
    original, copy = Path(item["original_path"]), Path(item["preserved_path"])
    assert original.read_bytes() == copy.read_bytes()
    for key, value in identity(original).items():
        assert item[key] == value, (item["file"], key)
author_freeze = json.loads((AUTHOR / "freeze.json").read_text())
for item in author_freeze["files"]:
    assert identity(AUTHOR / item["file"]) == item["identity"], item["file"]
manifest = json.loads((AUTHOR / "source-manifest.json").read_text())
for item in manifest["entries"]:
    assert identity(AUTHOR / item["file"]) == item["identity"], item["file"]
assert (ROOT / "replay/check_cubic_allocation_capacity.py").read_bytes() == (AUTHOR / "check_cubic_allocation_capacity.py").read_bytes()
assert (ROOT / "replay/cubic-allocation-capacity-report.json").read_bytes() == (AUTHOR / "cubic-allocation-capacity-report.json").read_bytes()

scope = {
    "sources/adopted/FE.md": {
        "current_full_read": True, "current_ranges_raw_LF": [[1, 215]],
        "use": "Fixed-source local integer-count convergence and complete two-current record passage."
    },
    "sources/adopted/CI.md": {
        "current_full_read": False, "current_ranges_raw_LF": [[245, 374]],
        "use": "Full CI18-CI20 allocation derivation, CI17/CI21 boundaries and fixed-scale limitations."
    },
    "sources/adopted/RC.md": {
        "current_full_read": False, "current_ranges_raw_LF": [[1, 115]],
        "use": "RC5 all-real Gaussian comparisons; precise distinction from SQ estimates."
    },
    "sources/adopted/IB.md": {
        "current_full_read": False, "current_ranges_raw_LF": [[1, 72]],
        "earlier_review_read": "Full 239-LF read in the immediately preceding FA review, same blob.",
        "use": "Actual infrared bound and scope; no SQ lower bound used in AC5."
    },
    "sources/adopted/PT.md": {
        "current_full_read": False, "current_ranges_raw_LF": [],
        "earlier_review_read": "Full 241-LF read in the immediately preceding FA review, same blob.",
        "use": "Existing mean positive-component prediction/capacity upper budget."
    },
    "sources/adopted/NB.md": {
        "current_full_read": False, "current_ranges_raw_LF": [[75, 150]],
        "use": "Original law and NB8-NB9 trial/Cauchy principle."
    },
    "sources/adopted/PC-v2.md": {
        "current_full_read": False, "current_ranges_raw_LF": [],
        "earlier_review_read": "Full v2 read as dependency during PF review; not an independent PC review by this reviewer.",
        "use": "Tree-only capacity/nonlinear-prediction identity remains outside AC's cubic argument."
    },
    "sources/unit2/four-current-switch.md": {
        "current_full_read": True, "current_ranges_raw_LF": [[1, 124]],
        "use": "Prior fixed-total/full-source contraction obstruction for a distinct four-current observable."
    },
    "sources/unit2/four-current-switch-review.md": {
        "current_full_read": True, "current_ranges_raw_LF": [[1, 55]],
        "use": "Existing audit and stronger fixed-boundary-sector refinement; historical reviewer participation disclosed."
    },
    "sources/ns-terminal-information-obstruction.md": {
        "current_full_read": False, "current_ranges_raw_LF": [[265, 342]],
        "use": "All BI27-BI30 and scope limits; changed four-source six-query setting, positive-cylinder/free-hole mechanism."
    },
    "sources/same-sq-native-mass-and-capacity.md": {
        "current_full_read": False, "current_ranges_raw_LF": [[1, 119], [296, 315]],
        "additional_scope": "Keyword-search snippets elsewhere, not a full semantic read.",
        "use": "Same-SQ native mass/capacity statement, possible vanishing threshold and unchanged source versus enlarged observation window."
    },
    "sources/review-same-sq-native-mass-and-capacity.md": {
        "current_full_read": False, "current_ranges_raw_LF": [[1, 45]],
        "use": "Existing review decision, scope and initial capacity/normalization audit only."
    }
}
source_rows = []
for item in manifest["entries"]:
    row = {
        "file": item["file"], "identity": item["identity"],
        "reviewer_read_scope": scope.get(item["file"], {
            "current_full_read": False, "current_ranges_raw_LF": [],
            "use": "Identity-preserved author source only; its body was not newly read for AC."
        }),
        "author_manifest_ref": item.get("ref"),
        "provenance_boundary": "Captured provenance adopted; no new remote ref fetch. Author reading scope is not inherited by reviewer."
    }
    source_rows.append(row)

evidence = {
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "reviewer": "/root/transport_review",
    "review_scope": "Complete nonauthor review of AC v1; one review vote only.",
    "roles": {
        "author": "new_unit_intake",
        "root": "Author-side AC19-AC20 contributor",
        "reviewer_supplied_pre_freeze_proof_contribution": False
    },
    "verdict": "PASS; no mandatory correction",
    "full_primary_read": [
        "actual-cubic-allocation-capacity-obstruction.md: all 276 LF and AC1-AC22",
        "check_cubic_allocation_capacity.py: all 148 LF",
        "cubic-allocation-capacity-report.json: all 114 LF",
        "source-manifest.json: all 368 LF",
        "freeze.json: all 269 LF"
    ],
    "identity_verification": {
        "author_freeze_objects_checked": 25,
        "author_manifest_sources_checked": 18,
        "objects_preserved_including_freeze": 26,
        "all_original_copy_bytes_matched_at_final_freeze": True,
        "manifest": "identity-verified-inputs.json"
    },
    "execution": json.loads((ROOT / "replay-result.json").read_text()),
    "source_read_scope": source_rows,
    "explicit_limits": [
        "Exactly one independent replay of the author checker; no new mathematical checker and no extra finite-graph scan.",
        "Author-reported two executions remain author history.",
        "Metadata helper scripts and remote pin JSON were identity-checked, not all independently executed or semantically audited.",
        "No ancestor checker, complete external primary-paper audit, or repository-wide priority claim.",
        "Positive-probability but exponentially rare conditional records do not disprove an annealed capacity comparison.",
        "No actual critical average fee/capacity payment or solution of the original non-Gaussian conformal-limit problem.",
        "No author/unit/remote objects were modified."
    ]
}
ev = ROOT / "cubic-allocation-capacity-review-evidence.json"
ev.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
names = [
    "review-actual-cubic-allocation-capacity-obstruction.md",
    "cubic-allocation-capacity-review-evidence.json",
    "identity-verified-inputs.json", "replay-result.json",
    "replay/check_cubic_allocation_capacity.py",
    "replay/cubic-allocation-capacity-report.json", "freeze_review.py"
]
objects = [{"file": name, **identity(ROOT / name)} for name in names]
assert all(obj["raw_CR"] == 0 for obj in objects)
review_freeze = {
    "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
    "reviewer": "/root/transport_review",
    "decision": "PASS; no mandatory correction",
    "scope": "One complete nonauthor mathematical review of AC v1, limited to its conditional capacity obstruction and rarity.",
    "author_packet_archive": "author-packet",
    "objects": objects
}
f = ROOT / "review-actual-cubic-allocation-capacity-obstruction.freeze.json"
f.write_text(json.dumps(review_freeze, ensure_ascii=False, indent=2) + "\n")
for obj in objects + [{"file": f.name, **identity(f)}]:
    print(json.dumps(obj))
