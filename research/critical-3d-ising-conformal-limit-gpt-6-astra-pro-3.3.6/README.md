# Ising 3.3.6

Independent continuation of Defect Ultra. The [full problem](input/problem.md) is unchanged: the actual critical nearest-neighbor free-state Ising model on \(\mathbb Z^3\), fixed pure-power normalization, a full-mesh random-distribution limit, every Schwartz mixed moment, non-Gaussianity, the OS axioms, and full Möbius covariance. The complete joint proposition remains unresolved.

## Entry

Read [ENTRY.md](ENTRY.md), [the input](input/README.md), and [the intake record](input/intake.md). The predecessor is frozen at `11f4cb071a9f4fc96087f31676fd34b64c152979`. The first current-main read was `58f69d8277dea1d611613445dac54b24bf2ee52d`. Predecessor and peer files are read-only references, with no automatic promotion of their status labels to proof.

## Current result

* [Original current-color source](work/current-color-source.md): the same ordered-pair sourced-plus-vacuum current experiment, with complete components fairly colored, has exactly the allocation density \(m=(f+g)/2\). Fixing the marked component's sign gives \(f\) or \(g\). The unforced coloring has entropy at most \(\log(2-\delta)\), all moments at most \(k!\), and an exact sign-information/even-mode decomposition. The general coupling is credited to Hansen–Jiang–Klausen; the original normalization and critical output passage are explicit.
* [Physical allocation source](work/query-bridge.md): integrate the original marks before observing two-replica allocation. The same-smearing source information is at most \(\log3\), all likelihood moments have Gaussian quadratic-source bounds, and the original fourth deficit has a nonnegative allocation-query decomposition. The one- and two-query formulas retain the even-mode compensation.
* [Critical endpoint bridge](work/endpoint-bridge.md): a volume contribution inside the unchanged collar improves the original-average physical support-bridge floor from \(R^{-8}\) to \(R^{-6}\), and its inherited logarithmic fourth-response floor from \(R^{-27}\) to \(R^{-23}\). It does not supply a positive continuum amplitude.
* [Energy bridge boundary](work/energy-bridge.md): actual finite cubic ferromagnets exhibit a negative parity-plus-energy insertion and asymptotically identical normalized source laws with arbitrarily large relative fourth-amplitude loss. Exact normalization, finite-graph geometry, and the mismatch with the original full-lattice source entropy are explicit.
* [Soft-source information boundary](work/soft-source-information-boundary.md): an explicit product-law calibration retains symmetry, conditional association, and all the numerical source-moment ceilings while its self-information stays positive and its mutual deficit vanishes. It isolates the need for additional physical Ising structure.
* [One-versus-three energy cut](work/odd-cut-energy.md): a finite induced cubic square with source arms has a negative source insertion even on the positive physical-energy layer \(E_B=4\). The full positive kernel, complete energy table and strictly concave source log amplitude are exact, including baseline coupling \(\beta_c\).
* [Actual chain even mode](work/physical-even-mode-calibration.md): for a uniform free chain the source-variance/deficit ratio tends to \((1+4t+9t^2)/(1+4t+t^2)\). Any comparison valid for all finite free ferromagnets and all positive couplings needs a constant at least \(7/3\). No universal upper constant is asserted.
* [Actual tree path formulas](work/query-even-mode.md): the same source admits exact common-edge and connector formulas. A depth-six binary tree gives a finite rational counterexample to the proposed \(7/3\) upper constant. The [complete threshold calculation](work/tree-threshold-appendix.md) raises the necessary constant to \((32\sqrt2-33)/3\approx4.08494\), while proving that an arbitrary joint approach to this tree moment threshold has that finite ratio. These leaf-source trees do not represent the full critical cubic lattice.

See [status](output/status.md) for proof scope and review, [research direction](msg/research-direction.md) for the next estimate, and [the finite exploration record](msg/global-transfer-attempt.md) for attempts that did not produce a theorem. The files in `check/` distinguish exact finite checks from exploratory floating calculations.

## Convention

New work is written only in this unit. Do not edit another unit, the repository guide, or shared files. Publication is an additive change against the freshly read current `main`, retaining concurrent parent commits and checking the expected branch head. This unit has no authority over another session's process or unpublished work.
