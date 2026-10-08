# Neutral branch control at a filled collision root

Research date: 2026-10-08. The neutral branches of the four-charge residue skeleton admit inclusion and occupation-moment bounds conditional on a fixed vertex belonging to the **filled collision component**. The comparison has a universal factor four. At cubic criticality it gives a conditional inverse-square occupation bound and an inverse-linear branch-radius tail, with no inverse fourth-deficit or source-distance factor. Summing over a deterministic attachment window costs its expected filled occupation rather than its ambient cardinality. The conditioning here is not membership in the smaller residue skeleton or its terminal block core.

## Joint law and neutral branch

Work first in a finite free zero-field ferromagnetic graph \(G=(V,E)\). Keep four nonnegative weights \(w_1,\ldots,w_4\) with pairwise disjoint supports, and assume their mixed fourth deficit \(Q_G>0\). The source coefficients and all four independent source sums remain fixed. Set

\[
t_e=\tanh J_e,\qquad
h(0)=0,\quad h(1)=h(3)=1,\quad h(2)=2.
\]

The [four-charge flow representation](../work/four-charge-flow.md) supplies the joint law of the ordered physical marks, a charged residue field with divergence \(-\sum_i\mathbf1_{x_i}\pmod4\), and its filled total-current support. Write

\[
Q_G=\frac{2\mathcal A_G}{\Psi_0(G)},
\]

where \(\mathcal A_G\) includes the original source weights and \(\Psi_0(G)\) is the vacuum residue partition function. Denote this joint law by \(\rho_G\). Its nonzero-residue source component is \(K_{\rm sk}\); its filled source component is \(K\), with \(K_{\rm sk}\subseteq K\). The law of \(K\) is exactly the original collision-conditioned two-current component law. The vacuum residue law is \(\nu_G^0\), and its component of \(a\) is \(C_a^0\).

Fix a deterministic vertex \(a\). When \(a\notin K_{\rm sk}\), let \(\mathcal N_a=\varnothing\). Otherwise delete \(a\) from the occupied residue graph on \(K_{\rm sk}\), and let \(\mathcal N_a\) be the union of the resulting components containing none of the four physical source marks. The root \(a\) is excluded. It may itself be a source. Thus

\[
\mathcal N_a\ne\varnothing\quad\Longrightarrow\quad
a\in K_{\rm sk}\subseteq K.
\tag{1}
\]

Let \(p_G(a)=\rho_G(a\in K)\). Conditional statements below require \(p_G(a)>0\); their undivided forms remain valid when it vanishes.

## A fourfold domain comparison for filled occupation

For an induced graph \(D\subseteq G\) containing \(a\), use the original weights restricted to \(D\), and define

\[
\mathcal H_a(D)=Q_D\rho_D(a\in K),\qquad
\mathcal H_a^{\rm sk}(D)=Q_D\rho_D(a\in K_{\rm sk}).
\tag{2}
\]

Both quantities are zero when \(Q_D=0\), by their unnormalized connected-current or charged-flow definitions. Put

\[
F_i^D(a)=\langle M_i^D\sigma_a\rangle_D,\qquad
q_i^D(a)=-\kappa_D\bigl(\sigma_a,(M_j^D)_{j\ne i}\bigr).
\]

