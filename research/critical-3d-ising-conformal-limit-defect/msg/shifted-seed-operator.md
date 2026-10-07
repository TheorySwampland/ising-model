# Shifted-seed operator and conditional occupation

Research date: 2026-10-08. The stronger intermediate inequality in the [fixed-pivot theorem](../work/current-localization.md) has a positive-operator interpretation. Its unconditional critical consequence for a fixed radial smooth source is a lower bound on the conditional occupation of the joining component, of order at least the box susceptibility. This rules out a bubble-sized occupation upper bound for that actual source family. It supplies no new fourth-cumulant amplitude.

## Exact finite identity

Work on a finite zero-field ferromagnetic Ising graph. Write \(Q(x_1,x_2,x_3,x_4)=-U_4(x_1,x_2,x_3,x_4)\), with repeated labels retained as marked occurrences, and use the same notation for the multilinear smear. Let \(w_i\ge0\), \(M_i=\sum_xw_i(x)\sigma_x\), and

\[
F_i(z)=\langle M_i\sigma_z\rangle,
\qquad d=Q(w_1,w_2,w_3,w_4),
\qquad A_\rho w(z)=\rho(z)\sum_xG(z,x)w(x).
\tag{1}
\]

The source-mixture current law samples the ordered source tuple with weights proportional to \(\prod_iw_i(x_i)G_{x_1x_2}G_{x_3x_4}\), then samples the two currents with those pair sources. Let \(E_4\) mean that all four physical source locations join, and put

\[
N_\rho=\sum_z\rho(z)\mathbf1_{\{z\leftrightarrow x_1\}},
\qquad c_\rho(\mathbf w)=\mathbb E[N_\rho\mid E_4].
\]

Whenever the conditioning event has positive mass, the exact occupation identity and the stronger seed give

\[
\boxed{
d\,c_\rho(\mathbf w)
=2\sum_z\rho(z)\mathcal T_z(\mathbf w)
\ge Q(A_\rho w_1,w_2,w_3,w_4).
}
\tag{2}
\]

All four original coordinates are independently summed. The left side retains the original source weights and their original current law; the changed first weight occurs only on the right. The corresponding unnormalized inequality remains valid when a probability normalizer vanishes. There are four versions of (2), one for each distinguished leg.

For fixed three nonnegative source smears, set

\[
q(x)=Q(\sigma_x,M_2,M_3,M_4),
\qquad K_\rho q(x)=\sum_zG(x,z)\rho(z)q(z).
\]

Conditioning the original source-mixture law on \(E_4\), the first source has distribution \(\pi(z)=w_1(z)q(z)/d\). Its joining component contains \(z\) with probability \(\nu(z)=2\mathcal T_z/d\). Thus the pointwise version of (2) is

\[
\nu(z)\ge\frac{F_1(z)q(z)}d
=\frac{F_1(z)}{w_1(z)}\pi(z)
\quad\text{when }w_1(z)>0.
\tag{2a}
\]

The quotient formulation is used only on the positive support of \(w_1\); the first expression remains valid everywhere.

Applying the same identity with first source fixed at \(x\) yields

\[
\boxed{K_\rho q(x)\le c_\rho(x)q(x).}
\tag{3}
\]

Thus the operator inequality is homogeneous in the unknown fourth deficit. The function \(c_\rho(x)\) is the conditional occupation for that particular fixed first source; it is not a two-point susceptibility by definition.

## Spectral direction and budget

Let the source variable and hub variable both range over a finite set \(\Omega\), and suppose \(\rho>0\) there. The matrix \(K_\rho=G_\Omega\operatorname{diag}(\rho)\) is similar to

\[
S_\rho=\operatorname{diag}(\sqrt\rho)G_\Omega\operatorname{diag}(\sqrt\rho).
\tag{4}
\]

The latter is positive semidefinite because \(G\) is a covariance matrix; it is also entrywise nonnegative. Let \(\lambda_\rho\) be its largest eigenvalue, and let \(u\ge0\) be a nonzero left Perron vector of \(K_\rho\), equivalently \(A_\rho u=\lambda_\rho u\). Equation (3) implies

