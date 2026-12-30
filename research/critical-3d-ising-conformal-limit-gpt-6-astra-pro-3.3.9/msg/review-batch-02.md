# Root review of the second-batch comparisons

Unit Ising 3.3.9. Review date: 2026-10-09, Asia/Shanghai. The root read the complete current versions of [wired-response.md](../work/wired-response.md), [conditional-response.md](../work/conditional-response.md), and [field-screening.md](../work/field-screening.md), and independently reconstructed their important comparisons. The root is the author of [boundary-moment-transfer.md](../work/boundary-moment-transfer.md); its non-author review is kept separately in [review-boundary-moment-transfer.md](review-boundary-moment-transfer.md).

## Primary source scope

Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/pdf/2107.09243v3), was read for the finite graph and arbitrary background-field convention, Theorem 1.1, the full finite induction including Lemma 2.1, and both deductions of Corollary 1.3. The proof reduces the general induction step to a scalar mixture inequality; the common field in that mixture is chosen to control the weighted difference, rather than to make two mixtures separately equal. No unjustified common-mixture equality is used by the unit. The theorem compares symmetric positive increments around an arbitrary background. It does not say that arbitrary signed-field rays have monotone susceptibility.

Ott, [arXiv:1810.06869v2](https://arxiv.org/abs/1810.06869v2), was read for the graph/field convention, the integer-current definitions and switching formula in §§2.2–2.4, the complete Lemma 3.2 proof, and Appendix A.1. The accessible unversioned [PDF](https://arxiv.org/pdf/1810.06869) identifies itself as v2, dated 26 June 2019. The explicitly versioned PDF endpoint failed in this root access; the paper itself was available through that version-identified PDF. The finite prefactor is the untruncated two-point function at the same positive field. The full Ornstein–Zernike theorem is not audited or adopted here.

## Wired response: accepted with two presentation corrections

The graph operation is legal before the infinite-volume limit. All source lies in the retained graph \(A\); every exterior vertex has zero source field. Increasing auxiliary ferromagnetic bonds between exterior vertices increases the positive-source mean by ordinary GKS. Infinite auxiliary coupling identifies those vertices with one zero-field ghost, keeping the original internal couplings and summing actual crossing-edge multiplicities. The comparator no longer depends on the outer free box once that box includes every neighbor of \(A\).

The two DSS substitutions are distinct and both valid. With \(F_b(h)=\log Z_A(b+hw)\), define
\[
q(h)=\tfrac12(F_b(h)+F_b(-h))-F_b(0),\qquad
\alpha(h)=\tfrac12(F_b(h)-F_b(-h)).
\]
Using background \(b\) and increment \(hw\) gives \(q'(h)\le m_{\mathrm f}(h)\). Using background \(hw\) and increment \(b\), together with spin flip, gives \(0\le\alpha'(h)\le B\). Thus
\[
m_{\mathrm{sw}}=q'+\alpha'\tanh\alpha
\le m_{\mathrm f}+B\tanh(hB).
\]
The zero-field ghost is reweighted under the magnetic experiment. It is not kept fair at positive \(h\). Integration and the zero-field derivative produce the log-mgf and variance bounds. Fixed bounded source and fixed \(A,h\) justify the prescribed outer free limit without a scale-dependent limit interchange.

Two presentation corrections were requested and applied by the branch: the missing plus sign in WR27, and replacement of an ambiguous boundary-distance condition by the precise inclusion \(x+\Lambda_R\subset A\) for every source site. No mathematical change to WR3–WR17 was necessary.

The finite interval certificate has the correct GKS direction: a free variance at \(\beta_-\) is a lower input, whereas a positive-source wired response at \(\beta_+\) is an upper input when \(\beta_-\le\beta_c\le\beta_+\). The centered plus covariance and the fourth cumulant are not used as coupling-monotone quantities.

The two-spin exterior-source example correctly diagnoses why a small local box cannot silently have a zero-field ghost. Its omitted field changes the response slope from \(1+\tanh J\) to \(1\). The weak-coupling star example is also valid: its variance difference tends to \(b^2\), and its response difference tends to \(b\tanh(bh)\). It establishes sharpness within the broad finite ferromagnetic class, with no claim that its changing graph and couplings represent the critical cubic lattice.

The [independent checker review](review-wired-check.md) specifies exactly which rational identities were sampled. No fresh run of the old first-batch suite was needed.

## Actual conditional boundary: accepted

The full source is \(M_A+M_B\). The factor \(e^{hM_B(\eta)}\) in the conditional generating function is required. DLR gives the finite signed boundary field on \(A\), so DSS bounds its conditional source variance for every real \(h\). This yields \(0\le a_\eta(h)\le Ch^2/2\), with \(a_\eta=\log E[e^{hM}\mid\eta]-hE[M\mid\eta]\).

The true boundary likelihood is exactly
\[
\frac{d\nu_h}{d\nu}=\frac{E[e^{hM}\mid\eta]}{Ee^{hM}}.
\]
Writing it relative to the predictor tilt \(\pi_h\) gives a bounded extra tilt \(e^{a_\eta}/E_{\pi_h}e^{a_\eta}\). If \(\ell=Ch^2/2\), its log partition function \(k(s)\) has \(k''(s)\le\ell^2/4\). The two relative entropies are the integrals with weights \(s\) and \(1-s\), respectively. Therefore each is at most \(\ell^2/8\), and Pinsker gives TV at most \(\ell/4\). This verifies (3.8), including both entropy directions.

Pairing \(\eta,-\eta\) cancels the observed-source terms in the frozen response. DSS with increment \(hw_A\) bounds the remaining symmetric difference by the zero-background response. Therefore \(0\le\overline m(h)\le m_A^{\mathrm f}(h)\), and
\[
0\le \log L(h)-D_{\mathrm{KL}}(\nu\Vert\nu_h)
\le \log L_A^{\mathrm f}(h)\le Ch^2/2.
\]
This is a reverse entropy, and its orientation is essential. The FKG argument for \(H'(h)\ge0\) is valid: both the conditional generating function and conditional response are increasing functions of the observed spins for \(h\ge0\), and their actual zero-field marginal is associated.

The lower entropy bound at \(h=1/\sqrt V\) follows from \(L(h)\ge1+Vh^2/2\). The response gap follows from the original Lee–Yang response lower bound and \(K\le2\). If \(C/V\le1/2\), the constants are
\[
H\ge\log(3/2)-1/4,\qquad
m-\overline m\ge\sqrt V/4.
\]
Neither constant is a lower bound for the fourth deficit.

The TV lower bound has the correct direction and adequate moment control. Conditional Jensen gives \(E_\nu P^4\le EM^4\le3V^2\); Cauchy–Schwarz and \(L(2h)\le e^{2Vh^2}\), \(L(h)\ge1\), give \(E_{\nu_h}P^2\le\sqrt3Ve^{Vh^2}\). The signed-measure Cauchy–Schwarz inequality then bounds the squared mean change by \(2\,\mathrm{TV}\) times the sum of the two second moments. At the half-variance point this proves
\[
\mathrm{TV}(\nu_{1/\sqrt V},\nu)
\ge[32(1+\sqrt3e)]^{-1}.
\]
No reverse use of Pinsker is involved.

The independent dimers are a common-boundary conditional projection, not a sum of predictors conditioned on different sigma algebras. The exact values \(C/V=1/3\), \(Q/V=3/4\), and \(K=5/(3n)\to0\) therefore refute the proposed universal replacement of the worst boundary mean squared by \(Q\). The finite family is explicitly outside the target critical geometry.

### Grid adoption

The root separately fetched and read the complete Ising 3.3.8 [amplitude-mechanism.md](https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/amplitude-mechanism.md), Git blob 0641ddbb052f865b888ba03927bf1573dc36a0a0. The part adopted here is its DLR cell product structure, conditional concentration, pressure comparison and source-variance scale estimate (§§2–4 and 6).

For a direct check, each cell has max-norm diameter below \(R\); its finite free two-point function is at most the actual infinite one. The row sum is at most \(\chi_R\), so \(C_{N,R}\le\chi_R\sum_xw_N(x)^2\). Combined with the already audited \(V_N\asymp_f N^3\chi_N\), \(\chi_R\le CR^2\), and \(\chi_N\ge cN^{4/3}\), this gives the all-real-scale rate \(C_{N,R_N}/V_N=O_f(N^{-2\delta})\). The proof requires no pointwise critical exponent or pure-power amplitude. The strict susceptibility refinement and the peer's broader field/mixed-moment theorem are not needed for this particular rate.

Thus the grid entropy consequence is supported by actual model estimates. Its grid becomes dense in physical coordinates; no claim of reconstruction from one fixed continuum boundary is made.

### Conditional checker

The complete [conditional_response.py](../check/conditional_response.py) was statically checked. Its source \(\sigma+\tau\) is even-valued, so \(e^{hM}=r^{M/2}\) is exactly rational at \(r=3\), including negative exponents. The zero-field weights \(q=3\) on aligned configurations and \(1\) on anti-aligned configurations represent precisely \(e^{2J}=3\). The likelihood, predictor, residual variance and conditional responses use the correct denominators.

The entropy test uses \(e^{2H}=[4p_+p_-]^{-1}\) because the original boundary is a fair sign, and \(e^{2\Psi}=F_+F_-\). Their product is exactly \(L^2\), avoiding any approximate logarithm. The independent-replication fourth defect is additive, and the \(n=10\) inequality \(1/6<8/45\) is a strict, correctly directed refutation. The saved 33-assertion output is a focused calibration, not a lattice-critical estimate. The root found no concrete remaining risk requiring another execution.

## Field screening: accepted with restricted failure scope

The finite F2 insertion proof preserves every source parity, including the ghost's. Starting from selected ghost coordinates all zero, adding arbitrary even currents yields disjoint image families whose summed weight is multiplied by \(\prod\cosh g_z\). This proves the absence probability bound. It does not assume independence of current edge coordinates.

The switching representation F3 was checked against Ott's §2.4 and Lemma 3.2. Its source pairing is \(\{x,y\}\) plus a vacuum current on the augmented graph, and its prefactor is \(G_g(x,y)\). In F4, condition on the first current only. If its component avoids the ghost, parity puts both marks inside it. Avoidance of the ghost by the sum of the two currents forces every direct ghost edge of the independent vacuum current from that component to be absent. F2 gives the displayed upper bound. It deliberately discards possible alternating connections, which can only weaken the upper bound.

For the original compact source, \(\sum g_{N,z}^2=t^2\sum w_{N,z}^2/V_N=O_f(\chi_N^{-1})\). Therefore every even-insertion factor lies between \(e^{-O_f(\chi_N^{-1})}\) and \(1\), uniformly in the selected component and outer volume. This proves that this factor alone cannot give a fixed suppression. It does not upper-bound the true magnetic deficit or the first-current ghost probability.

F11 integrates the response to the ordinary finite boundary field \(k_z\). Every internal field is at least \(h\), and every boundary attachment site has graph distance at least \(R\) from the cube center. F7 and \(\sum k_z=\beta_c|\partial_e\Lambda_R|\) give the stated surface bound. The subsequent homogeneous-field infinite limit is taken with \(h\) fixed. The normalized-field estimate \(R\log\cosh h_N=O_f((N^2\chi_N)^{-1})\) for \(R\asymp N\) is correct and explains its inadequate scale.

Finally, F14 retains the factor \(1-m_y^2\) from the binary conditioning proof of DSS. Multiplying by nonnegative source coefficients proves F15. In the total-variance identity, moving the conditional-variance upper bound to the other side gives a **lower** bound for the exterior predictor variance, precisely F16. A claimed upper bound after this move would have the wrong sign. No entrywise-to-positive-semidefinite inference for signed probes is used.

## Status after review

The three mathematical notes have usable finite or actual-state conclusions with all domain, source, normalization and volume-limit restrictions displayed. No positive critical-scale fourth amplitude, no pure-power normalizer, and no full scaling/conformal limit was obtained. The new root moment transfer and the complex-zero continuation use these comparisons as finite inputs, with their own independent review records.
