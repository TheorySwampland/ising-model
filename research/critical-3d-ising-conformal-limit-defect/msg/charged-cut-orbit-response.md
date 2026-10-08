# Normalized cut response and the covariance of orbit records

Research date: 2026-10-08. Baseline: `b94290490a8959d4df56ad56cacb3eb1743846ce`. This note retains the original four smooth profiles and thermal collar, and separates a cut response into its conditional global-phase response and the covariance describing transport of the orbit records. For the binary half-turn orbit, the actual averaged conditional contribution, normalized by the original fourth deficit, is at most \(CR^6e^{-cR^2}\). Thus the normalized between-orbit covariance recovers the actual cut response up to this explicit exponentially small error.

A four-phase quotient has an additional sign obstruction: on a positive-probability finite cylinder of the actual critical clock reference, its conditional original smeared charge mode is positive but its derivative is negative. These results do not give a positive source-scale response lower bound. They retain the full covariance term that a successful averaged estimate must control, and do not exclude another positive representation or a critical non-Gaussian limit.

## Original source and complete cut

Keep \(w_{i,R}(x)=b_Rf_i(x/R)\), with the original nonnegative nonzero smooth profiles of pairwise disjoint compact support. In the positive-reference four-state clock model, write

\[
z_x=e^{i\theta_x},\qquad
Z_i(\theta)=\sum_xw_{i,R}(x)z_x,\qquad
F_R(\theta)=\operatorname{Re}\prod_{i=1}^4 Z_i(\theta).
\tag{1}
\]

The exact four-charge identity gives the same original mixed fourth deficit,

\[
D_R(J)=2\langle F_R\rangle_{J,\mathrm{clk}}.
\tag{2}
\]

At homogeneous critical coupling, this clock reference is exactly two independent copies of the prescribed critical Ising state under the established four-state change of variables.

Write \(\mathcal A_R=\prod_{i=1}^4\sum_xw_{i,R}(x)>0\). The source observable obeys \(|F_R|\le\mathcal A_R\), with no replacement of its independently summed legs.

