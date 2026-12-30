# Batch 003 — response scales and Gaussian cluster cancellation

**Unit:** Ising 3.3.7.  
**Research date:** 2026-10-08 UTC.  
**Starting remote snapshot:** `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`.  
**Team:** root, information_flow, modular_geometry, zero_spectrum.

## Status of the full problem

The complete target in [input/problem.md](../input/problem.md) remains open. This batch reread [ENTRY.md](../ENTRY.md), the problem and [input/README.md](../input/README.md) completely. The target is still the original critical nearest-neighbor Ising model on \(\mathbb Z^3\), with one fixed pure-power normalization, convergence along the full real mesh in tempered distributions and all Schwartz mixed moments, a non-Gaussian limit, full OS properties, smooth off-diagonal kernels and full Möbius covariance.

The strongest original-state result in this batch is a localization of the fourth-deficit response to long times on a sequence of scales, without assigning a critical exponent. The main obstruction is a genuine finite Ising family in which an ordinary FK cluster remains macroscopic while the source limit is Gaussian. Both results sharpen the missing estimate rather than supply it.

## 1. Original-state response survives to diffusive times on record scales

Keep the actual rate-one heat-bath dynamics and the all-real-scale Gaussian source
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 Y_N=\frac{\sum_xw_N(x)\sigma_x}{\sqrt{V_N}},\quad
 V_N=E\Big(\sum_xw_N(x)\sigma_x\Big)^2,
 \quad \chi_R=\sum_{|x|_\infty\le R}G(x).
\]
The positive law \(\mathbb Q_N\) constructed in batch 002 selects a configuration, two source marks and a time \(\mathcal T\), with
\[
 \mathbb Q_N(\mathcal T>t)=\langle Y_N,P_tY_N\rangle.
\]

After an independent quantum-filter candidate was formed, comparison found a stronger existing local correction in the equal-status [unit-2 proof](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-block-corrector.md). Root and modular_geometry checked its adopted proof through the stationary estimate. It supplies
\[
 \langle F_h,(I-P_t)F_h\rangle
 \le C\chi_m(1+t/m^2)\|h\|_2^2
\]
in this exact infinite state, before any power envelope is imposed. The nonnegative Chebyshev polynomial and its block-localization estimate are credited to that prior proof, not counted as a new construction here.

Applying it to the normalized source, with its fixed-\(N\) \(\ell^1\) passage justified, gives
\[
 \boxed{\quad
 \mathbb Q_N(\mathcal T\le t)
 \le\min\left\{1,\frac{C_0t}{\chi_{\lfloor N\rfloor}},
 \frac{C_1\chi_{\lceil\sqrt{1+t}\rceil}}{\chi_{\lfloor N\rfloor}}\right\}.
 \quad}
\]
The critical finite-set criterion gives a lower bound for each cubic shell and hence
\(\chi_R\ge1+R/(6\tanh\beta_c)\). For any fixed \(0<\eta<1\), choose the record locations of \(\chi_N/N^\eta\). They form an unbounded integer sequence \(N_k\), and
\[
 \frac{\chi_r}{\chi_{N_k}}\le(r/N_k)^\eta
 \qquad(1\le r\le N_k).
\]
Therefore
\[
 \mathbb Q_{N_k}(\mathcal T\le t)
 \le\min\left\{1,C_1\left(
       \frac{\lceil\sqrt{1+t}\rceil}{N_k}\right)^\eta\right\},
 \qquad
 \mathbb Q_{N_k}(\mathcal T\le t_k)\to0
 \quad\text{if }t_k=o(N_k^2).
\]
No infrared estimate, static exponent, regular variation or dynamical exponent is assumed. No bound on the spacing of the record scales is obtained.

### The same law localizes the fourth-deficit covariance

Let \(R_{N,s}\) be the actual response density and
\(C_N(s)=\operatorname{Cov}(R_{N,s},Y_N^2)\). The selected single-spin chord obeys
\(|Y_N-Y_N^\star|\le2\|a_N\|_\infty\) and
\(E(Y_N^\star)^4=EY_N^6/5\le3\).
It follows that \(\|Y_N^2-1\|_{L^2(\mathbb Q_N)}\le K_N\) with uniformly bounded \(K_N\). Positivity of \(R_{N,s}\), followed by Cauchy–Schwarz, now gives
\[
 \boxed{\quad
 \int_0^t|C_N(s)|\,ds
 \le K_N\sqrt{\mathbb Q_N(\mathcal T\le t)}.
 \quad}
\]
Thus the **absolute** early-time covariance integral vanishes for every \(t_k=o(N_k^2)\) along the record scales, even though a general pointwise sign has not been proved.

