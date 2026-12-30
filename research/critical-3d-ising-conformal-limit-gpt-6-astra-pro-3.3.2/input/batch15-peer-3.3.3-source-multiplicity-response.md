# Source multiplicity: nonroot escape, exterior localization, and a bounded local response

Written 2026-10-06. This continues [the odd-port obstruction](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/odd-port-ratio-obstruction.md) and the direct source-switching coupling. The new quantitative estimate concerns remote-source components that avoid the distinguished root. Their contribution near a moved source is bounded by the established two-point bridge modulus, even though the current itself has one nearby source. Counting the ports that reach the window in the exterior graph gives one explicit exterior observable, common to both moved-source laws, which differs from each root multiplicity by exactly its nonroot contribution. A source move then has an exact bounded local-score/exterior-observable covariance formula with a quantitative remainder.

The remaining local-score/exterior-multiplicity covariance is not estimated here. The results do not establish a quantitative modulus for the full odd-source ratio, a conformal Ward cancellation, or any of the original scaling-limit conclusions. The common-ensemble formula below also shows explicitly where a tempting normalization loses its apparent gain. All finite identities have complete current weights; no count cutoff is used.

## 1. Setup, inputs, and prior qualitative results

Initially let \(G=(V,E)\) be a finite connected graph with strictly positive ferromagnetic couplings \(J_e\), zero field and free boundary. Write

\[
w(n)=\prod_e\frac{J_e^{n_e}}{n_e!},\qquad
Z_A=\sum_{\partial n=A}w(n),\qquad
g_A=Z_A/Z_\varnothing,\qquad G_{ab}=g_{\{a,b\}}.
\tag{1}
\]

For even \(A\), let \(\mu_A\) denote the normalized current law, \(Q_A=\mu_\varnothing\otimes\mu_A\), and \(\nu_A\) the law of \(N=n_0+n_A\). Connections and components refer to the positive support of the actual integer total current. Fix an odd finite set \(P\) of cardinality \(k\), a root \(x\notin P\), and set

\[
A_x=\{x\}\cup P,\qquad f_x=g_{A_x},\qquad
K_x(N)=|P\cap C_x(N)|,\qquad
\Omega_x=E_{\nu_{A_x}}K_x.
\tag{2}
\]

Every component contains an even number of \(A_x\)-sources. Thus \(K_x\) is odd and lies in \([1,k]\). The already established switching identity gives

\[
\Omega_x=\frac{1}{f_x}\sum_{p\in P}G_{xp}g_{P\setminus\{p\}}.
\tag{3}
\]

For a point \(z\notin A_x\), define the nonroot multiplicity

\[
M_z^{x,P}(N)=|P\cap C_z(N)|\,\mathbf1_{\{x\notin C_z(N)\}}.
\tag{4}
\]

It is zero, or an even integer at least two. It is not the number of remote ports in the root component. Set

\[
\omega_{st}(A_x)=\frac{G_{st}g_{A_x\setminus\{s,t\}}}{f_x}\in[0,1],
\qquad
q_z^{st}=\frac{G_{zs}G_{zt}}{G_{st}},\qquad \{s,t\}\subset P.
\tag{5}
\]

