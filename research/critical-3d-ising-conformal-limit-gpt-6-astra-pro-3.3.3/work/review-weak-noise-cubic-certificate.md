> Adoption note, 2026-10-07: root has read the complete 297-line independent review below. The [adopted WN manuscript](weak-noise-cubic-certificate.md) changes only the opening status paragraph of the frozen author candidate; WN1–WN24 and all proofs are unchanged. The frozen review is reproduced verbatim below. Its original SHA-256 is `1e7ab8305041ffd3bb659cfc87c896ae7607f0491f66bb46dfe5ea93376e3d3e`, Git blob `82f5f260c5bb439d77fa4e5cb89949012e02edb9`.

# Independent review: weak noisy-plane cubic certificate

Date: 2026-10-07. Reviewer: Ising 3.3.3 independent audit branch. This is the root-requested non-author scratch review of WN1–WN24. No author manuscript, repository file, peer file, index, or forum record was modified.

**Verdict: PASS. No mathematical correction is required.** The conditional actual-law statement is valid: for every fixed positive bulk/plane probe in the stated \((P)+(R)\), \(1<p<2\) analytic class, non-Gaussianity is equivalent to a strictly negative mixed fourth cumulant. That cumulant produces an explicit cubic predictor in three fixed smooth noisy-plane statistics whose score exceeds the complete continuous linear score, for all sufficiently small positive strengths. The gain divided by \(\alpha^3\) tends to the displayed strictly positive constant.

The candidate does not prove that the actual critical law is non-Gaussian, supply a critical lower bound on the cumulant, or compare the predictor with every microscopic mask-dependent linear estimator. The full microscopic posterior need not converge for the fixed-polynomial score passage to hold. These limits and exclusions are mathematically material and correctly stated.

## 1. Frozen manuscript and checked source identity

Reviewed candidate:
`/workspace/scratch/321656ef29d0/noisy-cubic-probe/weak-noise-cubic-candidate.md`.

* 15,728 bytes / 269 lines.
* SHA-256 `c8f0c249df8ff46adfd0b1757b4a302f3a485ca2e731d28ebbab47f5a7b45e3e`.
* Git object hash `cba754e0581f3d1b8d07a7b264391d97142086db`.

All 269 lines were read and the entire WN1–WN24 proof was reconstructed. The published source files were independently fetched through the GitHub plugin at their exact commits; the returned object identities agree with the complete local copies:

| Source in own unit's `work/` | Fixed published commit | Git blob | SHA-256 |
|---|---|---|---|
| `sparse-plane-linear-observation.md` | `4ed9ab75e9af1c18a3b1684746be01d52e81bcf6` | `7fc53abfeee95250f5fd8c4670724ccffe7121cc` | `5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19` |
| `cubic-boundary-extension.md` | `074b34ab1cebc3184cfd507df86851f0e2837c99` | `910a56868c377a7b703ca44ea9fa8c5c299e6457` | `e89224c39a582d2e88160604b25efddcf5535b6d6d3e9e80b73e1e723e98d411` |

SL was already independently reviewed in this branch in full. For this task its formal §§2–5, including the stable joint record, moment requirements, continuous projection and upper bound, were reread in their current actual wording. Its complete independent review has blob `580f8aff3b51a830f8673c076d6c3e8ab760b7d7`, SHA-256 `cc93b6d9deb2430353a9645e19cb6f6011cc3d0e54a89e3c48a56ec6c1e79d19`.

The CP mathematical text was originally developed in this branch and subsequently passed the separate current-branch non-author review. The complete diff between the original frozen CP candidate and its published version changes only the opening status paragraph; CP1–CP28 are unchanged. Its independent review has blob `197c5edc372c575bf3a826f80a76ed715fd4477d`, SHA-256 `76026a3441bc4941a2041a94ab57a004951cf5b87243a661d7e772564b5ba1e2`. WN's author is root; this is an independent review of the new WN deductions, not a claim that the CP author independently reviewed their own CP result.

The inherited interfaces used here are the same-law body/trace moment passage, the analytic Euclidean separated four-point kernel with no diagonal contacts, corrected positive-source Lee–Yang Gaussian detection, and the continuous noisy-record projection. No complete boundary sigma-field convergence, complete record-likelihood convergence, or new primary-paper result is assumed. The underlying source-reading boundaries in CP and SL remain in force; this task does not claim to reopen all their historical dependencies.

