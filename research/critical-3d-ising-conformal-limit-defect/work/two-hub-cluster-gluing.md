# Two-hub cluster gluing

Date: 2026-10-08. This finite-graph factorization supplements [two-hub switching](../msg/two-hub-switching.md). An [independent review](../msg/two-hub-gluing-review.md) checks the component calculation, both partition-ratio directions, the source-path kernel and its exact remainder, and the scale passage. A separate full-file audit checked the retained negative correction, repeated labels, the factor two in the partition sum, and the scale and exhaustion passage; no mathematical gap was found. The lower bound retains an explicit intersection error. A known two-step connectivity estimate bounds that error by a source-path diagram, but the resulting bound does not improve the critical-scale budget.

## Definition

Work on a finite graph with nonnegative pair couplings and zero field. Write \(Z_U=Z_\varnothing(G[U])\) for the current partition function on the induced graph \(G[U]\), with isolated vertices contributing a factor one, and interpret source labels by symmetric difference: \(ab=\{a\}\triangle\{b\}\). For \(S\subset V\), let

\[
c_{ab}(S)=\sum_{\substack{\partial n_1=ab,\;\partial n_2=\varnothing\\
                         n_1+n_2\text{ connected on }S}}
w(n_1)w(n_2),
\]

where both currents use only edges within \(S\). The connected graph in this definition spans all vertices of \(S\). Put

\[
\nu_{ab,z}(S)=\mathbf1_{\{a,b,z\subset S\}}
\frac{c_{ab}(S)Z_{V\setminus S}^2}{Z_V^2}.
\tag{1}
\]

This is the unnormalized law of the source cluster of the double current with sources \(ab,\varnothing\), restricted to the event that the cluster contains \(z\). Switching gives

\[
\sum_S\nu_{ab,z}(S)=G_{az}G_{bz}=:k_{ab}(z).
\tag{2}
\]

All identities have their unnormalized meaning when a normalizing factor vanishes. Distinct marks suffice for the derivation. Repeated marks are permitted by taking source sets modulo two while retaining marked occurrences in the connectivity conditions; when \(a=b\), the cluster is rooted at that physical vertex.

## Source restriction

Let \(H_{abz\mid cdw}\) be the mass of the terminal partition \(abz\mid cdw\) under

\[
\mu_{abcd}=G_{abcd}\mathbb P^{abcd,\varnothing}.
\]

Exploring the cluster \(S\) containing \(a,b,z\) yields

\[
\boxed{
H_{abz\mid cdw}
=\sum_{\substack{S\supset\{a,b,z\}\\S\cap\{c,d,w\}=\varnothing}}
\nu_{ab,z}(S)
G_{cw}^{V\setminus S}G_{dw}^{V\setminus S}.
}
\tag{3}
\]

Here superscripts specify the induced graph in which the correlation is evaluated. More explicitly, before requiring \(w\) to join the remaining source cluster, the mass for \(S\) is

\[
\nu_{ab,z}(S)G_{cd}^{V\setminus S}.
\tag{4}
\]

Thus the exact source bias relative to the unnormalized one-pair exploration times the ambient correlation \(G_{cd}\) is

\[
r_{cd}(S)=\frac{G_{cd}^{V\setminus S}}{G_{cd}}\le1.
\tag{5}
\]

For normalized laws the density ratio is instead \(G_{ab}G_{cd}^{V\setminus S}/G_{abcd}\). The conditional one-hub probability in the complement is \(G_{cw}^{V\setminus S}G_{dw}^{V\setminus S}/G_{cd}^{V\setminus S}\); it cancels the source factor in (4), proving (3). Correlation monotonicity under deletion of couplings then proves

\[
H_{abz\mid cdw}\le
G_{az}G_{bz}G_{cw}G_{dw}=:p_{abz\mid cdw}.
\tag{6}
\]

The direction in (5) cannot be reversed by GKS. In particular, restricting to the complement may disconnect \(c\) from \(d\), making its numerator zero.

