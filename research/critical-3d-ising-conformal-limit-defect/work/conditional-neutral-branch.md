# Conditional neutral branch control

Research date: 2026-10-08. A fixed vertex of the filled collision component has neutral residue branches with a universal factor-four vacuum inclusion bound. The estimate controls every positive integer occupation moment with nonnegative weights and the same factor, and at cubic criticality gives an inverse-linear radius tail. Summing attachment points over a deterministic region costs the expected filled occupation of that region. This strengthens the [unconditional fixed-root estimate](source-core-pruning.md) while retaining the original four source profiles. Conditioning on membership in the smaller residue skeleton or terminal core remains a separate question.

## Law and theorem

Let \(G\) be a finite free zero-field ferromagnetic graph. Keep four nonnegative source weights with pairwise disjoint supports and positive mixed fourth deficit \(Q_G\). The [four-charge representation](four-charge-flow.md) supplies a joint endpoint, residue and filled-current law \(\rho_G\). Its source skeleton \(K_{\rm sk}\) lies inside the filled collision component \(K\), whose marginal is the original collision-conditioned two-current law. Write

\[
Q_G=2\mathcal A_G/\Psi_0(G),\qquad
p_G(a)=\rho_G(a\in K),
\]

where \(\mathcal A_G\) is the charged residue normalizer including the four original source sums, and \(\Psi_0(G)\) is the vacuum residue normalizer. Denote the vacuum residue law by \(\nu_G^0\) and its root component by \(C_a^0\).

For a deterministic vertex \(a\in K_{\rm sk}\), let \(\mathcal N_a\) be the union of the occupied components of \(K_{\rm sk}\setminus\{a\}\) containing none of the four physical marks. Put \(\mathcal N_a=\varnothing\) if \(a\notin K_{\rm sk}\). The root itself is excluded and may be a source.

For every nonempty finite \(F\subseteq V(G)\setminus\{a\}\),

\[
\boxed{
\rho_G(F\subseteq\mathcal N_a)
\le4p_G(a)\,\nu_G^0(F\subseteq C_a^0).
}
\tag{1}
\]

When \(p_G(a)>0\), the event on the left already implies \(a\in K\), so equivalently

\[
\rho_G(F\subseteq\mathcal N_a\mid a\in K)
\le4\nu_G^0(F\subseteq C_a^0).
\tag{2}
\]

For nonnegative finite weights \(q\), define

\[
X_a(q)=\sum_{z\ne a}q(z)\mathbf1_{\{z\in\mathcal N_a\}},\qquad
Y_a(q)=\sum_{z\ne a}q(z)\mathbf1_{\{z\in C_a^0\}}.
\]

Then every integer \(m\ge1\) and \(\lambda\ge0\) satisfy

\[
\boxed{
\mathbb E[X_a(q)^m\mid a\in K]
\le4\mathbb E_{\nu_G^0}Y_a(q)^m,
}
\tag{3}
\]
\[
\boxed{
\mathbb E[e^{\lambda X_a(q)}\mid a\in K]
\le1+4\left(\mathbb E_{\nu_G^0}e^{\lambda Y_a(q)}-1\right).
}
\tag{4}
\]

The moment constant is four, independent of \(m\). These are inclusion and moment comparisons; stochastic domination of every increasing event is not asserted on a general graph.

## Proof by local occupation

For an induced subgraph \(D\) containing \(a\), keep the original source coefficients restricted to \(D\), and set

\[
\mathcal H_a(D)=Q_D\rho_D(a\in K),\qquad
\mathcal H_a^{\rm sk}(D)=Q_D\rho_D(a\in K_{\rm sk}).
\]

These masses are defined as zero if \(Q_D=0\). With

\[
F_i^D(a)=\langle M_i^D\sigma_a\rangle_D,\qquad
q_i^D(a)=-\kappa_D\bigl(\sigma_a,(M_j^D)_{j\ne i}\bigr),
\]

