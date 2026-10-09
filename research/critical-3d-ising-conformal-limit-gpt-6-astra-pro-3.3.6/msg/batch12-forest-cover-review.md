# Complete independent review: forest response covers

Unit Ising 3.3.6. Reviewer: spatial branch. Date: 2026-10-09 UTC.

**PASS.** I read and independently reconstructed the complete [forest-cover manuscript](../work/batch12-forest-cover-transfer.md), FC1–FC20 and Sections 1–6. Its checked input SHA256 is **2f6af84f57ef1fb66396aba1e840fb0dbfd092a04dae8b1dc1df8767f63b2c72**. No mathematical correction is required.

I did not develop this new proof. Before review, root announced its proposed transfer formula and obstruction. I supplied only the precise location of an existing accepted SP11 lower-bound input, at root's request; this source pointer is disclosed here and is not a derivation of any new FC step. The motivating two-cut idea is attributed in the manuscript to the linear branch. I neither use its new UC proof as a premise nor count this review as a review of UC.

## 1. Complete scope and adopted inputs

The finite transfer is for a finite free zero-field pair ferromagnet with finite nonnegative couplings, a fixed nonzero nonnegative source \(w\), and a finite observation subset. Every comparison forest has the same physical vertex set and source vector, and coordinatewise smaller nonnegative couplings. Edges of zero coupling and isolated vertices are allowed. All inverse matrices used by the forest estimate are on the whole finite forest.

The additional lattice obstruction restricts the forests to the physical vertices and nearest-neighbor edges of \(\mathbb Z^3\), with each coupling at most the fixed finite \(\beta_c\). It concerns their zero-field free states. It is not stated for stronger effective edges, hidden vertices, arbitrary boundary laws, or signed mixtures.

I checked the following dependencies in their used scope:

* B11 LF2, the full-vertex forest estimate \(p_T^Tc_T^{-1}p_T\le2K_T\), with \(K_T=-\kappa_{4,T}(X)/2\). I previously completed the separate full LF1–LF23 review at frozen SHA256 109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3. For the present review I checked again the full-source definition, inverse-index convention, and free-forest two-point formula.
* B11 VO1–VO14 was read in full again, with particular reconstruction of its nonnegative linear optimum and the general-source third coefficient in Section 3. Its matrix optimum, tail argument, and original conditional-output formula have precisely the scope used here. This FC review does not add another review vote to VO.
* The complete new [clock source audit](batch12-clock-source-audit.md), CKI1–CKI13 and Sections 1–5, checked SHA256 ae978904b52e9e889521a1878bbe951b0ddccceffc415d159d235ab85c599629.
* The full original finite clock proof and full original review embedded in [input/batch12-peer-intake.json](../input/batch12-peer-intake.json), at b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9. Their exact hashes are given in Section 2 below. Only the finite normalized character comparison and its fourth-Ursell consequence are adopted for FC.
* B10 SP11–SP12 was reread at its original critical/free/Gaussian-source scope. The derivation of \(\lambda_R\ge cR\) is checked in Section 6 below. The original external source proof is not newly claimed as part of this review.

No numerical experiment is a premise.

## 2. Raw fourth monotonicity and its normalization

The archived Defect original has SHA256
2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5
and Git blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0.
Its complete written review has SHA256
05986342cb7a4136782fc46922cd8bb50e5c240f15c409275679bab60f04f6b6
and blob ea7d2b39e8d9b95ac7eef359b0dc595babf773ef.
I read both entire objects, and independently reconstructed the finite portion used by FC rather than taking the existing review verdict as a substitute.

For the four-state clock base, pairs \(a,b\in(\mathbb Z/8)^V\) of equal coordinate parity form a domain of size \(32^{|V|}\). The map
\((a,b)\mapsto(\pi(a+b)/4,\pi(a-b)/4)\) has two preimages per site and maps onto independent uniform clock pairs. Cosine sums factor as two cosines; differences factor as minus two sines. Grouping by common parity gives the square sum with coefficient
\(2^m(-1)^r/32^{|V|}\). For odd \(r\), inversion within each parity coset makes the inner sum zero; for even \(r\), all terms are nonnegative. Repeated charges, zero charges, and the empty product cause no exception.

For \(J\ge|L|\), the two coefficients in the duplicated exponent are \(J_e+L_e\) and \(J_e-L_e\). Both are nonnegative. The absolutely convergent finite exponential expansion, with a target sum or difference inserted, therefore has nonnegative integral. Its normalizer is the mixed positive product \(\mathcal Z_J\mathcal Z_L\). Dividing proves
\[
|\langle\cos(q\cdot\theta)\rangle_L|
\le\langle\cos(q\cdot\theta)\rangle_J
\]
without a partition-ratio substitution.