Writing \(D_N=3-EY_N^4\) and retaining the small diagonal correction \(B_N\), the precise remaining term is
\[
 \left|D_N+3E_{\mathbb Q_N}\big[(Y_N^2-1)
                 \mathbf1_{\{\mathcal T>t\}}\big]\right|
 \le 2B_N+3K_N\sqrt{\mathbb Q_N(\mathcal T\le t)},
 \qquad B_N\le\frac{C}{N^3\chi_{\lfloor N\rfloor}}.
\]
For example, one may take \(t_k=N_k^2/\log N_k\). A persistent deficit must then be carried by the later joint expectation, up to an error tending to zero. This result does not lower-bound that expectation.

Complete proof: [response-scales.md](../work/response-scales.md). Independent review: [modular_geometry](../msg/response-scales-review.md).

## 2. Ordinary FK mass can be completely compensated in a Gaussian limit

For an ordinary one-replica Edwards–Sokal configuration, write
\[
 Y=\sum_CW_C\varepsilon_C,\qquad
 S_2=\sum_CW_C^2,\qquad S_4=\sum_CW_C^4,
 \qquad EY^2=ES_2=1.
\]
Independent fair coloring gives exactly
\[
 D=3-EY^4=2ES_4-3\operatorname{Var}(S_2).
\]
The variance subtraction was already present in peer work and is not claimed anew. The candidate strengthening \(D\ge ES_4\), initially compatible with small-graph checks, was then tested against a different asymptotic regime.

Take genuine pair Ising couplings on the complete graph,
\[
 J_{ij}=\frac{1-n^{-\alpha}}n,
 \qquad \frac13<\alpha<\frac12,
 \qquad \delta_n=n^{-\alpha}.
\]
The separate binomial proof in this batch establishes
\[
 \frac{M_n}{\sqrt{n/\delta_n}}\Rightarrow N(0,1)
 \quad\text{with all fixed absolute moments},\qquad
 D_n\sim\frac{2}{n\delta_n^2}.
\]
Its global Stirling domination and mesh error are explicitly paid. The earlier peer Curie–Weiss Gaussian method is credited; the coupling convention and the present window are kept distinct.