the [proved local occupation comparison](current-separator-clearing.md#local-covariance-loss-and-occupation) gives

\[
\max_iF_i^D(a)q_i^D(a)
\le\mathcal H_a(D)
\le\sum_iF_i^D(a)q_i^D(a).
\]

Each \(F_i^D\) increases when couplings and nonnegative source coefficients are restored, by GKS. Each \(q_i^D\) does likewise by [fourth-deficit monotonicity](signed-energy-product.md#fourth-cumulant-and-current-phase), including coincidences with the pivot. Hence

\[
\boxed{
\mathcal H_a^{\rm sk}(D)
\le\mathcal H_a(D)
\le\sum_iF_i^G(a)q_i^G(a)
\le4\mathcal H_a(G).
}
\tag{5}
\]

Now fix a complete neutral branch record at \(a\), or a finite unordered union of such records. Its vertex union \(B\) excludes \(a\); its internal residues and its residues to \(a\) are specified, and every other crossing residue is zero. Each component is source-free and has zero net attachment flux. Let \(b>0\) be its intrinsic tangent weight and \(D=G\setminus B\). Zero-weight records may be omitted.

This record belongs to the charged source skeleton exactly when \(a\) belongs to the remaining charged skeleton on \(D\). The [complete-record factorization](source-core-pruning.md#a-fixed-attachment) therefore gives

\[
\frac{\rho_G(\text{record},\ a\in K_{\rm sk})}
{\nu_G^0(\text{record})}
=\frac{\mathcal H_a^{\rm sk}(D)}{Q_G}
\le4p_G(a).
\tag{6}
\]

The charged source sum is restricted only by requiring that all four sampled physical marks lie outside \(B\). Its coefficients are unchanged. If \(\mathcal A_D=0\), the charged record mass is zero.

Equation (6) factors residue records, not filled-current components. Zero-residue edges can carry filled decorations across the boundary of \(B\). Those decorations are integrated out before this comparison. Only the event \(a\in K_{\rm sk}\) passes to the remaining residue graph; the filled occupation is introduced later through (5).

For the event in (1), reveal precisely the distinct occupied components after deleting \(a\) that contain vertices of \(F\). Their unordered complete records are uniquely determined. On the charged event they are source-free; on the vacuum side the corresponding disjoint records partition \(F\subseteq C_a^0\). Applying (6) to their union and summing proves (1). Expanding powers gives (3); expanding the finite product for the exponential and separating its empty term gives (4).

## Critical root estimate

The zero-charge flow/current coupling and switching imply

\[
\nu_G^0(a\leftrightarrow z)
\le\mathbf P_G^{00}(a\leftrightarrow z)
=G_G(a,z)^2.
\]

In a critical cubic free box, set \(K_*=2K_{\rm IR}\), so the standing infrared estimate gives \(G_c(a,z)\le K_* /(1+\|z-a\|_\infty)\). Equations (1)–(2) yield

\[
\boxed{
\rho_G(z\in\mathcal N_a\mid a\in K)\le4G_c(a,z)^2,
\qquad
\mathbb E[|\mathcal N_a\cap B_\infty(a,L)|\mid a\in K]
\le104K_*^2L.
}
\tag{7}
\]

The second bound uses the shell count \(24r^2+2\), with \(L\ge1\).

Let \(N_a(L)\) count neutral branches of radius at least the positive integer \(L\) about \(a\). Summing individual complete records in (6) gives the conditional expected-count comparison. Each neutral branch needs two active attachment edges, so at most three meet a cubic root. Thus

\[
\mathbb E[N_a(L)\mid a\in K]
\le12\mathbf P_G^{00}\bigl(C_a\not\subseteq B_\infty^\circ(a,L)\bigr).
\]

The [credited free-graph screen](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen), at the diagonal marked pair \((a,a)\), bounds the exit probability by \(12K_* /(1+2L)\). Its free outer box contains the open cube and its external boundary. Therefore

\[
\boxed{
\rho_G(N_a(L)\ge1\mid a\in K)
\le\mathbb E[N_a(L)\mid a\in K]
\le\frac{144K_*}{1+2L}
\le\frac{72K_*}{L}.
}
\tag{8}
\]

Fix \(R\) and the unchanged \(w_{i,R}(x)=b_Rf_i(x/R)\) before exhausting free boxes. The accepted joint internal-flow lift gives total-variation convergence of \(K\), its endpoints and its internal residue record. Fixed inclusion events, fixed-window occupation moments and bounded branch counts are functions of that record. Also \(p_G(a)\to p_R(a)\). The undivided inequalities pass directly; division by \(p_R(a)>0\) proves (7)–(8) for the actual critical law. For (2)–(4), use lower limits of the finite-box vacuum right sides, keeping the constant term in (4) separate. No global vacuum residue law or simultaneous outer-volume/source-scale limit is assumed.

## Expected attachment budget

Let \(A\) be a deterministic finite attachment set and \(\lambda_a\ge0\) deterministic weights. At the actual critical law, for nonnegative finite weights \(q_a\),

\[
\boxed{
\mathbb E\sum_{a\in A}\lambda_a X_a(q_a)
\le4\sum_{a\in A}\lambda_a p_R(a)
\sum_{z\ne a}q_a(z)G_c(a,z)^2.
}
\tag{9}
\]

In particular,

\[
\mathbb E\sum_{a\in A}\lambda_a
|\mathcal N_a\cap B_\infty(a,L)|
\le104K_*^2L\,\mathbb E\sum_{a\in A\cap K}\lambda_a,
\]
\[
\boxed{
\mathbb E\sum_{a\in A}\lambda_aN_a(L)
\le\frac{72K_*}{L}\,\mathbb E\sum_{a\in A\cap K}\lambda_a.
}
\tag{10}
\]

For unit weights, the same right side bounds the probability of a long neutral branch attached anywhere in \(A\). The budget is \(\mathbb E|K\cap A|\), improving the previous deterministic cardinality cost \(|A|\). The law of \(K\) remains the original four-source collision-conditioned law.

Let \(C_{\rm term}\) be the terminal block core. The block-cut tree gives the disjoint decomposition

\[
K_{\rm sk}\setminus C_{\rm term}
=\bigsqcup_{a\in C_{\rm term}}\mathcal N_a.
\tag{11}
\]

Every discarded branch has one core attachment. Every core vertex lies on a simple path between distinct physical marks: in a retained two-connected block, the two-fan property joins that vertex to two distinct marked vertices or entrances leading towards marks; extend along the block-cut tree, with bridges immediate. Thus a component after deleting a core vertex that contains another core vertex has a path to a physical source avoiding the deleted vertex, obtained by following one end of such a source-to-source path. Such a component is not neutral. This proves (11).

Write \(\mathcal D_A\) for the discarded vertices whose attachment lies in \(A\). Dropping the adaptive core indicator from the nonnegative sum in (11), then using (9), gives

\[
\boxed{
\mathbb E\sum_{z\in\mathcal D_A}q(z)
\le4\sum_{a\in A}p_R(a)
\sum_{z\ne a}q(z)G_c(a,z)^2
}
\tag{12}
\]

for every nonnegative finite \(q\). This controls neutral contributions to a nonnegative geometric occupation footprint. It does not replace the budget by \(\mathbb E|C_{\rm term}\cap A|\), nor by the expected size of an arbitrarily selected random subset. It also does not change the separation-conditioned exterior law of the terminal core or repair its failed pointwise mean comparison.

By monotone convergence, (12) extends to arbitrary nonnegative \(q\), allowing an infinite right side. For the [deletion footprint](critical-response-localization.md#spatial-mean-cost) \(q_W(z)=\sum_{e\in W}(1+d_\infty(z,e))^{-2}\) of a finite edge window \(W\), the inner convolution is finite at each fixed \(a\): its far-field summand is \(O(\|z\|_\infty^{-4})\). This gives a finite expected neutral-footprint bound for every finite attachment window \(A\), without an unrestricted sum over all attachment vertices.

## Positive calibration and scope

The previous complete-record obstruction concerns events that require some edges to be zero. The [exact inclusion calibration](../msg/neutral-inclusion-calibration.md) proves that its entire square-and-two-path family instead obeys coefficient-one stochastic domination of \(\mathcal N_a\) by the vacuum root component, both given \(a\in K_{\rm sk}\) and given \(a\in C_{\rm term}\). On that family \(\mathcal N_a\) is either empty or the whole added lobe. Direct residue enumeration shows that the conditional probability of the lobe is at most its vacuum inclusion probability. In the long-path limit their ratio is

\[
\frac1{(1+2w^2)(1+[2w/(1+w^2)]^2)}<1,
\qquad w=\tanh^2\beta_c.
\]

Thus the record obstruction does not decide the stronger conditional inclusion question. The present general theorem conditions on the filled component and has factor four. It gives conditional moments, a critical radius tail and an expected filled-root attachment budget with the original four smooth profiles. A general skeleton- or terminal-core-conditioned estimate, an improved critical radius exponent, source-scale tightness and a positive normalized critical fourth amplitude remain unproved.

A separate [induced-domain obstruction](../msg/skeleton-occupation-domain-obstruction.md) rules out a uniform finite-factor domain comparison for skeleton occupation, even at homogeneous critical coupling with four fixed source leaves. It also separates skeleton occupation from filled occupation by an arbitrarily small ratio. Its deletion need not be an admissible neutral-branch removal, and its distinguished root is outside the terminal core. The example therefore limits that domain-comparison route while leaving the conditional inclusion questions above open.

The full derivation is in [filled-root-neutral-branch.md](../msg/filled-root-neutral-branch.md). It uses the adopted local occupation comparison, fourth-deficit monotonicity, residue-record factorization, joint critical internal-flow passage, and the credited diagonal current screen. The positive calibration has a separate exact enumeration. No numerical scan, retuning of the original profiles, navigation edit, or commit is used.

The [independent written review](../msg/conditional-neutral-branch-review.md) passed the complete canonical proof and both source manuscripts, including the graph-path clarification and the finite deletion-footprint extension. Separate independent checks of the terminal partition and positive calibration also passed. No unresolved correction remains.