Choose one of the complete distance-level cuts \(B=\partial U\) in the [original collar construction](../work/stopping-residual-charge-bonus.md#endpoint-in-the-unchanged-thermal-collar). Every source-1 site lies inside \(U\), every site of the other three profiles lies outside, and no cut endpoint belongs to a source support for sufficiently large \(R\). The cut is a subset of the unchanged \(W_R\). Its cardinality \(m\) satisfies \(m\ge b_0R^2\), by the [axis-line area bound](joint-cut-interpolation-budget.md#minimum-area-of-the-original-collar-cut).

First work in a finite free outer graph containing the sources, \(U\), and its complete cut. Scale only the physical couplings on \(B\) to \(\lambda J_e\), \(0\le\lambda\le1\), with the other couplings fixed. This parameter examines a partial derivative inside the fixed response window. At \(\lambda=1\), every present coupling is \(\beta_c\). No source or window is changed.

## Average under a binary rotation

First quotient only by the two transformations \(\theta_U\mapsto\theta_U\) and \(\theta_U\mapsto\theta_U+\pi\). Choose a representative of each two-element orbit, for example by requiring one fixed inside anchor angle to lie in \(\{0,\pi/2\}\). Let \(\widehat{\mathcal O}\) be that record, and define

\[
X(\widehat{\mathcal O})=\sum_{xy\in B}J_{xy}\cos(\omega_x-\theta_y),
\qquad H_R(\widehat{\mathcal O})=F_R(\text{representative}),
\qquad |H_R|\le\mathcal A_R.
\tag{B1}
\]

The cut energy changes sign under the half-turn. The source observable also changes sign, because exactly its first linear smear is inside \(U\). The two conditional weights are \(e^{\pm2\lambda X}\), so their exact mean and orbit weight are

\[
\widehat F_\lambda=H_R\tanh(2\lambda X),\qquad
\widehat d_\lambda=\cosh(2\lambda X),\qquad
\widehat\ell_\lambda=\partial_\lambda\log\widehat d_\lambda
=2X\tanh(2\lambda X).
\tag{B2}
\]

Writing \(\widehat\pi_\lambda\) for the binary-record law and \(\mathcal Z_{\mathrm{clk},\lambda}\) for the clock normalizer, one has

\[
r_\lambda:=\frac{\mathcal Z_{\mathrm{clk},\lambda}}
{\mathcal Z_{\mathrm{clk},0}}
=\mathbb E_{\widehat\pi_0}\cosh(2\lambda X),\qquad
\frac{d\widehat\pi_\lambda}{d\widehat\pi_0}
=\frac{\cosh(2\lambda X)}{r_\lambda}.
\tag{B3}
\]

Consequently the **actual averaged** absolute conditional derivative at the endpoint is

\[
\mathbb E_{\widehat\pi_1}|\widehat F'_1|
=\frac{2\mathbb E_{\widehat\pi_0}
[|XH_R|\operatorname{sech}(2X)]}{r_1}
\le\frac{\mathcal A_R}{r_1}.
\tag{B4}
\]

The inequality uses \(2|x|\operatorname{sech}(2x)\le1\); it does not replace the record law by a uniform phase law. It also does not require independence between \(H_R\) and \(X\).

There is a uniform lower bound on \(r_1\). In the ordinary Ising model with the cut scaled by \(s\), GKS comparison gives \(G_{J(s)}(e)\ge\tanh(sJ_e)\) for every cut edge. Integrating its normalizer derivative, and then using that the clock normalizer is its square, yields

\[
\log r_1
=2\int_0^1\sum_{e\in B}J_eG_{J(s)}(e)\,ds
\ge2\sum_{e\in B}\log\cosh J_e.
\]

Thus the finite estimate is

\[
\boxed{\mathbb E_{\widehat\pi_1}|\widehat F'_1|
\le\mathcal A_R\prod_{e\in B}\operatorname{sech}^2J_e.}
\tag{B5}
\]

This bound is on the genuine averaged conditional response, not on a minimum-degree interpolation certificate. When \(\widehat F_1>0\), its derivative has the same positive sign; choosing this binary quotient avoids the particular four-phase sign reversal proved below. Its total averaged contribution is nevertheless small by (B5).

## Normalization in the original collar

The retained pointwise source-star bound and the critical lower propagator bound give, for the original four distinct source sites in their fixed bounded physical supports,

\[
-U_{4,c}(x_1,x_2,x_3,x_4)
\ge2G_c(x_1,x_3)G_c(x_2,x_3)G_c(x_3,x_4)
\ge cR^{-6}.
\]

These inputs are recorded in [collective-response-transfer.md](../work/collective-response-transfer.md) and [the original thermal theorem](../work/fourth-monotone-response.md#four-source-normalization). Summing all four coordinates with their unchanged nonnegative weights proves

\[
D_R(1)\ge cR^{-6}\mathcal A_R,
\qquad \frac{\mathcal A_R}{D_R(1)}\le CR^6.
\tag{B6}
\]

This comparison is taken in the prescribed infinite-volume critical state after fixed-scale exhaustion, not asserted uniformly near arbitrary finite free boundaries.

For the binary orbit, differentiation retains the exact covariance term:

\[
\frac12D'_R(1)
=\mathbb E_{\widehat\pi_1}\widehat F'_1
+\operatorname{Cov}_{\widehat\pi_1}
(\widehat F_1,\widehat\ell_1).
\tag{B7}
\]

Put \(\varkappa_c=a_c/\beta_c\), with \(a_c=t_c/(1-t_c^2)\), and let \(\delta_R(0;B)\) denote the original tangent-response contribution from this cut. Define

\[
\mathcal T_{R,B}
=\frac{2\varkappa_c}{D_R(1)}
\operatorname{Cov}_{\widehat\pi_1}(\widehat F_1,\widehat\ell_1).
\]

Since \(\delta_R(0;B)=\varkappa_c D'_R(1)/D_R(1)\), equations (B5)–(B7) prove the normalized near-identity

\[
\boxed{
|\delta_R(0;B)-\mathcal T_{R,B}|
\le\frac{2\varkappa_c\mathcal A_R}{D_R(1)}
\operatorname{sech}^{2m}\beta_c
\le CR^6 e^{-cR^2}.}
\tag{B8}
\]

Here \(m=|B|\ge b_0R^2\), and \(c>0\) can be chosen using \(2b_0\log\cosh\beta_c\). The normalization \(b_R\) cancels. Global clock positivity gives \(\delta_R(0;B)\ge0\), so also \(\mathcal T_{R,B}\ge-CR^6e^{-cR^2}\). No strictly positive lower bound for \(\mathcal T_{R,B}\) is established.

All finite formulas pass at fixed \(R\). The cut is finite, and (B3) is a bounded local-tilt ratio. The binary record variables relevant to (B2), its derivative, and the source are bounded functions of finitely many spins. Free exhaustion therefore passes (B4), (B5), and (B7); positivity and (B6) then justify division by the limiting original deficit. This uses no global residual-current law and no \(R\)-dependent interchange with volume.

For all \(M\asymp R\) original disjoint collar cuts \(B_i\), put \(C_R=\bigcup_iB_i\). Applying (B8) separately and summing gives

\[
\left|\delta_R(0;C_R)-\sum_i\mathcal T_{R,B_i}\right|
\le CR^7e^{-cR^2},\qquad
\delta_R(0;W_R)\ge\delta_R(0;C_R).
\tag{B9}
\]

Each covariance uses its own binary-record quotient of the same actual critical reference law; no independence between cuts is assumed. The full window can contain additional response edges, so its response is not identified with the cut sum.

## Exact four-rotation kernel

Fix an anchor \(v_0\in U\). The orbit record \(\mathcal O\) retains every outside angle and every relative inside angle
\(\omega_x=\theta_x-\theta_{v_0}\pmod{2\pi}\), \(x\in U\).
Its representative has \(\omega_{v_0}=0\). The remaining variable is the common inside phase
\(\alpha=\theta_{v_0}\in\{0,\pi/2,\pi,3\pi/2\}\).
All noncut interactions are independent of \(\alpha\).

Orient each cut edge from its inside endpoint to its outside endpoint, and define the record-measurable quantities

\[
A=\sum_{xy\in B}J_{xy}\cos(\omega_x-\theta_y),\qquad
B_*=\sum_{xy\in B}J_{xy}\sin(\omega_x-\theta_y),\qquad
C=Z_1(\omega)\prod_{i=2}^4Z_i(\theta).
\tag{3}
\]

The symbol \(B_*\) is a real interface component, distinct from the edge set \(B\). The four conditional phase weights are exactly

\[
\mathbf P_\lambda(\alpha=k\pi/2\mid\mathcal O)
\propto
\exp\{2\lambda[A\cos(k\pi/2)-B_*\sin(k\pi/2)]\}.
\tag{4}
\]

The product in (1) picks up precisely \(e^{i\alpha}\), because the entire first profile and no other profile lies inside \(U\). Summing (4) gives the conditional original source observable

\[
\boxed{
F_\lambda(\mathcal O):=\mathbb E_\lambda[F_R\mid\mathcal O]
=\operatorname{Re}\left\{
C\frac{\sinh(2\lambda A)-i\sinh(2\lambda B_*)}
{\cosh(2\lambda A)+\cosh(2\lambda B_*)}
\right\}.}
\tag{5}
\]

No character absolute value or source retuning has been introduced. In particular \(C\) need not lie in a positive real cone. Writing \(C=a+ib\), the same formula is

\[
F_\lambda
=\frac12\left[(a+b)\tanh\bigl(\lambda(A+B_*)\bigr)
+(a-b)\tanh\bigl(\lambda(A-B_*)\bigr)\right].
\tag{6}
\]

This diagonalizes the orbit into two binary response modes, but their source coefficients can have opposite signs. Differentiation simply replaces each \(\tanh(\lambda x)\) in (6) by \(x\operatorname{sech}^2(\lambda x)\); no sign follows for their sum.

## Positive conditional mode with negative derivative

Choose one outside boundary vertex \(y\notin U\) that has \(d\) cut neighbors. Then \(1\le d\le6\). In a representative configuration, prescribe all inside angles to be zero, all outside cut-boundary angles except \(\theta_y\) to be zero, and set \(\theta_y=-\pi/2\). Because the cut is source-excluding, these prescriptions do not constrain a source spin.

Prescribe every angle on the original second profile's support to be \(\pi/2\), and every angle on the third and fourth profiles' supports to be zero. The first profile is already inside and has representative angle zero. All these requirements are compatible, since the four supports are disjoint and separated from the cut. They fix spins on finite sets at each fixed \(R\), without changing any weight or profile. Put

\[
\mathcal A_i=\sum_xw_{i,R}(x)>0,\qquad
\mathcal A=\prod_{i=1}^4\mathcal A_i=\mathcal A_R>0.
\]

On the corresponding orbit record,

\[
A=(m-d)\beta_c,\qquad B_*=d\beta_c>0,\qquad C=i\mathcal A.
\tag{7}
\]

Equation (5) becomes

\[
F_\lambda
=\mathcal A\,
\frac{\sinh(2\lambda B_*)}
{\cosh(2\lambda A)+\cosh(2\lambda B_*)}>0
\qquad(\lambda>0).
\tag{8}
\]

Its logarithmic derivative at one is

\[
\frac{F'_1}{F_1}
=2B_*\coth(2B_*)
-\frac{2A\sinh(2A)+2B_*\sinh(2B_*)}
{\cosh(2A)+\cosh(2B_*)}.
\tag{9}
\]

If \(A\ge B_*>0\), the fraction subtracted in (9) is at least \(A\tanh(2A)\). Therefore the explicit sufficient condition

\[
A\tanh(2A)>2B_*\coth(2B_*)
\tag{10}
\]

implies \(F'_1<0\). It holds for every sufficiently large original collar scale: \(m\ge b_0R^2\), while \(d\le6\) and \(\beta_c>0\) are fixed. One entirely explicit sufficient threshold is \(A\ge6\). The retained bound \(\beta_c\le95/288\) gives \(B_*<2\), and
\(2B_*\coth(2B_*)\le4\coth4<5<6\tanh12\le A\tanh(2A)\).

Thus

\[
\boxed{F_1(\mathcal O)>0\quad\text{and}\quad F'_1(\mathcal O)<0}
\tag{11}
\]

on these records. In the binary form (6), the two coefficients are \(+\mathcal A\) and \(-\mathcal A\). Stronger cut alignment can suppress their positive difference. This is not a negative conditional mean masquerading as a sign obstruction: the conditional smeared mode in (11) is strictly positive.

## Positive probability in the actual critical state

Let \(E\) be the finite cylinder specifying the angles above, including zero at every vertex in \(U\). Let \(\widehat E\) be the union of its four global rotations inside \(U\). It is an orbit-measurable finite cylinder, and every record in it has exactly the values (7).

The positive-reference clock law has one-site conditional probability at least
\(p_*:=\tfrac14e^{-24\beta_c}>0\)
for each prescribed angle: the incident clock Hamiltonian ranges over an interval of length at most \(24\beta_c\). Successive conditioning on any finite set \(T\) of specified sites consequently gives

\[
\mathbf P_{\mathrm{crit},\mathrm{clk}}(\widehat E)
\ge\mathbf P_{\mathrm{crit},\mathrm{clk}}(E)
\ge p_*^{|T|}>0.
\tag{12}
\]

This uses the actual critical reference law, equivalently the actual pair of critical Ising copies, rather than the charged stopping-record law. It is not conditioning on a probability-zero entire infinite configuration. The fixed physical geometry gives \(|T|\le CR^3\), so (12) is at least \(e^{-C'R^3}\). This lower bound still vanishes; no typicality or uniform positive source-scale probability is asserted.

For the infinite-volume kernel, \(U\), its boundary and all source supports are finite at fixed \(R\). The DLR conditional law on \(U\), further disintegrated over its relative angles, gives exactly (4). Equivalently, finite free boxes containing these sets give (4)–(5) before exhaustion. The cut scaling is a bounded positive local tilt of the critical state, so the same formulas and their derivatives hold at \(\lambda=1\) in the actual critical law. This proves (11) on the positive-probability event (12), with the original smooth sources retained.

## The term retained by orbit averaging

Define the positive orbit weight

\[
d_\lambda(\mathcal O)
=\frac14\sum_{k=0}^3
e^{2\lambda[A\cos(k\pi/2)-B_*\sin(k\pi/2)]}
=\frac{\cosh(2\lambda A)+\cosh(2\lambda B_*)}{2}.
\tag{13}
\]

If \(\pi_\lambda\) is the law of the orbit record, then
\(d\pi_\lambda/d\pi_0=d_\lambda/(\mathbb E_{\pi_0}d_\lambda)\).
The orbit score before centering is

\[
\ell_\lambda(\mathcal O)=\partial_\lambda\log d_\lambda
=\frac{2A\sinh(2\lambda A)+2B_*\sinh(2\lambda B_*)}
{\cosh(2\lambda A)+\cosh(2\lambda B_*)}.
\tag{14}
\]

Differentiating the original source mean gives the exact cancellation formula

\[
\boxed{
\frac12D'_R(\lambda)
=\mathbb E_{\pi_\lambda}F'_\lambda
+\operatorname{Cov}_{\pi_\lambda}(F_\lambda,\ell_\lambda).
}
\tag{15}
\]

At a positive deficit, its logarithmic version divides the right side by \(\mathbb E_{\pi_\lambda}F_\lambda\). In particular \(D'_R(1)/D_R(1)\) is the physical dilation response on this fixed cut; multiplying by \(a_c/\beta_c\), with \(a_c=t_c/(1-t_c^2)\), gives its tangent-response contribution in \(W_R\).

All quantities in (13)–(15) are bounded at fixed \(R\): \(|A|,|B_*|\le\sum_{e\in B}J_e\), and the source observable is bounded by \(\mathcal A\). Thus the local-tilt representation passes the identity and derivative through fixed-scale free exhaustion. No uncontrolled infinite-volume normalizer or interchange with \(R\to\infty\) occurs.

Global clock positivity still gives the nonnegative full cut derivative. Equation (11) shows why it cannot be inferred by applying a nonnegative-response rule separately to the conditional modes. No sign for the between-orbit covariance in (15), or for the averaged first term separately, is claimed. Reweighting by \(F_\lambda\) also does not define a positive orbit law in general, since other orbit records can have negative conditional source mean.

## Scope and review

The new averaged estimate (B8) identifies the between-binary-orbit covariance with the actual normalized cut response up to an exponentially small error. Equation (B9) preserves this control across the original collar cut family. The remaining covariance still needs a useful positive averaged lower bound. The four-phase obstruction (11) explains why a pointwise positive-response argument on that four-phase quotient cannot supply it.

Neither result upper-bounds the full cut response or rules out another representation that preserves positivity. The existing positive cut floor and joint-interpolation budget remain unchanged. No new high-coupling graph, independent-branch assumption, script, scan, source retuning, navigation edit, or commit is used.

The binary averaged bound, original-profile normalization, exact four-phase kernel, strict sign condition, finite-energy cylinder, and retained covariance terms passed the [complete independent actual-manuscript review](charged-cut-parity-review.md). The coordinating investigator separately read and reconstructed the complete source.
