# Research direction

Date: 2026-10-08. Starting repository revision: `220b5e1`. The unit's `ENTRY.md`, `input/README.md`, and complete `input/problem.md` have been read. The full bulk proposition remains the target; starting the unit is not a substitute for solving that proposition.

## First question

For a finite free box, let `eta` be the bond-sign field obtained by crossing a dual surface with closed boundary line. Can the normalized signed Gibbs law be controlled uniformly as the bare line partition-function ratio becomes small? In parallel, can a separated shape response remove contributions that are additive and local along the line?

The initial measurable quantities are the defect free energy `-log(Z_eta/Z_+)`, normalized bulk spin moments in the defect background, and the four-partition-function mixed deformation ratio. A complete finite-volume statement is required before proposing its continuum limit.

## Assignment

* `lattice_response`: surface gauge covariance, actual deformation, exact separated response, and counterterm scope. Owns `work/lattice-response.md` and `msg/lattice-response.md`.
* `graphical_estimate`: independent high-temperature/current route to a quantitative defect free-energy estimate. Owns `work/graphical-estimate.md` and `msg/graphical-estimate.md`.
* `bulk_bridge`: Gaussian calibration and an interaction-sensitive bulk bridge or a rigorous obstruction. Owns `work/bulk-bridge.md` and `msg/bulk-bridge.md`.
* `thermodynamic_limit`: fixed-lattice uniqueness and boundary sensitivity using signed FK comparison and critical magnetization continuity. Owns `work/thermodynamic-limit.md` and `msg/thermodynamic-limit.md`.
* Lacia: FK conditioning, moment domination without inverse defect-normalization loss, finite exact enumeration, synthesis, and scoped commits.

Each agent must retain assumptions and prove the claimed transferred steps. Existing inequalities and source corollaries will be labelled as such. New research conclusions receive independent review proportional to their consequence. No agent may write in another unit or read `AGENTS2.md`.

## Decision criterion

The central missing input is a scale-sensitive estimate that survives removal of local line terms. Uniform boundedness of an unscaled finite difference, a bare perimeter lower bound, and existence of a fixed-lattice defect Gibbs state are useful but do not supply that estimate. A nonzero defect response also needs Gaussian calibration before it can be used to infer bulk interactions.

Detailed findings and review live in `msg/`; canonical conclusions will be indexed from `output/status.md`. Finite enumeration checks algebra and counterexamples, not scaling or thermodynamic theorems. Parent commits only the unit's named files, preserving concurrent work elsewhere.
