"""Self-written intake register/freeze administration; no mathematical computation."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FULL = set("""agents f5-main ftd-main qec-main plf-main f5-review ftd-review qec-review plf-review p70-report p70-route lac-main lac-review lqe-main lqe-review defect-main defect-review defect-review-2 ctp-main ctp-review ctp-acceptance c4d-main c4d-review c4d-acceptance fqe-main fqe-review ftd-author-source-ledger f5-author-source-ledger qec-author-source-ledger plf-author-source-ledger ftd-author-acceptance f5-author-acceptance qec-author-acceptance plf-author-acceptance fqe-author-acceptance blc-main blc-review""".split())


def ident(data):
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


def write_new(name, value):
    with (ROOT / name).open("x", encoding="utf-8", newline="") as stream:
        stream.write(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def build():
    first = json.loads((ROOT / "metadata/source-identity-verification.json").read_bytes())
    second = json.loads((ROOT / "metadata/completion-verification.json").read_bytes())
    records = first["source_records"] + second["records"]
    entry = ROOT / "sources/later-entry.md"
    entry_identity = ident(entry.read_bytes())
    assert entry_identity["git_blob"] == "5a3b5bf646cab466efe7c62088b298d9a270a4b4"
    records.append({"id": "later-entry", "path": str(entry), "identity": entry_identity,
                    "fixed_commit": "8349ed84188ebcb93e17beaa57fd9a6627b8887b",
                    "repository_path": "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/ENTRY.md",
                    "mode": "Current complete fixed-ref UTF-8 GET; only LF1-80 and heading index semantically read"})
    ids = [x["id"] for x in records]
    assert len(ids) == len(set(ids))
    assert FULL.issubset(set(ids))
    for row in records:
        actual = ident(Path(row["path"]).read_bytes())
        assert actual == row["identity"], row["id"]
        row["this_actor_complete_semantic_read"] = row["id"] in FULL
        if row["id"] in FULL:
            row["this_actor_read_scope"] = "Entire body, including unnumbered text; current actor reading only"
        elif row["id"] == "later-entry":
            row["this_actor_read_scope"] = "LF1-80 and complete heading index; P72 proofs navigation only"
        elif row["id"] == "entry":
            row["this_actor_read_scope"] = "P70 exact transport/identity only; full entry not semantically read"
        elif row["id"] in ("fqe-author-source-ledger", "fqe-source-ledger", "fqe-adoption"):
            row["this_actor_read_scope"] = "Selected source/role/formation fields only; exact selections in metadata/fqe-selected-provenance.json and intake report"
        else:
            row["this_actor_read_scope"] = "Administrative identity/selected formation data only; no complete semantic read claim"
        try:
            row["local_relative_path"] = str(Path(row["path"]).relative_to(ROOT))
        except ValueError:
            row["external_read_only"] = True
    value = {"schema": "Ising-3.3.3-P70-and-later-FQE-current-actor-source-register-v1",
             "actor": "/root/p70_source_recovery", "unit": "Ising 3.3.3",
             "created_utc": datetime.now(timezone.utc).isoformat(),
             "P70_fixed_ref": "dd3ed35a005473b28f42ae94e23318e3863e9a19",
             "later_fixed_ref": "8349ed84188ebcb93e17beaa57fd9a6627b8887b",
             "complete_body_count": len(FULL),
             "complete_body_LF": sum(x["identity"]["LF"] for x in records if x["id"] in FULL),
             "reading_is_not_inherited": True, "new_independent_review_votes": 0,
             "source_rows": records,
             "boundaries": "No mathematical program, source code execution, peer mutation or remote write. Metadata verification is not semantic reading or an independent review."}
    write_new("source-register.json", value)
    print(json.dumps({k: value[k] for k in ("complete_body_count", "complete_body_LF", "created_utc")}))


def freeze():
    register = json.loads((ROOT / "source-register.json").read_bytes())
    for row in register["source_rows"]:
        assert ident(Path(row["path"]).read_bytes()) == row["identity"], row["id"]
    resident = []
    for path in sorted(ROOT.rglob("*")):
        if path.is_file() and path.name != "intake-freeze.json":
            resident.append({"path": str(path.relative_to(ROOT)), **ident(path.read_bytes())})
    value = {"schema": "Ising-3.3.3-P70-source-intake-freeze-v1", "actor": "/root/p70_source_recovery",
             "unit": "Ising 3.3.3", "frozen_utc": datetime.now(timezone.utc).isoformat(),
             "state": "Source intake and explicitly unreviewed interface analysis complete; no new peer vote",
             "author_self_read_before_freeze": ["intake-report.md", "source-reading-and-scope.md", "execution-record.md",
                                               "source_admin.py", "source_completion_admin.py", "finalize_intake_admin.py"],
             "register_read_scope": "Every identity row, completed-body flag and scope field inspected after actual body readings",
             "source_rows_rechecked": len(register["source_rows"]), "source_differences": 0,
             "resident_file_count": len(resident), "resident_files": resident,
             "external_read_only_bindings": [x for x in register["source_rows"] if x.get("external_read_only")],
             "after_creation": "The freeze itself still requires full current-actor reading before handoff; no future read is pre-recorded.",
             "original_problem": "OPEN"}
    write_new("intake-freeze.json", value)
    print(json.dumps({"frozen_utc": value["frozen_utc"], "resident_files": len(resident),
                      "source_rows_rechecked": value["source_rows_rechecked"], "identity": ident((ROOT / "intake-freeze.json").read_bytes())}))


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build()
    elif sys.argv[1] == "freeze":
        freeze()
    else:
        raise ValueError("unknown metadata-only mode")