\[
\sum_{x\in\Omega}u(x)q(x)c_\rho(x)
\ge\lambda_\rho\sum_{x\in\Omega}u(x)q(x).
\tag{5}
\]

When the final denominator is positive, this is a fourth-deficit-weighted occupation lower bound. Taking \(w_1=u\) in (2) gives the equivalent statement \(c_\rho(u,w_2,w_3,w_4)\ge\lambda_\rho\). The actual function \(q\) need not itself be a Perron eigenvector; no pointwise conclusion \(c_\rho(x)\ge\lambda_\rho\) follows merely from (5).

More generally, if \(q>0\) and \(c_\rho(x)\le m(x)>0\) on \(\Omega\), then

\[
r\!\left(\operatorname{diag}(m)^{-1}K_\rho\right)\le1.
\tag{6}
\]

Indeed, conjugate this matrix by \(\operatorname{diag}(q)\); its row sums are at most one. A constant bound \(m\) therefore requires \(m\ge\lambda_\rho\). This is the direction of the maximum-principle obstruction. It tests a proposed occupation upper bound, rather than generating an absolute lower bound on \(q\).

The deterministic occupation cap is \(N_\rho\le W_\rho:=\sum_z\rho(z)\). It gives

\[
Q(\mathbf w)\ge W_\rho^{-1}Q(A_\rho w_1,w_2,w_3,w_4).
\tag{7}
\]

For a Perron first source, the exact factor in (7) is \(\lambda_\rho/W_\rho\le1\). Multiplying \(\rho\) by a scalar changes numerator and denominator by that same scalar. On a critical cubic box \(\Omega=Q_R\), take \(\rho=W_\rho/|Q_R|\). The row-sum upper bound and constant-vector Rayleigh lower bound give

\[
\lambda_{\max}(G_{Q_R})\asymp\chi_R,
\qquad
\boxed{\frac{\lambda_\rho}{W_\rho}\asymp\frac{\chi_R}{R^3}\le\frac CR.}
\tag{8}
\]

For the lower bound, \(|Q_R\cap(Q_R-v)|\ge(R+1)^3\) for \(v\in Q_R\), hence \(|Q_R|^{-1}\operatorname{Var}(\sum_{x\in Q_R}\sigma_x)\ge c\chi_R\). For the upper bound, each row sum is at most \(\chi_{2R}\le C\chi_R\). A proof of the fixed-ratio susceptibility comparison using only covariance positivity is recalled below. The infrared upper bound gives the last inequality in (8). Thus repeating this normalized operator on a Perron source produces a factor \((\lambda_\rho/W_\rho)^k\), not a growing factor. Concentrating \(\rho\) on a single site gives \(\lambda_\rho=W_\rho\); at that source/hub coincidence the occupation already equals \(W_\rho\) deterministically.

These spectral statements require a square source/hub domain. If the first source and the hubs are restricted to disjoint domains, the one-step map is rectangular. Enlarging the domain or composing maps changes the moved source and must retain each occupation divisor. The [source-transport note](shifted-source-transport.md) proves the sharper general budget: arbitrary positive transport hierarchies, starting from exact repeated-label, source-star, or hub-product seeds, collapse to the same arbitrary-hub envelope. Its standardized size is at most \(C\chi_R/R^3\le C/R\). A homogeneous inequality \(q\ge Pq\), together with a separate seed \(q\ge s\), does not imply the additive inequality \(q\ge s+Pq\); there is no geometric-series gain without a new additive identity.

## A fixed smooth source

The occupation growth can be proved without choosing a mesh-dependent eigenfunction. In the prescribed critical free state on \(\mathbb Z^3\), let

\[
w_1(x)=b_R\varphi(|x-x_R|/R),\qquad x_R=Rx_0,
\tag{9}
\]

where \(\varphi\) is fixed, nonzero, nonnegative, radial nonincreasing, smooth, and compactly supported; \(b_R>0\) is arbitrary, and \(x_0\) is a fixed physical center. Set \(\Omega_R=\operatorname{supp}w_1\). The other three tests remain the prescribed fixed nonnegative smooth tests, with supports disjoint from this first test and from each other. Thus all four physical tests are fixed throughout the scaling limit.

