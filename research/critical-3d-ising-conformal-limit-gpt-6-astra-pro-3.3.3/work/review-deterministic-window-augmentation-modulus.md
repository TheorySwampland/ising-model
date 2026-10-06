# Independent review of the deterministic-window augmentation modulus

Date: 2026-10-06. **Verdict: accepted as stated.** I read the complete frozen author note, independently checked the finite current identities and the critical passage, and verified the relevant primary-source hypotheses. The window compensation, mixed-domain minorization, vacuum-color score identity, and normalized two-root covariance sum are correct. The conclusion controls augmentation and the vacuum-color score; it does not control the sourced-color score needed for a general odd-root translation modulus.

The exact reviewed object is [deterministic-window-augmentation-modulus.md](deterministic-window-augmentation-modulus.md):

| Property | Frozen value |
| --- | --- |
| Bytes | 21938 |
| SHA256 | `4ad2fd98a452196d1b1aab74090b904edd6e0c92fb0555ce8f01af839fb93ee8` |
| Git blob | `1efb621ca0784cdb0f973642da39c394a940b3ff` |

The author note was not edited. No checker, simulation, graph enumeration, or new numerical test was run for this review. In particular, the minorization below has an independent exterior-parity/GKS proof; it is not being accepted solely because the investigator who supplied the mixed-domain switch checked it again.

## 1. The finite window compensation counts each port once

Use the author's notation: \(B=\{u,w\}\), \(A_w=\{w\}\cup P\), \(Q_w=\mu_0\otimes\mu_{A_w}\), \(g=G_{uw}(G)>0\), and \(W\supset B\) disjoint from the odd port set \(P\). For a component record avoiding \(B\), write

\[
d(S)=1-\frac{G_{uw}(G\setminus S)}g\in[0,1].
\]

The exact transport proof gives

\[
\alpha_u=E_{Q_w}M_u+
\sum_{p\in P}\sum_{\substack{S\ni p\\S\cap B=\varnothing}}
Q_w(C_p=S)d(S).
\tag{R1}
\]

I checked the source overlap in the component factorization used for this identity. The first current has sources \(A_w\), which may meet the recorded component \(S\), while the second current is changed from vacuum to \(B\). When \(S\cap B=\varnothing\), the constrained first-current inside factor and the entire first-current outside partition function are common to the two laws. They cancel without requiring \(S\cap A_w=\varnothing\). The remaining ratio is exactly \(G_{uw}(G\setminus S)/g\), with no extra \(f_w\) factor.

Partition the sum in (R1) according to whether \(S\) avoids or meets \(W\). The first part is the author's \(\mathcal V_W\). The unweighted count in the second part is exactly \(M_W-M_u\): it counts nonroot port components meeting \(W\), except the possible component containing \(u\). This is a sum over ports, so a component carrying several ports contributes its number of ports once, and repeated visits to \(W\) do not multiply that contribution. Therefore

\[
\begin{aligned}
\alpha_u-\mathcal V_W
&=E M_u+
\sum_{p\in P}\sum_{\substack{S\ni p,\ S\cap W\ne\varnothing\\S\cap B=\varnothing}}
Q_w(C_p=S)d(S),\\
0\le\alpha_u-\mathcal V_W
&\le E M_u+E(M_W-M_u)=E M_W.
\end{aligned}
\tag{R2}
\]

This verifies the compensation in author Eq. (10). In particular, there is no additional \(E M_u\) to pay after \(E M_W\) has been introduced.

For \(S\cap W=\varnothing\), the deleted graph retains the induced graph on \(W\). GKS gives \(G_{uw}(G\setminus S)\ge G_{uw}(W)\). The number of ports in components avoiding \(W\) is \(k-\widehat K_W\), so

\[
0\le\mathcal V_W
\le b_W(G)(k-E\widehat K_W)
\le(k-1)b_W(G).
\tag{R3}
\]

Here \(\widehat K_W=K_w+M_W\ge1\) under \(Q_w\). Its exterior measurability follows by stopping any port-to-\(W\) path at its first visit to \(W\); all edges before and including that visit lie outside \(E(W)\). Crossing edges must be retained, as they are in the note. At \(k=1\), the source current itself connects the only port to \(w\), so \(M_W=\alpha_u=\mathcal V_W=0\), consistently with all displayed bounds.