The previously proved [local occupation comparison](../work/current-separator-clearing.md#local-covariance-loss-and-occupation), using the [fixed-pivot lower bound](../work/current-localization.md), gives

\[
\max_i F_i^D(a)q_i^D(a)
\le\mathcal H_a(D)
\le\sum_{i=1}^4F_i^D(a)q_i^D(a).
\tag{3}
\]

This includes arbitrary coincidences between the pivot and source coordinates. GKS and the proved [fourth-deficit coupling comparison](../work/signed-energy-product.md#fourth-cumulant-and-current-phase) give separately
\(F_i^D(a)\le F_i^G(a)\) and \(q_i^D(a)\le q_i^G(a)\). Restoring omitted nonnegative source coefficients preserves both inequalities. Therefore

\[
\boxed{
\mathcal H_a^{\rm sk}(D)
\le\mathcal H_a(D)
\le\sum_iF_i^G(a)q_i^G(a)
\le4\mathcal H_a(G).
}
\tag{4}
\]

The factor four comes from the four source labels, not from raising a moment to its fourth power. No monotonicity of the skeleton occupation mass is asserted. Indeed, its coefficient-one version has an [induced cubic obstruction](neutral-root-conditioning-obstruction.md).

## Conditional complete-record comparison

Take a nonempty complete neutral branch record at \(a\), or an unordered finite union of such records. Let its vertex union be \(B\subseteq V\setminus\{a\}\), its intrinsic tangent weight be \(b\), and \(D=G\setminus B\). The record fixes its internal residues and its residues to \(a\), and fixes every other crossing residue to zero. Each selected component contains no physical source mark and has zero net divergence at \(a\). Omit records with \(b=0\), which have zero mass under both laws.

The complete record is neutral and attaches only at \(a\). Hence requiring that it lie in the charged skeleton is equivalent to requiring \(a\in K_{\rm sk}\) in the remaining charged flow on \(D\). Exact residue factorization gives

\[
\begin{aligned}
\rho_G(\text{record},\ a\in K_{\rm sk})
&=b\frac{\mathcal A_D}{\mathcal A_G}
\rho_D(a\in K_{\rm sk}),\\
\nu_G^0(\text{record})
&=b\frac{\Psi_0(D)}{\Psi_0(G)}.
\end{aligned}
\tag{5}
\]

Here the charged event also requires all original sampled source coordinates to lie outside \(B\). This requirement is already encoded by \(\mathcal A_D\), with its restricted original weights. The first mass is zero when \(\mathcal A_D=0\). Dividing the two positive record coefficients otherwise gives

\[
\frac{\rho_G(\text{record},\ a\in K_{\rm sk})}
{\nu_G^0(\text{record})}
=\frac{\mathcal H_a^{\rm sk}(D)}{Q_G}
\le4p_G(a).
\tag{6}
\]

This is a residue-record factorization followed by (4). It does **not** factor the filled current support across the boundary of \(B\). Edges with zero residue can still carry filled current decorations, including decorations crossing that boundary. They are integrated out in (5). Only the smaller event \(a\in K_{\rm sk}\) is transported to the remainder; the larger filled occupation enters afterwards through (4).

## Inclusion and moment theorem

For any nonempty finite \(F\subseteq V\setminus\{a\}\),

\[
\boxed{
\rho_G(F\subseteq\mathcal N_a)
\le4p_G(a)\,\nu_G^0(F\subseteq C_a^0).
}
\tag{7}
\]

To prove it, reveal exactly the components of the occupied graph with \(a\) removed that contain the vertices of \(F\). On the charged event they form a unique unordered collection of source-free attached components. Equation (6) applies to their union. The corresponding vacuum records are disjoint and partition the event \(F\subseteq C_a^0\). Repeated membership of several labels in one branch causes no overcount. Summing proves (7).

By (1), the left event already implies \(a\in K\). Thus, when \(p_G(a)>0\),

\[
\boxed{
\rho_G(F\subseteq\mathcal N_a\mid a\in K)
\le4\nu_G^0(F\subseteq C_a^0).
}
\tag{8}
\]

For any nonnegative finite vertex weight \(q\), set

\[
X_a(q)=\sum_{z\ne a}q(z)\mathbf1_{\{z\in\mathcal N_a\}},\qquad
Y_a(q)=\sum_{z\ne a}q(z)\mathbf1_{\{z\in C_a^0\}}.
\]

Expanding powers into nonempty inclusion events gives, for every integer \(m\ge1\),

\[
\boxed{
\mathbb E_{\rho_G}[X_a(q)^m\mid a\in K]
\le4\mathbb E_{\nu_G^0}Y_a(q)^m.
}
\tag{9}
\]

The constant is four for every \(m\), rather than \(4^m\). For the exponential, separate the empty term in its finite product expansion. This gives the sharper normalization

\[
\boxed{
\mathbb E_{\rho_G}[e^{\lambda X_a(q)}\mid a\in K]
\le1+4\left(\mathbb E_{\nu_G^0}e^{\lambda Y_a(q)}-1\right),
\qquad\lambda\ge0.
}
\tag{10}
\]

There is no assertion of stochastic domination of all increasing set events on a general graph. Inclusion moments suffice for (9)–(10), while the radius estimate below follows by counting complete branch records.

## Critical occupation and radius

The vacuum residue support couples inside the double-vacuum current support, as proved in [source-core-pruning.md](../work/source-core-pruning.md#critical-branch-estimate). Switching therefore gives

\[
\nu_G^0(a\leftrightarrow z)
\le\mathbf P_G^{00}(a\leftrightarrow z)
=G_G(a,z)^2.
\]

Equation (8) for a singleton yields

\[
\boxed{
\rho_G(z\in\mathcal N_a\mid a\in K)
\le4G_G(a,z)^2.
}
\tag{11}
\]

In a homogeneous critical cubic free box, let \(K_*=2K_{\rm IR}\), so that the standing infrared bound implies
\(G_c(a,z)\le K_* /(1+\|z-a\|_\infty)\). The shell count \(24r^2+2\) gives

\[
\mathbb E_{\rho_G}
[|\mathcal N_a\cap B_\infty(a,L)|\mid a\in K]
\le104K_*^2L,
\qquad L\ge1.
\tag{12}
\]

Let \(N_a(L)\) count neutral branches at \(a\) whose radius from \(a\) is at least the positive integer \(L\). Summing (6) over individual branch records counts each such branch once. Every source-free branch needs at least two active attachment edges, so at most three meet a cubic root. Consequently

\[
\mathbb E_{\rho_G}[N_a(L)\mid a\in K]
\le4\mathbb E_{\nu_G^0}N_a^0(L)
\le12\mathbf P_G^{00}
\bigl(C_a\not\subseteq B_\infty^\circ(a,L)\bigr).
\tag{13}
\]

The credited [finite free-graph screen](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen), used at the diagonal marked pair \((a,a)\), bounds the last exit probability by \(12K_* /(1+2L)\). The free outer box must contain the open cube and its external boundary. Thus

\[
\boxed{
\rho_G(N_a(L)\ge1\mid a\in K)
\le\mathbb E_{\rho_G}[N_a(L)\mid a\in K]
\le\frac{144K_*}{1+2L}
\le\frac{72K_*}{L}.
}
\tag{14}
\]

Fix the source scale \(R\), retaining \(w_{i,R}(x)=b_Rf_i(x/R)\), before exhausting free boxes. The established joint internal-flow lift gives total-variation convergence of the finite filled component \(K\), its endpoints and its internal residue record. Each fixed inclusion event, fixed-window occupation moment, and bounded branch count is a function of that record. Moreover \(p_G(a)\) converges to the actual critical filled-root probability \(p_R(a)\). The undivided inequalities consequently pass directly; dividing by \(p_R(a)>0\) proves (11)–(14) for the actual critical law.

Likewise, the critical left sides of (8)–(10) are bounded by four times the lower limits of the corresponding finite-box vacuum right sides, with the constant term in (10) retained separately. This formulation constructs no infinite-volume vacuum residue law. All constants are independent of \(R\), the four source weights, and the fourth-deficit amplitude. No simultaneous scale/outer-volume limit is taken.

## Expected attachment budget

Let \(A\) be a deterministic finite vertex set and \(\lambda_a\ge0\) fixed weights. At the actual critical law, (11) in undivided form gives, for nonnegative finite weights \(q_a\),

\[
\boxed{
\mathbb E\sum_{a\in A}\lambda_a X_a(q_a)
\le4\sum_{a\in A}\lambda_a p_R(a)
\sum_{z\ne a}q_a(z)G_c(a,z)^2.
}
\tag{15}
\]

Taking \(q_a\) to be the indicator of the radius-\(L\) cube yields

\[
\mathbb E\sum_{a\in A}\lambda_a
|\mathcal N_a\cap B_\infty(a,L)|
\le104K_*^2L\,
\mathbb E\sum_{a\in A\cap K}\lambda_a.
\tag{16}
\]

Similarly, the branch-count estimate gives

\[
\boxed{
\mathbb E\sum_{a\in A}\lambda_a N_a(L)
\le\frac{72K_*}{L}\,
\mathbb E\sum_{a\in A\cap K}\lambda_a.
}
\tag{17}
\]

For \(\lambda_a=1\), Markov's inequality also bounds the probability of a radius-\(L\) neutral branch attached anywhere in \(A\) by the right side of (17). The earlier fixed-root union bound paid \(|A|\); this one pays \(\mathbb E|K\cap A|\). The expectation is under the original collision-conditioned mixture, not under an auxiliary source law.

This has a direct interpretation for terminal-core decorations. Write \(C_{\rm term}\) for the terminal block core of \(K_{\rm sk}\). The block-cut tree gives the disjoint decomposition

\[
K_{\rm sk}\setminus C_{\rm term}
=\bigsqcup_{a\in C_{\rm term}}\mathcal N_a.
\tag{18}
\]

Indeed, every discarded branch attaches to the core at a unique articulation vertex. Every retained core vertex lies on a simple path between two distinct physical marks: a retained two-connected block has two distinct marked vertices or entrances leading towards marks, and its two-fan property places any chosen block vertex on a path between them; extending along the block-cut tree proves the assertion, with bridges immediate. Consequently, a component after deleting a core vertex that contains another core vertex must contain a physical source, by following one end of such a source-to-source path while avoiding the deleted vertex. Such a component is excluded from \(\mathcal N_a\). Thus the sets in (18) contain exactly the neutral discarded vertices and are disjoint.

Let \(\mathcal D_A\) be the part of this discarded set whose unique attachment lies in \(A\). For any nonnegative finite vertex weight \(q\), (15) gives

\[
\boxed{
\mathbb E\sum_{z\in\mathcal D_A}q(z)
\le4\sum_{a\in A}p_R(a)
\sum_{z\ne a}q(z)G_c(a,z)^2.
}
\tag{19}
\]

The identity (18) puts an adaptive core indicator on the left. Dropping that indicator permits the deterministic sum in (15); it does not replace the right-side budget by \(\mathbb E|C_{\rm term}\cap A|\). The same limitation applies to a more selectively chosen random subset of attachment vertices. Equation (19) controls neutral contributions to any nonnegative geometric occupation footprint, including finite-window weights used in deletion-cost estimates. It does not remove the separation condition from the exact terminal-core exterior law or restore the pointwise GKS cancellation refuted by the previous example.

Monotone convergence extends (19) to arbitrary nonnegative \(q\), with an extended-valued right side. In particular, for a fixed finite edge window \(W\), the [skeleton deletion footprint](../work/critical-response-localization.md#spatial-mean-cost) uses \(q_W(z)=\sum_{e\in W}(1+d_\infty(z,e))^{-2}\). For each fixed \(a\), its convolution with \(G_c(a,z)^2\) is finite: outside a fixed ball containing \(a\) and \(W\), the summand is \(O(\|z\|_\infty^{-4})\), which is summable in three dimensions. Thus (19) applies directly to the neutral part of that footprint for every finite attachment window \(A\). No bound after summing over all lattice attachment vertices is inferred from this observation.

## Scope

The new conditional theorem uses membership in the filled collision component, whose local occupation mass is comparable within a factor four to monotone spin expressions. It gives genuine conditional inclusion and moment estimates and an expected occupied-root budget for the actual critical four-source law. It proves neither the corresponding general estimate conditioned on membership in \(K_{\rm sk}\) or \(C_{\rm term}\), nor a bound involving the expected size of an arbitrarily biased adaptive subset.

The original complete-record counterexample does not settle those stronger conditioning questions. Its whole square-and-two-path family in fact admits a positive conditional inclusion comparison, proved separately in [neutral-inclusion-calibration.md](neutral-inclusion-calibration.md). That finite calibration and the present filled-root theorem have different scopes. No improved critical radius exponent, source-scale tightness, or positive critically normalized fourth amplitude follows here.

The proof uses the adopted local occupation bounds, fourth-deficit monotonicity, complete residue-record factorization, the joint critical internal-flow lift, and the credited diagonal free-graph screen. All four original smooth source profiles and their normalization are unchanged. No numerical scan, navigation edit, or commit is used.
