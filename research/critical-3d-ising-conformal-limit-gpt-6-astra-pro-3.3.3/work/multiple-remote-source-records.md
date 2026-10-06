# Complete rooted records with any finite remote even source set

Written 2026-10-06. This extends the source-cluster exchange and complete rooted-record coupling to an arbitrary finite even set of remote sources. It keeps a weighted pair bound before taking the cruder source-count estimate. No pairwise separation among the remote sources is required.

## 1. Notation and a switching identity

Work first on a finite connected zero-field ferromagnetic graph with positive edge couplings. Let \(\mu_B\) be the current law with even source set \(B\), and write \(g_B=\langle\sigma_B\rangle>0\), \(G_{st}=g_{\{s,t\}}\). Set \(Q_B=\mu_\varnothing\otimes\mu_B\). For \(z\notin B\), ordinary switching gives

\[
Q_B(z\leftrightarrow s)
=\frac{G_{zs}\,g_{(B\setminus\{s\})\cup\{z\}}}{g_B},
\qquad s\in B.
\tag{1}
\]

Indeed, moving sources \(z,s\) from the second current to the first changes \((\varnothing,B)\) into \((\{z,s\},(B\setminus\{s\})\cup\{z\})\). The first current on the latter side connects \(z,s\), so the switching indicator is identically one there. The partition functions then give (1).