## 2. An independent exterior-parity proof of the full measure minorization

This section proves author Eq. (25), including its general-even-source extension, directly from finite spin GKS. It does not assume a source-conditioned stochastic domination.

Let \(B\subset W\subset V(G)\) be even, with \(Z_B(G)>0\), and let

\[
H=E(G)\setminus E(W).
\]

Fix the entire exterior current \(m\in\mathbb N^H\). If \(\partial m\) contains a vertex outside \(W\), then this exterior configuration is inadmissible under both \(\mu_{B,G}\) and \(\mu_{0,G}\), since internal edges cannot change the source parity at that vertex. Otherwise put

\[
T=\partial m\cap W.
\]

The handshaking parity identity makes \(T\) even. Completing the current inside \(W\) requires sources \(B\mathbin\triangle T\) under \(\mu_{B,G}\), and \(T\) under \(\mu_{0,G}\). Thus the two exact exterior atom probabilities are

\[
\begin{aligned}
p_B(m)&=\frac{w_H(m)Z_{B\triangle T}(W)}{Z_B(G)},\\
p_0(m)&=\frac{w_H(m)Z_T(W)}{Z_0(G)}.
\end{aligned}
\tag{R4}
\]

GKS on the induced zero-field ferromagnet \(W\), applied to \(\sigma_B\) and \(\sigma_T\), gives

\[
Z_{B\triangle T}(W)Z_0(W)\ge Z_B(W)Z_T(W).
\tag{R5}
\]

The symmetric difference in (R5) is essential when \(B,T\) overlap. Define

\[
c_B(W,G)=\frac{g_B(W)}{g_B(G)}
=\frac{Z_B(W)Z_0(G)}{Z_0(W)Z_B(G)}\in[0,1].
\]

Equations (R4)–(R5) yield the explicit nonnegative difference

\[
\boxed{
p_B(m)-c_B(W,G)p_0(m)
=\frac{w_H(m)}{Z_B(G)Z_0(W)}
\left[Z_{B\triangle T}(W)Z_0(W)-Z_B(W)Z_T(W)\right]
\ge0.
}
\tag{R6}
\]

This multiplicative form covers zero \(Z_T(W)\), disconnected induced \(W\), and zero \(Z_B(W)\). No division by the probability of an impossible exterior record is used. If \(B=\varnothing\), the coefficient is one and the two laws agree. If \(g_B(W)=0\), the coefficient is zero and only the trivial minorization remains.

The finite graph has countably many exterior current configurations. Summing (R6) over any subset proves the full exterior measure inequality

\[
\mu_{B,G}|_H\ge c_B(W,G)\mu_{0,G}|_H.
\]

The measure difference has mass \(1-c_B\). When this mass is positive, normalize it to a probability measure \(\nu\), obtaining

\[
\mu_{B,G}|_H
=c_B\mu_{0,G}|_H+(1-c_B)\nu.
\]

Consequently

\[
\|\mu_{B,G}|_H-\mu_{0,G}|_H\|_{\rm TV}
\le1-c_B
\]

with \(\mathrm{TV}=\sup_A|\mu(A)-\nu(A)|\), exactly the convention used in the author note. There is no factor two. For the pair \(B=\{u,w\}\), this is \(b_W(G)\).

## 3. Independent check of mixed-domain switching and its infinite-volume use

The current proof in author Eqs. (23)–(24) is also correct. More generally, let \(\mathcal E_B\) be the event that the restriction of the two-current total to \(E(W)\) supports a subcurrent with boundary \(B\). For a bounded function \(F\) of the large current on \(H\), the full unnormalized identity is

\[
\begin{aligned}
&Z_B(G)Z_0(W)
E_{\mu_{B,G}\otimes\mu_{0,W}}[F\mathbf1_{\mathcal E_B}]\\
&\qquad=
Z_0(G)Z_B(W)
E_{\mu_{0,G}\otimes\mu_{B,W}}F.
\end{aligned}
\tag{R7}
\]

To check it, condition on the exterior large-current counts and on the inside uncolored multigraph, with labeled units on each edge. On \(\mathcal E_B\), select an inside supported subcurrent of boundary \(B\) by a rule depending only on that fixed multigraph, and exchange its colors. This toggles \(B\) in both colors, leaves every exterior count unchanged, and preserves the binomial multiplicities of the factorial weights. On the right, the small \(B\)-current already supplies such a subcurrent, so the event is automatic. This proves the identity with the displayed two partition factors on each side.

