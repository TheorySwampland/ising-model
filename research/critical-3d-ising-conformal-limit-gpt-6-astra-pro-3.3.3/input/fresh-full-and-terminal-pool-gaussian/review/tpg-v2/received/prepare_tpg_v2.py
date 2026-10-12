"""Root-owned attribution revision assembly; byte operations only, no mathematics."""

import difflib
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORKSPACE = ROOT.parent
OLD = WORKSPACE / "oct11-selected-spin-route/next-native-comparison"
REVIEW = WORKSPACE / "oct11-source-response-route/tpg-review"
OUT = ROOT / "tpg-attribution-v2"


def identity(path):
    raw = path.read_bytes()
    return {"bytes": len(raw), "LF": raw.count(b"\n"), "CR": raw.count(b"\r"),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()}


def write_new(relative, raw):
    target = OUT / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as stream:
        stream.write(raw)


def verify(directory, name, expected):
    path = directory / name
    assert identity(path)["sha256"] == expected
    value = json.loads(path.read_bytes())
    rows = value.get("files", value.get("bound_files"))
    assert isinstance(rows, list)
    for row in rows:
        relative = row.get("path", row.get("relative_path"))
        member = directory / relative
        assert member.resolve().is_relative_to(directory.resolve()) and not member.is_symlink()
        actual = identity(member)
        assert all(actual[key] == row[key] for key in actual if key in row), relative
    return rows


