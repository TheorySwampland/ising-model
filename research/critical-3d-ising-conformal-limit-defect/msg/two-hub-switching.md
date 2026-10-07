# Two-hub switching and cumulant response

Date: 2026-10-08. This finite-graph calculation received an [independent partition and algebra audit](two-hub-switching-review.md). It uses switching and component parity, and does not assume positive association of double currents. The six-point sign used below is an older theorem independent of any later cumulant-monotonicity argument.

## Exact partition identity

First let the six marked vertices \(a,b,c,d,z,w\) be distinct. Put \(C=\{a,b,c,d\}\), \(g=G_{zw}\), and use the unnormalized common total-current measure

\[
\mu_C(F)=G_C\mathbb P^{C,\varnothing}(F).
\]

All formulas have their usual unnormalized meaning if a source partition function vanishes. Switching on the all-connected event gives

\[
T_{zw}:=G_{ab}G_{cd}\mathbb P^{ab,cd}(a,b,c,d,z,w\text{ connected})
=\mu_C(a,b,c,d,z,w\text{ connected}).
\tag{1}
\]

For any even marked subset \(A\), switching also gives

\[
G_A G_{A\triangle C}
=\mu_C(\text{each component contains an even number of marks from }A).
\tag{2}
\]

Here and below, a displayed terminal partition specifies connectivity among named marks, leaving all other vertices unrestricted. Let \(D_{zw}\) be the mass of the partition \(abcd\mid zw\). Let \(H_{zw}\) be the sum of the six masses

\[
abz\mid cdw,\quad abw\mid cdz,
\]

and the four counterparts from the other two source pairings. Then

\[
\boxed{
\sum_{ij\mid k\ell}G_{ijzw}G_{k\ell zw}-gG_{Czw}
=2(T_{zw}+D_{zw}+H_{zw}).
}
\tag{3}
\]

The sum has the three unordered pairings \(ab\mid cd,ac\mid bd,ad\mid bc\). To verify (3), every component has an even number of original source marks. If \(z\leftrightarrow w\), the sum on the left before subtraction counts each configuration three times when all four source marks are connected, and once when they form two pairs. The term \(gG_{Czw}=\mu_C(z\leftrightarrow w)\) removes one copy. If \(z\not\leftrightarrow w\), a pairing term is admissible precisely when each hub is attached to a different source pair and that original pairing is crossed by the switched pairing. Exactly two of the three switched pairings are then admissible. All other terminal partitions have coefficient zero.

Consequently,

\[
T_{zw}\le\frac12\left[
\sum_{ij\mid k\ell}G_{ijzw}G_{k\ell zw}-G_{zw}G_{abcdzw}
\right].
\tag{4}
\]

This subtracts disconnected pairing contributions from the crude single-product bound, but the remainder still includes the nonnegative masses \(D_{zw},H_{zw}\). Their removal requires an additional estimate.

The same identity applies with repeated labels if partitions are interpreted as partitions of marked occurrences induced by physical components. Every component has an even number of original source occurrences, hence either all four lie together or they split into two pairs. Coincident marks force the corresponding blocks to coincide, making incompatible terminal partitions empty. The same multiplicity count proves (3); in particular it applies on \(z=w\) and on hub/source coincidences needed in full smear sums.

## Exact response form

Write \(Q_A=-U_4(A)\) for a four-entry tuple and define

\[
F_{ij}(z,w)=G_{ijzw}-G_{ij}g,
\qquad
X_{ij}(z,w)=G_{iz}G_{jw}+G_{iw}G_{jz}.
\]

GKS and the four-point current identity imply

\[
0\le F_{ij}=X_{ij}-Q_{ijzw}\le X_{ij}.
\tag{5}
\]

Define \(\partial_{J_{zw}}\) by adding a coupling multiplying \(\sigma_z\sigma_w\), evaluating at zero added coupling if that edge is absent. Direct differentiation and the moment–cumulant formula give

\[
\partial_{J_{zw}}Q_C
=\sum_{i\in C}\left[G_{iz}Q_{C\setminus i,w}+G_{iw}Q_{C\setminus i,z}\right]
-U_6(a,b,c,d,z,w).
\tag{6}
\]

The sum is over the four source occurrences when labels repeat. If \(z=w\), the added spin product is constant and its response is zero. The exact reformulation of (3) is

\[
\boxed{
2(T_{zw}+D_{zw}+H_{zw})
=\sum_{ij\mid k\ell}F_{ij}F_{k\ell}
+g^2Q_C+g\,\partial_{J_{zw}}Q_C.
}
\tag{7}
\]

Neither (6) nor (7) uses a sign theorem for the derivative.

For completeness, the expansion behind these formulas is

\[
G_{Czw}=\operatorname{Wick}_6(C,z,w)
-\sum_{\substack{A\subset\{a,b,c,d,z,w\}\\|A|=4}}Q_A G_{A^c}
+U_6(C,z,w),
\]

