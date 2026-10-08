from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import shutil

ROOT = Path("/workspace/scratch/028fc82c1e64")
OUT = ROOT / "retained-avoidance-review"
BASE = ROOT / "averaged-transport-application/single-current-positive"

def identity(path):
    data = path.read_bytes()
    return {
        "bytes": len(data), "lf": data.count(b"\n"), "cr": data.count(b"\r"),
        "sha256": hashlib.sha256(data).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    }

items = [
    ("FA-v1.md", BASE / "retained-avoidance-fee-attempt.md",
     "9f7d48e064227f582b61de44df8fac58baf126c3",
     "Full text: all 165 LF, FA1-FA14 and all definitions, boundary and limit prose.",
     "Full independent mathematical review; no contribution to author-side derivation."),
    ("FA-v1.sources.json", BASE / "retained-avoidance-fee-attempt.sources.json",
     "6a4f6677443dbb249fca9869faabfc9e508acee0",
     "Full author source ledger, all 44 LF.",
     "Author reading claims retained as author claims, not recast as this reviewer's scope."),
    ("FA-v1.freeze.json", BASE / "retained-avoidance-fee-attempt.freeze.json",
     None, "Full author freeze JSON.",
     "Both frozen object identities independently recomputed."),
    ("ZA.md", BASE / "intake/own90-za/zero-crossing-attachment-and-retained-avoidance.md",
     "eb7919f9dc4903a171e40af6d81703a7a7679b95",
     "Full main text, all 231 LF.",
     "Crossing-count formula, retained avoidance, source normalization, fixed-source passage."),
    ("ZA-review.md", BASE / "intake/own90-za/review-zero-crossing-attachment-and-retained-avoidance.md",
     "cd0cce7f2d708f0b5c87bdda893c7ce0f2a0901a",
     "Full existing review, all 188 LF.",
     "Existing review adopted as source history; not counted as this reviewer's new review or execution."),
    ("PT.md", BASE / "sources/single-current-positive-component-prediction.md",
     "5586b35a10d8bdb0cb18f779bf27400ae2d91c76",
     "Full main text, all 241 LF; a tool-output elision near the opening law was repaired by explicitly rereading lines 1-45.",
     "PT5 positive-component meeting upper bound, PT11 avoidance formula, complete-record passage."),
    ("IB.md", ROOT / "original-allocation-capacity/sources/adopted/IB.md",
     "fae51cf77c23b866f732ae2cbf0a3a7ba0048a0b",
     "Full main text, all sections 1-6. FA adopts IB1-IB3; remaining capacity estimates are context only.",
     "Repository-adopted actual critical Gaussian/SQ and infrared inputs; no new audit of the entire external primary literature."),
    ("RC.md", BASE / "sources/original-component-riesz-capacity.md",
     "f69e616b5f9132d285a33df8bd3cc67958c647dd",
     "Lines 1-115 only, including RC1-RC10, original SQ record list and Gaussian lower comparison.",
     "Whole-file identity/copy does not imply a new full semantic read."),
    ("CCC.md", BASE / "intake/peer336-ccc/current-cluster-comparison.md",
     "2aacf2854237eb8ffd88b0677d99776a76f84f69",
     "Lines 1-69, 323-466, 528-552 only, plus heading lookup.",
     "NC1 actual-source free-path family and scope only; general same-color kernel proof not fully reread and not an input to FA1-FA14."),
    ("CCC-review.md", BASE / "intake/peer336-ccc/current-cluster-comparison-review.md",
     "928a8d38ba81d23c782a38f80042386e8fa2d10d",
     "Lines 1-62 and 230-261 only.",
     "Existing review scope/decision only; not a new CCC independent review.")
]

OUT.mkdir(exist_ok=True)
(OUT / "sources").mkdir(exist_ok=True)
records = []
for name, source, expected_blob, scope, use in items:
    before = identity(source)
    if expected_blob is not None:
        assert before["git_blob"] == expected_blob, (source, before, expected_blob)
    dest = OUT / "sources" / name
    if dest.exists():
        assert dest.read_bytes() == source.read_bytes(), dest
    else:
        shutil.copyfile(source, dest)
    assert identity(dest) == before
    assert source.read_bytes() == dest.read_bytes()
    records.append({
        "name": name, "original_path": str(source), "preserved_path": str(dest),
        **before, "expected_blob": expected_blob, "reading_scope": scope,
        "mathematical_use_and_limit": use, "byte_copy_equal": True
    })

author_freeze = json.loads((BASE / "retained-avoidance-fee-attempt.freeze.json").read_text())
for obj in author_freeze["objects"]:
    observed = identity(Path(obj["path"]))
    for key in ("bytes", "lf", "sha256", "git_blob"):
        assert observed[key] == obj[key], (key, obj)

author_ledger = json.loads((BASE / "retained-avoidance-fee-attempt.sources.json").read_text())
for obj in author_ledger["sources"]:
    observed = identity(Path(obj["path"]))
    for key in ("bytes", "lf", "sha256", "git_blob"):
        assert observed[key] == obj[key], (key, obj)

evidence = {
    "created_at_utc": datetime.now(timezone.utc).isoformat(),
    "reviewer": "/root/transport_review",
    "authorship": {
        "author_side": ["foundation_audit", "new_unit_intake (FA4 suggestion)", "root (problem and scalar alignment)"],
        "nonauthor_reviewer": "/root/transport_review",
        "reviewer_supplied_pre_freeze_derivation": False
    },
    "scope": "One complete independent mathematical review of FA v1 only; no additional independent review votes for adopted ancestors.",
    "execution": {
        "new_mathematical_numeric_or_symbolic_test_runs": 0,
        "author_mathematical_checker_present": False,
        "independent_mathematical_method": "Analytic reconstruction of FA1-FA14 and all boundary/limit prose.",
        "identity_work": "Raw-byte copies, LF/CR counts, SHA256 and Git blob SHA1; all author-frozen identities and named ancestor blobs matched.",
        "no_remote_mutations": True,
        "no_author_or_other_unit_edits": True
    },
    "source_commit_context": {
        "ZA_and_review": "74cbd4b46942c393345d1d760e64bcfbc5b38af8",
        "CCC_and_review": "0ca839d19f3fb81fa032fba6a413e91c56888cbe",
        "IB": "b8490728fd7e6368fde0f9ba0a750b19ee18b92c",
        "note": "Commit provenance adopted from captured source ledgers; this review did not re-fetch remote refs. IB string is a commit, not a tree."
    },
    "sources": records,
    "not_freshly_read_or_executed": [
        "PT review was not freshly read for FA; PT main was fully read.",
        "RC remainder after line 115 and RC review were not freshly read.",
        "CCC proof portions outside the exact ranges were not freshly read.",
        "No CCC checker, other ancestor checker or whole external primary paper was newly executed/read."
    ]
}
(OUT / "retained-avoidance-review-evidence.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n")
for record in records:
    print(json.dumps({key: record[key] for key in ("name", "bytes", "lf", "cr", "sha256", "git_blob")}))