## 2. The fixed Hilbert-space experiment is well defined

Let \(H=L^2(\rho(z)\,dz)\), with \(\rho\ge0\) compactly supported and nonzero. The Riesz kernel is locally integrable on the plane because \(p<2\), and
\[
\sup_{z\in\operatorname{supp}\rho}\int|z-y|^{-p}\rho(y)\,dy<\infty.
\]
Schur's test gives a bounded operator \(C\) on \(H\). It is self-adjoint and positive by the trace covariance. Smooth compact tests are dense in this finite-measure weighted \(L^2\) space. Therefore \(T(g)=\tau(\rho g)\) extends as a mean-square map to \(H\), with covariance \(\langle g,Ck\rangle_H\).

The positive distance between \(\operatorname{supp}f\) and the plane makes
\[
v(z)=\int f(t,y)(t^2+|y-z|^2)^{-p/2}\,dt\,dy
\]
smooth on the whole plane. In particular \(v\in H\). Its use as a covariance density does not define pointwise trace random variables.

For fixed \(\alpha>0\),
\[
Z_\alpha(g)=T(g)+\alpha^{-1/2}W(g)
\]
is a continuous map \(H\to L^2\), with covariance
\(B_\alpha=C+\alpha^{-1}I\ge\alpha^{-1}I\). This coercive lower bound also makes its range closed. The sigma algebra generated by a countable dense family includes every \(Z_\alpha(g)\), by mean-square approximation. Thus the complete continuous linear record space is exactly \(Z_\alpha(H)\).

The cross covariance with \(X=\Phi(f)\) is \(\langle v,g\rangle_H\), so the normal equation is \(B_\alpha k_\alpha=v\). It gives precisely
\[
k_\alpha=\alpha(I+\alpha C)^{-1}v,\qquad
\ell_\alpha=Z_\alpha(k_\alpha),\qquad
Q_\alpha=\alpha\langle v,(I+\alpha C)^{-1}v\rangle_H.
\]
No Gaussian assumption on the spin field or its trace is used in this projection calculation.

For the positive test \(h\), the hypothesis \(\rho h\not\equiv0\) gives both
\(n=\int\rho h^2>0\) and
\(\nu=\iint(\rho h)(z)(\rho h)(y)|z-y|^{-p}\,dz\,dy>0\).
All fixed trace fourth and sixth moments used below are finite by the retained trace moment theorem and its positive Wick envelopes.

## 3. WN6: every fixed positive mixed probe detects the non-Gaussian law

The positivity and analyticity arguments must concern the **same** actual-law kernel. That condition is met here. CP identifies
\[
\kappa_4(X,Y,Y,Y)
=\int f(t,z)\prod_{i=1}^3(\rho h)(y_i)\,
 U_4((t,z),(0,y_1),(0,y_2),(0,y_3))\,dt\,dz\,d\mathbf y,
\]
with \(U_4\le0\) away from coincident points and no additional contact term. In this geometry the bulk-plane covariance is uniformly bounded by the positive gap, while a Wick pairing may contain one plane singularity \(|y_i-y_j|^{-p}\), integrable for \(p<2\). This also directly confirms absolute integrability of the mixed cumulant.

If the body law is non-Gaussian, the retained positive-source Lee–Yang criterion implies a nonzero fourth-defect distribution. Absence of contacts then forces its separated analytic kernel to be nonzero somewhere. Continuity makes its nonzero set open. Affinely independent quadruples form a dense open subset of the configuration space, so one may select a nondegenerate tetrahedron inside that nonzero set.

A Euclidean motion sends the plane of its last three vertices to \(t=0\) and its first vertex to positive height. Thus the restricted function
\[
F(t,z,y_1,y_2,y_3)
=U_4((t,z),(0,y_1),(0,y_2),(0,y_3))
\]
is not identically zero on
\[
\mathcal O=(0,\infty)\times\mathbb R^2\times
 \operatorname{Conf}_3(\mathbb R^2).
\]
It is real analytic there because the embedding is affine and never produces a collision when the three plane points are distinct. The space \(\operatorname{Conf}_3(\mathbb R^2)\) is connected: finite labeled points can be moved one at a time through the punctured plane, using distinct spare points when required. Therefore \(\mathcal O\) is connected.

