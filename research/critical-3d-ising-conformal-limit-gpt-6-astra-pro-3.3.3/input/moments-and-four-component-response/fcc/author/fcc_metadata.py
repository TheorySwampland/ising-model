"""Self-authored text/source metadata only. No Ising quantities are computed."""
from pathlib import Path
import datetime
import hashlib
import json
import re
import sys

HERE = Path(__file__).resolve().parent
OWN = HERE.parent
BASE = OWN.parent
MPC = OWN/"next-terminal-natural-observation"

def identity(path):
    data = path.read_bytes()
    return {"path": str(path), "bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()}

def check_fields(expected, actual):
    for field in ("bytes", "LF", "CR", "sha256", "git_blob"):
        if field in expected:
            assert expected[field] == actual[field], (expected.get("path", expected.get("local_path")), field)

previous = json.loads((MPC/"mpc-source-manifest.json").read_bytes())
records = {r["local_path"]: r for r in previous["records"]}
old_sources = [
    ("sources/AGENTS.md", "root-agents.md", "Previously personally full read 30 LF; preserved instruction source, not a mathematical premise."),
    ("sources/own-problem.md", "own-problem.md", "Previously personally full read 18 LF; original obligation retained."),
    ("sources/gaussian-root-mass-in-the-original-current-iic.md", "gm-main.md", "Full 201-LF main personally read in MPC phase; bounded dedup reread now; distinct IIC law, not adopted."),
    ("sources/review-gaussian-root-mass-in-the-original-current-iic.md", "gm-review.md", "Full 114-LF complete review personally read in MPC phase; own prior reading retained."),
    ("sources/root-mass-fk-moments-and-current-attachment.md", "fra-main.md", "Full 207-LF main personally read in MPC phase; bounded dedup reread now; different single-current/FK law."),
    ("sources/review-root-mass-fk-moments-and-current-attachment.md", "fra-review.md", "Full 123-LF complete review personally read in MPC phase; own prior reading retained."),
    ("sources/observation-supported-quadratic-prediction-and-source-windows.md", "swq-main.md", "Full 327-LF main personally read in MPC phase; deterministic support/original spin law, not transferred."),
    ("sources/review-observation-supported-quadratic-prediction-and-source-windows.md", "swq-review.md", "Full 153-LF complete review personally read in MPC phase; own prior reading retained."),
    ("sources/single-current-positive-component-prediction.md", "scpp-main.md", "Full 241-LF main personally read in MPC phase; bounded dedup reread now; independent original spins, not transferred."),
    ("sources/review-single-current-positive-component-prediction.md", "scpp-review.md", "Full 220-LF complete review personally read in MPC phase; own prior reading retained."),
    ("sources/peer335-root-mass-relative-propagation.md", "peer335-rp-main.md", "Full 404-LF main personally read in MPC phase; bounded dedup reread now; common-output original filter, not transferred."),
    ("sources/peer335-review-root-mass-relative-propagation.md", "peer335-rp-review.md", "Full 176-LF complete review personally read in MPC phase; own prior reading retained."),
    ("sources/original-susceptibility-bound.md", "sg-main.md", "Full 202-LF main personally read in MPC phase; old critical G decay and all-scale susceptibility input through MPC."),
    ("sources/peer332-review-susceptibility-growth-adoption.md", "sg-review.md", "Full 164-LF complete adoption review personally read in MPC phase; no inherited primary reading."),
]
sources = []
for relative, name, scope in old_sources:
    old = MPC/relative
    sources.append((old, name, scope, records[str(old)]))

own_old = [
    ("sources/peer336/work/current-fk-completion.md", "cfk-main.md", "Previously full 350-LF main personally read; exact complete-component and kernel input; sections reread in MPC phase."),
    ("sources/peer336/msg/current-fk-completion-review.md", "cfk-review.md", "Previously full 226-LF complete review personally read; sections reread in MPC phase."),
    ("sources/work/natural-fk-input-and-original-prefix-kernel.md", "nfk-main.md", "Previously personally full old-source reading; fixed natural current/q/FK/physical kernel."),
    ("sources/work/review-natural-fk-input-and-original-prefix-kernel.md", "nfk-review.md", "Previously personally full old-source complete review; own reading retained."),
    ("sources/work/terminal-full-pool-contact-and-prediction.md", "npf-main.md", "Previously full 136-LF main personally read; actual terminal pool and completion contract."),
    ("sources/work/review-terminal-full-pool-contact-and-prediction.md", "npf-review.md", "Previously full 67-LF complete review personally read; own reading retained."),
    ("sources/work/minimal-source-hit-lift-of-the-original-late-chi.md", "lh-main.md", "Previously full 209-LF main personally read; normalized auxiliary completion, not physical-pool identification."),
    ("sources/work/review-minimal-source-hit-lift-of-the-original-late-chi.md", "lh-review.md", "Previously full 83-LF complete review personally read; own reading retained."),
    ("selected-physical-spins-and-gaussian-observations.md", "ssg-main.md", "Exact 421-LF original sole-author main; personally full author and later source reading; density/profile/probe input."),
    ("contribution-and-execution-ledger.md", "ssg-roles.md", "Exact 36-LF SSG sole-author ledger; personally full reread during both MPC and TPG-v2 acceptance."),
    ("next-selected-moment/component-square-and-ordinary-bubble.md", "cms-main.md", "Exact 233-LF coauthored main, personally full author and MPC-source reading; current FCC reread LF1-145."),
    ("next-selected-moment/next-quantitative-small-ball/quantitative-lee-yang-small-ball-and-selected-moment.md", "qac-main.md", "Exact 170-LF coauthored main, personally full read and all 170 LF reread this FCC phase; selected moment premise for FCC29 only."),
]
for relative, name, scope in own_old:
    old = OWN/relative
    sources.append((old, name, scope, records[str(old)]))

old_reviews = [
    ("oct11-source-response-route/ssg-review/complete-independent-review.md", "ssg-review.md", "Personally full 261-LF review read earlier and accepted; no new FCC vote."),
    ("oct11-source-response-route/cms-review/complete-independent-review.md", "cms-review.md", "Personally full 207-LF review read earlier and accepted; no new FCC vote."),
    ("oct11-main-frontier-audit/antic-review/qac-complete-independent-review.md", "qac-review.md", "Personally full 225-LF review read earlier and accepted; no new FCC vote."),
]
for relative, name, scope in old_reviews:
    old = BASE/relative
    sources.append((old, name, scope, records[str(old)]))

current = [
    ("mixed-source-pool-prediction-and-current-certificate-decay.md", "mpc-main.md", "Exact 390-LF own pending author main; complete author readback already performed; current rereads LF1-115 and 230-390, with clipped range repaired. Proof dependency, not an assumed verdict.", "9872a0964316f3ec0c58a83824c70b9fc2e930f4880533144520e4aa0fb8a9f7"),
    ("mpc-source-reading-and-contributions.md", "mpc-roles.md", "Own exact frozen source/role ledger; earlier full author reading retained.", None),
    ("mpc-complete-independent-review-request.md", "mpc-review-request.md", "Own exact frozen ten-group pending request; no verdict inferred.", None),
    ("mpc-source-manifest.json", "mpc-source-manifest.json", "Immutable complete source identities and own earlier reading scopes; metadata does not duplicate source reading.", None),
    ("mpc-freeze.json", "mpc-author-freeze.json", "Original immutable 52-object freeze. Its original full directory is preserved; this copy does not claim all 52 members are reproduced here.", "b5e847045fc7deebac854a9e8352cd2219c644747f5702ba22db4bbf7d4af192"),
]
for relative, name, scope, sha in current:
    old = MPC/relative
    expected = {"sha256": sha} if sha else identity(old)
    sources.append((old, name, scope, expected))

source_dir = HERE/"sources"
source_dir.mkdir(exist_ok=True)
out = []
for old, name, scope, expected in sources:
    actual = identity(old)
    check_fields(expected, actual)
    target = source_dir/name
    if target.exists():
        assert target.read_bytes() == old.read_bytes(), target
    else:
        target.write_bytes(old.read_bytes())
    row = {"copied_path": str(target.relative_to(HERE)), "original_local_path": str(old),
           "actual_reading_scope": scope, "identity": identity(target) | {"path": str(target.relative_to(HERE))}}
    for key in ("repository_path", "repository_ref", "fixed_ref", "ref", "remote_path", "url"):
        if key in expected:
            row[key] = expected[key]
    out.append(row)

prior_checks = []
for dirname, name, key in [
    (OWN, "candidate-freeze.json", "bound_files"),
    (OWN/"next-selected-moment", "cms-freeze.json", "bound_files"),
    (MPC, "mpc-freeze.json", "bound_files"),
]:
    old_manifest = dirname/name
    data = json.loads(old_manifest.read_bytes())
    rows = data.get(key, data.get("files", data.get("bound_objects")))
    assert rows is not None, (name, list(data))
    for row in rows:
        p = Path(row["path"])
        if not p.is_absolute():
            p = dirname/p
        check_fields(row, identity(p))
    prior_checks.append({"manifest": identity(old_manifest), "checked_files": len(rows), "differences": 0})

manifest = {
    "candidate": "FCC-v1", "author": "/root/selected_spin_route",
    "created_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "current_independent_verdicts": [], "mathematical_programs": False,
    "source_locator_pins": ["10ca00b79a25321da9d5e850f9a72963e11e7dde", "f6a7a55ef8675b83486f9123b1b1ed530279616f"],
    "new_remote_GETs_this_phase": 0,
    "source_count": len(out), "sources": out, "prior_freezes_verified": prior_checks,
}
(HERE/"fcc-source-manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+"\n")

main = HERE/"augmentation-certificate-decay-and-four-component-pool-response.md"
tags = re.findall(r"\\tag\{(FCC\d+)\}", main.read_text())
assert tags == [f"FCC{i}" for i in range(1, 30)], tags
check = {"candidate": "FCC-v1", "formula_tags": tags, "main": identity(main),
         "source_copies_verified": len(out), "prior_freezes_verified": prior_checks,
         "mathematical_check": "No numerical or symbolic mathematical check was run; formula tags are text metadata only."}
(HERE/"fcc-text-checks.json").write_text(json.dumps(check, ensure_ascii=False, indent=2)+"\n")

if "--freeze" in sys.argv:
    assert (HERE/"fcc-author-readback.md").exists(), "Full author readback record required before freeze."
    required = [HERE/"fcc-source-reading-and-contributions.md", HERE/"fcc-complete-independent-review-request.md"]
    assert all(p.exists() for p in required)
    files = [p for p in HERE.rglob("*") if p.is_file() and p.name != "fcc-freeze.json"]
    frozen = {
        "candidate": "FCC-v1", "author": "/root/selected_spin_route",
        "frozen_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "independent_review_verdicts": [], "complete_request_groups": 10,
        "main_formula_tags": tags, "main": identity(main) | {"path": main.name},
        "MPC_dependency_status": "Immutable author proof used; separate full review pending at this freeze.",
        "original_problem": "OPEN", "root_only_publication": True,
        "received_helpers_executed": False, "mathematical_programs": False,
        "bound_files": [identity(p) | {"path": str(p.relative_to(HERE))} for p in sorted(files)],
    }
    (HERE/"fcc-freeze.json").write_text(json.dumps(frozen, ensure_ascii=False, indent=2)+"\n")
    print(json.dumps({"frozen": identity(HERE/"fcc-freeze.json"), "bound_files": len(files)}))
else:
    print(json.dumps({"source_copies": len(out), "previous_bound_counts": [x["checked_files"] for x in prior_checks],
                      "differences": 0, "formula_tags": len(tags), "main": identity(main)}))
