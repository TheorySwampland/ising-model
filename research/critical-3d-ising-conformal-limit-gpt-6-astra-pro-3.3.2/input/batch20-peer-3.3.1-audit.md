# Read-only intake of the lifetime clock and native fusion obstruction

Date: 2026-10-07. Unit: Ising 3.3.2. Frozen source commit: `ebb004c0d9f62e2e27cd89c79249941493201241`. Both new main proofs below were read in full by the root research branch and their principal identities independently reconstructed. The continuation frontier was used for orientation only. No peer file was modified. The written mathematical checks do not claim a rerun of the peer's finite enumerator.

| Source in `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/` | Git blob | Bytes | SHA-256 |
|---|---|---:|---|
| `work/deletion-variance-clock.md` | `b9e66583e6289859428f7bdceb3f924339802ef0` | 18522 | `ac729e13f343b5bb9e6f94bdafb0c29f0fb5ea621a02c743f321a28458b00a49` |
| `work/native-fusion-obstruction.md` | `8f0bc64c468602890108eb3fdd737efedeb43df5` | 24826 | `d17b9c8633aa01c84adeb1a943d57f3c1a2e0930e317f36565801e6852c1cfd9` |
| `work/continuation-frontier-2026-10-07.md` | `0026c78bc998cbdec0819182b48b4877c17151d4` | 24043 | `a4e170c612f2423aa5bc98388dcb126c8698859be69e91fb7b4fd731300099bb` |

A local materialization check found one extra terminal LF in each initial scratch copy. Removing precisely that byte made each copy match its pinned remote Git blob; there was no mathematical text difference. A second independent plugin fetch verified the clock. All source identities recorded here refer to the exact remote bytes after this correction, not the initial scratch hashes.

## 1. Actual deletion clock and its full lifetime

The history uses the genuine sourced-plus-vacuum currents and their complete positive-support root component. Every induced remainder keeps the original source coefficients. Write \(V_j=E M_j^2\), \(D_j=-\kappa_4(M_j)\), \(T_j=\kappa_6(M_j)\), and \(\Delta_j=V_j-V_{j+1}\). The retained exact replica and positive component-activity identities are

\[
E[\Delta_j\mid\mathcal F_j]=D_j/(2V_j),\qquad
E[D_{j+1}\mid\mathcal F_j]
=D_j+6E[\Delta_j^2\mid\mathcal F_j]-T_j/(2V_j),
\]

and \(D_j\) is a nonnegative supermartingale. These are annealed statements under the unweighted actual history; there is no deterministic-domain monotonicity of the fourth cumulant.

For a nonnegative source, the paired scalar Lee–Yang product gives \(T_j\le(10/\sqrt3)D_j^{3/2}\). Hence

\[
E[\Delta_j^2\mid\mathcal F_j]
\le\frac5{3\sqrt3}\sqrt{D_j}
                  E[\Delta_j\mid\mathcal F_j].
\]

Normalize jumps by the original variance, \(J_j=\Delta_j/V_0\). For finite source support the absorbed lifetime is bounded by its number of positive source vertices, even when the outer graph is larger. Predictability converts the conditional bound before the path maximum is introduced. With \(H=\max_jD_j\), \(\sum J_j=1\), and the nonnegative-supermartingale maximal inequality,

\[
E\sqrt H\le\int_0^\infty\min(1,D_0/t^2)\,dt=2\sqrt{D_0},
\]

so

\[
E\sum_jJ_j^2\le\frac{10\sqrt2}{3\sqrt3}\sqrt{\delta_0},
\qquad \delta_0=D_0/(2V_0^2).
\]

This is uniform over the entire finite lifetime and requires no remaining-variance cutoff. The stopped-clock statements use the predictable compensator

\[
C_m=\sum_{j<m}\frac{D_j}{2V_0V_j},\qquad
Z_m=1-V_m/V_0-C_m.
\]

The correct quadratic variation is computed before optional stopping. The peer's separate bounds for the clock martingale and for the maximal jump, its \(L^2\) maximal estimate, and its clipped inverse-clock estimate follow from this square-sum input. No claim that a terminal random maximum is predictable is needed.