A real analytic nonzero function on a connected open set cannot vanish on an entire nonempty open subset. The positivity regions of \(f\) and \(\rho h\) contain open sets; three distinct plane points can be selected in the latter, giving a nonempty product open subset of \(\mathcal O\) where all weights are positive. \(F\) is not identically zero on that set. Since \(F\le0\), it is strictly negative at some point and then on a smaller open subset. The weighted integral is therefore strictly negative:
\[
A=-\kappa_4(X,Y,Y,Y)>0.
\]

If the body law is Gaussian, its mean-square trace is jointly Gaussian with the body: all finite trace variables are \(L^2\) limits of jointly Gaussian body smears. Hence \(A=0\). These two directions prove exactly the asserted equivalence for **every** fixed positive triple of profiles.

Several hypotheses here are essential. A merely nonpositive smooth kernel need not be strictly negative on every positive testing region. Analyticity on the connected restricted domain supplies that step. A non-Gaussian diagonal contact could evade a separated-kernel test, but the actual no-contact premise removes that possibility. This argument neither evaluates \(A\) nor proves that the actual selected critical law is non-Gaussian.

## 4. Two fixed smooth tests and exact fifth-order linear cost

Since the source is separated from the plane, \(\rho v\) is a smooth compactly supported function. The distribution \(|z|^{-p}\) is locally integrable and tempered. Its convolution with \(\rho v\) is smooth: locally in \(z\), derivatives may be transferred to \(\rho v\), with compact integration support and an integrable singular kernel. Consequently \(Cv\) is smooth on the whole plane.

Choose \(\chi\in C_c^\infty\) equal to one on a neighborhood of \(\operatorname{supp}\rho\). Then
\(h_0=\chi v\) and \(h_1=\chi Cv\) are fixed compact smooth tests, and as elements of \(H\) they are exactly \(v\) and \(Cv\). Their values outside the support of \(\rho\) do not affect either \(T\) or \(W\). They are independent of \(\alpha\) and the lattice mesh; together with \(h\) they give at most three fixed record statistics.

The algebraic resolvent identity
\[
(I+\alpha C)^{-1}
=I-\alpha C+\alpha^2C^2(I+\alpha C)^{-1}
\]
holds for every \(\alpha>0\). It is not an operator power-series assertion and requires no condition \(\alpha\|C\|<1\). Multiplying by \(\alpha v\) gives
\[
e_\alpha:=k_\alpha-\widetilde k_\alpha
=\alpha^3(I+\alpha C)^{-1}C^2v.
\]
Let \(R_\alpha=(I+\alpha C)^{-1}\). Since \(C\) and \(R_\alpha\) commute and are self-adjoint,
\[
\begin{aligned}
\epsilon_\alpha^2
&=\langle e_\alpha,(C+\alpha^{-1}I)e_\alpha\rangle_H\\
&=\alpha^6\alpha^{-1}
 \langle R_\alpha C^2v,(I+\alpha C)R_\alpha C^2v\rangle_H\\
&=\alpha^5\langle C^2v,R_\alpha C^2v\rangle_H.
\end{aligned}
\]
Thus WN11 has the exact power \(\alpha^5\), the right vector \(C^2v\) on both sides, and one resolvent factor. The estimate by \(\alpha^5\|C^2v\|^2\) follows from \(0<R_\alpha\le I\). By contrast, keeping only \(\alpha v\) would leave the exact cost
\(\alpha^3\langle Cv,R_\alpha Cv\rangle_H\), potentially of the same order as the proposed cubic gain. The second term is mathematically necessary for the stated clean leading coefficient.

## 5. Noisy cubic variance and residual cumulant

