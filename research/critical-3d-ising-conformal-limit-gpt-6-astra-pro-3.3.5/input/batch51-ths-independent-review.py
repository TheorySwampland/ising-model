"""Fresh THS full-review evidence; run with uv run python -B.

The frozen different-method verifier is read-only. Its inherited prose and
historical read ledger are confined to a clearly named replay subdirectory.
The fresh result below reports only checks performed by this invocation.
"""
from __future__ import annotations

import sys
sys.dont_write_bytecode = True

from collections import Counter
from contextlib import redirect_stdout
from datetime import datetime, timezone
import hashlib
import importlib.util
import io
import json
from math import gcd
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FROZEN = HERE.parent
FREEZE = FROZEN / "theta-uniform-slice-hitting-curvature-author-freeze.json"
DATA = FROZEN / "theta_uniform_hitting_certificate.json"
VERIFIER = FROZEN / "uniform_slice_audit/verify_certificate_independently.py"


def identity(path):
    content = path.read_bytes()
    return {
        "bytes": len(content),
        "LF": content.count(b"\n"),
        "sha256": hashlib.sha256(content).hexdigest(),
        "git_blob": hashlib.sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest(),
    }


def check_inputs():
    assert identity(FREEZE) == {
        "bytes": 11217, "LF": 239,
        "sha256": "82d5bd226bd075790a1ab96d29559a105bba31181ea1e851505a377f30bdf323",
        "git_blob": "1411362bac3181638bf9436cfa7d875b73fd16ed",
    }
    freeze = json.loads(FREEZE.read_bytes())
    entries = (freeze["frozen_objects"] + freeze["nonproof_diagnostic_outputs"]
               + freeze["unchanged_source_inputs_checked_at_freeze"])
    assert len(entries) == len({entry["path"] for entry in entries}) == 19
    checked = []
    for entry in entries:
        found = identity(ROOT / entry["path"])
        assert all(entry[key] == value for key, value in found.items()), entry["path"]
        checked.append({"path": entry["path"], **found})
    return checked


def exact_integer_string(value):
    assert isinstance(value, str) and re.fullmatch(r"-?(0|[1-9][0-9]*)", value)
    return int(value)


