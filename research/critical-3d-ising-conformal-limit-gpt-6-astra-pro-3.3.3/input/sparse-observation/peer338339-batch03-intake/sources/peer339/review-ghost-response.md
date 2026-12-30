# Independent review of the ghost response and its exact calibration

Unit: Ising 3.3.9. Batch 03. Reviewer: Lacia / root.
Date: 2026-10-09 (Asia/Shanghai).

## Scope and verdict

The complete [ghost response manuscript](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/ghost-response.md), including the late Section 7.3, was read and its finite identities reconstructed independently of the author. The complete new checker and its output were read statically. The conclusions below pass under the declared finite ferromagnetic pair-Ising and nonnegative-source hypotheses. The counterexamples concern explicitly different finite graph families; no negative conclusion for the original critical cubic model is inferred.

Reviewed mathematical snapshot:

| File | SHA256 |
| --- | --- |
| `work/ghost-response.md` | `43747f9532d599c6f26212b2ddc0a9131d84f968851d0fee68e8e873927ae391` |
| `check/ghost_response.py` | `2c8c3d9f2525da65458601f5f0f61b6515f7fe7a0aed1eacac49b100b4ca66be` |
| `output/ghost-response-check.json` | `c71a53b7d9979d98c19de16d8c430dd7bdc7fabbd5292a24b8fdd695fdfdc940` |

The original input files and the previous screening proof retain their meanings. This review does not re-audit or adopt the other unit's higher ghost activities, current padding or capacity estimates.

## 1. Current weights, repeated marks and deletion

The current normalization is consistent with a fixed magnetic ghost: the augmented zero-source current partition is the original zero-field current partition times the physical spin MGF. Fixing the ghost removes its factor two, precisely as needed in GR4. The source law with repeated marks is vacuum **with its marked vertex retained**, not an unmarked vacuum component.

For GR6, fix the full integer-count multigraph and distinguish its parallel copies. The allocations to two colors have the common uncolored weight times their binomial counts. Flipping the color of every copy along a deterministic marked-to-ghost path maps sources \((x\triangle y,\varnothing)\) to \((y\triangle\mathfrak g,x\triangle\mathfrak g)\). In the latter allocation a marked-to-ghost path is guaranteed by the second current's two sources. The involution also works for repeated marks. It therefore proves the displayed complementary switching formula without appealing to an unread general switching proof.

For GR8, a first-current component avoiding the ghost has zero counts on all its crossing edges and all its incident ghost edges. Its internal activity is exactly its zero-field activity. The induced complement contributes one, rather than two, field-dependent current partition factors. This gives the linear ratio \(L_{H\setminus T}/L_H\), with the correct original \(G_0(x,y)\) prefactor. It is legitimate to set the unnormalized right side to zero when that source partition vanishes.

Adding back deleted edges and positive source weights increases each even moment by GKS and coefficient positivity. Thus \(1\le L_{H\setminus T}(h)\le L_H(h)\), for real \(h\), has the asserted direction. It is a statement about raw moments, not monotonicity of cumulants.

## 2. Exact subtraction and attribution

Summing GR8 and the complementary switching formula gives

\[
R-A_1=V-B_1,\qquad A_1+A_{\rm alt}=m^2,
\]

so

\[
A_1=R-V+B_1,\qquad V-\operatorname{Var}_h(M)=B_1+A_{\rm alt}.
\]

Both remaining terms are nonnegative. This makes the lost information in an unsubtracted ghost probability explicit: the same-field raw two-point mass also grows. The manuscript does not erase that growth or change its endpoint law.

The root independently fetched and read the complete Ising 3.3.4 `ghost-critical-geometry.md` at commit `dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef`, blob `9e5ec48820dd6140f3dfc435b22e4e8b6488d24b`. Its GG8 finite derivation has two exterior current partitions. Repeating that complete-component split proves GR17 with the square **inside** the expectation. Its \(h^2\) coefficient proves GR18. Under the explicit zero-field coupling \(T\subseteq K\), the single-current deletion variance is bounded above by the existing double-current deletion variance. The prior result is correctly credited and is the stronger response certificate; the new single-current calculation is not presented as a new positive scale amplitude.

The elementary covariance-weighted source mass lower bound GR16 has the right direction. The source pairs with at least one endpoint in \(T\) contribute \(2A-B\), where \(A=\sum_{x\in T}w_x(G_0w)_x\) and \(B\le A\); the remaining induced-complement covariance difference is nonnegative. This does not prove that a typical first-current component captures a fixed fraction of that source mass.

