# Signed rung response on a forest

Research date: 2026-10-08. Finite free-boundary statement; independently checked by `finite_audit/contact_skeptic`.

## Statement

Let \(H=(V,E)\) be a finite forest, let \(J_e\ge0\), and let \(h_v\in\mathbb R\) have arbitrary signs. Consider the two-layer law

\[
\mu_h(\sigma,\tau)\propto
\exp\!\left\{\sum_{uv\in E}J_{uv}(\sigma_u\sigma_v+\tau_u\tau_v)
+\sum_{v\in V}h_v\sigma_v\tau_v\right\},
\qquad \alpha_v=\sigma_v\tau_v.
\tag{1}
\]

Write \(G_{H,J}\) for the free zero-field correlation of one uncoupled layer. Then

\[
\boxed{\quad
0\le\operatorname{Cov}_{\mu_h}(\alpha_a,\alpha_b)
\le G_{H,J}(a,b)^2.
\quad}
\tag{2}
\]

There is no restriction on the magnitude or sign of the rung fields. In particular, if \(G_+\) is the spin correlation in the full two-layer reference graph with rung couplings \(|h_v|\), then

\[
\operatorname{Cov}_{\mu_h}(\sigma_a\tau_a,\sigma_b\tau_b)
\le G_+(\sigma_a,\sigma_b)G_+(\tau_a,\tau_b)
\le G_+(\sigma_a,\sigma_b)G_+(\tau_a,\tau_b)
+G_+(\sigma_a,\tau_b)G_+(\tau_a,\sigma_b).
\tag{3}
\]

Thus the coefficient-one full-reference energy product bound holds for rung observables whenever the halfgraph is a forest. The duplex itself need not be a cactus; a ladder already has overlapping cycles.

## Exact reduction

At fixed \(\alpha\), write \(\tau_v=\alpha_v\sigma_v\). The remaining partition sum is

\[
W_H(\alpha)
=\sum_\sigma\exp\!\left\{\sum_{uv\in E}J_{uv}(1+\alpha_u\alpha_v)\sigma_u\sigma_v\right\}.
\tag{4}
\]

Every zero-field Ising model on a forest has partition function \(2^{|V|}\prod_e\cosh K_e\): leaf elimination proves this even with zero or signed edge couplings. Therefore

\[
W_H(\alpha)
=2^{|V|}\prod_{uv\in E}\cosh\!\left[J_{uv}(1+\alpha_u\alpha_v)\right]
=c_J\exp\!\left\{\sum_{uv\in E}K_{uv}\alpha_u\alpha_v\right\},
\tag{5}
\]

where

\[
K_e=\frac12\log\cosh(2J_e)\ge0,
\qquad
\tanh K_e=\frac{\cosh(2J_e)-1}{\cosh(2J_e)+1}=\tanh^2J_e.
\tag{6}
\]

Consequently the overlap variables form an ordinary ferromagnetic Ising model on the same forest, with couplings \(K\) and external fields \(h\).

## Path response

Suppose \(a=x_0,x_1,\ldots,x_n=b\) is the unique path between two distinct connected vertices. Summing all off-path branches only changes the one-site fields on that path. For the resulting one-dimensional law, sum the future of \(x_i\) conditional on \(\alpha_{x_i}\); its effective field is some finite real number \(B_i\). Thus

\[
\mathbb E[\alpha_{x_i}\mid\alpha_{x_{i-1}}=s]
=\tanh(B_i+K_i s)=m_i+\delta_i s,
\tag{7}
\]

with

\[
\delta_i
=\frac{\tanh(B_i+K_i)-\tanh(B_i-K_i)}2
=\frac{\sinh(2K_i)}{\cosh(2B_i)+\cosh(2K_i)}
\in[0,\tanh K_i].
\tag{8}
\]

The upper bound uses \(\cosh(2B_i)\ge1\). Conditional independence along this finite path gives

\[
\operatorname{Cov}(\alpha_{x_0},\alpha_{x_n})
=\operatorname{Var}(\alpha_{x_0})\prod_{i=1}^n\delta_i
\le\prod_{i=1}^n\tanh K_i
=\left(\prod_{i=1}^n\tanh J_i\right)^2
=G_{H,J}(a,b)^2.
\tag{9}
\]

For \(a=b\), use \(\operatorname{Var}(\alpha_a)\le1=G_{H,J}(a,a)^2\). Different forest components remain independent in (1), so both sides of (2) vanish. This proves (2) without an infinite-volume Markov claim or a general correlation comparison theorem.

The ferromagnetic reference with positive rungs has

\[
G_+(\sigma_a,\sigma_b)=G_+(\tau_a,\tau_b)\ge G_{H,J}(a,b)
\tag{10}
\]

by layer symmetry and GKS monotonicity as the rungs are increased from zero to \(|h|\). Equations (2) and (10) prove (3). Any still larger nonnegative reference couplings preserve the bound.

The arbitrary-field comparison in [Ding–Song–Sun, Corollary 1.3](https://arxiv.org/pdf/2107.09243#page=2) supplies another proof after (6): the overlap covariance is at most its zero-field value. The direct argument above records the sharper pathwise mechanism and all endpoint cases.

## Scope

This statement is special to acyclic halfgraphs. On a halfgraph containing cycles, (4) also has high-temperature cycle factors. They generate additional overlap interactions, so (5) is no longer a pair-interaction representation. The [square-chain obstruction](overlap-cactus-obstruction.md) already disproves (2), with every graph-uniform prefactor, on a cactus halfgraph with bounded signed rung fields. It does not disprove (3) with the full positive reference.

More generally, articulation decomposition and integration leave a binary chain between chosen separator vertices. A block with positive terminal weights \(W_i(s,t)\) contributes effective interaction

\[
\kappa_i=\frac14\log\frac{W_i(+,+)W_i(-,-)}{W_i(+,-)W_i(-,+)}.
\tag{11}
\]

The same response argument bounds the absolute covariance by \(\prod_i\tanh|\kappa_i|\). Replacing each of these effective influences by a zero-rung within-block propagator squared requires a separate uniform theorem over the block's internal signed fields. A local covariance upper bound alone would not supply this gluing step. The forest calculation therefore gives a checked positive class, not the desired full halfspace estimate.