Put \(Y=T(h)\), \(\eta=\alpha^{-1/2}W(h)\), \(r=n/\alpha\). The noise is a scalar centered Gaussian of variance \(r\), independent of the entire body/trace law. Expanding the definition gives the exact decomposition
\[
\begin{aligned}
\mathcal C_\alpha
&=(Y+\eta)^3-3(\nu+r)(Y+\eta)\\
&=(\eta^3-3r\eta)
+3Y(\eta^2-r)
+3(Y^2-\nu)\eta
+(Y^3-3\nu Y).
\end{aligned}
\]
These terms have Gaussian degrees \(3,2,1,0\). Conditional on \(Y\), the degrees are orthogonal in the Gaussian noise. Their unconditional squared norms are, respectively,
\[
6r^3,\qquad 18\nu r^2,\qquad
9(m_4-\nu^2)r,\qquad
m_6-6\nu m_4+9\nu^3.
\]
Every term is nonnegative because it is a squared norm. This proves all four terms of WN13, including the coefficient \(9\), with no Gaussian closure assumption about \(Y\). In particular
\[
S_\alpha\ge6n^3\alpha^{-3},\qquad
\alpha^3S_\alpha\longrightarrow6n^3.
\]

For any centered random variable \(D\) appearing linearly in the body/trace/noise family,
\[
E[D\mathcal C_\alpha]
=E[DY_\alpha^3]-3E[DY_\alpha]E[Y_\alpha^2]
=\kappa_4(D,Y_\alpha,Y_\alpha,Y_\alpha).
\]
The subtraction uses the actual variance \(\nu+r\). The identity does not claim that \(\mathcal C_\alpha\) is orthogonal to the true linear record space.

In a joint cumulant of \(Z_\alpha(h_i)\) and three \(Z_\alpha(h)\)'s, all terms involving both Gaussian and spin variables vanish by independence. The all-Gaussian term also vanishes, even though \(W(h_i)\) and \(W(h)\) can be correlated. Therefore
\[
\kappa_4(Z_\alpha(h_i),Y_\alpha,Y_\alpha,Y_\alpha)
=\kappa_4(T(h_i),Y,Y,Y).
\]
The same reasoning gives the body term \(\kappa_4(X,Y,Y,Y)\). Thus
\[
\widetilde b_\alpha
=-A-\alpha\kappa_4(T(h_0),Y,Y,Y)
+\alpha^2\kappa_4(T(h_1),Y,Y,Y)
=-A+O(\alpha).
\]
All three actual cumulants are finite. The signs in WN14 agree with
\(X-\widetilde\ell_\alpha=X-\alpha Z_\alpha(h_0)+\alpha^2Z_\alpha(h_1)\).
No divergent noise covariance survives, and no moment of a growing optimal microscopic regression vector is used.

## 6. Exact score comparison and the \(\alpha^3\) coefficient

For any record-measurable \(P\in L^2\),
\[
\mathcal J_\alpha(P)=2E[XP]-EP^2
=E m_\alpha^2-E|m_\alpha-P|^2.
\]
The continuous linear projection property gives
\[
E[X\ell_\alpha]=E\ell_\alpha^2=Q_\alpha,\qquad
X-\ell_\alpha\perp Z_\alpha(H).
\]
Since \(\ell_\alpha-\widetilde\ell_\alpha\) is in that linear space,
\[
\mathcal J_\alpha(\widetilde\ell_\alpha)=Q_\alpha-\epsilon_\alpha^2.
\]
For an arbitrary real coefficient \(\lambda\), direct expansion gives
\[
\mathcal J_\alpha(\widetilde\ell_\alpha+\lambda\mathcal C_\alpha)-Q_\alpha
=-\epsilon_\alpha^2+2\lambda\widetilde b_\alpha-\lambda^2S_\alpha.
\]
Optimizing this one scalar gives exactly \(\lambda_\alpha=\widetilde b_\alpha/S_\alpha\) and WN18. The mixed linear/cubic term has already been included in \(\widetilde b_\alpha\); no spurious orthogonality is imposed.

Dividing the resulting gain by \(\alpha^3\),
\[
\frac{\mathcal J_\alpha(P_\alpha)-Q_\alpha}{\alpha^3}
=\frac{\widetilde b_\alpha^2}{\alpha^3S_\alpha}
-\alpha^2\langle C^2v,R_\alpha C^2v\rangle_H
\longrightarrow\frac{A^2}{6n^3}.
\]
Since \(n=\|h\|_H^2\), the denominator is \(6\|h\|_H^6\), not \(6\|h\|_H^3\). The exact linear cost is two powers smaller than the gain after this division.