with the subset sum interpreted on occurrences. Expanding \(G_{ijzw}=gG_{ij}+X_{ij}-Q_{ijzw}\) yields

\[
\begin{aligned}
\sum G_{ijzw}G_{k\ell zw}-gG_{Czw}
={}&\sum X_{ij}X_{k\ell}+g^2Q_C
+g\sum_{i\in C}\bigl[G_{iz}Q_{C\setminus i,w}+G_{iw}Q_{C\setminus i,z}\bigr]\\
&-\sum\bigl[Q_{ijzw}X_{k\ell}+Q_{k\ell zw}X_{ij}-Q_{ijzw}Q_{k\ell zw}\bigr]
-gU_6(C,z,w).
\end{aligned}
\tag{8}
\]

The square bracket is nonnegative by \(0\le Q_{ijzw}\le X_{ij}\). The \(FF\) form retains this cancellation without discarding it.

## Finite upper bound

Sylvester's *Representations and inequalities for Ising model Ursell functions*, Theorem 3.1, pp. 213–214, proves the signs for orders \(2,4,6\) in a finite zero-field ferromagnetic Ising model with pair interactions. In particular, \(U_6\ge0\). The theorem and its \(n=6\) proof were checked in the [author-uploaded primary paper](https://www.researchgate.net/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions); publication DOI is [10.1007/BF01608973](https://doi.org/10.1007/BF01608973). This input does not require the later Camia–Jiang–Newman monotonicity theorem.

Thus (3), (6), and (7) prove

\[
\boxed{
2T_{zw}\le
\sum_{ij\mid k\ell}F_{ij}(z,w)F_{k\ell}(z,w)
+G_{zw}^2Q_C
+G_{zw}\sum_{i\in C}\left[G_{iz}Q_{C\setminus i,w}+G_{iw}Q_{C\setminus i,z}\right].
}
\tag{9}
\]

Replacing \(F\) by \(X\) gives a weaker upper bound depending only on two-point functions and shifted fourth cumulants. An upper Wick bound for \(G_6\) cannot be inserted into its negatively signed term in (4) to prove an upper bound. Formula (8) is an equality, which is why its use is valid.

The bond-response term is necessary even on a tree. Take edges \(a-w,w-z,z-b,z-c,z-d\) with respective hyperbolic tangents \(\alpha,s,\beta,\gamma,\delta\). The source current with sources \(a,b\) and the one with sources \(c,d\) force all six marks into one component. Consequently

\[
T_{zw}=\alpha s\beta\gamma\delta,
\quad Q_C=2\alpha s\beta\gamma\delta,
\quad D_{zw}=H_{zw}=0,
\quad\sum F_{ij}F_{k\ell}=0.
\]

Here \(g=s\) and

\[
g^2Q_C+g\partial_{J_{zw}}Q_C
=2\alpha s^3\beta\gamma\delta
+2\alpha s(1-s^2)\beta\gamma\delta
=2T_{zw}.
\]

Thus the response contributes at first order in \(G_{zw}\) along a source path; the bubble term alone loses a factor \(s^2\).

## Smear and scale audit

Let \(M_i=\sum_x w_i(x)\sigma_x\), with nonnegative weights, and set

\[
f_i(z)=\langle M_i\sigma_z\rangle,
\quad C_{ij}=\langle M_iM_j\rangle,
\quad\mathcal Q=Q(M_1,M_2,M_3,M_4),
\quad q_{\widehat i}(w)=Q((M_j)_{j\ne i},\sigma_w).
\]

Let \(\mathcal F_{ij}(z,w)=\operatorname{Cov}(M_iM_j,\sigma_z\sigma_w)\). Independently summing the four source coordinates in (9) gives exactly

\[
2\mathcal T_{zw}\le\sum_{ij\mid k\ell}\mathcal F_{ij}\mathcal F_{k\ell}
+g^2\mathcal Q
+g\sum_i\left[f_i(z)q_{\widehat i}(w)+f_i(w)q_{\widehat i}(z)\right].
\tag{10}
\]

The available elementary bounds are

\[
0\le\mathcal F_{ij}(z,w)
\le f_i(z)f_j(w)+f_i(w)f_j(z),
\qquad
q_{\widehat i}(w)\le2\min_{\{j,k,\ell\}=C\setminus i}C_{jk}f_\ell(w).
\tag{11}
\]

The second bound follows from \(Q_4\le2\min(G_{12}G_{34},G_{13}G_{24},G_{14}G_{23})\) before summation. Therefore the shifted quartics retain an uncontrolled term of the same coarse scale as the \(\mathcal F\mathcal F\) term.

## Volume limit

Fix the mesh, the four finitely supported source weights, and the finite pivot window \(W\) before a free-box exhaustion \(\Lambda\uparrow\mathbb Z^3\) at \(\beta_c\). Every spin moment on the right of (10) then converges to its value in the chosen critical free state. Define