The switching lemma used here is [Panis, arXiv:2406.15243v1, Lemma 2.3, equation (2.4)](https://arxiv.org/html/2406.15243v1#S2.SS1); the finite-source infinite laws and the absence of infinite two-current components at criticality are the inputs already checked in §3 of [the annealed note](annealed-domain-mixing.md). No near-critical quantitative result is invoked.

For completeness the recursive pairing inequality needed below has a one-line current proof. If \(E\) is even and \(z\in E\), the component of \(z\) under \(Q_E\) contains another source. Therefore

\[
1\le\sum_{t\in E\setminus\{z\}}Q_E(z\leftrightarrow t)
=\frac1{g_E}\sum_{t\in E\setminus\{z\}}G_{zt}g_{E\setminus\{z,t\}},
\]

or

\[
g_E\le\sum_{t\in E\setminus\{z\}}G_{zt}g_{E\setminus\{z,t\}}.
\tag{2}
\]

The connection formula in this display is the same switching calculation with both marked vertices already in the source set.

## 2. The weighted source-hit bound

Let \(C_B\) be the union of all components of the support of \(n_0+n_B\) that intersect \(B\). Define

\[
\omega_{st}(B)
=\frac{G_{st}g_{B\setminus\{s,t\}}}{g_B}
=Q_B(s\leftrightarrow t)\in[0,1],
\qquad
q_z^{st}=\frac{G_{zs}G_{zt}}{G_{st}}.
\tag{3}
\]

The probability interpretation again follows from switching; the upper bound also follows from GKS. Then

\[
\boxed{
Q_B(z\in C_B)
\le
\sum_{\{s,t\}\subset B}\omega_{st}(B)q_z^{st}
\le\sum_{\{s,t\}\subset B}q_z^{st}.
}
\tag{4}
\]

**Proof.** Every component of the \(B\)-current contains an even number of its sources. A component of its union with a vacuum current is a union of such components, so it also contains an even number of \(B\)-sources. Consequently a hit contains at least two:

\[
\mathbf1_{\{z\in C_B\}}
\le\frac12\sum_{s\in B}\mathbf1_{\{z\leftrightarrow s\}}.
\]

Apply (1), then apply (2) to \(E=(B\setminus\{s\})\cup\{z\}\):

\[
\begin{aligned}
Q_B(z\in C_B)
&\le\frac1{2g_B}
\sum_{s\in B}G_{zs}g_{(B\setminus\{s\})\cup\{z\}}\\
&\le\frac1{2g_B}
\sum_{s\in B}\sum_{t\in B\setminus\{s\}}
G_{zs}G_{zt}g_{B\setminus\{s,t\}}\\
&=\sum_{\{s,t\}\subset B}\omega_{st}(B)q_z^{st}.
\end{aligned}
\]

The factor one half removes the duplicate ordering of each pair. Dropping \(\omega_{st}\le1\) proves the second inequality. For a two-point set \(B\), the first expression is the exact rooted bridge probability.

## 3. Coupling complete rooted records

For a finite observation set \(S\) disjoint from \(B\), let \(\mathcal R_S(n)\) be the complete current-component record defined in [the annulus audit](panis-annulus-rate-audit.md): all components meeting \(S\), with their vertex sets, integer counts, and incident zero edges. Then

\[
\boxed{
\begin{aligned}
\left\|\mathcal L_{\mu_B}(\mathcal R_S)
-\mathcal L_{\mu_\varnothing}(\mathcal R_S)\right\|_{\rm TV}
&\le Q_B(C_B\cap S\ne\varnothing)\\
&\le\sum_{z\in S}\sum_{\{s,t\}\subset B}
\omega_{st}(B)q_z^{st}.
\end{aligned}
}
\tag{5}
\]

**Proof.** Swap the two currents outside \(C_B\). All \(B\)-sources lie inside \(C_B\), and crossing edges have zero count in both currents. The exterior source sets are both empty. Thus the exchange preserves both source sets, their product weight, and the entire support union; it is an involution preserving \(Q_B\).

Couple the original vacuum current to the transformed \(B\)-current. On \(C_B\cap S=\varnothing\), no current path from \(S\) can enter \(C_B\) because its crossing edges are zero. Outside \(C_B\) the coupled currents agree exactly, including all integer counts. Their complete rooted records therefore coincide. The coupling inequality and (4) prove (5).

For the infinite critical free laws, \(C_B\) is almost surely finite for every fixed finite \(B\): it is a finite union of finite two-current components. For each fixed finite candidate \(C\), the event \(C_B=C\) is local; one checks that all components within \(C\) meet \(B\) and all crossing edges are zero. The finite exchange identity for a bounded cylinder, restricted to \(C_B=C\), passes through free-box exhaustion. Sum these identities over finite \(C\), using almost sure finiteness, and extend the resulting equality of cylinder laws to probability measures. This is the same justified passage as for a single remote pair.

The finite-source switching identities, pairing inequality and GKS pass to these laws as in the cited source and annealed note. Equations (3)–(5) consequently hold in the actual critical model.

## 4. Quantitative budgets

Parameterize the available homogeneous bridge estimate by

\[
q_z^{st}\le C_\kappa
\min\{\|z-s\|_\infty,\|z-t\|_\infty\}^{-\kappa}.
\tag{6}
\]

The independently reviewed [adaptive spectral regularity theorem](adaptive-spectral-regularity.md), equation (1), supplies (6) for every fixed \(0<\kappa<1/3\) in the actual critical nearest-neighbor free state. Its constants are independent of the source positions. Its endpoint \(\kappa=1/3\) is not asserted.

For \(m=\operatorname{dist}_\infty(S,B)\ge1\), (5) gives

\[
\left\|\mathcal L_{\mu_B}(\mathcal R_S)
-\mathcal L_{\mu_\varnothing}(\mathcal R_S)\right\|_{\rm TV}
\le C_\kappa |S|\binom{|B|}{2}m^{-\kappa}.
\tag{7}
\]

This is uniform in the mutual distances, directions, and spatial diameter of \(B\). Each source set must be finite, but its cardinality may grow with \(m\); the right side specifies the available budget.

If \(S\subset\Lambda_r\) and every source of \(B\) lies outside \(\Lambda_m\), \(m>r\), the first entrance of any component of \(C_B\) into \(\Lambda_r\) hits \(\partial\Lambda_r\). Thus both the complete records rooted in the whole ball and the full current law on its internal edges obey the sharper bound

\[
\boxed{
\mathrm{TV}\le
C_\kappa r^2\binom{|B|}{2}(m-r)^{-\kappa}.
}
\tag{8}
\]

For example, for \(r=m^\alpha\) up to integer rounding and \(|B|=O(m^\gamma)\), convergence follows whenever \(2\alpha+2\gamma<\kappa\). Choosing any fixed \(\kappa<1/3\) sufficiently large permits every budget \(\alpha+\gamma<1/6\). This is a statement about current laws and rooted geometry. Transferring it to spin insertions with growing supports would additionally require control of the insertion constants; no such uniform spin claim is made.

For two finite remote even source sets \(B,B'\), comparison through the vacuum is valid for these source-free rooted observation records and gives the sum of their bounds in (5) or (7). This does not apply to the first-current exterior comparison with a common far source inside the observed region; the direct nonvacuum coupling for that problem is treated separately in [the parity-discrepancy note](parity-discrepancy-source-coupling.md).

## 5. Scope and check

The result is a quantitative theorem for the specified critical lattice laws. It includes nonlocal events of complete rooted single-current components, and arbitrary finite even remote source sets. It neither estimates the vacuum component radius tail nor allows an additional independent current to cross the zero boundary used in the coupling. In particular it does not directly control the four-source union event of the conformal problem.

The rational finite-graph checker accompanying the parity-discrepancy note verifies (1), (2), (3) and (4), including the weighted coefficient and the one-half source count. The proof, rather than the finite check, supplies the infinite-volume statement.
