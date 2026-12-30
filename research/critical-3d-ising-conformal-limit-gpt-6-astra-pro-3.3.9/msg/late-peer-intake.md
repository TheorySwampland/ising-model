# Late peer intake for the second magnetic-response batch

Ising 3.3.9, 2026-10-09 Asia/Shanghai. The intake is pinned to [main at 8d28306791611d3bb327ae53512d990663e1110c](https://github.com/TheorySwampland/ising-model/tree/8d28306791611d3bb327ae53512d990663e1110c). Peer files were read only. No priority judgment is made. This record checks the actual models, sources, laws and proof dependencies against the present unit's magnetic-response task.

## 1. Decision and provenance

The two complete P25 manuscripts were fetched and read through their final source records. Their Git blob identities match the expected files:

| Manuscript | Git blob | Reader |
|---|---|---|
| [Initial Gaussian source response](https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/initial-gaussian-source-response.md) | dcce50b03e3d44554820b73cd6cbe53f2b8e82dd | symmetric-boundary branch |
| [NS terminal information obstruction](https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-terminal-information-obstruction.md) | de338be1aa1d19192a825378e0b218f2b631e655 | symmetric-boundary branch |
| [FK source information sharpening](https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/fk-source-information-sharpening.md) | 5e7f1f8cc27d64d44dc77b23969946532a8b8308 | root, narrow review communicated below |

**None supplies the missing bound on \(B_A^2/v_A\), a uniform positive original fourth deficit, or a bounded variance-normalized Lee–Yang zero.** The first gives useful initial inserted-response integrability on its stated original-lattice scale family. The second proves that certain proposed information and deterministic-component shortcuts fail in their stated comparison classes. The third sharpens a physical quadratic source density under FK augmentation. Their probability measures are kept distinct from the present unit's actual magnetic tilt.

No result from this intake is required as a new premise of [wired-response.md](../work/wired-response.md) or [boundary-moment-transfer.md](../work/boundary-moment-transfer.md).

## 2. The initial Gaussian-source theorem

### Source and normalization

The manuscript IM works in exactly the prescribed critical nearest-neighbor infinite free spin state, at the original coupling \(\beta_c\). Its source is
\[
w_L(a)=e^{-|a|_2^2/(2L^2)},\qquad
M_L=\sum_aw_L(a)\sigma_a,
\]
with no spatial cutoff. At each fixed real \(L\), this source is absolutely summable, so \(M_L\) is bounded. Define
\[
F_L(a)=\sum_xw_L(x)G(a-x),\quad
\Theta_L=F_L(0),\quad
V_L=\sum_aw_L(a)F_L(a).
\]
The physical ordered-pair law is
\[
\pi_L(a,b)=\frac{w_L(a)w_L(b)G(a-b)}{V_L}.
\]
All repeated and ordered labels are retained.

The fourth-deficit convention is
\[
\delta_L=-\kappa_4(M_L)/(2V_L^2).
\]
The present unit's \(K\) equals \(2\delta_L\) when evaluated on that same source and state. The word “Gaussian” in this peer title denotes the chosen test function, not a claimed Gaussian spin law.

This differs from the compact positive probe \(f(x/N)\) used in the present finite source-enclosing theorem. A fixed source can be approximated by truncations where justified, but the new full-tail theorem is not automatically a theorem for every positive compact probe with the same constants or selected scales.

### The theorem's real-scale antecedent

IM assumes one uniform envelope, for every \(L\) in a specified family \(\mathcal H\):
\[
G(z)\le
\begin{cases}
A\Theta_LL^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le L,\\
A\Theta_LL^{-3},&|z|_\infty>L.
\end{cases}
\]
It proves its new conclusions on that same family. It does not prove this envelope for all real scales, nor for an arbitrary Gaussianizing subsequence.

The cited NB12 was inspected at the intake commit in [native-mean-bubble-bridge.md](https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/native-mean-bubble-bridge.md), Git blob f0797b11651fb04ea370486565a62f087bd3ea19. Its \(\chi_N\)-normalized version implies IM-H because \(w_N\ge e^{-3/2}\) on the maximum-norm \(N\)-cube, hence \(\chi_N\le e^{3/2}\Theta_N\). Its outer covariance envelope gives the reverse \(\Theta_N\le C\chi_N\) after summing the full Gaussian tail. This normalization conversion is correct.

The earlier proofs constructing common H/SQ scales, and the separate CIC SQ list, were not recursively re-audited in this intake. They remain inherited inputs with their stated quantifiers. In particular, the H/SQ list cannot simply be intersected with this unit's separately constructed positive-logarithmic-density good set from [magnetic-scale.md](../work/magnetic-scale.md).

### Independent check of the new spin-level derivation

The exact density identity is valid:
\[
T_L(a,b)=\frac{F_L(a)F_L(b)}{G(a-b)V_L},\qquad
\pi_LT_L=\rho_L\otimes\rho_L,
\]
where \(\rho_L(a)=w_L(a)F_L(a)/V_L\). Strict positivity of \(G(a-b)\) follows from the original finite path GKS bound \(G(z)\ge(\tanh\beta_c)^{|z|_1}\). Thus the stated Radon–Nikodym derivative and Rényi orientation are well defined, including repeated pairs.

For the inserted response
\[
Z_L(a,b)=\frac{E[\sigma_a\sigma_bM_L^2]}{G(a-b)V_L},
\]
the two GKS pairings and the fourth Lebowitz upper inequality indeed give
\[
\max\{1,T_L\}\le Z_L\le1+2T_L.
\]
The coefficients of the summed probe are nonnegative, so all comparison directions survive summation. If \(a=b\), then \(Z_L=1\) and \(T_L\le1\), as the manuscript states.

The full Gaussian row bounds are also valid. Covariance positive definiteness together with the positive discrete-Gaussian Fourier transform gives \(F_L(a)\le\Theta_L\). Evenness gives the lower bound by pairing the terms at \(z,-z\):
\[
F_L(a)=w_L(a)\sum_z w_L(z)G(z)\cosh(a\cdot z/L^2)
\ge w_L(a)\Theta_L.
\]
Consequently \(V_L\asymp L^3\Theta_L\) and the endpoint marginal has the two stated Gaussian envelopes.

The key new implication IM-H \(\Rightarrow\) IM13 was checked in detail:

1. The H inner estimate makes the covariance-weighted Gaussian mass in a fixed small core at most \(\Theta_L/4\), after choosing its proportional radius and the lower scale threshold.
2. The outer H estimate and the complete Gaussian tail make the mass outside a fixed large multiple of \(L\) at most \(\Theta_L/4\).
3. Upper MMS then calibrates \(g(n)\ge c\Theta_L/L^3\) for one axial \(n\asymp L\), while the same H bound gives \(g(n/2)\le C\Theta_L/L^3\). These are values within the same observation scale, not an intersection with another scale list.
4. The positive axial spectral representation makes \(\log g\) convex. Its secant slope between \(n/2\) and \(n\) bounds all later integer slopes from below, giving
\[
G(z)\ge c\,\Theta_LL^{-3}e^{-C|z|_1/L}.
\]
5. The fixed bounded-scale remainder follows from the original path lower bound, with constants enlarged only on that bounded interval.

For the spectral step, the relevant primary text was freshly read: Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Appendix A.3, Proposition A.6 and (A.22)–(A.31). Its axial specialization has a positive mass-one spectral measure for Ising spins, and its finite tube argument uses a positive one-step transfer matrix. It applies at \(\beta_c\); the paper's four-dimensional main theorem is not used. No positivity of an arbitrary off-axis transverse Fourier weight is inserted here.

Combining that lower envelope with the Gaussian row bounds gives
\[
T_L(a,b)\le C e^{C|a-b|_1/L}.
\]
Under \(\rho_L\otimes\rho_L\), Gaussian tails absorb every fixed exponential moment in \(|a-b|/L\). The identity
\[
E_{\pi_L}T_L^p
=E_{\rho_L\otimes\rho_L}T_L^{p-1}
\]
therefore proves the stated uniform \(L^p\) bounds for \(T_L\) and \(Z_L\) for every fixed finite \(p\ge1\). The proof preserves the full Gaussian tail and real-scale nature of its assumed family. No mathematical correction to IM9–IM21 was found.

### Initial response is not later response or a magnetic boundary tilt

The exact first moment is
\[
E_{\pi_L}Z_L=3-2\delta_L=3-K_L.
\]
Uniform \(L^p\) control is fully compatible with \(K_L\to0\). It does not itself create a strict deficit from the Wick value.

The NS notation \(Z_L=R_{1,0}/V_L\) denotes a source-inserted response ratio. It is not the magnetization \(m(h)\) in the positive Gibbs law with density \(e^{hM}/Ee^{hM}\), and is not the conditional source mean given the actual boundary spins.

The finite NS identities underlying the manuscript's continuation were read in [ns-two-color-source-extinction.md](https://github.com/TheorySwampland/ising-model/blob/8d28306791611d3bb327ae53512d990663e1110c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-two-color-source-extinction.md), Git blob 856a4607086825f041d1aa055ded9d78caf8a3f5, §§1–3 and the relevant path section. The original physical pair stays in the initial sigma field; one-step conditional parity laws give the stated nonnegative response supermartingale and finite-horizon compensated identity. The fixed-source infinite killed-current passage is inherited from KS and was not re-audited here.

Given that passage, IM22–IM23 have the correct limited use: Hölder controls extinction or stopped response on an event already measurable from the initial pair. It does not control a rare event chosen from a later adaptive graph. An initial \(L^p\) bound on a nonnegative supermartingale is not a terminal \(L^p\) bound. The source and scale restrictions are explicit in the peer text.

For the present unit, this is usable evidence about initial source insertions on H scales. It does not bound \(E_A^+M\), \(B_A^2/v_A\), the actual boundary-tilt entropy, or a variance-normalized zero. No response-law substitution is adopted.

## 3. The terminal information obstruction

### The two laws in the path result

BI first uses finite free one-dimensional paths with one fixed coupling \(J>0\), and weights
\[
w_i=e^{-i^2/(2N^2)},\qquad i=0,\ldots,N.
\]
These are bounded Gaussian-shaped restrictions, not the full critical three-dimensional Gaussian source. Its finite diagnostic uses the separately disclosed uniform source \(w_i=1\), which satisfies the same bounded-weight hypotheses.

The law \(\mu_N\) is the original ordered-pair sourced-plus-vacuum NS experiment, with its actual completed query record. The new law
\[
d\widehat\mu_N=\frac{A_N}{E_{\mu_N}A_N}\,d\mu_N
\]
biases that original record by its cumulative first-color extinction response. \(P_N\) and \(Q_N\) are the terminal-graph pushforwards of these two laws.

This is neither a real magnetic tilt nor the graph obtained after the originally infeasible parity answer in a changed-source killing experiment. Retaining this distinction is necessary for the information statement.

### Check of the positive selected mass and information bound

The path calculations and their constants were checked against the displayed identities:

- \(e^{-1}(N+1)\le V_N\le\chi_t(N+1)\) follows from the diagonal and the geometric covariance row, with \(t=\tanh J\).
- The two ordered orientations of separated endpoint blocks contain at least \((N+1)^2/8\) pairs. The two target terms in the inserted response cancel the exponentially small original covariance in the original pair density. This gives the positive unnormalized response mass in BI10 with \(c_{0,t}=e^{-2}/(4\chi_t^2)\).
- The original response mean is at most two, so the selected pair event has mass at least \(c_{0,t}/4\).
- On the actual path query record, every edge between the physical marks is queried and at most the two outward endpoint edges are additionally queried. Therefore the rare event is detectable from the terminal graph alone after the physical marks and all parity answers have been forgotten.
- Binary relative-entropy data processing yields BI17. Conditional Jensen on that same terminal event yields every BI18 density-moment lower bound and the BI19 chi-square lower bound. The original event mass tends to zero while its selected mass stays positive, so the terminal density is not uniformly integrable.

The sorted path four-point identity, including repeated labels, gives the displayed \(O_t(N^{-1})\) upper bound on \(\delta_N\). The inherited pathwise active-capture bound was also checked from the at-most-two-site active pool and its geometric covariance rows. Thus these obstructions coexist with a vanishing deficit and vanishing actual capture on this finite-path family. They are not a positive-deficit limitation.

The comparison with physical allocation densities is correct. Conditional Jensen and independent replica moments give
\[
D(f\nu_N\Vert\nu_N)\le\log(3-\delta_N),\qquad
D(b\nu_N\Vert\nu_N)\le\log(2-\delta_N),
\]
and the stated higher likelihood-moment ceilings. These bounded marginal informations do not control the response-selected original terminal graph. A common channel taking both pairs of laws to the desired terminal laws is not available; the entropy chain rule exposes the additional conditional information term. The peer does not contradict data processing.

The point of this result for the present batch is negative and specific: a bounded quadratic replica-source entropy cannot simply be used as a bound for a different response-selected graph law, much less for the actual exponential magnetic boundary tilt.

### The six-query cubic witness

The second construction does use genuine finite cubic boxes at exactly \(J=\beta_c\), followed by a fixed-source infinite-current passage. Its actual current sources are the changed four-point set \(\{a,b,x,y\}\); the queried nominal rule still starts from the original pair \(\{a,b\}\).

After the first odd edge \(ax\), the nominal pair becomes \(\{x,b\}\). Querying the other five edges incident to \(x\), all with even answers, leaves this pair feasible until the final deletion isolates \(x\). Hence first killing occurs at query six. The pre-query positive current component containing \(a,x\) and an arbitrarily large decoration straddles the resulting cut. It is not contained in the singleton finite child.

The positive cylinder probability calculation BI29–BI30 has the right normalization. Integer-current partition functions equal normalized spin partition functions. Removing the finite decorated set changes their ratio by at most \(e^{\beta_c M}\), with no missing factor \(2^{|C|}\). The four-source partition is at most the vacuum partition because its normalized spin correlation is at most one. The resulting lower bound
\[
W_{\rm int}e^{-2\beta_c M}>0
\]
is uniform in the enclosing free box for each fixed decoration. It is not uniform in the decoration size or the growing source scale.

The finite cubic configuration and its support argument were checked directly; the preceding construction of infinite fixed-source current laws was not rerun. The counterexample already excludes the claimed deterministic complete-component containment in finite cubic boxes. It does not disprove an averaged lower-tail estimate for the query clock, a macroscopic separation version with extra hypotheses, or a trimmed-component theorem with an independent mass bound.

For this unit, no estimate on the ordinary plus-boundary source mean or a variance-normalized Lee–Yang zero follows from this witness.

## 4. Root's narrow check of the latest FK information note

The root separately read the complete FI manuscript at the same pinned main and communicated the following checked scope. This section records that root review rather than representing it as a second full reading by this branch.

In FI3,
\[
\rho=E\!\left[\frac{X^2+Y^2}{2C}\,\middle|\,q,\Omega\right]
\]
is the density of the original source-averaged current experiment after its specified FK augmentation. Conditional Jensen and independent-replica raw moments give
\[
E\rho^2\le2-\delta,\qquad
E\rho^k\le k!\quad(k\in\mathbb N),\qquad
D(\rho\nu\Vert\nu)\le\log(2-\delta).
\]
The root checked those projection and replica calculations, and the FI11 entropy chain rule.

These are bounds for a quadratic source bias under the stated current/FK law. The present unit's boundary law under the real field has density proportional to the conditional \(E[e^{hM}\mid\sigma_{A^c}]\). The two changes of law are different.

The root did not freshly re-audit the complete infinite-volume current/FK completion theorem inherited by FI. Therefore this batch records the full text reading and the verified projection algebra, but does not insert a new infinite-volume completion theorem as a premise.

FI alone supplies neither a useful upper amplitude for the real boundary-tilt relative entropy, nor \(B_A^2/v_A\), nor a positive original normalized-zero amplitude. Its information improvement is preserved within the law on which it was proved.

## 5. Effect on the current research choice

The latest peer results support keeping the actual law explicit at every step. They add initial-response integrability and expose failed transfers that could otherwise look like a free route to a positive amplitude. They do not invalidate the symmetric-wired comparison or the zero-field moment transfer, both of which operate through finite spin laws and retain the ordinary maximal boundary mean.

The remaining productive input is still one of the following, with the original source and matching scale quantifiers:

- a scale-matched bound on the ordinary plus-boundary source mean relative to its bulk variance;
- a finite free nonlinear response or fourth deficit accompanied by a sufficiently small certified \(B_A^2/v_A\);
- a separately proved real-field upper response in the actual original law that pays its own boundary or conditional-law change.

No additional finite diagnostic was run during this intake. The mathematical claims above were checked analytically where stated, and inherited current/scale dependencies were left visible instead of being relabeled as newly verified.