There is a constant depending only on \(\varphi\) such that, for all sufficiently large \(R\),

\[
\boxed{F_1(x)\ge c\chi_Rw_1(x)\quad\text{for every lattice site }x.}
\tag{10}
\]

To prove this, choose \(r_0>0\) with \(\varphi(2r_0)>0\), and a fixed sufficiently small \(\eta>0\). For \(|x-x_R|<r_0R\) and \(y\in Q_{\lfloor\eta R\rfloor}\), the condition \(\sqrt3\eta\le r_0\) gives

\[
\varphi(|x-y-x_R|/R)
\ge\varphi(2r_0)
\ge\frac{\varphi(2r_0)}{\varphi(0)}\varphi(|x-x_R|/R).
\]

For \(|x-x_R|\ge r_0R\), consider the 48 signed coordinate permutations \(g\). For each displacement \(y\), one such permutation aligns largest absolute coordinates with matching signs, so

\[
(x-x_R)\cdot gy\ge\frac13|x-x_R||y|.
\]

Choose \(\sqrt3\eta\le2r_0/3\). Then \(|y|\le2|x-x_R|/3\), hence \(|x-x_R-gy|\le|x-x_R|\), and radial monotonicity gives \(w_1(x-gy)\ge w_1(x)\). Critical cubic symmetry gives \(G(gy)=G(y)\), while the displacement cube is invariant under every \(g\). Averaging over the group therefore proves

\[
\begin{aligned}
F_1(x)
&\ge\sum_{y\in Q_{\lfloor\eta R\rfloor}}G(y)w_1(x-y)\\
&=\frac1{48}\sum_g\sum_{y\in Q_{\lfloor\eta R\rfloor}}G(y)w_1(x-gy)\\
&\ge\frac1{48}\chi_{\lfloor\eta R\rfloor}w_1(x)
\end{aligned}
\]

on the shell. Together with the central estimate, this proves (10) with \(\chi_{\lfloor\eta R\rfloor}\) in place of \(\chi_R\).

For completeness, the replacement of that susceptibility costs only a fixed constant. If \(S_r=\sum_{x\in Q_r}\sigma_x\), nonnegative correlations, translation invariance, and covariance Cauchy–Schwarz give

\[
(r+1)^3\sum_{v\in Q_r}G(t+v)
\le\operatorname{Cov}(S_r,S_r\circ T_t)
\le\operatorname{Var}(S_r)
\le|Q_r|\chi_{2r}.
\tag{11}
\]

Covering \(Q_R\) by a fixed number, depending only on \(\eta\), of translates of cubes of radius \(\lfloor\eta R/3\rfloor\) yields \(\chi_R\le C_\eta\chi_{\lfloor\eta R\rfloor}\). Rounding affects only the constant and the lower threshold on \(R\). This completes (10) without a two-sided power-law assumption or pointwise lower correlation estimate.

## Critical occupation consequence

Fix \(R\), all four source weights, and \(\Omega_R\) before exhausting the lattice by finite free boxes. Denote the finite-box conditional occupation by

\[
c_R^\Lambda=\mathbb E_{\mathbf w,\Lambda}[N_{\Omega_R}\mid E_4].
\]

Every finite critical coupling is positive along lattice paths. The arbitrary-hub lower bound ensures \(d^{\mathrm{crit}}>0\) for each fixed nonzero source family, and the conditioning event has positive mass in all sufficiently large boxes. Equation (2), convergence of the finitely many spin moments, positivity of \(Q\), and (10) give

\[
\begin{aligned}
\liminf_{\Lambda\uparrow\mathbb Z^3}c_R^\Lambda
&\ge\frac{Q(\mathbf1_{\Omega_R}F_1,w_2,w_3,w_4)}{Q(w_1,w_2,w_3,w_4)}\\
&\ge c\chi_R.
\end{aligned}
\tag{12}
\]