For a pair, \(\mathcal E_B\) is the connection event inside \(W\). For a general even \(B\), it means that each inside support component contains an even number of \(B\)-vertices; it does not require every vertex of \(B\) to lie in one component. Pairing the \(B\)-vertices separately within each component proves the equivalence with a supported \(B\)-subcurrent. The author uses the correct general event.

Since \(F\) ignores the small current, its expectation on the right of (R7) is \(E_{\mu_{0,G}}F\). Dividing the identity gives coefficient \(c_B(W,G)\), agreeing with the independent calculation (R6). For \(F\ge0\), removing \(\mathbf1_{\mathcal E_B}\) proves the same measure minorization.

For a specified free-exhaustion current law, first apply the inequality to every bounded nonnegative function of finitely many exterior current coordinates. Fixed-source current convergence and convergence of \(g_B(G_L)\) pass the coefficient and both expectations to the limit. Positivity then extends from the cylinder algebra to the exterior sigma algebra: the signed measure \(\mu_{B,\infty}|_H-c_B(W,\infty)\mu_{0,\infty}|_H\) is nonnegative on the generating cylinder algebra, hence is a nonnegative measure. Its mass is still \(1-c_B(W,\infty)\). This gives the full exterior TV bound, not only finite-dimensional TV bounds. No component-finiteness assertion is needed for this step.

Adjoining the same independent current to both sides preserves the minorization on the ordered colored exterior. The sum map to the total-current exterior is measurable and contracts TV. This proves the claimed uniformity in the other current's admissible source set, even when that source set has remote marks outside \(W\).

For fixed finite \(B\), free exhaustion of \(W\) gives \(g_B(W)\uparrow g_B(\mathbb Z^3)\). Thus the exterior coefficient tends to one when this denominator is positive. This uses a fixed source set and the prescribed free state, not a uniform assertion over source sets escaping to infinity.

## 4. The critical augmentation modulus uses the correct order of limits

The author first fixes the roots and each finite port set, takes free-box exhaustion, and only then lets the ports escape. That order is appropriate for the current input already established in [source-multiplicity-response.md](source-multiplicity-response.md).

I reread its root-excluding switching proof and the boundary count. The exclusion of the distinguished root removes all nearby root-port pairs from the upper bound. Only remote port pairs remain. Summing over the inner boundary of a radius-\(R\) box gives

\[
E M_{\Lambda_R}\le C_\kappa\binom{k}{2}R^2(m-R)^{-\kappa},
\qquad0<\kappa<\tfrac13.
\]

The constants do not require a bound on the diameter of the port set or a preferred direction. This is the previously proved critical input, rather than a rate deduced from the new finite-volume comparison.

On the cubic graph, \(C_p=S\) for fixed finite \(S\) is a finite-coordinate event: internal support must be connected as required and every crossing edge must have zero total count. Fixed-source current convergence passes each such probability. Almost sure finiteness of the limiting marked components lets a finite family of such records carry arbitrarily large probability; bounded port counts then control the remaining tails. Deleted correlations are defined by monotone free exhaustion, so they converge separately on every fixed record. This verifies the passage of the positive component sums used in Eqs. (3)–(11).

The augmented total law requires no new theorem about three-current components. Finite switching identifies it with \(Q_u\) conditioned on \(u\leftrightarrow w\). Its normalizer is

\[
q_u=g\frac{f_w}{f_u}\ge g^2>0,
\]

where GKS gives \(f_w\ge gf_u\). The already justified marked-component passage therefore also passes the conditional total law and its bounded multiplicity. The author keeps this total-law statement separate from arbitrary colored observables.

For the fixed pair,

\[
b_R=1-\frac{G_{uw}(\Lambda_R,\mathrm{free})}{G_{uw}(\mathbb Z^3)}\downarrow0
\]

by GKS and the definition of the free state. No magnetization exponent or speed of this limit is required. Combining it with (R2)–(R3) gives the author's uniform bound

\[
\sup_{P\cap\Lambda_m=\varnothing,\ |P|=k}\alpha_u(P)
\le C_\kappa\binom{k}{2}R^2(m-R)^{-\kappa}+(k-1)b_R.
\]

