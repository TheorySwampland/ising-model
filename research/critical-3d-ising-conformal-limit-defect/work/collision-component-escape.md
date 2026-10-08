# A quantitative escape bound for the collision component

Research date: 2026-10-08. For four unchanged nonnegative smooth separated probes, the actual critical collision component has an escape bound \(CR^4/L\) from a cube of radius \(L\ge CR\). A sharper form is \(C/(Lm_R^2)\), where \(m_R\) is the smallest critical covariance over the source diameter. This gives polynomial-radius tightness, a canonical critical law on finite component sets, and a controlled truncation of the separating-slab experiment. It does not give tightness on the original radius \(R\).

## A source-component union bound

First work on a finite free zero-field ferromagnetic graph \(G\), with four fixed nonnegative weights. Use the notation of [current-separator-clearing.md](current-separator-clearing.md):

\[
C_{ij}=\langle M_iM_j\rangle_G,\qquad
Q_G=-\kappa_G(M_1,M_2,M_3,M_4),
\]

and, when \(Q_G>0\), let \(\nu_G\) be the law of the joined four-source component vertex set \(K\). Fix any mark set \(B\). In two sourceless currents, let \(S(B)\) be the union of all components meeting \(B\), including isolated marked vertices, and put \(D=G\setminus S(B)\). Define

\[
C_{ij}^D=\langle M_i^DM_j^D\rangle_D,
\qquad \Delta_B C_{ij}=C_{ij}-C_{ij}^D\ge0,
\qquad H_{ij}(B)=\mathbb E^{00}\Delta_B C_{ij}.
\tag{1}
\]

All source coefficients on \(D\) are their original values, zeroed at deleted vertices. The one-pair clearing identity identifies \(H_{ij}(B)\) with the unnormalized pair-plus-vacuum source-component hitting mass, summed over the independent source coordinates \(i,j\).

There is the following upper bound, valid for each pairing \(ij\mid k\ell\):

\[
\boxed{
Q_G\nu_G(K\cap B\ne\varnothing)
\le 2\left[C_{ij}H_{k\ell}(B)+C_{k\ell}H_{ij}(B)
-\mathbb E^{00}(\Delta_B C_{ij}\Delta_B C_{k\ell})\right].
}
\tag{2}
\]

In particular, the last, nonnegative term may be discarded for an upper bound.

Here is a complete-component proof. A source component means a component containing any of the four physical marked coordinates, including occurrences that cancel in a parity source set. At a fixed source tuple \(a,b,c,d\), assume its pair correlations are positive and put

\[
r_{ab}=\frac{G_D(a,b)}{G_G(a,b)},\qquad
r_{cd}=\frac{G_D(c,d)}{G_G(c,d)},
\tag{3}
\]

with the numerator zero if an endpoint is deleted. GKS gives \(0\le r_{ab},r_{cd}\le1\). Under currents with sources \(ab,cd\), avoidance of \(B\) by **every source component** means that each complete marked component record is sourcefree in both current colors. Relative to its probability under two sourceless currents, summing the remaining currents multiplies that record by \(r_{ab}r_{cd}\). Conversely, every such sourcefree record with its sources in the remainder contributes. Therefore

\[
\mathbf P_G^{ab,cd}(B\text{ meets a source component})
=1-\mathbb E_G^{00}[r_{ab}r_{cd}]
\le (1-\mathbb E^{00}r_{ab})+(1-\mathbb E^{00}r_{cd}).
\tag{4}
\]

The same factorization for \(ab,\varnothing\) identifies the first summand with its pair-plus-vacuum hitting probability. Zero pair correlations have zero unnormalized contribution, so no undefined source law is required.

Multiply the exact equality in (4) by \(G_G(a,b)G_G(c,d)\), then sum all four coordinates with their original independent weights. The resulting union-hitting mass is exactly

\[
C_{12}C_{34}-\mathbb E^{00}[C_{12}^DC_{34}^D]
=C_{12}H_{34}+C_{34}H_{12}
-\mathbb E^{00}[\Delta_B C_{12}\Delta_B C_{34}].
\tag{5}
\]