def main():
    assert not OUT.exists(), "Exclusive new revision directory required"
    old_rows = verify(OLD, "tpg-freeze.json", "63b894da36d746e8d6fee4589d86957e8a43ab823ee51ae43bdac33ff580c8d2")
    review_rows = verify(REVIEW, "review-freeze.json", "473ac5eb3da549d9382c490585c26ee69694ca131d2673f06693617742641351")
    assert len(old_rows) == 38 and len(review_rows) == 63
    main_name = "fresh-terminal-gaussian-strength-and-natural-comparison.md"
    ledger_name = "tpg-source-reading-and-contributions.md"
    main_old = (OLD / main_name).read_text()
    ledger_old = (OLD / ledger_name).read_text()
    changes = {
        main_name: [
            ("TPG-v1. Ising 3.3.3. Current authors: /root/selected_spin_route and /root. Research begun 2026-10-11 UTC. This is a new author manuscript, requiring a separate complete nonauthor review; no verdict is entered here. The original fixed-power, full-real-mesh, unique non-Gaussian conformal-limit problem remains **OPEN**.",
             "TPG-v2. Ising 3.3.3. Current authors: /root/selected_spin_route and /root. Research begun 2026-10-11 UTC. Root prepared this attribution-only revision on 2026-10-12 after the complete v1 nonauthor review found one historical-role correction R1 and no mathematical corrections. The same reviewer's complete v2 disposition is pending; no PASS is entered here. See tpg-v2-author-correction.md for the immutable v1 and review identities. The original fixed-power, full-real-mesh, unique non-Gaussian conformal-limit problem remains **OPEN**."),
            ("SSG/QAC, coauthored by current root and selected-spin, own the natural density, full-bulk probe and quantitative selected moment used here.",
             "SSG, authored by selected-spin with root's recorded coordination and source checking, owns the natural density and full-bulk probe used here. QAC, coauthored by current root and selected-spin, owns the quantitative selected-moment bound. Current QAC/TPG coauthorship does not alter SSG's frozen authorship record."),
        ],
        ledger_name: [
            ("# TPG-v1 source reading, current contributions and execution", "# TPG-v2 source reading, contributions and preserved v1 execution history"),
            ("Current agent recording its own work: /root/selected_spin_route. Research began 2026-10-11 UTC and continued into 2026-10-12 UTC. Current TPG authors are /root/selected_spin_route and /root. This is an author provenance record, not a review. TPG has no entered nonauthor verdict at its author freeze. The original fixed-power, full-real-mesh, unique non-Gaussian conformal-limit problem remains OPEN.",
             "This is root's attribution-corrected reproduction of /root/selected_spin_route's v1 provenance record. Apart from this version heading, this introductory history marker, and the SSG authorship sentence in Section 4, all text below retains its exact v1 bytes: first-person reading and execution claims belong to selected-spin and refer to the v1 author phase. Current TPG authors remain /root/selected_spin_route and /root. The full v1 review returned REVISE for the single R1 provenance issue, with no mathematical corrections; v2 has no entered review verdict. The separately bound tpg-v2-author-correction.md records root's present work. The original fixed-power, full-real-mesh, unique non-Gaussian conformal-limit problem remains OPEN."),
            ("SSG-v1 main is my complete 421-LF frozen current coauthor manuscript,", "SSG-v1 main is my complete 421-LF frozen manuscript as its selected-spin author; root's recorded role there is coordination and source checking, not authorship of its displayed new Gaussian/root-color/convolution proofs. Its identity is"),
        ],
    }
    revised = {}
    for name, original in ((main_name, main_old), (ledger_name, ledger_old)):
        value = original
        for before, after in changes[name]:
            assert value.count(before) == 1, name
            value = value.replace(before, after)
        assert value.count("\n") == original.count("\n")
        revised[name] = value.encode()
    assert main_old.splitlines()[4:361] == revised[main_name].decode().splitlines()[4:361]
    assert main_old.count("\\tag{TPG") == revised[main_name].decode().count("\\tag{TPG") == 27
    OUT.mkdir()
    for row in old_rows:
        relative = row.get("path", row.get("relative_path"))
        write_new(relative, revised.get(relative, (OLD / relative).read_bytes()))
    histories = {
        "history/v1-main.md": OLD / main_name,
        "history/v1-source-reading-and-contributions.md": OLD / ledger_name,
        "history/v1-author-freeze.json": OLD / "tpg-freeze.json",
        "history/v1-complete-independent-review.md": REVIEW / "complete-independent-review.md",
        "history/v1-review-freeze.json": REVIEW / "review-freeze.json",
    }
    for relative, source in histories.items():
        write_new(relative, source.read_bytes())
    diff = []
    for name, original in ((main_name, main_old), (ledger_name, ledger_old)):
        diff.extend(difflib.unified_diff(original.splitlines(keepends=True), revised[name].decode().splitlines(keepends=True), fromfile="v1/" + name, tofile="v2/" + name, n=2))
    write_new("attribution-only.diff", "".join(diff).encode())
    write_new("prepare_tpg_v2.py", Path(__file__).read_bytes())
    record = {"kind": "Root actual TPG attribution-only revision assembly", "at_utc": datetime.now(timezone.utc).isoformat(),
              "old_author_directory": str(OLD), "old_review_directory": str(REVIEW),
              "old_author_freeze": identity(OLD / "tpg-freeze.json"), "old_review_freeze": identity(REVIEW / "review-freeze.json"),
              "old_author_bound_verified": len(old_rows), "old_review_bound_verified": len(review_rows),
              "old_objects_modified": 0, "unchanged_v1_bound_copies": 36,
              "revised_objects": [{"path": name, "before": identity(OLD / name), "after": identity(OUT / name), "exact_replacements": len(changes[name])} for name in (main_name, ledger_name)],
              "main_mathematical_body_LF_5_to_361_exactly_unchanged": True,
              "all_27_formula_tags_unchanged": True,
              "difference_scope": "Two R1 historical-role corrections plus three version/history replacements; no line added or deleted in main or ledger.",
              "root_prior_actual_complete_reading": {"v1_main_LF": 371, "v1_ledger_LF": 88, "v1_review_LF": 230, "review_coverage_LF": 1430, "review_execution_LF": 92, "source_reuse_LF": 290, "primary_scope_LF": 59},
              "current_v2_full_semantic_reading": "Pending actual full read after assembly; not claimed by byte equality.",
              "new_independent_votes": 0, "mathematical_programs": 0, "received_helpers_executed": 0,
              "metadata_only_script": True, "original_problem": "OPEN"}
    write_new("revision-assembly.json", (json.dumps(record, ensure_ascii=False, indent=2) + "\n").encode())
    print(json.dumps({"directory": str(OUT), "old_verified": [38,63], "copied_unchanged": 36, "revised": record["revised_objects"], "frozen": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
