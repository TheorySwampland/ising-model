# Independent audit of collision clearing

Date: 2026-10-08. Read boundary: repository version 06350ae5bc65316b0841a3be2b225930ea636554. **Verdict: PASS.** This review independently reconstructs the full four-source vacuum-clearing identity, its two-hub extension, and the relative slab contraction in [current-separator-clearing.md](../work/current-separator-clearing.md). The reconstruction was completed before reading the saved manuscript. The complete final manuscript, including equations (1)–(13) and its scope paragraph, was then read and checked; no mathematical correction is required.

## Four-source factorization

Fix a finite free zero-field ferromagnetic graph, four fixed nonnegative source weights, and a deterministic set \(B\). Sample two independent sourceless currents, clear the union \(S(B)\) of their complete components touching \(B\), and write \(D=V\setminus S(B)\). The original source coefficients are retained on \(D\) and zeroed on its complement.

Let \(Q=-\kappa_4(M_1,M_2,M_3,M_4)\). The unnormalized all-connected current formula is

\[
\frac Q2=
\frac1{Z_V^2}
\sum_{a,b,c,d}w_1(a)w_2(b)w_3(c)w_4(d)
\sum_{\partial n=abcd,\ \partial m=\varnothing}
w(n)w(m)\,
\mathbf1_{\{a,b,c,d\text{ connected}\}}.
\tag{A1}
\]

All four labels are summed independently. Source sets use symmetric difference and connectivity retains marked occurrences.

Fix a complete vacuum clearing record. Its internal current weight is multiplied by \(Z_D^2/Z_V^2\); every crossing count is zero. Multiplying by the current formula for \(Q_D/2\) cancels \(Z_D^2\). The resulting objects are exactly the currents in (A1) whose common four-source component avoids \(B\). The record of all components touching \(B\) is unique in each such configuration. Summing the records proves

\[
\boxed{
\mathbb E^{\varnothing,\varnothing}Q_D
=Q\,\mathbb P_{\mathrm{coll}}(C\cap B=\varnothing).
}
\tag{A2}
\]

If \(Q=0\), use the unnormalized equality. Complete components, including isolated marked vertices, are required. The conditional remainder contains two fresh sourceless currents on the induced graph; no current positive-association statement is used.

For one mark \(z\), (A2) gives \(Q-\mathbb E_zQ_D=2T_z\). For two marks, clearing their original vacuum components is equivalent to successive rooted clearings, skipping the second query if its root was removed. Thus the clearing operators commute on this observable, and inclusion–exclusion gives

\[
2T_{zw}
=Q-\mathbb E_zQ_D-\mathbb E_wQ_D
+\mathbb E_{\{z,w\}}Q_D.
\tag{A3}
\]

Equivalently,

\[
T_{zw}^{V}
=T_w^{V}-\mathbb E_zT_w^{V\setminus C_z},
\tag{A4}
\]

with the last occupation mass zero when \(w\) was removed. These are identities for the four-source collision component. The earlier two-hit identity for one source pair cannot be inserted with an arbitrary collision-event multiplier as a substitute for (A2).

## Marking and slab estimate

Independently mark \(z\in B\) with probability \(1-e^{-t\lambda_z}\), then perform the same complete vacuum clearing. Conditional on a collision component, the mark-avoidance probability factors. Averaging (A2) gives

\[
\boxed{
\mathbb E_{\mathrm{mark},\,00}Q_D
=Q\,\mathbb E_{\mathrm{coll}}
\exp\!\left(-t\sum_{z\in C\cap B}\lambda_z\right).
}
\tag{A5}
\]

Take a nearest-neighbor cubic free box and a slab consisting of \(\ell\) consecutive full cross sections. Suppose at least two of the four source supports lie entirely on opposite sides, and every source support avoids the slab. Every allowed all-connected source component crosses all \(\ell\) levels, so \(M_B=|C\cap B|\ge\ell\) deterministically. Uniform rate \(\lambda\ge0\) therefore proves

\[
\boxed{
\mathbb E_{\mathrm{mark},\,00}Q_D
\le e^{-t\lambda\ell}Q.
}
\tag{A6}
\]

This is an actual relative contraction with no assumed lower amplitude for \(Q\). No independent-source smearing has been replaced by a repeated observable. Even current parity does not improve the displayed \(\ell\) to \(2\ell\): double occupancies can cross a level through one physical vertex.

## Exhaustion and scope

Fix the source scale, source weights, slab levels, \(t\), and \(\lambda\) before exhausting the free outer box. Apply (A6) in every outer box, using its full cross sections. The original finite-source fourth cumulant converges to its critical free-state value. Hence

\[
\limsup_{\Lambda\uparrow\mathbb Z^3}
\mathbb E_{\mathrm{mark},\,00}^{\Lambda}
Q_{D_\Lambda}^{\Lambda}
\le e^{-t\lambda\ell}Q^{\mathrm{crit}}.
\tag{A7}
\]

This passage needs no limiting law for the random deleted graph or a nonlocal current event. The cleared set and mark set may grow with the outer box; (A7) is deliberately a limsup estimate for their finite-box expectations.

The full cross section is essential. A compact plane patch or a compact source-free hub region need not meet every connecting component, because paths may detour around it. Full-slab marking has an expected mark count that grows with the outer cross section; the proof supplies no finite-cost clearing theorem. A relative estimate for escape of the collision-conditioned component would be needed to replace the slab by a compact patch. Absolute two-hit diagram tails do not cancel its fourth-cumulant normalizer.

