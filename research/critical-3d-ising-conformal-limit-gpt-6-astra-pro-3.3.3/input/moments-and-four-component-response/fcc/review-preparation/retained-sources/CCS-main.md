# Current coloring of the physical source

Unit: Ising 3.3.6. Date: 2026-10-09. This note identifies the bounded-information allocation sources with a coloring of the original sourced-plus-vacuum current experiment. The underlying coupling is credited to Hansen, Jiang and Klausen, not claimed as a new coupling. The same-source specialization, explicit original normalization, information decomposition and connection to the even response are recorded here for the continuing critical problem.

## Source and credited coupling

Let \(G=(V,E)\) be a finite free zero-field ferromagnet with couplings \(J_e>0\). Write \(\langle\cdot\rangle_J\) for its spin law, \(G_J(x,y)=\langle\sigma_x\sigma_y\rangle_J\), and
\[
X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\quad w\ne0,\qquad
C=\langle X^2\rangle_J,\qquad
\delta=\frac{3C^2-\langle X^4\rangle_J}{2C^2}.
\tag{CC1}
\]
Disconnected graphs are allowed by applying the formulas on their components and omitting zero-probability source pairs. Repeated source labels are always retained.

For two independent physical spin replicas, let
\[
q_x=\sigma_x\tau_x,\qquad
P=(X+Y)/2,\qquad Q=(X-Y)/2,
\]
where \(Y=\sum_xw_x\tau_x\). Denote the actual law of \(q\) by \(\mu\). The [physical source theorem](../../../../allocation-variance/mp/author/sources/query-bridge.md) defines
\[
f=\frac{2\mathbb E(P^2\mid q)}C,\qquad
g=\frac{2\mathbb E(Q^2\mid q)}C,\qquad
m=\frac{f+g}{2},\qquad d=\frac{f-g}{2}.
\tag{CC2}
\]
All three densities \(f,g,m\) have mean one.

