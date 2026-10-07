#!/usr/bin/env python3
"""Audit batch-17 file identities and write scope; never execute mathematics."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import stat
import tempfile
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit


SCHEMA = "ising-3.3.2-batch17-artifact-identity-v1"
OWN_PREFIX = "research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/"
MANIFEST_REL = "input/seventeenth-batch-sources.json"
DEFAULT_REPORT_REL = "checks/batch17-artifact-report.json"
OVERVIEWS = frozenset({
    "README.md", "output/status.md", "work/source-audit.md", "checks/README.md",
})
BASELINE_COUNT = 378
PRESERVED_COUNT = 374
TEXT_SUFFIXES = {
    ".md", ".json", ".py", ".txt", ".tex", ".csv", ".yaml", ".yml", ".toml",
}
# Blank only explicitly delimited single-backslash LaTeX math before link
# parsing; keep positions and line boundaries so adjacent prose stays separate.
LATEX_MATH_SPAN = re.compile(
    r"(?<!\\)\\\([\s\S]*?(?<!\\)\\\)"
    r"|(?<!\\)\\\[[\s\S]*?(?<!\\)\\\]"
)
INLINE_LINK = re.compile(
    r"(?<!!)\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s)]+))"
    r"(?:\s+[\"'][^)\n]*[\"'])?\s*\)"
)
REFERENCE_LINK = re.compile(
    r"^[ \t]{0,3}\[[^\]\n]+\]:[ \t]*(?:<([^>\n]+)>|(\S+))",
    re.MULTILINE,
)


def fingerprint(raw: bytes) -> dict:
    return {
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "git_blob": hashlib.sha1(
            b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
        ).hexdigest(),
    }


def unique_object(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key: " + repr(key))
        result[key] = value
    return result


def reject_constant(value: str) -> None:
    raise ValueError("nonstandard JSON numeric constant: " + value)


def decode_json(raw: bytes) -> object:
    return json.loads(
        raw.decode("utf-8"),
        object_pairs_hook=unique_object,
        parse_constant=reject_constant,
    )


def relative_path(value: object) -> str:
    """Require one canonical repository-style relative path, with no aliases."""
    if not isinstance(value, str) or not value:
        raise ValueError("path must be a nonempty string")
    if "\\" in value or any(ord(ch) < 32 or ord(ch) == 127 for ch in value):
        raise ValueError("path contains a backslash or control character")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in {"", ".", ".."} for part in value.split("/")):
        raise ValueError("path is absolute or contains an empty/dot segment")
    if path.as_posix() != value:
        raise ValueError("path is not canonical POSIX relative syntax")
    if path.name == "AGENTS2.md":
        raise ValueError("prohibited guide contents are outside this audit")
    return value


def unit_path(unit: Path, value: object) -> Path:
    relative = relative_path(value)
    candidate = unit
    for component in PurePosixPath(relative).parts:
        candidate = candidate / component
        if candidate.is_symlink():
            raise ValueError("symlink is not an auditable regular-file path: " + relative)
    if not candidate.resolve().is_relative_to(unit):
        raise ValueError("path leaves the declared unit: " + relative)
    return candidate


def output_path(unit: Path, value: str) -> tuple[str, Path]:
    supplied = Path(value)
    candidate = supplied if supplied.is_absolute() else unit / supplied
    resolved = candidate.resolve()
    if not resolved.is_relative_to(unit) or resolved == unit:
        raise ValueError("report output must be a file inside this unit")
    relative = relative_path(resolved.relative_to(unit).as_posix())
    # Check the supplied in-unit spelling too, before replacing it by its
    # resolved spelling. This rejects an output traversing a symlink.
    if candidate.is_relative_to(unit):
        unit_path(unit, candidate.relative_to(unit).as_posix())
    checked = unit_path(unit, relative)
    if checked.exists() and not checked.is_file():
        raise ValueError("report output is not a regular-file destination")
    return relative, checked


def required_list(document: dict, key: str) -> list:
    value = document.get(key)
    if not isinstance(value, list):
        raise ValueError(key + " must be a list")
    return value


def expected_fingerprint(record: object) -> dict:
    if not isinstance(record, dict):
        raise ValueError("file record must be a JSON object")
    size = record.get("bytes")
    if type(size) is not int or size < 0:
        raise ValueError("bytes must be a nonnegative integer")
    for key, length in (("sha256", 64), ("git_blob", 40)):
        value = record.get(key)
        if not isinstance(value, str) or not re.fullmatch(
            "[0-9a-f]{" + str(length) + "}", value
        ):
            raise ValueError(key + " must be a lowercase hexadecimal digest")
    return {key: record[key] for key in ("bytes", "sha256", "git_blob")}


class Audit:
    def __init__(self, unit: Path, script_rel: str, report_rel: str):
        self.unit = unit
        self.script_rel = script_rel
        self.report_rel = report_rel
        self.report_paths = {DEFAULT_REPORT_REL, report_rel}
        self.excluded = {MANIFEST_REL} | self.report_paths
        self.failures: list[dict] = []
        self.cache: dict[str, bytes] = {}
        self.text_checked: set[str] = set()
        self.specs: dict[str, dict] = {}
        self.baseline: dict[str, dict] = {}
        self.modified: set[str] = set()
        self.artifacts: list[dict] = []
        self.preserved: list[dict] = []
        self.recovered_overviews: list[dict] = []
        self.peer_checks: list[dict] = []
        self.link_checks: list[dict] = []
        self.unexpected: list[str] = []
        self.missing: list[str] = []
        self.manifest: dict = {}
        self.manifest_raw: bytes | None = None
        self.baseline_record_rel: str | None = None
        self.present_count = 0
        self.baseline_declared_count = 0
        self.file_set_checked = False

    def fail(self, reason: str, path: str | None = None, **details: object) -> None:
        record = {"reason": reason}
        if path is not None:
            record["path"] = path
        record.update(details)
        self.failures.append(record)

    def read(self, relative: str) -> bytes:
        if relative not in self.cache:
            path = unit_path(self.unit, relative)
            if not path.is_file():
                raise ValueError("missing regular file: " + relative)
            self.cache[relative] = path.read_bytes()
        return self.cache[relative]

    def check_text(self, relative: str, raw: bytes) -> None:
        if relative in self.text_checked:
            return
        self.text_checked.add(relative)
        suffix = PurePosixPath(relative).suffix.lower()
        if suffix not in TEXT_SUFFIXES:
            return
        controls = [
            offset for offset, byte in enumerate(raw)
            if (byte < 32 and byte not in {9, 10}) or byte == 127
        ]
        if controls:
            self.fail(
                "unexpected control byte", relative,
                count=len(controls), first_offsets=controls[:32],
            )
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            self.fail("invalid UTF-8 text", relative, detail=str(exc))
            return
        if suffix == ".json":
            try:
                decode_json(raw)
            except (ValueError, UnicodeDecodeError) as exc:
                self.fail("invalid or non-unique JSON", relative, detail=str(exc))

    def parse_specs(self) -> None:
        for index, record in enumerate(required_list(self.manifest, "artifacts")):
            try:
                if not isinstance(record, dict):
                    raise ValueError("artifact must be an object")
                relative = relative_path(record.get("canonical_path"))
                unit_path(self.unit, relative)
                if relative in self.specs:
                    self.fail("duplicate artifact path", relative)
                    continue
                self.specs[relative] = record
                expected_fingerprint(record)
                if type(record.get("check_local_links", False)) is not bool:
                    raise ValueError("check_local_links must be a boolean")
                if relative in self.excluded:
                    self.fail("recursive manifest/report artifact hash", relative)
            except (ValueError, OSError) as exc:
                self.fail("invalid artifact record", index=index, detail=str(exc))

    def load_baseline(self) -> None:
        value = self.manifest.get("own_baseline_record")
        if isinstance(value, str):
            self.baseline_record_rel = relative_path(value)
            raw = self.read(self.baseline_record_rel)
            self.check_text(self.baseline_record_rel, raw)
            value = decode_json(raw)
            if self.baseline_record_rel not in self.specs:
                self.fail(
                    "baseline record file lacks an artifact fingerprint",
                    self.baseline_record_rel,
                )
        if not isinstance(value, dict):
            raise ValueError("own_baseline_record must be a JSON map or its unit-relative JSON path")
        self.baseline_declared_count = len(value)
        if len(value) != BASELINE_COUNT:
            self.fail(
                "baseline file count differs from the frozen 378-file checkpoint",
                expected=BASELINE_COUNT, actual=len(value),
            )
        for repository_path, entry in value.items():
            try:
                full = relative_path(repository_path)
                if not full.startswith(OWN_PREFIX):
                    raise ValueError("baseline repository path leaves the own unit")
                relative = relative_path(full[len(OWN_PREFIX):])
                unit_path(self.unit, relative)
                if not isinstance(entry, dict):
                    raise ValueError("baseline entry must be an object")
                sha = entry.get("sha")
                if not isinstance(sha, str) or not re.fullmatch("[0-9a-f]{40}", sha):
                    raise ValueError("baseline entry requires the source Git blob sha")
                if entry.get("type", "blob") != "blob":
                    raise ValueError("baseline entry is not a Git blob")
                if relative in self.baseline:
                    raise ValueError("duplicate normalized baseline path")
                if relative in self.excluded:
                    raise ValueError("new manifest/report path appears in old baseline")
                self.baseline[relative] = entry
            except (ValueError, OSError) as exc:
                self.fail("invalid baseline entry", str(repository_path), detail=str(exc))

    def check_modified_set(self) -> None:
        for value in required_list(self.manifest, "modified_existing_paths"):
            try:
                relative = relative_path(value)
                unit_path(self.unit, relative)
                if relative in self.modified:
                    self.fail("duplicate modified-existing path", relative)
                self.modified.add(relative)
            except (ValueError, OSError) as exc:
                self.fail("invalid modified-existing path", detail=str(exc))
        if self.modified != OVERVIEWS:
            self.fail(
                "modified-existing set must be exactly the four overviews",
                expected=sorted(OVERVIEWS), actual=sorted(self.modified),
            )
        for relative in self.modified:
            if relative not in self.baseline:
                self.fail("declared modification is absent from baseline", relative)
            if relative not in self.specs:
                self.fail("modified baseline file lacks a final artifact record", relative)

    def check_artifacts(self) -> None:
        for relative, record in self.specs.items():
            if relative in self.excluded:
                continue
            try:
                expected = expected_fingerprint(record)
                raw = self.read(relative)
                actual = fingerprint(raw)
                matched = actual == expected
                self.artifacts.append({"path": relative, **actual, "match": matched})
                if not matched:
                    self.fail("artifact fingerprint mismatch", relative, expected=expected)
                self.check_text(relative, raw)
            except (ValueError, OSError) as exc:
                self.fail("artifact could not be verified", relative, detail=str(exc))

    def check_preserved(self) -> None:
        for relative, entry in self.baseline.items():
            if relative in self.modified:
                continue
            try:
                raw = self.read(relative)
                actual = fingerprint(raw)
                matched = actual["git_blob"] == entry["sha"]
                self.preserved.append({
                    "path": relative, "git_blob": actual["git_blob"], "match": matched,
                })
                if not matched:
                    self.fail("old non-overview file differs from baseline blob", relative)
            except (ValueError, OSError) as exc:
                self.fail("old non-overview file could not be verified", relative, detail=str(exc))
        if len(self.preserved) != PRESERVED_COUNT:
            self.fail(
                "preserved non-overview count is not 374",
                expected=PRESERVED_COUNT, actual=len(self.preserved),
            )

    @staticmethod
    def literal(record: dict, key: str) -> bytes:
        value = record.get(key)
        if not isinstance(value, str) or not value:
            raise ValueError(key + " must be a nonempty literal text string")
        return value.encode("utf-8")

    def restore_overview(self, record: dict, relative: str) -> dict:
        raw = self.read(relative)
        inserted = self.literal(record, "inserted_block")
        before = self.literal(record, "anchor_before")
        after = self.literal(record, "anchor_after")
        changes = required_list(record, "replacements")
        replacements = []
        for change in changes:
            if not isinstance(change, dict):
                raise ValueError("replacement must be an object")
            replacements.append((self.literal(change, "before"), self.literal(change, "after")))
        counts = []

        def once(source: bytes, needle: bytes, replacement: bytes, stage: str) -> bytes:
            count = source.count(needle)
            counts.append({"stage": stage, "occurrences": count, "needle_bytes": len(needle)})
            if count != 1:
                raise ValueError(stage + " must match exactly once; found " + str(count))
            return source.replace(needle, replacement, 1)

        # This is the manifest's specified inverse order: remove the unique
        # inserted block first, then undo replacements in reverse list order.
        recovered = once(raw, inserted + after, before, "inverse insertion")
        for index in range(len(replacements) - 1, -1, -1):
            old, new = replacements[index]
            recovered = once(recovered, new, old, "inverse replacement " + str(index))
        entry = self.baseline.get(relative)
        if entry is None:
            raise ValueError("overview has no baseline blob")
        recovered_identity = fingerprint(recovered)
        restored_match = recovered_identity["git_blob"] == entry["sha"]
        if not restored_match:
            self.fail("overview old body is not byte-exactly recoverable", relative)

        # Verify the stated forward semantics independently, including unique
        # anchors at every step; no assumed commutation is used.
        replay = once(recovered, before, inserted + after, "forward insertion")
        for index, (old, new) in enumerate(replacements):
            replay = once(replay, old, new, "forward replacement " + str(index))
        forward_match = replay == raw
        if not forward_match:
            self.fail("overview forward replay differs from current bytes", relative)
        return {
            "path": relative,
            "replacement_count": len(replacements),
            "anchor_and_replacement_counts": counts,
            "recovered": recovered_identity,
            "expected_baseline_git_blob": entry["sha"],
            "old_body_matches": restored_match,
            "forward_replay_matches": forward_match,
            "match": restored_match and forward_match,
        }

    def check_overviews(self) -> None:
        seen = set()
        for record in required_list(self.manifest, "legacy_overview_transformations"):
            relative = None
            try:
                if not isinstance(record, dict):
                    raise ValueError("overview transformation must be an object")
                relative = relative_path(record.get("canonical_path"))
                unit_path(self.unit, relative)
                if relative in seen:
                    self.fail("duplicate overview transformation", relative)
                    continue
                seen.add(relative)
                if relative not in OVERVIEWS:
                    raise ValueError("transformation is not one of the four overviews")
                self.recovered_overviews.append(self.restore_overview(record, relative))
            except (ValueError, OSError) as exc:
                self.fail("overview transformation failed", relative, detail=str(exc))
        if seen != OVERVIEWS:
            self.fail(
                "overview transformation set must contain exactly the four overviews",
                expected=sorted(OVERVIEWS), actual=sorted(seen),
            )

    def check_peers(self) -> None:
        seen = set()
        for record in required_list(self.manifest, "peer_source_archive"):
            relative = None
            try:
                if not isinstance(record, dict):
                    raise ValueError("peer archive must be an object")
                relative = relative_path(record.get("canonical_path"))
                unit_path(self.unit, relative)
                if relative in seen:
                    self.fail("duplicate peer archive path", relative)
                    continue
                seen.add(relative)
                source = relative_path(record.get("source_repository_path"))
                if not source.startswith("research/") or source.startswith(OWN_PREFIX):
                    raise ValueError("peer source is not another research-unit path")
                expected = expected_fingerprint(record)
                if relative in self.excluded:
                    raise ValueError("peer archive collides with manifest/report")
                if relative not in self.specs:
                    self.fail("peer archive lacks an artifact record", relative)
                elif expected_fingerprint(self.specs[relative]) != expected:
                    self.fail("peer and artifact source identities disagree", relative)
                actual = fingerprint(self.read(relative))
                matched = actual == expected
                self.peer_checks.append({
                    "source_repository_path": source,
                    "source_checkpoint": record.get("source_checkpoint", record.get("source_commit")),
                    "archive_path": relative,
                    "expected_source_git_blob": expected["git_blob"],
                    **actual, "match": matched,
                })
                if not matched:
                    self.fail("peer archive differs from declared source blob", relative)
            except (ValueError, OSError) as exc:
                self.fail("peer archive could not be verified", relative, detail=str(exc))

    def check_links(self) -> None:
        for relative, record in self.specs.items():
            if record.get("check_local_links") is not True or relative in self.excluded:
                continue
            try:
                text = LATEX_MATH_SPAN.sub(
                    lambda match: "".join(
                        "\n" if character == "\n" else " "
                        for character in match.group(0)
                    ),
                    self.read(relative).decode("utf-8"),
                )
                origin = unit_path(self.unit, relative)
                targets = [
                    match.group(1) or match.group(2)
                    for pattern in (INLINE_LINK, REFERENCE_LINK)
                    for match in pattern.finditer(text)
                ]
                for target in targets:
                    try:
                        parsed = urlsplit(target)
                        if parsed.scheme or parsed.netloc or not parsed.path:
                            continue
                        decoded = unquote(parsed.path)
                        destination = (origin.parent / decoded).resolve()
                        valid = destination.is_relative_to(self.unit)
                        generated_report = False
                        if valid:
                            if destination == self.unit:
                                valid = self.unit.is_dir()
                            else:
                                path = unit_path(
                                    self.unit, destination.relative_to(self.unit).as_posix()
                                )
                                valid = path.is_file() or path.is_dir()
                                generated_report = path == unit_path(self.unit, self.report_rel)
                        self.link_checks.append({
                            "path": relative, "target": target,
                            "exists_within_unit": valid,
                            "generated_report_destination": generated_report,
                            "pending_generation": generated_report and not valid,
                            "accepted": valid or generated_report,
                        })
                        if not (valid or generated_report):
                            self.fail("unresolved own-unit relative link", relative, target=target)
                    except (ValueError, OSError) as exc:
                        self.fail("invalid own-unit relative link", relative, target=target, detail=str(exc))
            except (ValueError, OSError) as exc:
                self.fail("opted-in links could not be checked", relative, detail=str(exc))

    def check_file_set(self) -> None:
        present = set()
        for directory, dirs, files in os.walk(self.unit, followlinks=False):
            parent = Path(directory)
            allowed_dirs = []
            for name in dirs:
                path = parent / name
                if path.is_symlink():
                    self.fail("symlink directory in frozen unit", path.relative_to(self.unit).as_posix())
                else:
                    allowed_dirs.append(name)
            dirs[:] = allowed_dirs
            for name in files:
                path = parent / name
                relative = path.relative_to(self.unit).as_posix()
                try:
                    mode = path.lstat().st_mode
                    if not stat.S_ISREG(mode):
                        self.fail("non-regular file in frozen unit", relative)
                        continue
                    relative_path(relative)
                    present.add(relative)
                except (ValueError, OSError) as exc:
                    self.fail("invalid filesystem entry", relative, detail=str(exc))
        self.present_count = len(present)
        expected = set(self.baseline) | set(self.specs) | self.excluded
        self.unexpected = sorted(present - expected)
        # Reports are optional before a first run. The manifest is not optional.
        self.missing = sorted((expected - self.report_paths) - present)
        for relative in self.unexpected:
            self.fail("undeclared file in frozen unit", relative)
        for relative in self.missing:
            self.fail("declared file missing from frozen unit", relative)
        # Frozen historical files are checked by exact identity only. Strict
        # text/JSON gates apply to this batch's artifacts and manifest.
        text_scope = set(self.specs) | {MANIFEST_REL}
        for relative in sorted((present & text_scope) - self.report_paths):
            try:
                self.check_text(relative, self.read(relative))
            except (ValueError, OSError) as exc:
                self.fail("declared text could not be checked", relative, detail=str(exc))
        self.file_set_checked = True

    def run(self) -> None:
        self.manifest_raw = self.read(MANIFEST_REL)
        self.check_text(MANIFEST_REL, self.manifest_raw)
        manifest = decode_json(self.manifest_raw)
        if not isinstance(manifest, dict):
            raise ValueError("manifest must be a JSON object")
        self.manifest = manifest
        if manifest.get("own_repository_prefix") != OWN_PREFIX:
            raise ValueError("manifest own_repository_prefix differs from this exact unit")
        status_label = manifest.get("original_problem_status")
        if not isinstance(status_label, str) or not status_label.startswith("OPEN"):
            self.fail("original_problem_status must retain the declared OPEN label")
        self.parse_specs()
        self.load_baseline()
        self.check_modified_set()
        self.check_artifacts()
        self.check_preserved()
        self.check_overviews()
        self.check_peers()
        self.check_links()
        self.check_file_set()

    def protected_paths(self) -> set[str]:
        return (
            set(self.specs) | set(self.baseline) | set(OVERVIEWS)
            | {MANIFEST_REL, self.script_rel}
            | ({self.baseline_record_rel} if self.baseline_record_rel else set())
        )

    def report(self) -> dict:
        return {
            "schema": SCHEMA,
            "research_date": "2026-10-07",
            "verification_kind": "file identity and declared local write scope only",
            "metadata_only": True,
            "mathematical_checker": False,
            "mathematical_truth_certified": False,
            "archived_checkers_executed": False,
            "original_problem_status": self.manifest.get("original_problem_status"),
            "own_repository_prefix": OWN_PREFIX,
            "manifest": {
                "path": MANIFEST_REL,
                **(fingerprint(self.manifest_raw) if self.manifest_raw is not None else {}),
            },
            "script": {
                "path": self.script_rel,
                **fingerprint(self.read(self.script_rel)),
            },
            "artifact_count": len(self.artifacts),
            "baseline_count": self.baseline_declared_count,
            "expected_baseline_count": BASELINE_COUNT,
            "unchanged_baseline_count": len(self.preserved),
            "expected_unchanged_baseline_count": PRESERVED_COUNT,
            "modified_baseline_count": len(self.modified),
            "expected_modified_paths": sorted(OVERVIEWS),
            "overview_restoration_checks": self.recovered_overviews,
            "peer_source_checks": self.peer_checks,
            "peer_identity_basis": "Exact bytes and Git blob declared for the pinned source object; no network fetch.",
            "local_link_checks": self.link_checks,
            "local_link_scope": "Only check_local_links=true artifacts; inline non-image links and reference definitions outside explicit single-backslash LaTeX math spans. Only this invocation's confined report destination may be pending generation.",
            "self_hash_exclusions": sorted(self.excluded),
            "exclusion_reason": "The manifest and generated report paths have no recursive artifact hashes.",
            "artifacts": self.artifacts,
            "preserved_baseline": self.preserved,
            "present_file_count_before_report": self.present_count,
            "actual_file_set_checked": self.file_set_checked,
            "undeclared_files": self.unexpected,
            "missing_files": self.missing,
            "report_output_path": self.report_rel,
            "report_output_is_within_unit": True,
            "failures": self.failures,
            "all_matched": not self.failures and self.file_set_checked,
        }


def write_report(unit: Path, relative: str, report: dict) -> None:
    """The only persistent write: atomically replace this in-unit report."""
    target = unit_path(unit, relative)
    target.parent.mkdir(parents=True, exist_ok=True)
    target = unit_path(unit, relative)
    descriptor, temporary = tempfile.mkstemp(
        prefix="batch17-report-", suffix=".tmp", dir=target.parent
    )
    temporary_path = Path(temporary)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        target = unit_path(unit, relative)
        os.replace(temporary_path, target)
    finally:
        if temporary_path.exists():
            temporary_path.unlink()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", default=DEFAULT_REPORT_REL,
        help="Report relative to this unit, or an absolute path inside it; cannot overwrite an artifact.",
    )
    args = parser.parse_args()
    script = Path(__file__).resolve()
    unit = script.parents[1]
    if (
        script.parent.name != "checks"
        or unit.name != OWN_PREFIX.rstrip("/").split("/")[-1]
        or unit.parent.name != "research"
    ):
        parser.error("install this checker under this exact unit's checks/ directory before running")
    script_rel = script.relative_to(unit).as_posix()
    try:
        report_rel, target = output_path(unit, args.output)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    audit = Audit(unit, script_rel, report_rel)
    try:
        audit.run()
    except (ValueError, OSError) as exc:
        audit.fail("audit metadata could not be completed", detail=str(exc))
    if report_rel in audit.protected_paths():
        parser.error("report output would overwrite a manifest, script, baseline file or artifact")
    if target.exists() and report_rel != DEFAULT_REPORT_REL:
        try:
            previous = decode_json(target.read_bytes())
            if not isinstance(previous, dict) or previous.get("schema") != SCHEMA:
                raise ValueError("existing custom output is not this checker's report")
        except (ValueError, OSError) as exc:
            parser.error("refusing to overwrite an existing non-report file: " + str(exc))
    report = audit.report()
    try:
        write_report(unit, report_rel, report)
    except (ValueError, OSError) as exc:
        parser.error("could not write the confined report: " + str(exc))
    print(json.dumps({
        "all_matched": report["all_matched"],
        "artifact_count": report["artifact_count"],
        "unchanged_baseline_count": report["unchanged_baseline_count"],
        "modified_baseline_count": report["modified_baseline_count"],
        "recovered_overview_count": len(report["overview_restoration_checks"]),
        "failure_count": len(audit.failures),
        "report": str(unit_path(unit, report_rel)),
        "metadata_only": True,
        "mathematical_checker": False,
    }, ensure_ascii=False))
    return 0 if report["all_matched"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
