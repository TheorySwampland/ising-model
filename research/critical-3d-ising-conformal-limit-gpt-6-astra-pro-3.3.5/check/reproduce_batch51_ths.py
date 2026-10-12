"""Reproduce the exact THS coefficient certificate from repository files.

Run with uv run python -B check/reproduce_batch51_ths.py --output-dir /fresh/path.
The output path must be new and outside this unit. Frozen inputs are read only.
This is a reproducibility check, not a new independent mathematical review.
"""
from __future__ import annotations

import sys
sys.dont_write_bytecode = True

import argparse
from contextlib import redirect_stdout
from datetime import datetime, timezone
import hashlib
import importlib.util
import io
import json
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
PINS = {
    "input/batch51-ths-certificate.json":
        "0b5d30a9eeb6b078470069ec3e108cdadd7d8f5081e81f76ac03eff97789dc2c",
    "input/batch51-ths-conditional-verifier.py":
        "ce1b2c29d2fed4fbb07579bcac4347d8ac63b8a8c224f670a5c9f41aacd13600",
}


def identities():
    result = {}
    for rel, expected in PINS.items():
        content = (UNIT / rel).read_bytes()
        sha = hashlib.sha256(content).hexdigest()
        if sha != expected:
            raise ValueError("Frozen input mismatch: " + rel)
        result[rel] = {"bytes": len(content), "sha256": sha}
    return result


def main():
    if not __debug__:
        raise RuntimeError("Run without -O: verifier assertions must remain enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    destination = args.output_dir.resolve()
    if destination.is_relative_to(UNIT) or destination.exists():
        parser.error("--output-dir must be new and outside this unit")
    before = identities()
    destination.mkdir(parents=True, exist_ok=False)
    replay_dir = destination / "historical-verifier-replay"
    replay_dir.mkdir()
    spec = importlib.util.spec_from_file_location(
        "frozen_ths_verifier", UNIT / "input/batch51-ths-conditional-verifier.py")
    verifier = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(verifier)
    verifier.SOURCE = UNIT / "input/batch51-ths-certificate.json"
    verifier.HERE = replay_dir
    with redirect_stdout(io.StringIO()):
        verifier.main()
    replay = json.loads((replay_dir / "independent_verification.json").read_bytes())
    expected = {
        "checked_channel_mark_identities": 333,
        "checked_certificate_count": 113,
        "checked_coefficient_pair_count": 1581,
        "minimum_positive_primitive_constant_coefficient": 1202111550,
        "reconstructed_polynomial_sha256":
            "94de1d1e1aa1f95cfbcef7c2cdbd75c853394c24f3045198ea423c7af33d03f5",
    }
    for key, value in expected.items():
        if replay[key] != value:
            raise ValueError("Unexpected exact result: " + key)
    after = identities()
    if before != after:
        raise RuntimeError("Input changed during reproduction")
    report = {
        "status": "PASS: repository-only exact coefficient reproduction",
        "finished_utc": datetime.now(timezone.utc).isoformat(),
        "additional_mathematical_review_votes": 0,
        "inputs_unchanged": after,
        "checks": expected,
        "expanded_coefficient_pair_positions": 333 * 33,
        "proof_class": "Exact rational Q(sqrt(5)) reconstruction; no floating point.",
        "historical_replay_note": (
            "The raw replay preserves the frozen verifier's historical author-side "
            "prose and reading ledger. Those are not new reader or review claims."),
        "scope": (
            "Only the fixed nine-vertex graph and coupling, root0/update8, "
            "equal ring fields H and arbitrary finite update field s, "
            "constant/path-hit marks and their fixed nonnegative linear combinations."),
        "original_3d_goal": "OPEN",
    }
    with (destination / "reproduction.json").open("x") as stream:
        stream.write(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