## Disjoint gluing

Exploring both marked clusters gives the exact expression

\[
H_{abz\mid cdw}
=\sum_{\substack{S\supset\{a,b,z\},\;T\supset\{c,d,w\}\\S\cap T=\varnothing}}
\frac{c_{ab}(S)c_{cd}(T)Z_{V\setminus(S\cup T)}^2}{Z_V^2}.
\tag{7}
\]

The density in (7), divided by \(\nu_{ab,z}(S)\nu_{cd,w}(T)\), equals

\[
\boxed{
R(S,T)=
\left[
\frac{Z_VZ_{V\setminus(S\cup T)}}
{Z_{V\setminus S}Z_{V\setminus T}}
\right]^2\ge1.
}
\tag{8}
\]

To prove the inequality, first delete edges directly joining \(S\) to \(T\), and put \(R_0=V\setminus(S\cup T)\). Keep the couplings within \(R_0\) fixed. Scale by \(\lambda\) all other remaining couplings touching \(S\), and by \(\eta\) all other remaining couplings touching \(T\). If \(f(\lambda,\eta)=\log Z_\varnothing(\lambda,\eta)\), then

\[
\partial_\lambda\partial_\eta f
=\sum_{e\in E_S,\,f\in E_T}J_eJ_f
\operatorname{Cov}(\sigma_e,\sigma_f)\ge0
\]

by GKS II. Integration over the unit square gives the logarithm of the unsquared ratio in (8), with \(S\!-\!T\) edges still deleted. Restoring those edges increases \(Z_V\) by GKS I. This proves (8) without positive association of double-current clusters.

For \(p_{abz\mid cdw}>0\), normalize the two measures in (1) separately and sample their clusters independently. Equations (7) and (8) imply

\[
\boxed{
p_{abz\mid cdw}\,\mathbb P(S\cap T=\varnothing)
\le H_{abz\mid cdw}
\le p_{abz\mid cdw}.
}
\tag{9}
\]

The upper and lower bounds use different ratios: source restriction in (5), and vacuum partition gluing in (8).

## Intersection bound

Define the unnormalized two-hub occupation mass for a single source pair by

\[
K_{ab}(z,x)
=G_{ab}\mathbb P^{ab,\varnothing}
(a,b,z,x\text{ connected})
=\sum_{S\ni x}\nu_{ab,z}(S).
\tag{10}
\]

A union bound over intersection vertices in the independent product law gives

\[
\boxed{
0\le p_{abz\mid cdw}-H_{abz\mid cdw}
\le\sum_{x\in V}K_{ab}(z,x)K_{cd}(w,x).
}
\tag{11}
\]

The following elementary bounds are valid:

\[
K_{ab}(z,x)\le
\min\{G_{az}G_{bz},\;G_{ax}G_{bx},\;G_{zx}G_{abzx}\}.
\tag{12}
\]

The first two follow by dropping one hub condition. The third follows by dropping the requirement that the hub component contains the original sources, followed by switching on \(z\leftrightarrow x\). With repeated source labels, \(G_{ab}\mathbb P^{ab,\varnothing}\) in (10) retains the marked root convention from (1).

Let \(\mathcal O\) denote the six choices of a source pair assigned to \(z\), with its complementary pair assigned to \(w\), and let

\[
\mathcal E_{zw}
=\sum_{(ij\mid k\ell)\in\mathcal O}
\sum_{x\in V}K_{ij}(z,x)K_{k\ell}(w,x).
\tag{13}
\]

Writing \(X_{ij}=G_{iz}G_{jw}+G_{iw}G_{jz}\), every four-source assignment to the two hubs occurs twice in the three-product expansion, so

\[
\sum_{(ij\mid k\ell)\in\mathcal O}p_{ijz\mid k\ell w}
=\frac12\sum_{ij\mid k\ell}X_{ij}X_{k\ell}.
\tag{14}
\]

