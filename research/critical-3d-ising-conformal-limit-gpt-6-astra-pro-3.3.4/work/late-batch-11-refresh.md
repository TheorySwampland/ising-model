# Bounded late refresh: full-mask relative cubic calibration

Batch 11. Author/reviewer: ghost_geometry11. **Conclusion: the newly arrived relative calibration passes this independent key-algebra check at its retained input scope. It sharpens a scalar original-mask cubic trial, still proportionally to the square of the original fourth deficit. It does not change the unresolved amplitude or the scope of this batch's OC/MC results.**

## 1. Fixed refresh and exact source depth

The late reference is [1a3d3e4fae42f2d101a6b576231a76204ea5b7a9](https://github.com/TheorySwampland/ising-model/tree/1a3d3e4fae42f2d101a6b576231a76204ea5b7a9), tree 5e8006cd5b3478e7321e3a916b7bd898d2b2f8ee. The two new unit-3.3.2 files were read completely. Two historical files were downloaded only to read the specified input interfaces. All four exact byte objects were checked against that fixed tree.

| Unit-3.3.2 source | Bytes / LF | Git blob | This review's reading depth |
| --- | ---: | --- | --- |
| [complete-mask-relative-calibration.md](https://github.com/TheorySwampland/ising-model/blob/1a3d3e4fae42f2d101a6b576231a76204ea5b7a9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-relative-calibration.md) | 16153 / 353 | 5d294317a0bbc247aebcc3e14108e584c2c64622 | Complete CM1–CM28, proofs, all limit and scope paragraphs |
| [review-complete-mask-relative-calibration.md](https://github.com/TheorySwampland/ising-model/blob/1a3d3e4fae42f2d101a6b576231a76204ea5b7a9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-complete-mask-relative-calibration.md) | 12735 / 165 | 26c5b8b485227400b2f7607ecc891777c56d5586 | Complete review, including its fixed-law/Tonelli correction |
| [bulk-gaussian-reveal-calibration.md](https://github.com/TheorySwampland/ising-model/blob/1a3d3e4fae42f2d101a6b576231a76204ea5b7a9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/bulk-gaussian-reveal-calibration.md) | 24237 / 484 | eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb | Lines 150–193: BG10–BG13, specifically the full proof of weighted bubble BG11 under the retained infrared bound |
| [complete-mask-cubic-gain.md](https://github.com/TheorySwampland/ising-model/blob/1a3d3e4fae42f2d101a6b576231a76204ea5b7a9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/complete-mask-cubic-gain.md) | 22876 / 392 | 928d5da185b7ce6eddb3fa32dbb8e68ee253c194 | Lines 7–69, 107–168, 205–285, 343–392: definitions/coercivity, conditional distant-triple good probability, original fourth-signal proof, count/jump and limiting-order interfaces |

The new CM manuscript has SHA-256 c44c03083b21087cbb738d42844ded00d8d49df949ffed6a9e741e17c6e4184f; its review has SHA-256 0725c4be2b3b4840f7c5bcff6ab20ecf0708f8a47ac879b18ea2e92c390cc3eb. BG and CG match the identities declared by CM. The full source inventory and audit are retained in scratch as batch11_late_refresh_sources.json.

This is not a fresh complete review of BG, CG, their earlier review files, the primary infrared theorem, the critical susceptibility refinement, or the original Binder lower-rate proof. The needed source statements retain those dependencies. Other late tree changes were not automatically adopted. No frozen main manuscript, old navigation, or other unit file was edited.

## 2. Independent reconstruction of the new variance calculation

CM uses the original infinite free critical spin law and the full Gaussian source \(w_x=e^{-|x|^2/(2N^2)}\). Its target is \(X=M_w/\sqrt V\), with variance one. The observation bits are independent of each other and the spins, with
\[
\pi_i=\frac{t_i}{1+t_i},\qquad t_i=\alpha w_i/\lambda,
\quad r=\frac{V}{\lambda W},\quad \gamma=\frac{\lambda}{W}.
\]
The baseline is the exact optimum over all individual spins in the original realized mask. Only the extra scalar cubic is suppressed on a bad mask; the baseline loses no observations.

The centered mask variables \(\zeta_i=\xi_i/\pi_i-1\) satisfy exactly
\[
\theta_i=a_i^2E\zeta_i^2=\frac{\lambda w_i}{\alpha V},
\qquad \beta=\sum_i\theta_i=\frac1{\alpha r}.
\tag{LR1}
\]
In particular no extra \(1+t_i\) remains in this centered-noise variance. Orthogonality of distinct sets of \(\zeta\) indices is valid conditional on the spins. Expanding the ordered distinct cubic gives multiplicities \(1,3,6,6\) for index-set sizes zero through three. Squaring the coefficients and using nonnegative even spin moments yields contributions bounded by
\[
15,\quad27\beta,\quad18\beta^2,\quad6\beta^3.
\]
The comparison is after expansion and expectation; it is not a pointwise comparison of signed spin polynomials. Projection contraction consequently proves CM9 with all four constants.

For the lower bound, identical unordered triples in the square have coefficient \(36\). Their inclusion probabilities cancel one of the two inverse probabilities at each selected site, leaving \(a_i^2/\pi_i\), the full-mask conditional good probability, and the squared spin product one. This gives the leading \(6\beta^3\) after summing the six orderings. Every omitted term has a nonnegative original even spin expectation. The distant-triple weight loss is \(O(R^3/W)\), and the inspected CG10–CG14 proof supplies the common bound \(p_N=O(N^{-1/2})\) for every \(0<\alpha\le\alpha_0\).

The projection must still be subtracted. With CM's off-diagonal pair sum \(T_{\mathscr B}\), the fourth-moment pairing inequality, including a repeated selected label, gives
\[
0\le h_z\le3F_c(z)T_{\mathscr B}.
\]
On the good mask \(F_c(z)\le C\sqrt\gamma/\alpha\). Covariance coercivity \(G_{\mathscr B}\succeq\eta I\) bounds its exact projection variance by \(C\gamma\alpha^{-2}JT_{\mathscr B}^2\); there is no sign assumption on the inverse matrix.

Separating two ordered edges by whether their union has four, three or two sites gives
\[
ET^2\le C(1+\gamma/\alpha+N^{-2}\alpha^{-2}).
\tag{LR2}
\]
The two-site term uses BG11's actual three-dimensional weighted bubble. Its inspected proof splits at distance \(N\): the local shell sum of \(G^2\le C(1+|x-y|)^{-2}\) is \(O(N)\), while the tail is bounded by \(CN^{-2}W=O(N)\), uniformly in its center. This verifies the exact dimension dependence needed here.

Every monomial in \(T^2\) selects at most four sites, so independence gives \(E(JT^2)\le(m+4)ET^2\), with \(m\le\alpha/\gamma\). After division by \(6\beta^3\), the projection cost is bounded by
\[
C\left[(\alpha+\gamma)^2+N^{-2}(1+\gamma/\alpha)\right].
\tag{LR3}
\]
Expanding before simplification gives the five terms \(\alpha^2,2\alpha\gamma,\gamma^2,N^{-2},\gamma N^{-2}/\alpha\). This verifies the small-strength factor that would otherwise be easy to omit.

For \(\alpha\ge\gamma/N\), LR3 is \(O(\alpha^2+N^{-1})\), and subtracting it proves CM19. For \(0<\alpha\le\gamma/N\), the full-mask mean is at most \(N^{-1}\); the exact three-site sector gives a stronger lower estimate. Its residual variance is
\[
v_I=1-z_I^{\mathsf T}G_I^{-1}z_I.
\]
If the three-site good rule fails, two entries of one covariance row sum to more than \(q_0\), so their squared sum exceeds \(q_0^2/2\). Therefore both regression loss and failure of the good event are controlled by the same pair-square sum. The weighted sum of that loss is \(O(NW^2)\), hence \(O(N^{-2})\) relative to \(W^3\).

There is exactly one absent-site product in this sector:
\[
36\left(\frac{\lambda}{\alpha V}\right)^3
\prod_{i\in I}w_i(1+t_i)\,
\prod_{y\notin I}(1-\pi_y)\,
\mathbf1_{\mathsf G_I}v_I.
\tag{LR4}
\]
The product over absent sites is at least \(1-m\). This proves CM24 uniformly down to arbitrarily small positive strength. The two regimes meet at \(\alpha=\gamma/N\), so no strength interval is omitted.

**Algebraic verdict:** CM25 follows with one \(N_0\) and \(\alpha_0\), independent of the chosen positive \(\alpha\):
\[
\left|\frac{S_{N,\alpha}}{6r_N^{-3}\alpha^{-3}}-1\right|
\le C(\alpha+N^{-1/2}).
\tag{LR5}
\]
The phrase “full strength interval” here means the entire small interval \(0<\alpha\le\alpha_0\). It is not a theorem for arbitrary large strength. This variance result does not consume the Binder lower rate.

## 3. Conversion to this unit's original fourth deficit

The inspected CG signal identity is
\[
|b+B_N|\le(p_N+2\alpha/\eta)B_N+C\gamma+CR^3/N^3.
\]
Dividing its additive terms by \(B_N\) uses the retained Binder lower rate; it is precisely where that input enters the relative gain claim. The new variance proof does not eliminate this dependence. Together with LR5, the exact scalar gain \(b^2/S\) satisfies CM26.

For the original Gaussian source, this unit uses
\[
\delta_N=\frac{-\kappa_4(M_{w_N})}{2V_N^2},
\qquad B_N=-\kappa_4(X_N)=2\delta_N.
\]
Consequently CM26 becomes
\[
\boxed{\quad
\mathfrak G_{N,\alpha}
=\frac23\,r_N^3\alpha^3\delta_N^2
\left[1+O\!\left(\alpha+N^{-1/4}\log(2+N)\right)\right].
\quad}
\tag{LR6}
\]
The error is uniform on the declared interval. At fixed positive small \(\alpha\), it retains an \(O(\alpha)\) term; it vanishes for every chosen \(\alpha_N\to0\). No limit of \(r_N\) is needed or supplied. At \(\alpha_N=N^{-1/4}\), the relative error is integrable against \(dN/N\), the expected number of selected sites diverges, and the largest selected raw coefficient tends to zero.

This proves an exact-model calibration of a particular response. It permits \(\delta_N\to0\), with the gain then vanishing proportionally to \(\alpha_N^3\delta_N^2\). Relative error integrability does not bound the amplitude from below. A positive lower bound for \(\alpha_N^{-3}\mathfrak G_{N,\alpha_N}\) obtained independently of \(\delta_N\) would be sufficient, since \(c\le r_N\le1\), but CM does not provide it. Merely inserting its own lower gain estimate into LR6 repeats the same fourth amplitude.

The two-sided estimate belongs to one scalar cubic correction. Its lower bound transfers to a larger cubic or posterior class; its upper bound does not. A complete-optimum lower bound could come from different cubic directions, so it cannot automatically be inserted as a lower bound for this scalar trial.

## 4. Effect on this batch's OC/MC and direction

For this comparison I read the current own [OC](observation-critical-transfer.md) §4 through OC27 and [MC](mesoscopic-cubic-source.md) §§3–4 through MC20. I do not replace their separate complete reviews by this bounded refresh.

OC's Gaussian experiment keeps every microscopic record coordinate and optimizes the complete linear-plus-cubic feature space. Its leading gain is the squared norm of the full original fourth-source tensor:
\[
\alpha^{-3}(Q^G_3-Q^G_1)
=\tfrac16\|d_{N,H}\|^2+O_\rho(\alpha).
\]
CM keeps the original Bernoulli full mask and one scalar cubic direction over its complete linear baseline. Their observation measures, coefficient spaces, and normalizers remain different. In particular CM's bulk \(\lambda=(G*w)(0)\) is not the planar operator normalization used by OC/MC, and OC's Gaussian target is block-normalized before the stated variance comparison. No exact cross-experiment equality follows from the common use of \(\alpha\) or a Gaussian spatial source.

MC proves that close-pair tensor mass is negligible at certain diverging lattice cutoffs and that excluding those triples changes the complete Gaussian cubic optimum by a controlled amount. Its admissible cutoff is still \(o(N)\); that theorem does not exclude concentration at every fixed positive physical separation cutoff. CM neither improves that separation estimate nor supplies the positive bounded macroscopic probe needed after such exclusion.

The useful update is therefore specific. The full-mask scalar response now has a leading coefficient and a uniform relative variance calculation; another crude count bound for that same scalar is no longer the main open step. A new comparison should preserve the actual observation law, the complete chosen baseline, and an explicitly specified cubic direction or whole feature space. Claims about the complete cubic optimum need an additional comparison that includes all mixed overlap patterns.

For the original non-Gaussian target, an independent positive amplitude or a bounded positive macroscopic source contraction remains the priority. The new CM result provides a calibrated scalar observable on which to test such an input. This batch's native bridge/complete-component work and the geometric source-extraction questions remain relevant because neither Gram invertibility nor a response already proportional to \(\delta_N^2\) supplies that input.

## 5. Full support and closed scope

The final CM text and its review correctly distinguish two limit operations. At fixed \(N,\alpha\), the full independent mask is finite almost surely and has exponential count moments; its realized restriction to growing windows eventually equals the entire mask. Projection contraction and sixth-count domination justify that window passage. After constructing the fixed full-mask law, nonnegative countable sums with its fixed conditional good probabilities and absent-site products admit Tonelli. Recomputed good events and absent products along windows need not form a monotone family.

The free-box order keeps the original \(V,\lambda,\pi\), passes fixed observed-site matrices and optional summable source cutoffs first, then enlarges the observation window. The good rule uses the original infinite covariance, avoiding a threshold-continuity assumption under box exhaustion. These scope statements passed the bounded check.

No new exact enumeration was needed: the new content audited here is the displayed analytic mask-moment and projection argument. No Forum message, repository-wide theorem adoption, or alteration of an earlier proof was made. The positive macroscopic fourth amplitude, fixed pure-power field normalization, full-law uniqueness, and special conformal covariance remain unproved.
