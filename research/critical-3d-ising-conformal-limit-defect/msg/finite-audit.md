# Finite audit

Date: 2026-10-08. Reviewed the complete `ENTRY.md`, both input files, and the self-contained argument in [FK domination](../work/fk-domination.md). The assigned implementation is [exact_check.py](../script/exact_check.py); its machine-readable result is [exact-check.json](../work/exact-check.json). No commit was made by this audit task.

## Proof review

The finite free-boundary, zero-field theorem is sound under its stated assumptions.

* The edge expansion has the correct factor: setting \(p_e=1-e^{-2K_e}\) gives weights \(e^{K_e}\) and \(e^{-K_e}\) for satisfied and unsatisfied signed constraints. A balanced occupied component has two consistent root-spin choices; a frustrated occupied cycle has none. This yields the stated positive FK conditioning and partition ratio.
* Deleting occupied edges preserves admissibility. Positive association of the ordinary \(q=2\) FK law therefore gives the required stochastic domination after conditioning on the decreasing admissibility event. This step does not require or establish positive association of the conditioned law.
* The event that every component has even intersection with the insertion set is increasing: adding an edge either changes no component or merges two components whose intersections were both even. Averaging each independent root spin gives the signed parallel-transport factor on this event and zero outside it. Absolute values then give precisely the full chain in equation (3), without an inverse partition ratio.
* Termwise expansion proves the finite smeared-moment comparison. Bounded spins and finite absolute coefficient sum justify the exponential expansion and truncation at a fixed mesh. A Schwartz majorant handles the possible failure of \(|f|\) to be smooth, as the document already notes.
* On the frustrated square, the two contributing paths for opposite positive-edge products cancel. The covariance is negative, and the stated edge-variance limits follow from the explicit rational expressions. These are obstructions to universal connected-correlation comparison, not a counterexample to a separately specified estimate at the three-dimensional critical point.

One scope clarification was sent to the parent and the correction was confirmed by reading the updated paragraph: the infinite-volume comparison now applies to a local weak limit of the finite free-boundary signed measures used in the proof, with the corresponding ferromagnetic free limit. The separate critical uniqueness theorem is explicitly named when widening that scope. Existence of an arbitrary Gibbs state alone does not justify that passage. This resolved concern did not affect any finite-volume statement or any check below, so the unchanged enumeration was not rerun.

## Exact check

The command executed successfully was:

```sh
uv run research/critical-3d-ising-conformal-limit-defect/script/exact_check.py
```

The cube graph \(Q_3\) has eight vertices and twelve edges. A fixed spanning tree has seven edges. Gauge-transforming its signs to positive leaves five chord signs, hence exactly \(2^5=32\) gauge classes. The script enumerates every class, every one of the \(2^8=256\) spin configurations, every one of the \(2^{12}=4096\) bond configurations, and every spin-insertion subset. A gauge transformation changes a spin monomial only by an overall sign; its absolute moment, the partition ratio, and the relevant bond events are invariant. Thus the tested representative covers its entire sign class.

For \(t=\tanh K=p/q\), with coprime positive integers \(p<q\), the script uses the integer spin weight

\[
W_\eta(\sigma)=\prod_{e=xy}(q+p\eta_e\sigma_x\sigma_y).
\]

Its spin-independent normalization cancels from every observable. The independent bond enumeration uses

\[
W_{\rm FK}(\omega)=(2p)^{|\omega|}(q-p)^{12-|\omega|}2^{k(\omega)}.
\]

A depth-first search checks signed consistency on every occupied component. Both enumerations have the same removed common factor, so equality of their integer sums checks a stronger statement than equality of partition ratios. All moments come from an integer Walsh transform of the complete spin-weight array. The bond parity-event sums are calculated separately from the occupied components.

At every sampled temperature, all 32 classes and all 256 insertion sets passed

\[
|\langle\sigma_S\rangle_\eta|
\le \phi_\eta(\mathcal E_S)
\le \phi_+(\mathcal E_S)
=\langle\sigma_S\rangle_+,
\qquad
\frac{Z_\eta}{Z_+}=\phi_+(\mathcal A_\eta).
\]

| \(t=\tanh K\) | Display approximation of \(K\) | Full moment chain | Partition identity | Square covariance |
| --- | ---: | ---: | ---: | ---: |
| \(1/10\) | 0.1003353477 | 8192 passed | 32 passed | \(-100/10201\) |
| \(2/9\) | 0.2259925619 | 8192 passed | 32 passed | \(-324/7225\) |
| \(1/2\) | 0.5493061443 | 8192 passed | 32 passed | \(-4/25\) |
| \(4/5\) | 1.0986122887 | 8192 passed | 32 passed | \(-400/1681\) |

There are 32,768 full-chain comparisons in total, including 16,256 nonempty even-monomial comparisons, 128 partition identities, and four independently enumerated negative square covariances. Odd moments were exactly zero. At each temperature, the final raw-moment bound was strict for every nonempty even insertion in each of the 31 frustrated gauge classes; the 127 equalities came from the ferromagnetic class. This observed strictness is only a finite sampled fact and is not used as a uniform lower bound.

For the square the script additionally checked the explicit edge mean \(t/(1+t^2)\), vanishing opposite-edge product mean, and ferromagnetic edge mean \((t+t^3)/(1+t^4)\). All tests use Python integer or `Fraction` arithmetic; no tolerance enters any decision. Decimal numbers and inverse-temperature approximations are display only. No sampled \(K\) is asserted to equal \(\beta_c\).

## Limit

This check exhausts the stated finite graphs at four stated temperatures. It checks the formulas and implementation consistency, not the all-graph theorem, arbitrary-temperature theorem, an infinite-volume extension, a scaling limit, a continuum displacement estimate, or bulk non-Gaussianity. The mathematical proof supplies the general finite-graph claim. The cycle-packing estimate became available after the enumeration and already carried a separate independent proof audit; no duplicate audit or redundant enumeration was added here.
