# A rooted resolvent for mixed-current contact

Research date: 2026-10-06. Inspected main: `4917f1ac9dfad68cad8026fd87d8695ad9f17660`. Original obligation investigated: O3. This is a finite mixed-domain contact bound, not a positive critical-scale fourth defect or a completion of O1--O5.

The read-only second unit's [mixed-current contact note](../../critical-3d-ising-conformal-limit-2/msg/mixed-current-contact.md) identifies the component-sign law and proves cubic and exponential estimates. The present note retains its full mixed-domain Gaussian majorant WITH the root insertion, obtaining a determinant-resolvent expression and a contact bound with the mixed bubble budget. A finite six-vertex ferromagnet disproves the tempting shortcut C <= AB. It does not refute the second unit's desired full-domain triangle estimate; that estimate remains unresolved.

[Sources](../input/sources/mixed-rooted-contact-resolvent.json) | [Self-review](review-mixed-rooted-contact-resolvent.md) | [Exact checks](../checks/check_mixed_rooted_resolvent.py)

## 1. The unchanged mixed-domain experiment

Let H be a finite free zero-field ferromagnetic Ising graph with finite nonnegative couplings. Let D be an induced subgraph with inherited couplings. Take independent sourceless integer currents n_D on D and m_H on H. Components in this note use ONLY edges of the restriction (n_D+m_H)|_D. An excursion through H minus D is not an allowed connecting path. Isolated vertices count as components. Fix a root u in D and weights h_x >= 0 on D. If K_u is the restricted component of u, put

\[
 Z=\sum_{x\in D}h_x1_{\{x\in K_u\}}.
 \tag{1}
\]

Let G_D and G_H denote zero-field spin covariances, with G_H restricted to D in matrix expressions. Write d_x=G_D(u,x), b_x=G_H(u,x), and

\[
 A=\sum_xh_xd_xb_x,\qquad
 B=\sum_{x,y}h_xh_yG_D(x,y)G_H(x,y).
 \tag{2}
\]

Neither G_D nor the original source distribution is replaced by an undeleted counterpart. B>0 for h nonzero because its diagonal contains sum_x h_x^2.

Here is the inherited exact sign law and its finite justification. Give independent fair signs to the restricted current components, writing q_x for the component sign at x. For every set L subset D,

\[
 E\prod_{x\in L}q_x=G_D(L)G_H(L),\qquad E Z=A.
 \tag{3}
\]

Conditional on the currents, the sign moment is the indicator that every restricted component contains an even number of L-marks. Switching both color boundaries by L is feasible exactly on this event, using only links inside D; links outside D stay in the H-current. After switching, a D-current with boundary L makes the event automatic. Dividing the resulting Z_cur(D;L) Z_cur(H;L) identity by the two sourceless partitions proves (3). This includes cancelled repeated labels and an isolated marked root. All sign Fourier moments therefore agree with those of sigma_D tau_H restricted to D, for two independent free Ising fields on their indicated domains. This factorization and sign law are credited to the second unit, not claimed new here.

## 2. Exact rooted Gaussian majorant

Let W=diag(h), and define

\[
 P=W^{1/2}G_DW^{1/2},\quad Q=W^{1/2}G_HW^{1/2},\quad
 a=W^{1/2}d,\quad b_*=W^{1/2}b.
 \tag{4}
\]

Both P,Q are positive semidefinite and have nonnegative entries. Their product need not be symmetric, but its eigenvalues are real and nonnegative: its nonzero eigenvalues coincide with those of P^{1/2}QP^{1/2}. Set lambda=the spectral radius of PQ. Then lambda <= tr(PQ)=B. If h nonzero, B and lambda are positive; the case h=0 is trivial and treated separately. For t>=0 with t^2 lambda<1 define

\[
 \mathcal D(t)=\det(I-t^2PQ)^{-1/2},\qquad
 \mathcal R(t)=a^T(I-t^2QP)^{-1}b_*,\qquad
 \mathcal F(t)=t\,\mathcal R(t)\mathcal D(t).
 \tag{5}
\]

The positive branch of the determinant is used. Zeros of h cause no difficulty: the expressions extend by continuity and use no inverse of W or of a covariance.

**Theorem 1.** The following are coefficientwise inequalities of nonnegative power series, and hence ordinary inequalities on their common interval of convergence:

\[
 \boxed{E\sinh(tZ)\preceq\mathcal F(t),\qquad
 E[Z\cosh(tZ)]\preceq\mathcal F'(t).}
 \tag{6}
\]

In particular the second assertion is not obtained by differentiating an arbitrary pointwise inequality.

### Component coloring and the root

Put X=sum_x h_x q_x. Conditional on the component partition, with component masses z_K, the fair-sign calculation gives

\[
 E_{\rm sign}[q_u\sinh(tX)]
 =\sinh(tZ)\prod_{K\ne K_u}\cosh(tz_K)
 \succeq\sinh(tZ).
 \tag{7}
\]

Each coefficient of E[q_u sinh(tX)] is a nonnegative sum of products G_D(u,x_1,...,x_{2m+1}) G_H(u,x_1,...,x_{2m+1}), by (3). Apply the finite ferromagnetic Wick upper bound separately to the two factors, retaining repeated physical labels. If g_D,g_H are independent centered Gaussian vectors with covariances G_D,G_H, this bounds the coefficient by that of

\[
 E[g_{D,u}g_{H,u}\exp(t g_D^T W g_H)].
 \tag{8}
\]

Only odd powers survive in (8). No Gaussian hypothesis about the Ising fields is made.

### Evaluate the Gaussian expression

Integrate g_D first. Gaussian integration by parts gives

\[
 E_{g_D}[g_{D,u}\exp(tg_D^TWh)]
 =t(d^TWh)\exp(\tfrac12t^2 h^T WG_DWh).
\]

The tilted g_H covariance is (I-t^2G_HWG_DW)^{-1}G_H and its normalization is the determinant in (5). Consequently (8) equals

\[
 t\,d^TW(I-t^2G_HWG_DW)^{-1}b\,
       \det(I-t^2G_HWG_DW)^{-1/2}
 =\mathcal F(t).
 \tag{9}
\]

The calculation follows first with positive-definite covariances and then by continuity; actual finite Ising covariance matrices are already positive definite, since every spin configuration has positive probability. Combining (7)--(9) proves the first part of (6). Differentiate its coefficientwise comparison to obtain the second part. The Gaussian integral and its series are finite when t^2 lambda<1, justifying all nonnegative series sums.

The first terms preserve the prior mixed cubic expression exactly. Define

\[
 C=\sum_{x,y,z}h_xh_yh_z\,
      d_xG_D(y,z)b_yG_H(x,z)=a^TQPb_*.
 \tag{10}
\]

Then F(t)=tA+t^3(AB/2+C)+O(t^5), giving E Z^3 <= 3AB+6C. This is the second unit's existing cubic inequality. The new content of (5)--(6) is the all-order rooted mixed-domain expression, rather than another assertion of that cubic formula.

## 3. Contact bounds without deleting the root dependence

**Corollary 2.** If A>0, then for every allowed t>0,

\[
 \boxed{P(Z>0)\ge
       \frac{tA}{2\log(4\mathcal F'(t)/A)}.}
 \tag{11}
\]

Indeed, F'(t)>=A by its nonnegative series. Set z_0=t^{-1} log(4 F'(t)/A). From (6) and cosh(tz)>=e^{tz}/2,

\[
 E[Z1_{\{Z>z_0\}}]\le2\mathcal F'(t)e^{-tz_0}=A/2.
\]

Since E Z=A <= z_0 P(Z>0)+E[Z1_{Z>z_0}], (11) follows. If A=0, Z=0 almost surely and the asserted lower bound is defined to be zero. In particular, no logarithm of 0/0 is evaluated. The quotient is invariant under common positive rescaling of h with the compensating rescaling of t.

A simpler closed form uses B, not the larger all-H bubble. Define

\[
 E_0=(a^TQa)(b_*^TPb_*),\qquad
 L_0=\sqrt{E_0/B},\qquad \eta=L_0/A\quad(A>0).
 \tag{12}
\]

**Corollary 3.** For A>0,

\[
 \boxed{P(Z>0)\ge
       \frac{A}{4\sqrt B\log(8(1+\eta))}.}
 \tag{13}
\]

The root-imbalance parameter eta cannot be dropped by asserting it is at most one for arbitrary nested domains. Section 4 gives an exact counterexample to that assertion.

### Matrix bounds and the numerical constants

For k>=1, put c_k=a^T(QP)^k b_*. Nonnegative matrix entries make c_k>=0. With T=Q^{1/2}PQ^{1/2}, Cauchy--Schwarz and the operator norm give

\[
 c_k=(Q^{1/2}a)^T T^{k-1}Q^{1/2}Pb_*
 \le\lambda^{k-1/2}\sqrt{E_0}
 \le B^kL_0.
 \tag{14}
\]

For the penultimate step, ||Q^{1/2}Pb_*||^2 <= lambda b_*^TPb_*. This follows by writing P^{1/2}QP^{1/2} between P^{1/2}b_* and itself. It remains valid for singular P,Q. If lambda=0 both sides vanish; h nonzero in the present model prevents that case.

The determinant series has nonnegative coefficients. Its logarithm is one half of sum_{j>=1} tr((PQ)^j)t^{2j}/j. Nonnegative eigenvalues imply tr((PQ)^j)<=B^j, hence coefficientwise

\[
 \mathcal D(t)\preceq(1-t^2B)^{-1/2},\qquad
 \mathcal F(t)\preceq
 tA(1-t^2B)^{-1/2}+tL_0(t^2B)(1-t^2B)^{-3/2}.
 \tag{15}
\]

At t_0=1/(2 sqrt B), differentiation of this series yields

\[
 \mathcal F'(t_0)
 \le(4/3)^{3/2}(A+L_0)<2(A+L_0).
 \tag{16}
\]

Substituting the upper bound in the logarithm of (11) proves (13). Every logarithm has argument at least eight in (13).

The Schur complements of the root variance G_D(u,u)=G_H(u,u)=1 give P-aa^T >=0 and Q-b_*b_*^T>=0. Thus a^TQa<=B and b_*^TPb_*<=B, so eta<=sqrt B/A. This finite estimate is not a scale-uniform critical bound. When D=H, one has a=b_*, P=Q and

\[
 \eta=\frac{a^TPa}{\sqrt B\,a^Ta}\le1.
 \tag{17}
\]

This recovers the same-domain constant-logarithm form. The nested-domain situation has additional root geometry and is not covered by that simplification.

The earlier contact bound uses A/[4 sqrt(B_H) log(16 A_H/A)], with A_H=sum h_xG_H(u,x)^2 and B_H=sum h_xh_yG_H(x,y)^2. The new B is no larger than B_H, but its imbalance is different. Neither lower bound is asserted to dominate the other for every graph or source; one may retain their maximum and the exact optimized bound (11).

## 4. A finite obstruction to C <= AB

Let H have vertices 0,...,5 and edges, in the displayed order,

\[
 (0,1),(1,2),(2,3),(0,4),(4,3),(1,5),(5,2),
\]

with tanh K_e respectively

\[
 (1/10,1/10,1/2,9/10,9/10,9/10,9/10).
\]

Let D be the induced path on 0,1,2,3, take root u=0, and h_1=h_2=h_3=1,h_0=0. Every coupling is finite and strictly positive. Exact integer spin sums, independent of any current enumeration, give

\[
 A=\frac{287793}{5589275},\quad
 B=\frac{21063936}{5589275},\quad
 C=\frac{52976337021117}{249919960205000},
\]

\[
 \boxed{C-AB=\frac{4479910355133}{249919960205000}>0,\qquad
 \frac{109}{100}<\frac C{AB}
 =\frac{5886259669013}{5388491851776}<\frac{11}{10}.}
 \tag{18}
\]

For reproducibility, G_D on the path is the product of its edge tangents. The full H covariance restricted to D is

\[
 \begin{pmatrix}
 1&95330/223571&105761/223571&184222/223571\\
 95330/223571&1&1907561/2235710&542561/1117855\\
 105761/223571&1907561/2235710&1&122842/223571\\
 184222/223571&542561/1117855&122842/223571&1
 \end{pmatrix}.
\]

Substitution gives (18). The exact mixed-current oracle also agrees with the sign law and the new resolvent bounds on this graph. Since (14) gives C<=B L_0, equation (18) forces eta>1 as well. This is a genuine nested-domain Ising covariance example, not arbitrary positive matrices.

The example only rejects the proposed step C<=AB. It does not refute E Z^3<=9AB itself, since an upper majorant exceeding 9AB need not mean the actual moment exceeds it. It does not refute the full-domain pointwise triangle bound discussed below. The graph contains a triangle and unequal couplings; it is not a cubic critical box or a counterexample to the original CFT target.

## 5. Apply to the actual conditional exterior experiment

Condition on a complete native marked parity component record r=(a,b,S,xi) in the second unit's [native decoration factorization](../../critical-3d-ising-conformal-limit-2/msg/native-decoration-capacity.md). Put D=H minus S. The exterior current experiment is precisely an independent sourceless current on D and a full-graph sourceless current on H, restricted to D for its internal components. The first current's even crossing counts between D and S are independent of this exterior pair. At uniform coupling beta, a crossing count is positive with probability p_0=1-sech(beta)>0.

For each vertex in Gamma={x in D:x is adjacent to S}, select one crossing edge. These are distinct edges. Let h>=0 have support in Gamma and be chosen from r alone, independently of exterior current samples. On the event K_u intersects {h>0}, choose a visited vertex by a deterministic rule. Its selected crossing edge is positive with independent probability p_0, and then the exterior component attaches to the already connected native set S. Therefore, for u outside S,

\[
 \boxed{P(u\text{ belongs to the augmented source component}\mid r)
 \ge p_0\sup_{h\ge0,\ \operatorname{supp}h\subset\Gamma}
       \frac{A}{4\sqrt B\log(8(1+\eta))}.}
 \tag{19}
\]

The exact version (11), also optimized over its allowed t, is valid in place of (13). Zero numerators contribute zero; for u in S the attachment probability is one. Nonuniform positive crossing probabilities may be retained individually, or bounded below before this step. No auxiliary current is inserted into the definition of the native source component or its sampling law.

Equation (19) still contains G_{H minus S}(u,x) through A and the root factors. It supplies no scale-uniform lower bound for them on the original random domain. A smaller denominator does not by itself prove a positive critical-scale attachment or a native meeting lower bound.

## 6. What remains after this batch

The desired pointwise estimate P(x,y in K_u)<=2 G_H(u,x)G_H(u,y)G_H(x,y), with connecting paths restricted to D, is neither proved nor refuted here. The same-domain source-subadditivity proof cannot be applied without handling the H-current's exterior excursions. The sign law, the rooted resolvent, and the failure of C<=AB do not remove that distinction.

The preceding endpoint batch concerns only the conditional pure-power exponent Delta=3/4. Below that endpoint, the actual fixed critical model still needs a positive source-averaged fourth defect. The now proved free-box localization and colored-fragment capture already control outer-volume errors. The remaining native contact obstruction is quantitative response in the random deleted domain, not another finite capture or resampling identity. Further expansion of the resolvent without a lower estimate for A or an actual critical geometric comparison would be auxiliary-only progress and is not a proposed resolution of O3. O1, O2, O4 and O5 remain separate.

## 7. Verification boundary

The standard-library checker uses integer spin weights for G_D and G_H and independent exact mixed-current parity/support states for the restricted component law. All current multiplicities are summed, not truncated. It verifies every component-sign Fourier coefficient in its models, the root mean, odd moments through degree seven, the mixed cubic identity, and the root-Schur and matrix-power estimates. A third oracle recursively enumerates Gaussian Wick pairings through degree five and compares them with the determinant-resolvent coefficients. The six-vertex sign violation is certified in exact rational arithmetic; floating exploratory values are not evidence in the report.

The determinant, contact tail estimate, all-order coefficient bounds and conditional exterior implication rest on the proof above, not finite enumeration. The evidence is proof self-review and finite regression, not an independent-agent review or proof-assistant certificate. A full-checkout consistency check remains unavailable and is not replaced by an inventory fallback. Only pro-unit files are writable in this task.

## Concurrent source update before publication

Main advanced to `f07f62a288540b765f99ea7da088bd83cee9e577` while this batch was being checked. The intervening changes are confined to the read-only second unit. Its new `msg/native-domain-potential.md` was read: an accessible-boundary-edge identity supplies an averaged deleted-domain potential lower bound and, under two-sided powers with 1<p<3/2 and delta_N tending to zero, a localized positive-probability potential alternative on native records. This is more information than the earlier absence of any averaged potential estimate. It does not provide a pointwise comparison G_D>=cG_H or convert augmented attachment into native meeting. The present resolvent bound is proved independently of that new note; combining the two is not claimed to exclude a Gaussian branch. The remaining question is how the now available averaged boundary potential forces interaction of two original sourced components, with their source law unchanged. No parallel files are modified.