Joining of all four sources and subsequent contact with \(B\) is a subevent of this union event. Switching gives its unnormalized mass \(Q_G\nu_G(K\cap B\ne\varnothing)/2\), proving (2). This argument neither assumes positive association of current events nor uses coupling monotonicity of a fourth cumulant.

## The reflected screen used here

The read-only peer result [white-source-occupation.md, (7)–(10)](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen) proves the following finite-free-graph estimate. For a positive integer \(L\), let \(B_L\) be the external vertex boundary of

\[
\Lambda_L=\{x\in\mathbb Z^3:|x|_\infty<L\},
\]

and let \(a,b\in\Lambda_L\). In any finite free outer box containing \(\Lambda_L\cup B_L\), the pair-plus-vacuum hitting mass satisfies

\[
G_G(a,b)\mathbf P_G^{ab,\varnothing}(C_{ab}\cap B_L\ne\varnothing)
\le2\sum_{j=1}^{6}G_{\mathrm{crit}}(a-\theta_jb).
\tag{6}
\]

Here \(\theta_j\) are the reflections in the six planes \(x_i=\pm L\), and the covariance on the right belongs to the prescribed infinite critical free state. The result concerns one pair plus one vacuum current; (2), rather than an unproved direct extension of (6), supplies the four-source interface.

