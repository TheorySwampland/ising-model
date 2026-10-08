# Four-source clearing on a separating slab

Research date: 2026-10-08. This note gives an exact clearing identity for the original mixed fourth deficit and a quantitative contraction when the marked slab separates the source supports. All four nonnegative source weights remain fixed and are summed independently. The conclusion controls a relative response of the deficit; it does not prove a lower bound on its amplitude.

## Collision component measure

Work first on a finite free zero-field Ising graph \(G\), with finite nonnegative couplings. Fix four nonnegative weights \(w_1,\ldots,w_4\). On an induced set \(D\), retain these coefficients without retuning and define

\[
M_i^D=\sum_{x\in D}w_i(x)\sigma_x,
\qquad Q_D=-\kappa_D(M_1^D,M_2^D,M_3^D,M_4^D)\ge0.
\tag{1}
\]

Let \(Z_D\) be the sourceless current partition function, with \(Z_\varnothing=1\). For nonempty \(K\subseteq G\), define the intrinsic connected activity

\[
a_{\mathbf w}(K)=2\sum_{x_1,\ldots,x_4\in K}
\left(\prod_{i=1}^4w_i(x_i)\right)
\sum_{\substack{\partial n_1=x_1\triangle\cdots\triangle x_4\\
\partial n_2=\varnothing\\
\operatorname{supp}(n_1+n_2)\text{ connected on }K}}
w(n_1)w(n_2).
\tag{2}
\]

Both currents in (2) use the induced graph on \(K\); connectedness includes every vertex of \(K\). Source labels are interpreted modulo two, while their physical marked locations remain in the connected component. Thus repeated source coordinates are included correctly.

The four-point switching identity and complete-component factorization give

\[
Q_D=\sum_{\varnothing\ne K\subseteq D}
a_{\mathbf w}(K)\frac{Z_{D\setminus K}^2}{Z_D^2}.
\tag{3}
\]

When \(Q_D>0\), normalizing the summands defines a probability law \(\nu_{\mathbf w,D}\) on component vertex sets. It is exactly the union component of the original two source currents, with endpoint weights proportional to \(\prod_iw_i(x_i)G_{x_1x_2}G_{x_3x_4}\), conditioned on the four sources joining. Switching preserves this component set. No equality of differently colored internal current records is asserted.

## Exact clearing identity

Fix a deterministic mark set \(B\subseteq G\). Sample two independent sourceless currents in the original graph. Let \(S(B)\) be the union of their components meeting \(B\), including isolated marked vertices, and put \(D(B)=G\setminus S(B)\). Then

\[
\boxed{
\mathbb E^{\varnothing,\varnothing}_G Q_{D(B)}
=Q_G\,\nu_{\mathbf w,G}(K\cap B=\varnothing).
}
\tag{4}
\]

The undivided identity remains valid when \(Q_G=0\).

To prove it, fix the complete internal record \(r\) of the marked vacuum components, with union \(S\) and weight \(b(r)\). Its probability is \(b(r)Z_{G\setminus S}^2/Z_G^2\); all crossing currents are zero. Multiplying by the connected-component summand of \(Q_{G\setminus S}\) leaves

\[
\frac{b(r)a_{\mathbf w}(K)Z_{G\setminus(S\cup K)}^2}{Z_G^2},
\qquad K\cap S=\varnothing.
\tag{5}
\]

The same weight is obtained by choosing the collision component \(K\) first and then clearing \(B\) by vacuum currents in its complement. Such a record exists only if \(K\cap B=\varnothing\). Summing proves (4). Every original source coefficient occurs in (2); the remainder does not acquire new source weights.

For a singleton, the [localized occupation mass](current-localization.md) therefore has the exact interpretation

\[
\boxed{Q_G-\mathbb E^{00}_G Q_{G\setminus C_z}=2\mathcal T_z^G.}
\tag{6}
\]

The corresponding two-hub identity is

\[
\boxed{
\mathcal T_{zw}^G
=\mathcal T_w^G-
\mathbb E^{00}_G\mathcal T_w^{G\setminus C_z},
}
\tag{7}
\]

where the mass on the right is zero if \(w\) is deleted. Indeed, the second term counts exactly those original collision components containing \(w\) but avoiding \(z\). This is an identity under the original four-source weights, not a two-hit identity with an arbitrary additional event inserted.

## Local covariance loss and occupation

For one vacuum-root deletion at \(z\), write \(D=G\setminus C_z\) and

\[
C_{ij}=\langle M_iM_j\rangle_G,\qquad
\Delta_z C_{ij}=C_{ij}-\langle M_i^DM_j^D\rangle_D\ge0,
\]
\[
F_i(z)=\langle M_i\sigma_z\rangle_G,\qquad
q_i(z)=-\kappa_G((M_j)_{j\ne i},\sigma_z)\ge0.
\]

The source coefficients on \(D\) are still the original coefficients, zeroed at removed vertices. There is an exact positive-loss identity:

