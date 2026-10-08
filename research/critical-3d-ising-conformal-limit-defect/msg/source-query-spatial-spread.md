# Spatial spread of the original source-query bias

Research date: 2026-10-08. For one deterministic radial exploration of the actual critical plus cluster, a fixed positive fraction of the source-query bias measure lies outside every ball of radius \(R^a\) around the first source mark, whenever \(0<a<1/2\). The same policy works for all these radii. The estimate uses a spatial bound on the conditional source probability after a complete ball has been exposed; it does not follow from the total logarithmic information budget alone.

The original four independent source profiles, the actual first-pair source conditioning, and both normalizers are retained. The bound concerns the location of source-sensitive queries before certification. It supplies no lower bound on their opposite-pair response and does not place a positive fraction at distances comparable to \(R\).

## Original law and query measure

Work at the unchanged critical coupling \(\beta_c\) in the free state on \(\mathbb Z^3\), with the original two-replica joint-color construction. Take four nonzero nonnegative finite weights \(w_i\), and keep

\[
W_i=\sum_xw_i(x),\qquad
M_i=\sum_xw_i(x)\sigma_x,\qquad
q_{ij}=\frac{\mathbb E(M_iM_j)}{2W_iW_j},\qquad
\pi_{\mathbf x}=\prod_{i=1}^4\frac{w_i(x_i)}{W_i}.
\tag{1}
\]

Draw all four marks independently with prior \(\pi\), independently of the configuration. Let \(A=A_{x_1x_2}^+\), \(B=A_{x_3x_4}^-\), and \(\mathbb P^A=\mathbb P(\,\cdot\mid A=1)\). All source-conditioned averages below use this original marked source law. In particular its physical marginal is tilted by \(Q_{12}^+/\mathbb E Q_{12}^+\); the partner marks keep their independent original prior, and \(q_{34}\) is unchanged.

Use the notation of [the accepted positive exploration theorem](../work/source-cluster-exploration-drift.md). The legal history \(\mathcal F_t\) contains all marks and the first \(t\) answers. For the next allocation or plus-edge query,

\[
a_t=\mathbb P(A=1\mid\mathcal F_t),\qquad
p_t=\mathbb P(\xi_{t+1}=1\mid\mathcal F_t),\qquad
\alpha_t=\mathbb P^A(\xi_{t+1}=1\mid\mathcal F_t)-p_t\ge0.
\]

Let \(T\) complete the full root plus cluster and put

\[
\mathcal J_R=\mathbb E^A\sum_{t<T}\alpha_t^2,\qquad
\Pi_R(F)=\frac1{\mathcal J_R}
\mathbb E^A\sum_{t<T}\alpha_t^2
\mathbf1_{\{(\mathbf x,\text{configuration},t)\in F\}}.
\tag{2}
\]

Thus \(\Pi_R\) is a probability measure on the actual marked source configuration and a query time, once the policy below is fixed. Its mass vanishes after source certification, because then \(\alpha_t=0\). There is no independent colored-cluster draw.

For later use, define the same original-query constant as in the accepted theorem,

\[
\zeta_c=\min\{(1+e^{12\beta_c})^{-1},\tanh(2\beta_c),e^{-4\beta_c}\},
\qquad
\varkappa_c=\zeta_c(1-\zeta_c)>0.
\tag{3}
\]

Every nondegenerate legal original query has probability in \([\zeta_c,1-\zeta_c]\). Consequently the squared source-induced bias is at least \(\varkappa_c\) times its Bernoulli relative entropy, and at most one half that entropy, in expectation over any continued legal history. Deterministic queries contribute zero. These are precisely the finite-energy and entropy comparisons already proved in equations (18)–(20) of the accepted exploration theorem.

## One radial policy

Let \(K_r=x_1+[-r,r]^3\cap\mathbb Z^3\). Use a fixed deterministic ordering within each shell. In phase \(r\), first query every allocation bit in \(K_r\setminus K_{r-1}\), and then every previously unqueried plus edge with both endpoints in \(K_r\). For phase zero query the root allocation. A plus edge forced closed by a known minus endpoint is still recorded as a deterministic zero query.

Finish **all** queries in the phase before testing whether the root cluster is complete. Completion means that the root is minus, or that every physical edge incident to its currently reached plus component has been queried. Stop only at such a phase end. Each edge query has both allocation endpoints known, so every history is legal. If the actual root cluster is \(S\), scanning through one shell beyond its maximum radius exposes every edge incident to \(S\); the algorithm then stops. The accepted [nonpercolation theorem](../work/colored-cluster-nonpercolation.md) therefore gives \(T<\infty\) almost surely, without an assumption on \(\mathbb E^A T\).

