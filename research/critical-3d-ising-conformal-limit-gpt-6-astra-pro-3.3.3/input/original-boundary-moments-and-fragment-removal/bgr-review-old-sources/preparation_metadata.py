"""Own finite file/JSON/hash metadata for this pure-source preparation only.

Written afresh by /root/blc_adoption_recovery. Read this saved file in full
before execution. No received code, mathematical computation or network I/O.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

BASE = Path("/workspace/scratch/028fc82c1e64")
OUT = BASE / "oct13-bgr-review-source-preparation"
OSF = BASE / "oct13-peer336-osf-source-intake"
FPM = BASE / "oct12-original-first-power-mixed-cost-route"
RPF_SCOPE = BASE / "oct12-response-restoration-review-preparation/source-reading-scope.json"
FIELDS = ("bytes", "LF", "CR", "final_LF", "sha256", "git_blob")
OSF_NAMES = (
    "OSF-main.md", "OSF-review.md", "OSF-acceptance.md",
    "OSF-author-ledger.md", "OSF-review-ledger.md", "OSF-root-reception.md",
    "OSF-author-receipt.json", "OSF-author-manifest.json",
    "OSF-review-receipt.json", "OSF-acceptance-identity.json",
)
RETAIN_FPM = {
    "GRM-main", "GRM-review", "GRM-author-acceptance",
    "CMU-main", "CMU-review", "CMU-author-acceptance",
    "SSG-main", "SSG-review", "SP-main", "SP-review",
}
RETAIN_RPF = {"RPF-main", "RPF-review", "RPF-author-acceptance"}


def now():
    return datetime.now(timezone.utc).isoformat()


def identity(path):
    raw = Path(path).read_bytes()
    return {
        "bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
        "final_LF": raw.endswith(b"\n"),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
        ).hexdigest(),
    }


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def add_new(relative, raw):
    path = OUT / relative
    assert path.resolve().is_relative_to(OUT.resolve())
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(raw)


def save_json(relative, value):
    add_new(relative, (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


def require_fields(path, expected, label, checks):
    actual = identity(path)
    tested = [field for field in FIELDS if field in expected]
    if "terminal_LF" in expected:
        assert actual["final_LF"] == expected["terminal_LF"], label
        tested.append("terminal_LF")
    for field in tested:
        if field != "terminal_LF":
            assert actual[field] == expected[field], (label, field)
    checks.append({"label": label, "path": str(path), "fields": tested})
    return actual


def intake():
    checks = []
    copied = []
    freeze_path = OSF / "intake-freeze.json"
    frozen = read_json(freeze_path)
    assert frozen["fixed_ref"] == "6069f7595c7159faa5e6ecb01a9dc85e15da49ba"
    declared = {row["relative_path"]: row for row in frozen["members"]}
    for name in OSF_NAMES:
        relative = "sources/" + name
        origin = OSF / relative
        actual = require_fields(origin, declared[relative], "OSF source " + name, checks)
        add_new(relative, origin.read_bytes())
        assert (OUT / relative).read_bytes() == origin.read_bytes()
        copied.append({"origin": str(origin), "local": relative, "identity": actual})
    prior_acq = OSF / "remote-source-acquisition.json"
    actual = require_fields(prior_acq, declared[prior_acq.name], "OSF acquisition", checks)
    add_new("navigation/OSF-prior-acquisition.json", prior_acq.read_bytes())
    copied.append({"origin": str(prior_acq), "local": "navigation/OSF-prior-acquisition.json", "identity": actual})
    add_new("navigation/OSF-intake-freeze.json", freeze_path.read_bytes())
    copied.append({"origin": str(freeze_path), "local": "navigation/OSF-intake-freeze.json", "identity": identity(freeze_path)})
    for row in copied:
        assert (OUT / row["local"]).read_bytes() == Path(row["origin"]).read_bytes()

    acquired = read_json(OUT / "remote-acquisition.json")
    formation = read_json(OUT / "navigation/batch38-review-and-formation.json")
    published = {}
    for manuscript in formation["manuscripts"]:
        for row in manuscript["direct"]:
            published[row["destination"]] = row["identity"]
    remote = []
    prefix = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/"
    for row in acquired["requests"]:
        path = OUT / row["local"]
        assert row["request"]["ref"] == acquired["fixed_B38_ref"]
        actual = require_fields(path, {"git_blob": row["returned"]["git_blob"]}, "fresh GET " + row["local"], checks)
        remote_path = row["request"]["path"]
        assert remote_path.startswith(prefix)
        short = remote_path[len(prefix):]
        if short in published:
            require_fields(path, published[short], "B38 publication " + short, checks)
        remote.append({"local": row["local"], "identity": actual,
                       "publication_fields_checked": [k for k in FIELDS if k in published.get(short, {})]})

    retained = []
    own_fpm = read_json(FPM / "source-identities.json")
    assert own_fpm["actor"] == "/root/blc_adoption_recovery"
    for row in own_fpm["objects"]:
        if row["id"] in RETAIN_FPM:
            path = Path(row["path"])
            actual = require_fields(path, row["identity"], "own prior " + row["id"], checks)
            retained.append({"id": row["id"], "path": str(path), "identity": actual,
                             "reading_mode": "Same actor exact prior whole reading retained; current metadata only",
                             "evidence": str(FPM / "source-reading-and-contracts.md")})
    own_rpf = read_json(RPF_SCOPE)
    assert own_rpf["actor"] == "/root/blc_adoption_recovery"
    for row in own_rpf["old_sources"]:
        if row["label"] in RETAIN_RPF:
            path = Path(row["path"])
            actual = require_fields(path, row["identity"], "own prior " + row["label"], checks)
            retained.append({"id": row["label"], "path": str(path), "identity": actual,
                             "reading_mode": "Same actor exact prior whole reading retained",
                             "prior_actual_reading": row["reading"], "evidence": str(RPF_SCOPE)})
    assert len(retained) == len(RETAIN_FPM) + len(RETAIN_RPF)
    evidence = [{"path": str(path), "identity": identity(path)} for path in (
        FPM / "source-reading-and-contracts.md", FPM / "source-identities.json", RPF_SCOPE
    )]
    targets = []
    for label in ("OSF", "PB", "OWC"):
        main = identity(OUT / ("sources/" + label + "-main.md"))
        review = identity(OUT / ("sources/" + label + "-review.md"))
        report = (OUT / ("sources/" + label + "-review.md")).read_text(encoding="utf-8")
        acceptance = (OUT / ("sources/" + label + "-acceptance.md")).read_text(encoding="utf-8")
        for field in ("sha256", "git_blob"):
            assert main[field] in report
            assert main[field] in acceptance
            assert review[field] in acceptance
        targets.append({"label": label, "main_in_review_fields": ["sha256", "git_blob"],
                        "main_and_review_in_actual_acceptance_fields": ["sha256", "git_blob"]})
    save_json("source-bindings.json", {
        "schema": "bgr-pure-old-source-direct-bindings-v1", "actor": "/root/blc_adoption_recovery",
        "checked_at_utc": now(), "OSF_exact_copies": copied, "fresh_fixed_B38_objects": remote,
        "own_retained_complete_sources": retained, "own_reading_evidence": evidence,
        "literal_complete_main_review_acceptance_targets": targets,
        "checks": checks, "identity_field_comparisons": sum(len(x["fields"]) for x in checks),
        "copy_equalities": len(copied), "pair_target_literals": 18, "differences": [],
        "scope": "Only selected direct objects, no recursive guard replay or semantic inheritance; old receipt fields remain historical.",
    })
    print(json.dumps({"mode": "intake", "UTC": now(), "checks": len(checks),
                      "identity_field_comparisons": sum(len(x["fields"]) for x in checks),
                      "copies": len(copied), "remote_objects": len(remote),
                      "retained_sources": len(retained), "pair_target_literals": 18, "differences": 0}))


def seal():
    bindings = read_json(OUT / "source-bindings.json")
    for row in bindings["OSF_exact_copies"]:
        assert identity(row["origin"]) == row["identity"]
        assert identity(OUT / row["local"]) == row["identity"]
    for row in bindings["fresh_fixed_B38_objects"]:
        assert identity(OUT / row["local"]) == row["identity"]
    for row in bindings["own_retained_complete_sources"] + bindings["own_reading_evidence"]:
        assert identity(row["path"]) == row["identity"]
    members = [{"path": str(path), "identity": identity(path)}
               for path in sorted(OUT.rglob("*")) if path.is_file()]
    assert all(not x["path"].endswith("/preparation-freeze.json") for x in members)
    save_json("preparation-freeze.json", {
        "schema": "bgr-pure-old-source-preparation-freeze-v1",
        "actor": "/root/blc_adoption_recovery", "unit": "Ising 3.3.3",
        "formed_at_utc": now(), "role": "Pure old-source preparation, not any candidate review",
        "new_formulas": 0, "candidate_opinions": 0, "independent_votes": 0,
        "bound_objects": members, "resident_files_including_freeze": len(members) + 1,
        "source_bindings": "source-bindings.json", "differences_before_freeze": 0,
        "reading": "Actual complete old-source and own-record readings are in reading-and-roles.md; no source actor's reading inherited.",
        "source_history": "Initial unreviewed statuses, source corrections, later actual author receptions remain in unchanged original bytes.",
        "handoff": "Full saved freeze readback and an independent postfreeze comparison follow, reported externally without editing this file.",
        "original_problem": "OPEN",
    })
    print(json.dumps({"mode": "seal", "UTC": now(), "members": len(members),
                      "files_including_freeze": len(members) + 1,
                      "freeze_identity": identity(OUT / "preparation-freeze.json")}))


def check():
    freeze_path = OUT / "preparation-freeze.json"
    frozen = read_json(freeze_path)
    for row in frozen["bound_objects"]:
        assert identity(row["path"]) == row["identity"]
    actual = {str(path) for path in OUT.rglob("*") if path.is_file()}
    expected = {row["path"] for row in frozen["bound_objects"]} | {str(freeze_path)}
    assert actual == expected
    print(json.dumps({"mode": "postfreeze", "UTC": now(), "members": len(expected) - 1,
                      "identity_field_comparisons": 6 * (len(expected) - 1),
                      "exact_resident_files": len(actual), "differences": 0,
                      "freeze_identity": identity(freeze_path)}))


if __name__ == "__main__":
    modes = {"intake": intake, "seal": seal, "check": check}
    assert len(sys.argv) == 2 and sys.argv[1] in modes
    modes[sys.argv[1]]()