The choice \(R=\lfloor m^{\kappa/4}\rfloor\) is valid for all sufficiently large \(m\), contains the fixed roots eventually, and makes the first term \(O_{\kappa,k}(m^{-\kappa/2})\). The second tends to zero without a polynomial assumption. The conditional optimization under \(b_R=O(R^{-\zeta})\) is also correct: \(R\asymp m^{\kappa/(2+\zeta)}\) gives exponent \(\kappa\zeta/(2+\zeta)\). The note accurately labels that rate conditional.

## 5. DSS is used on signed conditional fields, with the correct scope

I independently opened [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), checked its finite-graph setup, Theorem 1.1, Corollary 1.3, and the complete proof of that corollary in Section 3. The hypothesis permits arbitrary signed background fields. The corollary follows by applying the symmetric singleton increment and taking its derivative at zero, and states that the centered two-spin covariance is at most its zero-field value.

For an exterior spin configuration \(\eta\), the DLR field on \(W\) is \(h_x^\eta=\beta_c\sum_{y\notin W,\ y\sim x}\eta_y\). It can be signed. Spin monotonicity brackets the conditional means between the all-minus and all-plus values, while spin-flip symmetry identifies the two bounds in magnitude. Hence

\[
\begin{aligned}
\langle\sigma_u\sigma_w\rangle_{W,h^\eta}
&=\operatorname{Cov}_{W,h^\eta}(\sigma_u,\sigma_w)
+m_u(h^\eta)m_w(h^\eta)\\
&\le G_{uw}(W,\mathrm{free})+m_W^+(u)m_W^+(w).
\end{aligned}
\]

Averaging by DLR and using free-domain GKS for the opposite inequality proves Eq. (22). No sign is silently imposed on either conditional field or either conditional mean. GHS restricted to nonnegative fields would not suffice for this argument.

I also independently read [van Engelenburg–Garban–Panis–Severo, arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), Section 3.3, Lemma 3.3 and its complete proof, Eqs. (3.40)–(3.43), together with Theorem 1.12 and the paragraph following it. The version metadata confirms 16 December 2025. These passages already contain the corresponding boundary-magnetization-square control of a local wired/free FK edge difference and record the missing polynomial upper bound for the stated three-dimensional one-arm probabilities. The author attributes that mechanism correctly and imports no high-dimensional upper bound into dimension three.

The logical direction is also preserved: \(b_R\le m_R^+(u)m_R^+(w)/g\) supplies one sufficient route to a rate. A missing upper bound on its right side does not prove that every polynomial estimate for \(b_R\) is unavailable, impossible, or equivalent to that one-arm problem. The unconditional result here needs only the direct free-exhaustion limit \(b_R\to0\).

## 6. Vacuum-color score: normalization, color order, and the fixed-root conclusion

Let \(e=\{u,w\}\subset E(W)\), \(t=\tanh J_e>0\), and consider the ordered pair \((n_0,n_{A_w})\) under \(Q_w\). Conditional on the other counts of \(n_0\), its count at \(e\) has a prescribed parity. The even and odd count normalizers are \(\cosh J_e\) and \(\sinh J_e\). Multiplication by

\[
\Psi_e^0=t^{1-2(n_0(e)\bmod2)}
\]

replaces the old parity normalizer by the opposite one. Dividing by \(g=Z_{uw}(G)/Z_0(G)\), and then resampling the count from the opposite-parity factorial-weight law, produces the exact ordered law

\[
\mu_{\{u,w\}}\otimes\mu_{A_w}.
\]

In particular \(E\Psi_e^0=g\). This is a reweighted resampling kernel on full integer counts, not a deterministic toggle of the count or its support.

The distinction between that ordered law and \(\widetilde Q_w=\mu_{A_w}\otimes\mu_{\{u,w\}}\) has been handled correctly in the frozen note. Equation (28) is explicitly restricted to total-current exterior observables. Such an observable is unchanged by resampling \(e\subset E(W)\) and then exchanging the colors. For a colored observable, the note explicitly requires retaining the output order or exchanging the observable's color arguments. This resolves the earlier wording issue without changing the multiplicity argument.

For a bounded total-current exterior observable \(F\), the exact identity and the exterior TV estimate therefore give