Write \(N_r=|K_r|+|E(K_r)|\) for the end index of phase \(r\) if no earlier stop occurs, padding stopped histories by constant answers. The number is deterministic once the radius is fixed. If \(x_2\notin K_r\), then on the source event no complete-cluster stop is possible before that phase: the actual root cluster contains \(x_2\). Thus under \(\mathbb P^A\), \(\mathcal F_{N_r}\) has exposed the entire allocation on \(K_r\) and every internal plus edge.

Define the radius of an actual query by

\[
\operatorname{rad}(v)=\|v-x_1\|_\infty
\quad\text{for an allocation query},\qquad
\operatorname{rad}(uv)=\max\{\|u-x_1\|_\infty,\|v-x_1\|_\infty\}
\quad\text{for a bond query}.
\]

Before and through phase \(r\), all query supports lie inside \(K_r\). After that phase, no unqueried coordinate has support contained in \(K_r\). This remains true if the actual source cluster later returns to the ball. Hence \(\operatorname{rad}(\xi_{t+1})>r\) is exactly the event \(t\ge N_r\) among subsequent actual queries. This equality is the reason for exposing a complete ball and finishing each shell before stopping.

## Spatial estimate

Assume that the union of all four supports has maximum-norm diameter at most \(C_0R\), and that every first-pair choice has \(\ell^1\) separation at least \(\rho R\), where \(\rho>0\). There are constants \(C_1,C_2,R_0\), depending only on these fixed geometry constants and the accepted critical two-point constants, such that for \(R\ge R_0\) and every integer \(1\le r\le\rho R/6\),

\[
\boxed{
\Pi_R\bigl(\operatorname{rad}(\xi_{t+1})>r\bigr)
\ge
\frac{\varkappa_c\,[\log(R/(C_1r^2))]_+}
{\log R+C_2}.
}
\tag{4}
\]

The source scale enters only through the unchanged marks and profiles. The radial policy itself is independent of the cutoff \(r\), so (4) holds simultaneously for all the displayed radii. In particular, for every fixed \(0<a<1/2\),

\[
\boxed{
\liminf_{R\to\infty}
\Pi_R\bigl(\operatorname{rad}(\xi_{t+1})>\lfloor R^a\rfloor\bigr)
\ge\varkappa_c(1-2a)>0.
}
\tag{5}
\]

A bounded logarithmic-radius consequence is

\[
\liminf_{R\to\infty}
\frac1{\log R}
\mathbb E_{\Pi_R}
\min\!\left\{\log(1+\operatorname{rad}(\xi_{t+1})),\frac12\log R\right\}
\ge\frac{\varkappa_c}{4}.
\tag{6}
\]

No spatial moment of the full cluster or the exploration time is needed for these statements.

## Maximum interior history