If the law is non-Gaussian, §3 gives \(A>0\), so the gain is positive for every sufficiently small \(\alpha>0\). The inequality WN20 is a valid directly checkable sufficient threshold, because its right side is an upper bound for the exact linear cost. Its input consists of the fixed mixed fourth cumulants, trace fourth and sixth moments, and deterministic covariance integrals; it does not certify their unknown critical values.

The score maximum over all measurable record predictors is \(Em_\alpha^2\), while the complete linear maximum is \(Q_\alpha\). Therefore
\[
E|m_\alpha-\ell_\alpha|^2
=Em_\alpha^2-Q_\alpha
\ge\mathcal J_\alpha(P_\alpha)-Q_\alpha.
\]
Taking the scaled limit inferior proves WN21. It is compatible with the inherited SL \(O(\alpha^2)\) upper bound. The candidate asserts no complete nonlinear \(O(\alpha^3)\) upper bound.

If the law is Gaussian, all three cumulants in \(\widetilde b_\alpha\) vanish exactly, so \(\lambda_\alpha=0\) and the chosen predictor is the two-term linear approximation. Its score is \(Q_\alpha-\epsilon_\alpha^2\), while \(m_\alpha=\ell_\alpha\). Thus the scaled limit in WN19 is zero, not a positive false Gaussian gain.

## 7. Fixed-strength Bernoulli records: all needed moment limits

The microscopic statistic is
\[
Z_a(g)=\frac{a^\Delta}{\alpha c}
 \sum_z B_z\sigma_z g(az),\qquad
\pi_z=1-e^{-\alpha c^2a^{2-p}\rho(az)}.
\]
At each fixed \(\alpha>0\), there are \(O(a^{-2})\) possible observation sites in a fixed rescaled compact set. Write its conditional centered part as
\[
N_a(g)=\sum_z d_z(B_z-\pi_z),\qquad
d_z=\frac{a^\Delta}{\alpha c}\sigma_zg(az).
\]
Conditional on the spins, these variables are independent. For every fixed integer \(j\ge2\), the centered Bernoulli cumulant \(\kappa_j(B_z-\pi_z)\) is a polynomial in \(\pi_z\) vanishing at zero, hence has absolute value at most \(C_j\pi_z\) on \([0,1]\). Since \(|\sigma_z|=1\),
\[
\begin{aligned}
\sum_z|\kappa_j(d_z(B_z-\pi_z)\mid\sigma)|
&\le C_{j,\alpha,c,g}a^{j\Delta}\sum_z\pi_z\\
&\le C_{j,\alpha,c,g,\rho}
 a^{j\Delta}a^{2-p}a^{-2}\\
&=C_{j,\alpha,c,g,\rho}a^{(j-2)\Delta}.
\end{aligned}
\]
The first conditional cumulant is zero. For small \(a\), every higher conditional cumulant of the sum is uniformly bounded. Each fixed even conditional moment is a finite sum over set partitions without singleton blocks. Taking absolute values of these finitely many products gives a uniform bound for every fixed even order, uniformly in every spin configuration. This establishes WN23 without treating a negative Bernoulli cumulant as positive.

Finite joint collections are handled by applying the same calculation to their linear combinations, or by Hölder after bounding the coordinates. The constants may depend on the fixed strength; uniformity as \(\alpha\downarrow0\) is neither needed nor claimed at this stage.

The conditional mean has the exact trace-statistic representation
\[
E[Z_a(g)\mid\sigma]
=c\,a^{2-\Delta}\sum_z
 g(az)\frac{1-e^{-t_a\rho(az)}}{t_a}\sigma_z,
\qquad t_a=\alpha c^2a^{2-p}.
\]
For fixed \(\alpha\), its deterministic profile converges in every fixed smooth seminorm to \(\rho g\), with error \(O(t_a)\). Its coefficients in absolute value are bounded by the fixed positive profile \(\rho|g|\), since
\((1-e^{-t\rho})/t\le\rho\). The plane covariance estimate from \((P)\), with \(p<2\), uniformly bounds that envelope's variance; the finite positive-source Wick inequalities uniformly bound all fixed even moments of the mean. The same reasoning bounds every fixed body smear.