\[
\mathcal B_{zw}^{\mathrm{crit}}
=\sum_{ij\mid k\ell}\mathcal F_{ij}^{\mathrm{crit}}(z,w)\mathcal F_{k\ell}^{\mathrm{crit}}(z,w)
+(G_{zw}^{\mathrm{crit}})^2\mathcal Q^{\mathrm{crit}}
+G_{zw}^{\mathrm{crit}}\sum_i\left[f_i^{\mathrm{crit}}(z)q_{\widehat i}^{\mathrm{crit}}(w)+f_i^{\mathrm{crit}}(w)q_{\widehat i}^{\mathrm{crit}}(z)\right].
\]

Because all source and pivot sums are finite at this stage, (10) implies

\[
\limsup_{\Lambda\uparrow\mathbb Z^3}
\sum_{z,w\in W}\mathcal T_{zw}^{\Lambda}
\le\frac12\sum_{z,w\in W}\mathcal B_{zw}^{\mathrm{crit}}.
\tag{V}
\]

This is a bound on finite-box occupation masses through a limsup. Identifying it with a two-hub connectivity mass of an infinite-current law requires a separate convergence argument for that nonlocal event. Identity (3) forces convergence of the combined mass \(T_{zw}^{\Lambda}+D_{zw}^{\Lambda}+H_{zw}^{\Lambda}\), but does not by itself force convergence of each summand. The response in (7) may be passed to this limit through its local six-point expression (6), without asserting interchange of an infinite-volume derivative and the volume limit.

## Critical scale

For the actual critical cubic state, the ordinary infrared upper bound \(G(x,y)\le C/(1+|x-y|)\) gives a rigorous budget as follows. Let all four smooth source supports and the pivot region have diameter \(O(R)\), with fixed positive relative source separation, and let \(w_i(x)=R^{\Delta-3}\varphi_i(x/R)\). Uniformly for pivots in that region,

\[
f_i(z)\le CR^{\Delta-1},\quad C_{ij}\le CR^{2\Delta-1},\quad
\mathcal F_{ij}(z,w)\le CR^{2\Delta-2},\quad
q_{\widehat i}(w)\le CR^{3\Delta-2}.
\tag{12}
\]

Also \(\sum_{z,w\in W}G_{zw}\le CR^5\) and \(\sum_{z,w\in W}G_{zw}^2\le CR^4\). Applying (V) therefore proves only

\[
\limsup_{\Lambda\uparrow\mathbb Z^3}\sum_{z,w\in W}\mathcal T_{zw}^{\Lambda}
\le C\left[R^{4\Delta+2}+R^4\mathcal Q^{\mathrm{crit}}\right].
\tag{13}
\]

Since \(\mathcal Q\le2C_{12}C_{34}\le CR^{4\Delta-2}\), the displayed terms have the same infrared budget. Neither (11) nor (13) supplies the critical conditional-occupation estimate required by the one-pivot theorem.

As a conditional calibration only, suppose a two-sided pure-power profile \(G(x,y)\asymp |x-y|^{-2\Delta}\) were available on the relevant scale, with \(4\Delta<3\). Then \(f_i=O(R^{-\Delta})\), \(C_{ij}=O(1)\), \(\mathcal F_{ij}=O(R^{-2\Delta})\), and \(q_{\widehat i}=O(R^{-\Delta})\). Each error budget in (10), after the two pivot sums, is \(O(R^{6-4\Delta})\). The one-pivot seed is of order \(R^{3-4\Delta}\); a second-moment argument with these bounds consequently guarantees only a cumulant lower bound of order \(R^{-4\Delta}\), which vanishes. This is a limitation of the estimates, not an assertion that the actual cumulant vanishes. The pure-power calibration is not used in (13).

In a formal Gaussian Wick substitution, \(Q_4=U_6=0\) and \(F_{ij}=X_{ij}\), so the expression in (3) reduces to \(\sum X_{ij}X_{k\ell}\). This algebraic calibration highlights the uncancelled pairing error; it does not represent an Ising-current identity for a Gaussian field.

The exact competing term is visible before taking the upper bound: solving (7) for \(2T_{zw}\) subtracts \(2H_{zw}\), the mass with two source-pair components and one hub in each, as well as \(2D_{zw}\). Dropping \(H_{zw}\) loses a possible cancellation against the positive source-path covariance products \(\sum F_{ij}F_{k\ell}\). More pairwise Wick upper bounds do not recover that cancellation. A useful strengthening of this interface would need quantitative control of that actual partition mass while retaining the bond-response contribution; none is supplied by the estimates above.

The subsequent [cluster-gluing result](../work/two-hub-cluster-gluing.md) bounds \(H_{zw}\) below by its independent-component product minus an explicit intersection error. The current source-path majorant for that error gives no improved critical rate. A separately audited [tree obstruction](two-hub-cancellation-obstruction.md) proves that a universal cancellation into only the bubble and bond-response terms is impossible, even with all six marks distinct.