def main():
    assert __debug__, "Assertions must remain enabled."
    before = check_inputs()
    replay_dir = HERE / "frozen_verifier_replay"
    replay_dir.mkdir(exist_ok=False)
    spec = importlib.util.spec_from_file_location("ths_frozen_readonly_verifier", VERIFIER)
    verifier = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(verifier)
    verifier.HERE = replay_dir
    verifier.SOURCE = DATA
    with redirect_stdout(io.StringIO()):
        verifier.main()
    replay = json.loads((replay_dir / "independent_verification.json").read_bytes())
    assert replay["checked_channel_mark_identities"] == 333
    assert replay["checked_certificate_count"] == 113
    assert replay["checked_coefficient_pair_count"] == 1581
    assert replay["certificate_source_sha256"] == identity(DATA)["sha256"]

    data = json.loads(DATA.read_bytes())
    records = data["coefficient_certificates"]
    assert len(records) == 113
    primitive = {}
    for record in records:
        index, degree = record["id"], record["degree"]
        assert type(index) is int and index not in primitive
        assert type(degree) is int and 0 <= degree <= 15
        coefficients = tuple(tuple(exact_integer_string(value) for value in pair)
                             for pair in record["coefficients_ascending_Y"])
        assert all(len(pair) == 2 for pair in coefficients)
        assert len(coefficients) == degree + 1
        assert all(a > 0 and b >= 0 for a, b in coefficients)
        assert coefficients[0][1] == 0
        content = 0
        for pair in coefficients:
            for value in pair:
                content = gcd(content, value)
        assert content == 1
        primitive[index] = coefficients
    assert set(primitive) == set(range(113))
    assert len(set(primitive.values())) == 113
    assert sum(map(len, primitive.values())) == 1581
    entries = data["channel_mark_index"]
    assert {entry["coefficient_certificate_id"] for entry in entries} == set(primitive)
    for entry in entries:
        assert exact_integer_string(entry["positive_integer_content"]) > 0

    expected_rows = [
        (0, 12, 15, 549, 39603, 21970453050),
        (1, 11, 14, 515, 15127, 5221790550),
        (2, 10, 13, 480, 15127, 1872058050),
        (3, 11, 13, 508, 11556, 1202111550),
        (4, 12, 14, 541, 30254, 5340611250),
        (5, 11, 13, 508, 11556, 1202111550),
        (6, 10, 13, 480, 15127, 1872058050),
        (7, 11, 14, 515, 15127, 5221790550),
        (8, 13, 15, 558, 39603, 16021833750),
    ]
    row_statistics = []
    for x, expected_min_degree, expected_max_degree, expected_count, expected_min_a, expected_min_a0 in expected_rows:
        selected = [primitive[entry["coefficient_certificate_id"]]
                    for entry in entries if entry["source_endpoint"] == x]
        assert len(selected) == 37
        degrees = [len(poly) - 1 for poly in selected]
        actual = (min(degrees), max(degrees), sum(map(len, selected)),
                  min(a for poly in selected for a, b in poly), min(poly[0][0] for poly in selected))
        assert actual == (expected_min_degree, expected_max_degree, expected_count, expected_min_a, expected_min_a0)
        assert min(b for poly in selected for a, b in poly) == 0
        row_statistics.append({"source_endpoint": x, "marks": 37, "degree_min": actual[0],
                               "degree_max": actual[1], "pairs_with_multiplicity": actual[2],
                               "minimum_A": actual[3], "minimum_A0": actual[4], "minimum_B": 0})

    manuscript = (FROZEN / "theta-uniform-slice-hitting-curvature.md").read_text()
    rendered_representative = re.findall(r"^\| (\d+) \| (\d+) \| (\d+) \|$", manuscript, re.MULTILINE)
    assert [int(n) for n, a, b in rendered_representative] == list(range(14))
    representative = [entry for entry in entries
                      if entry["source_endpoint"] == 0 and entry["path_endpoints"] == [1, 1]]
    assert len(representative) == 1
    representative = representative[0]
    assert exact_integer_string(representative["positive_integer_content"]) == 1 << 23
    assert primitive[representative["coefficient_certificate_id"]] == tuple(
        (int(a), int(b)) for n, a, b in rendered_representative)
    assert re.findall(r"\\tag\{THS(\d+)\}", manuscript) == [str(k) for k in range(1, 21)]
    after = check_inputs()
    assert before == after
    report = {
        "status": "PASS: fresh exact verification of all frozen THS coefficient identities; the mathematical review is separate.",
        "reviewer": "/root/review_leaf_norm_final",
        "finished_utc": datetime.now(timezone.utc).isoformat(),
        "original_goal": "OPEN",
        "proof_class": "Finite exact computer-assisted coefficient certificate; no floating-point proof calculation.",
        "verifier_replay_note": "Frozen algorithm rerun after full reviewer reading. Its raw report contains historical author-side prose; that prose is not this reviewer's reading record or vote.",
        "all_19_frozen_inputs_match_before_and_after": True,
        "freeze_identity": identity(FREEZE),
        "coefficient_data_identity": identity(DATA),
        "verifier_identity": identity(VERIFIER),
        "harness_identity": identity(Path(__file__).resolve()),
        "data_reading": "Complete JSON parsed and every supplied coefficient checked computationally; not a claim of manual digit-by-digit reading of 10380 lines.",
        "exact_checks": {key: replay[key] for key in [
            "verification_method", "partition_scale", "current_scale_after_stripping_source_sqrt5",
            "curvature_polynomial_scale", "source_parities", "checked_channel_mark_identities",
            "checked_certificate_count", "checked_coefficient_pair_count", "certificate_degree_counts",
            "minimum_positive_primitive_constant_coefficient", "positive_current_coefficients_per_source",
            "content_counts", "reconstructed_polynomial_sha256", "zero_powers_for_all_333",
        ]},
        "expanded_coefficient_pair_positions_compared": 333 * 33,
        "distinct_primitive_lists": 113,
        "every_primitive_list_used": True,
        "strict_integer_encoding_and_primitive_gcd_checked": True,
        "all_A_strictly_positive_all_B_nonnegative_all_B0_zero": True,
        "degree_at_most_15_for_every_certificate": True,
        "THS19_all_14_pairs_and_content_match_manuscript": True,
        "THS1_through_THS20_labels_complete": True,
        "all_nine_manuscript_row_statistics_match": row_statistics,
        "frozen_inputs": after,
    }
    destination = HERE / "ths_exact_review_results.json"
    with destination.open("x") as stream:
        stream.write(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"output": str(destination), "identity": identity(destination),
                      "checks": report["exact_checks"], "all_supplemental_checks_passed": True}, indent=2))


if __name__ == "__main__":
    main()