\[
\boxed{
2\mathcal T_z
=\sum_{i=1}^4F_i(z)q_i(z)
-2\sum_{ij\mid k\ell}
\mathbb E^{00}_G[\Delta_z C_{ij}\Delta_z C_{k\ell}].
}
\tag{7a}
\]

The last sum is over the three unordered pairings. Its terms are nonnegative by GKS, not by a current positive-association assumption.

Here is a derivation retaining all repeated source coordinates. The one-pair clearing identity gives \(\mathbb E\Delta_z C_{ij}=F_i(z)F_j(z)\). Put

\[
A_z=\sum_{ij\mid k\ell}
[C_{ij}F_k(z)F_\ell(z)+C_{k\ell}F_i(z)F_j(z)],
\qquad
\mathcal M_{\widehat i,z}=\left\langle\sigma_z\prod_{j\ne i}M_j\right\rangle_G.
\]

Under the unnormalized total-current law with four source occurrences, the component of \(z\) contains zero, two, or four of those occurrences. The sum of its four source-connection indicators counts those occurrences, even when their physical locations coincide. Switching each indicator consequently gives the raw fourth-moment loss

\[
\langle M_1M_2M_3M_4\rangle_G
-\mathbb E\langle M_1^DM_2^DM_3^DM_4^D\rangle_D
=\frac12\sum_iF_i(z)\mathcal M_{\widehat i,z}-\mathcal T_z.
\]

Expanding \(Q_G-\mathbb E Q_D=2\mathcal T_z\) by (6) now yields

\[
\mathcal T_z=A_z-\frac12\sum_iF_i(z)\mathcal M_{\widehat i,z}
-\sum_{ij\mid k\ell}\mathbb E[\Delta_z C_{ij}\Delta_z C_{k\ell}].
\]

The moment-cumulant identity gives \(\sum_iF_i\mathcal M_{\widehat i,z}=2A_z-\sum_iF_iq_i\). Substitution proves (7a). The argument keeps a physical marked occurrence even when its source parity cancels; it also covers a source coordinate equal to the deletion root.

Combining (7a) with the stronger [localized lower bound](current-localization.md) gives

\[
\boxed{
\max_i F_i(z)q_i(z)
\le2\mathcal T_z
\le\sum_i F_i(z)q_i(z).
}
\tag{7b}
\]

For any fixed nonnegative finite hub weight \(\rho\), including a compact window disjoint from every source support, set

\[
A_\rho=\sum_z\rho(z)\max_iF_i(z)q_i(z),\qquad
B_\rho=\sum_z\rho(z)\sum_iF_i(z)q_i(z),\qquad
N_\rho(K)=\sum_z\rho(z)\mathbf1_{\{z\in K\}}.
\]

Then the actual collision-conditioned occupation is characterized within a factor four by local spin moments:

\[
\boxed{
A_\rho\le Q_G\mathbb E_{\nu_{\mathbf w,G}}N_\rho
\le B_\rho\le4A_\rho.
}
\tag{7c}
\]

This supplies the upper counterpart of the shifted-source lower bound. It does not estimate \(A_\rho/Q_G\) uniformly over growing source-excluding windows; that relative spatial profile remains to be controlled.

## Independent marks and contact transform

Let \(\Pi\) be any finite set disjoint from all four source supports, and give \(z\in\Pi\) an independent exponential mark clock with rate \(\lambda_z\ge0\). At time \(t\), clear the vacuum components meeting the marked sites. Marks and currents are independent. Write \(D_t\) for the remainder and

\[
L_\lambda(K)=\sum_{z\in K\cap\Pi}\lambda_z.
\]

Averaging (4) over the clocks gives the exact transform

\[
\boxed{
q_G(t):=\mathbb E Q_{D_t}
=Q_G\,\mathbb E_{\nu_{\mathbf w,G}}e^{-tL_\lambda(K)}.
}
\tag{8}
\]

Equivalently, one may reveal marked components successively in the actual induced remainder, skipping a clock whose vertex was already removed. Complete-component factorization gives the same law. This does not replace that remainder by the original graph after each query.

In finite volume the normalized curve is completely monotone:

\[
(-1)^m q_G^{(m)}(t)
=Q_G\,\mathbb E_{\nu_{\mathbf w,G}}
\left[L_\lambda(K)^m e^{-tL_\lambda(K)}\right]\ge0.
\tag{9}
\]

For example,

\[
-q_G'(0)=2\sum_z\lambda_z\mathcal T_z^G,
\qquad
q_G''(0)=2\sum_{z,w}\lambda_z\lambda_w\mathcal T_{zw}^G.
\tag{10}
\]

These assertions concern the averaged vacuum-clearing process. No pathwise monotonicity of a mixed fourth deficit under arbitrary graph deletion, or general positive association of current events, is needed.

## Quantitative separator contraction

Now use a nearest-neighbor finite box in \(\mathbb Z^3\). Let

\[
\Pi_{h,\ell}=\{x\in G:h\le x_1<h+\ell\},
\qquad \ell\ge1,
\tag{11}
\]