Consequently the six-partition mass from the two-hub switching identity satisfies

\[
\boxed{
H_{zw}\ge\frac12\sum_{ij\mid k\ell}X_{ij}X_{k\ell}-\mathcal E_{zw}
\ge\frac12\sum_{ij\mid k\ell}F_{ij}F_{k\ell}-\mathcal E_{zw},
}
\tag{15}
\]

where \(0\le F_{ij}\le X_{ij}\). Substitution into the exact response identity gives the valid cancellation bound

\[
2T_{zw}
\le g^2Q_C+g\,\partial_{J_{zw}}Q_C+2\mathcal E_{zw}-2D_{zw}.
\tag{16}
\]

The stronger form subtracts the nonnegative difference \(\sum XX-\sum FF\) from the right side of (16). These estimates do not imply \(2H_{zw}\ge\sum FF\); that universal claim fails on the [six-distinct-vertex tree obstruction](../msg/two-hub-cancellation-obstruction.md).

## Source-path bound

Aizenman–Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, [Appendix A, Proposition A.3, (A.11)–(A.13), printed pp. 49–50](https://www.ihes.fr/~duminil/publi/20194dising.pdf), proves the two-step estimate

\[
K_{ab}(z,x)\le G_{zx}(G_{az}G_{bx}+G_{ax}G_{bz}).
\tag{17}
\]

Its finite-volume proof uses switching and GKS and applies to the finite graph here. Equation (A.13), before dropping its negative term, yields the stronger form

\[
\boxed{
K_{ab}(z,x)\le L_{ab}(z,x):=
G_{zx}(G_{az}G_{bx}+G_{ax}G_{bz})
-G_{zx}^{\,2}\max\{G_{az}G_{bz},G_{ax}G_{bx}\}.
}
\tag{18}
\]

For completeness, the source-bias proof can be written directly. Under the sourceless double-current law, explore \(S=C_x\) on \(z\notin S\). Put \(r_a(S)=G_{az}^{V\setminus S}/G_{az}\) and \(r_b(S)=G_{bz}^{V\setminus S}/G_{bz}\), setting a restricted correlation to zero when an endpoint is deleted. Component factorization gives, for \(q_{A,B}=\mathbb P^{A,B}(x\not\leftrightarrow z)\),

\[
\begin{aligned}
q_{az,bz}&=\mathbb E^{\varnothing,\varnothing}
[\mathbf1_{z\notin C_x}r_a(C_x)r_b(C_x)],\\
q_{az,\varnothing}&=\mathbb E^{\varnothing,\varnothing}
[\mathbf1_{z\notin C_x}r_a(C_x)],
\end{aligned}
\]

and the analogous identity for \(q_{\varnothing,bz}\). GKS gives \(0\le r_a,r_b\le1\), hence \(r_ar_b\ge r_a+r_b-1\). Taking complements proves

\[
\mathbb P^{az,bz}(x\leftrightarrow z)
\le\mathbb P^{az,\varnothing}(x\leftrightarrow z)
+\mathbb P^{\varnothing,bz}(x\leftrightarrow z)
-\mathbb P^{\varnothing,\varnothing}(x\leftrightarrow z).
\tag{19}
\]

Multiply by \(G_{az}G_{bz}\) and switch to obtain (18) with subtraction \(G_{az}G_{bz}G_{zx}^2\). Interchanging \(z,x\) gives the other subtraction, proving the maximum form. The rooted-cluster convention covers repeated labels; zero denominators are handled by the unnormalized formula or continuity.

The same argument retains an exact nonnegative remainder. Define

\[
\Gamma_{ab}(z,x)=G_{az}G_{bz}
\mathbb E^{\varnothing,\varnothing}
\!\left[\mathbf1_{z\notin C_x}
(1-r_a(C_x))(1-r_b(C_x))\right]\ge0.
\]

Then \(r_ar_b=r_a+r_b-1+(1-r_a)(1-r_b)\) gives

\[
\boxed{
K_{ab}(z,x)
=G_{zx}(G_{az}G_{bx}+G_{ax}G_{bz})
-G_{az}G_{bz}G_{zx}^{\,2}
-\Gamma_{ab}(z,x).
}
\tag{19a}
\]

Thus the discarded term averages the product of two source-correlation losses caused by removing the observed vacuum cluster.

Consequently

\[
0\le\mathcal E_{zw}\le
\widehat{\mathcal E}_{zw}:=
\sum_{(ij\mid k\ell)\in\mathcal O}\sum_x
L_{ij}(z,x)L_{k\ell}(w,x).
\tag{20}
\]

The actual deficit also admits a cap:

\[
0\le\tfrac12\sum XX-H_{zw}
\le\mathcal C_{zw}:=
\sum_{(ij\mid k\ell)\in\mathcal O}
\min\!\left\{p_{ijz\mid k\ell w},
\sum_xL_{ij}(z,x)L_{k\ell}(w,x)\right\}.
\tag{21}
\]

Thus \(\mathcal E_{zw}\) in (15)–(16) can be replaced by \(\mathcal C_{zw}\). This is a source-path error bound with no unresolved current probability.

## Scale limitation

All four source coordinates remain independently summed. Put \(f_i(y)=\sum_a w_i(a)G_{ay}\) for nonnegative weights. Equation (17) gives

\[
\sum_{a,b}w_i(a)w_j(b)K_{ab}(z,x)
\le G_{zx}\bigl[f_i(z)f_j(x)+f_i(x)f_j(z)\bigr].
\tag{22}
\]

Using two factors from (22) in (13) gives a fully correlation-based smeared error bound. For the actual three-dimensional critical free state, take weights \(w_i(a)=R^{\Delta-3}\varphi_i(a/R)\), with fixed compactly supported profiles. Require all four source supports and the pivot window \(W\) to lie in one common box \(Q_{C_0R}\), after a common translation, for a fixed \(C_0\). In particular both hubs remain within \(O(R)\) of the source supports. The infrared upper bound gives

\[
f_i(y)\le
\begin{cases}
CR^{\Delta-1},&|y|\le C_0R,\\
CR^\Delta/(1+|y|),&|y|>C_0R.
\end{cases}
\tag{23}
\]

These estimates hold uniformly for critical finite free boxes, by comparison to the critical infinite-volume free correlation. Inside distance \(O(R)\), \(\sum_xG_{zx}G_{wx}\le CR\), giving an error \(O(R^{4\Delta-3})\) for each pivot pair. Outside that region, the product from (22) is at most \(CR^{4\Delta-2}|x|^{-4}\); its sum is again \(O(R^{4\Delta-3})\). Hence

\[
\sum_{z,w\in W}\mathcal E^{\mathrm{smear}}_{zw}
\le CR^{4\Delta+3}.
\tag{24}
\]

The seed cap from (21) instead has budget \(O(R^{4\Delta+2})\), the same as the old covariance-product estimate. The negative term in (18) does not supply an additional cancellation under these upper bounds.

For the free-box exhaustion, first fix \(R\), the four source weights, and \(W\). The exterior tail of the correlation diagram from (22) is summable and uniformly bounded as above. Local spin moments converge, so dominated convergence passes that diagram to the critical free state. The finite-current occupation bound is then stated through a limsup, as in the two-hub switching note; no convergence of the nonlocal current event is presumed.

As a conditional calibration only, a pure-power profile \(G(u,v)\asymp |u-v|^{-2\Delta}\), with \(8\Delta>3\) and \(4\Delta<3\), gives a diagram budget \(R^{9-8\Delta}\) after both pivot sums. Its ratio to the seed budget \(R^{6-4\Delta}\) is \(R^{3-4\Delta}\). The cap recovers the old order but no improving factor. This evaluates the available bounds and does not assert that the actual intersection error saturates them.
