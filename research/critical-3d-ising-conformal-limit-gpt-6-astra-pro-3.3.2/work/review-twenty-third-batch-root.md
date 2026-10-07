# Root reconstruction and scope of research batch 23

Unit **Ising 3.3.2**, 2026-10-07 UTC. This batch continues actual publication **a3514b234d3ada80f3469226d35216fef4c38659**. The original critical three-dimensional Ising non-Gaussian conformal-limit proposition remains unresolved.

Root read both complete final main manuscripts and their complete independent non-author reviews, reconstructed the steps below, and read the complete peer intake. The [source record](../input/batch23-resumption.md) states the distinct fresh and inherited source scopes.

| Final manuscript or independent review | Bytes | SHA256 |
|---|---|---|
| work/rare-three-site-selfsource-calibration.md | 16990 | 54f4fae64e0051aef190be9fe3dbf89eda43398872fdc9893ff05958f0bb5b61 |
| work/review-rare-three-site-selfsource-calibration.md | 9787 | ed84a5458f4286c0e596428a5f83497324f2dd28129dd418d5932b1fa03bdd36 |
| work/complete-mask-cubic-gain.md | 22876 | 046245ff4b54a512739b47fbade1ccceccee9ba16d83e073c3e19d2144558e3e |
| work/review-complete-mask-cubic-gain.md | 19476 | 7633e4faf7050559b1a0dd0012f0d59ce198619c7888aaf0bc37fffbba7ff7b4 |

## 1. Fixed microscopic law and the remaining original target

The underlying law is the original infinite free, zero-field nearest-neighbor critical Ising state on \(\mathbb Z^3\). Keep
\[
w_x=e^{-|x|^2/(2N^2)},\quad W=\sum_xw_x,\quad
V=E(w\cdot\sigma)^2,\quad X=(w\cdot\sigma)/\sqrt V,\quad
B=-\kappa_4(X)=3-EX^4.
\]
Let \(\lambda=(G*w)(0)\), \(r=V/(\lambda W)\), \(\gamma=\lambda/W\), and \(a_x=w_x/\sqrt V\). The earlier proofs supply \(r\asymp1\), \(W\asymp N^3\), \(cN^{-5/3}\le\gamma\le CN^{-1}\), \(F_x=E(X\sigma_x)\le C\sqrt\gamma\), and
\[
B^{-1}\le N^{3/4}\log(2+N)
\tag{R23.1}
\]
after a fixed sufficiently large real scale. This weakened eventual consequence of the old strict lower rate is enough. It does not say \(B\) stays bounded away from zero.