include the **entire transverse section of that box** at each of its \(\ell\) levels. Suppose every source support avoids this slab, with one fixed source profile supported in \(x_1<h\) and another fixed profile supported in \(x_1\ge h+\ell\). The other two profiles also avoid the slab. Every component contributing to \(Q_G\) joins opposite sides and therefore contains at least one vertex on each slab level. Consequently

\[
|K\cap\Pi_{h,\ell}|\ge\ell
\quad\nu_{\mathbf w,G}\text{-almost surely}.
\]

For uniform mark rate \(\lambda\) on the slab, (8) proves the actual relative estimate

\[
\boxed{\mathbb E Q_{D_t}\le e^{-t\lambda\ell}Q_G.}
\tag{12}
\]

In particular, rate \(\lambda=1/\ell\) gives \(\mathbb E Q_{D_t}\le e^{-t}Q_G\), even though the slab is disjoint from every source support. This is a bound for four independent smooth source sums whenever their lattice supports have the stated separation. It is not a lower bound on \(Q_G\).

For a single full separating plane, (4) also gives \(\mathbb E Q_{D(\Pi)}=0\) upon marking the entire plane. Each remainder then separates the supports, so its mixed cumulant vanishes directly by independence of the free components. A compact plane patch has no such implication: a connected component may cross the same plane outside the patch.

## Critical exhaustion and scope

Fix the lattice scale \(R\), the four weights \(w_{i,R}(x)=b_Rf_i(x/R)\), the slab levels, the mark rate, and \(t\), before exhausting the critical lattice by free boxes \(\Lambda\). The fixed smooth profiles are nonnegative, compactly supported, and separated from the slab by positive physical distances. In each box use its full transverse slab section \(\Pi_{h,\ell}^\Lambda\). Since the original mixed cumulant converges through fixed local spin moments, (12) gives

\[
\boxed{
\limsup_{\Lambda\uparrow\mathbb Z^3}
\mathbb E Q_{D_t^\Lambda}
\le e^{-t\lambda\ell}Q_{\mathrm{crit}}.
}
\tag{13}
\]

No convergence of the nonlocal collision event or random remaining-domain law is assumed. The mark set grows with the transverse outer box. In particular, (13) is not a bounded-cost experiment on a compact hub window. The fixed-scale critical deficit is positive for nonzero positive probes by the localized lower bound; no uniform lower amplitude as \(R\to\infty\) is used.

For a fixed finite hub weight \(\rho\), the local quantities in (7c) converge through spin moments. Thus its critical form is

\[
\frac{A_{\rho,\mathrm{crit}}}{Q_{\mathrm{crit}}}
\le\liminf_\Lambda\mathbb E_{\nu_{\mathbf w,\Lambda}}N_\rho
\le\limsup_\Lambda\mathbb E_{\nu_{\mathbf w,\Lambda}}N_\rho
\le\frac{B_{\rho,\mathrm{crit}}}{Q_{\mathrm{crit}}}.
\tag{14}
\]

Again this uses the positive fixed-scale denominator, not a positive continuum amplitude or convergence of the nonlocal conditional law.

The native source-pair plane-contact and two-hit estimates were read selectively, read-only, at repository version `06350ae5bc65316b0841a3be2b225930ea636554`: [square-root-plane-contacts.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md), and equations (43)–(45) of [plane-vacuum-clearing.md](../../critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md). Their full sourced-plus-vacuum law is different from the four-source collision-conditioned law here. The adjacent variance-clearing identity motivates the component calculation, which has been reproduced for the mixed quartic in (2)–(5). Historical novelty is not asserted.

The subsequent [component escape theorem](collision-component-escape.md) constructs an actual critical probability law on finite collision-component sets and proves total-variation convergence from the free boxes at fixed source scale. Thus (14) now has the actual limiting expectation as its middle quantity. It also permits a finite transverse truncation of the slab with error \(CR^4/L\), while leaving scale-\(R\) localization unresolved.

The [thermal-contact theorem](../msg/fourth-monotone-contact.md) now gives a different compact experiment: a fixed physical shell excluding all four sources has a critical occupation Laplace bound obtained by weakening its couplings and exactly reweighting intrinsic component activities. A deterministic per-site mark rate tending to zero makes the averaged remaining deficit a vanishing fraction of its critical value; rescaling that rate by \(1/\log R\) gives a limiting contraction bound \(e^{-4t}\). The rate is specified through homogeneous subcritical two-point masses, with no proved power law or improvement over the deterministic linear collar scale. The original four source coefficients and critical normalization are retained.

An [independent audit](../msg/collision-clearing-review.md) checks the normalization, fixed-source convention, two-hub identity, and slab contraction. These estimates supply exact contact transforms and source-excluding relative contractions. An explicit stronger critical-scale occupation estimate in a general compact source-excluding hub region, and a nonzero critical fourth-cumulant amplitude, remain unresolved.