The two-replica map
\(z_x=e^{-i\pi/4}(\sigma_x+i\tau_x)/\sqrt2\)
has the required interaction \(2L_e\cos(\theta_x-\theta_y)\).
For four formal labels, the all-plus character has mean
\[
\mathbb E\operatorname{Re}(z_1z_2z_3z_4)=-U_{4,L}/2.
\]
The factor follows from the phase \(-1\), the factor \(1/4\), the two same-layer fourth moments, and the six two-two terms. This calculation is polynomial in the formal labels and remains valid at collisions. The normalized comparison thus gives
\(|U_{4,L}|\le-U_{4,J}\).

Taking both coupling fields nonnegative gives
\(0\le-U_{4,T}\le-U_{4,H}\).
Smearing with the same nonnegative four source weights and multiplying by \(1/2\) proves
\[
0\le K_T\le K_H.
\]
It does not compare \(K_T/C_T^2\) with \(K_H/C_H^2\). FC5 retains this exact distinction. No signed infinite-volume uniqueness, current phase estimate, conditioned FK law, or posterior model is used in this step.

## 3. Finite positive-cover transfer

For every nonempty finite observation set, \(c_H=G_H\circ G_H\) is the covariance of the allocation variables \(q=\sigma\tau\). Every finite spin pattern has positive probability at finite couplings; replica independence gives full support of \(q\). A linear form vanishing in \(L^2(q)\) therefore vanishes at every sign configuration, so every coefficient is zero. This proves the positive definiteness required for FC3 and the analogous forest matrices. The empty observation set has value zero as stated.

Fix a feasible \(a\ge0\), extended by zero outside the observation set. GKS and coupling domination give \(G_T(i,j)^2\le G_H(i,j)^2\) entrywise. Because \(a_i a_j\ge0\),
\[
a^Tc_Ta\le a^Tc_Ha\le1.
\]
This is not a claim that \(c_H-c_T\) is positive semidefinite. That distinction is necessary and is made explicitly in the manuscript.

Cauchy–Schwarz for the full positive definite \(c_T\), followed by the retained forest theorem and the raw comparison above, gives
\[
0\le a^Tp_T
\le\sqrt{a^Tc_Ta}\sqrt{p_T^Tc_T^{-1}p_T}
\le\sqrt{2K_H}.
\]
There is no inverse of a principal submatrix and no assumption on the sign of a principal inverse charge.

The positive quadratic cover \(p_H\le\sum\eta_jp_{T_j}\) can now be summed against \(a\), yielding
\(a^Tp_H\le B\sqrt{2K_H}\).
Only at this point is the expression divided by the original \(C_H\). Squaring and optimizing gives
\(\mathcal O_H(I)\le2B^2\delta_H\), exactly FC7. If \(B=0\), the covered response on \(I\) vanishes and the same conclusion holds directly. No division by a forest source variance appears.

For a positive linear cover, weighted Cauchy–Schwarz gives
\((\sum\alpha_jF_{T_j})^2\le S\sum\alpha_jF_{T_j}^2\).
Thus \(\eta_j=S\alpha_j\) has total mass \(S^2\), proving the fourth power in FC10. The \(S=0\) case is covered separately. Positive finite mixtures satisfy the same inequalities by integration; a measurable coupling family and finite mass suffice in the finite graph, where all responses are bounded by \(\|w\|_1\).

Signed coefficients would invalidate both the coordinatewise cover summation and the simple weighted square estimate. The manuscript correctly excludes them. The transfer changes neither the original observation experiment nor its denominator.

## 4. Logistic corollary and exact output covariance

The general-source tail calculation has the right normalization. With
\(T=a^Tq\), \(\ell=E(dT)\), and
\(H(r)=E[d\,1_{\{T>r\}}]\ge0\),
global flip of one replica makes \((d,T)\) jointly odd and gives
\[
\ell=2\int_0^\infty H(r)\,dr,\quad
E(dT^3)=6\int_0^\infty r^2H(r)\,dr.
\]
The retained general nonnegative-coefficient third-moment bound is
\(E(dT^3)\le9(a^Tc_Ha)\ell\le9\ell\), with no forest assumption. Integrating the derivative of the odd logistic function yields
\[
\theta(1-3\theta^2)\ell
\le b_\theta\le\theta\ell
\quad(0\le\theta\le1/\sqrt3).
\]
The endpoint follows either directly from the nonnegative lower expression or by continuity; it introduces no extra assumption beyond the strict interval stated in one retained version.

For \(\theta=1/[2\max(1,B)]\), FC7 gives
\[
b_\theta^2\le\theta^2\mathcal O_H(I)
\le2\theta^2B^2\delta_H\le\delta_H/2.
\]
Also \(\theta\le1/2\), so \(1-3\theta^2\ge1/4\). At an attained optimizer, this gives
\(b_\theta^2\ge\theta^2\mathcal O_H(I)/16\), including the zero-optimum convention.