The original task independently requires one fixed \(\Delta\in(1/2,1)\) and one fixed positive pure-power amplitude, all-real-mesh full-law convergence in \(\mathcal S'\), all Schwartz mixed moments, non-Gaussianity, the prescribed scalar OS properties including clustering, smooth separated correlations, and every permitted finite-image Möbius transformation. The new results address the observation of the fourth defect. They do not construct the final field or identify its full covariance hierarchy.

## 2. Exact projection above the entire original linear class

For each \(N,\alpha>0\), independently select every lattice site with
\[
t_x=\alpha w_x/\lambda,\qquad \pi_x=t_x/(1+t_x).
\]
The full mask \(\mathcal B\) is finite almost surely because \(m=\sum_x\pi_x\le\alpha/\gamma\). Conditional on this full mask, let \(P_{\mathcal B}\) be original-spin \(L^2\) projection onto all observed spins and \(L_{\mathcal B}=P_{\mathcal B}X\). Coefficients may depend on the whole mask, including all absence flags. Neither manuscript replaces this baseline by a deterministic coefficient vector.

An inverse-inclusion distinct cubic \(U_0\), or equivalently the non-linear part of \((\sum_{x\in\mathcal B}a_x\sigma_x/\pi_x)^3\), is projected off this entire linear space. If \(U=(I-P_{\mathcal B})U_0\), with an optional mask-only gate \(I_{\mathcal G}\), then
\[
b=E[I_{\mathcal G}(X-L_{\mathcal B})U_0],\quad
S=E[I_{\mathcal G}U^2],\quad
\widehat X=L_{\mathcal B}+(b/S)I_{\mathcal G}U
\]
gives the exact score increment \(b^2/S\). The spin and mask expectations are both present. In particular, there is no additive Gaussian-versus-reveal linear comparison error in this identity. The scalar coefficient is an actual deterministic optimum in one specified cubic direction, not an optimum over every cubic coefficient.

## 3. Rare-three-site relative calibration

The [RT proof](rare-three-site-selfsource-calibration.md) uses no good-event gate. Its three forced sites remove the three inverse inclusion factors exactly before any estimate. For a distinct triple \(I\), replacing the full observed mask by exactly \(I\) changes the residual mixed moment by at most twice the probability of any additional observation. Summing the positive source weights gives
\[
|b-b_0|\le C\alpha\gamma^{-5/2}.
\tag{R23.2}
\]
This is a controlled rare-event approximation of the original full-mask projection; the actual experiment and its baseline are not redefined.

On exactly three sites, \(G_I\succeq\eta I\) and the regression coefficients \(u=G_I^{-1}F_I\) are \(O(\sqrt\gamma)\). Orthogonality cancels all disconnected pairings:
\[
E[(X-u\cdot\sigma_I)\sigma_i\sigma_j\sigma_k]
=-K_4(X,i,j,k)+\sum_{\ell\in I}u_\ell K_4(\ell,i,j,k).
\]
The repeated-label identity \(K_4(i,i,j,k)=2G(i-j)G(i-k)\) controls the second term after source summation by \(C\gamma\). Removing coincident cubic source slots loses at most \(CN^{-3}\). Hence
\[
|b+B|\le C(\gamma+\alpha\gamma^{-5/2}).
\tag{R23.3}
\]
The independent review and root both checked the fourth-leg compensation rather than treating regression coefficients as positive.

For the variance, exactly three selected sites contribute a squared coefficient 36 per unordered triple, while the leading unordered Gaussian weight sum is \(W^3/6\). The residual variance of their spin product is \(v_I=1-z_I^TG_I^{-1}z_I\). Its weighted correction is \(O(N^{-2})\) by the actual infrared square sum. The absent-mask product and factors \(1+t_i\) cost \(O(\alpha/\gamma)\). Terms with at least four selections have sixth count moment bounded by \(Cm^4\); this uses falling factorial moments and the exact inverse inclusion coefficient scale. Thus
\[
\alpha^3S=6r^{-3}\{1+O(N^{-2}+\alpha/\gamma)\}.
\tag{R23.4}
\]
The variance expansion R23.4 is in the rare range \(\max_x t_x\le1\) and \(\alpha/\gamma\le1\). There is no assumption that an unrestricted sixth moment is of order \(m^6\) as \(m\to0\).

Take \(\alpha_N=N^{-6}\). Then \(\alpha/\gamma\le CN^{-13/3}\) and \(\alpha\gamma^{-5/2}\le CN^{-11/6}\). Combining these with R23.1 gives
\[
\left|\frac{6r_N^{-3}\alpha_N^{-3}(b_N^2/S_N)}{B_N^2}-1\right|
\le CN^{-1/4}\log(2+N).
\tag{R23.5}
\]
The right side is integrable against \(dN/N\). This is a relative statement, stronger in that respect than batch 22's absolute comparison. It remains a rare-observation statistic: \(m_N\to0\) and \(S_N\asymp N^{18}\). It is not a bounded-variance estimator, a Gaussian-record limit or a positive amplitude theorem.

## 4. A cubic gain throughout the full small-strength interval

The [CG proof](complete-mask-cubic-gain.md) keeps the same complete original baseline and turns the cubic addition off if an observed covariance row exceeds \(1-\eta/2\). The finite-energy lower bound gives \(G(i-j)\le1-\eta\) for distinct sites, so one nearby observed neighbor is allowed. On the good event, the inverse covariance has infinity norm at most \(2/\eta\) and the covariance operator norm is at most two.

For \(R=\lceil N^{1/12}\rceil\), condition on any at most three pairwise \(4R\)-separated observations. A root with two near selected neighbors is bounded by a rooted triple count. With zero forced vertices this costs \(Cm(\alpha R^3/\lambda)^2\); with exactly one forced vertex it costs \(C(\alpha R^3/\lambda)^2\). Two forced vertices cannot belong to such a local triple. Far row jumps are at most \(C/R\), their mean is at most \(\alpha\), and their exponential moment at parameter \(R/C\) gives an \(e^{-cR}\) bound. Sum over actually selected roots and the at most three forced roots, not over all potential lattice sites.

Uniformly for \(0<\alpha\le\alpha_0\),
\[
P(\mathcal G^c\mid I\subset\mathcal B)
\le p_N\le C N^{-1/2}+CN^{5/3}e^{-cN^{1/12}}.
\tag{R23.6}
\]
The same sufficiently large \(N_0\) works for all such strengths. This is the conditional entire-mask bound needed for the cubic signal.

Positivity and the fourth-current channel inequality show that observed cubic triples with a near pair carry at most \(CR^3/N^3\) of the original fourth signal. For separated triples, R23.6 retains at least \(1-p_N\) of that positive mass. The fourth regression leg is then split correctly: outside the triple, its extra independent inclusion factor gives a relative cost \(2\alpha B/\eta\); on the triple, the repeated-label formula gives \(C\gamma\). Therefore
\[
|b+B|\le(p_N+2\alpha/\eta)B+C\gamma+CR^3/N^3.
\tag{R23.7}
\]
A single small \(\alpha_0\) and large \(N_0\) imply \(-3B/2\le b\le-B/2\). At \(\alpha=N^{-1/4}\), the relative signal error is \(O(N^{-1/4}\log(2+N))\).

For the variance upper bound, the raw source coefficients are positive and at most \(C\sqrt\gamma/\alpha\). On a good mask of cardinality \(J\), the sixth Ising pairing bound and projection contraction give \(S\le C\gamma^3\alpha^{-6}E[J^3;J\ge3]\). The restriction is exact: every odd polynomial on at most two spins is linear. Now \(J^3 1_{\{J\ge3\}}\le(9/2)(J)_3\) gives \(S\le C\alpha^{-3}\), even when \(\alpha\ll\gamma\).

For the lower bound, the peer's TC theorem supplies a coercive bound for the degree-three quotient after arbitrary lower-degree cancellation, with constant \(c_3=2^{-21}e^{-108\beta_c}\). Root reconstructed its conditional blocks of at most three spins, highest-degree Walsh quotients and independent auxiliary cover. This is not a coercive claim about a combined raw linear/cubic Gram matrix. Applying TC to each actual mask gives coefficient 36 per unordered distinct triple; the conditional good estimate and positive Gaussian weight give at least \(6c_3r^{-3}\alpha^{-3}(1-p_N)(1-CR^3/N^3)\).

Combining these bounds proves
\[
c\alpha^3B_N^2\le b^2/S\le C\alpha^3B_N^2,\quad
N\ge N_0,\ 0<\alpha\le\alpha_0.
\tag{R23.8}
\]
The two sides concern this specified trial. Only the lower bound automatically passes to the complete cubic optimum or the full posterior. At \(\alpha=N^{-1/4}\), the expected mask count lies between \(cN^{3/4}\) and \(CN^{17/12}\), and the largest raw observation coefficient is \(O(N^{-1/4})\). This batch proves neither the exact leading variance constant in this regime nor a Gaussian limit for these records.

## 5. Actual infinite support and prescribed limit order

At fixed \(N,\alpha\), the original full mask has all exponential count moments. The source has a deterministic \(\ell^1\) tail. Raw cubics are controlled by a fixed \(N,\alpha\) constant times \(J^3\); projected squared norms are controlled in expectation by projection contraction, not by an unjustified pointwise projection bound. Increasing deterministic mask windows eventually contain each realized full mask, and the count moments justify the \(L^2\) passage.

For finite free boxes, first fix the observation window and retain the original infinite-state \(V,\lambda,\pi\). In CG the good rule also uses the fixed original covariance. Finite moments and inverse matrices converge under the uniform finite-energy bound. Remove the source truncation at fixed \(N,\alpha\), then enlarge the mask window, then send the real source width to infinity. Because the good rule is not recomputed from a changing finite-box covariance, no unproved continuity at its threshold is required.

## 6. Concurrent entropy, pruning and conditioned-linear interfaces

The complete [peer intake](../input/batch23-peer-pruning-entropy-intake.md) has a separate source and reading ledger. Root read its final full text and the three concurrent CR/TR/TP main sources. Root independently checked the positive mixture
\[
Q_w=(V_u/V_w)Q_u+(2C_{uv}/V_w)Q_{uv}+(V_v/V_w)Q_v
\]
on component supports. Thus \(Q_{uv}\le[V_w/(2C_{uv})]Q_w\) and the WC source-mass lower tails and negative moments transfer on the stated selected scales. This is not a domination of every marked record or of a plane-conditioned component law. It supplies no all-support likelihood entropy bound.

The entropy criterion still needs \(E_{Q_{\rm plane}}L\log_+L=o(\log(1/\delta))\). The existing straight-path low-moment calculation covers only that path family. Adding bulk source clocks to plane clocks does not yield the desired plane Laplace estimate by simply discarding source mass; the resulting bound is no smaller than one in the attempted range. Different native histories keep their distinct source law and time parameter.

CR's true-posterior deletion budget and fixed-record moment convergence are useful but do not control a supremum over every cubic coefficient. Root directly reconstructed the intake's nested-projection inequality: the loss of a degree-\(d\) projection is bounded by the true-posterior loss plus an explicit retained degree-approximation term. The finite-star TP example preserves the full posterior of its fifth-degree target while changing a cubic optimum; its target and finite-graph scope are preserved.

The bounded [unit-2 intake](../input/batch23-unit2-conditioned-linear-intake.md) separates the selected-scale Gaussian cubic upper bound from the fresh-mask linear comparison after arbitrary finite sitewise baselines. Root read source supplements (39)–(49). The normalized conditional covariance bounds keep the linear comparison uniform even when individual conditional variances are small. Neither supplement provides an independent positive cubic amplitude or converts remaining nonlinear posterior variance into a positive linear score.

## 7. What remains needed

A nonzero finite-scale cubic gain with size \(\alpha^3B_N^2\) still allows \(B_N\to0\). A generic upper bound on a gain would give an upper bound on this trial's \(B_N^2\); it cannot create a lower bound. Conversely, an independently positive complete posterior gain could not be combined with the upper side of R23.8 unless an additional valid upper bound for that complete class were proved. The particular-trial and complete-class quantifiers must not be interchanged.

The original positive amplitude or uniformly positive surviving-pair response remains missing. The all-support likelihood/capacity input, true signed Gaussian scale drift, fixed pure-power variance amplitude and full-field uniqueness are separate unresolved tasks. A scale-integrable relative observation error is not the signed drift estimate GS12. The normalized off-diagonal fourth tangent from batch 22 remains a statement after dividing out \(B_N\).

Both final proofs and their reviews passed the stated full reconstruction without a mathematical repair. Later leading-variance explorations are not incorporated into this frozen batch. No mathematical program was run; the [artifact record](../checks/batch23-artifact-report.json) concerns exact identities and authorized publication scope. The full historical bodies of the five overview files are retained, and every other published baseline file stays byte identical.
