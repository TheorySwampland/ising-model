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

## First batch decision

The foundational result is committed at `9a788db`: mandatory exponential bare-line suppression, normalized FK moment control, unique critical signed states, uniform decay of separated finite deformation responses, and two exact obstructions to an automatic bulk non-Gaussianity inference. The full derivations and review are indexed in [status](../output/status.md).

The useful response channel is narrower than generic signed bond covariance. Lacia constructed the exact opposite-bulge vector around an infinite straight line in [vector-response](../work/vector-response.md). The `bulk_bridge` worker then established its longitudinal transfer/spectral control in [line-spectral](../work/line-spectral.md). Independent vector and spectral reviews passed; the finite-volume correlation statement was clarified to retain centering for asymmetric approximants. Transverse scalar contamination is removed by an explicit symmetry, while same-representation operator mixing remains unresolved.

The next concrete estimate concerns the measure `rho` in `C(n)=integral lambda^n d rho(lambda)`: quantify its weight near `lambda=1`. The present proof gives positive total mass and no atom at 1, but no endpoint tail, power, or gap. A scale-sensitive response estimate must improve this precise missing input. A finite microscopic response, another positivity identity, or another Gaussian-null definition without a lower bound would not close the gap.

The separate bulk bridge keeps four smooth legs. The independent-dimer calculation shows why summing an energy response with two fused legs is insufficient even after Wick subtraction. No claim from the ongoing neighboring unit has been incorporated without adoption review, and its concurrent files remain outside this unit's commits.