The amplitude cancels in this comparison; no nonvanishing normalized fourth cumulant is assumed. No convergence of a nonlocal current event is asserted. The [audited all-scale susceptibility theorem](susceptibility-growth-audit.md) gives

\[
cR^{4/3}\le\chi_R\le CR^2,
\qquad \chi_R/R^{4/3}\longrightarrow\infty.
\]

Consequently,

\[
\boxed{
\frac{\liminf_{\Lambda\uparrow\mathbb Z^3}c_R^\Lambda}{R^{4/3}}
\longrightarrow\infty.
}
\tag{13}
\]

This is an unconditional statement for the fixed radial smooth first source and the unchanged other three smooth sources. It is stronger than merely identifying an unknown conditional-occupation criterion.

Let \(B_{CR}=\sum_{x\in Q_{CR}}G(x)^2\). The infrared bound gives \(B_{CR}\le C'R\). Equations (12)–(13) therefore imply

\[
\frac{\liminf_\Lambda c_R^\Lambda}{B_{CR}}\longrightarrow\infty.
\tag{14}
\]

Thus an upper bound \(c_R^\Lambda\lesssim B_{CR}\), uniform in large volumes and scales, is impossible for this actual critical smooth-source occupation. The earlier [tree obstruction](hub-current-bound.md) is not needed for this conclusion. The claim is about this joining-component occupation; it does not rule out a different witness or a different normalization.

## Product certificate with the exact divisor

This consequence extends to every finite hub window \(\widetilde\Omega_R\supseteq\Omega_R\) with \(|\widetilde\Omega_R|\le CR^3\). Occupation increases under that inclusion, so (12) remains a lower bound for its conditional occupation. Put

\[
L_R=\sum_{z\in\widetilde\Omega_R}\prod_iF_i(z),
\qquad V_i=\langle M_i^2\rangle,
\qquad V_* =\sqrt{\prod_iV_i}.
\]

The actual critical positive-cube covariance estimate established in the [packet budget](packet-star-budget.md) gives \(\|F_i\|_\infty^2\le C_i(\chi_R/R^3)V_i\), after fixed-ratio susceptibility comparisons for the four fixed tests. Since \(|\widetilde\Omega_R|\le CR^3\),

\[
L_R\le C\frac{\chi_R^2}{R^3}V_*.
\tag{15}
\]

The finite-box conditional occupations \(\mathbb E_{\mathbf w,\Lambda}[N_{\widetilde\Omega_R}\mid E_4]\) lie in \([0,|\widetilde\Omega_R|]\), so every sequence has a convergent subsequence. Every such limit \(\bar c_R\) satisfies \(\bar c_R\ge c\chi_R\). The product-seed occupation certificate obtained along that subsequence is \(d\ge2L_R/\bar c_R\). Its value obeys

\[
\boxed{
\frac{2L_R}{\bar c_RV_*}
\le C\frac{\chi_R}{R^3}
\le\frac CR.
}
\tag{16}
\]

The same ceiling applies when the denominator is the liminf or limsup occupation. Thus even exact knowledge of this occupation divisor cannot make the product seed in any such window yield a nonzero standardized continuum deficit. This does not bound the actual fourth deficit or the sharper numerator \(Q(A_\rho w_1,w_2,w_3,w_4)\). A useful absolute conclusion from that stronger numerator still requires independent fourth-cumulant information; the operator comparison itself is homogeneous.

## Audit and scope

The operator direction, left-Perron projection, square-domain requirement, and the critical eigenvalue budget received an independent algebra audit. A separate [written-file review](shifted-seed-operator-review.md) passed the fixed-source radial proof, fixed-ratio susceptibility comparison, source-conditioning identity, free-box passage, actual-state bubble obstruction, and enlarged-window exact-divisor ceiling without correction. The result is summarized in [the canonical shifted-current note](../work/shifted-current-seed.md). No numerical test, coupling monotonicity of a fourth cumulant, double-current positive association, or nonlocal-event convergence is used. The distinct two-hub partition cancellation problem is outside this note.
