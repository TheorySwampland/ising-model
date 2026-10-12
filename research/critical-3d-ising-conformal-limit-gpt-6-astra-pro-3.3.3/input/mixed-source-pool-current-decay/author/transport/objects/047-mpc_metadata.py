"""Self-authored MPC byte/source/freeze administration; no mathematical calculation."""
from pathlib import Path
import argparse
import datetime
import hashlib
import json
import re

BASE = Path(__file__).resolve().parent
OWN = BASE.parent
WORKSPACE = OWN.parent

def meta(path):
    data = path.read_bytes()
    data.decode("utf-8")
    return {"bytes": len(data), "LF": data.count(b"\n"), "CR": data.count(b"\r"),
            "final_LF": data.endswith(b"\n"), "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()}

def write_new(path, obj):
    if path.exists():
        raise RuntimeError("Refusing to overwrite existing metadata: " + str(path))
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def sources():
    records = []
    errors = []
    configs = [
        ("source-acquisition.json", "source_records"),
        ("extra-source-acquisition.json", "records"),
        ("peer335-source-acquisition.json", "records"),
        ("growth-source-acquisition.json", "sources"),
        ("susceptibility-source-acquisition.json", "records"),
    ]
    for filename, key in configs:
        body = json.loads((BASE / filename).read_text(encoding="utf-8"))
        for item in body[key]:
            local = item.get("local") or "sources/" + item["name"]
            path = BASE / local
            actual = meta(path)
            wanted = item["blob"]
            if actual["git_blob"] != wanted:
                errors.append({"path": str(path), "expected_blob": wanted, "actual_blob": actual["git_blob"]})
            expected_lf = item.get("LF", item.get("lf", item.get("content_lf")))
            if expected_lf is not None and expected_lf != actual["LF"]:
                errors.append({"path": str(path), "expected_LF": expected_lf, "actual_LF": actual["LF"]})
            unread = "all-strength-even-quadratic-prediction" in local
            instruction = local.endswith("AGENTS.md") or local.endswith("own-problem.md")
            records.append({
                "category": "fixed-ref-new-acquisition", "local_path": str(path),
                "repository_path": item["path"],
                "repository_ref": item.get("ref", body.get("fixed_ref")),
                "expected_blob": wanted, **actual,
                "actual_read_scope": "acquired only; not read; unused" if unread else "full body personally read",
                "mathematical_body": not instruction, "full_mathematical_read_this_phase": not unread and not instruction,
                "source_record": filename
            })
    prep = json.loads((OWN / "preparation-freeze.json").read_text(encoding="utf-8"))
    adopted = {
        "peer336/work/current-fk-completion.md",
        "peer336/msg/current-fk-completion-review.md",
        "peer336/work/current-color-source.md",
        "peer336/msg/current-color-source-review.md",
        "work/natural-fk-input-and-original-prefix-kernel.md",
        "work/review-natural-fk-input-and-original-prefix-kernel.md",
        "work/terminal-full-pool-contact-and-prediction.md",
        "work/review-terminal-full-pool-contact-and-prediction.md",
        "work/minimal-source-hit-lift-of-the-original-late-chi.md",
        "work/review-minimal-source-hit-lift-of-the-original-late-chi.md",
        "peer331/work/ns-predictable-prefix-information.md",
    }
    seen = set()
    for item in prep["sources"]:
        if item["path"] not in adopted:
            continue
        seen.add(item["path"])
        path = OWN / "sources" / item["path"]
        actual = meta(path)
        for key in ("sha256", "git_blob", "LF", "bytes"):
            if actual[key] != item[key]:
                errors.append({"path": str(path), "key": key, "expected": item[key], "actual": actual[key]})
        records.append({
            "category": "retained-old-source", "local_path": str(path),
            "repository_path": item.get("repo_path"),
            "repository_ref": prep["fixed_ref"], "source_url": item.get("url"),
            "expected_blob": item["git_blob"], **actual,
            "actual_read_scope": "full in earlier own preparation" if item.get("full_mathematical_read") else "earlier selected reading only",
            "full_mathematical_read_this_phase": False,
            "fresh_reread": "main LF185-330 and Section5; review LF105-226, separately after clipping" if "current-fk-completion" in item["path"] else "see prose ledger",
        })
    if seen != adopted:
        errors.append({"missing_old_manifest_entries": sorted(adopted - seen)})

    inputs = [
        (OWN / "selected-physical-spins-and-gaussian-observations.md", "0185ae2de1b1912e6e31cd94478f29e953dbf7882b41208f8f99ba2182b8474a", "SSG accepted exact author source, sole author selected_spin_route"),
        (OWN / "contribution-and-execution-ledger.md", None, "SSG exact attribution ledger; full 36 LF reread"),
        (OWN / "candidate-freeze.json", "4d6dc803306d6cfb89b36951f99f6a196eaf8199b1819e59dc97fcd43b95e4aa", "SSG immutable author freeze"),
        (OWN / "preparation-freeze.json", "5d97b7bb72a6f7d739c57ed82dd6a694e37040b1abd37eb71e6e2b7668026630", "SSG immutable old-source preparation"),
        (WORKSPACE / "oct11-source-response-route/ssg-review/complete-independent-review.md", "3b92cd170dcd642d126bf001fb3acae5c2e4d08d86e67019bb0a1c12975c1088", "SSG complete earlier review, personally full read; not MPC vote"),
        (OWN / "next-selected-moment/component-square-and-ordinary-bubble.md", "a43f54041f3ae6dce1c558428191dee03e308fc5448477897fbebb45506367c3", "CMS exact shared-author source; complete 233 LF reread this phase"),
        (OWN / "next-selected-moment/cms-freeze.json", "c3bca6df4a40f6b659123d8dea4921503a2633c237ecd11ac41de848f3500711", "CMS immutable author freeze"),
        (WORKSPACE / "oct11-source-response-route/cms-review/complete-independent-review.md", "56f5cf1684a9a3ab1e0cfc35e7759b2d7086f75e674bac5aae387470b77139ee", "CMS complete earlier review, personally full read; not MPC vote"),
        (OWN / "next-native-comparison/fresh-terminal-gaussian-strength-and-natural-comparison.md", "707bf1b93b90d301531f4081e579901fc17a5c38d15e57fa54f199bb500232e4", "TPG-v1 same-observation contextual statement; not proof premise; review/revision separate"),
        (OWN / "next-native-comparison/tpg-freeze.json", "63b894da36d746e8d6fee4589d86957e8a43ab823ee51ae43bdac33ff580c8d2", "TPG-v1 immutable author freeze, unchanged"),
        (OWN / "next-selected-moment/next-quantitative-small-ball/quantitative-lee-yang-small-ball-and-selected-moment.md", "68476a3be63fcea85c0e18fc28e4d5d09c59c5e5934cffed9f17b6a9f982a2b2", "QAC compatibility context only; not MPC proof premise"),
        (WORKSPACE / "oct11-main-frontier-audit/antic-review/qac-complete-independent-review.md", "b2a84cf62bb66f10856a4816f9a96a10c13f1c86a40095ee200ae1242a955c15", "QAC complete earlier review, personally full read; not MPC vote"),
    ]
    # Bind SSG attribution directly to its original immutable author manifest.
    old_ssg = json.loads((OWN / "candidate-freeze.json").read_text(encoding="utf-8"))
    def dictionaries(value):
        if isinstance(value, dict):
            yield value
            for nested in value.values():
                yield from dictionaries(nested)
        elif isinstance(value, list):
            for nested in value:
                yield from dictionaries(nested)
    ssg_ledger_matches = [item for item in dictionaries(old_ssg)
                          if str(item.get("path", "")).endswith("contribution-and-execution-ledger.md")
                          and "sha256" in item]
    if len(ssg_ledger_matches) != 1:
        errors.append({"SSG_frozen_ledger_matches": len(ssg_ledger_matches)})
    for path, expected_sha, role in inputs:
        if path.name == "contribution-and-execution-ledger.md" and len(ssg_ledger_matches) == 1:
            expected_sha = ssg_ledger_matches[0]["sha256"]
        actual = meta(path)
        if expected_sha is not None and expected_sha != actual["sha256"]:
            errors.append({"path": str(path), "expected_sha256": expected_sha, "actual_sha256": actual["sha256"]})
        records.append({"category": "unchanged-prior-frozen-input-or-context", "local_path": str(path),
                        "role": role, "expected_sha256": expected_sha, **actual,
                        "full_mathematical_read_this_phase": False})
    full_new = [x for x in records if x.get("full_mathematical_read_this_phase")]
    if len(full_new) != 14 or sum(x["LF"] for x in full_new) != 3038:
        errors.append({"unexpected_full_new_read_metadata": {"bodies": len(full_new), "LF": sum(x["LF"] for x in full_new)}})
    if errors:
        raise RuntimeError(json.dumps(errors, ensure_ascii=False, indent=2))
    doc = {"version": "MPC-v1-source-manifest", "author": "/root/selected_spin_route",
           "checked_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
           "fixed_new_ref": "f6a7a55ef8675b83486f9123b1b1ed530279616f",
           "root_only_publication": True, "independent_review_verdicts": [],
           "new_full_mathematical_bodies": len(full_new), "new_full_mathematical_LF": sum(x["LF"] for x in full_new),
           "verified_source_or_context_objects": len(records), "mismatches": [], "records": records}
    write_new(BASE / "mpc-source-manifest.json", doc)
    print(json.dumps({"source_objects": len(records), "new_full_bodies": len(full_new),
                      "new_full_LF": sum(x["LF"] for x in full_new), "mismatches": 0}))

def freeze():
    src = json.loads((BASE / "mpc-source-manifest.json").read_text(encoding="utf-8"))
    unique = {}
    for r in src["records"]:
        unique[r["local_path"]] = r
    new_paths = [
        BASE / "mixed-source-pool-prediction-and-current-certificate-decay.md",
        BASE / "mpc-source-reading-and-contributions.md",
        BASE / "mpc-complete-independent-review-request.md",
        BASE / "mpc-source-manifest.json", BASE / "mpc-author-readback-record.md",
        BASE / "mpc_metadata.py",
        *[BASE / name for name in ["source-acquisition.json", "extra-source-acquisition.json",
                                  "peer335-source-acquisition.json", "growth-source-acquisition.json",
                                  "susceptibility-source-acquisition.json"]],
    ]
    for path in new_paths:
        unique[str(path)] = {"local_path": str(path), "category": "current-author-file", **meta(path)}
    verified = []
    errors = []
    for path_name, record in unique.items():
        actual = meta(Path(path_name))
        for key in ("sha256", "git_blob", "bytes", "LF", "CR", "final_LF"):
            if record.get(key) != actual[key]:
                errors.append({"path": path_name, "key": key, "expected": record.get(key), "actual": actual[key]})
        verified.append({"path": path_name, "category": record["category"], **actual})
    main = BASE / "mixed-source-pool-prediction-and-current-certificate-decay.md"
    tags = re.findall(r"\\tag\{(MPC\d+)\}", main.read_text(encoding="utf-8"))
    if tags != ["MPC" + str(i) for i in range(1, 37)]:
        errors.append({"formula_tag_sequence": tags})
    if errors:
        raise RuntimeError(json.dumps(errors, ensure_ascii=False, indent=2))
    output = {"version": "MPC-v1", "author": "/root/selected_spin_route", "status": "author-frozen; complete independent review requested; no verdict",
              "frozen_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "root_only_publication": True, "original_problem_status": "OPEN",
              "main": {"path": str(main), **meta(main)}, "formula_tags": tags,
              "complete_independent_review_groups": 10, "review_verdicts": [],
              "bound_count": len(verified), "verified_mismatches": [], "bound_objects": verified}
    write_new(BASE / "mpc-freeze.json", output)
    print(json.dumps({"freeze": meta(BASE / "mpc-freeze.json"), "main": meta(main),
                      "bound_count": len(verified), "mismatches": 0}, ensure_ascii=False))

parser = argparse.ArgumentParser()
parser.add_argument("operation", choices=["sources", "freeze"])
args = parser.parse_args()
sources() if args.operation == "sources" else freeze()
