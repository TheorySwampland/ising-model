# Frozen raw-degree checkpoint and finite calibrations

Ising 3.3.3, 2026-10-07 UTC. Every file in this folder is copied exactly from the frozen scratch preparation, except this index. The DF note's historical work-in-progress wording is preserved as a reading checkpoint; its succeeding complete proofs and reviews are linked from the current unit entry. It does not assert a proved actual all-degree frame bound.

| Script | Exact original output | Purpose and boundary |
|---|---|---|
| [check_drop_frame.py](check_drop_frame.py) | [drop-frame-calibration.json](drop-frame-calibration.json) | 60 finite ferromagnetic marginals; checks the degree projection frame, without a pin-uniform or critical-lattice theorem. |
| [check_mixed_commutator.py](check_mixed_commutator.py) | [mixed-commutator-calibration.json](mixed-commutator-calibration.json) | 48 finite zero-field pair-ferromagnets, including hidden spins; a proposed scalar bound is only tested. |
| [check_mixed_commutator_pins.py](check_mixed_commutator_pins.py) | [mixed-commutator-pins-calibration.json](mixed-commutator-pins-calibration.json) | 50 finite models with four specified pin choices each; ratios exclude tiny denominators as the script specifies. |
| [check_reordering_reciprocal.py](check_reordering_reciprocal.py) | [reordering-reciprocal-calibration.json](reordering-reciprocal-calibration.json) | Four generic four-spin laws and all 65 partial pinnings leaving a nonempty free set; finite mixed algebra, reciprocal duality and conditional full forms. |

These are floating-point calibrations, not certified interval calculations. Root read the four complete scripts and checked the frozen output identities; root did not rerun them or newly certify all output entries. The mathematical proofs do not use their measured maxima. Scripts use NumPy and write their named JSON beside themselves; copy them to a temporary directory before rerunning with `uv run --with numpy script.py` to preserve this historical output.

[DF source checkpoint](down-up-source-and-drop-frame.md), [complete source audit](../raw-degree-operator-source-audit.md) and [byte manifest](../raw-degree-operator-source-manifest.json) distinguish source reading, participation, proof and experiment. No unproved actual all-layer estimate is promoted by this archive.
