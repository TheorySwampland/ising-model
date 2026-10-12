"""Root-authored metadata only: exact source copies and an additive MGC freeze."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
KEYS = ("bytes", "LF", "CR", "sha256", "git_blob")

def now():
    return datetime.now(timezone.utc).isoformat()

def ident(path):
    b = Path(path).read_bytes()
    b.decode("utf-8")
    return {"bytes": len(b), "LF": b.count(b"\n"), "CR": b.count(b"\r"),
            "final_LF": b.endswith(b"\n"), "sha256": hashlib.sha256(b).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest()}

def save_new(path, obj):
    with Path(path).open("x", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

def check_bound(path, expected):
    path = Path(path)
    assert ident(path)["sha256"] == expected, str(path)
    d = json.loads(path.read_text())
    rows = d.get("bound_objects", d.get("bound_files", d.get("files")))
    assert isinstance(rows, list)
    for row in rows:
        p = Path(row["path"])
        if not p.is_absolute():
            p = path.parent / p
        a = ident(p)
        assert all(a[k] == row[k] for k in KEYS), str(p)
    return {"manifest": str(path), **ident(path), "bound_objects_checked": len(rows),
            "mismatches": 0, "scope": "Bytes only; no received code execution or semantic-reading claim."}

def receive():
    cfg = json.loads((BASE / "source-copy-config.json").read_text())
    prior = [
        ("oct11-selected-spin-route/next-four-component-pool/ppd-freeze.json", "ddf9978fccdf7dbe83e4b8fca623f6dde19aa53da9b92692bac8e0624b8855a8"),
        ("oct11-root-continuation/current-certificate-moment-extension/candidate-freeze.json", "b1b391a65894ba51647f2bceeda66cc4818e8a095812f3c4a04e5376814b1d88"),
        ("oct11-source-response-route/mce-review/review-freeze.json", "8ae2245503578a83cae17af0d1c8b7455edfea45b36b23517b0a70d6ec962259"),
        ("oct11-main-frontier-audit/fcc-review/review-freeze.json", "6d7914c52cb99a86d88768ea86bb82194520a5d32a8961341032def6f766c9b3")
    ]
    workspace = BASE.parents[1]
    checked = [check_bound(workspace / p, h) for p, h in prior]
    (BASE / "sources").mkdir(exist_ok=False)
    records = []
    leaves = cfg["published_identity_tree"]["leaves"]
    used = set()
    for src in cfg["sources"]:
        old = Path(src["source_path"])
        dst = BASE / src["destination"]
        a = ident(old)
        with dst.open("xb") as f:
            f.write(old.read_bytes())
        assert ident(dst) == a
        matches = [v for v in leaves if v["sha"] == a["git_blob"]]
        for v in matches:
            used.add(v["path"])
        records.append({**src, **a, "copy_matches_original": True,
                        "published_work_matches_at_fixed_616b36": matches,
                        "received_helper_execution": False})
    cfg["published_identity_tree"]["leaves"] = [v for v in leaves if v["path"] in used]
    cfg["published_identity_tree"]["scope"] = "Only matching published work leaves retained from root's actual whole own-tree GET; not new remote GETs."
    (BASE / "source-copy-config.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")
    result = {"unit": "Ising 3.3.3", "author": "/root", "candidate": "MGC-v1",
              "received_at_utc": now(), "source_count": len(records), "sources": records,
              "prior_freeze_byte_checks": checked, "new_remote_GETs": 0,
              "current_PPD_independent_review": "Pending; no final report received by root.",
              "MCE_source_status": "Actual whole nonauthor review and root acceptance received; MFB published616b36, receipt94495.",
              "new_proof_or_review_vote_from_copying": False, "mathematical_program": False,
              "received_helper_execution": False, "original_problem": "OPEN"}
    save_new(BASE / "source-manifest.json", result)
    print(json.dumps({"phase": "receive", "sources": len(records), "source_mismatches": 0,
                      "prior_bound_checked": sum(x["bound_objects_checked"] for x in checked),
                      "prior_mismatches": 0, "manifest": ident(BASE / "source-manifest.json")}))

def preflight():
    d = json.loads((BASE / "source-manifest.json").read_text())
    for row in d["sources"]:
        for p in (row["source_path"], BASE / row["destination"]):
            a = ident(p)
            assert all(a[k] == row[k] for k in KEYS), str(p)
    main = BASE / "uniform-pool-response-mass-gate-and-density-cost.md"
    t = main.read_text()
    for n in range(1, 28):
        assert t.count("\\tag{MGC" + str(n) + "}") == 1
    assert not any(ord(c) < 32 and c not in "\n\t\r" for c in t)
    result = {"phase": "preflight", "checked_at_utc": now(), "source_copies": len(d["sources"]),
              "source_mismatches": 0, "numbered_tags": 27, "main": ident(main),
              "mathematical_program": False, "scope": "Text and identity checks only."}
    print(json.dumps(result))
    return result

def freeze():
    preflight()
    assert not (BASE / "candidate-freeze.json").exists()
    rows = [{"path": str(p.relative_to(BASE)), **ident(p)}
            for p in sorted(BASE.rglob("*")) if p.is_file()]
    d = {"unit": "Ising 3.3.3", "candidate": "MGC-v1", "author": "/root",
         "frozen_at_utc": now(), "status": "Author candidate; complete nonauthor review pending.",
         "PPD_source_review_status_at_author_freeze": "Pending; no final independent report received by root.",
         "main": "uniform-pool-response-mass-gate-and-density-cost.md",
         "formula_tags": ["MGC" + str(n) for n in range(1, 28)],
         "bound_count": len(rows), "bound_files": rows, "original_problem": "OPEN",
         "mathematical_program": False, "received_helper_execution": False}
    save_new(BASE / "candidate-freeze.json", d)
    print(json.dumps({"phase": "freeze", "manifest": ident(BASE / "candidate-freeze.json"),
                      "bound_count": len(rows), "frozen_at_utc": d["frozen_at_utc"]}))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("receive", "preflight", "freeze"))
    args = parser.parse_args()
    {"receive": receive, "preflight": preflight, "freeze": freeze}[args.phase]()