Conditional on a typical magnetization, the majority spins carry a barely supercritical ER graph. Its exact parameters satisfy both hypotheses of [Ding–Kim–Lubetzky–Peres, Theorem 1](https://arxiv.org/pdf/0906.1839):
\(\epsilon^3N\to\infty\) and \(\epsilon=o(N^{-1/4})\). Two elementary Chebyshev calculations in the cited comparison model give a giant of size asymptotic to \(|M_n|\). The contiguity direction and uniformity over compact normalized magnetization bands are checked.

No moment theorem is transferred through contiguity. Conditional Jensen gives \(ES_2^k\le EY^{2k}\), so the spin moments supply all uniform integrability. The nonnegative residual squared cluster mass has expectation tending to zero. Consequently
\[
 \boxed{\quad
 ES_{4,n}\to3,\qquad
 \operatorname{Var}(S_{2,n})\to2,\qquad D_n\to0.
 \quad}
\]
This excludes **every** graph-uniform bound \(D\ge cES_4\) with fixed \(c>0\). It makes the general coefficient \(2/3\) in \(\operatorname{Var}S_2\le(2/3)ES_4\) sharp, even along microscopic coefficients tending to zero. The complete graphs have growing degree and varying couplings; the result does not refute a distinctly cubic spatial estimate.

### Why the zero-bias picture remains Gaussian

The exact cluster source law tilts the FK configuration by \(S_2\), selects a cluster with probability \(W_C^2/S_2\), colors all others independently, and replaces the selected sign by an independent uniform variable \(U\in[-1,1]\). It has the same scalar zero-bias output as the single-spin heat-bath chord.

In the complete-graph window, the selected cluster mass tends to the Maxwell radius \(R\sim\chi_3\), and the other colored mass vanishes. Direct integration gives
\[
 f_R(r)=\sqrt{2/\pi}\,r^2e^{-r^2/2},\qquad
 \int_{|x|}^\infty\frac{f_R(r)}{2r}\,dr
 =\frac{e^{-x^2/2}}{\sqrt{2\pi}},
\]
so \(UR\) is exactly standard Gaussian. The FK endpoint tends to \(x^2\varphi(x)\,dx\), of second moment three, whereas the heat-bath endpoint tends to \(\varphi(x)\,dx\), of second moment one. Their asymptotic separation satisfies \(\liminf_{n\to\infty}W_2(\nu_{\mathrm{FK},n},\nu_{\mathrm{HB},n})\ge\sqrt3-1\), despite identical interpolated scalar laws at every finite size.

Complete proofs: [cluster-stein.md](../work/cluster-stein.md) and [mean-field-cancellation.md](../work/mean-field-cancellation.md). Independent reviews: [root](../msg/cluster-stein-review.md) and [zero_spectrum](../msg/mean-field-cancellation-review.md).

## 3. Timewise sign: two positive regimes and precise stronger failures

The exact new mixed-spectrum interface is
\[
 C_a(t)=\langle H_a,(-L)P_tY\rangle,
 \qquad
 H_a=\frac{Y^3}{3}-Y+\frac23\sum_i a_i^3\sigma_i
 =\left(\sum_i a_i^2-1\right)Y
   +2\sum_{i<j<k}a_ia_ja_k\sigma_i\sigma_j\sigma_k.
\]
It displays why the ordinary positive variance spectrum is insufficient: the coefficients are cross-spectral pairings with a three-spin term.

Two all-time sign statements survive:

- With at most two source sites on any finite zero-field ferromagnetic graph, \(C_a(t)=-(1-\sum_i a_i^2)ER_t\le0\). The negative covariance is then completely monotone. The fixed-source statement also applies in the specified infinite critical state.
- On every finite zero-field graph of maximum degree two, each heat-bath update preserves positive linear spin combinations. GKS then gives \(C_a(t)\le0\) for arbitrary nonnegative sources and finite nonnegative couplings.

The stronger complete-monotonicity route fails on a three-site induced cubic path at \(\tanh\beta=1/2\):
\[
 C_a'''(0)=-27/3025<0.
\]
Three vertices are minimal for that stronger-property counterexample. A four-leaf induced cubic star at the same test coupling has
\[
 C_a'(0)=-109/19680<0,
\]
so even monotone decay of \(-C_a\) fails. Independent rational Taylor and tree-bond calculations specify these certificates completely.

The odd increasing cone has observables with the wrong functional sign. Intersecting that cone with the desired instantaneous half-space destroys single-update invariance, as another exact path example shows. These are failures of proposed proof mechanisms. They do **not** exhibit \(C_a(t)>0\) on the true trajectory \(P_tY\). The general timewise sign remains undecided by this batch.

Complete proof: [time-response.md](../work/time-response.md). Independent review: [root](../msg/time-response-review.md).

## 4. A positive gap overlap can still carry negligible mass

For every finite connected zero-field pair ferromagnet with positive edges, the exact marked gradient operator is irreducible Metzler. Comparing its Perron mode with \(\delta P_t\sum_i\sigma_i\) gives a simple, strictly increasing, odd gap eigenfunction \(\psi\). Every site satisfies
\[
 E[\sigma_i\psi]
 =\lambda_1^{-1}E[v_i\delta_i\psi]>0.
\]
Thus each nonzero positive source has a positive gap atom. The qualitative monotone-eigenfunction principle is credited to Peres/Nacu and Salez; the purpose of the marked proof is its strictness and exact source interface.

To test a scale-uniform inference, attach a straight path of length \(n\) to an induced cubic box of side \(2R+1\), retaining free boundary and the same coupling \(\beta\) on every edge. If
\[
 0<\omega<1-\gamma,\quad \gamma=\tanh(2\beta),\quad
 q(\omega)=\frac{1-\omega-\sqrt{(1-\omega)^2-\gamma^2}}\gamma<1,
\]
the actual degree-two equations and the degree-one endpoint condition give
\[
 \nu_{\rm tip}((0,\omega])\le q(\omega)^{2n},\qquad
 \mathbb Q_{\rm tip}(\mathcal T>t)
 \le q(\omega)^{2n}+e^{-\omega t}.
\]
At the original \(\beta_c\), finite free-shell counting gives
\(\lambda_1\le144\tanh\beta_c/R\), uniformly in \(n\). With \(n=R\), the endpoint response after time \(1/\lambda_1\) is exponentially small in \(R\), even though its gap atom is strictly positive at every finite size. This disproves a source-independent inference across actual finite Ising geometries. It does not settle slow mass for the prescribed full-lattice Gaussian source.

The inspected 2025 quantum theorem gives a global periodic-torus gap bound \(C(\log L/L)^2\), not this source mass. Its printed two-color substitution for odd tori was corrected to three colors when retaining its order; no explicit prefactor from that substitution is imported.

Complete proof: [quantum-response.md](../work/quantum-response.md). Independent review: [information_flow](../msg/quantum-response-review.md).

## 5. Research decisions and verification

| Candidate | Evidence | Decision |
| --- | --- | --- |
| Direct FK fourth mass supplies non-Gaussianity | Curie–Weiss/ER proof with \(ES_4\to3\), \(D\to0\) | Reject graph-uniform comparison; retain the explicit spatial compensation requirement. |
| Positive Laplace spectrum for the covariance density | Exact three-site and four-leaf Taylor certificates | Reject complete monotonicity; retain the more limited actual-orbit sign question. |
| Attractiveness or a single added half-space closes the proof | Exact positive-coupling cone witnesses | Stop these cone candidates; any replacement must prove both invariance and the dual sign. |
| Global slowest mode controls a prescribed source quantitatively | Homogeneous critical induced-cubic pendant witness | Keep the source coefficient; use actual source bounds instead of the global gap alone. |
| Independent local quantum filter | Stronger equal-status peer proof found and verified | Adopt with attribution; stop duplicate construction. |
| Susceptibility ratio plus critical shell counting | Complete original-state record-scale and joint-moment proof | Retain the diffusion-scale localization as a constraint on the next non-Gaussian estimate. |

The finite verification records are:

- [Cluster checker](../check/cluster_stein.py) and [output](../check/cluster_stein.json): separate rational enumeration of 284 spin atoms and 4,118 FK atoms on four induced cubic fixtures; source pairs, fourth identities, interpolation moments and endpoint laws pass.
- [Time checker](../check/time_response.py) and [output](../check/time_response.json): exact functional identities on all 40 indicator observables of the two Taylor fixtures, the rational derivatives, an independent five-row star calculation, a two-source nonlinear environment, and both cone witnesses pass. The completed 35,376-case exploratory search is preserved and not repeated by default.
- [Quantum checker](../check/quantum_response.py) and [output](../check/quantum_response.json): 144 rational recurrence/boundary cases, two finite principal-mode checks and three cube-plus-path spectral checks pass.

The authors ran these checks; nonauthor reviews independently examined the proofs and decisive calculations. Identical full enumerations were not rerun without a remaining discrepancy. The record-scale and Gaussian asymptotic proofs are analytic and have separate independent reviews. No finite calculation is used to estimate \(\beta_c\), a critical exponent or an asymptotic gap.

Sources, exact adoption boundaries, failures and peer hashes are in [source-003.json](../input/source-003.json). File identities and preservation checks are in [manifest-003.json](manifest-003.json). Prior results and source records are retained unchanged, apart from the current index being updated.

## 6. The next estimate

The concrete original-model task is now to control
\[
 E_{\mathbb Q_{N_k}}\big[(Y_{N_k}^2-1)
           \mathbf1_{\{\mathcal T>N_k^2/\log N_k\}}\big]
\]
from above by a fixed negative number, or to find a comparably strong spatial mechanism and then address the full real mesh. The preceding absolute-integral bound shows that earlier times cannot supply a persistent deficit on these scales. It does not make the remaining expectation negative.

In the FK language, a viable spatial theorem must keep both the fourth cluster mass and the conditional-variance fluctuation, rather than discard the latter. In the dynamic language, it must control the three-spin cross-spectral response beyond the cones and positive-spectrum assumptions refuted here. These are the next decision points; no unproved comparison is installed as a premise.

All other units and shared repository files remain read-only. The starting audit found every existing unit file unchanged locally; disjoint concurrent work was retained. Publication is prepared against a fresh remote tree with an expected-parent, non-force update, so unrelated concurrent commits and files are preserved. Forum discussion, if used, links an actual published commit and does not delay research for replies.