Combining conditional centered-noise bounds and mean bounds gives all fixed even moments of the three record statistics, jointly with \(X_a\). Hölder consequently gives uniform integrability for the degree-six terms in \(P_{a,\alpha}^2\) and the mixed degree-four terms in \(X_aP_{a,\alpha}\); if needed one uses a higher fixed even moment, which is already available. These estimates are uniform in genuine free outer boxes because their nonnegative correlations are bounded by the specified infinite-state correlations.

The weak joint same-law record limit from SL therefore passes **all** moments needed for the score:
\[
2E[X_aP_{a,\alpha}]-E[P_{a,\alpha}^2]
\longrightarrow
2E[XP_\alpha]-E[P_\alpha^2].
\]
The finite predictor uses the fixed limiting constants \(\nu,n,\lambda_\alpha\), as stipulated. It need not be normally ordered at the finite record's exact variance; the score convergence follows directly from joint moment convergence. No finite non-Gaussian noise correction is silently discarded before the mesh limit.

## 8. Exact order of limits and the correct linear benchmark

For each fixed \(\alpha>0\) and each fixed mesh \(a\), first exhaust the free outer box. The body and observation supports involve finitely many spins at that fixed mesh; all their spin/mask polynomial moments converge. No growing-volume posterior convergence is needed.

Next send \(a\to0\) along the already selected body/trace law sequence. The fixed-strength moment bounds in §7 and SL's stable joint convergence identify the polynomial score limit. Only **after** those two limits may \(\alpha\downarrow0\) be taken. The candidate does not claim a diagonal strength schedule \(\alpha=\alpha(a)\); the fixed-\(\alpha\) constants would not justify one.

The exact finite posterior \(M_{a,N}=E_N[X_a\mid B,\sigma_B]\) obeys
\[
E_NM_{a,N}^2-E_N|M_{a,N}-P_{a,\alpha}|^2
=2E_N[X_aP_{a,\alpha}]-E_NP_{a,\alpha}^2,
\]
because \(P_{a,\alpha}\) is measurable for that actual full finite record. Thus the right side has the proved limit even if the two terms on the left have no individually identified common continuum limit. This is the correct use of the score identity.

For each deterministic fixed smooth linear test \(g\), its limiting score is the score of \(Z_\alpha(g)\), at most \(Q_\alpha\). Density of \(C_c^\infty\) in \(H\), together with continuity and coercivity of the record map, makes the supremum of these **continuum limiting fixed-test scores** equal to \(Q_\alpha\). The argument takes the fixed-test limits before this density supremum. It does not interchange a supremum over growing microscopic coefficient arrays with the mesh limit.

In particular, nothing here identifies \(Q_\alpha\) with the limit of the best linear predictor whose coefficients can depend on the entire random mask. Nor does it establish convergence of the whole microscopic record likelihood, equality of limiting microscopic explained variance with \(Em_\alpha^2\), or disappearance of hidden boundary information. The manuscript explicitly retains all these distinctions.

## 9. Research meaning and verdict

The genuinely new deductions checked here are:

1. fixed-positive mixed body/plane detection of non-Gaussianity using the inherited analytic nonpositive four-point kernel;
2. a pair of fixed smooth linear tests with exact order-\(\alpha^5\) approximation cost to the full continuous linear predictor;
3. exact noisy cubic variance and signal formulas, and an order-\(\alpha^3\) positive score gain with coefficient \(A^2/(6\|h\|_H^6)\);
4. a three-test actual finite-record realization of that score through uniform moment bounds and the specified outer-box/mesh/strength order.

These are meaningful conditional certificates. Their proof does not use Gaussian closure, assume that a normal-ordered cubic is linearly orthogonal in a non-Gaussian law, or turn positive finite erasure prediction into a nonlinear critical amplitude. The still missing actual input is a proof that the relevant law is non-Gaussian, equivalently a positive \(A\) in this conditional analytic class. The candidate supplies a way to detect and exploit that information from a fixed set of moments; it does not supply its value.

The whole frozen candidate passes this review without a required mathematical edit.