For clarity, the screen has two ingredients. The [finite reflection proof](../../critical-3d-ising-conformal-limit/work/reflected-current-screen.md#finite-reflection) compares normalized partition ratios and applies Cauchy–Schwarz to intrinsic nonnegative pair-component activities, giving \(H_{ab}(B)\le2G(a,\theta b)\). For a free outer graph, the source-component avoidance mass is a sum of fixed interior activities times \((Z_{G\setminus C}/Z_G)^2\). Increasing exterior couplings decreases every such partition ratio by GKS, while it increases \(G_G(a,b)\); hence the hitting mass increases. Embedding in a common even torus, applying all six reflected screens there, and using critical uniqueness proves (6). The companion fixed planes are retained before taking the torus limit. No infinite-current event limit is used in this proof.

## Critical escape estimate

Fix nonzero \(f_i\in C_c^\infty(\mathbb R^3)\), \(f_i\ge0\), with pairwise disjoint supports, and retain exactly

\[
w_{i,R}(x)=b_Rf_i(x/R),\qquad b_R>0,
\qquad W_{i,R}=\sum_xw_{i,R}(x).
\tag{7}
\]

Take \(R\) sufficiently large that all four lattice weights are nonzero. Choose a fixed \(C_0\ge1\) containing every physical support in \(\{|x|_\infty<C_0\}\). Write

\[
m_R=\min_{|v|_\infty\le 2C_0R}G_{\mathrm{crit}}(v)>0,
\qquad Q_R=-\kappa_{\mathrm{crit}}(M_{1,R},M_{2,R},M_{3,R},M_{4,R})>0.
\tag{8}
\]

Integer cutoffs are understood. The [verified pointwise critical bound](collective-response-transfer.md#critical-quantitative-consequence) gives \(m_R\ge cR^{-2}\). The infrared estimate gives \(G_{\mathrm{crit}}(v)\le K_{\mathrm{IR}}/(1+|v|_\infty)\).

For \(L\ge2C_0R+1\), each displacement in (6) has norm at least \(L\). Summing (6) over any two unchanged source weights gives, uniformly in the free outer box,

\[
H_{ij}^{G}(B_L)\le\frac{12K_{\mathrm{IR}}}{L}W_{i,R}W_{j,R}.
\tag{9}
\]

The source-star lower bound keeps one pair covariance unsimplified:

\[
\begin{aligned}
Q_R&\ge2m_R^2W_{3,R}W_{4,R}C_{12,\mathrm{crit}},\\
Q_R&\ge2m_R^2W_{1,R}W_{2,R}C_{34,\mathrm{crit}}.
\end{aligned}
\tag{10}
\]

For the first inequality, use the pointwise star centered at \(x_1\), retain \(G(x_1,x_2)\), and bound its other two factors by \(m_R\) before independently summing all four coordinates. The second uses the star centered at \(x_3\). Thus the estimate makes no endpoint identification or change of profile.

Fix \(R,L\) first, apply (2) and (9) in free boxes \(\Lambda_N\), and let \(N\to\infty\). The local spin quantities \(Q_{\Lambda_N},C_{ij,\Lambda_N}\) converge. Apply (10) only after this limit: the infinite-volume lower \(m_R\) is not a uniform lower bound in arbitrary finite boxes. The two retained pair covariances cancel separately, proving

\[
\boxed{
\limsup_{N\to\infty}
\nu_{R,\Lambda_N}(K\not\subseteq\Lambda_L)
\le\min\left\{1,\frac{24K_{\mathrm{IR}}}{Lm_R^2}\right\}
\le\min\left\{1,\frac{CR^4}{L}\right\}.
}
\tag{11}
\]

Connectedness and the presence of source vertices in \(\Lambda_{C_0R}\) identify exit with contact with \(B_L\). Consequently \(L_R=R^{4+\varepsilon}\) gives an escape probability \(O(R^{-\varepsilon})\). The estimate remains nontrivial without any assumed fourth-cumulant scaling amplitude.

## A critical component-set law

The tail bound also removes the need to leave this particular nonlocal law as a limsup. Fix \(R\). For a finite connected vertex set \(K\), let \(a_{\mathbf w}(K)\) be the intrinsic four-source activity in [current-separator-clearing.md, (2)](current-separator-clearing.md#collision-component-measure), and let

\[
\mathcal E(K)=\{e:e\cap K\ne\varnothing\},\qquad
r_{\mathrm{crit}}(K)=
\left\langle\exp\left[-\beta_c\sum_{e\in\mathcal E(K)}\sigma_e\right]\right\rangle_{\mathrm{crit}}.
\tag{12}
\]

For a large enough outer box, the finite expectation in (12) equals \(Z_{\Lambda_N\setminus K}/Z_{\Lambda_N}\). Indeed, the exponential removes precisely the interactions incident to \(K\), leaving its spins isolated. Under the normalized convention \(Z_D=2^{-|D|}Z_D^{\mathrm{spin}}\), isolated spins contribute one. The observable in (12) depends on finitely many spins, so this ratio converges.

It follows that every fixed component-set atom has the limit

\[
\nu_{R,\Lambda_N}(K)\longrightarrow
\frac{a_{\mathbf w}(K)r_{\mathrm{crit}}(K)^2}{Q_R}.
\tag{13}
\]

For any fixed \(L\), only finitely many vertex sets are contained in \(\Lambda_L\). Equation (11) makes the masses outside these finite families tend uniformly to zero as \(L\to\infty\). Hence the limiting atoms in (13) sum to one, defining a probability \(\nu_{R,\mathrm{crit}}\) on finite connected vertex sets, and

\[
\boxed{
\nu_{R,\Lambda_N}\longrightarrow\nu_{R,\mathrm{crit}}
\quad\text{in total variation}.
}
\tag{14}
\]

This is a law of component **sets** obtained from complete-component activities. It makes no assertion about convergence of the internal two-current color records. Its endpoint-summed weights still contain the original four independent source sums.

In particular, for each fixed finite hub weight \(\rho\), the bounded occupation \(N_\rho(K)\) now has convergent expectations. The previously established bounds [current-separator-clearing.md, (14)](current-separator-clearing.md#critical-exhaustion-and-scope) therefore hold with the actual middle quantity \(\mathbb E_{\nu_{R,\mathrm{crit}}}N_\rho\), in place of a liminf and limsup. This limiting-law conclusion does not improve their growing-window spatial estimate.

The critical law inherits (11). For its radius \(\mathcal R(K)=\max_{z\in K}|z|_\infty\) and every fixed \(0<p<1\), integration of that tail gives

\[
\boxed{
\mathbb E_{\nu_{R,\mathrm{crit}}}\mathcal R(K)^p
\le C_p(C_0R+m_R^{-2})^p
\le C_p'R^{4p}.
}
\tag{15}
\]

The same bound, with a changed constant, holds for the limsup of the finite-box expectations. To justify this unbounded-observable statement directly, for fixed \(R\) choose \(N_0\) with \(Q_{\Lambda_N}\ge Q_R/2\) for \(N\ge N_0\). GKS bounds every \(C_{ij,\Lambda_N}\) by its critical value. Equations (2), (9), and (10) then give the bound (11) uniformly in these \(N\), with \(48K_{\mathrm{IR}}\) in place of \(24K_{\mathrm{IR}}\), for every \(L\ge2C_0R+1\). If \(L\ge N\), the exit probability is zero. Its \(L^{p-1}\)-weighted integral is finite exactly for the stated range \(p<1\).

## A compact slab experiment

Assume in addition the same source-separation geometry as in [the slab clearing theorem](current-separator-clearing.md#quantitative-separator-contraction). All four source supports avoid the \(\ell\)-level slab

\[
\Pi_{h,\ell}=\{z:h\le z_1<h+\ell\},
\]

and one fixed profile lies strictly on each side. Truncate it to the finite, source-excluding set \(\Omega_{R,L}=\Pi_{h,\ell}\cap\Lambda_L\). Give each vertex in this set an independent exponential mark clock of rate \(1/\ell\), and clear the marked vacuum components exactly as before. On \(K\subseteq\Lambda_L\), a connecting path crosses every slab level, so \(|K\cap\Omega_{R,L}|\ge\ell\). The exact clearing transform and (11) therefore give

\[
\boxed{
\limsup_{N\to\infty}
\frac{\mathbb E Q_{D_t^{\Lambda_N}}}{Q_R}
\le e^{-t}+\min\left\{1,\frac{24K_{\mathrm{IR}}}{Lm_R^2}\right\}
\le e^{-t}+\frac{CR^4}{L}.
}
\tag{16}
\]

Here \(R,L,t,\ell,h\) are fixed before outer exhaustion. Equivalently, the limiting normalized transform is \(\mathbb E_{\nu_{R,\mathrm{crit}}}\exp[-t|K\cap\Omega_{R,L}|/\ell]\), by (14). The right side may always be truncated at one.

Thus a finite transverse cutoff \(L_R=R^{4+\varepsilon}\) retains the full-slab contraction up to \(O(R^{-\varepsilon})\). Its rescaled transverse diameter grows with \(R\); this is not a result for a fixed compact macroscopic window. The source-excluding collar already gives deterministic linear contact in a fixed macroscopic region, while (11) supplies a distinct upper escape estimate. Neither conclusion gives superlinear occupation, a scale-\(R\) escape modulus, or a nonzero limiting fourth amplitude.

The subsequent [logarithmic refinement](critical-component-tightness.md) adopts the independently checked all-scale bound \(R^2m_R/\log R\to\infty\). It improves (11) to \(o(R^4/[L\log^2R])\) and proves \(\mathcal R(K)/(R^4/\log^2R)\to0\) in every fractional moment below one. Thus the explicit cutoff \(R^4/\log^2R\) already has vanishing escape. The separate [thermal-contact argument](../msg/fourth-monotone-contact.md) uses this actual critical component law to obtain a lower tail in a fixed compact source-excluding shell, at a rate chosen through homogeneous subcritical masses. Neither extension proves source-scale tightness.

## Dependency and verification

The source-star lower theorem and four-source clearing activity are already proved in this unit. The reflected one-pair screen is credited reuse from the two read-only peer files linked above, inspected at repository revision `3fe5fbdc85b1517cf2d226b3438141f6e4cc94df`: `white-source-occupation.md` SHA-256 `546cd4bf49da7ef11c1a1983fc5e9191043a5283b7a8ee98fb169ea1bf55282f`, and `reflected-current-screen.md` SHA-256 `89dcf6283611897d9788d750b5710130e7e4091899977825312f60a5c4e7bd34`. No other result about a white tangent is used. The source-component union identity (4), covariance cancellation in (10)–(11), and limiting component-set law are the additional arguments here. No numerical scan is used.
