from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

ROOT = Path(__file__).resolve().parent
AUTHOR = ROOT.parent / "averaged-transport-application/allocation-fk-counterexample"

def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "lf": data.count(b"\n"), "cr": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    }

verification = json.loads((ROOT / "identity-verification.json").read_text())
for item in verification["objects"]:
    original, copy = Path(item["original_path"]), Path(item["copy_path"])
    assert original.read_bytes() == copy.read_bytes()
    for key, value in identity(original).items():
        assert item[key] == value, (original, key)
author_freeze = json.loads((AUTHOR / "subdivision-fk-even-mode-counterexample.freeze.json").read_text())
for item in author_freeze["objects"]:
    observed = identity(Path(item["path"]))
    for key in ("bytes", "lf", "sha256", "git_blob"):
        assert observed[key] == item[key]
ledger = json.loads((AUTHOR / "subdivision-fk-even-mode-counterexample.sources.json").read_text())
for item in ledger["sources"]:
    observed = identity(Path(item["local_path"]))
    for key in ("bytes", "lf", "sha256", "git_blob"):
        assert observed[key] == item[key]
assert (ROOT / "replay/check_subdivision_fk.py").read_bytes() == (AUTHOR / "check_subdivision_fk.py").read_bytes()
assert (ROOT / "replay/subdivision-fk-exact-checks.json").read_bytes() == (AUTHOR / "subdivision-fk-exact-checks.json").read_bytes()

source_rows = [{
    "source_path": item["path"], "original_local_path": item["local_path"],
    "preserved_path": str(ROOT / "author-packet/sources" / Path(item["local_path"]).name),
    "commit": item["commit"], "identity": identity(Path(item["local_path"])),
    "reviewer_current_read": "Complete body freshly displayed and read.",
    "reviewer_raw_LF_range": [1, item["lf"]],
    "adopted_scope": "Finite original spin/coin construction and conditional component signs; no newly certified infinite-current completion or primary ancestry."
} for item in ledger["sources"]]
evidence = {
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "reviewer": "/root/transport_review",
    "decision": "PASS; no mandatory correction",
    "review_object": "SF v1, complete SF1-SF21 and all boundary/limit prose.",
    "roles": {
        "foundation_audit": "Author-side subdivision/FK and Curie-Weiss comparison.",
        "root": "Author-side exact subdivision probability and Hubbard expansion.",
        "transport_review": "Complete nonauthor reviewer; no pre-freeze contribution."
    },
    "complete_fresh_reads": [
        "subdivision-fk-even-mode-counterexample.md: 257 LF",
        "subdivision-fk-even-mode-counterexample.sources.json: 40 LF",
        "subdivision-fk-even-mode-counterexample.freeze.json: 39 LF",
        "check_subdivision_fk.py: 179 LF",
        "subdivision-fk-exact-checks.json: 29 LF",
        "FI canonical main: 236 LF",
        "FI complete existing review: 201 LF"
    ],
    "analytic_checks": [
        "Original base spin-product law versus source-biased output law; SF4 fourth-moment identity.",
        "Exact effective core law under private-path subdivision and unchanged original V/D4/delta.",
        "SF8 conditional parity probabilities including r=+1, r=-1, unequal products and L=1.",
        "Entire fine allocation conditional law; broken-path zero-field factors and strong-coupling finite-core variance convergence.",
        "Fixed-beta integrated Hubbard expansion, normalizer division and exact cumulant transfer constants.",
        "True allocation balance, finite FK conditional edge probabilities and independent-edge lower coupling.",
        "Truncated random-graph exploration/Fatou and independently reconstructed Poisson progeny moments.",
        "Both color classes counted with original normalization; SF19/SF20 ratio and beta then N then L selection.",
        "Unrestricted finite-model scope and absence of any actual fixed-coupling cubic/full-Gaussian or NS conclusion."
    ],
    "identity_checks": {
        "frozen_author_objects": 4, "ledger_sources": 2,
        "preserved_objects_including_author_freeze": 7,
        "all_original_copy_matches_at_final_freeze": True,
        "record": "identity-verification.json",
        "not_mathematical_tests": True
    },
    "execution": json.loads((ROOT / "replay-result.json").read_text()),
    "source_read_scope": source_rows,
    "scope_limits": [
        "Author reports one original checker execution; reviewer independently executed the same unchanged code once.",
        "No additional mathematical program, parameter scan, symbolic checker, current truncation or ancestor-checker run.",
        "Prior FA task read selected CCC path/scope ranges, not the whole CCC general coloring-kernel proof; no fresh full CCC review.",
        "Author-listed query-even-mode/tree-threshold/query-bridge/global-transfer-attempt bodies were not freshly read for SF; they are contextual author deduplication.",
        "The FI review's canonical status delta was read, not independently reconstructed from historical raw objects.",
        "No new remote fetch, entire external-paper reading or literature-wide priority claim.",
        "One SF independent review vote only. No original critical conformal-limit completion."
    ],
    "mutations": "Only independent scratch review directory written; author, peer/unit and remote objects unchanged."
}
ev = ROOT / "subdivision-fk-review-evidence.json"
ev.write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
names = [
    "review-subdivision-fk-even-mode-counterexample.md",
    "subdivision-fk-review-evidence.json",
    "identity-verification.json", "replay-result.json",
    "replay/check_subdivision_fk.py",
    "replay/subdivision-fk-exact-checks.json", "freeze_sf_review.py"
]
objects = [{"file": name, **identity(ROOT / name)} for name in names]
assert all(item["cr"] == 0 for item in objects)
freeze = {
    "frozen_at_utc": datetime.now(timezone.utc).isoformat(),
    "reviewer": "/root/transport_review",
    "decision": "PASS; no mandatory correction",
    "scope": "One complete nonauthor SF v1 review: unrestricted finite-ferromagnet counterexample, not actual critical cubic Gaussian counterexample.",
    "independent_checker_replays": 1,
    "additional_mathematical_programs": 0,
    "author_archive": "author-packet",
    "objects": objects
}
f = ROOT / "review-subdivision-fk-even-mode-counterexample.freeze.json"
f.write_text(json.dumps(freeze, ensure_ascii=False, indent=2) + "\n")
for item in objects + [{"file": f.name, **identity(f)}]:
    print(json.dumps(item))