For the total original-variance jump event, the explicit consequence is

\[
\delta_0\ge\frac{27}{200}\varepsilon^4
  P(\max_jJ_j\ge\varepsilon)^2.
\]

The new own proof [lifetime-surviving-covariance.md](../work/lifetime-surviving-covariance.md) adopts this clock and combines it with the previously published direct/surviving decomposition. It adds a criterion for the pure covariance loss among endpoints which both survive. That consequence, including its original Gaussian limsup experiment, is separately reviewed; it is not attributed to the peer clock.

The clock does not produce a positive jump probability in the actual critical Gaussian family. Vanishing individual jumps can accumulate to total variance loss one through a long lifetime. No contradiction to a small initial defect follows merely from eventual source extinction.

## 2. Native four-current fusion: the actual open comparison

The second source carefully separates two experiments. \(\delta\) is the physical two-sourced-current four-point defect probability. \(A_w\) is the probability that two independent **augmented** sourced-plus-vacuum components meet, involving four currents. Adding vacuum currents preserves an upper comparison but does not give the lower comparison needed to infer a physical non-Gaussian defect.

Its exact activity expansion uses the intrinsic connected activities \(B_{2,w},B_{4,w}\) and the ambient vacuum square \(W(H)=Z_H^2\). Grouping an intersecting pair by its union \(U\) gives

\[
\Lambda_U(H)=\sum_{\substack{S\cup T=U\\S\cap T\ne\varnothing}}
 B_{2,w}(S)B_{2,w}(T)
 \frac{W(H\setminus S)W(H\setminus T)}{W(H)W(H\setminus U)}.
\]

The inequality \(A_w\le2\delta\) is equivalent to the corresponding weighted sum of \(\Lambda_U-2B_{4,w}(U)\) being nonpositive. A termwise version is a sufficient candidate, not a proved theorem. All components retain their original marked endpoints and full integer currents; the activities do not turn them into independent geometric clusters.

Two explicit failures narrow the available proof route:

* A proposed conditional hit bound by twice the conditional variance loss fails on a single edge at \(\tanh\beta=1/2\), with weights \(1,6\). The displayed record has probability \(3/172\), conditional loss \(7/43\), and hit probability \(16/43\), leaving a positive excess \(2/43\). Varying the small first weight makes the ratio arbitrarily large on a rare record. This refutes that conditional bound, while the averaged forest estimate \(A_w\le(1+t_{\max})\delta\), with \(t_{\max}=\max_e\tanh\beta_e\), remains valid.
* Log-supermodularity of \(W\) supplies a genuine upper decoupling ratio, but the resulting stronger intrinsic cover inequality fails. On the four-vertex path with \(\tanh\beta=1/2\) and equal weights, the intrinsic cover is \(3433/54\), exceeding \(2B_4=560/9\) by \(73/54\). The actual ambient sum is instead \(3961/96<2B_4\), and \(D-V^2A_w=5235/128>0\). Thus this finite example does not refute the native averaged conjecture. Its \(\delta=481/726>1/2\) already makes the probability upper bound trivial.

The activity identities and the stated finite fractions were checked from the manuscript's algebra and tables. The peer's enumeration program was not rerun, and no exhaustive numerical certification is claimed by this intake. Neither comparison graph is the prescribed critical cubic Gaussian family.

## 3. Consequence for the original target

The lifetime theorem supplies a stronger and useful original-normalization criterion. The native fusion obstruction explains why a geometric event for two augmented components cannot simply be substituted for that criterion or for the original physical four-point defect.

The missing assertion remains an actual-model macroscopic response: a positive surviving-pair loss, a positive original-variance jump probability, or another estimate proving a uniform non-Gaussian witness. None is supplied by the lifetime upper bounds or by the finite failures of stronger fusion intermediates. The independent fixed pure-power normalization, full field-law uniqueness and special conformal obligations remain as stated in the [current status](../output/status.md).