The positivity, upper bound, and current interpretation of \(\omega_{st}\) are the same switching/GKS calculation as in [the multiple-source note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/multiple-remote-source-records.md). The switching statement used throughout is [Panis, arXiv:2406.15243v1, Lemma 2.3, equation (2.4)](https://arxiv.org/html/2406.15243v1#S2.SS1). Finite-source free-current convergence, the infinite switching passage, and absence of infinite two-current components in the specified critical state are the inputs audited in [the annealed note, §3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md). The model-specific quantitative input is [adaptive spectral regularity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/adaptive-spectral-regularity.md): for every fixed \(0<\kappa<1/3\),

\[
q_z^{st}\le C_\kappa
\min\{\|z-s\|_\infty,\|z-t\|_\infty\}^{-\kappa}
\tag{6}
\]

in the actual critical nearest-neighbor free state on \(\mathbb Z^3\).

The older [fixed local odd projection proof](https://github.com/TheorySwampland/ising-model/blob/34b8d2798df2fc0e76a1961bcbd2bb21b590bdf3/research/critical-3d-ising-conformal-limit/work/local-odd-projection.md) was read completely at blob `40cf3fb0a2a7ea00f7eb6ac4f6a7415c2bc98bdd`. It already gives direction-independent qualitative projection for fixed local odd observables and two translated fixed local groups, using bounded parity insertions and Panis mixing. The [annealed note](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/annealed-domain-mixing.md) already gives qualitative four-point continuity when one fixed local source is moved and the other three escape, without assuming those three remain in a fixed-diameter group. Equation (3) and pair regularity therefore already imply qualitative continuity of \(\Omega\) in that three-port geometry. Neither conclusion is claimed anew here. The additional content below is the quantitative nonroot estimate, its exterior localization, and the resulting bounded-score decomposition.

## 2. A root-excluding switching estimate

**Theorem 1.** For \(z\notin A_x\),

\[
\boxed{
E_{\nu_{A_x}}M_z^{x,P}
\le 2\sum_{\{s,t\}\subset P}\omega_{st}(A_x)q_z^{st},
\qquad
\nu_{A_x}(M_z^{x,P}>0)
\le\sum_{\{s,t\}\subset P}\omega_{st}(A_x)q_z^{st}.
}
\tag{7}
\]

In contrast to the source-hit estimate without root exclusion, the right side contains no pair \(\{x,p\}\). This is the point that makes (6) useful when \(z\) is a neighbor of \(x\).

**Proof.** Fix \(s\in P\), and put

\[
E_s=(A_x\setminus\{s\})\cup\{z\}.
\]

Switch \(z,s\) between the two currents. The total-current event is unchanged, and the first current in the resulting sector has sources \(z,s\), hence connects these vertices. Keeping the partition functions gives the exact identity

\[
\begin{aligned}
\nu_{A_x}(z\leftrightarrow s,\ z\not\leftrightarrow x)
&=\frac{Z_{zs}Z_{E_s}}{Z_\varnothing Z_{A_x}}
Q^{zs,E_s}(z\not\leftrightarrow x)\\
&=\frac{G_{zs}g_{E_s}}{f_x}
Q^{zs,E_s}(z\not\leftrightarrow x).
\end{aligned}
\tag{8}
\]

If the union of the two currents in the last expression does not connect \(z\) to \(x\), then the component of \(z\) in its second, single current also avoids \(x\). This single current has sources \(E_s\), which include \(z,x\). Its \(z\)-component must contain another source, and, because it avoids \(x\), at least one such source belongs to \(P\setminus\{s\}\). Consequently

\[
\begin{aligned}
Q^{zs,E_s}(z\not\leftrightarrow x)
&\le\sum_{t\in P\setminus\{s\}}
\mu_{E_s}(z\leftrightarrow t)\\
&\le\sum_{t\in P\setminus\{s\}}
Q^{\varnothing,E_s}(z\leftrightarrow t)\\
&=\sum_{t\in P\setminus\{s\}}
\frac{G_{zt}g_{A_x\setminus\{s,t\}}}{g_{E_s}}.
\end{aligned}
\tag{9}
\]

The second line adds a fresh independent vacuum current to a single-current connection event, which can only increase its probability. The last line is another standard switching identity. This argument does **not** drop the other sourced current from an arbitrary union-connection event. It is the exclusion of \(x\) in the single-current component that removes the otherwise present \(t=x\) term.

Multiplying (9) by the factor in (8) gives

\[
\nu_{A_x}(z\leftrightarrow s,\ z\not\leftrightarrow x)
\le\sum_{t\in P\setminus\{s\}}
\frac{G_{zs}G_{zt}g_{A_x\setminus\{s,t\}}}{f_x}.
\tag{10}
\]

Sum over \(s\in P\). The left side is \(E M_z^{x,P}\); each unordered pair is counted twice on the right. This proves the first assertion of (7). Since a nonzero \(M_z^{x,P}\) is at least two, the second follows. For \(k=1\), (9) is an empty sum, and the claimed nonroot multiplicity is identically zero. \(\square\)

### Boundary version

Let \(W\subset V\) contain \(x\) and avoid \(P\), and let \(\partial_{\rm in}W\) be its inner vertex boundary. Define

\[
M_W^{x,P}(N)=
\sum_{\substack{C\text{ a component of }N\\x\notin C,\ C\cap W\ne\varnothing}}
|C\cap P|.
\tag{11}
\]

Each component contributes its port count once, even if it visits several boundary vertices. A path from a port outside \(W\) into \(W\) visits \(\partial_{\rm in}W\). Thus

\[
M_W^{x,P}\le
\sum_{z\in\partial_{\rm in}W\setminus\{x\}}M_z^{x,P},
\]

where multiple boundary visits merely overcount. Hence

\[
\boxed{
E_{\nu_{A_x}}M_W^{x,P}
\le 2\sum_{z\in\partial_{\rm in}W\setminus\{x\}}
\sum_{\{s,t\}\subset P}\omega_{st}(A_x)q_z^{st}.
}
\tag{12}
\]

An analogous bound without the leading factor two holds for the probability that at least one such nonroot source component meets \(W\). If the root itself belongs to the boundary, it contributes zero to (11) and is omitted from the sum, so every remaining \(z\) satisfies the hypothesis of Theorem 1.

### Actual critical passage and rate

For each fixed finite source set in (8)–(10), all relevant two-current components are almost surely finite in the prescribed critical state. To pass a connection or an exclusion event through finite free boxes, first restrict all components meeting the finitely many marked vertices to fixed finite candidate sets. Their internal connectivity and zero crossing edges are finite-coordinate events. Finite switching identities on these events pass through exhaustion. Summing over finite candidate component sets is justified by almost sure finiteness. The single-current source-parity argument in (9) also applies, since a single-current component is contained in the corresponding finite two-current component. This proves (7)–(12) in the infinite law without a uniform estimate on a growing cluster or a formal infinite product of partitions.

Let \(W=\Lambda_R\), contain the root, and suppose every port lies outside \(\Lambda_L\), \(L>R\). Equations (6), (12), and \(\omega_{st}\le1\) give

\[
E M_W^{x,P}
\le C_\kappa R^2\binom{k}{2}(L-R)^{-\kappa}.
\tag{13}
\]

This is uniform in the mutual distances and directions of the ports. Every set \(P\) is finite; a growing cardinality is permitted only with the displayed budget. For one neighboring observation point outside \(A_x\), the corresponding error is \(C_\kappa\binom{k}{2}m^{-\kappa}\), where \(m\) is its distance from \(P\).

## 3. Deterministic multiplicity stability and its coupling consequence

**Lemma 2.** Let \(N,N'\) be two finite current configurations with source sets \(A_u=\{u\}\cup P\) and \(A_v=\{v\}\cup P\). Suppose \(u,v\in W\), \(W\cap P=\varnothing\), and their supports agree on every edge not wholly contained in \(W\). Then

\[
\boxed{
|K_u(N)-K_v(N')|
\le M_W^{u,P}(N)+M_W^{v,P}(N').
}
\tag{14}
\]

In particular, the two multiplicities agree if both nonroot terms vanish. No upper bound on the size or radius of either root component is required.

**Proof.** Suppose \(p\in P\) belongs to the root component of \(N\), but not to the root component of \(N'\). Along a path from \(p\) to \(u\) in \(N\), stop at the first vertex of \(W\). Every edge in this initial segment is not wholly inside \(W\), so the segment is also present in \(N'\). The component of \(p\) in \(N'\) therefore meets \(W\) and avoids \(v\); its ports are included in \(M_W^{v,P}(N')\). The reverse difference of the two root port sets is included in \(M_W^{u,P}(N)\). The absolute difference of their cardinalities is at most the size of their symmetric difference, which proves (14). The same path proof applies to infinite configurations whenever the stated root components and multiplicities are defined; for the actual finite-source laws they are almost surely finite. \(\square\)

Let

\[
\delta_W=\|\nu_{A_u}|_{E\setminus E(W)}
-\nu_{A_v}|_{E\setminus E(W)}\|_{\rm TV},
\tag{15}
\]

with \(\mathrm{TV}=\sup_F|\mu(F)-\nu(F)|\). A maximal coupling of these exterior **total-current** marginals, extended with their regular conditional interior laws, agrees there with probability \(1-\delta_W\). On agreement apply (14); on failure use \(|K_u-K_v|\le k-1\). Therefore

\[
\boxed{
|\Omega_u-\Omega_v|
\le (k-1)\delta_W+
E_{\nu_{A_u}}M_W^{u,P}+E_{\nu_{A_v}}M_W^{v,P}.
}
\tag{16}
\]

Any explicitly constructed dependent coupling gives the same bound with its exterior failure probability in place of \(\delta_W\). The total-current requirement is weaker than agreement of both colored currents or of the entire root component. For the critical geometry of (13), its two nonroot errors are already \(O_\kappa(R^2 k^2(L-R)^{-\kappa})\). No bound on the remaining \(\delta_W\) is proved here. In particular, this maximal-coupling argument does not construct a new mixing theorem or replace its needed estimate by mere existence of a coupling.

## 4. An explicit common exterior observable

Delete the edges wholly inside \(W\), retaining all crossing edges. Define

\[
\widehat K_W(N)=
\bigl|\{p\in P:\ p\leftrightarrow W
\text{ using only edges of }E\setminus E(W)\}\bigr|.
\tag{17a}
\]

Equivalently, wire all vertices of \(W\) after deleting its internal edges and count the ports in the wired component. This function depends only on the exterior positive support. It uses \(P,W\) and the total current, and does not select a root inside \(W\).

**Theorem 3.** For every total-current configuration with source set \(A_x\), \(x\in W\), \(P\cap W=\varnothing\),

\[
\boxed{
\widehat K_W=K_x+M_W^{x,P}.
}
\tag{17b}
\]

In particular, under either moved-source law the same exterior function lies in \([1,k]\), takes odd values, and satisfies

\[
\boxed{
E_{\nu_{A_x}}|K_x-\widehat K_W|
=E_{\nu_{A_x}}M_W^{x,P}
\le2\sum_{z\in\partial_{\rm in}W\setminus\{x\}}
\sum_{\{s,t\}\subset P}\omega_{st}(A_x)q_z^{st}.
}
\tag{17c}
\]

**Proof.** A port is counted by \(\widehat K_W\) exactly when its full-current component meets \(W\). One implication is immediate. For the other, stop a port-to-\(W\) path at its first entrance; that segment contains no internal edge of \(W\). The components meeting \(W\) consist of the root component, contributing \(K_x\), and the other components, contributing exactly (11). These port sets are disjoint. Equation (17b), followed by (12), proves (17c). No random conditional reconstruction or comparison of different source laws is used. \(\square\)

This explicit wired-exterior version was identified in the root investigator's independent review of the earlier conditional-resampling argument. It both improves the error constant and gives the same concrete observable for \(u\) and \(v\), which is the essential feature in §6.

### The entire port partition

Let \(\Pi_P(N)\) be the partition of \(P\) by full-current components. Let \(\widehat\Pi_{P,W}(N)\) be its counterpart after retaining only exterior edges and wiring \(W\). Then, for each configuration,

\[
\boxed{
\Pi_P(N)\ne\widehat\Pi_{P,W}(N)
\quad\Longleftrightarrow\quad M_W^{x,P}(N)>0.
}
\tag{17d}
\]

Indeed, a full component that avoids \(W\) is unchanged. All ports of any full component meeting \(W\) reach the wired vertex by first-entry exterior paths. Thus wiring merely merges the port blocks of all components meeting \(W\). The root component contributes a nonempty block because \(K_x\ge1\), so this merge changes the partition exactly when some nonroot component contributes another port block. This proves (17d), including both directions. Consequently this explicit coupling of the two partitions gives

\[
\|\mathcal L_{\nu_{A_x}}(\Pi_P)
-\mathcal L_{\nu_{A_x}}(\widehat\Pi_{P,W})\|_{\rm TV}
\le \nu_{A_x}(M_W^{x,P}>0)
\le\sum_{z\in\partial_{\rm in}W\setminus\{x\}}
\sum_{\{s,t\}\subset P}\omega_{st}(A_x)q_z^{st}.
\tag{17e}
\]

For three ports, the all-four-source connection event is \(\{K_x=3\}\), and \(M_W\) can only be zero or two. Here there is the sharper pointwise relation

\[
\mathbf1_{\{\widehat K_W=3\}}-\mathbf1_{\{K_x=3\}}
=\mathbf1_{\{M_W^{x,P}>0\}},
\tag{17f}
\]

so the probability error is exactly the nonroot hit probability, and is bounded by (17e). The assertion concerns one existing total current \(n_0+n_{A_x}\). Adding another independent current could cross an exterior component boundary and is not covered by this argument.

For completeness, the conditional-mean version follows as a corollary. Let \(\mathscr F_{\mathrm{ext},W}\) be the sigma algebra of the total-current counts on \(E\setminus E(W)\), and set

\[
\overline K_{x,W}=E_{\nu_{A_x}}[K_x\mid\mathscr F_{\mathrm{ext},W}].
\]

**Corollary 4.**

\[
\boxed{
E_{\nu_{A_x}}|K_x-\overline K_{x,W}|
\le 2E_{\nu_{A_x}}M_W^{x,P}
\le4\sum_{z\in\partial_{\rm in}W\setminus\{x\}}
\sum_{\{s,t\}\subset P}\omega_{st}(A_x)q_z^{st}.
}
\tag{17}
\]

One proof follows immediately by applying conditional expectation to (17b): \(K_x-E[K_x\mid\mathscr F_{\mathrm{ext},W}]=-M_W+E[M_W\mid\mathscr F_{\mathrm{ext},W}]\). Alternatively, sample \(N,N'\) conditionally independently given the same exterior. This is resampling within one fixed law, not a coupling of two source sectors. Lemma 2 applies with the same root \(x\) on both sides. Conditional Jensen and then expectation give

\[
E|K_x-E[K_x\mid\mathscr F_{\mathrm{ext},W}]|
\le E|K_x(N)-K_x(N')|
\le2E M_W^{x,P}.
\]

The same conditional-resampling proof works for \(\varphi(K_x)\) with a function \(\varphi\) that is Lipschitz with constant one on \([1,k]\); in particular it applies to \(1/K_x\). More directly, \(E|1/K_x-1/\widehat K_W|\le E M_W\). The statements also work if only exterior support and parity are conditioned upon, because the explicit observable uses only exterior support.

This is quantitative localization of the multiplicity, not its concentration to a constant. A random variable may be almost completely determined by the exterior and still correlate with a local score in a source-conditioned law. Equations (17b)–(17c) supply a concrete localization step for that remaining mixing or signed-cancellation problem.

## 5. A common source ensemble for the signed response

For any anchor \(a\in P\), put \(B=P\setminus\{a\}\) and \(D=\{u,v\}\cup B\), where \(u,v\) are distinct and avoid \(P\). This section does not require them to be neighbors. Under \(\nu_D\), define

\[
E_v=\{a\leftrightarrow v,\ u\not\leftrightarrow v\},
\qquad
E_u=\{a\leftrightarrow u,\ u\not\leftrightarrow v\}.
\]

Switching \(a,v\), or \(a,u\), gives

\[
\nu_D(a\leftrightarrow v)=\frac{G_{va}f_u}{g_D},
\qquad
\nu_D(a\leftrightarrow u)=\frac{G_{ua}f_v}{g_D}.
\tag{18}
\]

When \(u,v\) are connected the two indicators coincide. Thus the full signed identity is

\[
\boxed{
f_uG_{va}-f_vG_{ua}
=g_D\bigl[\nu_D(E_v)-\nu_D(E_u)\bigr].
}
\tag{19}
\]

This expresses the response relative to the chosen two-point channel as the difference between two ownership events in a single, fully normalized source ensemble. For three ports \(P=\{a,b,c\}\), the reference sources are \(u,v,b,c\); on either ownership event the \(u\)- and \(v\)-components are distinct and each contains exactly one of \(b,c\). The distant common anchor \(a\) is an observation point rather than a source in this ensemble. Formula (19) is not an assertion about the sign of the difference.

There is a tempting but insufficient absolute estimate:

\[
|f_uG_{va}-f_vG_{ua}|
\le g_D\nu_D(u\not\leftrightarrow v)
=g_D-G_{uv}g_B.
\tag{20}
\]

The last equality is another switching identity. For fixed neighboring \(u,v\) and remote even \(B\), the bounded local even insertion estimate from [the multiple-source and annealed notes](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/multiple-remote-source-records.md) bounds \(g_D/g_B-G_{uv}\) by \(O_{\kappa,|B|}(m^{-\kappa})\), with the explicit source-count constant obtained there. However, normalizing (20) for the desired relative source response gives only

\[
\left|\frac{f_uG_{va}}{f_vG_{ua}}-1\right|
\le\frac{g_D-G_{uv}g_B}{f_vG_{ua}}
\le \frac{C_{\kappa,k}m^{-\kappa}}{G_{va}G_{ua}},
\tag{21}
\]

where GKS supplied \(f_v\ge G_{va}g_B\). The distant two-point factors in the denominator are not bounded below by a positive constant. Hence (21) is not a vanishing bound. Dropping the ownership constraint before normalizing has discarded precisely the rare connection weight that matters. The useful remaining object in (19) is its signed ownership difference with the displayed normalization retained.

## 6. Exact bounded local-score/exterior covariance and its remainder

Assume now that \(e=\{u,v\}\) is an edge. Put \(t=\tanh J_e\), \(r=f_v/f_u\), and, on the sourced color under \(Q_{A_u}\), define

\[
\Psi_e(n_{A_u})=t^{1-2(n_{A_u}(e)\bmod2)},
\qquad t\le\Psi_e\le t^{-1},
\qquad E_{Q_{A_u}}\Psi_e=r.
\tag{22}
\]

The expectation identity is the bounded parity insertion already present in the older odd-projection proof cited in §1. We use it with a root-component observable as follows.

Tilt \(Q_{A_u}\) by \(\Psi_e/r\). Keep the vacuum current, and all counts of the sourced current outside \(e\). Resample its count on \(e\) with weight \(J_e^j/j!\), conditioned to have parity opposite to its former parity. The resulting pair has law \(Q_{A_v}\).

**Exact normalization.** Conditional on the other sourced-current counts, the edge parity is fixed by the source constraint, and its normalizer is \(\cosh J_e\) or \(\sinh J_e\). Multiplication by \(\Psi_e\) changes that normalizer to the opposite one. Since \(r=Z_{A_v}/Z_{A_u}\), the exterior density after tilting is exactly the exterior density for \(\mu_{A_v}\). Resampling from its opposite-parity conditional count law completes the construction. This is a kernel on all integer counts, not a bijective count toggle or a truncated Poisson approximation.

**Theorem 5.** For every \(W\) containing \(u,v\) and avoiding \(P\),

\[
\boxed{
\Omega_v-\Omega_u
=\frac{\operatorname{Cov}_{Q_{A_u}}(\Psi_e,\widehat K_W)}{r}
+E_{\nu_{A_u}}M_W^{u,P}-E_{\nu_{A_v}}M_W^{v,P}.
}
\tag{23W}
\]

Both observables in the covariance are bounded: \(t\le\Psi_e\le t^{-1}\), \(1\le\widehat K_W\le k\). The first uses only the sourced count on the internal edge \(e\); the second uses only the total-current exterior of \(W\). The correction is an explicit signed difference of two nonnegative quantities, each already estimated in (12).

**Proof.** The local kernel changes only \(e\subset E(W)\), so \(\widehat K_W(N')=\widehat K_W(N)\) for every transition. Its exact final law and (22) imply

\[
E_{\nu_{A_v}}\widehat K_W
=\frac{E_{Q_{A_u}}[\Psi_e\widehat K_W]}r,
\qquad
E_{\nu_{A_v}}\widehat K_W-E_{\nu_{A_u}}\widehat K_W
=\frac{\operatorname{Cov}_{Q_{A_u}}(\Psi_e,\widehat K_W)}r.
\]

Apply (17b) to both expectations. This proves (23W), with all source normalizers included. \(\square\)

In the actual critical model, take a fixed window \(W=\Lambda_R\) containing the moved edge, with every port outside \(\Lambda_L\). Equations (13) and (23W) give the central quantitative reduction

\[
\boxed{
\Omega_v-\Omega_u
=\frac{\operatorname{Cov}^{\varnothing,A_u}(\Psi_e,\widehat K_W)}{f_v/f_u}
+\mathcal R_W,
\qquad
|\mathcal R_W|\le C_\kappa R^2\binom{k}{2}(L-R)^{-\kappa},
\quad 0<\kappa<1/3.
}
\tag{25W}
\]

Here \(\mathcal R_W=E_uM_W-E_vM_W\). Its absolute value is at most the larger of the two nonnegative expectations, so even their sum is unnecessary. The local source ratio in the denominator is bounded uniformly away from zero: \(r\ge G_{uv}>0\) by GKS. Thus no remote rare-event denominator has been hidden in (25W). What remains is one covariance under the actual odd nearby-source law.

### Resolving the local support changes individually

The following additional formula keeps the original \(K_u\) in the covariance and distinguishes additions from deletions. It is useful for checking the local kernel and for any future signed pivotal argument, but (23W) is the more direct exterior reduction.

Call the total current before this local resampling \(N\), and the result \(N'\). Let \(R_e^+\) and \(R_e^-\) be the expectations, under the tilted kernel just described, of \((K_v(N')-K_u(N))_+\) and \((K_u(N)-K_v(N'))_+\). Both are nonnegative. Then

\[
\boxed{
\Omega_v-\Omega_u
=\frac{\operatorname{Cov}_{Q_{A_u}}(\Psi_e,K_u)}{r}
+R_e^+-R_e^-.
}
\tag{23}
\]

The covariance involves a bounded local function and a bounded global multiplicity. There is no factorial score or normalization by a common distant source probability.

More importantly, the two geometric remainder terms obey

\[
\boxed{
0\le R_e^+\le \frac{t}{r}E_{\nu_{A_u}}M_v^{u,P}
\le E_{\nu_{A_u}}M_v^{u,P},
\qquad
0\le R_e^-\le E_{\nu_{A_v}}M_u^{v,P}.
}
\tag{24}
\]

**Proof of the remainder bounds.** The edge's union support can be added only when both original counts on it vanish. The original sourced parity is then even, so its tilt factor is exactly \(t/r\). Adding the edge either changes no component or joins the root component to the component of \(v\); the increase is precisely the nonroot port multiplicity of that other component. Thus \(R_e^+\le(t/r)E M_v^{u,P}\). GKS gives \(f_v\ge G_{uv}f_u\), and comparison with the graph containing only the edge gives \(G_{uv}\ge t\), hence \(t/r\le1\).

The union support can be removed only when the vacuum count is zero and the resampled sourced count changes from positive odd to zero even. If deletion separates \(u,v\), the removed root ports are those in the new component of \(u\), which avoids the new root \(v\). If deletion does not separate them there is no change. Since the final marginal is exactly \(\nu_{A_v}\), its expected loss is at most \(E M_u^{v,P}\). Positive-to-positive resampling changes no support. These cases prove (24). Taking the expectation of the old multiplicity under the tilt and subtracting \(\Omega_u\) proves (23). \(\square\)

In the actual critical model, if every port has distance at least \(m\) from the neighboring pair, (7), (6), and (24) give

\[
\boxed{
\Omega_v-\Omega_u
=\frac{\operatorname{Cov}^{\varnothing,A_u}(\Psi_e,K_u)}{f_v/f_u}
+O_{\kappa,k}(m^{-\kappa}),
\qquad 0<\kappa<1/3.
}
\tag{25}
\]

All constants are independent of the remote positions. Each geometric remainder has its own nonnegative bound in (24), so (25) does not claim an unproved sign for their difference. Finite-source free-box convergence proves the bounded insertion and its local resampling kernel in infinite volume; boundedness of \(K\), finite marked components, and the localization used after (12) justify the component expectations. There is no unbounded likelihood in this passage.

Equations (17c) and (25) can also replace \(K_u\) inside the covariance by the explicit \(\widehat K_W\), at an error at most

\[
\operatorname{osc}(\Psi_e)E|K_u-\widehat K_W|
=\operatorname{osc}(\Psi_e)E M_W^{u,P}.
\tag{26}
\]

The error estimate follows after centering the local function. Formula (23W) is stronger than merely using this absolute error because it retains the exact signed difference of the nonroot means. Its remaining covariance is under the odd nearby-source law \(Q^{\varnothing,A_u}\). Panis's stated one-near/one-far mixing theorem does not by itself apply to this arbitrary odd collection of remote sources. No claim of such an extension, of a quantitative covariance estimate, or of weak conformal cancellation is made here.

## 7. Reflection candidate: retaining the mixed terms

For a mirror-symmetric finite model with only nonnegative matching bonds crossing the mirror, another candidate is

\[
-U_4(u,a,b,c)\ \ge\ -U_4(\theta u,a,b,c)
\tag{27-candidate}
\]

when \(u,a,b,c\) lie on one side. This would supply a sign not present in a general graph. The present note neither proves nor disproves (27-candidate).

One algebraic warning can be made exactly. Write \(\tau_z=(\sigma_z+\sigma_{\theta z})/2\), \(\eta_z=(\sigma_z-\sigma_{\theta z})/2\). The folded model is invariant under separate global sign changes of \(\tau\) and \(\eta\). By multilinearity of cumulants,

\[
\begin{aligned}
&-U_4(u,a,b,c)+U_4(\theta u,a,b,c)\\
&\quad=-2\left[
U_4(\eta_u,\eta_a,\eta_b,\eta_c)
+\sum_{a\mid bc}U_4(\eta_u,\eta_a,\tau_b,\tau_c)
\right],
\end{aligned}
\tag{28}
\]

where the sum has the three choices of the single \(\eta\)-port. A Lebowitz assertion for the \(\eta\) marginal alone would omit these three mixed terms.

For illustration, in the limit where the spins within each half are locked to single spins \(L,R\), put \(p=P(L\ne R)\). Then all \(\eta_z\) are the same variable \(\eta\), and all \(\tau_z\) are \(\tau\), with \(\eta\tau=0\). Directly,

\[
U_4(\eta,\eta,\eta,\eta)=p-3p^2,
\qquad
U_4(\eta,\eta,\tau,\tau)=-p(1-p).
\]

The first expression is positive for small \(p>0\), while their combination in the brackets of (28) is \(-2p\), yielding the positive reflected difference \(4p\). This collapsed two-spin example is a diagnostic of the required cancellation, not a finite-coupling proof of (27-candidate). It also explains why a counterexample for the marginal \(\eta\) cumulant would not settle the original reflected quantity.

## 8. Complete finite audit

[check_source_multiplicity_response.py](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/code/check_source_multiplicity_response.py) and [its exact output](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/output/source-multiplicity-response-checks.json) check (3), (7)–(10), (14), (16)–(19), (23)–(24), the explicit exterior identity (17b), the port-partition and three-port identities (17d), (17f), and covariance formula (23W). The first graph is exactly the five-vertex, seven-edge odd-port convex-envelope counterexample, so the checks include a fixture where an unjustified convex comparison is known to fail. A second seven-vertex graph checks five remote ports. No assertion treats either graph as a homogeneous critical lattice example.

For a single current, the complete edge weights for zero, positive even, and odd counts are

\[
1,\qquad \cosh J_e-1,\qquad \sinh J_e.
\tag{29}
\]

All \(e^{J_e}\) in the fixtures are rational, so these weights and all calculations are exact rationals. Independently, the total-current law has weight

\[
\frac{2^{c(N)-|V|}}{Z_\varnothing Z_A}
\prod_e\frac{(2J_e)^{N_e}}{N_e!},\qquad \partial N=A,
\tag{30}
\]

where \(c(N)\) counts all support components, including isolated vertices. To see (30), label all \(\sum_eN_e\) units. The zero-source color fiber has size \(2^{\sum_eN_e-|V|+c(N)}\); multiplying the uncolored factorial weight and absorbing \(2^{\sum N_e}\) into the couplings gives the formula. Summing each edge in (30) over its three support/parity classes is again exact. The first fixture compares this formula with the complete independent two-color sum. Every source partition is also checked against direct enumeration of all spin configurations.

The two fixtures enumerate respectively \(3^7=2187\) and \(3^8=6561\) single-current support/parity states across all source sectors. The deterministic lemma is checked on all 156 and 96 pairs, respectively, of total-current states in the two moved source sectors that agree outside the chosen window. The bounded-score kernel checks all 29,952 state transitions of its fixture and verifies its entire normalized final total-current law. Its source ratio is \(4945/4811\). The covariance with \(K_u\) is positive, \(14303632752/632179077673\), while \(\Omega_v-\Omega_u=-1339672680/9996723979<0\); the explicitly retained addition and deletion remainders account for the difference. The covariance with the wired exterior observable is \(-81232848/2860538813\), and its exact two-mean remainder also verifies (23W). Thus neither automatic conditional color cancellation nor a general sign rule is silently used.

Conditional on a support/parity configuration in (30), the remaining positive integer counts have independent conditional weights at \(2J_e\), independent of the source label. Consequently exterior total-current TV and the conditional multiplicity localization computed from these finite classes equal their full-count counterparts. This observation concerns total-current laws; it is not a claim that arbitrary colored current couplings can be replaced by parity-only couplings.

Run from this unit with

    uv run python code/check_source_multiplicity_response.py --output output/source-multiplicity-response-checks.json

The finite checks audit the stated algebra and combinatorics. The critical rate comes from the proved estimate (6) and the justified infinite-volume passage, rather than finite numerical extrapolation.

## 9. What remains

The odd-port factorization remains

\[
\frac{f_u}{f_v}
=\left[\sum_{p\in P}\frac{\omega_p(v)}{\Omega_v}
\frac{G_{up}}{G_{vp}}\right]\frac{\Omega_v}{\Omega_u}.
\]

Its pair factor is already controlled by the critical two-point theorem. This note proves that local changes in which *nonroot* remote-source components attach are also quantitatively small, and that the multiplicity has a concrete common exterior approximation with the same rate. The remaining possibilities are to estimate the source-conditioned exterior comparison in (16), to exploit the precise signed ownership response (19) without discarding its normalization, or to prove cancellation of the bounded local-score/exterior covariance in (23W)–(25W). Those are still additional inputs. None is supplied merely by \(1\le\Omega\le k\), by the two-point exponent \(\kappa<1/3\), or by replacing the independent native double-IIC coupling with an unnamed dependent coupling.
