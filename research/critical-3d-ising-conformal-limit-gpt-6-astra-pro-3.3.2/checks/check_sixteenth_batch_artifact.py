#!/usr/bin/env python3
"""Verify frozen batch-16 file identities; this is not a mathematical checker."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from urllib.parse import unquote, urlsplit
from pathlib import Path


def fingerprint(raw: bytes) -> dict:
    return {
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
        ).hexdigest(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", default="checks/batch16-artifact-report.json",
        help="Report path relative to the unit, or an absolute output path.",
    )
    args = parser.parse_args()
    unit = Path(__file__).resolve().parents[1]
    manifest_path = unit / "input/sixteenth-batch-sources.json"
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    own_prefix = manifest["own_repository_prefix"]
    failures = []
    artifacts = []
    declared_paths = set()

    def within_unit(relative: str) -> Path:
        candidate = (unit / relative).resolve()
        if not candidate.is_relative_to(unit):
            raise ValueError("Artifact leaves the declared unit: " + relative)
        return candidate

    for record in manifest["artifacts"]:
        relative = record["canonical_path"]
        if relative in declared_paths:
            failures.append({"path": relative, "reason": "duplicate artifact path"})
        declared_paths.add(relative)
        path = within_unit(relative)
        if not path.is_file():
            failures.append({"path": relative, "reason": "missing artifact"})
            continue
        raw = path.read_bytes()
        actual = fingerprint(raw)
        match = all(actual[key] == record[key] for key in actual)
        artifacts.append({"path": relative, **actual, "match": match})
        if not match:
            failures.append({"path": relative, "reason": "fingerprint mismatch"})
        if path.suffix in {".md", ".json", ".py"}:
            controls = [
                offset for offset, byte in enumerate(raw)
                if byte < 32 and byte not in {9, 10}
            ]
            if controls:
                failures.append({
                    "path": relative, "reason": "unexpected control byte",
                    "offsets": controls,
                })
        if path.suffix == ".json":
            try:
                json.loads(raw)
            except (ValueError, UnicodeDecodeError) as exc:
                failures.append({
                    "path": relative, "reason": "invalid JSON", "detail": str(exc),
                })

    baseline_path = within_unit(manifest["own_baseline_record"])
    baseline = json.loads(baseline_path.read_bytes())
    modified = set(manifest["modified_existing_paths"])
    baseline_paths = set()
    preserved = []
    for repository_path, entry in baseline.items():
        if not repository_path.startswith(own_prefix):
            raise ValueError("Baseline includes a path outside the own unit.")
        relative = repository_path[len(own_prefix):]
        baseline_paths.add(relative)
        if relative in modified:
            if relative not in declared_paths:
                failures.append({
                    "path": relative,
                    "reason": "changed baseline file lacks a final artifact record",
                })
            continue
        path = within_unit(relative)
        if not path.is_file():
            failures.append({"path": relative, "reason": "missing baseline file"})
            continue
        actual = fingerprint(path.read_bytes())
        match = actual["git_blob"] == entry["sha"]
        preserved.append({"path": relative, "git_blob": actual["git_blob"], "match": match})
        if not match:
            failures.append({"path": relative, "reason": "unchanged baseline differs"})

    for relative in modified:
        if relative not in baseline_paths:
            failures.append({
                "path": relative, "reason": "declared modification was not in baseline",
            })

    excluded = {
        "input/sixteenth-batch-sources.json",
        "checks/batch16-artifact-report.json",
    }
    expected = baseline_paths | declared_paths | excluded
    present = {
        path.relative_to(unit).as_posix()
        for path in unit.rglob("*") if path.is_file()
    }
    unexpected = sorted(present - expected)
    for relative in unexpected:
        failures.append({"path": relative, "reason": "undeclared file in frozen unit"})


    peer_checks = []
    for record in manifest["peer_source_archive"]:
        path = within_unit(record["canonical_path"])
        actual = fingerprint(path.read_bytes())
        matched = all(actual[key] == record[key] for key in actual)
        peer_checks.append({"source_path": record["source_repository_path"],
                            "archive_path": record["canonical_path"], "match": matched})
        if not matched:
            failures.append({"path": record["canonical_path"], "reason": "peer archive differs from source object"})

    link_checks = []
    for record in manifest["artifacts"]:
        if not record.get("check_local_links", False):
            continue
        origin = within_unit(record["canonical_path"])
        for target in re.findall(r"(?<!!)\[[^\]\n]*\]\(([^)\s]+)\)", origin.read_text()):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = (origin.parent / unquote(parsed.path)).resolve()
            valid = destination.is_relative_to(unit) and (destination.is_file() or destination.is_dir())
            link_checks.append({"path": record["canonical_path"], "target": target, "exists_within_unit": valid})
            if not valid:
                failures.append({"path": record["canonical_path"], "target": target, "reason": "unresolved own-unit relative link"})

    report = {
        "schema": "ising-3.3.2-batch16-artifact-identity-v1",
        "research_date": "2026-10-06",
        "verification_kind": "file identity and declared local write scope only",
        "mathematical_checker": False,
        "mathematical_truth_certified": False,
        "original_problem_status": manifest["original_problem_status"],
        "manifest": {
            "path": "input/sixteenth-batch-sources.json",
            **fingerprint(manifest_bytes),
        },
        "script": {
            "path": "checks/check_sixteenth_batch_artifact.py",
            **fingerprint(Path(__file__).read_bytes()),
        },
        "peer_source_checks": peer_checks,
        "local_link_checks": link_checks,
        "artifact_count": len(artifacts),
        "baseline_count": len(baseline),
        "unchanged_baseline_count": len(preserved),
        "modified_baseline_count": len(modified),
        "self_hash_exclusions": sorted(excluded),
        "exclusion_reason": "The manifest and generated report have no recursive artifact hashes.",
        "artifacts": artifacts,
        "preserved_baseline": preserved,
        "undeclared_files": unexpected,
        "failures": failures,
        "all_matched": not failures,
    }
    output = Path(args.output)
    if not output.is_absolute():
        output = unit / output
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({
        "all_matched": report["all_matched"],
        "artifact_count": len(artifacts),
        "unchanged_baseline_count": len(preserved),
        "modified_baseline_count": len(modified),
        "failure_count": len(failures),
        "report": str(output),
        "mathematical_checker": False,
    }, ensure_ascii=False))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())