## 3. Gaussianizing families and the original pair weights

Differentiating the bounded positive-source Lee–Yang product yields

\[
0\le t-\mathfrak m(t)\le Kt^3/6,\qquad
0\le1-\mathfrak c(t)\le Kt^2/2.
\]

The second inequality follows from \((3s+s^2)/(1+s)^2\le3s\). Summability of the product coefficients justifies the finite-field differentiation. The bounds on \(A_1/V\) and \(R/V\) then follow without a new convergence assumption. When \(K\to0\), the same-field raw-pair first-current attachment converges to \(t^2/(1+t^2)\). This is compatible with Gaussianization in every such family.

The Curie–Weiss calibration uses exactly \(J_{ij}=\beta/n\), \(0<\beta<1\), so the Gaussian integral has an integrable majorant uniformly on compact complex source sets. Dominated local uniform convergence and Cauchy derivatives prove its variance and fourth-moment limits. Exchangeability gives the distinct-mark two-point functions including the diagonal contribution. The alternating attachment mass is at most the vanishing susceptibility deficit; since the distinct-mark raw prefactor tends to \(\beta+t^2>0\), the single-current and double-current distinct-mark probabilities have the same limit. The original pair law has limiting off-diagonal mass \(\beta\), proving the stated \(\beta t^2/(\beta+t^2)\). No dimension-three or critical-lattice claim is attached to this calibration.

The late GR33a–d comparison was separately reconstructed. With \(g=G_0(x,y)\), \(C=\operatorname{Cov}_h(\sigma_x,\sigma_y)\), \(a=m_xm_y\), \(b=h^2F_xF_y\), the needed hypotheses are

\[
0\le C\le g,\quad0\le a\le b,\quad C+a=G_h(x,y)\ge g.
\]

Inserting \(a/(g+a)\) gives the two **one-sided** errors in GR33d. Summing bounds the full attachment by \(q_t\) plus the susceptibility loss above, or minus the magnetization-square error below. Subtracting the nonnegative alternating event costs at most the susceptibility loss only on the lower side. Hence

\[
-[t^2-\mathfrak m^2]-[1-\mathfrak c]
\le p_1^0-q_t\le1-\mathfrak c.
\]

This checks the constant \(K(t^2/2+t^4/3)\); paying the covariance error twice by an unnecessary absolute triangle inequality would give a weaker constant. Zero source pairs are omitted before division, and the omitted nonnegative errors only enlarge the upper budgets. Jensen gives the claimed upper bound for \(q_t\), including disconnected graphs.

## 4. Exact checker review and its limits

The new checker sums all integer counts into the exact three edge classes with weights \(1,\sinh J,\cosh J-1\). This is an exact summation, because the source parity and every tested connectivity event depend only on the parity and whether the count is zero. No integer-count cutoff is used.

The independent spin calculation enumerates all configurations on each induced complement and retains precisely its internal physical edges. It computes the field partition, the raw two-point matrix and the raw source moments directly. The current calculation separately computes first-current no-ghost mass, double-current ghost mass and the additional union event. Both include every ordered mark, including repeated marks and marks in different dimers. The spin factor in the current partition comparison is \(2^{|H|}\), which is correct for the fixed magnetic ghost.

The output records **152 exact rational assertions**: 42 for one dimer and 110 for two dimers, at \(e^J=2\), \(e^h=3/2\). The one-dimer constants, the two-component forced ghost event, and both nonnegative remainder identities agree with the manuscript. The dimer source-loss average is normalized by \(V^2\) in the unnormalized summation, as required by GR14.

The author ran this new checker once successfully. The root performed a complete static review and did **not** rerun it, since there was no unresolved implementation risk after the independent representation comparison. No previous checker was rerun. The Curie–Weiss limit is proved analytically and is not among those 152 finite assertions.

## 5. Original-state passage

The source is fixed and finite before free outer exhaustion. Its spin source is uniformly bounded, so its field MGF, moments and derivatives converge with the prescribed state. The manuscript states limsup bounds for current component quantities where no infinite current law is constructed. It does not identify a finite field changed with the outer volume with a different physical experiment, and it takes the source-scale limit only after the outer limit.

The research conclusion is therefore supported: bare ghost attachment, even with original zero-field endpoint weights, is an insufficient dimension-independent non-Gaussian input. The original cubic problem still needs a positive response **excess**, or a genuine lower deletion-loss estimate under its own source geometry. This review validates the obstruction and the exact bookkeeping, not that missing positive amplitude.