The channel is the common binary law specified in FC12. Its odd likelihood correction leaves the even \(m\) and \(m^2-d^2\) means unchanged, and changes the mean of \(d\) to \(yb_\theta\). The original identity
\(E(m^2-d^2)=1-\delta_H\)
therefore gives, at each output,
\[
\operatorname{Cov}(m+d,m-d\mid Y=y)=b_\theta^2-\delta_H.
\]
Thus the sign and the factor \(1/2\) in FC12 are correct. There is no posterior-FKG claim, no nonnegative tilt substitution for a signed allocation posterior, and no forest-generated augmentation of the original channel.

## 5. Physical subforest susceptibility

On each finite free forest, an independent fair root spin and independent edge signs give the exact path formula. Two vertices in distinct components have correlation zero. Within a component,
\[
G_T(x,y)=\prod_{e\in[x,y]}\tanh J_e^T
\le t^{|x-y|_1},\quad t=\tanh\beta_c<1.
\]
The inequality uses that a physical nearest-neighbor path has length at least the ambient \(\ell^1\) distance and that \(t<1\). It allows arbitrary inhomogeneous weakened edges.

For an infinite forest in its free state, any fixed finite connecting path is eventually present in a finite exhaustion. Additional branches have no induced field under free zero-field boundary conditions; the same path formula already holds in every such finite forest. If no connecting path exists, the vertices remain in separate components. This proves the claimed infinite free-state extension without appealing to uniqueness among other boundary laws.

Summing over the physical lattice yields
\[
\sum_yG_T(x,y)\le
\prod_{j=1}^3\sum_{m\in\mathbb Z}t^{|m|}
=\left(\frac{1+t}{1-t}\right)^3.
\]
The ambient lattice sum counts at most one vertex per displacement, so an abstract branching-tree volume calculation is irrelevant. Multiplication by the unchanged Gaussian weights, all at most one, proves FC16. Missing finite-forest vertices may be isolated; the diagonal term remains bounded by the same lattice sum.

## 6. Critical source and finite-box quantifiers

At the origin, the original full critical Gaussian response is \(\lambda_R\). Every allowed forest response is at most \(L_\beta\), so positive linear and quadratic domination force
\[
S_R\ge\lambda_R/L_\beta,\qquad
B_R\ge\lambda_R^2/L_\beta^2.
\]
This holds for any number of forests and any positive finite mixture, even if both the family and its coefficients depend on \(R\). It only needs domination at the origin, and the obstruction accordingly restricts the observation window to contain the origin when applied to FC7.

The source lower bound used in FC19 follows exactly from retained B10 SP12:
\[
\lambda_R\ge cR^{3/2}/\sqrt{\mathcal B(2R)}.
\]
Its SP11 input is Duminil-Copin–Panis v2, PDF (1.40), HTML (1.41), with the free critical state and sufficiently large integer scales stated there. The previously proved MMS and fixed-dilation bubble comparison give the Gaussian statement for all real \(R\ge1\), after adjusting the finite initial range. The ordinary infrared estimate
\(G(x)\le C/(1+|x|)\)
implies \(\mathcal B(2R)\le CR\) by three-dimensional shell counting. Hence \(\lambda_R\ge cR\), and the stated cover mass orders follow. This is a use of an accepted earlier source bound, not a newly derived critical exponent.

For each fixed \(R\), the finite-box response
\(\sum_{y\in\Lambda}w_R(y)G_\Lambda(0,y)\)
increases to \(\lambda_R\): correlations increase with the free domain, the summands are nonnegative, and each fixed correlation has the free-state limit. The fixed Gaussian source is summable, although monotone convergence alone already identifies this nonnegative series. Choose the outer box only after fixing \(R\), large enough to give at least half the limit. Every physical subforest in that box still obeys the same \(L_\beta\) bound. This proves both factors \(1/2\) and \(1/4\) in FC20.

No uniform choice of outer-box depth in \(R\) is inferred. The finite transfer thus already encounters the diverging mass obstruction on genuine finite models, with the source truncation appropriate to each box and with the original full-source limit explicitly retained.

## 7. Conclusion and limits of this review

All FC1–FC20 statements pass under the hypotheses printed in the manuscript. The positive-cover transfer is valid and the physical critical subforest obstruction is quantitatively established. Together they rule out a bounded-total-mass cover of that specified kind; they do not show that the actual optimized ratio \(\mathcal O_H/\delta_H\) diverges.

The final exclusions are correct: strengthened or nonlocal effective couplings, added vertices, signed combinations, other boundary prescriptions, and laws sampled conditionally from the original spins are not the free physical forests used in the proof. No scaling-limit or conformal conclusion is claimed.

I checked the main input hash before reading and did not edit the manuscript. The new proof, the finite clock premise, and every normalization and limiting convention used by this transfer have been reviewed in full within the scopes stated above. This review is independent of the development announcements, except for the disclosed pointer to an already established source estimate.