First work in a finite free graph \(\Lambda\) containing a connected set \(K\), with \(x\in K\) and \(y\notin K\). Reveal all allocation coordinates in \(K\) and all plus edges in \(E(K)\). For any consistent history \(h\), the stochastic-ordering part of [Alcalde López–Heeney–Lis, Lemma 3.3](https://arxiv.org/html/2602.05886v1#S3.SS1) gives

\[
\mathbb P_\Lambda(A_{xy}^+=1\mid h)
\le
\mathbb P_\Lambda(A_{xy}^+=1\mid
\eta|_K\equiv1,\ \omega^+|_{E(K)}\equiv1).
\]

Here the queried edge set is exactly \(E(K)\), so the required endpoint-before-edge restriction is satisfied. The event being compared is increasing in the allocation and plus bonds. Conditional association alone would not supply this comparison between two histories; the primary lemma's stronger stochastic-ordering assertion is used.

The two records are compared on the same fixed sets \(S=K\) and \(H=E(K)\). In the primary proof, identification (3.13) and the cross-lattice inequality (3.14), verified in (3.15)–(3.16), establish joint monotonicity in the allocation and bond pins; conditional FK order then lifts it to \((\eta,\omega^+)\). Thus the comparison with the all-plus/all-open record is direct and does not interpolate through potentially inconsistent one-bit histories.

The maximal history makes both replica spins constant on \(K\) with one common sign \(s\). Conditional on that sign, their exterior laws are two independent original-coupling Ising laws with boundary sign \(s\) on \(K\). The open internal FK factors are constants under that spin constraint. Sign symmetry makes \(s=\pm1\) equiprobable.

Conditional color-cluster sign averaging gives the connection from the wired plus cluster to \(y\) as the expectation of \(s(\sigma_y+\widetilde\sigma_y)/2\). Thus, writing \(m_\Lambda^{+K}(y)\) for the **ordinary original-\(\beta_c\)** Ising magnetization with the spins in \(K\) fixed plus,

\[
\boxed{
\mathbb P_\Lambda(A_{xy}^+=1\mid h)
\le m_\Lambda^{+K}(y).
}
\tag{7}
\]

There is no doubling of the physical Ising coupling in this magnetization. The \(2\beta_c\) color coupling appears only in the conditional FK representation. This maximal history is an auxiliary comparison law, not a replacement of the original source law or its normalizer.

## Pinning estimate at the original coupling

For a finite zero-field ferromagnet, a finite pinned set \(F\), and \(y\notin F\),

\[
\boxed{
\mathbb E(\sigma_y\mid\sigma|_F\equiv+1)
\le\sum_{v\in F}G(y,v).
}
\tag{8}
\]

Here is a current proof to keep the comparison explicit. Write \(G(S)=\langle\prod_{v\in S}\sigma_v\rangle\). For every odd set \(A\) avoiding \(y\),

\[
G(A\cup\{y\})
\le\sum_{v\in A}G(y,v)G(A\setminus\{v\}).
\tag{9}
\]

For precision, let \(Z_C=\sum_{\partial n=C}\prod_e\beta_e^{n_e}/n_e!\) be the current partition sum, so \(G(C)=Z_C/Z_\varnothing\). In a current with source set \(A\cup\{y\}\), the component containing \(y\) contains another source \(v\in A\), by parity. Add an independent sourceless current and use a union bound over those choices of \(v\). Source switching, obtained by exchanging the two current colors along a fixed connecting path of labeled edge copies, changes the two source sets to \(\{y,v\}\) and \(A\setminus\{v\}\) while preserving the total weight. The current with the two sources \(y,v\) guarantees their connection, so its indicator can be removed. Division by \(Z_\varnothing^2\) proves (9).

Expanding the pinning indicator gives

\[
\begin{aligned}
\mathbb E(\sigma_y\mid\sigma|_F\equiv+1)
&=\frac{\sum_{\substack{A\subset F\\|A|\text{ odd}}}
G(A\cup\{y\})}
{\sum_{\substack{B\subset F\\|B|\text{ even}}}G(B)}\\
&\le\sum_{v\in F}G(y,v)
\frac{\sum_{\substack{B\subset F\setminus\{v\}\\|B|\text{ even}}}G(B)}
{\sum_{\substack{B\subset F\\|B|\text{ even}}}G(B)}
\le\sum_{v\in F}G(y,v).
\end{aligned}
\tag{10}
\]

The final inequality uses nonnegativity of every even correlation, and the denominator is positive because it includes the empty set. The factors \(2^{-|F|}\) from the pinning indicator cancel exactly. This proves (8) without an extra pinning-probability denominator.

For \(K=K_r\), let \(F_r=K_r\setminus K_{r-1}\) be its inner vertex boundary. The nearest-neighbor spatial Markov property identifies \(m_\Lambda^{+K_r}(x_2)\) with the magnetization conditioned only on \(\sigma|_{F_r}\equiv+1\): once this boundary is fixed, summing the interior spins changes only a constant in the exterior density. Equations (7)–(8), free-volume monotonicity, and the accepted critical infrared bound therefore give

\[
\begin{aligned}
a_{N_r}
&\le\sum_{v\in F_r}G_\Lambda(x_2,v)
\le\sum_{v\in F_r}G_c(x_2,v)\\
&\le\frac{C_{\rm IR}(24r^2+2)}
{1+\|x_2-x_1\|_\infty-r}
\le\frac{C_1r^2}{R}.
\end{aligned}
\tag{11}
\]

The shell size is \((2r+1)^3-(2r-1)^3=24r^2+2\), and \(\|x_2-x_1\|_\infty\ge\rho R/3\). The last inequality holds for \(1\le r\le\rho R/6\). The bound is uniform over every source history at the completed phase and over all four original marks.

To pass (11) to the actual critical law, first keep \(R,r\) and the marks fixed and exhaust by free boxes containing \(K_r\) and the sources. Each interior history is a local cylinder. The accepted joint root-cluster convergence, jointly with any such cylinder, passes its conditional source probability whenever the limiting history has positive probability. The right side of (11) is volume-independent. Thus the same posterior bound holds \(\mathbb P^A\)-almost surely in the actual law. No arbitrary-source-conditioned FKG assertion is used.

## Entropy beyond the ball

Under the source law, \(x_2\notin K_r\) guarantees that phase \(r\) is completed. After that phase all subsequent query radii exceed \(r\). The stopped likelihood-ratio identity from the accepted exploration theorem, restarted at \(N_r\), gives

\[
\mathbb E^A\sum_{N_r\le t<T}
\mathrm{kl}(p_t+\alpha_t\Vert p_t)
=\mathbb E^A\log\frac1{a_{N_r}}.
\tag{12}
\]

This is the information still needed to certify the original first-pair event after the actual interior history. It is not the entropy of a chosen family of complete records. The a.s.-finite stopping passage uses the same bounded expression \(-a\log a\) as in the accepted theorem and requires no expected query-count bound.

By (11) and \(a_{N_r}\le1\),

\[
\mathbb E^A\log\frac1{a_{N_r}}
\ge[\log(R/(C_1r^2))]_+.
\tag{13}
\]

Use \(\mathrm{kl}(p_t+\alpha_t\Vert p_t)\le\alpha_t^2/\varkappa_c\) for every nondegenerate original query. The spatial ordering of the policy then gives

\[
\mathcal J_R\,\Pi_R(\operatorname{rad}>r)
=\mathbb E^A\sum_{N_r\le t<T}\alpha_t^2
\ge\varkappa_c[\log(R/(C_1r^2))]_+.
\tag{14}
\]

For the denominator, the accepted critical lower bound and the original support-diameter assumption give \(a_0=G_c(x_1,x_2)/2\ge cR^{-2}\). The unchanged marked information identity therefore yields

\[
\mathcal J_R
\le\frac12\mathbb E^A\log\frac1{a_0}
\le\log R+C_2.
\tag{15}
\]

At sufficiently large scales the accepted information comparison also gives \(0<\mathcal J_R<\infty\). Dividing (14) by (15) proves (4), and \(r=\lfloor R^a\rfloor\) gives (5). For each fixed \(a\), the event \(\{\operatorname{rad}>\lfloor R^a\rfloor\}\) is contained in \(\{\log(1+\operatorname{rad})>a\log R\}\). Finally, layer-cake integration and (5), followed by Fatou on \(0<a<1/2\), gives \(\int_0^{1/2}\varkappa_c(1-2a)\,da=\varkappa_c/4\). This proves the bounded logarithmic-radius claim (6).

## Scope and contribution

The spatial input is the maximum-interior-history comparison (7) and its shell-boundary estimate (11). Without that input, a logarithmic total query budget says nothing about the spatial locations of its mass. The theorem applies to the single radial policy defined here, with the full phase completed before any optional stop. It does not identify a first-exit time with the last query inside a ball, and it does not assert the same localization for arbitrary interleaved reveal orders.

The measure remains the original \(\Pi_R\) weighted by \(\alpha_t^2/\mathcal J_R\), under the original first-pair source law and all four independently averaged marks. The partner response \(d_t\) and its normalizer \(q_{34}\) have not been changed or replaced. The result does not lower-bound \(d_t/\alpha_t\), so the macroscopic positive-deficit target remains open. It proves a nontrivial spatial spread on every power scale below \(R^{1/2}\).

The research lead requested a spatial estimate for the actual source-query bias. The coordinating contributor independently checked the maximal wired-history identification, the current-pairing pinning estimate, and the single radial policy's completion and support ordering. The author developed the spatial posterior bound, residual-information localization, and the simultaneous-radius conclusion. A collaborating contributor checked the complete written argument and its exact coupling and query-index conventions. These are development contributions. The completed [fresh nonparticipant review](source-query-spatial-spread-review.md) accepts equations (1)–(15) within the stated scope, without mathematical correction. Its reviewer and two supporting reviewers were assigned after the source freeze and are distinct from the development contributors above. The completed [canonical correspondence and pointer audit](source-query-spatial-spread-review.md#canonical-correspondence-and-pointer-audit) accepts the full transfer and its canonical pointer. The complete proof is preserved in the [canonical source-query spatial note](../work/source-query-spatial-spread.md).