The two-point deletion-loss product used in the cluster-gluing note is nonnegative by GKS. Pathwise nonnegativity of the corresponding four-point deficit change under an arbitrary realized deletion has not been established here. It is unnecessary for (A2)–(A7), which use the positive all-connected current representation before averaging.

## Dependency check

Selective read-only checks at the stated version covered the original pair-law two-hit identity (43)–(45) in [plane-vacuum-clearing.md](../../critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing.md#two-hit-identity-and-translated-plane-contact-modulus), its corresponding [independent review](../../critical-3d-ising-conformal-limit-2/msg/plane-vacuum-clearing-review.md#translated-plane-modulus-supplement-2026-10-08), and the reviewed scope of the selected-scale plane-contact theorem. Those sources establish the pair-law identity and its restrictions; they are not being cited as a prior statement of (A2). No novelty claim follows from this selective search.

No old finite checker, current simulation, or numerical critical exponent was used. Only this new own-unit review was written.

## Final-file check

The audited main-file version including the mixed covariance-loss supplement (7a)–(7c) and its critical passage (14) has SHA-256 `010f5e075989e12597f7e744a8dcadda477d4cb02ca5b52e6d84f28a81493929`. Later component-escape and thermal-contact backlinks change only the scope discussion. Their new limiting-law and compact-contact assertions are proved and reviewed separately in [collision-component-escape.md](../work/collision-component-escape.md) and [fourth-monotone-contact.md](fourth-monotone-contact.md). The formulas audited here are unchanged.

The intrinsic activity in the main manuscript retains marked physical locations when source parity cancels; in particular, a singleton supports the four-coincident-mark case. The complement partition factor and coefficient two match (A1). The full-record interchange in its (5) is one-to-one, includes isolated marks, and keeps both current colors. Its (7) has no missing factor two.

The exponential clocks are independent of the current record. Revealing complete components in clock order leaves fresh double-vacuum currents on the actual induced remainder, including when a later clock is skipped. Differentiating the finite sum in its (8) proves complete monotonicity and both derivative identities in (10), including the diagonal \(z=w\).

The rate \(1/\ell\) specialization gives exactly the factor \(e^{-t}\). Its critical passage keeps the original four smooth weights and slab fixed before the exterior limit and uses only the convergence of the original finite-source cumulant. The manuscript explicitly retains the growing transverse mark set and avoids a compact-cost or nonzero-amplitude conclusion. No unresolved issue remains in the stated result.

## Mixed covariance-loss identity

The following additional finite consequence was independently reconstructed from (A2), before reading an appended author proof. It passes with coefficient one in front of the occupation mass and with all four source sums independent.

For one double-vacuum root deletion \(z\), put \(C_{ij}=\langle M_iM_j\rangle\), \(\Delta C_{ij}=C_{ij}-C_{ij}'\), \(F_i=\langle M_i\sigma_z\rangle\), and \(q_{\widehat i}=-\kappa((M_j)_{j\ne i},\sigma_z)\). Then

\[
\boxed{
\sum_{ij\mid k\ell}\mathbb E_z[\Delta C_{ij}\Delta C_{k\ell}]
=\frac12\sum_{i=1}^4F_iq_{\widehat i}-\mathcal T_z.
}
\tag{A8}
\]

To check the constants, set

\[
A=\sum_{ij\mid k\ell}(C_{ij}F_kF_\ell+C_{k\ell}F_iF_j),
\quad
\mathcal R=\sum_{ij\mid k\ell}\mathbb E_z[\Delta C_{ij}\Delta C_{k\ell}],
\quad
L=\langle M_1M_2M_3M_4\rangle-
\mathbb E_z\langle M_1'M_2'M_3'M_4'\rangle.
\]

The pair clearing identity gives \(\mathbb E_z\Delta C_{ij}=F_iF_j\). Expanding \(Q-\mathbb E_zQ'\) therefore yields \(2\mathcal T_z=A-\mathcal R-L\).

For a fixed source tuple, let \(N_z\) count the source occurrences in the total-current component of \(z\). Component parity gives \(N_z\in\{0,2,4\}\), and

\[
N_z=2\mathbf1_{\{N_z>0\}}+2\mathbf1_{\{N_z=4\}}.
\]

Switching each occurrence separately and then smearing proves

\[
\sum_iF_i\left\langle\sigma_z\prod_{j\ne i}M_j\right\rangle
=2L+2\mathcal T_z.
\tag{A9}
\]

This remains valid when labels repeat or equal \(z\). A deleted marked occurrence contributes zero through the retained zero-extension convention even when its parity source cancels. Thus \(L\) records hitting a physical source mark, not merely hitting the odd-parity source set.

The moment–cumulant expansion of each four-entry moment on the left of (A9) gives \(2A-\sum_iF_iq_{\widehat i}\): each term \(C_{ij}F_kF_\ell\) occurs twice. Consequently \(L=A-\frac12\sum_iF_iq_{\widehat i}-\mathcal T_z\). Substitution into the preceding deficit-loss expansion proves (A8).

GKS and nonnegative unchanged source weights give \(\Delta C_{ij}\ge0\) for every realized deletion. Hence

\[
\boxed{2\mathcal T_z\le\sum_iF_iq_{\widehat i}.}
\tag{A10}
\]

Together with the retained one-hub lower comparison \(\max_iF_iq_{\widehat i}\le2\mathcal T_z\), this identifies \(2\mathcal T_z\) between the maximum and the sum of these four quantities, whose ratio is at most four. Summing over any deterministic compact hub window is valid, including a window disjoint from the source supports. The upper side contains only original finite-source spin moments, so fixed-window free-box passage requires only their local convergence and yields a limsup occupation bound.