The external input is U. T. Hansen, J. Jiang and F. R. Klausen, [A General Coupling for Ising Models and Beyond, arXiv:2506.10765v2](https://arxiv.org/abs/2506.10765v2), revised 5 August 2026. The source coupling is Proposition 2.1 in the [fixed-version PDF](https://arxiv.org/pdf/2506.10765v2), or Proposition 3 in the [HTML conversion](https://arxiv.org/html/2506.10765v2). The relevant proof is Appendix B.2, with the XOR partition identity in Appendix A.2 and the traced-current identity preceding it. These statements and their proofs were read at this version. They apply to arbitrary finite ferromagnetic graphs, include sources, and conditionally color complete positive-support components uniformly.

Below the needed \(A=\{x\}\triangle\{y\}, B=\varnothing\) case is also reconstructed directly on integer currents. This keeps the original factorial weights visible and bypasses any need to infer a measure identity merely from a pathwise support inclusion.

## The exact original current experiment

Use current weights and current partition sums
\[
\mathsf w_J(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},\qquad
\mathcal Z_A(J)=\sum_{\partial n=A}\mathsf w_J(n).
\tag{CC3}
\]
Then \(G_J(x,y)=\mathcal Z_{\{x\}\triangle\{y\}}(J)/\mathcal Z_\varnothing(J)\), including \(G_J(x,x)=1\). The source experiment is:

1. Sample ordered marks \((x,y)\) with probability
   \[
   \pi(x,y)=\frac{w_xw_yG_J(x,y)}C.
   \tag{CC4}
   \]
2. Independently sample \(n_1\) with sources \(\{x\}\triangle\{y\}\) and \(n_2\) with no sources, both at the original physical couplings \(J\).
3. Let \(\omega=\operatorname{supp}(n_1+n_2)\), and retain every complete component of \((V,\omega)\), including isolated vertices. Let \(K\) be the component of the first mark. The second mark is in \(K\); if the marks repeat, their marked vertex and its component are still retained.
4. Assign independent fair signs to these complete components and let \(q\) be their vertex coloring. Denote the sign on \(K\) by \(S\).

Call this joint law \(\mathcal Q_w^{\rm col}\). Its uncolored marked current marginal is precisely the original ordered sourced-plus-vacuum law \(\mathcal Q_w\). It is not the support of one sourced current alone, and no extra vacuum is added.

There are also two sign-fixed versions: leave the same current and mark sample unchanged, fix the sign of \(K\) to \(+1\) or \(-1\), and keep every other component sign independent and fair.

## Integer-current normalization proof

Fix a source pair and put \(A=\{x\}\triangle\{y\}\). For a total integer current \(N=n_1+n_2\) with \(\partial N=A\), let \(k(N)\) count all support components, including isolated vertices, and let \(|N|=\sum_eN_e\).

Treat the \(N_e\) copies of each edge as labeled. The incidence map over \(\mathbb F_2\) has rank \(|V|-k(N)\). Since each support component meets \(A\) evenly, the number of subsets of these labeled edge copies with boundary \(A\) is
\[
2^{|N|-|V|+k(N)}.
\tag{CC5}
\]
The feasibility condition follows either from the handshake lemma applied to \(N\), or directly from \(A=\partial N\). Counting subsets according to their multiplicities gives
\[
\begin{aligned}
\sum_{\substack{0\le n_1\le N\\\partial n_1=A}}
\mathsf w_J(n_1)\mathsf w_J(N-n_1)
&=\mathsf w_J(N)
\sum_{\substack{0\le n_1\le N\\\partial n_1=A}}
\prod_e{N_e\choose n_{1,e}}\\
&=2^{-|V|+k(N)}\mathsf w_{2J}(N).
\end{aligned}
\tag{CC6}
\]
Every \(\partial(N-n_1)\) is automatically empty. Thus the joint probability of a total current \(N\) and one specified compatible component coloring \(q\), for this fixed source pair, is
\[
\frac{2^{-|V|}\mathsf w_{2J}(N)}
{\mathcal Z_A(J)\mathcal Z_\varnothing(J)}
\mathbf1_{\{\partial N=A,\ \operatorname{supp}N\subset H(q)\}},
\qquad H(q)=\{uv\in E:q_u=q_v\}.
\tag{CC7}
\]
The factor \(2^{-k(N)}\) from the fair coloring has canceled the component count in (CC6).

Let \(Z_J^{\rm spin}\) be the physical spin partition function. Then
\[
\mathcal Z_\varnothing(J)=2^{-|V|}Z_J^{\rm spin},\qquad
\mu(q)=\frac{Z_{H(q),2J}^{\rm spin}}{(Z_J^{\rm spin})^2}.
\tag{CC8}
\]
The second identity follows directly by substituting \(\tau_x=q_x\sigma_x\) into the two-replica spin weight. All vertices remain in \(H(q)\), including its isolated vertices.

Summing (CC7) over \(N\) and using (CC8) yields the normalized fixed-pair density
\[
\boxed{
\frac{d\operatorname{Law}_{x,y}(q)}{d\mu}(q)
=\frac{G_{H(q),2J}(x,y)}{G_J(x,y)}.
}
\tag{CC9}
\]
This is exactly the cited HJK source coupling in the needed case. A current with the two distinct sources always joins them, so its source-feasibility conditioning is automatic here. For a repeated mark the numerator and denominator in (CC9) are both one; the location of the marked component is nevertheless not discarded.

Multiplication by the original \(\pi(x,y)\) in (CC4) cancels its single \(G_J(x,y)\) denominator and gives the joint marked output density
\[
\boxed{
\operatorname{Law}_{\mathcal Q_w^{\rm col}}(x,y,q)
=\frac{w_xw_y}C\,G_{H(q),2J}(x,y)\,\mu(dq).
}
\tag{CC10}
\]

## Identification of the three physical densities

Conditioned on \(q\), the original spin \(\sigma\) is the free Ising model at couplings \(2J\) on \(H(q)\). Its plus and minus color domains are independent. Therefore
\[
\mathbb E(P^2+Q^2\mid q)
=\sum_{x,y}w_xw_yG_{H(q),2J}(x,y).
\tag{CC11}
\]
Summing (CC10) proves
\[
\boxed{\operatorname{Law}_{\mathcal Q_w^{\rm col}}(q)=m(q)\mu(dq).}
\tag{CC12}
\]

In the joint fair-color experiment, \(S\) is fair and independent of the entire uncolored current and mark record. Conditioning it to be plus therefore leaves \(\mathcal Q_w\) unchanged and fixes only the marked component's color. At a compatible fixed pair, this inserts \(2\mathbf1_{\{q_x=+\}}\) in (CC10). Summing all original marks gives
\[
\boxed{
\operatorname{Law}(q\mid S=+)=f(q)\mu(dq),\qquad
\operatorname{Law}(q\mid S=-)=g(q)\mu(dq).
}
\tag{CC13}
\]
Indeed, the first sum is the conditional variance of \(P\), with its original factor \(2/C\). A nonzero \(G_{H(q),2J}(x,y)\) already requires equal allocation colors unless the marks coincide, in which case the same sign requirement remains.

Thus the plus/minus FK representation used in batch 01 and the current-color construction here give exactly the same allocation and original-mark marginals after the specified conditioning. Their bond records are different. No assertion equates a conditional FK source cluster with \(K\) in the current experiment.

## Information in the unforced current coloring

The common even density has a sharper uniform moment ceiling than either forced-color density. Since
\[
m=\mathbb E\left[\frac{X^2+Y^2}{2C}\,\middle|\,q\right],
\]
conditional Jensen and the exact fourth moment give
\[
\mathbb Em^2\le
\frac{\mathbb E(X^2+Y^2)^2}{4C^2}
=\frac{\langle X^4\rangle+C^2}{2C^2}
=2-\delta.
\]
Consequently
\[
\boxed{
\chi^2(m\mu\Vert\mu)=\operatorname{Var}_\mu m\le1-\delta,\qquad
D(m\mu\Vert\mu)\le\log(2-\delta)\le\log2.
}
\tag{CC14}
\]
For every integer \(k\ge1\), nonnegative-source Wick domination in each independent replica yields
\[
\begin{aligned}
\mathbb Em^k
&\le 2^{-k}\sum_{j=0}^k {k\choose j}
(2j-1)!!(2k-2j-1)!!\\
&=k!,
\end{aligned}
\tag{CC15}
\]
with \((-1)!!=1\). The last equality is the \(k\)-th moment of the half-sum of two independent squared standard Gaussians, or follows by multiplying their binomial generating functions. Hence
\[
\mathbb E e^{\lambda m}\le(1-\lambda)^{-1}
\quad(0\le\lambda<1).
\tag{CC16}
\]
These bounds concern the observed coloring after the marks and current edges are hidden. They do not bound the information in the full marked current record or in a distant connection certificate.

## Marked-component sign inference

Let
\[
r(q)=\mathbb E_{\mathcal Q_w^{\rm col}}(S\mid q).
\]
Bayes' formula and (CC12)--(CC13) give
\[
\boxed{
r=\frac{f-g}{f+g}=\frac d m,\qquad |r|\le1.
}
\tag{CC17}
\]
At finite nonzero source, \(m\ge\sum_xw_x^2/C>0\); assigning zero on a zero-density set would give the same formulas if needed.

Let \(I(S;q)\) be the mutual information, in nats, in this joint fair-sign experiment. The color interchange \(q\mapsto-q\) fixes \(m\) and sends \(d,r\) to their negatives. It therefore gives the exact entropy separation
\[
\boxed{
D(f\mu\Vert\mu)
=D(m\mu\Vert\mu)+I(S;q),\qquad
I(S;q)=D(f\mu\Vert m\mu)=D(g\mu\Vert m\mu)\le\log2.
}
\tag{CC18}
\]
To check the first equality, expand the logarithm through \(m\); the odd integral \(\int d\log m\,d\mu\) vanishes. The average of the two conditional-to-mixture entropies is the definition of \(I(S;q)\), and the two terms agree by color symmetry.

Equivalently, with
\[
\psi(r)=\frac{1+r}{2}\log(1+r)+\frac{1-r}{2}\log(1-r),
\]
one has
\[
I(S;q)=\mathbb E_{m\mu}\psi(r),\qquad
\frac12\mathbb E_{m\mu}r^2
\le I(S;q)\le(\log2)\mathbb E_{m\mu}r^2.
\tag{CC19}
\]
The lower bound follows from the second derivative or the nonnegative Taylor series of \(\psi\); for the upper bound, its positive even-power series has coefficient sum \(\psi(1)=\log2\).

The original fourth-deficit identity is now
\[
\boxed{
\delta=\mathbb E_\mu[m^2r^2]-\operatorname{Var}_\mu m.
}
\tag{CC20}
\]
It retains both the marked-component sign prediction and the common change in the unforced coloring law. A positive amount of sign information alone is not yet a positive lower bound on \(\delta\); the second term has not been removed or paid.

## The physical one- and two-point current responses

The same construction explains the previously computed allocation coefficients in the original current law. Conditional on the complete uncolored sample, a vertex has mean plus in the forced-color experiment precisely when it belongs to \(K\). Thus
\[
\boxed{
\mathcal Q_w(v\in K)
=\mathbb E_{f\mu}q_v
=\frac{\langle X\sigma_v\rangle_J^2}{C}.
}
\tag{CC21}
\]
In the fair-color experiment, \(q_uq_v\) has mean one exactly when \(u,v\) are in the same component of the full union \(\omega\), regardless of whether that component is \(K\). Hence
\[
\begin{aligned}
\mathcal Q_w(u\leftrightarrow v\text{ in }\omega)
&=\mathbb E_{m\mu}(q_uq_v)\\
&=\frac{G_J(u,v)}C\langle X^2\sigma_u\sigma_v\rangle_J\\
&=G_J(u,v)^2+
\frac{G_J(u,v)}C\operatorname{Cov}_J(X^2,\sigma_u\sigma_v).
\end{aligned}
\tag{CC22}
\]
For two vacuum currents the corresponding fair-color output is the original \(\mu\), with pair mean \(G_J(u,v)^2\). The extra even coefficient in the two-observation source formula is therefore exactly the enhanced connectivity of the entire original sourced-plus-vacuum union over its two-vacuum counterpart. It is not merely a marked-component occupation probability, and it is not a term that may be dropped when passing between the two laws.

GKS makes the covariance in (CC22) nonnegative. This uses a spin identity for this precise double-current experiment; it does not posit domain monotonicity or source monotonicity for one current alone.

## Critical limit in the required order

All current and component-color identities above are finite-volume identities. For the prescribed critical cubic model, fix a finitely supported \(w\) and a finite allocation observation before exhausting the outer free box. For every bounded allocation cylinder \(\Phi(q)\),
\[
\begin{aligned}
\mathbb E_{\mathcal Q_{w,\Lambda}^{\rm col}}\Phi(q)
&=\mathbb E_{\sigma,\tau;\Lambda}
\left[\frac{X^2+Y^2}{2C_\Lambda}\Phi(\sigma\tau)\right],\\
\mathbb E_{\mathcal Q_{w,\Lambda}^{\rm col}}
[\Phi(q)\mid S=+]
&=\mathbb E_{\sigma,\tau;\Lambda}
\left[\frac{2P^2}{C_\Lambda}\Phi(\sigma\tau)\right].
\end{aligned}
\tag{CC23}
\]
The right sides contain only bounded local spin observables at fixed \(w,\Phi\), and \(C_\Lambda\) tends to the original critical \(C>0\). Their limits identify the critical coloring outputs as \(m\mu,f\mu,g\mu\), including the joint sign output determined by these two conditional laws.

This proves the output-law passage directly. It does not silently assert that assigning independent signs to the complete components of an arbitrarily chosen infinite current realization commutes with its local limit. Nor does it use a monotone boundary coupling for single currents at \(2\beta_c\). Any stronger infinite component-level statement requires its own current-cluster completion theorem. The batch-01 FK argument is used only where it already proves the physical critical identity \(1-\mathbb E(fg)=\delta\).

The entropy and likelihood-moment ceilings hold directly for the actual critical spin conditional expectations. The color-symmetric entropy decomposition and (CC20) therefore hold there as well. For current connection or occupation probabilities, (CC21)--(CC22) identify their finite-free-box probability limits at fixed observed vertices through the displayed local spin moments. They are not an interchange of an infinite global event with weak current convergence.

Only after this fixed-source passage may \(w=w_R\) grow with the original critical source scale. All information ceilings remain uniform. No positive scale-uniform sign-prediction or mutual-response lower bound is obtained.

## Source and failure record

The current-color coupling and its general source form belong to HJK. The integer-copy derivation above reconstructs only the needed sourced-plus-vacuum specialization. The new unit's previously reviewed conditional-moment densities supply the source information bounds and their exact physical deficit; the original current occupation and connection identities are familiar switching consequences, now matched explicitly to those allocation coefficients.

A bounded repository search for the arXiv identifier and the words XOR source coloring returned no indexed matches. That search is not an assertion of novelty or absence of earlier equivalent work. No result of another unit is being relabeled as a new coupling, and no unread peer lemma is used to justify the critical output limit.

The common density \(m\) must not be identified with the retained component-collision correction \(C_w=A_w-\delta_w\) from the distinct current collision problem. One is an allocation likelihood; the other is a scalar interaction expectation over two sampled components. No equality between them has been proved.

The result supplies an exact common finite experiment for the new bounded allocation source and the original same-\(w\) current law. The unresolved estimate is a physical lower response that exceeds, or quantitatively controls, the common even fluctuation in (CC20). Small information ceilings, current support positivity, and an uncolored large-component event do not alone supply that estimate.

## Review

The [separate nonparticipant review](../../../mce/review-preparation/received-mpc/prior-selected/sources/peer336/msg/current-color-source-review.md) passed (CC1)–(CC23), reconstructing the current-count normalization, the external coupling scope, information identities and ordered critical output limit. The reviewer did not participate in the current-color manuscript's development. Its earlier authorship of the allocation-source theorem is an explicitly inherited input, not a substitute for the independent reconstruction of the new current construction.