\[
\operatorname{Cov}_{Q_w}(\Psi_e^0,F)
=g(E_{\widetilde Q_w}F-E_{Q_w}F),
\qquad
|\operatorname{Cov}_{Q_w}(\Psi_e^0,F)|
\le gb_W\operatorname{osc}(F).
\tag{R8}
\]

The sign for \(F=\widehat K_W\) needs more than TV or \(\alpha_u\ge0\). The separate component-record proof with target \(W\supset\{u,w\}\) supplies it. Miss records are exactly \(C_p=S\) avoiding \(W\), and their probability ratio under augmentation is \(G_{uw}(G\setminus S)/g\). Thus

\[
\frac{\operatorname{Cov}_{Q_w}(\Psi_e^0,\widehat K_W)}g
=\mathcal V_W\in[0,(k-E\widehat K_W)b_W],
\]

with precisely the same \(\mathcal V_W\) as in the window split. This verifies both the sign and the sharper coefficient in Eq. (29).

Finally, \(\widehat K_W=K_w+M_W\), and the centered score has absolute value at most \(\operatorname{osc}(\Psi_e^0)=t^{-1}-t\). Since \(M_W\ge0\),

\[
|\operatorname{Cov}(\Psi_e^0,M_W)|
\le(t^{-1}-t)E M_W.
\]

Together with (R3), this proves the claimed fixed-root estimate

\[
|\operatorname{Cov}_{Q_w}(\Psi_e^0,K_w)|
\le g(k-1)b_R+(t^{-1}-t)C_\kappa\binom{k}{2}R^2(m-R)^{-\kappa}
\longrightarrow0
\]

uniformly for fixed \(k\) and escaping ports. The score and root are fixed; only the auxiliary window grows. For a fixed exterior window \(W_0\), the identity \(\widehat K_{W_0}=K_w+M_{W_0}\) adds a nonroot error already controlled by the existing theorem, proving the further fixed-window statement as well.

## 7. The remaining source-translation normalization is not removed

With \(I_u=\mathbf1_{\{u\leftrightarrow w\}}\) under \(Q_u\), subtracting a constant from \(K_u\) does not affect covariance. Hence

\[
\frac{\delta_u}{q_u}
=E_{Q_u}[K_u\mid I_u=1]-\Omega_u
=\Omega_w-\Omega_u+\alpha_u.
\]

The conditional expectation is the augmented multiplicity by the exact total-law switch. Interchanging \(u,w\) cancels the two multiplicity differences and gives

\[
\frac{\delta_u}{q_u}+\frac{\delta_w}{q_w}
=\alpha_u+\alpha_w=o(1).
\]

The denominators obey \(q_u,q_w\ge g^2>0\). This is an actual uniform cancellation for the sum under two specified source laws. It supplies no sign for either summand and does not bound either one separately. In particular, a connection between two neighboring vertices remains a total-current connection event; paths contributing to it may leave every fixed local edge neighborhood.

The sourced-color parity insertion has mean \(f_w/f_u\), not \(g\). The corresponding mixed-domain switch has coefficient

\[
\gamma_u(W)=G_{uw}(W)\frac{f_w}{f_u},
\qquad
\gamma_w(W)=G_{uw}(W)\frac{f_u}{f_w}.
\]

As a normalization check, \(\gamma_u(W)\gamma_w(W)=G_{uw}(W)^2\to g^2<1\) for distinct fixed roots at finite coupling. These particular two minorization coefficients cannot both approach one. This does not refute a stronger exterior comparison from another argument; it verifies that the vacuum comparison proved here does not itself establish it. The note correctly retains the sourced-color covariance as the remaining input in the general odd-root translation problem.

## 8. Review conclusion

The new unconditional conclusions are the uniform augmentation modulus, the source-pair-versus-vacuum exterior minorization, the vacuum-score covariance bounds, and the sum of the two normalized rooted connection covariances. Their critical use is based on the previously proved nonroot escape estimate and the actual fixed-pair free-exhaustion budget. The signed-field DSS comparison is valid and correctly attributed; it is not needed to assume a new critical exponent.

All finite normalizers, source positions, general-even-source events, and color orders checked above agree with the frozen author text. The stated gaps remain distinct: an individual sourced-score estimate, a quantitative odd-source translation modulus, and the full matching-reflection inequality are not consequences asserted by this note. No amendment of the reviewed file is required.
